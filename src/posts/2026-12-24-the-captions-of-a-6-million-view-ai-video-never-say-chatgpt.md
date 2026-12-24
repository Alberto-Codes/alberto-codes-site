---
title: 'The captions of a 6-million-view AI video never say "ChatGPT"'
date: 2026-12-24
type: explanation
summary: A model never sees a video, only stand-ins for it. I ran four current AI videos through youtube-axi. The captions lost a product name in one, every number on a chart in another, who was speaking in a third, and the worked example in the fourth. The frames had all of it.
tags:
  - ai
  - multimodal
  - developer tools
  - python
  - open source
---

Jeff Su's [AI Agents, Clearly Explained](https://www.youtube.com/watch?v=FwOTs4UxQS4)
has 6,031,510 views. Its captions never say "ChatGPT". They say "Chachi BT".

```
$ youtube-axi find FwOTs4UxQS4 ChatGPT
matches: 0 in the transcript and 1 in the description for 'ChatGPT'

$ youtube-axi find FwOTs4UxQS4 Chachi CHBT claw
hits_1[3]{time,chapter,text}:
  "1:29",2,"For example, if I were to ask Chachi BT to draft an email ..."
  "1:43",2,But what if I asked Chachi BT when my next coffee chat is?
  "1:49",2,"... both you and I know Chachi PT is gonna fail ..."
hits_2[1]{time,chapter,text}:
  "1:08",2,"Popular AI chatbots like CHBT, Google Gemini, and Claude are ..."
hits_3[1]{time,chapter,text}:
  "5:58",4,Perplexity for real-time summarization and then claw for copyrightiting.
```

That is three spellings of one product, none of them right. "Claw for
copyrightiting" is "Claude for copywriting". The captions are automatic.
YouTube wrote them from the sound, and the creator is not at fault.

**An agent that reads this transcript and is asked "which tools does he
use?" finds no ChatGPT at all, and finds Claude spelled correctly four times
and as "claw" once.** That is how most "summarize this video" agents work.
They fetch the transcript and stop.

