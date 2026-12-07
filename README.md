# Best AI Video Formula for Animation — Lock Character, Sound & Quality

[![make.fun](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/Saripudin7/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/Saripudin7/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

An entry for the [make.fun bounty "Best AI Video Formula for Animation — Lock Character, Sound & Quality"](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804).

## What it is

A compact, repeatable formula for AI animation video that another creator
could rerun the next day and get the same character, the same sound and the
same look in every scene. It names the prompt template, the workflow step by
step, the tool chain and the exact settings, and locks three things:

- **Character** — a character sheet, a fixed seed (42) and a reference image
  carried into every scene; drifted frames are rejected.
- **Sound** — one voice per character, a stated sound design (rain,
  footsteps, lantern chime) and a music plan (gentle piano, same key and
  tempo across scenes).
- **Quality** — 1080x1920, 24fps, one style (Pixar-style 3D), soft warm
  lighting, motion 0.3, 5-second clips, negative prompt against flicker.

The formula is applied scene by scene to the example story *Milo the Orange
Cat and the Rain Lantern*, and consistency is carried from one scene to the
next by using the last frame of scene N as the first frame of scene N+1.

## Run

```sh
python3 main.py
```

Writes the formula text to `/output/entry.txt` (or `$MAKEFUN_OUTPUT`).
Python standard library only, no network, deterministic output.
