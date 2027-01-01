---
title: Three teams of local agents built the same tool. All had green tests. Two were wrong.
date: 2026-12-31
type: how-to
summary: How to run Microsoft's Agensh 1.6 on Bazzite-DX in a container, with a local model and no cloud login, and what five runs of it showed. Agensh runs a team of coding agents as your own user without asking permission. I gave the same brief to three teams of four. Each merged a tested tool. Two of them skip links in a real repository, and they share the same fault.
tags:
  - ai
  - agents
  - local llm
  - developer tools
  - open source
---

I gave four local agents a brief for a small tool: check the links in a folder
of Markdown files. They split the work, opened pull requests, appointed one of
themselves reviewer and merged a finished package in 6 minutes 36 seconds. It
had 69 tests, all passing.

![Gitea's pull request list for the first team's repository: 0 open, 4 closed. Four merged pull requests, by worker4, worker3, worker1 and worker2: two for the README, one for the core package, one for edge-case tests.](/agensh-run3-pull-requests.png)

Then I gave the same brief to a second team of four, and later to a third. They
merged 98 and 88 passing tests.

I pointed all three tools at the documentation of the harness that had run
them. It is 18 Markdown files with roughly 490 links, counted by matching `](`,
which also counts a few inside code blocks.

| | Links found | Reported broken |
|---|---|---|
| First team's tool | 400 | 0 |
| Second team's tool | 488 | 1 |
| Third team's tool | 450 | 0 |

**Two of the three tools miss links and say the folder is clean.** The first
misses about 90. In the longest file it sees links on 37 of the 81 lines that
have one. Every test passes in all three, and a small hand-made case of mine
passed in all three too. Only a long real document showed the fault, and it is
the same fault in both tools.

