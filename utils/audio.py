import subprocess

def get_audio_duration(path):

    cmd = [
        "ffprobe",
        "-v","error",
        "-show_entries","format=duration",
        "-of","default=noprint_wrappers=1:nokey=1",
        path
    ]

    result = subprocess.run(cmd, capture_output=True, text=True)

    return float(result.stdout.strip())