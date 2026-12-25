# Certificates and encryption

After this chapter you can read a certificate, make your own, and work out why a browser refuses one.

[Back to the book](../README.md)

## Picks

### Tools

- [OpenSSL](https://www.openssl.org/): make, read and convert keys and certificates.
- [testssl.sh](https://github.com/drwetter/testssl.sh): check a server's TLS setup without sending its name to a website.
- [Certbot](https://github.com/certbot/certbot): get free certificates from Let's Encrypt and renew them.
- [mkcert](https://github.com/FiloSottile/mkcert): get trusted HTTPS on your own machine while you develop.
- [SSL Labs server test](https://www.ssllabs.com/ssltest/): grade the HTTPS setup of a public site.
- [badssl.com](https://badssl.com/): test how a program reacts to broken certificates.
- [crt.sh](https://crt.sh/): list every public certificate issued for a domain.

### Learn more

- [The illustrated TLS connection](https://tls.ulfheim.net/): a TLS connection, byte by byte.
- [Certificates and PKI](https://smallstep.com/blog/everything-pki.html): certificates explained from the start.
- [OpenSSL certificate authority](https://jamielinux.com/docs/openssl-certificate-authority/): build your own certificate authority to see how trust works.

## Commands

These are for bash. They were run on Ubuntu 24.04 with bash 5.2. The exercises, and the commands that differ on a Mac, were also run on macOS 27. Commands that need the internet, another machine or an extra tool have not been tested. They use OpenSSL 3. A Mac comes with LibreSSL under the same name, which lacks some options, so run `brew install openssl` first and check that `openssl version` says OpenSSL.

### Look at a site

#### The certificate a site sends

```bash
openssl s_client -connect example.com:443 -servername example.com < /dev/null 2> /dev/null | openssl x509 -noout -subject -issuer -dates
```

`-servername` matters because one address often serves many names.

#### Does a site still accept an old version?

```bash
openssl s_client -connect example.com:443 -tls1_1 < /dev/null
```

A handshake error is good news here. Your own OpenSSL may also refuse to try.

#### Every certificate in the chain

```bash
openssl s_client -connect example.com:443 -servername example.com -showcerts < /dev/null
```

### Read a file

#### What is in a certificate

```bash
openssl x509 -in site.crt -noout -text
```

#### Only the names it covers

```bash
openssl x509 -in site.crt -noout -text | grep -A 1 "Alternative Name"
```

Browsers check these names and ignore the older "common name".

#### Does it expire in the next 30 days?

```bash
openssl x509 -in site.crt -noout -checkend 2592000
```

The number is in seconds.

#### Do the key and the certificate belong together?

```bash
openssl pkey -in site.key -pubout | openssl sha256
openssl x509 -in site.crt -noout -pubkey | openssl sha256
```

They match if both lines are the same. This works for every kind of key.

#### Is it signed by the authority you expect?

```bash
openssl verify -CAfile ca.crt site.crt
```

### Make something

#### A private key

```bash
openssl genpkey -algorithm EC -pkeyopt ec_paramgen_curve:P-256 -out site.key
```

For an RSA key, use `openssl genrsa -out site.key 2048`.

#### A certificate for testing

```bash
openssl req -x509 -newkey rsa:2048 -nodes -keyout site.key -out site.crt -days 30 -subj "/CN=localhost" -addext "subjectAltName=DNS:localhost,IP:127.0.0.1"
```

`-nodes` leaves the key without a password, so keep it to test machines.

#### A request to send to an authority

```bash
openssl req -new -key site.key -out site.csr -subj "/CN=example.com" -addext "subjectAltName=DNS:example.com,DNS:www.example.com"
openssl req -in site.csr -noout -text
```

The second command lets you check the names before you send it.

#### A free certificate from Let's Encrypt

```bash
sudo certbot certonly -d example.com -d www.example.com
```

A name such as `*.example.com` also needs `--manual --preferred-challenges=dns`.

### Convert

#### Between text and binary

```bash
openssl x509 -in site.crt -outform der -out site.der
openssl x509 -in site.der -inform der -out site.pem
```

#### Unpack a .pfx file

```bash
openssl pkcs12 -in site.pfx -nocerts -nodes -out site.key
openssl pkcs12 -in site.pfx -nokeys -out site.crt
```

#### Add a password to a key, or remove it

```bash
openssl pkey -in site.key -aes256 -out locked.key
openssl pkey -in locked.key -out site.key
```

## Exercises

Run `bash` first if your terminal uses another shell, and stay in one window for the whole exercise. When you finish one, clean up with:

```bash
cd ~ && rm -rf -- "${LAB:?}"
```

All keys here are throwaway.

### 1. Match a certificate to its key

**Goal:** You will have worked out which of two keys belongs to a certificate.

**Set up**

```bash
LAB=$(mktemp -d) && cd "$LAB"
openssl genrsa -out key-a.pem 2048 2> /dev/null
openssl genrsa -out key-b.pem 2048 2> /dev/null
openssl req -x509 -new -key key-b.pem -subj "/CN=lab.example" -days 1 -out site.crt
```

**Try it:** Test each key against `site.crt`, and print the name of the one that matches.

**Check yourself:** your command prints

```text
key-b.pem
```

<details>
<summary>Answer</summary>

```bash
want=$(openssl x509 -in site.crt -noout -pubkey)
for key in key-a.pem key-b.pem; do
  [ "$(openssl pkey -in "$key" -pubout)" = "$want" ] && echo "$key"
done
```

A certificate carries the public half of its key. If a private key produces the same public half, they belong together.

</details>

**Go further:** change the set up to use `EC` keys and check that your answer still works.

### 2. Find the one about to expire

**Goal:** You will have written a check that warns you before a certificate runs out.

**Set up**

```bash
LAB=$(mktemp -d) && cd "$LAB"
for pair in shop:90 blog:12 mail:400 wiki:25; do
  openssl req -x509 -newkey rsa:2048 -nodes -keyout /dev/null -subj "/CN=${pair%:*}.example" -days "${pair#*:}" -out "${pair%:*}.crt" 2> /dev/null
done
```

**Try it:** Print the file names of the certificates that expire in the next 30 days.

**Check yourself:** your command prints

```text
blog.crt
wiki.crt
```

<details>
<summary>Answer</summary>

```bash
for cert in *.crt; do
  openssl x509 -in "$cert" -noout -checkend $((30 * 24 * 60 * 60)) > /dev/null || echo "$cert"
done
```

`-checkend` fails when the certificate will have expired by then, so `||` prints the name.

</details>

**Go further:** print the expiry date next to each name.

### 3. Become your own authority

**Goal:** You will have signed a certificate yourself and made `curl` trust it.

**Set up**

```bash
LAB=$(mktemp -d) && cd "$LAB"
cat > server.py << 'EOF'
import http.server, ssl
context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
context.load_cert_chain("site.crt", "site.key")
server = http.server.HTTPServer(("127.0.0.1", 8443), http.server.SimpleHTTPRequestHandler)
server.socket = context.wrap_socket(server.socket, server_side=True)
server.serve_forever()
EOF
echo "hello over TLS" > hello.txt
```

**Try it:** Make an authority (`ca.key` and `ca.crt`). Use it to sign a certificate for `localhost` (`site.key` and `site.crt`). Then start `python3 server.py` in the background, and store its process number in `SERVER_PID`.

**Check yourself**

```bash
curl -s https://localhost:8443/hello.txt || echo "not trusted"
curl -s --cacert ca.crt https://localhost:8443/hello.txt
```

```text
not trusted
hello over TLS
```

<details>
<summary>Answer</summary>

```bash
openssl req -x509 -newkey rsa:2048 -nodes -keyout ca.key -out ca.crt -days 30 -subj "/CN=My lab authority" -addext "basicConstraints=critical,CA:TRUE" 2> /dev/null
openssl req -newkey rsa:2048 -nodes -keyout site.key -out site.csr -subj "/CN=localhost" 2> /dev/null
openssl x509 -req -in site.csr -CA ca.crt -CAkey ca.key -CAcreateserial -days 30 -out site.crt -extfile <(echo "subjectAltName=DNS:localhost") 2> /dev/null
python3 server.py > /dev/null 2>&1 &
SERVER_PID=$!
sleep 1
```

The first command makes the authority, the second makes a key and a request, and the third signs the request. Nothing on your system trusts the new authority until you say so with `--cacert`.

</details>

Before you clean up, run `kill "$SERVER_PID"`.

**Go further:** sign a certificate for the wrong name, such as `other.example`, and read what `curl` says about it.
