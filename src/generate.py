import argparse
import asyncio
import io
import os
import time
from pathlib import Path

import edge_tts
import pandas as pd
import soundfile as sf
from dotenv import load_dotenv

RAW_DIR = Path(__file__).resolve().parent.parent / "audio" / "raw"
DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "transcripts.csv"

DEFAULT_VOICE = "it-IT-IsabellaNeural"


def dry_run(df):
    for _, row in df.iterrows():
        out_path = RAW_DIR / f"{row['id']}.wav"
        status = "exists" if out_path.exists() else "would generate"
        print(f"[{row['id']}] {status} -> {out_path}")


async def _synthesize(text, voice):
    communicate = edge_tts.Communicate(text, voice)
    chunks = bytearray()
    async for chunk in communicate.stream():
        if chunk["type"] == "audio":
            chunks.extend(chunk["data"])
    return bytes(chunks)


def synthesize(text, voice, max_retries=4):
    delay = 1.0
    for attempt in range(1, max_retries + 1):
        try:
            return asyncio.run(_synthesize(text, voice))
        except Exception as e:
            if attempt == max_retries:
                raise
            print(f"  attempt {attempt} failed ({e}), retrying in {delay:.1f}s")
            time.sleep(delay)
            delay *= 2


def real_run(df):
    load_dotenv()
    voice = os.environ.get("EDGE_TTS_VOICE", DEFAULT_VOICE)
    RAW_DIR.mkdir(parents=True, exist_ok=True)

    for _, row in df.iterrows():
        out_path = RAW_DIR / f"{row['id']}.wav"
        if out_path.exists():
            print(f"[{row['id']}] exists, skipping")
            continue

        print(f"[{row['id']}] generating...")
        mp3_bytes = synthesize(row["text"], voice)

        # edge-tts hands back mp3, decode it before writing the wav
        data, samplerate = sf.read(io.BytesIO(mp3_bytes))
        sf.write(out_path, data, samplerate, subtype="PCM_16")
        print(f"  saved -> {out_path}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    df = pd.read_csv(DATA_PATH)
    if args.dry_run:
        dry_run(df)
    else:
        real_run(df)


if __name__ == "__main__":
    main()
