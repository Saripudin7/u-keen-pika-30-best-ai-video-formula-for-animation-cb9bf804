"""Best AI Video Formula for Animation -- Lock Character, Sound & Quality.

Writes one compact, repeatable formula (<=1000 UTF-8 chars) to
/output/entry.txt (or $MAKEFUN_OUTPUT). Python stdlib only.
"""

import os

ENTRY = """AI VIDEO FORMULA: LOCK CHARACTER, SOUND & QUALITY
TEMPLATE: '[STYLE] [CHARACTER SHEET] [ACTION] [SETTING] [LIGHT] | seed 42 | ref image | 9:16 24fps | slow smooth motion'
WORKFLOW: 1) Character sheet + reference image. 2) Seed 42 + ref image in every prompt. 3) Image-to-video per scene. 4) One voice ID per character. 5) Layer SFX under music. 6) Last frame of scene N = first frame of N+1.
TOOLS: Midjourney (stills), Kling/Runway (video), ElevenLabs (voice), CapCut (edit).
CHARACTER LOCK: sheet (look/clothes/colors) + fixed seed 42 + same ref image every scene; reject drifted frames.
SOUND LOCK: one voice per character; sound design: rain, footsteps, lantern chime; music: gentle piano, same key+tempo.
QUALITY LOCK: 1080x1920, 24fps, one style: Pixar-style 3D, soft warm light, motion 0.3, 5s clips, neg: no flicker.
MILO: S1 walk in rain, lantern unlit, rain+piano. S2 lantern glows gold, rain turns sparkles, chime. S3 share light under one umbrella, warm meow, piano swells."""

MAX_CHARS = 1000


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    out = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars to {out}")


if __name__ == "__main__":
    main()
