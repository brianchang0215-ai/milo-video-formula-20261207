import os


TEXT = """LOCK-3 FORMULA
TEMPLATE: "[Pixar 3D] [Milo] [action], [place], [light], seed 421337, ref=milo.png." Only those 3 change.
CHARACTER: Milo=small orange tabby, big green eyes, blue knitted scarf. Sheet: front/side/back, 3 expressions, 1 ref. Same text/seed/ref always; reject wrong eyes/scarf.
WORKFLOW: 1 sheet, 2 ref, 3 prompt, 4 video, 5 check, 6 sound, 7 export.
TOOLS: Midjourney v6, Kling 2.1, ElevenLabs, Resolve. 9:16 1080x1920 24fps, motion 4/10, slow push-in, 5s, CFG 7, warm light.
SOUND: 1 voice/character: Milo warm male milo_warm; friends fixed IDs. Rain -18dB + piano 80bpm C major + meow 0:02, same bed; +chime S2 only.
S1: Milo walks alone, gentle rain, lantern unlit, grey-blue; head down.
S2: Lantern warm gold, rain to sparkles; Milo looks up, smiles.
S3: Milo shares light, friends under one big umbrella; gather close, look at lantern.
CONTINUITY: last frame=next first frame; same seed/ref/voices/style; check eyes/scarf/lantern/sound; regen broken scene only."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
