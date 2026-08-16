import argparse
from pathlib import Path

import librosa
import librosa.display
import matplotlib.pyplot as plt
import numpy as np

RAW_DIR = Path(__file__).resolve().parent.parent / "audio" / "raw"
PROCESSED_DIR = Path(__file__).resolve().parent.parent / "audio" / "processed"
FIGURES_DIR = Path(__file__).resolve().parent.parent / "figures"


def linear_db(y):
    stft = librosa.stft(y)
    return librosa.amplitude_to_db(np.abs(stft), ref=np.max)


def mel_db(y, sr):
    mel_spec = librosa.feature.melspectrogram(y=y, sr=sr, n_mels=128)
    return librosa.power_to_db(mel_spec, ref=np.max)


def plot_comparison(clip_id, variant):
    raw_path = RAW_DIR / f"{clip_id}.wav"
    proc_path = PROCESSED_DIR / f"{clip_id}_{variant}.wav"

    # sr=None keeps each file's own rate -- raw and processed won't always match
    y_raw, sr_raw = librosa.load(raw_path, sr=None)
    y_proc, sr_proc = librosa.load(proc_path, sr=None)

    fig, axes = plt.subplots(3, 2, figsize=(14, 10))

    librosa.display.waveshow(y_raw, sr=sr_raw, ax=axes[0, 0])
    axes[0, 0].set_title(f"Raw waveform (sr={sr_raw})")
    librosa.display.waveshow(y_proc, sr=sr_proc, ax=axes[0, 1])
    axes[0, 1].set_title(f"Processed waveform ({variant}, sr={sr_proc})")

    raw_linear = librosa.display.specshow(linear_db(y_raw), sr=sr_raw, x_axis="time", y_axis="hz", ax=axes[1, 0])
    axes[1, 0].set_title("Raw linear spectrogram")
    fig.colorbar(raw_linear, ax=axes[1, 0], format="%+2.0f dB")

    proc_linear = librosa.display.specshow(linear_db(y_proc), sr=sr_proc, x_axis="time", y_axis="hz", ax=axes[1, 1])
    axes[1, 1].set_title("Processed linear spectrogram")
    fig.colorbar(proc_linear, ax=axes[1, 1], format="%+2.0f dB")

    raw_mel = librosa.display.specshow(mel_db(y_raw, sr_raw), sr=sr_raw, x_axis="time", y_axis="mel", ax=axes[2, 0])
    axes[2, 0].set_title("Raw mel spectrogram")
    fig.colorbar(raw_mel, ax=axes[2, 0], format="%+2.0f dB")

    proc_mel = librosa.display.specshow(mel_db(y_proc, sr_proc), sr=sr_proc, x_axis="time", y_axis="mel", ax=axes[2, 1])
    axes[2, 1].set_title("Processed mel spectrogram")
    fig.colorbar(proc_mel, ax=axes[2, 1], format="%+2.0f dB")

    fig.tight_layout()
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    out_path = FIGURES_DIR / f"{clip_id}_{variant}_comparison.png"
    fig.savefig(out_path, dpi=150)
    print(f"Saved -> {out_path}")


def main():
    parser = argparse.ArgumentParser(description="Compare raw vs. processed audio for one clip.")
    parser.add_argument("--clip", required=True, help="clip id, e.g. it_01")
    parser.add_argument("--variant", default="16k", choices=["16k", "trimmed"])
    args = parser.parse_args()
    plot_comparison(args.clip, args.variant)


if __name__ == "__main__":
    main()
