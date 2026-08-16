# REALYNX — Voice Shield

## Take-home technical task: *Synthetic Speech Generation & Analysis*

**Position:** Internship, Audio Deepfake Detection

**Format:** **5-hour** timebox. Submission window: 6 days.

**Expected output:** code only. No report, no presentation.

**Language for README:** English

---

## Read this first

**The scope of this task is deliberately larger than what can be done in 5 hours.
We are not asking you to complete it.**

We are asking you to spend **5 hours** on it, then stop and submit whatever you have, in
whatever state it is. Completing everything is not expected, and submitting a partial task
carries no penalty whatsoever.

The mandatory core is small but spans the full chain, from generation to analysis; beyond
that you will find three categories of extensions. You choose which ones to take on, based
on what you do best and on what you consider most important.

---

## 1. How this is evaluated

We are not evaluating accuracy, nor how much code you produce.
We are evaluating **your choices** of scope, design, parameters.

**You may use generative AI tools** (Claude, Copilot, ChatGPT or others). It is not
penalised and we have no interest in you hiding it: just state it in one line of the README.

**During the interview we will walk through your code together.** We will ask why you chose
a given parameter, what happens if we change it, how the pipeline behaves under conditions
you did not test, which alternative analyses were possible, and how you would redesign the
whole thing under different constraints.

Code that works but that you cannot explain is worth less than partial code you can explain.

---

## 2. What we provide

| File | Contents |
| --- | --- |
| `transcripts.csv` | 10 Italian sentences (`id`, `text`, `domain`, `n_chars`), 852 characters in total, lengths ranging from 40 to 100 characters |

---

## 3. Mandatory core

The core is a **complete vertical slice**: generate, transform, look at what changed.
It is minimal at every layer, but it works end to end.

### 3.1: Generation

Generate audio for the 10 sentences using **a TTS engine of your choice**.

The quickest route is ElevenLabs (free plan, 10,000 credits/month; the corpus consumes
about 852 of them). You are however free to use other TTS engines such as Amazon Polly,
Google Cloud TTS or Gemini TTS, Azure Speech, or an open-source model running locally.
Choose based on whatever costs you the least setup time.

If you use a cloud service (ElevenLabs, Amazon, ...), credentials must be read from
environment variables, with a `.env.example` included, and **no credentials committed in
any commit**.

### 3.2: Processing

**At least one transformation**, your choice between:

- resampling to **16 kHz mono PCM 16-bit**, or
- **silence removal**: energy-based

**Keep the original audio**: you will need it for the next stage.

### 3.3: Analysis

A **script or Jupyter notebook** producing a comparison between a **raw** audio file
and its **processed** counterpart, for at least one clip:

- **Waveform** of both versions
- **Spectrogram** of both versions

Figures must be saved to disk under `figures/` and committed: we need them for the
interview. If you use a notebook, commit it with the outputs already rendered.

---

## 4. Extensions

If you finish the mandatory core before the 5 hours are up, you may pick one of the
extensions. If you pick more than one, spread them across different categories.
If the 5 hours run out before you finish the extensions you picked, stop anyway.

### A: Pipeline robustness and design

| # | Extension |
| --- | --- |
| A1 | **`--dry-run`**: list what would be generated, the total character count and an estimate of the resulting audio duration, **without generating anything**. The estimate requires an assumption: state it |
| A2 | **Retry with backoff** on rate limits and transient errors, without losing work already done |
| A3 | **Extensibility**: adding a second TTS engine should require little work. Do not implement it, design so that it would be easy |

### B: Signal processing

| # | Extension |
| --- | --- |
| B1 | **The second transformation**: the one you did not do in the core |
| B2 | **Telephony codec**: re-encode the generated audio with the G.711 codec |
| B3 | **Neural VAD** instead of the energy-based approach, with a quantitative comparison between the two |

### C: Analysis and visualisation

| # | Extension |
| --- | --- |
| C1 | **Mel spectrogram** alongside the linear one from the core. In the README, one line on why you would use one or the other |
| C2 | **`metrics.csv`**: one row per clip per stage (raw and processed) with whichever metrics you consider relevant. Justify your choice in the README |
| C3 | **Verify the duration estimate** against the actual durations (requires A1) |

### D: Open

| # | Extension |
| --- | --- |
| D1 | **An analysis or extension of your own**, not on these lists. Explain it in the README |

**State in the README which extensions you picked and why.** It is the part of the
submission we read most carefully.

---

## 5. Minimal glossary

So you do not lose time working out *what these things are*. How to use them and what to
conclude from them is up to you.

- **Silence trimming**: for example `librosa.effects.split` (energy-based, `top_db`
  parameter), or a neural VAD such as Silero.
- **Duration estimate**: the character count is done on the CSV, without touching the API.
  Going from characters to seconds, however, requires an assumption about speaking rate:
  for read speech in Italian the order of magnitude is 13–15 characters per second. It is
  an assumption, how reliable it is, and where it lives in your code, are your choices.

---

## 6. Deliverables

1. **Private Git repository**, with an invite to `daniele-moro` and `dleonzio`
2. **README** in English. It must cover: setup, commands, which TTS engine you used and why,
   **which extensions you picked and why**, known limitations, and the line about GenAI usage
3. **Reproducible environment**: `requirements.txt`, `pyproject.toml` or `uv.lock`
4. **`.env.example`**, no credentials committed
5. **Audio not committed**: 2–3 sample clips at most.
   Figures and any `metrics.csv` should instead be committed, we need them
   for the interview.

---

## 7. Questions

For anything unclear, write to **<daniele.moro@realynx.ai>** and
**<danieleugo.leonzio@realynx.ai>**. Asking for clarification is not penalised.