![Automatic captions: if I were to ask Chachi BT to draft an email. The video description: basic LLMs like #ChatGPT.](/youtube-axi-pair-name.svg)

## A model does not see a video

An agent that "watches" a video receives stand-ins for it. Each stand-in
loses something specific.

![A diagram in three groups. A video has sound, so the agent gets captions, which lose what is shown and not said, and names that were written by sound. It has a picture, so the agent gets the seek-bar storyboard, which loses small text and the exact second of a frame, or the video stream, which costs a download for every frame. It has other people around it, so the agent gets the description, which spells names correctly but covers little of the video, and replays, comment times and chapters, which show where people looked and not where the screen changed, and which many videos lack.](/youtube-axi-stand-ins.svg)

The seek-bar storyboard is the set of small preview frames YouTube shows
when you hover over the progress bar: 160x90 or 320x180 pixels, one for each
2 to 10 seconds.

[youtube-axi](https://pypi.org/project/youtube-axi/) is a command-line tool
that gives an agent these stand-ins in small steps. The name comes from
[AXI](https://github.com/kunchenguid/axi), a standard for command-line tools
that agents use. Each output states what the next step costs. The tool does
not reason, summarize or describe an image. The agent chooses the steps and
stops when the question has an answer.

I ran it on four videos. Each lost something different.

## 1. The name: 6 million views

The same video has a "most replayed" graph, so the tool picks frames from
the moments viewers watched again. It put twelve of them on one contact
sheet, a single image of 97,868 bytes, with no video download.

One of those moments is 6:57. The captions there read "AI agents is the
react framework" and then "So react." The slide explains the name with its
capital letters. The pun is in the picture.

![Automatic captions: AI agents is the react framework. All AI agents must reason and act. So react. The slide on screen: ReAct Framework equals Reasoning plus Act, with the capital letters that explain the name.](/youtube-axi-pair-react.svg)

## 2. The numbers: a benchmark, three days old

AI Coding Daily's [I Tested NEW Gemini 4 Helium on Coding](https://www.youtube.com/watch?v=WFIf8BMOHNw)
is a screen recording of charts and tables. About three and a half minutes
in, the narrator says Helium "was a bit above Hydrogen and Neon, but with
pretty small difference in score." The slide has the scores, a rank, and
fine print that says "bars start at 80", which matters to anyone who reads
the chart by the length of its bars.

```
$ youtube-axi find WFIf8BMOHNw 93.9 91.4 133 bars
matches: 0 in the transcript and 0 in the description for '93.9'; ... for '91.4'; ... for '133'; ... for 'bars'
```

![Automatic captions: Helium was a bit above Hydrogen and Neon, but with pretty small difference in score. The chart on screen: Helium xhigh 93.9, Hydrogen xhigh 91.4, Hydrogen high 91.2, Neon xhigh 90.4, Helium high 89.7, rank 11 of 133, bars start at 80.](/youtube-axi-pair-numbers.svg)

At storyboard size the headline of that slide is legible and the bar values
are not. This is the case for the expensive step: one full-size frame, cut
from the video stream, cost a 146,966-byte download. Every number on the
slide is readable in it, fine print included.

## 3. The example: an explainer, two days old

ByteByteGo's [What Is Harness Engineering?](https://www.youtube.com/watch?v=v5Uqw_HnVL4)
has manual captions. In its chapter on verification the narration says that
some checks are fixed rules, "like tests that pass or fail the same way each
time." The screen shows which test. A search of the captions and the
description for "throw", "silently" and "cart" finds nothing.

![Manual captions: some checks are fixed rules, like tests that pass or fail the same way each time. The diagram on screen: the file checkout.test.ts, the rule Missing cart must throw, Throws leads to Pass, Returns silently leads to Fail.](/youtube-axi-pair-example.svg)

This video has no replay graph and no comments with timestamps. The tool
says so and falls back to one frame for each chapter.

```
$ youtube-axi frames v5Uqw_HnVL4
frames: "11 from chapters (auto: the video has 11 chapters)"
skipped[2]{method,reason}:
  heatmap,YouTube has no replay data for this video
  comments,"0 comments cite a timestamp, fewer than 3"
```

The transcript gives the principle. The frame gives the example.

## 4. The speakers: a launch demo, eight days old

Google's [Introducing Gemini Live Duplex 1](https://www.youtube.com/watch?v=fUG4HaMqnek)
also has manual captions. They are accurate. Read on their own they are
close to nonsense:

> The propeller hat ruins the whole vibe. - An apple falling on his head.
> Gravity. - Yeah. But then there's an arrow.

The video cuts between several conversations with the model, and the
captions carry no speaker names and no scene changes. A strip of eleven
frames around 1:55, one image of 129,830 bytes, sorts them out.

![Manual captions: the propeller hat ruins the whole vibe, then an apple falling on his head, gravity. The frames: at 1:44 a man in a propeller hat asks about an outfit for a party; at 1:50 two people at a whiteboard guess what a drawing shows.](/youtube-axi-pair-speakers.svg)

It is a launch video for a model that sees and hears at once, and its
transcript is the part that cannot be followed alone.

## A smoke test with a local model

The four runs above were mine. To see whether the steps work without me, I
gave the tool to an open-weight model: Qwen4-35B-A3B at 4-bit, served by
llama.cpp on a laptop's integrated Intel graphics, driven by the pi coding
agent. It could run shell commands and open image files. The prompt told it
to start with `youtube-axi --help` and gave it no other instructions about
the tool.

I asked it three things: which products the first presenter names, correctly
spelled; what the slide at about 6:57 says; and how many conversations run
between 1:44 and 2:04 of the Gemini demo. It answered all three correctly,
with nine `youtube-axi` commands and nothing else, in about 73 seconds. The
videos were already in the cache.

On the first question it wrote that the captions mangle the name as "CHBT"
and "Chachi BT", and that the description confirms "ChatGPT". I had found
only "CHBT" by then. The "Chachi BT" at the top of this post is the model's
find, not mine.

Two things went less well. For the slide it asked for the cheap strip of
frames, did not open it, and went straight to the full-size frame. The
tool's hint offers that frame for reading text on a screen, so the step was
reasonable, but the strip it had already paid for went unread. And it said
the model in the demo confirms the Isaac Newton answer, which the captions
do not show.

This is one run of three questions that I wrote knowing the answers, and two
of them name the time to look at. It is a smoke test and not an evaluation.

## Cheapest repair first

Here is what the main steps return for the first video. Each one is under
1% of the size of the video itself.

![A log-scale chart for one 10-minute video, in bytes. Text: the first view is 1,725, one chapter of the transcript 2,646, the whole transcript 9,480. Images: a strip of 5 frames is 42,993, a contact sheet of 12 frames 97,868, one full-size frame a download of 104,414. For comparison: the tool estimates about 500,000 for that frame, and the video itself at 720p is 22,585,640.](/youtube-axi-cost-ladder.svg)

The design is that order. Text comes before pictures, because most questions
need only text and some models cannot read images. The storyboard comes
before the stream, because it shows layout and large text with no video
download. And the tool picks frames from where other people looked, the
replay graph, then comment timestamps, then chapters, before it falls back
to scene changes and equal intervals.

The tool does not say that "CHBT" is ChatGPT. It puts both spellings in
front of the agent, and the agent connects them. The reasoning for each
choice is in the
[design document](https://github.com/Alberto-Codes/youtube-axi/blob/main/docs/explanation/design.md).

## What this does not show

These four videos are not a random sample. I searched this week's AI topics
with the tool's own `search` command, read the signals of four results and
ran three; the ByteByteGo video was already in my cache. The outputs are
from 2026-12-24 with youtube-axi 0.1.0, with lines left out and cuts inside
a line marked "...". The view counts are from that day.

I did not measure whether an agent answers questions better with these steps
than with a full transcript, and I did not compare against a model that
takes video input directly. Such a model is a different tool for a different
case: these steps also work for a model with no vision, and the agent pays
only for the frames it asks for.

The claim is narrower. In each of these four videos, something a viewer
would call part of the content was missing from the captions, and one image
that cost under 150 kilobytes had it.

## Where to find it

- **Install:** `uv tool install youtube-axi`, or see it on
  [PyPI](https://pypi.org/project/youtube-axi/). It has no Python
  dependencies. It needs `yt-dlp`, `deno` and `ffmpeg` on the machine.
- **The catalog:** youtube-axi is listed in the
  [AXI community catalog](https://github.com/kunchenguid/axi#axi-catalog).
- **The tool:** [youtube-axi v0.1.0](https://github.com/Alberto-Codes/youtube-axi/releases/tag/v0.1.0)
  — the first public release and the version these runs used: the staged
  commands for a video's metadata, transcript, word search, comments,
  channel and frames, the local transcript, and a session hook for Claude
  Code, Codex and OpenCode. MIT.
