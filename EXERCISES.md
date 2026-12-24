# Try this: hands-on shell exercises

Ten short exercises built from the [Shell One-liners](README.md#shell-one-liners-toc) in this book. You do the task first, compare your result, and only then open the solution.

**How each one works**

1. Paste the **Setup**. It makes a new temporary folder, moves you into it, and creates practice files there.
2. Do the **Task**. The linked recipe is your starting point, but it usually needs a change.
3. Compare with **You should see**. If there is a **Check** command, run it first.
4. Open the **Solution** when you are done or stuck.
5. Clean up before the next exercise:

```bash
cd ~ && rm -rf -- "${LAB:?}"
```

**Before you start:** run `bash` first if your terminal uses another shell. Stay in one terminal window for the whole exercise, because `$LAB` is only set there. Nothing needs `sudo` or the internet.

**Tested on:** Ubuntu 24.04, bash 5.2, with GNU tools. Not tested on macOS or Windows. Exercises marked *GNU* use options that may be missing or different on macOS.

| # | Exercise | Level | Tools |
|---|---|---|---|
| 1 | [Back up a file, then empty it](#1-back-up-a-file-then-empty-it) | Easy | `cp`, `>` |
| 2 | [Clean up a messy PATH](#2-clean-up-a-messy-path) | Easy | `tr`, `awk` |
| 3 | [Find what changed in the last hour](#3-find-what-changed-in-the-last-hour) | Easy | `find` |
| 4 | [Find the busiest visitor and the errors](#4-find-the-busiest-visitor-and-the-errors) | Easy | `awk`, `sort`, `uniq`, `grep` |
| 5 | [Read a config without the comments](#5-read-a-config-without-the-comments) | Medium | `grep` |
| 6 | [Delete everything except your notes](#6-delete-everything-except-your-notes) | Medium | `rm`, bash globs |
| 7 | [Find duplicate photos](#7-find-duplicate-photos) | Medium, *GNU* | `find`, `md5sum`, `uniq` |
| 8 | [Rename a word across a project](#8-rename-a-word-across-a-project) | Medium, *GNU* | `find`, `xargs`, `sed` |
| 9 | [Find out who is using a port](#9-find-out-who-is-using-a-port) | Medium | `lsof`, `python3` |
| 10 | [Match a certificate to its key](#10-match-a-certificate-to-its-key) | Harder | `openssl` |

---

## 1. Back up a file, then empty it

Recipes: [Quickly backup a file](README.md#quickly-backup-a-file), [Empty a file](README.md#empty-a-file-truncate-to-0-size)

**Setup**

```bash
LAB=$(mktemp -d) && cd "$LAB"
printf 'port=8080\nmode=dev\n' > app.conf
```

**Task:** Copy `app.conf` to `app.conf.orig`, typing the name `app.conf` only once in the command. Then empty `app.conf` without deleting it.

**Check**

```bash
wc -c app.conf app.conf.orig
```

**You should see**

```text
 0 app.conf
19 app.conf.orig
19 total
```

<details>
<summary>Solution</summary>

```bash
cp app.conf{,.orig}
> app.conf
```

Bash expands `app.conf{,.orig}` into `app.conf app.conf.orig` before `cp` runs. Put `echo` in front of the command to see it. A redirect with no command opens the file for writing, which empties it.

</details>

---

## 2. Clean up a messy PATH

Recipes: [Show directories in the PATH, one per line](README.md#show-directories-in-the-path-one-per-line), [Remove duplicate entries in a file without sorting](README.md#remove-duplicate-entries-in-a-file-without-sorting)

**Setup**

```bash
LAB=$(mktemp -d) && cd "$LAB"
DEMO_PATH=/usr/local/bin:/usr/bin:/bin:/usr/local/bin:/opt/tools:/usr/bin
```

**Task:** Print the folders in `$DEMO_PATH` one per line, without repeats, **in their original order**. Order matters because the shell uses the first match it finds in `PATH`.

**You should see**

```text
/usr/local/bin
/usr/bin
/bin
/opt/tools
```

<details>
<summary>Solution</summary>

```bash
tr : '\n' <<< "$DEMO_PATH" | awk '!x[$0]++'
```

`x[$0]++` counts how often a line has been seen. The count is 0 the first time, so `!` makes it true and `awk` prints the line. `sort -u` would also remove the repeats, but it would lose the order.

**Go further:** run it on your real `$PATH`. It only prints, so nothing changes.

</details>

---

## 3. Find what changed in the last hour

Recipe: [Find files that have been modified on your system in the past 60 minutes](README.md#find-files-that-have-been-modified-on-your-system-in-the-past-60-minutes)

**Setup**

```bash
LAB=$(mktemp -d) && cd "$LAB"
touch fresh.txt
touch -t 202001010000 ancient.txt
```

**Task:** Run the recipe on this folder, using `.` in place of `/`. It finds nothing, even though `fresh.txt` is seconds old. Work out why, and fix it with one character.

**You should see**

```text
./fresh.txt
```

<details>
<summary>Solution</summary>

```bash
find . -mmin -60 -type f
```

In `find`, a plain number means *exactly*, `-60` means *less than*, and `+60` means *more than*. The recipe as printed only finds files changed 60 minutes ago, to the minute.

**Go further:** change one character to list `ancient.txt` instead.

</details>

---

## 4. Find the busiest visitor and the errors

Recipes: [Analyse an Apache access log for the most common IP addresses](README.md#analyse-an-apache-access-log-for-the-most-common-ip-addresses), [Analyse web server log and show only 5xx http codes](README.md#analyse-web-server-log-and-show-only-5xx-http-codes)

**Setup**

```bash
LAB=$(mktemp -d) && cd "$LAB"
cat > access_log << '__EOF__'
192.0.2.10 - - [24/Dec/2026:10:00:01 +0000] "GET / HTTP/1.1" 200 512
198.51.100.7 - - [24/Dec/2026:10:00:02 +0000] "GET /item/500 HTTP/1.1" 200 87
192.0.2.10 - - [24/Dec/2026:10:00:03 +0000] "GET /cart HTTP/1.1" 503 0
203.0.113.5 - - [24/Dec/2026:10:00:04 +0000] "GET /old HTTP/1.1" 404 19
192.0.2.10 - - [24/Dec/2026:10:00:05 +0000] "POST /pay HTTP/1.1" 500 0
198.51.100.7 - - [24/Dec/2026:10:00:06 +0000] "GET /about HTTP/1.1" 200 500
__EOF__
```

**Task:** First, count the requests from each IP address, with the busiest **at the top**. Then show only the requests that failed with a 5xx status. Two lines contain `500` but did not fail, so searching for `500` is not enough.

**You should see**

```text
      3 192.0.2.10
      2 198.51.100.7
      1 203.0.113.5
192.0.2.10 - - [24/Dec/2026:10:00:03 +0000] "GET /cart HTTP/1.1" 503 0
192.0.2.10 - - [24/Dec/2026:10:00:05 +0000] "POST /pay HTTP/1.1" 500 0
```

<details>
<summary>Solution</summary>

```bash
awk '{print $1}' access_log | sort | uniq -c | sort -rn
grep 'HTTP/[1-2].[0-1]" [5]' access_log
```

`uniq -c` only counts repeats that are next to each other, so the first `sort` is needed. The recipe sorts with `-n`, which puts the busiest last, and `-rn` reverses that. The `grep` pattern looks for a 5 right after `HTTP/1.1"`, which is where the status sits.

**Go further:** remove the first `sort` and see how the counts go wrong.

</details>

---

## 5. Read a config without the comments

Recipe: [Show data from file without comments and new lines](README.md#show-data-from-file-without-comments-and-new-lines)

**Setup**

```bash
LAB=$(mktemp -d) && cd "$LAB"
cat > app.conf << '__EOF__'
# Main settings
host=localhost

port=8080  # dev only
    # indented comment
mode=dev
__EOF__
```

**Task:** Show only the three settings. Try the recipe first and notice which setting disappears. Then fix the pattern.

**You should see**

```text
host=localhost
port=8080  # dev only
mode=dev
```

<details>
<summary>Solution</summary>

```bash
grep -vE '^[[:space:]]*(#|$)' app.conf
```

The recipe drops every line with a `#` anywhere, so it also drops `port=8080  # dev only`. This version only drops lines where the first thing after any spaces is a `#` or the end of the line.

</details>

---

## 6. Delete everything except your notes

Recipe: [Delete all files in a folder that don't match a certain file extension](README.md#delete-all-files-in-a-folder-that-dont-match-a-certain-file-extension)

**Setup**

```bash
LAB=$(mktemp -d) && cd "$LAB"
touch notes.md todo.md draft.tmp debug.log old.bak .env
```

**Task:** Delete every file that does not end in `.md`. Run `pwd` to confirm you are in the temporary folder, and preview the list with `ls` before you use `rm`. Before you run the check, guess what happens to `.env`.

**Check**

```bash
ls -A
```

**You should see**

```text
.env
notes.md
todo.md
```

<details>
<summary>Solution</summary>

```bash
shopt -s extglob
ls -d !(*.md)
rm !(*.md)
```

`!(...)` means "anything except", and it needs the bash option `extglob`. Some systems turn it on for you and some do not. Globs skip hidden files by default, so `.env` survives.

</details>

---

## 7. Find duplicate photos

Recipe: [Find duplicate files](README.md#find-duplicate-files-based-on-md5-hash) (*GNU*)

**Setup**

```bash
LAB=$(mktemp -d) && cd "$LAB"
mkdir phone laptop
echo beach  > phone/IMG_01.jpg
echo beach  > laptop/holiday.jpg
echo dog    > phone/IMG_02.jpg
echo sunset > phone/IMG_03.jpg
echo sunset > laptop/sunset.jpg
```

**Task:** List the photos that have identical contents, even though their names differ. Print **only the file names**, with a blank line between groups.

**You should see**

```text
./laptop/holiday.jpg
./phone/IMG_01.jpg

./laptop/sunset.jpg
./phone/IMG_03.jpg
```

<details>
<summary>Solution</summary>

```bash
find . -type f -exec md5sum '{}' ';' | sort | uniq --all-repeated=separate -w 33 | cut -c 35-
```

`md5sum` prints a 32-character fingerprint of the contents, then the name. `-w 33` makes `uniq` compare only the fingerprint. The name starts at character 35, so `cut` keeps the rest.

</details>

---

## 8. Rename a word across a project

Recipe: [Recursively find/replace of a string with sed](README.md#recursively-findreplace-of-a-string-with-sed) (*GNU*)

**Setup**

```bash
LAB=$(mktemp -d) && cd "$LAB"
mkdir -p .git src
echo 'branch=staging'      > .git/config
echo 'staging.log'         > .gitignore
echo 'url=staging.example' > src/app.conf
echo 'Deploy to staging'   > 'read me.txt'
```

**Task:** Change `staging` to `production` in every file, but leave everything inside `.git` alone. The recipe as printed misses one file that should change. Find it and fix the pattern.

**Check**

```bash
grep -r . . | sort
```

**You should see**

```text
./.git/config:branch=staging
./.gitignore:production.log
./read me.txt:Deploy to production
./src/app.conf:url=production.example
```

<details>
<summary>Solution</summary>

```bash
find . -not -path '*/.git/*' -type f -print0 | xargs -0 sed -i 's/staging/production/g'
```

The recipe skips `*/\.git*`, which also matches `.gitignore`. Adding the slash limits it to the `.git` folder. `-print0` with `xargs -0` keeps `read me.txt` in one piece despite the space.

</details>

---

## 9. Find out who is using a port

Recipe: [Show process that use specific port number](README.md#show-process-that-use-specific-port-number)

**Setup** (starts a small web server that only your own machine can reach)

```bash
LAB=$(mktemp -d) && cd "$LAB"
python3 -m http.server 8765 --bind 127.0.0.1 > server.log 2>&1 &
SERVER_PID=$!
sleep 1
```

If port 8765 is already taken, `cat server.log` says so. Pick another number and use it throughout.

**Task:** Pretend you do not know what is on port 8765. Find its process ID, store it in a variable called `FOUND`, and stop that process.

**Check**

```bash
[ "$FOUND" = "$SERVER_PID" ] && echo "right process"
sleep 1; lsof -i tcp:8765 || echo "port is free"
```

**You should see** (bash may also print a `Terminated` line)

```text
right process
port is free
```

<details>
<summary>Solution</summary>

```bash
lsof -i tcp:8765
FOUND=$(lsof -t -i tcp:8765 -s tcp:listen)
kill "$FOUND"
```

The first command shows the full table. `-t` prints only the process ID, and `-s tcp:listen` leaves out programs that are merely connected to the port. Plain `kill` asks the process to stop, so try it before `kill -9`.

</details>

If you stop partway, run `kill "$SERVER_PID"` before you clean up.

---

## 10. Match a certificate to its key

Recipe: [Check the private key and the certificate are match](README.md#check-the-private-key-and-the-certificate-are-match)

**Setup** (makes throwaway keys that are never used anywhere)

```bash
LAB=$(mktemp -d) && cd "$LAB"
openssl genrsa -out key-a.pem 2048 2> /dev/null
openssl genrsa -out key-b.pem 2048 2> /dev/null
openssl req -x509 -new -key key-b.pem -subj "/CN=lab.example" -days 1 -out site.crt
```

**Task:** One of the two keys belongs to `site.crt`. Use the recipe to test each key, and print the name of the one that matches.

**You should see**

```text
key-b.pem
```

<details>
<summary>Solution</summary>

```bash
for key in key-a.pem key-b.pem; do
  lines=$( (openssl rsa -noout -modulus -in "$key" | openssl md5
            openssl x509 -noout -modulus -in site.crt | openssl md5) | uniq | wc -l)
  [ "$lines" -eq 1 ] && echo "$key"
done
```

A matching RSA key and certificate share the same modulus, so their fingerprints are identical and `uniq` folds them into one line. Two lines means they do not match.

**Go further:** run the recipe by hand on each key and look at the one or two lines it prints.

</details>
