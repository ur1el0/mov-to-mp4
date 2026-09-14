# MOV to MP4 Converter

A lightweight Python utility to convert `.mov` / `.MOV` video files to `.mp4` format using `ffmpeg`. Supports both fast stream copy (lossless remux) and full re-encoding (H.264 / AAC) for broad playback compatibility.

## Prerequisites

- **Python 3.8+**
- **FFmpeg** installed and accessible in your system `PATH`:
  ```bash
  # Fedora
  sudo dnf install ffmpeg

  # Ubuntu / Debian
  sudo apt install ffmpeg

  # macOS
  brew install ffmpeg
  ```

## Usage

Place `.mov` or `.MOV` files into a `videos/` folder (or adjust the path in [main.py](main.py)), then run:

```bash
python3 main.py
```

### Options

In [main.py](main.py):
- `remux_only=False` (default): Full transcode to universal H.264 video + AAC audio with web streaming optimization (`+faststart`).
- `remux_only=True`: Instant stream copy without re-encoding (near-instantaneous, lossless quality, but retains source codecs).

