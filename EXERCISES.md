# Exercises

Every hands-on task in the book. Each one works in its own temporary folder and takes five to fifteen minutes. The answer is folded away until you want it.

They were run on Ubuntu 24.04 with bash 5.2, and have not been tried on a Mac.

## Command line

- [Separate the good news from the bad](chapters/command-line.md#1-separate-the-good-news-from-the-bad): split one command's output into results, errors and a full log.
- [Survive file names with spaces](chapters/command-line.md#2-survive-file-names-with-spaces): fixed a script that breaks on ordinary file names.
- [Leave a job running and come back to it](chapters/command-line.md#3-leave-a-job-running-and-come-back-to-it): started a job in tmux, walked away, and returned to find it still going. Needs tmux.
- [Clean up a messy PATH](chapters/command-line.md#4-clean-up-a-messy-path): removed the repeats from a list without changing its order.
- [Delete everything except your notes](chapters/command-line.md#5-delete-everything-except-your-notes): deleted by exception, after checking the list first.

## Files and text

- [Find what changed in the last hour](chapters/files-and-text.md#1-find-what-changed-in-the-last-hour): fixed a well-known command that quietly finds nothing.
- [Find the busiest visitor and the errors](chapters/files-and-text.md#2-find-the-busiest-visitor-and-the-errors): answered two questions from a web server log.
- [Read a config without the comments](chapters/files-and-text.md#3-read-a-config-without-the-comments): backed up a settings file and shown only the lines that count.
- [Find duplicate photos](chapters/files-and-text.md#4-find-duplicate-photos): found identical files that have different names.
- [Rename a word across a project](chapters/files-and-text.md#5-rename-a-word-across-a-project): changed a word in every file of a project without damaging its Git data.

## Processes and performance

- [Find out who is using a port](chapters/processes.md#1-find-out-who-is-using-a-port): found an unknown program by its port and stopped it politely. Needs lsof, python3.
- [Ask a failing program what it wants](chapters/processes.md#2-ask-a-failing-program-what-it-wants): used `strace` to fix a program that gives a useless error. Needs strace.
- [Get back space from a deleted file](chapters/processes.md#3-get-back-space-from-a-deleted-file): found a file that is gone from the folder but still fills the disk. Needs lsof.

## Networking

- [Send a file by hand](chapters/networking.md#1-send-a-file-by-hand): moved a file through a network connection and proved that it arrived whole. Needs nc.
- [Scan your own machine](chapters/networking.md#2-scan-your-own-machine): found hidden services with a port scan. Needs nmap, python3.
- [Catch a DNS question](chapters/networking.md#3-catch-a-dns-question): seen the actual bytes your machine sends to look up a name. Needs nc, dig.
- [Open a door to a hidden service](chapters/networking.md#4-open-a-door-to-a-hidden-service): reached a program that has no port at all. Needs nc, socat.

## Web servers and requests

- [Follow the trail](chapters/web.md#1-follow-the-trail): tracked a chain of redirects to its end. Needs python3.
- [Find the slow page](chapters/web.md#2-find-the-slow-page): measured a site and found the page that holds it up. Needs python3.
- [Talk to an API](chapters/web.md#3-talk-to-an-api): sent data to a program over HTTP and used its complaints to get it right. Needs python3.

## Certificates and encryption

- [Match a certificate to its key](chapters/certificates.md#1-match-a-certificate-to-its-key): worked out which of two keys belongs to a certificate. Needs openssl.
- [Find the one about to expire](chapters/certificates.md#2-find-the-one-about-to-expire): written a check that warns you before a certificate runs out. Needs openssl.
- [Become your own authority](chapters/certificates.md#3-become-your-own-authority): signed a certificate yourself and made `curl` trust it. Needs openssl, python3.

## Containers

- [Lose a file, then keep one](chapters/containers.md#1-lose-a-file-then-keep-one): seen what a container forgets and how to make it remember. Needs Docker.
- [Run out of memory on purpose](chapters/containers.md#2-run-out-of-memory-on-purpose): recognized a container that was killed for using too much memory. Needs Docker.
- [Make a slow build fast](chapters/containers.md#3-make-a-slow-build-fast): reordered a Dockerfile so that a small change no longer costs you a full rebuild. Needs Docker.

## Security

- [Spot the changed file](chapters/security.md#1-spot-the-changed-file): detected tampering that you can't see by looking at sizes or dates.
- [Crack your own password](chapters/security.md#2-crack-your-own-password): seen why a common password falls in seconds, and what slows an attacker down.
- [Find a password in Git history](chapters/security.md#3-find-a-password-in-git-history): recovered a secret that someone thought they had deleted. Needs git.

## Build your own

- [A database in ten lines](chapters/build-your-own.md#1-a-database-in-ten-lines): built a store that remembers values and survives a restart.
- [A web server from a plain connection](chapters/build-your-own.md#2-a-web-server-from-a-plain-connection): answered a real browser without using any web library. Needs python3.
- [A shell of your own](chapters/build-your-own.md#3-a-shell-of-your-own): written a program that starts other programs, which is all a shell does. Needs python3.
