# Security

After this chapter you can check a machine for common weak spots, protect your own accounts and files, and practise attacks where they do no harm.

[Back to the book](../README.md)

## Picks

### Tools

- [KeePassXC](https://keepassxc.org/): keep passwords in one encrypted file that you control.
- [Bitwarden](https://bitwarden.com/): keep passwords in sync across devices.
- [Signal](https://www.signal.org/): private messages and calls.
- [Have I Been Pwned](https://haveibeenpwned.com/): find out whether your email address was in a data breach.
- [Lynis](https://cisofy.com/lynis/): audit a Linux machine and get a list of things to tighten.
- [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks/): step-by-step hardening lists for most systems.
- [dnstwist](https://github.com/elceef/dnstwist): find lookalike versions of a domain you own.
- [Shodan](https://www.shodan.io/): see what your own public address shows to the internet.
- [CVE](https://www.cve.org/): look up what a CVE number refers to.
- [Burp Suite](https://portswigger.net/burp): watch and change web traffic between a browser and an app you may test.
- [mitmproxy](https://mitmproxy.org/): the same idea, in the terminal and scriptable in Python.
- [hashcat](https://hashcat.net/hashcat/): see how quickly weak passwords fall. Use only your own hashes.
- [SecLists](https://github.com/danielmiessler/SecLists): word lists for testing your own systems.
- [Ghidra](https://github.com/NationalSecurityAgency/ghidra): read what a compiled program does.
- [Kali Linux](https://www.kali.org/): a ready-made system for practising security tools in a virtual machine.
- [OpenBSD](https://www.openbsd.org/): a small, careful system whose manuals are worth reading on any Unix.

### Practice and reading

- [OWASP Juice Shop](https://owasp.org/www-project-juice-shop/): a broken shop to attack safely on your own machine.
- [Vulhub](https://github.com/vulhub/vulhub): start a vulnerable service in a container and learn from it.
- [OverTheWire](http://overthewire.org/wargames/): learn the command line and security as a game, over SSH.
- [picoCTF](https://picoctf.org/): beginner security puzzles, free.
- [TryHackMe](https://tryhackme.com/): guided security lessons with machines to practise on.
- [Cryptopals](https://cryptopals.com/): learn cryptography by breaking it.
- [GTFOBins](https://gtfobins.github.io/): see why some programs should never be run with `sudo`.
- [OWASP cheat sheets](https://cheatsheetseries.owasp.org/): short, practical advice on securing each part of an app.
- [OWASP web testing guide](https://github.com/OWASP/wstg): a full method for testing web apps you may test.
- [Krebs on Security](https://krebsonsecurity.com/): reporting on real online crime.
- [Darknet Diaries](https://darknetdiaries.com/): true stories from the darker side of the internet, as a podcast.

## Commands

These are for bash. They were run on Ubuntu 24.04 with bash 5.2. The exercises, and the commands that differ on a Mac, were also run on macOS 27. The commands there that need `sudo` were not tried. Commands that need the internet, another machine or an extra tool have not been tested. Test only systems that are yours, or that you have written permission to test.

### Check a machine

#### A full audit with advice

```bash
sudo lynis audit system
```

#### Programs that run with someone else's rights

```bash
sudo find / -xdev -type f \( -perm -4000 -o -perm -2000 \) -exec ls -l {} +
```

Look up any name you don't expect in [GTFOBins](https://gtfobins.github.io/).

#### Files that anyone can change

```bash
sudo find / -xdev -type f -perm -0002
```

#### Failed logins over SSH

```bash
sudo journalctl -u ssh --since today | grep "Failed password"
```

The service is called `sshd` on some systems.

On a Mac:

```bash
log show --last 1d --predicate 'process BEGINSWITH "sshd"' | grep -i failed
```

#### Weak settings on an SSH server

```bash
ssh-audit 127.0.0.1
```

### Protect your own things

#### A strong random password

```bash
openssl rand -base64 24
```

#### Has this password been leaked?

```bash
read -rs PASSWORD
HASH=$(printf %s "$PASSWORD" | shasum | cut -c 1-40 | tr a-f A-F)
curl -s "https://api.pwnedpasswords.com/range/${HASH:0:5}" | grep "${HASH:5}" || echo "not found"
```

Only the first five characters of the fingerprint leave your machine. The number after the colon is how often the password was seen.

#### Encrypt a file with a password

```bash
gpg -c notes.txt
gpg -o notes.txt -d notes.txt.gpg
```

The first command makes `notes.txt.gpg` and leaves the original in place.

#### Check a download against its published fingerprint

```bash
shasum -a 256 -c SHA256SUMS --ignore-missing
```

#### Delete a file so that it is hard to recover

**Warning:** there is no way back from this. On SSDs and some file systems old copies can survive, so full disk encryption is the better protection.

```bash
shred -u secret.txt
```

This is only for Linux. On a Mac, turn on FileVault, which encrypts the whole disk.

### Look for leaked secrets

#### A word anywhere in a project's history

```bash
git log -p --all -S 'password'
```

#### Files that look like keys

```bash
grep -rlE -e '-----BEGIN [A-Z ]*PRIVATE KEY-----' .
```

## Exercises

Run `bash` first if your terminal uses another shell, and stay in one window for the whole exercise. When you finish one, clean up with:

```bash
cd ~ && rm -rf -- "${LAB:?}"
```

### 1. Spot the changed file

**Goal:** You will have detected tampering that you can't see by looking at sizes or dates.

**Set up**

```bash
LAB=$(mktemp -d) && cd "$LAB"
for name in login pay search help; do echo "code for $name v1" > "$name.sh"; done
touch -t 202601010000 ./*.sh
```

**Try it:** Record a fingerprint of every script in `known-good.txt`. Then run this, which changes one file at random and hides its tracks:

```bash
victim=$(ls ./*.sh | sort -R | head -n 1); perl -pi -e 's/v1/v2/' "$victim"; touch -t 202601010000 "$victim"; unset victim
```

Use your fingerprints to name the file that changed.

**Check yourself**

```bash
grep -l v2 ./*.sh
```

This prints the same file that you found.

<details>
<summary>Answer</summary>

Before the change:

```bash
shasum -a 256 ./*.sh > known-good.txt
```

After it:

```bash
shasum -a 256 -c known-good.txt | grep -v OK
```

The size and the date are the same, but one changed character gives a completely different fingerprint.

</details>

**Go further:** whoever changed the file could also replace `known-good.txt`. Think of two places to keep it where they could not.

### 2. Crack your own password

**Goal:** You will have seen why a common password falls in seconds, and what slows an attacker down.

**Set up:** this picks a secret password from a short list and keeps only its fingerprint.

```bash
LAB=$(mktemp -d) && cd "$LAB"
printf '%s\n' 123456 password qwerty dragon letmein monkey sunshine iloveyou football admin > words.txt
sort -R words.txt | head -n 1 | tr -d '\n' | shasum -a 256 | cut -d ' ' -f 1 > stolen.txt
```

**Try it:** `stolen.txt` holds a fingerprint, and it can't be turned back into the password. Find the password anyway, using `words.txt`. Store it in a variable called `GUESS`.

**Check yourself**

```bash
printf %s "$GUESS" | shasum -a 256 | cut -d ' ' -f 1 | diff - stolen.txt && echo "cracked"
```

```text
cracked
```

<details>
<summary>Answer</summary>

```bash
while read -r word; do
  hash=$(printf %s "$word" | shasum -a 256 | cut -d ' ' -f 1)
  [ "$hash" = "$(cat stolen.txt)" ] && GUESS=$word
done < words.txt
echo "$GUESS"
```

You never reverse the fingerprint. You make a fingerprint of every guess and compare. Real attackers do the same with billions of guesses.

</details>

**Go further:** on a Mac, run `brew install openssl` first. Run `time openssl passwd -6 password` and compare it with `time printf %s password | shasum -a 256`. Good systems store the slow kind, with a random part added to each password.

### 3. Find a password in Git history

**Goal:** You will have recovered a secret that someone thought they had deleted.

**Set up**

```bash
LAB=$(mktemp -d) && cd "$LAB"
git init -q . && git config user.name lab && git config user.email lab@example.com
echo 'db_password=blue-otter-42' > config.ini && git add . && git commit -qm "Add config"
echo 'db_password=${DB_PASSWORD}' > config.ini && git commit -qam "Remove password"
echo 'Setup notes' > README.md && git add . && git commit -qm "Add notes"
```

**Try it:** `config.ini` looks clean now. Find the password that was in it, and the commit that added it.

**Check yourself:** the password is `blue-otter-42`, and the commit is called "Add config".

<details>
<summary>Answer</summary>

```bash
git log --oneline -- config.ini
git log -p -- config.ini | grep '^[-+]db_password'
```

Git keeps every version. If this happens to you, change the password first. Rewriting history comes second, because someone may already have a copy.

</details>

**Go further:** find it with `git log -S`, as if you only knew part of the password and not the file.
