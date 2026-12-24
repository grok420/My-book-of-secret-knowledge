# Web servers and requests

After this chapter you can take a web request apart, find out why a page is slow or broken, and serve something yourself.

[Back to the book](../README.md)

## Picks

### Tools

- [curl](https://curl.se/): make any web request from the terminal.
- [HTTPie](https://github.com/httpie/cli): try out an API with shorter commands and readable output.
- [Hurl](https://hurl.dev): keep web requests and their tests in a plain text file.
- [bombardier](https://github.com/codesenberg/bombardier): load test your own web server with one command.
- [Locust](https://github.com/locustio/locust): load test a site with user behavior written in Python.
- [Nginx](https://nginx.org/): serve files or put a proxy in front of an app.
- [nginxconfig.io](https://github.com/digitalocean/nginxconfig.io): build an Nginx config by filling in a form.
- [Caddy](https://caddyserver.com/): the same job with HTTPS set up for you.
- [HAProxy](https://www.haproxy.org/): spread traffic across several servers.
- [Mozilla Observatory](https://developer.mozilla.org/en-US/observatory): check a site's security headers and get fixes.
- [Lighthouse](https://github.com/GoogleChrome/lighthouse): audit a page for speed and accessibility.
- [Can I use](https://caniuse.com/): check browser support before you use a web feature.

### Learn more

- [What happens when](https://github.com/alex/what-happens-when): everything between pressing Enter and seeing the page.
- [web.dev](https://web.dev/): learn current web practice from short guides.
- [HTTP/3 explained](https://github.com/bagder/http3-explained): how HTTP/3 works, by the author of curl.

## Commands

These are for bash. They were run on Ubuntu 24.04 with bash 5.2. The Mac versions are written from what differs there, and have not been tried on a real Mac. Commands that need the internet, another machine or an extra tool have not been tested.

### Ask for a page

#### Only the headers

```bash
curl -sI https://example.com
```

`-I` sends a `HEAD` request. If a server handles that differently, use `curl -s -o /dev/null -D - https://example.com`.

#### Only the status

```bash
curl -s -o /dev/null -w '%{http_code}\n' https://example.com
```

#### Follow every redirect

```bash
curl -sIL https://example.com
```

#### See the whole conversation

```bash
curl -v https://example.com > /dev/null
```

Lines with `>` were sent and lines with `<` came back.

#### Finish a broken download

```bash
curl -C - -O https://example.com/big-file.iso
```

### Send something

#### Send JSON

```bash
curl -s --json '{"name":"Sam"}' http://127.0.0.1:8000/people
```

`--json` needs curl 7.82 or later. It sets the headers for you.

#### The same with HTTPie

```bash
http POST 127.0.0.1:8000/people name=Sam
```

#### Pretend to be another program

```bash
curl -sI -A 'Mozilla/5.0' https://example.com
```

### Find out what is wrong

#### Where the time goes

```bash
curl -s -o /dev/null -w 'dns %{time_namelookup}  connect %{time_connect}  first byte %{time_starttransfer}  total %{time_total}\n' https://example.com
```

Each number counts from the start. A big jump before "first byte" means the server is slow to answer.

#### Test a new server before you change DNS

```bash
curl -sI --resolve example.com:443:192.0.2.10 https://example.com
```

This uses the address you give and still checks the certificate for the name.

#### Ask twenty times

```bash
curl -s -o /dev/null -w '%{http_code}\n' "http://127.0.0.1:8000/?try=[1-20]"
```

curl counts from 1 to 20 for you. Add `| sort | uniq -c` to see how many failed.

#### Load test your own server

```bash
bombardier -c 50 -d 10s http://127.0.0.1:8000/
```

Fifty connections for ten seconds. Do this only to a server you own.

### Serve something

#### Share a folder on your own machine

```bash
python3 -m http.server 8000 --bind 127.0.0.1
```

Without `--bind`, everyone on your network can read the folder.

#### Check an Nginx config before you use it

```bash
sudo nginx -t && sudo nginx -s reload
```

With Nginx from Homebrew on a Mac, leave out `sudo`.

## Exercises

Run `bash` first if your terminal uses another shell, and stay in one window for the whole exercise. When you finish one, clean up with:

```bash
cd ~ && rm -rf -- "${LAB:?}"
```

Each exercise starts its own small server on port 8090, which only your machine can reach.

### 1. Follow the trail

**Goal:** You will have tracked a chain of redirects to its end.

**Set up**

```bash
LAB=$(mktemp -d) && cd "$LAB"
cat > server.py << 'EOF'
from http.server import BaseHTTPRequestHandler, HTTPServer
hops = {"/": "/old", "/old": "/older", "/older": "/treasure"}
class H(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path in hops:
            self.send_response(302)
            self.send_header("Location", hops[self.path])
            self.end_headers()
        else:
            self.send_response(200)
            self.send_header("X-Clue", "well done")
            self.end_headers()
            self.wfile.write(b"the end\n")
    def log_message(self, *args): pass
HTTPServer(("127.0.0.1", 8090), H).serve_forever()
EOF
python3 server.py &
SERVER_PID=$!
sleep 1
```

**Try it:** Start at `http://127.0.0.1:8090/`. Find out how many redirects there are, the address of the last page, and the clue in its headers. Use one `curl` command for the first two.

**Check yourself:** there are 3 redirects, the last page is `/treasure`, and the clue is `well done`.

<details>
<summary>Answer</summary>

```bash
curl -sL -o /dev/null -w '%{num_redirects} %{url_effective}\n' http://127.0.0.1:8090/
curl -sL -o /dev/null -D - http://127.0.0.1:8090/
```

`-L` follows redirects. `-D -` prints the headers of every step, so the clue is in the last group.

</details>

Before you clean up, run `kill "$SERVER_PID"`.

**Go further:** change `server.py` so that two pages redirect to each other. See what `curl -L` does, and how many times it tries.

### 2. Find the slow page

**Goal:** You will have measured a site and found the page that holds it up.

**Set up**

```bash
LAB=$(mktemp -d) && cd "$LAB"
cat > server.py << 'EOF'
import random, time
from http.server import BaseHTTPRequestHandler, HTTPServer
slow = random.choice(["/home", "/cart", "/search", "/help"])
class H(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == slow: time.sleep(1.5)
        self.send_response(200)
        self.end_headers()
        self.wfile.write((slow if self.path == "/answer" else "ok").encode() + b"\n")
    def log_message(self, *args): pass
HTTPServer(("127.0.0.1", 8090), H).serve_forever()
EOF
python3 server.py &
SERVER_PID=$!
sleep 1
```

**Try it:** The site has four pages: `/home`, `/cart`, `/search` and `/help`. One of them is slow. Write a loop that prints the time and the name of each, slowest first.

**Check yourself**

```bash
curl -s http://127.0.0.1:8090/answer
```

This prints the slow page. It should match the top line of your list.

<details>
<summary>Answer</summary>

```bash
for page in home cart search help; do
  curl -s -o /dev/null -w "%{time_total} /$page\n" "http://127.0.0.1:8090/$page"
done | sort -rn
```

</details>

Before you clean up, run `kill "$SERVER_PID"`.

**Go further:** print the time to connect as well, and use it to prove that the server is slow and not the network.

### 3. Talk to an API

**Goal:** You will have sent data to a program over HTTP and used its complaints to get it right.

**Set up**

```bash
LAB=$(mktemp -d) && cd "$LAB"
cat > server.py << 'EOF'
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
class H(BaseHTTPRequestHandler):
    def reply(self, code, data):
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(data).encode() + b"\n")
    def do_GET(self):
        self.reply(405, {"error": "use POST"})
    def do_POST(self):
        body = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        if self.headers.get("Content-Type") != "application/json":
            return self.reply(415, {"error": "Content-Type must be application/json"})
        try: order = json.loads(body)
        except ValueError: return self.reply(400, {"error": "that is not JSON"})
        if not isinstance(order, dict) or not isinstance(order.get("cups"), int):
            return self.reply(422, {"error": "cups must be a number"})
        self.reply(201, {"ordered": order["cups"], "ready_in": "3 minutes"})
    def log_message(self, *args): pass
HTTPServer(("127.0.0.1", 8090), H).serve_forever()
EOF
python3 server.py &
SERVER_PID=$!
sleep 1
```

**Try it:** Without reading `server.py`, order two cups from `http://127.0.0.1:8090/order`. Start with a plain `curl` and let each error tell you what to change.

**Check yourself:** the final reply is

```text
{"ordered": 2, "ready_in": "3 minutes"}
```

<details>
<summary>Answer</summary>

```bash
curl -s http://127.0.0.1:8090/order
curl -s -d 'cups=2' http://127.0.0.1:8090/order
curl -s -H 'Content-Type: application/json' -d '{"cups":"2"}' http://127.0.0.1:8090/order
curl -s -H 'Content-Type: application/json' -d '{"cups":2}' http://127.0.0.1:8090/order
```

`-d` turns the request into a `POST`. The quotes around `"2"` make it text, and without them it is a number.

</details>

Before you clean up, run `kill "$SERVER_PID"`.

**Go further:** print only the value of `ready_in`, using `jq`.
