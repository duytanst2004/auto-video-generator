import subprocess
import os
from config import VIDEO_RESOLUTION


def render_video(image, audio, ass, output):
    cmd = [

        "ffmpeg",
        "-y",

        "-loop", "1",
        "-i", image,

        "-i", audio,

        "-vf",
        f"scale=1920:1080,ass={ass}",

        "-c:v", "libx264",
        "-preset", "veryfast",
        "-crf", "23",

        "-pix_fmt", "yuv420p",

        "-shortest",

        "-c:a", "aac",
        "-b:a", "192k",

        "-movflags", "+faststart",

        output
    ]

    subprocess.run(cmd)