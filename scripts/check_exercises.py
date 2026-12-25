#!/usr/bin/env python3
"""Check the book's exercises.

Structure: every exercise has its six parts in order, and EXERCISES.md lists
exactly the exercises that exist.

Run: for every exercise, run Set up, the Answer and Check yourself in a fresh
shell, and compare what Check yourself prints with the expected output shown
in the chapter. Exercises that cannot run as written get a recipe in
scripts/exercise-checks.json.

usage: check_exercises.py [--shell /bin/bash] [--structure-only] [-v] [chapter ...]
"""
import argparse, difflib, json, os, platform, re, shutil, signal, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PARTS = ["**Goal:**", "**Set up", "**Try it:**", "**Check yourself", "<details>", "**Go further:**"]
MARK = "@@CHECK@@"


def blocks(text, lang):
    return re.findall(r"```" + lang + r"\n(.*?)```", text, re.S)


def exercises():
    out = []
    for name in sorted(os.listdir(os.path.join(ROOT, "chapters"))):
        if not name.endswith(".md"):
            continue
        text = open(os.path.join(ROOT, "chapters", name)).read()
        if "\n## Exercises" not in text:
            continue
        body = text[text.index("\n## Exercises"):]
        for part in re.split(r"\n(?=### \d+\. )", body)[1:]:
            head = part.split("\n", 1)[0]
            number, title = re.match(r"### (\d+)\. (.*)", head).groups()
            out.append({"chapter": name[:-3], "n": int(number), "title": title.strip(), "text": part})
    return out


def slug(number, title):
    s = re.sub(r"[^\w\- ]", "", f"{number} {title}".lower())
    return s.replace(" ", "-")


def check_structure(exs):
    problems = []
    for e in exs:
        pos = [e["text"].find(p) for p in PARTS]
        for p, i in zip(PARTS, pos):
            if i < 0:
                problems.append(f"{e['chapter']}#{e['n']} {e['title']}: no {p}")
        found = [i for i in pos if i >= 0]
        if found != sorted(found):
            problems.append(f"{e['chapter']}#{e['n']} {e['title']}: parts are out of order")
    index = open(os.path.join(ROOT, "EXERCISES.md")).read()
    listed = set(re.findall(r"\]\(chapters/([\w-]+)\.md#([\w-]+)\)", index))
    real = {(e["chapter"], slug(e["n"], e["title"])) for e in exs}
    for c, a in sorted(real - listed):
        problems.append(f"EXERCISES.md does not list {c}#{a}")
    for c, a in sorted(listed - real):
        problems.append(f"EXERCISES.md lists {c}#{a}, which does not exist")
    return problems


def norm(text):
    lines = [" ".join(l.replace("\r", "").split()) for l in text.split("\n")]
    return [l for l in lines if l]


def build(e, recipe, workdir):
    t = e["text"]
    before, rest = t.split("<details>", 1)
    answer = rest.split("</details>", 1)[0]
    setup, rest = before.split("**Try it:**", 1)
    tryit, check = rest.split("**Check yourself", 1)
    answers = blocks(answer, "bash")
    other = [b for lang in ("python",) for b in blocks(answer, lang)]
    answer_file = os.path.join(workdir, "answer.txt")
    if other:
        open(answer_file, "w").write(other[0])
    parts = {"setup": "\n".join(blocks(setup, "bash")), "try": "\n".join(blocks(tryit, "bash")),
             "answer": "\n".join(answers), "check": f'echo "{MARK}"\n' + "\n".join(blocks(check, "bash"))}
    script = []
    # When Check yourself has no command of its own, the answer prints the result.
    default = ["setup", "answer", "check"] if blocks(check, "bash") else ["setup", "check", "answer"]
    for step in recipe.get("steps", default):
        if step.startswith("sh:"):
            script.append(step[3:].replace("{answer_file}", answer_file).replace("{answer}", parts["answer"]))
        elif step.startswith("answer:"):
            script.append(answers[int(step[7:])])
        else:
            script.append(parts[step])
    script.append('kill $(jobs -p) 2>/dev/null\ncd / && [ -n "$LAB" ] && rm -rf -- "$LAB"\ntrue')
    text = "\n".join(script)
    for old, new in recipe.get("replace", {}).get(platform.system(), []):
        text = text.replace(old, new)
    return text, blocks(check, "text")


