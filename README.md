# VoiceAnalysis

Synthetic Italian speech generation and signal-processing pipeline for the REALYNX Voice Shield.

The repository implements a small end-to-end slice:

1. Read 10 Italian transcripts from `data/transcripts.csv`.
2. Generate raw synthetic speech into `audio/raw/`.
3. Process the generated WAV files into `audio/processed/`.
4. Save waveform, linear spectrogram, and mel spectrogram comparisons under `figures/`.

## TTS Engine

This project uses `edge-tts` with the default Italian voice `it-IT-IsabellaNeural`.

I chose it because it is quick to run locally, has an Italian neural voice available without cloud-console setup, and does not require committed credentials. The voice can be changed with the optional `EDGE_TTS_VOICE` environment variable.

## Setup

Use Python 3.10+.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

The `.env` file is optional for the default run. Use it only if you want to override the voice:

```bash
EDGE_TTS_VOICE=it-IT-IsabellaNeural
```

## Commands

Inspect the input transcripts and total character count:

```bash
python3 src/check_data.py
```

Preview generation without writing audio:

```bash
python3 src/generate.py --dry-run
```

Generate raw audio:

```bash
python3 src/generate.py
```

Process raw audio into 16 kHz PCM WAV files and silence-trimmed WAV files:

```bash
python3 src/process.py
```

Create the committed comparison figure for one clip:

```bash
python3 src/analyze.py --clip it_01 --variant 16k
```

To compare the silence-trimmed version instead:

```bash
python3 src/analyze.py --clip it_01 --variant trimmed
```

## Implemented Scope

Mandatory core:

- Generation: `src/generate.py` creates one WAV per transcript.
- Processing: `src/process.py` keeps the raw audio and creates processed variants.
- Analysis: `src/analyze.py` saves raw-vs-processed waveform and spectrogram figures.

Extensions picked:

- A1, dry run: useful for checking what will be generated before any TTS call. The current implementation lists clip status and output paths; a duration estimate would be the next improvement.

- B1, second transformation: both 16 kHz mono PCM output and energy-based silence trimming are implemented.
- C1, mel spectrogram: included alongside the linear spectrogram because mel scaling is closer to human pitch perception, while the linear spectrogram is better when inspecting exact frequency-band changes.

## Processing Choices

Resampling target:

- `TARGET_SR = 16000`
- Output subtype: `PCM_16`

I used 16 kHz because it is a common speech-processing sample rate

Silence trimming:

- `librosa.effects.split`
- `TOP_DB = 30`

This is a simple energy-based threshold. It is fast and explainable, but it can remove quiet speech if the threshold is too aggressive or keep background noise if the generated signal has non-speech energy.

## Outputs

Expected local outputs:

- Raw generated clips: `audio/raw/*.wav`
- Resampled clips: `audio/processed/*_16k.wav`
- Silence-trimmed clips: `audio/processed/*_trimmed.wav`
- Figure example: `figures/it_01_16k_comparison.png`



## Known Limitations

- The dry run does not yet print total character count or estimated duration, although the input CSV includes `n_chars`.
- There is no `metrics.csv` yet.
- The TTS provider abstraction is minimal; adding a second engine would currently require editing `src/generate.py`.
- `edge-tts` returns compressed audio bytes, which are decoded and rewritten as PCM WAV. This is convenient, but it means the raw WAV is not a direct uncompressed TTS output from the provider.
- Silence trimming is energy-based only; it is not a neural VAD and has no quantitative comparison against another VAD.

