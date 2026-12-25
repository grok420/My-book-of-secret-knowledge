<p align="center">
  <img src="static/img/my-book-of-secret-knowledge.png" width="800" alt="My Book of Secret Knowledge">
</p>

# My Book of Secret Knowledge

*Read it. Run it. Break it. Learn it.*

This is a book you use with a terminal open next to it. Each chapter gives you a short list of tools worth knowing, commands you can paste, and exercises that let you break things safely.

It is [Eric's](https://github.com/grok420) own reference for Linux, networking and security, shared as it is. If you learn by trying things, it may suit you too.

## Start here

1. Open [Command line](chapters/command-line.md) and try three of the commands.
2. Do its [first exercise](chapters/command-line.md#1-separate-the-good-news-from-the-bad). It takes about five minutes.
3. Pick your next one from the [list of exercises](EXERCISES.md).

## On a Mac

Do this once before the exercises. The first command installs Git, Python and a C compiler, and the second needs [Homebrew](https://brew.sh/).

```bash
xcode-select --install
brew install tmux jq nmap socat fswatch openssl
```

Then type `bash` whenever you open Terminal, because it starts in Zsh and the exercises are written for bash. The old bash that comes with a Mac is enough. Where a command differs on a Mac, the chapter shows the Mac version next to it. Most of the exercises have been run on a real Mac, and the [list of exercises](EXERCISES.md) names the ones that have not.

## Chapters

- [Command line](chapters/command-line.md): move around quickly, control output, and keep work running.
- [Files and text](chapters/files-and-text.md): find files, read logs, and change many files at once.
- [Processes and performance](chapters/processes.md): see what a machine is doing and what is in the way.
- [Networking](chapters/networking.md): test connections, look things up in DNS, watch traffic, and use SSH.
- [Web servers and requests](chapters/web.md): take a request apart and serve something yourself.
- [Certificates and encryption](chapters/certificates.md): read, make and fix certificates.
- [Containers](chapters/containers.md): run, build and limit them.
- [Security](chapters/security.md): check a machine, protect your things, and practise attacks safely.
- [Build your own](chapters/build-your-own.md): write a small database, web server and shell.

## Contributing

Corrections and suggestions are welcome as pull requests. Read the [contributing guide](.github/CONTRIBUTING.md) first.

## Credits

This book is based on [The Book of Secret Knowledge](https://github.com/trimstray/the-book-of-secret-knowledge) by [trimstray](https://github.com/trimstray) and its [contributors](https://github.com/trimstray/the-book-of-secret-knowledge/graphs/contributors), who collected and wrote the material it starts from. The original is under the MIT License, and its notice is kept in [LICENSE.md](LICENSE.md). This version is maintained separately and is not endorsed by the original author.
