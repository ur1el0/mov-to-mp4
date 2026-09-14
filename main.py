import os
import subprocess
from pathlib import Path


def convert_mov_to_mp4(
    input_file: str, output_file: str = None, remux_only: bool = False
) -> None:
    """Converts a .mov video to an .mp4 container.

    :param input_file: Path to the source .mov file
    :param output_file: Path for the target .mp4 file (optional)
    :param remux_only: If True, copies streams without re-encoding (instant, lossless)
    """
    input_path = Path(input_file)
    if not input_path.is_file():
        raise FileNotFoundError(f"Source file not found: {input_file}")

    if output_file is None:
        output_path = input_path.with_suffix(".mp4")
    else:
        output_path = Path(output_file)

    if remux_only:
        # Stream copy: No re-encoding
        cmd = [
            "ffmpeg",
            "-y",  # Overwrite output without prompting
            "-i",
            str(input_path),
            "-c",
            "copy",  # Copy video and audio streams as-is
            str(output_path),
        ]
    else:
        # Full transcode: H.264 video + AAC audio for broad compatibility
        cmd = [
            "ffmpeg",
            "-y",
            "-i",
            str(input_path),
            "-c:v",
            "libx264",  # Universal H.264 video codec
            "-preset",
            "medium",  # Balance between speed and compression
            "-crf",
            "22",  # Constant Rate Factor (18-28 is standard; lower = higher quality)
            "-c:a",
            "aac",  # Standard AAC audio codec
            "-b:a",
            "192k",  # Audio bitrate
            "-movflags",
            "+faststart",  # Optimizes headers for web streaming
            str(output_path),
        ]

    try:
        subprocess.run(cmd, check=True, capture_output=True, text=True)
        print(f"Successfully created: {output_path}")
    except subprocess.CalledProcessError as err:
        print(f"Conversion failed:\n{err.stderr}")


def batch_convert_directory(folder_path: str, remux_only: bool = False) -> None:
    """Finds all .mov files in a directory and converts them."""
    folder = Path(folder_path)
    mov_files = list(folder.glob("*.mov")) + list(folder.glob("*.MOV"))

    if not mov_files:
        print("No .mov files found.")
        return

    for mov_path in mov_files:
        print(f"Processing: {mov_path.name}...")
        convert_mov_to_mp4(str(mov_path), remux_only=remux_only)


if __name__ == "__main__":
    # Example single file conversion:
    # convert_mov_to_mp4("sample.mov")

    # Example batch directory conversion:
    batch_convert_directory("./videos", remux_only=False)