def run(script, shell, limit):
    env = dict(os.environ, GIT_PAGER="cat", PAGER="cat", LC_ALL="C", PYTHONUNBUFFERED="1")
    p = subprocess.Popen([shell, "-c", script], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                         stderr=subprocess.STDOUT, env=env, cwd=tempfile.gettempdir(), start_new_session=True)
    try:
        out, timed_out = p.communicate(timeout=limit)[0], False
    except subprocess.TimeoutExpired:
        timed_out = True
        out = b""
    try:
        os.killpg(p.pid, signal.SIGKILL)
    except OSError:
        pass
    if timed_out:
        out = p.communicate()[0]
    return timed_out, out.decode(errors="replace")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--shell", default="/bin/bash")
    ap.add_argument("--structure-only", action="store_true")
    ap.add_argument("--timeout", type=int, default=60)
    ap.add_argument("-v", action="store_true")
    ap.add_argument("chapters", nargs="*")
    a = ap.parse_args()

    exs = exercises()
    problems = check_structure(exs)
    for p in problems:
        print("STRUCTURE", p)
    print(f"structure: {len(exs)} exercises, {len(problems)} problems")
    if a.structure_only:
        return 1 if problems else 0

    recipes = json.load(open(os.path.join(ROOT, "scripts", "exercise-checks.json")))
    unknown = set(recipes) - {f"{e['chapter']}#{e['n']}" for e in exs} - {"_about"}
    for k in sorted(unknown):
        problems.append(k)
        print("STRUCTURE exercise-checks.json names", k, "which does not exist")
    passed = failed = skipped = 0
    for e in exs:
        if a.chapters and e["chapter"] not in a.chapters:
            continue
        key = f"{e['chapter']}#{e['n']}"
        label = f"{key} {e['title']}"
        r = recipes.get(key, {})
        why = r.get("skip")
        if not why and r.get("only_on") and platform.system() not in r["only_on"]:
            why = "runs only on " + ", ".join(r["only_on"])
        if not why and r.get("only_ci") and not os.environ.get("CI"):
            why = "runs only in CI: " + r["only_ci"]
        missing = [c for c in r.get("needs", []) if not shutil.which(c)]
        if not why and missing:
            if os.environ.get("CI"):
                print("FAIL", label, "\n   | missing in CI:", ", ".join(missing))
                failed += 1
                continue
            why = "not installed: " + ", ".join(missing)
        if why:
            print("SKIP", label, f"({why})")
            skipped += 1
            continue
        # A set up that waits one second for a server can lose the race on a slow
        # machine, so a failure gets one more try, and the result says so.
        for attempt in (1, 2):
            with tempfile.TemporaryDirectory() as workdir:
                script, expected = build(e, r, workdir)
                timed_out, out = run(script, a.shell, a.timeout)
            # The shell's own note that a background job ended is not part of the result.
            out = re.sub(r"(?m)^\S+: line \d+: +\d+ (Terminated|Killed).*\n?", "", out)
            shown = out.split(MARK, 1)[1] if MARK in out else ""
            got = "\n".join(norm(shown))
            errors = []
            if timed_out:
                errors.append(f"timed out after {a.timeout}s")
            if MARK not in out:
                errors.append("never reached Check yourself")
            for block in expected:
                want = "\n".join(norm(block))
                if want not in got:
                    diff = difflib.unified_diff(want.split("\n"), got.split("\n"), "expected", "got", lineterm="")
                    errors.append("expected output not found\n" + "\n".join(diff))
            for pattern in r.get("expect", []):
                if not re.search(pattern, shown, re.M):
                    errors.append(f"nothing matches /{pattern}/")
            if not expected and not r.get("expect"):
                errors.append("no expected output in the chapter and no 'expect' in exercise-checks.json")
            if not errors:
                break
        if errors:
            failed += 1
            print("FAIL", label)
            for err in errors:
                print("   | " + err.replace("\n", "\n   | "))
            print("   | --- full output\n   | " + out.strip().replace("\n", "\n   | "))
        else:
            passed += 1
            print("PASS", label, "(second try)" if attempt == 2 else "")
            if a.v:
                print("   | " + shown.strip().replace("\n", "\n   | "))
    print(f"exercises: {passed} passed, {failed} failed, {skipped} skipped")
    return 1 if failed or problems else 0


if __name__ == "__main__":
    sys.exit(main())
