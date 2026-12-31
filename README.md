# MOV-to-mp4

Python utilities for converting `.mov` videos to H.264/AAC `.mp4` with optional OpenAI Whisper auto-captioning and FFmpeg subtitle burn-in, plus a standalone single-line `.srt`/`.ass` caption generator.

## Features

- **MOV to MP4 Conversion (`main.py`):**
  - Transcodes video to `libx264` (`yuv420p`) and AAC (`192k`) `.mp4`.
  - Optional speech-to-text transcription via OpenAI Whisper (`tiny`, `base`, `small`, `medium`, `large` models) producing `.srt` subtitles.
  - Burns subtitles into the output video via FFmpeg using an isolated temporary directory so special characters in input/output paths do not break libass filter parsing.
  - Supports `--no-captions` for video/audio conversion only and `--keep-srt` to retain the generated `.srt` file.
- **EOP101 Jargon Caption Generator (`generate_captions.py`):**
  - Generates clean single-line `.srt` captions (`captions/captions.srt`) compatible with CapCut (no inline HTML tags).
  - Generates styled `.ass` subtitles (`captions/captions.ass`) with lowered vertical margin (`MarginV=180`) and bold gold (`#FFD700`) highlights for 10 IT jargon terms (`BUG`, `COOKIE`, `BOOT`, `PATCH`, `DRIVER`, `CLOUD`, `VIRUS`, `FREEZES`, `CRASHES`, `SPAM`).
  - Burns `captions/captions.ass` into `context/EOP.mp4` -> `context/EOP_captioned.mp4` using FFmpeg (`libopenh264`, `4000k`).

## Directory Layout

```text
MOV-to-mp4/
├── main.py                 # CLI: MOV -> MP4 converter + Whisper auto-caption burn-in
├── generate_captions.py    # Standalone EOP101 single-line SRT/ASS generator & burn-in
├── requirements.txt        # Legacy stdlib note (main.py additionally requires openai-whisper)
├── captions/               # Generated captions.srt and captions.ass outputs
├── context/                # Source/captioned media assets (e.g., EOP.mp4, script.txt)
├── videos/                 # Input video folder
├── converted_videos/       # Output folder for converted clips
└── LICENSE                 # MIT License
```

## Prerequisites

- **Python 3.8+**
- **FFmpeg** installed and on `PATH` (with `libx264` / `libass` for `main.py`, and `libopenh264` if running `generate_captions.py` burn-in):
  ```bash
  # Fedora
  sudo dnf install ffmpeg

  # Ubuntu / Debian
  sudo apt install ffmpeg

  # macOS
  brew install ffmpeg
  ```
- **OpenAI Whisper** (`openai-whisper` Python package) for `main.py` (imported unconditionally at module top level; note that `requirements.txt` predates the Whisper integration):
  ```bash
  pip install openai-whisper
  ```

## Usage

### Convert MOV to MP4 (`main.py`)

```bash
# Transcribe with default 'base' Whisper model, burn captions, save to <input>_converted.mp4
python3 main.py path/to/input.mov

# Specify output path, Whisper model size, and retain the .srt file
python3 main.py path/to/input.mov -o converted_videos/output.mp4 --model small --keep-srt

# Convert to MP4 without generating or burning captions
python3 main.py path/to/input.mov --no-captions
```

CLI options:
- `input` — Path to input `.mov` file
- `-o`, `--output` — Output `.mp4` path (defaults to `<input_stem>_converted.mp4`)
- `--model` — Whisper model size: `tiny`, `base` (default), `small`, `medium`, `large`
- `--no-captions` — Skip Whisper transcription and subtitle burn-in
- `--keep-srt` — Keep the generated `.srt` file alongside the input video

### Generate EOP101 Captions (`generate_captions.py`)

```bash
python3 generate_captions.py
```

Writes `captions/captions.srt` and `captions/captions.ass`, and if `context/EOP.mp4` exists, writes `context/EOP_captioned.mp4`.

## License

Licensed under the [MIT License](LICENSE).
