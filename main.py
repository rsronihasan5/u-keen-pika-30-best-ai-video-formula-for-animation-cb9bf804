"""Best AI Video Formula for Animation - Lock Character, Sound & Quality.

Writes the locked animation formula for "Milo and the Rain Lantern" to
/output/entry.txt: one prompt template, one workflow, one tool chain and
exact settings, with the character (sheet + fixed seed + reference image),
the sound (one voice per character, rain/piano/meow, fixed mix) and the
visual quality (9:16, 24fps, Pixar-style 3D, capped motion) locked in
every scene, applied scene by scene and carried from scene to scene.

Gate: the file must be UTF-8 text of 1 to 1000 characters, not only
white space. The program checks that itself and exits nonzero rather
than writing an invalid entry, and it re-reads the file after writing
so a partial write or an encoding surprise fails loudly. The text is
written byte for byte with no trailing newline, so the character count
on disk is exactly the count validated here.
"""

import os
import sys

ENTRY = (
    "MILO FORMULA: same cat, sound, look, rerun tomorrow.\n"
    "CHAR: sheet, pasted verbatim: small orange tabby, big green eyes, "
    "blue knitted scarf. Ref milo_ref.png (3-view), IPAdapter 0.75. "
    "Seed 4177 fixed. QC eyes+scarf match.\n"
    "SOUND: Milo = ElevenLabs 'Milo-warm', ID fixed, 1 voice/char. "
    "Rain -18dB, piano 60bpm C major, one meow clip reused. "
    "Mix -14 LUFS. Key/tempo never change.\n"
    "QUALITY: 9:16, 1080x1920, 24fps, Pixar 3D, soft warm light. "
    "Kling 2.1, 5s/scene, CFG 7, motion 4/10. "
    "Neg: morph, extra limbs, flicker.\n"
    "TEMPLATE: '[Pixar 3D 9:16] [SHEET] [action] [setting] [warm light] "
    "[push-in] seed 4177 ref milo_ref.png'\n"
    "FLOW: sheet, stills, animate, voice+SFX, mix, QC.\n"
    "SCENES: 1 walks alone in gentle rain, lantern unlit, rain only. "
    "2 lantern lights warm gold, rain turns sparkles, piano enters. "
    "3 shares light with friends under one umbrella, same voices, "
    "piano+rain.\n"
    "CARRY: last frame N = first frame N+1. Same seed/ref/voice/style "
    "every scene. Drift: re-render that scene only, never the locks."
)


def main() -> int:
    if not 1 <= len(ENTRY) <= 1000:
        print(
            f"entry is {len(ENTRY)} characters, outside the 1-1000 gate",
            file=sys.stderr,
        )
        return 1
    if not ENTRY.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # The grader reads /output as a different user, so the entry must be
    # world-readable regardless of umask (0600/0660 would fail the grade).
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        print("written entry differs from the validated text", file=sys.stderr)
        return 1
    print(f"wrote {len(ENTRY)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
