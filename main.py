"""Scene-Locked: The Milo Animation Formula.

Writes the formula text to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
Deterministic: the text is a fixed constant, so every run is byte-identical.
"""

import os

TEXT = """MILO ANIMATION FORMULA
CHARACTER LOCK (paste into every shot): Milo, a small orange tabby, round head, big amber eyes, pink nose, white chest patch, short tail with dark-orange stripes, red scarf; 3D Pixar-style, soft fur, head-to-body 1:1.2 — never changed.
SOUND LOCK: piano + strings at 72 BPM, steady rain patter, lantern hum at 220 Hz, soft female narrator; same mix every scene.
SCENES: 1) Rainy street, wide shot: Milo under an awning, neon reflections, blue-grey palette. 2) Milo finds a glowing paper lantern, close-up, warm amber light on fur. 3) Milo carries the lantern home, tracking shot, rain easing, hum rising. 4) The lantern's glow fills the window, golden light, camera pulls back, piano resolves.
WORKFLOW: Midjourney v6 --ar 16:9 --style raw --seed 42 keyframes; Runway Gen-4 image-to-video, 24 fps, motion 5, camera lock; ElevenLabs voice, stability 0.35; DaVinci Resolve, teal-orange grade, rain overlay, mix -14 LUFS. Check each shot vs the lock sheet; reject drift."""


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    print(f"Wrote {len(TEXT)} characters to {path}")


if __name__ == "__main__":
    main()
