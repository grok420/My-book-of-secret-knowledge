# Picks

The original list has 901 links. This is a proposed cut to 132, with 26 close calls to decide. Edit this file: uncheck what you don't want, and check what you want back.

These are proposals, not Eric's recommendations. The cut favors tools that are still maintained, that do a job nothing else here does, and that fit the command line, networking and containers. Social media accounts, lists of other lists, duplicates and dead projects went first.

**What was checked:** GitHub projects were looked up on 2026-12-24 for whether they are archived and when they last changed. Links to other sites were not opened, because the network this was written on blocks most of them.

The shell one-liners are not in these numbers. They are sorted when they move into chapters.

| Original chapter | Links | Keep | Close call | Drop |
|---|--:|--:|--:|--:|
| CLI Tools | 178 | 43 | 7 | 128 |
| GUI Tools | 23 | 8 | 0 | 15 |
| Web Tools | 167 | 17 | 4 | 146 |
| Systems, Services | 28 | 7 | 2 | 19 |
| Networks | 4 | 1 | 0 | 3 |
| Containers and orchestration | 25 | 7 | 2 | 16 |
| Manuals, Howtos, Tutorials | 113 | 25 | 2 | 86 |
| Inspiring Lists | 58 | 3 | 0 | 55 |
| Blogs, Podcasts, Videos | 75 | 4 | 3 | 68 |
| Hacking and penetration testing | 201 | 14 | 4 | 183 |
| Your daily knowledge and news | 16 | 0 | 1 | 15 |
| Other Cheat Sheets | 13 | 3 | 1 | 9 |
| **Total** | **901** | **132** | **26** | **743** |

## Proposed keeps

### CLI Tools

