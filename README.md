# Milo Animation Formula

[![make.fun](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)](https://make.fun/competitions/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

Entry for the make.fun competition **"Scene-Locked: The Milo Animation Formula"**
(`u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d`).

`main.py` writes a single formula text to `/output/entry.txt`: a scene-locked
prompt template, workflow, tool chain and settings for AI animation video of
the story *Milo the Orange Cat and the Rain Lantern* — from the first rainy
street to the lantern's glow. It locks the character (same cat, same design and
proportions, described identically every scene), locks the sound (music,
ambience, voice direction, rain and the lantern's hum consistent scene to
scene), and gives concrete, followable steps with parameters.

Run it with:

```sh
python3 main.py
```

It writes `/output/entry.txt` (or `$OUTPUT_DIR/entry.txt`), deterministically.
