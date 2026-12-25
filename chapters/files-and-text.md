# Files and text

After this chapter you can find any file, pull answers out of logs and settings, and change many files at once without breaking them.

[Back to the book](../README.md)

## Picks

### Tools

- [fd](https://github.com/sharkdp/fd): find files by name without remembering the options for `find`.
- [ncdu](https://dev.yorhel.nl/ncdu): see what is filling a disk, folder by folder.
- [gron](https://github.com/tomnomnom/gron): flatten JSON so that `grep` can search it.
- [lnav](https://lnav.org): read several log files as one timeline and search them.
- [GoAccess](https://goaccess.io/): turn a web server log into a live report in the terminal.
- [hexyl](https://github.com/sharkdp/hexyl): look at the raw bytes of a file, in color.
- [regex101](https://regex101.com/): build a regular expression with each part explained.
- [CyberChef](https://gchq.github.io/CyberChef/): decode, convert and unpack data by dragging steps together.
- [pgcli](https://github.com/dbcli/pgcli): work in PostgreSQL with autocomplete.
- [litecli](https://github.com/dbcli/litecli): the same autocomplete for SQLite files.

### Learn more

- [The Grymoire](http://www.grymoire.com/): clear, thorough guides to `sed`, `awk` and `grep`.
- [Python cheat sheet](https://github.com/gto76/python-cheatsheet): Python syntax on one page.

## Commands

These are for bash. They were run on Ubuntu 24.04 with bash 5.2. The exercises, and the commands that differ on a Mac, were also run on macOS 27.

### Find files

#### Files changed in the last hour

```bash
find . -type f -mmin -60
```

The minus means "less than". A plain `60` means exactly 60 minutes ago.

#### The newest files first

```bash
find . -type f -exec ls -lt {} + | head
```

#### Files over 20 MB

```bash
find . -type f -size +20M
```

#### The biggest folders here

```bash
du -h -d 1 . | sort -rh | head
```

#### Extra copies of the same file

```bash
find . -type f -exec shasum {} + | sort | awk 'seen[$1]++'
```

This lists every copy after the first. `shasum` prints a fingerprint of the contents, and `seen[$1]++` is true from the second time a fingerprint appears.

#### What is missing from a copy

```bash
diff <(cd folder-a && find . | sort) <(cd folder-b && find . | sort)
```

This compares names only. `diff -r folder-a folder-b` compares the contents too.

#### Old files, and then delete them

```bash
find . -type f -mtime +60
```

**Warning:** the next command deletes without asking. Run the one above first and read the list.

```bash
find . -type f -mtime +60 -delete
```

#### Set sensible permissions on a whole folder

```bash
find website -type f -exec chmod 644 {} +
find website -type d -exec chmod 755 {} +
```

Files get read and write for you, and read for everyone else. Folders also need the "execute" permission, which lets people open them.

### Search inside files

#### Search a whole folder

```bash
grep -rn "timeout" .
```

`-r` goes into folders and `-n` prints line numbers. Add `-i` to ignore case.

#### Any of several words, or none of them

```bash
grep -E 'WARN|ERROR' app.log
grep -vE 'WARN|ERROR' app.log
```

#### Text that starts with a dash

```bash
grep -- '--force' script.sh
```

`--` says that the options are finished.

#### A settings file without comments or blank lines

```bash
grep -vE '^[[:space:]]*(#|$)' app.conf
```

#### Search JSON

```bash
gron data.json | grep price
```

```text
json.items[0].price = 4;
json.items[1].price = 9;
```

### Cut text to size

#### One column

```bash
awk '{print $1}' access.log
```

`$NF` is the last column.

#### Some lines from the middle

```bash
sed -n '10,20p' app.log
```

#### Everything between two markers

```bash
awk '/server \{/,/\}/' site.conf
```

It stops at the first `}`, so it suits blocks with nothing nested inside.

#### Remove repeats and keep the order

```bash
awk '!seen[$0]++' names.txt
```

#### Join lines into one

```bash
paste -sd' ' names.txt
```

#### Squeeze several blank lines into one

```bash
cat -s app.log
```

### Read a log

#### The busiest visitors

```bash
awk '{print $1}' access.log | sort | uniq -c | sort -rn | head
```

#### Only the server errors

```bash
grep -E '" 5[0-9]{2} ' access.log
```

This looks for a status from 500 to 599 right after the quoted request.

#### Add the time to each new line

```bash
tail -f app.log | while IFS= read -r line; do echo "$(date +%T) $line"; done
```

### Change files

#### Replace a word in one file, and keep the original

```bash
sed -i.bak 's/staging/production/g' app.conf
```

The original stays in `app.conf.bak`.

#### Replace a word in every file

**Warning:** this changes files in place. Commit or copy the folder first.

```bash
find . -type f -not -path '*/.git/*' -print0 | xargs -0 perl -pi -e 's/staging/production/g'
```

#### Delete some lines

```bash
sed '2,4d' names.txt
```

This prints the result and leaves the file alone. Add `-i.bak` to change the file and keep the original.

#### Remove spaces at the ends of lines

```bash
perl -pi -e 's/[ \t]+$//' notes.txt
```

`perl -pi -e` edits a file in place on every system. `sed -i` works differently on Linux and on a Mac.

#### Compare two JSON files

```bash
diff <(jq -S . old.json) <(jq -S . new.json)
```

`-S` sorts the keys, so only real differences show.

### Back up

#### Pack a folder and leave some of it out

```bash
tar -czf "backup-$(date +%F).tar.gz" --exclude=node_modules --exclude=.git project
```

Check what went in with `tar -tzf` and the file name.

#### Copy only what changed

```bash
rsync -av --dry-run project/ copy/
```

Remove `--dry-run` when the list looks right. The slash after `project/` means "the contents of".

## Exercises

Run `bash` first if your terminal uses another shell, and stay in one window for the whole exercise. When you finish one, clean up with:

```bash
cd ~ && rm -rf -- "${LAB:?}"
```

### 1. Find what changed in the last hour

**Goal:** You will have fixed a well-known command that quietly finds nothing.

**Set up**

```bash
LAB=$(mktemp -d) && cd "$LAB"
touch fresh.txt
touch -t 202001010000 ancient.txt
```

**Try it:** Run `find . -mmin 60 -type f`. It finds nothing, even though `fresh.txt` is seconds old. Work out why, and fix it by adding one character.

**Check yourself:** your command prints

```text
./fresh.txt
```

<details>
<summary>Answer</summary>

```bash
find . -mmin -60 -type f
```

In `find`, a plain number means exactly, `-60` means less than, and `+60` means more than.

</details>

**Go further:** change one character to list `ancient.txt` instead.

### 2. Find the busiest visitor and the errors

**Goal:** You will have answered two questions from a web server log.

**Set up**

```bash
LAB=$(mktemp -d) && cd "$LAB"
cat > access.log << 'EOF'
192.0.2.10 - - [24/Dec/2026:10:00:01 +0000] "GET / HTTP/1.1" 200 512
198.51.100.7 - - [24/Dec/2026:10:00:02 +0000] "GET /item/500 HTTP/1.1" 200 87
192.0.2.10 - - [24/Dec/2026:10:00:03 +0000] "GET /cart HTTP/1.1" 503 0
203.0.113.5 - - [24/Dec/2026:10:00:04 +0000] "GET /old HTTP/1.1" 404 19
192.0.2.10 - - [24/Dec/2026:10:00:05 +0000] "POST /pay HTTP/1.1" 500 0
198.51.100.7 - - [24/Dec/2026:10:00:06 +0000] "GET /about HTTP/1.1" 200 500
EOF
```

**Try it:** Count the requests from each address, with the busiest at the top. Then show only the requests that failed with a status in the 500s. Two lines contain `500` but did not fail, so searching for `500` is not enough.

**Check yourself:** your two commands print this, though a Mac puts fewer spaces before the counts:

```text
      3 192.0.2.10
      2 198.51.100.7
      1 203.0.113.5
192.0.2.10 - - [24/Dec/2026:10:00:03 +0000] "GET /cart HTTP/1.1" 503 0
192.0.2.10 - - [24/Dec/2026:10:00:05 +0000] "POST /pay HTTP/1.1" 500 0
```

<details>
<summary>Answer</summary>

```bash
awk '{print $1}' access.log | sort | uniq -c | sort -rn
grep -E '" 5[0-9]{2} ' access.log
```

`uniq -c` only counts repeats that are next to each other, so the first `sort` is needed. The pattern in `grep` starts at the closing quote, which is where the status sits.

</details>

**Go further:** remove the first `sort` and see how the counts go wrong.

### 3. Read a config without the comments

**Goal:** You will have backed up a settings file and shown only the lines that count.

**Set up**

```bash
LAB=$(mktemp -d) && cd "$LAB"
cat > app.conf << 'EOF'
# Main settings
host=localhost

port=8080  # dev only
    # indented comment
mode=dev
EOF
```

**Try it:** Copy `app.conf` to `app.conf.orig`, typing the name only once. Then show the three settings. Try `grep -vE '#|^$' app.conf` first, notice which setting disappears, and fix the pattern.

**Check yourself:** your last command prints

```text
host=localhost
port=8080  # dev only
mode=dev
```

<details>
<summary>Answer</summary>

```bash
cp app.conf{,.orig}
grep -vE '^[[:space:]]*(#|$)' app.conf
```

The first pattern drops every line with a `#` anywhere. The second only drops lines where the first thing after any spaces is a `#` or the end of the line.

</details>

**Go further:** also hide the `# dev only` part, and keep the setting.

### 4. Find duplicate photos

**Goal:** You will have found identical files that have different names.

**Set up**

```bash
LAB=$(mktemp -d) && cd "$LAB"
mkdir phone laptop
echo beach  > phone/IMG_01.jpg
echo beach  > laptop/holiday.jpg
echo dog    > phone/IMG_02.jpg
echo sunset > phone/IMG_03.jpg
echo sunset > laptop/sunset.jpg
```

**Try it:** List only the extra copies, so that one photo from each pair is left out and the dog is not listed at all. Print just the file names.

**Check yourself:** your command prints

```text
./phone/IMG_01.jpg
./phone/IMG_03.jpg
```

<details>
<summary>Answer</summary>

```bash
find . -type f -exec shasum {} + | sort | awk 'seen[$1]++' | cut -c 43-
```

`shasum` prints a 40-character fingerprint of the contents, two spaces, then the name. `seen[$1]++` is 0 the first time a fingerprint appears, so `awk` prints only the later ones.

</details>

**Go further:** print every file that has a twin, including the first one, with a blank line between groups.

### 5. Rename a word across a project

**Goal:** You will have changed a word in every file of a project without damaging its Git data.

**Set up**

```bash
LAB=$(mktemp -d) && cd "$LAB"
mkdir -p .git src
echo 'branch=staging'      > .git/config
echo 'staging.log'         > .gitignore
echo 'url=staging.example' > src/app.conf
echo 'Deploy to staging'   > 'read me.txt'
```

**Try it:** Change `staging` to `production` in every file, but leave everything inside `.git` alone. Watch out for the space in one file name, and make sure `.gitignore` does change.

**Check yourself**

```bash
grep -r . . | sort
```

```text
./.git/config:branch=staging
./.gitignore:production.log
./read me.txt:Deploy to production
./src/app.conf:url=production.example
```

<details>
<summary>Answer</summary>

```bash
find . -type f -not -path '*/.git/*' -print0 | xargs -0 perl -pi -e 's/staging/production/g'
```

The slash after `.git` matters. Without it, the pattern `*/.git*` also skips `.gitignore`. `-print0` with `xargs -0` keeps `read me.txt` in one piece.

</details>

**Go further:** list the files that would change, without changing them.
