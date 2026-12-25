# Command line

After this chapter you can move around a terminal quickly, control where a command's output goes, and keep work running when you disconnect.

[Back to the book](../README.md)

## Picks

### Tools

- [GNU Bash](https://www.gnu.org/software/bash/): the shell every command in this book is written for.
- [Zsh](https://www.zsh.org/): the default shell on a Mac, so worth knowing even if you script in bash.
- [tmux](https://github.com/tmux/tmux/wiki): keep work running after you disconnect, and split one terminal into several.
- [fzf](https://github.com/junegunn/fzf): search your history, files or any list by typing a few letters.
- [Starship](https://github.com/starship/starship): one prompt setup that works in bash, zsh and fish.
- [micro](https://github.com/micro-editor/micro): a terminal editor you can use at once, with normal copy and paste keys.
- [Vim](https://www.vim.org/): already installed on most servers you will log in to.
- [Visual Studio Code](https://code.visualstudio.com/): an editor that also handles remote machines and containers.
- [Kitty](https://sw.kovidgoyal.net/kitty/): a fast terminal with tabs, splits and images.
- [Alacritty](https://github.com/alacritty/alacritty): a fast terminal that does very little else, for use with tmux.
- [Tig](https://jonas.github.io/tig/): browse Git history without leaving the terminal.
- [tldr](https://github.com/tldr-pages/tldr): see the five examples you wanted instead of the whole manual.
- [ShellCheck](https://www.shellcheck.net/): find the bugs in a shell script before you run it.
- [explainshell](https://explainshell.com/): paste a command and see what each part does.

### Learn more

- [The art of command line](https://github.com/jlevy/the-art-of-command-line): a one-page tour of what to learn next.
- [Linux upskill challenge](https://github.com/livialima/linuxupskillchallenge): a month of short daily tasks on a real server.
- [Shell style guide](https://google.github.io/styleguide/shellguide.html): rules for shell scripts other people can read.
- [Bash Hackers wiki](https://bash-hackers.gabe565.com/): look up how a bash feature really behaves.
- [Pure bash bible](https://github.com/dylanaraps/pure-bash-bible): do common text jobs in bash alone. It is archived, so no longer updated.
- [Vim cheat sheet](https://vim.rtorr.com/): Vim keys on one page.
- [cheat.sh](https://cheat.sh/): get command examples with `curl`, with nothing to install.
- [Devhints](https://devhints.io/): short cheat sheets for many tools.
- [DevDocs](https://devdocs.io/): search the documentation of many languages at once, even offline.
- [Julia Evans' drawings](https://drawings.jvns.ca/): Unix and networking ideas as one-page drawings.

## Commands

These are for bash. They were run on Ubuntu 24.04 with bash 5.2. The exercises, and the commands that differ on a Mac, were also run on macOS 27. The tmux exercise was not tried there.

### Get around

#### Make a folder and move into it

```bash
mkd() { mkdir -p -- "$1" && cd -- "$1"; }
mkd projects/new-idea
```

Put the first line in `~/.bashrc` to keep it.

#### Go back to the folder you were in

```bash
cd -
```

Run it again to swap back.

#### Copy a file next to itself

```bash
cp notes.txt{,.orig}
```

Bash expands this to `cp notes.txt notes.txt.orig` before `cp` runs.

#### Find out what a command name really runs

```bash
type -a echo
```

```text
echo is a shell builtin
echo is /bin/echo
```

The first line is the one you get. You may see more than one file below it. The help for a builtin is `help echo`, not `man echo`.

### Control the output

#### Keep the errors in their own file

```bash
ls /etc/hosts /nowhere > found.txt 2> errors.txt
```

`>` moves normal output and `2>` moves errors. Use `>>` or `2>>` to add to a file instead of replacing it.

#### Save output and still see it

```bash
ls -l /etc 2>&1 | tee listing.txt
```

`2>&1` sends errors down the same pipe, so `tee` saves them too.

#### Compare the output of two commands

```bash
diff <(ls folder-a) <(ls folder-b)
```

`<(...)` lets a command's output stand in for a file.

#### Do something only if the last command worked

```bash
grep -q root /etc/passwd && echo "found" || echo "not found"
```

This is fine for printing a message. In a script, use `if`, because the part after `||` also runs when the middle part fails.

### Repeat yourself less

#### See the commands you use most

```bash
history | awk '{print $2}' | sort | uniq -c | sort -rn | head
```

The top few are worth an alias. If your history shows dates, change `$2` to the column that holds the command.

#### Count in steps

```bash
seq -f 'part-%02g' 1 3 10
```

```text
part-01
part-04
part-07
part-10
```

The three numbers are the start, the step and the end.

#### Write several lines to a file

```bash
cat > hello.conf << 'EOF'
name=demo
home=$HOME
EOF
```

The quotes around `'EOF'` keep `$HOME` as typed. Without them, bash fills in its value.

### Keep work running

#### Start a session you can leave

```bash
tmux new -s work
```

Press `Ctrl-b`, then `d`, to leave it running. Come back with `tmux attach -t work`.

#### Let a running job outlive the terminal

```bash
sleep 600 &
disown -h %1
```

`disown -h` tells bash not to stop the job when you close the terminal. Its output is lost unless you sent it to a file first.

#### Record a terminal session and play it back

```bash
script --timing=session.time session.log
scriptreplay --timing=session.time session.log
```

On a Mac:

```bash
script -r session.log
script -p session.log
```

In both, the first command starts recording, and `exit` stops it. Anything you type or show on screen is saved, so keep passwords out of it.

## Exercises

Run `bash` first if your terminal uses another shell, and stay in one window for the whole exercise. When you finish one, clean up with:

```bash
cd ~ && rm -rf -- "${LAB:?}"
```

### 1. Separate the good news from the bad

**Goal:** You will have split one command's output into results, errors and a full log.

**Set up**

```bash
LAB=$(mktemp -d) && cd "$LAB"
cat > check.sh << 'EOF'
echo "disk ok"
echo "backup failed" >&2
echo "network ok"
echo "printer missing" >&2
EOF
```

**Try it:** Run `bash check.sh` once, so that `good.txt` gets the normal lines and `bad.txt` gets the errors. Then run it again, so that `all.txt` gets every line while you still see them on screen.

**Check yourself**

```bash
head good.txt bad.txt all.txt
```

```text
==> good.txt <==
disk ok
network ok

==> bad.txt <==
backup failed
printer missing

==> all.txt <==
disk ok
backup failed
network ok
printer missing
```

<details>
<summary>Answer</summary>

```bash
bash check.sh > good.txt 2> bad.txt
bash check.sh 2>&1 | tee all.txt
```

The order matters when you send both to a file. `> all.txt 2>&1` saves both, but `2>&1 > all.txt` still prints the errors on screen, because the errors were pointed at the screen before the output moved.

</details>

**Go further:** in one run, save only the errors to `bad.txt` and still see both kinds of line on screen.

### 2. Survive file names with spaces

**Goal:** You will have fixed a script that breaks on ordinary file names.

**Set up**

```bash
LAB=$(mktemp -d) && cd "$LAB"
mkdir photos
touch photos/beach.jpg "photos/birthday cake.jpg" "photos/new year.jpg"
cat > backup.sh << 'EOF'
mkdir -p saved
for photo in $(ls photos); do
  cp photos/$photo saved/$photo
done
EOF
```

**Try it:** Run `bash backup.sh` and read the errors. Work out what bash thinks the file names are, then fix the script so that all three photos are copied.

**Check yourself**

```bash
rm -rf saved && bash backup.sh && find saved -type f | sort
```

```text
saved/beach.jpg
saved/birthday cake.jpg
saved/new year.jpg
```

<details>
<summary>Answer</summary>

```bash
cat > backup.sh << 'EOF'
mkdir -p saved
for photo in photos/*; do
  cp -- "$photo" saved/
done
EOF
```

Bash splits the result of `$(ls photos)` at every space, so `birthday cake.jpg` becomes two names. `photos/*` gives whole names, and the quotes around `"$photo"` keep each one whole.

</details>

**Go further:** paste the original script into [ShellCheck](https://www.shellcheck.net/) and see how many of these problems it finds for you.

### 3. Leave a job running and come back to it

**Goal:** You will have started a job in tmux, walked away, and returned to find it still going. This one needs `tmux` installed.

**Set up**

```bash
LAB=$(mktemp -d) && cd "$LAB"
cat > slow.sh << 'EOF'
for i in {1..300}; do echo "step $i" | tee -a progress.log; sleep 1; done
EOF
```

**Try it:** Start a tmux session called `lab`, run `bash slow.sh` in it, and leave the session without stopping the script. Back in your normal terminal, prove that the script is still running. Then return to the session.

**Check yourself:** run this in your normal terminal, after you leave the session.

```bash
tmux ls
wc -l < progress.log; sleep 3; wc -l < progress.log
```

`tmux ls` lists a session called `lab`, and the second number is higher than the first.

<details>
<summary>Answer</summary>

1. `tmux new -s lab`
2. `bash slow.sh`
3. Press `Ctrl-b`, let go, then press `d`.
4. Run the check above.
5. `tmux attach -t lab`

tmux runs in the background and owns the script, so closing your terminal does not stop it.

</details>

Before you clean up, stop the session with `tmux kill-session -t lab`.

**Go further:** close the terminal window completely, open a new one, and get back to the script.

### 4. Clean up a messy PATH

**Goal:** You will have removed the repeats from a list without changing its order.

**Set up**

```bash
LAB=$(mktemp -d) && cd "$LAB"
DEMO_PATH=/usr/local/bin:/usr/bin:/bin:/usr/local/bin:/opt/tools:/usr/bin
```

**Try it:** Print the folders in `$DEMO_PATH` one per line, without repeats, in their original order. The order matters because the shell uses the first match it finds in `PATH`.

**Check yourself:** your command prints

```text
/usr/local/bin
/usr/bin
/bin
/opt/tools
```

<details>
<summary>Answer</summary>

```bash
tr : '\n' <<< "$DEMO_PATH" | awk '!seen[$0]++'
```

`seen[$0]++` is 0 the first time a line appears, so `!` makes it true and `awk` prints the line. `sort -u` also removes repeats, but it loses the order.

</details>

**Go further:** run it on your real `$PATH`. It only prints, so nothing changes.

### 5. Delete everything except your notes

**Goal:** You will have deleted by exception, after checking the list first.

**Set up**

```bash
LAB=$(mktemp -d) && cd "$LAB"
touch notes.md todo.md draft.tmp debug.log old.bak .env
```

**Try it:** Delete every file that does not end in `.md`. Run `pwd` to confirm you are in the temporary folder, and preview the list with `ls` before you use `rm`. Guess what happens to `.env` before you look.

**Check yourself**

```bash
ls -A1
```

```text
.env
notes.md
todo.md
```

<details>
<summary>Answer</summary>

```bash
shopt -s extglob
ls -d !(*.md)
rm -- !(*.md)
```

`!(...)` means "anything except", and it needs the bash option `extglob`. Patterns skip hidden files, so `.env` survives.

</details>

**Go further:** do the same with `find`, and decide whether it should also delete `.env`.
