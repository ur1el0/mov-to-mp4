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

Place `.mov` or `.MOV` files into a `videos/` folder, then run:

```bash
python3 main.py
```

Converted `.mp4` videos will be saved into `converted_videos/`.

### Options

In [main.py](main.py):
- `output_dir`: Target directory for converted files (defaults to `./converted_videos`).
- `remux_only=True` (default): Instant stream copy without re-encoding (near-instantaneous, lossless quality).
- `remux_only=False`: Full transcode to universal H.264 video + AAC audio with web streaming optimization (`+faststart`).

## License

This project is licensed under the [MIT License](LICENSE).

