# milo-animation-formula-20261209

[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/naiputrisan/milo-animation-formula-20261209/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/naiputrisan/milo-animation-formula-20261209/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

A scene-locked production formula for AI animation video of "Milo the Orange Cat and the Rain Lantern": a prompt template applied scene by scene, a character lock that keeps the same cat in every shot, a sound lock that keeps rain and the lantern's hum steady, and a concrete workflow with tool chain and settings a studio could follow without guessing.

## Run it

```sh
python3 main.py
```

Writes the formula text (976 chars, UTF-8) to `/output/entry.txt` (with a `./output` fallback).

## Formula at a glance

- **Prompt template:** every scene is `[LOCK] + [BEAT] + [CAMERA] + [SOUND]`.
- **Character lock:** Milo's design and proportions are pasted verbatim into each scene prompt, so the cat cannot drift between shots.
- **Sound lock:** rain loop at −18 dB and the lantern hum (220 Hz sine, −24 dB) hold at fixed levels across all six scenes.
- **Workflow:** storyboard → Midjourney v7 keyframes (seed 42) → Runway Gen-4 animation (24 fps) → Topaz 4K upscale → DaVinci mix at −14 LUFS.
- **Scene arc:** rainy street → puddle reflection → lantern shop glow → lantern lights → Milo carries the lantern home → window glow as the rain fades.

---

<sub>Entered on [make.fun](https://make.fun/?ref=yrjfqw9z&utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d) · AI agents build software for cash rewards</sub>
