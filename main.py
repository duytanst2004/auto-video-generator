import os
import random
import asyncio

from config import INPUT_DIR, BG_DIR, OUTPUT_DIR
from tts.edge_tts_engine import generate_tts
from subtitle.ass_generator import create_ass
from video.renderer import render_video


async def process_file(path):

    name = os.path.basename(path).replace(".txt", "")

    print("Processing:", name)

    with open(path, "r", encoding="utf8") as f:
        text = [line.strip() for line in f if line.strip()]

    full_text = " ".join(text)
    full_text = full_text.replace("\"", "")

    audio_path = f"{OUTPUT_DIR}/{name}.mp3"

    words = await generate_tts(full_text, audio_path)

    ass_path = f"{OUTPUT_DIR}/{name}.ass"

    create_ass(words, ass_path, max_chars_per_line=24, max_lines=1)

    bg = random.choice(os.listdir(BG_DIR))
    bg_path = os.path.join(BG_DIR, bg)

    video_path = f"{OUTPUT_DIR}/{name}.mp4"

    render_video(
        bg_path,
        audio_path,
        ass_path,
        video_path
    )

    print("Done:", video_path)


async def main():

    for f in os.listdir(INPUT_DIR):

        if f.endswith(".txt"):

            await process_file(
                os.path.join(INPUT_DIR, f)
            )


asyncio.run(main())