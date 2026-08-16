from pathlib import Path

import librosa
import numpy as np
import soundfile as sf

RAW_DIR = Path(__file__).resolve().parent.parent / "audio" / "raw"
PROCESSED_DIR = Path(__file__).resolve().parent.parent / "audio" / "processed"

TARGET_SR = 16000
TOP_DB = 30


def resample_to_16k(y, sr, out_path):
    y_16k = librosa.resample(y, orig_sr=sr, target_sr=TARGET_SR)
    sf.write(out_path, y_16k, TARGET_SR, subtype="PCM_16")


def trim_silence(y, sr, out_path):
    intervals = librosa.effects.split(y, top_db=TOP_DB)
    y_trimmed = np.concatenate([y[s:e] for s, e in intervals]) if len(intervals) else y
    sf.write(out_path, y_trimmed, sr, subtype="PCM_16")
    return y_trimmed


def main():
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    raw_files = sorted(RAW_DIR.glob("*.wav"))

    if not raw_files:
        raise SystemExit(f"No raw audio found in {RAW_DIR}. Run generate.py first.")

    for raw_path in raw_files:
        clip_id = raw_path.stem
        y, sr = librosa.load(raw_path, sr=None)

        resample_to_16k(y, sr, PROCESSED_DIR / f"{clip_id}_16k.wav")
        y_trimmed = trim_silence(y, sr, PROCESSED_DIR / f"{clip_id}_trimmed.wav")

        orig_dur = len(y) / sr
        trimmed_dur = len(y_trimmed) / sr
        print(f"[{clip_id}] orig={orig_dur:.2f}s  trimmed={trimmed_dur:.2f}s  removed={orig_dur - trimmed_dur:.2f}s")

    print(f"\nDone. Processed files written to {PROCESSED_DIR}")


if __name__ == "__main__":
    main()
