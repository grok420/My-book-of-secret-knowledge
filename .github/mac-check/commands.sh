# the commands the chapters give for a Mac, or say work on both
T=$(mktemp -d); cd "$T"; r(){ echo "\$ $1"; bash -c "$1" 2>&1 </dev/null | head -${2:-5}; echo "  -> ${PIPESTATUS[0]}"; }
lim(){ perl -e 'alarm shift; exec @ARGV' "$@"; }; export -f lim
bash --version | head -1; sw_vers; openssl version; /usr/bin/openssl version
mkdir -p a project/.git project/node_modules src; echo x>a/1; cp a/1 a/2; printf 'a  \nstaging  \n'>app.conf; cp app.conf notes.txt; echo hi>project/m; echo q>project/.git/c
r "seq -f 'part-%02g' 1 3 10"; r "type -a echo"; r "script -q -r s.log echo recorded; script -p s.log"
r "find . -type f -exec ls -lt {} + | head"; r "find . -type f -size +20M"; r "du -h -d 1 . | sort -rh | head"; r "find . -type f -exec shasum {} + | sort | awk 'seen[\$1]++'"
r "sed -i.bak 's/staging/production/g' app.conf; cat app.conf"; r "perl -pi -e 's/[ \t]+\$//' notes.txt; cat -e notes.txt"; r "paste -sd' ' notes.txt"; r "cat -s notes.txt"
r 'tar -czf "b-$(date +%F).tar.gz" --exclude=node_modules --exclude=.git project; tar -tzf b-*'; r "rsync -av --dry-run project/ copy/"
r "printf 'server {\n listen 80;\n}\nother\n' | awk '/server \{/,/\}/'"
r "ps -ef | tail -2"; python3 -m http.server 8000 --bind 127.0.0.1 >/dev/null 2>&1 & export PID=$!; sleep 2
r "pgrep -fl python | cut -c1-150"; r "ps -eo user= | sort | uniq -c | sort -rn"; r 'top -l 1 -pid "$(pgrep -f http.server|head -1)" | tail -2'; r 'lsof -a -p "$PID" -d cwd,txt'; r "who -b"; r "tail -f app.conf >/dev/null & sleep 1; lsof app.conf; kill \$!"
r "nice -n 19 true"; r "top -l 2 -n 5 -o cpu | tail -6"; r "memory_pressure | tail -n 1"; r "iostat -d -w 1 -c 2"
r "(sleep 2; cat notes.txt >/dev/null)& sudo perl -e 'alarm 5; exec @ARGV' fs_usage -w -f pathname cat | grep notes.txt"
r "(sleep 2; echo hi>src/f)& lim 5 fswatch -o src | while read -r; do echo changed; done"
r "ifconfig | grep 'inet '"; r "sudo lsof -nP -iTCP -sTCP:LISTEN" 3; r "bash -c '</dev/tcp/127.0.0.1/8000' && echo open || echo closed"; r "nc -vz -w 2 127.0.0.1 8000"
r "(sleep 2; curl -s 127.0.0.1:8000/ >/dev/null)& sudo tcpdump -ni lo0 -A -c 6 port 8000 | grep GET"; r "(sleep 2; curl -s 127.0.0.1:8000/ >/dev/null)& sudo tcpdump -ni any -c 3 port 8000"
mkdir rx; (cd rx; nc -d -l 5000 | tar -xzf -)& sleep 1; r "tar -czf - project | nc 127.0.0.1 5000"; sleep 1; ls rx
r "dig +short example.com"; r "dig +trace example.com" 3; r "whois -h whois.radb.net -- '-i origin AS32934' | awk '/^route:/ {print \$2}'" 3; r "curl -s https://icanhazip.com | wc -c"; r "nc -vz -w 2 github.com 22"
r "curl -s -o /dev/null -w 'dns %{time_namelookup}  connect %{time_connect}  first byte %{time_starttransfer}  total %{time_total}\n' https://example.com"; r "curl -s --json '{\"a\":1}' http://127.0.0.1:8000/ -o /dev/null -w '%{http_code}'"
r "openssl req -x509 -newkey rsa:2048 -nodes -keyout site.key -out site.crt -days 30 -subj /CN=localhost -addext 'subjectAltName=DNS:localhost,IP:127.0.0.1' 2>/dev/null; openssl x509 -in site.crt -noout -text | grep -A 1 'Alternative Name'"
r "openssl s_client -connect example.com:443 -servername example.com < /dev/null 2> /dev/null | openssl x509 -noout -subject -issuer -dates"
r "sudo find /usr/bin -xdev -type f \( -perm -4000 -o -perm -2000 \) -exec ls -l {} +" 2; r "find . -type f -perm -0002"
r "sudo log show --last 5m --predicate 'process BEGINSWITH \"sshd\"' | grep -i failed"
r 'PASSWORD=password; HASH=$(printf %s "$PASSWORD" | shasum | cut -c 1-40 | tr a-f A-F); curl -s "https://api.pwnedpasswords.com/range/${HASH:0:5}" | grep "${HASH:5}"'
r "shasum -a 256 notes.txt > SHA256SUMS; echo '$(printf '0%.0s' {1..64})  nofile' >> SHA256SUMS; shasum -a 256 -c SHA256SUMS --ignore-missing"
r "hexdump -C /bin/ls | head -1"; r "file /bin/ls"; r "objdump -d /bin/ls | head -8"; printf 'int main(void){return 42;}\n'>hello.c; r "cc -O1 -S -o - hello.c"; r "time openssl passwd -6 password"
kill $(jobs -p) 2>/dev/null; exit 0
