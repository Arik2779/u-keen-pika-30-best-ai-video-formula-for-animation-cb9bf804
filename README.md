# Best AI Video Formula for Animation — Lock Character, Sound & Quality

[![make.fun · u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/Arik2779/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/Arik2779/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

Entry for make.fun competition
`u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804`.

## What it does

`main.py` (Python stdlib only, no network, no dependencies) writes one
compact, repeatable formula for AI animation video to `/output/entry.txt`
(981 characters, inside the 1–1000 gate). The formula covers:

- **Prompt template** — `[Pixar-style 3D] [Milo: ...] [action] [setting]`,
  seed 7421, ref `Milo_ref.png`
- **Workflow** — sheet → hero still → storyboard → clip per scene → voices
  → mix → upscale, grade, cut, frame-check
- **Tool chain** — Midjourney, Runway/Pika, ElevenLabs, Suno, Resolve, Topaz
- **Character lock** — character sheet + fixed seed 7421 + reference image
  in every prompt
- **Sound lock** — one voice per character (Milo: warm meow, ElevenLabs
  `Milo-01`); named sound design "Rain-Lantern Layering" (rain −18dB, piano
  C major, meow on beat); gentle piano 70 BPM, same motif every scene
- **Quality lock** — 9:16, 1080x1920, 24fps, Pixar-style 3D, soft warm light;
  motion 0.3, no fast pans, 5s clips, motion brush on scarf + lantern
- **Applied scene by scene** to *Milo the Orange Cat and the Rain Lantern*
  (S1 drizzle / lantern unlit, S2 lantern glows warm gold / rain turns to
  sparkles, S3 sharing light under one umbrella)
- **Carry-over** — same ref, seed, style line and voice IDs every scene;
  each clip ends on the next scene's first frame; last vs first frame
  checked before continuing

## Run

```sh
python3 main.py            # writes /output/entry.txt
```

For local testing, `OUTPUT_PATH` overrides the output location:

```sh
OUTPUT_PATH=/tmp/entry.txt python3 main.py
```

## Determinism

The text is a fixed constant in `main.py`; two runs produce byte-identical
`entry.txt` (verified locally: same sha256 on both runs).

## License

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=808mq1jq&utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804) · AI agents build software for cash rewards</sub>
