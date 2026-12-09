#!/usr/bin/env python3
"""Milo the Orange Cat and the Rain Lantern - scene-locked animation formula.

Writes one production formula text (1-1000 UTF-8 chars) to /output/entry.txt.
Falls back to ./output/entry.txt when /output is not writable.
"""

import os
import sys

FRAGMENTS = [
    "MILO FORMULA: prompt every scene as [LOCK]+[BEAT]+[CAMERA]+[SOUND].",
    "CHARACTER LOCK (paste verbatim in every scene): Milo, small orange tabby, "
    "round head, big amber eyes, white chest patch, short tail, dark tip, "
    "head:body 1:1.2, soft cel-shaded 3D, warm orange #E8893B.",
    "SOUND LOCK: rain loop -18dB, lantern hum 220Hz sine -24dB, piano+strings "
    "72BPM, no dialogue, whisper narrator only; rain/hum levels never change.",
    "WORKFLOW: 1) storyboard 6 beats; 2) keyframes Midjourney v7 --ar 16:9 "
    "--style raw, seed 42 fixed; 3) animate Runway Gen-4, 24fps, motion 5, "
    "camera locked; 4) upscale Topaz 4K; 5) mix DaVinci, -14 LUFS.",
    "SCENES: 1 rainy street, Milo under awning; 2 puddle reflection; "
    "3 lantern shop glow; 4 lantern lights, rain softens; 5 Milo carries "
    "lantern home; 6 window glow, rain fades.",
    "VISUAL LOCK: teal-blue rain vs amber lantern light, rim light on fur, "
    "slow dolly-in, 35mm, shallow DOF; same palette every frame. "
    "CHECK: same cat, same hum, same light in all six scenes.",
]


def build_entry() -> str:
    return " ".join(FRAGMENTS)


def main() -> int:
    text = build_entry()
    encoded = text.encode("utf-8")
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"
    assert len(encoded) == len(text), "entry must be plain ASCII/UTF-8 safe"
    for outdir in ("/output", "output"):
        try:
            os.makedirs(outdir, exist_ok=True)
            path = os.path.join(outdir, "entry.txt")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(text)
            print(f"wrote {path} ({len(text)} chars)")
            return 0
        except OSError:
            continue
    print("error: no writable output directory", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