- [x] [GNU Bash](https://www.gnu.org/software/bash/): The shell every command in this book is written for.
- [x] [Zsh](https://www.zsh.org/): The default shell on a Mac, so worth knowing even if you script in bash.
- [x] [Starship](https://github.com/starship/starship): One prompt setup that works in bash, zsh and fish.
- [x] [fzf](https://github.com/junegunn/fzf): Search your history, files or any list by typing a few letters.
- [x] [tmux](https://github.com/tmux/tmux/wiki): Keep work running after you disconnect, and split one terminal into several.
- [x] [vim](https://www.vim.org/): Already installed on most servers you will log in to.
- [x] [micro](https://github.com/micro-editor/micro): A terminal editor you can use at once, with normal copy and paste keys.
- [x] [fd](https://github.com/sharkdp/fd): Find files by name without remembering the options for `find`.
- [x] [ncdu](https://dev.yorhel.nl/ncdu): See what is filling a disk, folder by folder.
- [x] [Mosh](https://mosh.org/): Keep an SSH session alive on bad Wi-Fi or while you change networks.
- [x] [nmap](https://nmap.org/): List the machines and open ports on a network you are allowed to scan.
- [x] [mtr](https://github.com/traviscross/mtr): Watch where packets slow down or get lost on the way to a host.
- [x] [socat](http://www.dest-unreach.org/socat/): Join almost any two endpoints: ports, files, sockets, programs.
- [x] [tcpdump](https://www.tcpdump.org/): Capture traffic on a machine with no screen.
- [x] [tshark](https://www.wireshark.org/docs/man-pages/tshark.html): Wireshark's analysis in the terminal, for captures you want to script.
- [x] [iPerf3](https://iperf.fr/): Measure the real speed between two of your own machines.
- [x] [Scapy](https://scapy.net/): Build and take apart packets in Python to see how a protocol works.
- [x] [ssh-audit](https://github.com/jtesta/ssh-audit): Check an SSH server for weak settings.
- [x] [dnscrypt-proxy 2](https://github.com/DNSCrypt/dnscrypt-proxy): Encrypt the DNS lookups your own machine makes.
- [x] [dnstwist](https://github.com/elceef/dnstwist): Find lookalike versions of a domain you own.
- [x] [curl](https://curl.se/): Make any web request from the terminal.
- [x] [HTTPie](https://github.com/httpie/cli): Try out an API with shorter commands and readable output.
- [x] [bombardier](https://github.com/codesenberg/bombardier): Load test your own web server with one command.
- [x] [Hurl](https://hurl.dev): Keep web requests and their tests in a plain text file.
- [x] [openssl](https://www.openssl.org/): Make, read and convert keys and certificates.
- [x] [testssl.sh](https://github.com/drwetter/testssl.sh): Check a server's TLS setup without sending its name to a website.
- [x] [Certbot](https://github.com/certbot/certbot): Get free certificates from Let's Encrypt and renew them.
- [x] [mkcert](https://github.com/FiloSottile/mkcert): Get trusted HTTPS on your own machine while you develop.
- [x] [Lynis](https://cisofy.com/lynis/): Audit a Linux machine and get a list of things to tighten.
- [x] [strace](https://github.com/strace/strace): See what a stuck or failing program is asking the system for.
- [x] [bpftrace](https://github.com/bpftrace/bpftrace): Ask one-line questions about a running Linux system.
- [x] [glances](https://nicolargo.github.io/glances/): Processor, memory, disk and network on one screen, or in a browser.
- [x] [htop](https://github.com/htop-dev/htop): See what is using the processor and memory, and stop it.
- [x] [lsof](https://en.wikipedia.org/wiki/Lsof): Find out which program has a file or port open.
- [x] [FlameGraph](http://www.brendangregg.com/flamegraphs.html): See at a glance where a program spends its time.
- [x] [hexyl](https://github.com/sharkdp/hexyl): Look at the raw bytes of a file, in color.
- [x] [lnav](https://lnav.org): Read several log files as one timeline and search them.
- [x] [GoAccess](https://goaccess.io/): Turn a web server log into a live report in the terminal.
- [x] [pgcli](https://github.com/dbcli/pgcli): Work in PostgreSQL with autocomplete.
- [x] [litecli](https://github.com/dbcli/litecli): The same autocomplete for SQLite files.
- [x] [Tig](https://jonas.github.io/tig/): Browse Git history without leaving the terminal.
- [x] [tldr](https://github.com/tldr-pages/tldr): See the five examples you wanted instead of the whole manual.
- [x] [gron](https://github.com/tomnomnom/gron): Flatten JSON so that `grep` can search it.

### GUI Tools

- [x] [Kitty](https://sw.kovidgoyal.net/kitty/): A fast terminal with tabs, splits and images.
- [x] [Alacritty](https://github.com/alacritty/alacritty): A fast terminal that does very little else, for use with tmux.
- [x] [Wireshark](https://www.wireshark.org/): Look inside captured traffic, packet by packet.
- [x] [locust](https://github.com/locustio/locust): Load test a site with user behavior written in Python.
- [x] [KeePassXC](https://keepassxc.org/): Keep passwords in one encrypted file that you control.
- [x] [Bitwarden](https://bitwarden.com/): Keep passwords in sync across devices.
- [x] [Signal](https://www.signal.org/): Private messages and calls.
- [x] [Visual Studio Code](https://code.visualstudio.com/): An editor that also handles remote machines and containers.

### Web Tools

- [x] [Can I use](https://caniuse.com/): Check browser support before you use a web feature.
- [x] [SSLLabs Server Test](https://www.ssllabs.com/ssltest/): Grade the HTTPS setup of a public site.
- [x] [badssl.com](https://badssl.com/): Test how a program reacts to broken certificates.
- [x] [crt.sh](https://crt.sh/): List every public certificate issued for a domain.
- [x] [Observatory by Mozilla](https://developer.mozilla.org/en-US/observatory): Check a site's security headers and get fixes.
- [x] [nip.io](https://nip.io/): Get a working hostname for any IP address without setting up DNS.
- [x] [MX Toolbox](https://mxtoolbox.com/SuperTool.aspx): Find out why mail from a domain is not arriving.
- [x] [Regex101](https://regex101.com/): Build a regular expression with each part explained.
- [x] [The Cyber Swiss Army Knife](https://gchq.github.io/CyberChef/): Decode, convert and unpack data by dragging steps together.
- [x] [ShellCheck](https://www.shellcheck.net/): Find the bugs in a shell script before you run it.
- [x] [explainshell](https://explainshell.com/): Paste a command and see what each part does.
- [x] [Haskell Dockerfile Linter](https://github.com/hadolint/hadolint): Catch mistakes in a Dockerfile.
- [x] [web.dev](https://web.dev/): Learn current web practice from short guides.
- [x] [Lighthouse](https://github.com/GoogleChrome/lighthouse): Audit a page for speed and accessibility.
- [x] [Shodan](https://www.shodan.io/): See what your own public address shows to the internet.
- [x] [have i been pwned?](https://haveibeenpwned.com/): Find out whether your email address was in a data breach.
- [x] [CVE Mitre](https://www.cve.org/): Look up what a CVE number refers to.

### Systems, Services

- [x] [OpenBSD](https://www.openbsd.org/): A small, careful system whose manuals are worth reading on any Unix.
- [x] [Kali Linux](https://www.kali.org/): A ready-made system for practising security tools in a virtual machine.
- [x] [Nginx](https://nginx.org/): Serve files or put a proxy in front of an app.
- [x] [Caddy Server](https://caddyserver.com/): The same job with HTTPS set up for you.
- [x] [HAProxy](https://www.haproxy.org/): Spread traffic across several servers.
- [x] [Unbound](https://nlnetlabs.nl/projects/unbound/about/): Run your own caching DNS resolver.
- [x] [pi-hole](https://github.com/pi-hole/pi-hole): Block ads and trackers for a whole home network.

### Networks

- [x] [netbox](https://github.com/netbox-community/netbox): Keep a record of addresses, racks and cables.

### Containers and orchestration

- [x] [Moby](https://github.com/moby/moby): The open source project behind Docker.
- [x] [Traefik](https://traefik.io/): Route web traffic to containers as they come and go.
- [x] [portainer](https://github.com/portainer/portainer): Manage containers from a browser.
- [x] [docker-bench-security](https://github.com/docker/docker-bench-security): Check a Docker host against common good practice.
- [x] [trivy](https://github.com/aquasecurity/trivy): Scan a container image for known holes.
- [x] [docker-cheat-sheet](https://github.com/wsargent/docker-cheat-sheet): Docker commands grouped by job.
- [x] [kubernetes-the-hard-way](https://github.com/kelseyhightower/kubernetes-the-hard-way): Build a cluster by hand once, so you know what the tools hide.

### Manuals, Howtos, Tutorials

- [x] [pure-bash-bible](https://github.com/dylanaraps/pure-bash-bible): Do common text jobs in bash alone. Archived, so no longer updated.
- [x] [The Bash Hackers Wiki](https://bash-hackers.gabe565.com/): Look up how a bash feature really behaves.
- [x] [the-art-of-command-line](https://github.com/jlevy/the-art-of-command-line): A one-page tour of what to learn next.
- [x] [Shell Style Guide](https://google.github.io/styleguide/shellguide.html): Rules for shell scripts other people can read.
- [x] [Vim Cheat Sheet](https://vim.rtorr.com/): Vim keys on one page.
- [x] [python-cheatsheet](https://github.com/gto76/python-cheatsheet): Python syntax on one page.
- [x] [linuxupskillchallenge](https://github.com/livialima/linuxupskillchallenge): A month of short daily tasks on a real server.
- [x] [htop explained](https://peteris.rocks/blog/htop/): What every number in `htop` means.
- [x] [http3-explained](https://github.com/bagder/http3-explained): How HTTP/3 works, by the author of curl.
- [x] [Let's code a TCP/IP stack](https://www.saminiir.com/lets-code-tcp-ip-stack-1-ethernet-arp/): Learn networking by writing the network code.
- [x] [nginxconfig.io](https://github.com/digitalocean/nginxconfig.io): Build an Nginx config by filling in a form.
- [x] [openssh guideline](https://infosec.mozilla.org/guidelines/openssh): Copy a sensible SSH setup.
- [x] [The System Design Primer](https://github.com/donnemartin/system-design-primer): Learn how large systems are put together.
- [x] [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks/): Step-by-step hardening lists for most systems.
- [x] [The Illustrated TLS Connection](https://tls.ulfheim.net/): A TLS connection, byte by byte.
- [x] [Certificates and PKI](https://smallstep.com/blog/everything-pki.html): Certificates explained from the start.
- [x] [OWASP WSTG](https://github.com/OWASP/wstg): A full method for testing web apps you may test.
- [x] [Rico's cheatsheets](https://devhints.io/): Short cheat sheets for many tools.
- [x] [DevDocs API](https://devdocs.io/): Search the documentation of many languages at once, even offline.
- [x] [cheat.sh](https://cheat.sh/): Get command examples with `curl`, with nothing to install.
- [x] [Julia's Drawings](https://drawings.jvns.ca/): Unix and networking ideas as one-page drawings.
- [x] [What happens when...](https://github.com/alex/what-happens-when): Everything between pressing Enter and seeing the page.
- [x] [Gitlab melts down](https://about.gitlab.com/2017/02/10/postmortem-of-database-outage-of-january-31/): An honest account of a bad day, and what changed after it.
- [x] [Let's Build a Simple Database](https://cstack.github.io/db_tutorial/): Learn how SQLite works by writing a small copy in C.
- [x] [howdns.works](https://howdns.works/): DNS as a comic.

### Inspiring Lists

- [x] [Awesome-Selfhosted](https://github.com/awesome-selfhosted/awesome-selfhosted): The one list of lists worth keeping: things to run at home.
- [x] [post-mortems](https://github.com/danluu/post-mortems): Read how other people's systems failed.
- [x] [build-your-own-x](https://github.com/codecrafters-io/build-your-own-x): Pick something you use and build a small version.

### Blogs, Podcasts, Videos

- [x] [Brendan Gregg's Blog](http://www.brendangregg.com/): The place to start on performance.
- [x] [Brian Krebs](https://krebsonsecurity.com/): Reporting on real online crime.
- [x] [The Grymoire](http://www.grymoire.com/): Clear, thorough guides to `sed`, `awk` and `grep`.
- [x] [Darknet Diaries](https://darknetdiaries.com/): True stories from the darker side of the internet, as a podcast.

### Hacking and penetration testing

- [x] [Burp Suite](https://portswigger.net/burp): Watch and change web traffic between a browser and an app you may test.
- [x] [mitmproxy](https://mitmproxy.org/): The same idea, in the terminal and scriptable in Python.
- [x] [hashcat](https://hashcat.net/hashcat/): See how quickly weak passwords fall. Use only your own hashes.
- [x] [Ghidra](https://github.com/NationalSecurityAgency/ghidra): Read what a compiled program does.
- [x] [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/): Short, practical advice on securing each part of an app.
- [x] [GTFOBins](https://gtfobins.github.io/): See why some programs should never be run with `sudo`.
- [x] [SecLists](https://github.com/danielmiessler/SecLists): Word lists for testing your own systems.
- [x] [OWASP Juice Shop Project](https://owasp.org/www-project-juice-shop/): A broken shop to attack safely on your own machine.
- [x] [vulhub](https://github.com/vulhub/vulhub): Start a vulnerable service in a container and learn from it.
- [x] [picoCTF](https://picoctf.org/): Beginner security puzzles, free.
- [x] [TryHackMe](https://tryhackme.com/): Guided security lessons with machines to practise on.
- [x] [OverTheWire](http://overthewire.org/wargames/): Learn the command line and security as a game, over SSH.
- [x] [contained.af](https://contained.af/): Learn container limits by trying to escape them.
- [x] [Cryptopals](https://cryptopals.com/): Learn cryptography by breaking it.

### Your daily knowledge and news


### Other Cheat Sheets

- [x] [OpenSSL Certificate Authority](https://jamielinux.com/docs/openssl-certificate-authority/): Build your own certificate authority to see how trust works.
- [x] [os-tutorial](https://github.com/cfenollosa/os-tutorial): Write a tiny operating system from nothing.
- [x] [Write your Own Virtual Machine](https://justinmeiners.github.io/lc3-vm/): Write a virtual machine in an afternoon.

## Close calls

- [ ] [z](https://github.com/rupa/z): Jumps to folders you visit often. Last changed in June 2024.
- [ ] [nnn](https://github.com/jarun/nnn): File manager in the terminal. Overlaps with plain commands.
- [ ] [emacs](https://www.gnu.org/software/emacs/): A whole way of working. Keep it only if you use it.
- [ ] [neovim](https://neovim.io/): Overlaps with Vim. Keep whichever one you use.
- [ ] [masscan](https://github.com/robertdavidgraham/masscan): Scans huge ranges quickly. Too much for a home network.
- [ ] [Termshark](https://termshark.io/): Friendlier than tshark, but a third tool for one job.
- [ ] [Valgrind](http://www.valgrind.org/): Only useful if you write C or C++.
- [ ] [Security Headers](https://securityheaders.com/): Overlaps with the Mozilla check.
- [ ] [DNSdumpster](https://dnsdumpster.com/): Maps a domain's public records. Overlaps with crt.sh.
- [ ] [VirusTotal](https://www.virustotal.com/gui/home/upload): Useful, but files you upload are shared with others.
- [ ] [privacyguides.org](https://www.privacyguides.org/): Good advice, outside the main topics.
- [ ] [Tails](https://tails.boum.org/): Private system on a USB stick, outside the main topics.
- [ ] [Qubes OS](https://www.qubes-os.org): Strong isolation, needs a dedicated machine.
- [ ] [ctop](https://github.com/bcicen/ctop): Handy container monitor. Last changed in July 2024.
- [ ] [Harbor](https://goharbor.io/): Your own image registry. Only worth it for a team.
- [ ] [Nginx Admin's Handbook](https://github.com/trimstray/nginx-admins-handbook): Deep and well made. Last changed in November 2024.
- [ ] [free-programming-books](https://github.com/EbookFoundation/free-programming-books): A list of lists, but a very large one.
- [ ] [Scott Helme](https://scotthelme.co.uk/): Good on web security headers.
- [ ] [Bruce Schneier](https://www.schneier.com/): Security and policy, more essays than how-to.
- [ ] [Risky Business](https://risky.biz/netcasts/risky-business/): Weekly security news podcast.
- [ ] [Metasploit](https://www.metasploit.com/): Strong tool, easy to misuse. Keep it if security is a main topic.
- [ ] [sqlmap](http://sqlmap.org/): Strong tool, easy to misuse. Keep it if security is a main topic.
- [ ] [Hack The Box](https://www.hackthebox.eu/): Harder than TryHackMe, with the same idea.
- [ ] [Root Me](https://www.root-me.org/?lang=en): Many challenges. Overlaps with the other practice sites.
- [ ] [Changelog](https://changelog.com/): Developer news and podcasts.
- [ ] [littleosbook](https://littleosbook.github.io/): Overlaps with the operating system tutorial.
