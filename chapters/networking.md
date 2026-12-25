# Networking

After this chapter you can tell why two machines are not talking, look up anything in DNS, watch traffic as it passes, and reach a machine over SSH.

[Back to the book](../README.md)

## Picks

### Tools

- [nmap](https://nmap.org/): list the machines and open ports on a network you are allowed to scan.
- [mtr](https://github.com/traviscross/mtr): watch where packets slow down or get lost on the way to a host.
- [socat](http://www.dest-unreach.org/socat/): join almost any two endpoints: ports, files, sockets, programs.
- [tcpdump](https://www.tcpdump.org/): capture traffic on a machine with no screen.
- [tshark](https://www.wireshark.org/docs/man-pages/tshark.html): Wireshark's analysis in the terminal, for captures you want to script.
- [Wireshark](https://www.wireshark.org/): look inside captured traffic, packet by packet.
- [iPerf3](https://iperf.fr/): measure the real speed between two of your own machines.
- [Scapy](https://scapy.net/): build and take apart packets in Python to see how a protocol works.
- [Mosh](https://mosh.org/): keep an SSH session alive on bad Wi-Fi or while you change networks.
- [ssh-audit](https://github.com/jtesta/ssh-audit): check an SSH server for weak settings.
- [dnscrypt-proxy](https://github.com/DNSCrypt/dnscrypt-proxy): encrypt the DNS lookups your own machine makes.
- [Unbound](https://nlnetlabs.nl/projects/unbound/about/): run your own caching DNS resolver.
- [Pi-hole](https://github.com/pi-hole/pi-hole): block ads and trackers for a whole home network.
- [NetBox](https://github.com/netbox-community/netbox): keep a record of addresses, racks and cables.
- [nip.io](https://nip.io/): get a working hostname for any IP address without setting up DNS.
- [MX Toolbox](https://mxtoolbox.com/SuperTool.aspx): find out why mail from a domain is not arriving.

### Learn more

- [howdns.works](https://howdns.works/): DNS as a comic.
- [level-ip](https://github.com/saminiir/level-ip): learn networking by reading a small TCP/IP stack written in C.
- [Mozilla's OpenSSH guide](https://infosec.mozilla.org/guidelines/openssh): copy a sensible SSH setup.

## Commands

These are for bash. They were run on Ubuntu 24.04 with bash 5.2. The exercises, and the commands that differ on a Mac, were also run on macOS 27. The exercises that need `nmap` or `socat`, and the commands that need `sudo`, were not tried there. Commands that need the internet, another machine or an extra tool have not been tested. Scan and capture only on networks you own or have permission to test.

### Check your own machine

#### Your addresses

```bash
ip -br addr
```

On a Mac:

```bash
ifconfig | grep 'inet '
```

#### Ports that are open here

```bash
ss -tlnp
```

On a Mac:

```bash
sudo lsof -nP -iTCP -sTCP:LISTEN
```

`127.0.0.1` means only this machine can connect. `0.0.0.0` or `*` means anyone who can reach it.

#### Your address as the internet sees it

```bash
curl https://icanhazip.com
```

### Test a connection

#### Is that port open?

```bash
nc -vz -w 2 192.168.1.10 22
```

#### The same test with nothing but bash

```bash
bash -c '</dev/tcp/192.168.1.10/22' && echo open || echo closed
```

If a firewall drops the request, this can hang for a minute. Press `Ctrl-c` to give up.

#### Where packets get lost

```bash
mtr -rwc 10 example.com
```

On a Mac, put `sudo` in front.

Loss that appears at one step and is gone at the next is normal. Loss that continues to the end is a problem.

#### How fast the link really is

```bash
iperf3 -s
iperf3 -c 192.168.1.10
```

Run the first command on one machine and the second on the other.

### Look things up in DNS

#### The address of a name

```bash
dig +short example.com
```

#### Ask a different server

```bash
dig @9.9.9.9 +short example.com
```

If the answers differ, your own server may have an old copy.

#### Other kinds of record

```bash
dig +short example.com MX
dig +short example.com NS
dig +short example.com TXT
```

Mail servers, name servers and text notes, in that order.

#### The name behind an address

```bash
dig +short -x 9.9.9.9
```

#### Every step from the root down

```bash
dig +trace example.com
```

#### All the networks a company announces

```bash
whois -h whois.radb.net -- '-i origin AS32934' | awk '/^route:/ {print $2}'
```

### See what is on a network

#### Which machines are up

```bash
nmap -sn 192.168.1.0/24
```

#### Which common ports they have open

```bash
nmap -F --open 192.168.1.0/24
```

#### What is running behind a port

```bash
nmap -sV -p 22,80,443 192.168.1.10
```

### Watch traffic

#### Twenty packets on one port

```bash
sudo tcpdump -ni any -c 20 port 443
```

#### Save a capture and open it later

```bash
sudo tcpdump -ni any -w capture.pcap port 53
tcpdump -nr capture.pcap
```

Wireshark opens the same file.

#### Read traffic that is not encrypted

```bash
sudo tcpdump -ni lo -A port 8000
```

On a Mac, use `lo0` instead of `lo`.

Try it against your own test server. This is why passwords should never travel over plain HTTP.

### Move data without a server

#### Send a folder to another machine

```bash
nc -d -l 5055 | tar -xzf -
tar -czf - project | nc -N 192.168.1.10 5055
```

Start the first command on the receiving machine, then the second on the sending one. On a Mac, leave out `-N`. Nothing is encrypted, so use it only on a network you trust.

#### Connect two things that don't fit

```bash
socat TCP-LISTEN:8080,bind=127.0.0.1,reuseaddr,fork UNIX-CONNECT:app.sock
```

This makes a program that only listens on a socket file reachable on port 8080.

### Use SSH

#### Make a key

```bash
ssh-keygen -t ed25519
```

#### Go through one machine to reach another

```bash
ssh -J user@gateway user@inside
```

#### Bring a remote port to your machine

```bash
ssh -NL 5433:localhost:5432 user@server
```

A database that only listens on the server is now on your own port 5433.

#### Lend one of your ports to a server

```bash
ssh -NR 9000:localhost:3000 user@server
```

#### Compare a file with the one on a server

```bash
ssh user@server cat /etc/hosts | diff /etc/hosts -
```

#### Get the public key back from a private key

```bash
ssh-keygen -y -f ~/.ssh/id_ed25519
```

#### Leave a frozen session

Press `Enter`, then `~`, then `.` to close the connection. `~?` lists the other shortcuts.

## Exercises

Run `bash` first if your terminal uses another shell, and stay in one window for the whole exercise. When you finish one, clean up with:

```bash
cd ~ && rm -rf -- "${LAB:?}"
```

Exercise 1 needs `nc`, 2 needs `nmap`, 3 needs `nc` and `dig`, and 4 needs `nc` and `socat`.

### 1. Send a file by hand

**Goal:** You will have moved a file through a network connection and proved that it arrived whole.

**Set up**

```bash
LAB=$(mktemp -d) && cd "$LAB"
mkdir sender receiver
head -c 100000 /dev/urandom > sender/photo.raw
```

**Try it:** In the background, start `nc -d` listening on `127.0.0.1` port 5055, and save what arrives as `receiver/photo.raw`. Then use a second `nc` to send the file.

**Check yourself**

```bash
cmp sender/photo.raw receiver/photo.raw && echo "identical"
```

```text
identical
```

<details>
<summary>Answer</summary>

```bash
nc -d -l 127.0.0.1 5055 > receiver/photo.raw &
sleep 1
nc -w 1 127.0.0.1 5055 < sender/photo.raw
wait
```

`-w 1` closes the connection after one quiet second, so that the receiver knows the file is done. `-d` stops the listener from reading your keyboard while it is in the background.

</details>

**Go further:** send a whole folder by adding `tar` at both ends.

### 2. Scan your own machine

**Goal:** You will have found hidden services with a port scan.

**Set up:** this starts three small servers on ports picked at random. Only your own machine can reach them.

```bash
LAB=$(mktemp -d) && cd "$LAB"
seq 8100 8199 | sort -R | head -n 3 | sort > secret.txt
while read -r port; do
  python3 -m http.server "$port" --bind 127.0.0.1 > /dev/null 2>&1 &
done < secret.txt
sleep 1
```

**Try it:** Without opening `secret.txt`, find the three ports between 8100 and 8199. Save just the numbers in `found.txt`, one per line.

**Check yourself**

```bash
diff secret.txt found.txt && echo "all three found"
```

```text
all three found
```

<details>
<summary>Answer</summary>

```bash
nmap -p 8100-8199 --open 127.0.0.1
nmap -p 8100-8199 --open 127.0.0.1 | awk -F/ '/open/ {print $1}' > found.txt
```

If something else on your machine uses a port in this range, it shows up too.

</details>

Before you clean up, stop the servers with `kill $(jobs -p)`.

**Go further:** add `-sV` and see what `nmap` can tell you about the servers.

### 3. Catch a DNS question

**Goal:** You will have seen the actual bytes your machine sends to look up a name.

**Set up**

```bash
LAB=$(mktemp -d) && cd "$LAB"
nc -d -u -l 127.0.0.1 5300 > question.bin &
LISTENER=$!
sleep 1
```

**Try it:** Use `dig` to ask `127.0.0.1` on port 5300 for `secret.example`. Nobody answers, so `dig` gives up. Then look at `question.bin`.

**Check yourself**

```bash
hexdump -C question.bin | head -n 3
```

You can read `secret` and `example` on the right. Your first two bytes will be different, because they are a random number that matches an answer to its question.

<details>
<summary>Answer</summary>

```bash
dig @127.0.0.1 -p 5300 +tries=1 +timeout=1 secret.example
hexdump -C question.bin
```

The byte before `secret` is `06` and the byte before `example` is `07`. DNS writes the length of each part instead of a dot.

</details>

Before you clean up, run `kill "$LISTENER"`.

**Go further:** stop the listener, run the set up again, ask for an `MX` record, and find the one byte that changed near the end of the name.

### 4. Open a door to a hidden service

**Goal:** You will have reached a program that has no port at all.

**Set up:** this starts a tiny service that listens on a file instead of a port.

```bash
LAB=$(mktemp -d) && cd "$LAB"
socat UNIX-LISTEN:hidden.sock,fork SYSTEM:'echo you found me' &
HIDDEN=$!
sleep 1
```

**Try it:** Use a second `socat` to connect port 8088 on your own machine to `hidden.sock`. Store its process number in `RELAY`.

**Check yourself**

```bash
nc -w 2 127.0.0.1 8088 < /dev/null
```

```text
you found me
```

<details>
<summary>Answer</summary>

```bash
socat TCP-LISTEN:8088,bind=127.0.0.1,reuseaddr,fork UNIX-CONNECT:hidden.sock &
RELAY=$!
sleep 1
```

`bind=127.0.0.1` keeps the door open only to your own machine. Without it, anyone on your network could connect.

</details>

Before you clean up, run `kill "$RELAY" "$HIDDEN"`.

**Go further:** Docker works this way. If you have it, find its socket file with `ls -lL /var/run/docker.sock` and work out who is allowed to use it.
