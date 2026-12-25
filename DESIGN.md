# Design rules

Every page in this book follows this file. Change a rule here first, then change the pages.

A rule marked **[GUESS]** has not been confirmed by Eric. None of them come from Eric's own work yet, because no examples were given. To settle one, delete the mark, reword the rule or strike it out.

## The rules

- **[GUESS] Front door.** The README fits on about two screens: what this is, where to start, the chapter list, and the credit.
- **[GUESS] Same shape every time.** Every chapter has one line on what you will be able to do, the picks, the commands, then the exercises.
- **[GUESS] Plain lists.** Links are plain Markdown lists with the name, then one sentence on when to reach for it. No HTML spacing.
- **[GUESS] Quiet headings.** Headings are plain words in sentence case. No emoji or badges, and no images beyond one header.
- **[GUESS] Direct voice.** The voice is direct and speaks to the reader as "you".
- **[GUESS] Commands first.** The command comes first and the explanation second, with a sample of the output where it helps.
- **[GUESS] If a site is built:** one column, a system font, one accent color, light and dark modes, and no trackers.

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
