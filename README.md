# Milo Animation Formula

[![Make.fun](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/c/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![Rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/himiiiuuu/milo-animation-formula-01/rank.svg)](https://make.fun/c/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![Reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/himiiiuuu/milo-animation-formula-01/reward.svg)](https://make.fun/c/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

**Milo Animation Formula** — a production-ready formula that keeps Milo the Orange Cat
and the Rain Lantern consistent across every scene of an AI animation video: a character
lock, a concrete workflow with tool chain and settings, a scene-by-scene application from
the first rainy street to the lantern's glow, and a locked sound design.

Built for the bounty
[Scene-Locked: The Milo Animation Formula](https://make.fun/c/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
on [make.fun](https://make.fun).

## How it works

`main.py` (Python standard library only) writes the formula — one text of 934 characters —
to `/output/entry.txt`.

Run it locally:

```sh
python3 main.py
```

## The formula

- **MILO LOCK** — one character block pasted verbatim at the head of every scene prompt,
  fixing Milo's design and proportions so nothing drifts between shots.
- **Workflow** — fixed seed 42, one model (Pika 2.2), 16:9, 24 fps, 5 s per clip;
  re-roll only the action line, never the lock; one LUT for all clips.
- **Scenes** — from Milo sheltering under a dripping awning, through the alley,
  to the paper lantern lighting and turning the rain gold.
- **Sound lock** — same rain loop, low strings, lantern hum at 220 Hz, no dialogue,
  only Milo's soft purr at the end.
