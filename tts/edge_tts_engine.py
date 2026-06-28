import edge_tts
from config import VOICE


async def generate_tts(text, output_file):
    communicate = edge_tts.Communicate(text, VOICE)

    words = []
    sentences = []

    with open(output_file, "wb") as audio:

        async for chunk in communicate.stream():

            if chunk["type"] == "audio":
                audio.write(chunk["data"])

            elif chunk["type"] == "WordBoundary":

                start = chunk["offset"] / 10000000
                duration = chunk["duration"] / 10000000

                words.append({
                    "word": chunk["text"],
                    "start": start,
                    "end": start + duration
                })

            elif chunk["type"] == "SentenceBoundary":

                start = chunk["offset"] / 10000000
                duration = chunk["duration"] / 10000000

                sentences.append({
                    "text": chunk["text"],
                    "start": start,
                    "end": start + duration
                })

    # fallback nếu không có WordBoundary
    if not words and sentences:

        print("WordBoundary not available, using sentence timing fallback")

        for s in sentences:
            words.append({
                "word": s["text"],
                "start": s["start"],
                "end": s["end"]
            })

    if not words:
        print("Warning: No timing metadata returned by Edge TTS")

    return words