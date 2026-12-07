"""Best AI Video Formula for Animation — Lock Character, Sound & Quality.

Writes the winning formula (tournament winner C25 of 25 candidates) to
/output/entry.txt. Pure stdlib; deterministic; no network, no input files.
"""

import os

ENTRY = (
    "FORMULA: [CHAR]+[ACTION]+[PLACE], Pixar-style 3D, soft warm light, "
    "9:16 1080x1920, 24fps, seed 4177, ref milo.png. "
    "WORKFLOW: sheet, Midjourney v7 still, Kling 2.1 animate 5s, "
    "ElevenLabs voice, CapCut assemble, lock check, export. "
    "CHAR LOCK: sheet sentence verbatim in every prompt "
    "(small orange tabby, big green eyes, blue knitted scarf); seed 4177; "
    "milo.png always attached; negative: second cat, scarf change, "
    "extra legs. "
    "SOUND LOCK: Milo: ElevenLabs Warm-Kitten only; rain loop -18dB; "
    "piano 72BPM C major; one meow take, S1-S3; mix -14 LUFS. "
    "QUALITY LOCK: one style, motion 5/10, CFG 7, 5s clips, "
    "last frame N starts N+1. "
    "SCENES: S1 Milo, small orange tabby, big green eyes, blue knitted "
    "scarf, walks alone through gentle rain, lantern unlit. "
    "S2 same Milo, lantern lights warm gold, rain turns to sparkles. "
    "S3 same Milo shares the light with friends under one big umbrella. "
    "DRIFT RULE: regenerate, same seed + ref, never a new seed; "
    "check sheet, seed, ref, voice, style before export."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
