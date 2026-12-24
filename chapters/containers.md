# Containers

After this chapter you can run a program in a container, build your own image, and limit what a container can do to your machine.

[Back to the book](../README.md)

## Picks

### Tools

- [Moby](https://github.com/moby/moby): the open source project behind Docker.
- [Portainer](https://github.com/portainer/portainer): manage containers from a browser.
- [Traefik](https://traefik.io/): route web traffic to containers as they come and go.
- [Trivy](https://github.com/aquasecurity/trivy): scan a container image for known holes.
- [Docker Bench for Security](https://github.com/docker/docker-bench-security): check a Docker host against common good practice.
- [Hadolint](https://github.com/hadolint/hadolint): catch mistakes in a Dockerfile.

### Learn more

- [Docker cheat sheet](https://github.com/wsargent/docker-cheat-sheet): Docker commands grouped by job.
- [contained.af](https://contained.af/): learn container limits by trying to escape them.
- [Kubernetes the hard way](https://github.com/kelseyhightower/kubernetes-the-hard-way): build a cluster by hand once, so you know what the tools hide.

## Commands

These are for Docker. They were run on Ubuntu 24.04 with Docker 29, and have not been tried on a Mac or in Docker Desktop. The ones that use `nginx`, Hadolint or Trivy have not been tested.

### Run something

#### A shell you can throw away

```bash
docker run --rm -it alpine:3.22 sh
```

`--rm` deletes the container when you leave it.

#### A program in the background

```bash
docker run -d --name web -p 127.0.0.1:8080:80 nginx:alpine
```

The address in front of the port keeps it on your own machine. With only `8080:80`, other machines can reach it too.

#### A folder of yours inside a container

```bash
docker run --rm -v "$PWD":/work -w /work alpine:3.22 ls
```

Add `:ro` after `/work` in the `-v` part to stop the container from changing your files.

### See what is happening

#### What is running, and what has stopped

```bash
docker ps -a
```

#### What it printed

```bash
docker logs -f --tail 50 web
```

#### A shell in a running container

```bash
docker exec -it web sh
```

#### How much each one uses

```bash
docker stats --no-stream
```

#### One detail from a long description

```bash
docker inspect -f '{{.State.Status}} {{.State.ExitCode}}' web
```

#### A file from inside

```bash
docker cp web:/etc/nginx/nginx.conf .
```

### Limit it

#### Memory and processor

```bash
docker run --rm --memory 256m --cpus 0.5 alpine:3.22 echo "small"
```

#### No network, no writing, no special rights

```bash
docker run --rm --network none --read-only --cap-drop ALL --user 1000:1000 alpine:3.22 id
```

Start this strict, then loosen only what the program needs.

### Build an image

#### Build and name it

```bash
docker build -t my-app .
```

#### What each step added

```bash
docker history my-app
```

#### Check the Dockerfile and the result

```bash
docker run --rm -i hadolint/hadolint < Dockerfile
trivy image my-app
```

### Clean up

#### What takes up the space

```bash
docker system df
```

#### Stop and remove one container

```bash
docker rm -f web
```

#### Remove everything unused

**Warning:** this deletes every stopped container, unused network and leftover image. Add `--volumes` only if you are sure, because that deletes stored data as well.

```bash
docker system prune
```

## Exercises

Run `bash` first if your terminal uses another shell, and stay in one window for the whole exercise. When you finish one, clean up with:

```bash
cd ~ && rm -rf -- "${LAB:?}"
```

You need Docker, and the first run downloads a small image.

### 1. Lose a file, then keep one

**Goal:** You will have seen what a container forgets and how to make it remember.

**Set up**

```bash
LAB=$(mktemp -d) && cd "$LAB"
docker pull -q alpine:3.22
```

**Try it:** Write a note to `/data/note.txt` in one container, then try to read it from a second one. It is gone. Now do it again with a volume called `lab-notes`, so that the second container can read the note.

**Check yourself**

```bash
docker run --rm -v lab-notes:/data alpine:3.22 cat /data/note.txt
```

This prints your note, from a container that never wrote it.

<details>
<summary>Answer</summary>

```bash
docker run --rm alpine:3.22 sh -c 'mkdir -p /data; echo "remember me" > /data/note.txt'
docker run --rm alpine:3.22 cat /data/note.txt
docker run --rm -v lab-notes:/data alpine:3.22 sh -c 'echo "remember me" > /data/note.txt'
```

Each container starts from a clean copy of the image. A volume lives outside all of them.

</details>

Before you clean up, run `docker volume rm lab-notes`.

**Go further:** use a folder in `$LAB` instead of a volume, and see who owns the file on your side.

### 2. Run out of memory on purpose

**Goal:** You will have recognized a container that was killed for using too much memory.

**Set up**

```bash
LAB=$(mktemp -d) && cd "$LAB"
docker run --name hungry --memory 32m --memory-swap 32m alpine:3.22 tail /dev/zero
```

`tail` tries to remember an endless line, so it keeps asking for more memory.

**Try it:** The container is dead and printed nothing. Find its exit code, and find proof that memory was the reason.

**Check yourself:** the exit code is `137`, and Docker says `true` for the memory question.

<details>
<summary>Answer</summary>

```bash
docker inspect -f '{{.State.ExitCode}} {{.State.OOMKilled}}' hungry
```

137 is 128 plus 9, and 9 is the number of the signal that `kill -9` sends. `OOMKilled` tells you that the system sent it, not a person.

</details>

Before you clean up, run `docker rm hungry`.

**Go further:** find out how much memory the same container needs to run `echo hello`.

### 3. Make a slow build fast

**Goal:** You will have reordered a Dockerfile so that a small change no longer costs you a full rebuild.

**Set up**

```bash
LAB=$(mktemp -d) && cd "$LAB"
echo 'echo version 1' > app.sh
echo 'some-library' > packages.txt
cat > Dockerfile << 'EOF'
FROM alpine:3.22
WORKDIR /app
COPY . .
RUN echo "installing $(cat packages.txt)" && sleep 8
CMD ["sh", "app.sh"]
EOF
docker build -q -t lab-app .
```

The `sleep` stands in for a slow install.

**Try it:** Change `version 1` to `version 2` in `app.sh` and build again. You wait eight seconds, although no package changed. Reorder the Dockerfile so that only a change to `packages.txt` causes the wait.

**Check yourself:** build once with your new Dockerfile. Then run this.

```bash
echo 'echo version 3' > app.sh
time docker build -q -t lab-app .
docker run --rm lab-app
```

The build takes a second or two, and the last line is `version 3`.

<details>
<summary>Answer</summary>

```bash
cat > Dockerfile << 'EOF'
FROM alpine:3.22
WORKDIR /app
COPY packages.txt .
RUN echo "installing $(cat packages.txt)" && sleep 8
COPY . .
CMD ["sh", "app.sh"]
EOF
docker build -q -t lab-app .
```

Docker reuses a step until something it depends on changes, and then redoes every step after it. Copy what rarely changes first.

</details>

Before you clean up, run `docker rmi lab-app`.

**Go further:** add a `.dockerignore` file, and prove that changing an ignored file does not cause any rebuild.
