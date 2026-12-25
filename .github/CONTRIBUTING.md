# Contributing

Corrections and suggestions are welcome as [pull requests](https://github.com/grok420/My-book-of-secret-knowledge/pulls) against the `master` branch.

## Before you start

- Read the [design rules](../DESIGN.md). Every page follows them.
- Keep one change to one pull request, and say what problem it solves.
- Follow the [code of conduct](CODE_OF_CONDUCT.md).

## Adding a tool

Say when to reach for it, in one sentence. It should still be maintained and do a job that nothing else in the book does.

## Adding a command or an exercise

Run it first, and say which system you ran it on. Exercises must stay inside their own temporary folder and must not need root.

## Checking links

This prints every link that does not answer with a success code:

```bash
grep -rhoE '\]\(https?://[^)]+\)' README.md chapters | tr -d '()]' | sort -u |
while read -r url; do
  code=$(curl -sL -m 15 -o /dev/null -w '%{http_code}' "$url")
  [[ $code == 2* ]] || echo "$code $url"
done
```

A 403, a 429 or a timeout does not prove that a link is dead, so open it in a browser before you remove it.
