# Design rules

Every page in this book follows this file. Change a rule here first, then change the pages.

Eric confirmed these rules on 24 December 2026.

## The rules

- **Mine first.** This is Eric's own reference, shared as it is. Nothing is added only to explain basics to a beginner, and nothing that is already here is cut for being basic.
- **Front door.** The README fits on about two screens: what this is, where to start, the chapter list, and the credit.
- **Same shape every time.** Every chapter has one line on what you will be able to do, the picks, the commands, then the exercises.
- **Plain lists.** Links are plain Markdown lists with the name, then one sentence on when to reach for it. No HTML spacing.
- **Quiet headings.** Headings are plain words in sentence case. No emoji or badges, and no images beyond one header.
- **Direct voice.** The voice is direct and speaks to the reader as "you".
- **Commands first.** The command comes first and the explanation second, with a sample of the output where it helps.
- **Markdown is the source.** The book is Markdown read on GitHub. A site may be built from it later without changing the pages.
- **If a site is built:** one column, a system font, one accent color, light and dark modes, and no trackers.

## How that looks on the page

A pick:

```markdown
- [ShellCheck](https://www.shellcheck.net/): find the bugs in a shell script before you run it.
```

A command has a heading that says what you get, the command, then at most a few sentences. Placeholders are plain names such as `notes.txt`, not `<file>`, so that a paste does something sensible.

A command that can destroy data has a line starting with **Warning:** directly above it.

## Exercises

Each one takes five to fifteen minutes in a terminal and has these parts, in this order:

1. **Goal:** one sentence on what you will have done.
2. **Set up:** commands that make a new temporary folder and everything the exercise needs.
3. **Try it:** the task, without the answer.
4. **Check yourself:** what you should see if it worked.
5. **Answer:** folded away until you open it.
6. **Go further:** one harder variation.

Exercises stay inside their own temporary folder, never need root, and never touch a machine other than your own. Each one is run from start to finish before it goes in. One that could not be run says "not tested".
