# Build your own

After this chapter you will have written small versions of tools you use every day, which is the quickest way to learn what they really do.

[Back to the book](../README.md)

## Picks

### Projects

- [Build your own x](https://github.com/codecrafters-io/build-your-own-x): pick something you use and build a small version.
- [Let's build a simple database](https://cstack.github.io/db_tutorial/): learn how SQLite works by writing a small copy in C.
- [OS tutorial](https://github.com/cfenollosa/os-tutorial): write a tiny operating system from nothing.
- [Write your own virtual machine](https://justinmeiners.github.io/lc3-vm/): write a virtual machine in an afternoon.
- [Awesome self-hosted](https://github.com/awesome-selfhosted/awesome-selfhosted): the one list of lists worth keeping: things to run at home.

### Learn from others

- [The system design primer](https://github.com/donnemartin/system-design-primer): learn how large systems are put together.
- [Post-mortems](https://github.com/danluu/post-mortems): read how other people's systems failed.
- [GitLab melts down](https://about.gitlab.com/2017/02/10/postmortem-of-database-outage-of-january-31/): an honest account of a bad day, and what changed after it.

## Commands

These help you see what is underneath. They were run on Ubuntu 24.04 with bash 5.2. The Mac versions are written from what differs there, and have not been tried on a real Mac.

#### The raw bytes of a file

```bash
hexdump -C /bin/ls | head
```

#### What kind of file it is

```bash
file /bin/ls
```

#### The machine code inside a program

```bash
objdump -d /bin/ls | less
```

On Linux this comes with the `binutils` package, and on a Mac with `xcode-select --install`.

#### The machine code your own C program turns into

```bash
cc -O1 -S -o - hello.c
```

#### What a program asks the system to do

```bash
strace -f sh -c 'echo hello > out.txt'
```

`strace` exists only on Linux. On a Mac, run it in a [Linux container](containers.md).

Read this before you write your own shell in exercise 3.

## Exercises

Run `bash` first if your terminal uses another shell, and stay in one window for the whole exercise. When you finish one, clean up with:

```bash
cd ~ && rm -rf -- "${LAB:?}"
```

### 1. A database in ten lines

**Goal:** You will have built a store that remembers values and survives a restart.

**Set up**

```bash
LAB=$(mktemp -d) && cd "$LAB"
```

**Try it:** Write two bash functions. `db_set name value` adds a line to a file called `data.log` and never changes the old lines. `db_get name` prints the newest value for that name.

**Check yourself**

```bash
db_set color blue
db_set size 10
db_set color dark green
db_get color
db_get size
grep -c '' data.log
```

```text
dark green
10
3
```

<details>
<summary>Answer</summary>

```bash
db_set() { local key=$1; shift; printf '%s\t%s\n' "$key" "$*" >> data.log; }
db_get() { awk -F'\t' -v key="$1" '$1 == key {value = $2} END {print value}' data.log; }
```

Adding to the end is fast and safe, because a crash can't damage older lines. Many real databases start from the same idea. The price is that reading gets slower as the file grows.

</details>

**Go further:** write `db_compact`, which shrinks the file to the newest value of each name.

### 2. A web server from a plain connection

**Goal:** You will have answered a real browser without using any web library.

**Set up**

```bash
LAB=$(mktemp -d) && cd "$LAB"
cat > server.py << 'EOF'
import socket
server = socket.create_server(("127.0.0.1", 8095))
while True:
    connection, address = server.accept()
    request = connection.recv(4096).decode()
    print(request)
    # Your answer goes here.
    connection.close()
EOF
```

**Try it:** Start `python3 server.py` in a second terminal, in the same folder, and open `http://127.0.0.1:8095/hello` in a browser. The browser complains, but your server prints what it asked for. Now add the lines that send back a page saying `You asked for /hello`, with whatever path was requested.

**Check yourself**

```bash
curl -i http://127.0.0.1:8095/tea
```

```text
HTTP/1.1 200 OK
Content-Type: text/plain
Content-Length: 18

You asked for /tea
```

<details>
<summary>Answer</summary>

Replace the comment with these lines, then restart the server:

```python
    path = request.split(" ")[1] if " " in request else "/"
    body = f"You asked for {path}".encode()
    head = f"HTTP/1.1 200 OK\r\nContent-Type: text/plain\r\nContent-Length: {len(body)}\r\n\r\n"
    connection.sendall(head.encode() + body)
```

HTTP is lines of text. The empty line, `\r\n\r\n`, is what separates the headers from the page.

</details>

Before you clean up, stop the server with `Ctrl-c`.

**Go further:** send back a 404 for any path except `/` and `/hello`.

### 3. A shell of your own

**Goal:** You will have written a program that starts other programs, which is all a shell does.

**Set up**

```bash
LAB=$(mktemp -d) && cd "$LAB"
cat > shell.py << 'EOF'
import os, shlex
while True:
    try:
        words = shlex.split(input("$ "))
    except EOFError:
        break
    if not words:
        continue
    print("you typed", words)
EOF
```

**Try it:** Run `python3 shell.py`, type a few commands, and leave with `Ctrl-d`. Then make it run what you type, using `os.fork`, `os.execvp` and `os.wait`. Give `cd` special treatment, and work out why it needs it.

**Check yourself**

```bash
printf 'echo it works\ncd /\npwd\nnosuchthing\necho still here\n' | python3 shell.py
```

You see `it works`, then `/`, then a message about `nosuchthing`, then `still here`. The `$` prompts are mixed in with them.

<details>
<summary>Answer</summary>

```bash
cat > shell.py << 'EOF'
import os, shlex
while True:
    try:
        words = shlex.split(input("$ "))
    except EOFError:
        break
    if not words:
        continue
    if words[0] == "cd":
        os.chdir(words[1] if len(words) > 1 else os.path.expanduser("~"))
        continue
    if os.fork() == 0:
        try:
            os.execvp(words[0], words)
        except OSError as error:
            print(words[0], error.strerror)
            os._exit(127)
    os.wait()
EOF
```

`fork` makes a copy of the shell, and `execvp` turns the copy into the new program. A program can only change its own folder, so `cd` has to happen in the shell itself and not in the copy.

</details>

**Go further:** make `echo hello > out.txt` work, by opening the file in the copy before `execvp`.
