# Processes and performance

After this chapter you can see what a machine is doing, find out which program is in the way, and look inside one that has gone wrong.

[Back to the book](../README.md)

## Picks

### Tools

- [htop](https://github.com/htop-dev/htop): see what is using the processor and memory, and stop it.
- [Glances](https://nicolargo.github.io/glances/): processor, memory, disk and network on one screen, or in a browser.
- [lsof](https://en.wikipedia.org/wiki/Lsof): find out which program has a file or port open.
- [strace](https://github.com/strace/strace): see what a stuck or failing program is asking the system for.
- [bpftrace](https://github.com/bpftrace/bpftrace): ask one-line questions about a running Linux system.
- [FlameGraph](http://www.brendangregg.com/flamegraphs.html): see at a glance where a program spends its time.

### Learn more

- [htop explained](https://peteris.rocks/blog/htop/): what every number in `htop` means.
- [Brendan Gregg's site](http://www.brendangregg.com/): the place to start on performance.

## Commands

These are for bash. They were run on Ubuntu 24.04 with bash 5.2. The exercises, and the commands that differ on a Mac, were also run on macOS 27. The commands there that need `sudo` were not tried. `fswatch` was not tried there. Seeing other people's processes usually needs `sudo`.

### See what is running

#### Every process as a tree

```bash
ps -ef --forest | less -S
```

On a Mac:

```bash
ps -ef | less -S
```

The arrow keys scroll sideways, and `q` quits. The Mac version is a plain list. `brew install pstree` gives you a tree.

#### Find a process by name

```bash
pgrep -af python
```

On a Mac:

```bash
pgrep -fl python
```

`-f` searches the whole command, and the other letter shows it.

#### How many processes each user has

```bash
ps -eo user= | sort | uniq -c | sort -rn
```

#### Watch only some processes

```bash
top -p "$(pgrep -d, python)"
```

On a Mac, for the newest one:

```bash
top -pid "$(pgrep -n python)"
```

#### Where a process was started, and from which file

```bash
lsof -a -p "$PID" -d cwd,txt
```

Set `PID` to the process number first. The `cwd` line is the folder, and the first `txt` line is the program.

#### When the machine last started

```bash
who -b
```

### Find who is using something

#### The program on a port

```bash
lsof -i tcp:8080
```

#### Every port that is waiting for connections

```bash
lsof -nP -iTCP -sTCP:LISTEN
```

`-nP` shows numbers instead of looking up names, which is much faster.

#### Who has a file open

```bash
lsof app.log
```

#### Files a program has open

```bash
lsof -p "$PID"
```

#### Deleted files that still take up space

```bash
lsof +L1
```

The space comes back when the program closes the file or stops.

### Stop or slow things down

#### Ask a process to stop

```bash
kill "$PID"
```

Give it a few seconds to finish its work. `kill -9` ends it at once, with no chance to save anything, so keep that for last.

#### Give up after a time limit

```bash
timeout 30 python3 report.py
```

On a Mac, `timeout` comes with `brew install coreutils`.

#### Run something with low priority

```bash
nice -n 19 tar -czf backup.tar.gz project
```

#### Keep a program on one processor core

```bash
taskset -c 0 python3 report.py
```

This is only for Linux. A Mac has no command for it.

### Measure

#### Is it the processor, the memory or the disk?

```bash
vmstat 2 5
```

On Linux, ignore the first line, which is an average since the machine started. High `us` and `sy` mean a busy processor, `si` and `so` above zero mean too little memory, and high `wa` means waiting for the disk.

On a Mac:

```bash
top -l 2 -n 5 -o cpu
memory_pressure | tail -n 1
```

Use the second list that `top` prints. The last command shows how much memory is free.

#### Which disk is busy

```bash
iostat -dx 2 5
```

This comes with the `sysstat` package.

On a Mac:

```bash
iostat -d -w 2 -c 5
```

### Look inside

`strace` exists only on Linux. A Mac has `fs_usage`, which needs `sudo` and shows less. To use `strace` on a Mac, open a [Linux container](containers.md) and install it there.

#### Which files a program tries to open

```bash
strace -f -e trace=openat cat notes.txt
```

On a Mac, start this and then run `cat notes.txt` in another window:

```bash
sudo fs_usage -w -f pathname cat
```

#### Where the time goes, by system call

```bash
strace -c ls -R /etc > /dev/null
```

#### Follow a running process for 30 seconds

```bash
timeout 30 strace -f -p "$PID" -o trace.txt
```

#### Run something each time a folder changes

```bash
while inotifywait -qq -r -e close_write src; do echo "changed"; done
```

This comes with the `inotify-tools` package.

On a Mac, after `brew install fswatch`:

```bash
fswatch -o src | while read -r; do echo "changed"; done
```

## Exercises

Run `bash` first if your terminal uses another shell, and stay in one window for the whole exercise. When you finish one, clean up with:

```bash
cd ~ && rm -rf -- "${LAB:?}"
```

### 1. Find out who is using a port

**Goal:** You will have found an unknown program by its port and stopped it politely.

**Set up:** this starts a small web server that only your own machine can reach.

```bash
LAB=$(mktemp -d) && cd "$LAB"
python3 -m http.server 8765 --bind 127.0.0.1 > server.log 2>&1 &
SERVER_PID=$!
sleep 1
```

If port 8765 is already taken, `cat server.log` says so. Pick another number and use it throughout.

**Try it:** Pretend you don't know what is on port 8765. Find its process number, store it in a variable called `FOUND`, and stop that process.

**Check yourself**

```bash
[ "$FOUND" = "$SERVER_PID" ] && echo "right process"
sleep 1; lsof -i tcp:8765 || echo "port is free"
```

```text
right process
port is free
```

Bash may also print a `Terminated` line.

<details>
<summary>Answer</summary>

```bash
lsof -i tcp:8765
FOUND=$(lsof -t -i tcp:8765 -s tcp:listen)
kill "$FOUND"
```

The first command shows the full table. `-t` prints only the process number, and `-s tcp:listen` leaves out programs that are merely connected to the port.

</details>

If you stop partway, run `kill "$SERVER_PID"` before you clean up.

**Go further:** find the same process without `lsof`, using `pgrep`.

### 2. Ask a failing program what it wants

**Goal:** You will have used `strace` to fix a program that gives a useless error. This one needs `strace`, which exists only on Linux.

**Set up**

```bash
LAB=$(mktemp -d) && cd "$LAB"
cat > report.py << 'EOF'
import sys
try:
    with open("settings/report.ini") as f:
        print("Report ready for", f.read().strip())
except OSError:
    sys.exit("Something went wrong.")
EOF
```

On a Mac, continue inside a Linux container. This needs Docker:

```console
docker run --rm -it -v "$LAB":/lab -w /lab ubuntu:24.04 bash
apt-get update && apt-get install -y python3 strace
```

**Try it:** Run `python3 report.py`. Without reading the script, find out which file it is looking for. Then create that file with your name in it.

**Check yourself**

```bash
python3 report.py
```

The error is gone, and it prints `Report ready for` and your name.

<details>
<summary>Answer</summary>

```bash
strace -f -e trace=openat python3 report.py 2>&1 | grep ENOENT | tail -n 3
mkdir -p settings
echo "Sam" > settings/report.ini
```

`ENOENT` means "no such file". Python looks for many files as it starts, so the interesting one is near the end.

</details>

**Go further:** delete `report.ini`, make a folder with the same name in its place, trace it again, and see how the error differs.

### 3. Get back space from a deleted file

**Goal:** You will have found a file that is gone from the folder but still fills the disk.

**Set up:** this makes a 50 MB file, opens it in a background program, then deletes it.

```bash
LAB=$(mktemp -d) && cd "$LAB"
head -c 50000000 /dev/zero > huge.log
tail -f huge.log > /dev/null &
HOLDER=$!
sleep 1
rm huge.log
```

**Try it:** `ls` shows nothing, but the 50 MB are still in use. Find the program that is holding the file, then free the space.

**Check yourself**

```bash
sleep 1; lsof -nP +L1 2>/dev/null | grep huge.log || echo "space is free"
```

```text
space is free
```

<details>
<summary>Answer</summary>

```bash
lsof -nP +L1 2>/dev/null | grep huge.log
kill "$(lsof -t -a +L1 -c tail 2>/dev/null)"
```

`+L1` lists open files that no folder points to any more. `-a` means both conditions must be true. If you have another `tail` holding a deleted file, use the process number from the first command instead.

</details>

If you stop partway, run `kill "$HOLDER"` before you clean up.

**Go further:** before you stop the program, get the file back by copying it out of `/proc`. Look in `/proc/$HOLDER/fd`. A Mac has no `/proc`, so this part is only for Linux.
