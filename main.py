#!/usr/bin/env python3
"""Best AI Video Formula for Animation — entry program.

Writes one compact, repeatable AI-animation formula (981 chars) to
/output/entry.txt. Stdlib only, fully deterministic: the text is a fixed
constant, so every run produces byte-identical output.

Usage:
    python3 main.py            # writes /output/entry.txt
    OUTPUT_PATH=entry.txt python3 main.py   # override for local testing
"""

import os

ENTRY_TEXT = (
    'FORMULA: [Pixar-style 3D] [Milo: small orange tabby, big green eyes, '
    'blue knitted scarf] [action] [setting], seed 7421 ref Milo_ref.png. '
    'WORKFLOW: sheet, hero still, storyboard, clip/scene same seed+ref, '
    'voices, mix, upscale, grade, cut, frame-check. '
    'TOOLS: Midjourney, Runway/Pika, ElevenLabs, Suno, Resolve, Topaz. '
    'CHARACTER LOCK: sheet + seed 7421 + Milo_ref.png in every prompt. '
    'SOUND LOCK: one voice per character; Milo warm meow "Milo-01" '
    '(ElevenLabs). "Rain-Lantern Layering": rain -18dB, piano C major, '
    'meow on beat; piano 70 BPM, same motif. '
    'QUALITY LOCK: 9:16 1080x1920 24fps Pixar-style 3D soft warm light; '
    'motion 0.3, no fast pans, 5s clips, brush scarf+lantern. '
    'S1: Milo walks alone in drizzle, lantern unlit, rain only. '
    'S2: lantern glows warm gold, rain turns to sparkles, piano enters. '
    'S3: Milo shares light with friends under one umbrella. '
    'CARRY-OVER: same ref, seed, style, voice IDs every scene; end each '
    'clip on the next scene\'s first frame; check last vs first.'
)


def main() -> None:
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