No cloud model was involved in any of it. The agents ran on a graphics card
under my desk, inside a container that cannot see my home directory. The
harness is Microsoft's Agensh. I sent it two fixes earlier this month, and the
[1.6 release notes](https://github.com/microsoft/Agensh/releases/tag/v1.6) list
both under "Fixed". This post is how to set 1.6 up on Bazzite-DX, and what five
runs of it showed.

## Agensh on Bazzite-DX, and why it goes in a container

[Agensh](https://github.com/microsoft/Agensh) is a harness for teams of coding
agents. There is no orchestrator. Each worker claims a part of the task on a
shared board, does it on a branch, opens a pull request in a shared Gitea, and
a teammate reviews and merges it. The paper scales that to 1,024 agents on
benchmarks.

The setup comes first. The three link checkers and their shared fault come
back under [Green tests, wrong tool](#green-tests-wrong-tool).

Release 1.6 made it something you can run on your own machine: it installs
under your home directory with no root and no Docker, and a team is a set of
ordinary processes.

Those processes run as you, without asking for permission. The guide does not
hide it:

> It works in its own checkout under `~/.agensh/runs/` and is told to change
> nothing else, but nothing enforces that: a team can do on your system what
> you can.

On my machine "what you can" covers SSH keys, a signed-in browser and private
files. The guide's advice for a task that must be contained is to run the team
in a container, and it leaves the container to you. So that is the part I
built.

## The box

You need three things:

- **podman.** Bazzite-DX is an image-based Fedora and has it already.
- **A local model server** that speaks the OpenAI API and listens on the host's
  loopback address, such as llama.cpp's `llama-server` or llama-swap.
- **A graphics card that holds your model.** With Qwen4 35B-A3B at 4 bits and
  a 131,072-token window loaded, about 22 GB of a 24 GB RTX 4090 was in use.
  About half a gigabyte of that was the desktop.

The files come from the demo repository:

```bash
git clone https://github.com/Alberto-Codes/agensh-on-bazzite
cd agensh-on-bazzite
```

The container is Fedora 45 with Git, Python and pytest. This is the whole
Containerfile:

```dockerfile
FROM registry.fedoraproject.org/fedora:45
RUN dnf -y install git tar gzip xz curl which findutils procps-ng hostname \
    iproute less python3 python3-pytest && dnf clean all
ENV HOME=/home/agent
ENV PATH=/home/agent/.agensh/bin:/home/agent/.local/bin:/home/agent/.agensh/opt/node/bin:/usr/local/bin:/usr/bin
WORKDIR /home/agent
```

Its home is a podman volume, so nothing of mine is mounted.

```bash
podman build -t agensh-box .
podman volume create agensh-home
podman run -d --name agensh-box --network host --userns=keep-id \
    -v agensh-home:/home/agent:U agensh-box sleep infinity

podman exec agensh-box bash -lc '
    git clone --depth 1 --branch v1.6 https://github.com/microsoft/Agensh &&
    cd Agensh && ./install.sh --harness none &&
    npm install -g --prefix ~/.local @earendil-works/pi-coding-agent@1.8.0'
```

Two flags there are worth knowing. `--userns=keep-id` makes the user inside the
box your own user and not root. `:U` hands the new volume to that user, so the
install can write to it.

The install is 940 MB. The workers are [Pi](https://github.com/earendil-works/pi)
sessions, which Agensh supports as a worker harness. There is no Claude, Codex
or Copilot in the box, so there is no cloud account for a worker to spend or
misuse.

Pi has to be told where your model server is. The demo repository has a
`pi-models.example.json`. Change three values in it, then copy it into the box:

```json
"baseUrl": "http://127.0.0.1:8090/v1",
"apiKey": "REPLACE_ME",
"id": "Qwen4-35B-A3B"
```

```bash
podman exec -i agensh-box bash -lc '
    mkdir -p ~/.pi/agent && cat > ~/.pi/agent/models.json && chmod 600 ~/.pi/agent/models.json' \
    < pi-models.example.json

podman exec agensh-box agensh doctor
podman exec agensh-box pi --offline --provider local --model Qwen4-35B-A3B -p "Reply with: ok"
```

When `doctor` says `installation: ok` and Pi answers, copy the brief into the
box and start a team. Everything runs through `podman exec`:

```bash
podman exec -i agensh-box bash -lc 'mkdir -p ~/requests && cat > ~/requests/mdlinks.md' \
    < briefs/mdlinks.md
podman exec agensh-box bash -lc '
    agensh start --task mdlinks --request-file ~/requests/mdlinks.md \
        --harness pi --model Qwen4-35B-A3B --workers 4 --no-repo --hours 1 --no-web'
podman exec agensh-box agensh wait mdlinks --timeout 4200
```

It prints sign-in links for Gitea and for the team's chat. With host networking
they open in the host's browser, and you can watch pull requests arrive. Each
link carries the administrator's password, so treat it as one.

**The box is not sealed.** Host networking is what lets it reach a model server
on `127.0.0.1`, and it lets the workers reach everything else on the host's
loopback address, your local network and the internet. Close anything you would
not hand to an unattended agent, such as a browser with its remote-debugging
port open. `--no-web` leaves the web tools out of the workers' sessions. It is
not a firewall.

The team stops on its own when the work is merged or the `--hours` cap is
reached. Then read the report, copy the files out, and remove the box when you
are done with it. The volume holds Gitea and every run's records, so removing
it removes them.

```bash
podman exec agensh-box agensh result mdlinks
podman cp agensh-box:/home/agent/.agensh/tasks/mdlinks/checkout ./mdlinks-result

podman rm -f agensh-box
podman volume rm agensh-home
```

## Five runs

Every run used Agensh 1.6, Pi 1.8.0 workers and Qwen4 35B-A3B. The first,
second and third teams of the opening are runs 3, 4 and 5.

| Run | Machine and server | Workers | Task | Wall time | Pull requests merged |
|---|---|---|---|---|---|
| 1 | Mini PC, integrated graphics, llama.cpp | 2 | A four-file Git guide | 30 min (the cap) | 0 |
| 2 | RTX 4090, private server | 2 | The same guide | 1 min 26 s | 2 |
| 3 | RTX 4090, private server | 4 | `mdlinks` | 6 min 36 s | 4 |
| 4 | RTX 4090, private server | 4 | `mdlinks` again | 12 min 1 s | 4 |
| 5 | RTX 4090, llama.cpp, one slot | 4 | `mdlinks` a third time | 57 min 23 s | 7 |

Both machines run Bazzite-DX, and the same Containerfile built the box on each.
Each setup was run once, so read every time as one sample. Runs 3 and 4 are the
same brief on the same machine and differ by a factor of two.

**Run 5 is the one you can repeat.** Runs 2 to 4 went through a serving stack
of my own that is not released, so I cannot give you its recipe. Run 5 used
llama.cpp's own server image with a public 4-bit GGUF, and the demo repository
has its full preset. That server had one slot, so the four workers took turns
on the model. That is the smaller part of why it took 57 minutes. The team
produced 142 output tokens a second against 244 in run 3, which is 1.7 times
slower. It also wrote five times as much: 488,800 output tokens against 96,800.
Its seven merged pull requests are numbered up to 9, and the record does not
say what became of numbers 2 and 5.

**Integrated graphics is not enough.** Run 1 did not go wrong. The two workers
agreed a split and one opened a pull request with the first chapter and the
README. Then the clock ran out:

```
task git-guide-qwen4: finishing, 30 min in — ending the run (the run reached its time limit of 30 min)
 · worker1  retired                                                         352.4k in · 8.9k out
 · worker2  retired                                                         316.5k in · 7.1k out
 2 agents: 2 retired                                                       668.9k in · 16.0k out
```

That is 16,000 output tokens in half an hour, about 9 a second for the whole
team. Run 2 wrote nearly the same amount, 15,800 tokens, in 86 seconds. The gap
is the machine and its server together, not the card alone.

**Four workers organise themselves.** In run 3 nobody assigned roles. One
worker took the core package, one the README, one wrote a separate set of
edge-case tests against the command line, and the fourth made itself the
reviewer. Their last claims on the shared board:

```
- worker1: core PR #2 awaits worker4 review; 48 tests green; contract in PR body
- worker2: writing README.md (checks/run/limits); will sync with worker1's core impl before merge
- worker3: drafting CLI-level edge-case tests (contract-based), will merge after worker1 core lands
- worker4: reviewer for worker1 core PR + worker3 edge-case PR (run pytest, then approve+merge)
```

Run 4 exists because I wanted to know whether my own instructions worked. I
built a new container and volume from the README's commands as written and
started the same brief. That team split the work differently, by module, and
landed on a different design. So did the third.

## Green tests, wrong tool

This is the pull request that carried the fault into the first team's `main`:

![Pull request 2 in Gitea, "Core mdlinks package: extract, anchors, checker, CLI, tests and fixtures". Merged by worker4, 2 commits, 20 files changed, 1,083 lines added. The conversation tab shows 0. The reviewer, worker4, has a check mark.](/agensh-run3-pr2-review.png)

The reviewer approved and merged 1,083 added lines, and the conversation tab
shows no comments.

The fault is in how the parser leaves a code block fenced with backticks. At
the closing fence it steps forward one character and carries on. The two
backticks that remain look like the start of an inline code span, so it
searches for the next pair of backticks and skips everything up to it. The next
pair is usually the opening of the next code block. Every link between two code
blocks is skipped.

It takes an 11-line file to show it:

````markdown
# A link between two code blocks

```
first block
```

[this file does not exist](missing.md)

```
second block
```
````

The first team's tool reports nothing for that file and exits 0. The second
team's tool reports `missing.md: file not found` and exits 1. In the Agensh
guide, all 44 link lines the first tool skips fall inside a stretch of text it
took for code, and every such stretch ends at the opening of a code block.

I had that file before the third team started, and they never saw it.

**Their tool reports nothing for it either.**

The code is different: it blanks out the
inside of each code block but leaves the closing fence in place, and the fence
is then read as the start of an inline code span. It is a different parser with
the same hole, behind 88 passing tests.

None of the first team's 69 tests puts a link between two backtick code
blocks. Neither did the case I wrote by hand, which all three tools passed:
four broken links hidden among valid ones, including file names with spaces,
repeated headings, an undefined reference and links inside code.

Before publishing I had another AI model audit the demo repository. It found a
second fault in the first tool, one that comparing the teams had missed. It recognises a reference definition
such as `[r]: target.md` only on the last line of a file, so a valid reference
link is reported as broken when anything follows its definition. In that team's
tests every definition is on its file's last line.

The second tool's one report on the Agensh documentation is a link to an
`<a name="...">` anchor, which GitHub follows and the brief did not ask for.
That tool passed my three test folders and this one real folder. That is all I
know about it, and it is not proof that it is correct.

A reviewing agent did not catch any of this, and I nearly did not. What caught
it was giving the same brief to more than one team and comparing the results on
input none of them chose. Three teams are a small sample. Two of them made the
same mistake in different code, which suggests it is a habit of the model and
not one team's bad luck. The server does not explain it: the fault appeared on
both serving stacks, and the team that avoided it ran on the same stack as one
that did not. A second team is a useful check and not a sufficient
one.

I have not checked the workers' session records to confirm they ran every
command they said they ran.

## Where to find it

- **The setup and the records:**
  [agensh-on-bazzite](https://github.com/Alberto-Codes/agensh-on-bazzite) has
  the Containerfile, the Pi example config, the two briefs word for word, what
  `agensh result` printed for each run, all three tools as the teams merged
  them, each team's Git history as a bundle you can clone, the llama.cpp preset
  for run 5, and three small test folders, the 11-line file above among them.
  The faulty tools are left as they were merged.
- **The harness:** [Agensh 1.6](https://github.com/microsoft/Agensh/releases/tag/v1.6)
  — the release these runs used: a team of agents for any task and not only
  code, installed as a skill for Claude Code, Codex or Copilot with no Docker
  and no root, with Pi as a worker harness. MIT.
