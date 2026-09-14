import subprocess
from pathlib import Path


def convert_mov_to_mp4(
    input_file: str, output_file: str | None = None, remux_only: bool = True
) -> bool:
    """Converts a QuickTime .mov video file to an .mp4 container using FFmpeg.

    Containers vs. Codecs:
        - .mov and .mp4 are container formats (envelopes holding video, audio, and metadata).
        - A video stream inside a container is compressed using a specific codec
          (e.g., HEVC/H.265 or AVC/H.264).
        - Many modern cameras (such as iPhones) record video using HEVC (H.265) + AAC audio
          inside a QuickTime (.mov) wrapper.

    Conversion Modes:
        1. Remux / Stream Copy (`remux_only=True`):
           - Transfers the existing encoded video and audio streams directly into
             the .mp4 container without decompressing or re-encoding (`-c copy`).
           - Benefits:
               * Virtually instantaneous (typically < 0.2s per video).
               * 100% lossless: Original pixel-for-pixel quality and frame rate preserved.
               * Preserves camera rotation metadata (e.g., iPhone -90° portrait display matrix).
               * Zero heavy CPU/GPU workload.
               * Works out-of-the-box on Linux distros (e.g. Fedora) with `ffmpeg-free`
                 because no proprietary encoder or decoder licenses are invoked.
           - Caveat: Retains the source video codec (e.g., HEVC). The resulting .mp4
             plays on all modern media players, browsers, and mobile devices, but
             legacy players without HEVC decoders may require codec installation.

        2. Full Transcode (`remux_only=False`):
           - Decodes the original video stream and re-encodes it into universal
             H.264 video (`libx264`) and AAC audio (`aac`).
           - Benefits: Universal compatibility across older TVs, legacy media players,
             and older web browsers.
           - Caveats:
               * CPU-intensive and takes much longer (10-30+ seconds per file).
               * Minor lossy recompression (controlled via CRF).
               * Requires an FFmpeg build that includes `libx264` (on Fedora, this
                 requires full `ffmpeg` from RPM Fusion: `sudo dnf swap ffmpeg-free ffmpeg`).

    :param input_file: Path to the source .mov file.
    :param output_file: Target destination path for the .mp4 file.
                        If omitted, defaults to the same path with a .mp4 extension.
    :param remux_only: When True, copies streams losslessly without re-encoding.
                       When False, re-encodes video to H.264 and audio to AAC.
    :return: True if conversion succeeded, False otherwise.
    """
    input_path = Path(input_file)
    if not input_path.is_file():
        raise FileNotFoundError(f"Source file not found: {input_file}")

    # Default output path to match the input filename with .mp4 suffix
    if output_file is None:
        output_path = input_path.with_suffix(".mp4")
    else:
        output_path = Path(output_file)

    # Ensure parent directory of the output file exists
    output_path.parent.mkdir(parents=True, exist_ok=True)

    if remux_only:
        # Stream copy command:
        # -y         : Overwrite output file without asking for confirmation
        # -i <path>  : Path to the input video
        # -c copy    : Copy all video and audio streams as-is without re-encoding
        cmd = [
            "ffmpeg",
            "-y",
            "-i",
            str(input_path),
            "-c",
            "copy",
            str(output_path),
        ]
    else:
        # Full transcode command:
        # -c:v libx264      : High-compatibility H.264 video codec
        # -preset medium    : Balance between encoding speed and file compression
        # -crf 22           : Constant Rate Factor (0-51 scale: lower is higher quality; 18-28 is standard)
        # -c:a aac          : Standard Advanced Audio Coding codec
        # -b:a 192k         : Audio bitrate (192 kbps offers pristine stereo sound)
        # -movflags +faststart: Moves the index (moov atom) to the front of the file,
        #                     allowing immediate web streaming playback before full download
        cmd = [
            "ffmpeg",
            "-y",
            "-i",
            str(input_path),
            "-c:v",
            "libx264",
            "-preset",
            "medium",
            "-crf",
            "22",
            "-c:a",
            "aac",
            "-b:a",
            "192k",
            "-movflags",
            "+faststart",
            str(output_path),
        ]

    try:
        # Run FFmpeg synchronously and capture output for diagnostics
        subprocess.run(cmd, check=True, capture_output=True, text=True)
        print(f"Successfully created: {output_path}")
        return True
    except subprocess.CalledProcessError as err:
        print(f"Conversion failed for {input_path.name}:\n{err.stderr.strip()}")
        return False


def batch_convert_directory(
    folder_path: str, output_dir: str | None = None, remux_only: bool = True
) -> None:
    """Finds all QuickTime .mov files in a directory and converts them to .mp4.

    Features:
        - Case-insensitive search: Matches both lowercase (.mov) and uppercase (.MOV) extensions.
        - Deduplication: Uses a set union to avoid processing duplicate files on
          case-insensitive filesystems (macOS / Windows).
        - Dedicated Output Directory: Optionally redirects all converted videos into a
          separate folder, leaving the source directory untouched.

    :param folder_path: Directory containing the source .mov files.
    :param output_dir: Destination folder for the .mp4 files (optional).
                       If not specified, .mp4 files are saved beside their source files.
    :param remux_only: If True, copies streams without re-encoding (instant & lossless).
    """
    folder = Path(folder_path)
    if not folder.is_dir():
        print(f"Directory not found: {folder_path}")
        return

    # Gather all .mov and .MOV files while avoiding duplicates on case-insensitive systems
    mov_files = sorted(set(folder.glob("*.mov")) | set(folder.glob("*.MOV")))

    if not mov_files:
        print(f"No .mov or .MOV files found in: {folder_path}")
        return

    # Determine destination folder (defaulting to the source folder if none provided)
    out_folder = Path(output_dir) if output_dir else folder
    out_folder.mkdir(parents=True, exist_ok=True)

    print(f"Found {len(mov_files)} video(s) to process. Output directory: {out_folder}")

    successful = 0
    for mov_path in mov_files:
        print(f"Processing: {mov_path.name}...")
        target_path = out_folder / f"{mov_path.stem}.mp4"
        if convert_mov_to_mp4(str(mov_path), output_file=str(target_path), remux_only=remux_only):
            successful += 1

    print(f"\nFinished! Successfully converted {successful}/{len(mov_files)} video(s).")


if __name__ == "__main__":
    # --------------------------------------------------------------------------
    # USAGE EXAMPLES:
    # --------------------------------------------------------------------------
    #
    # 1. Single file conversion:
    #    convert_mov_to_mp4("sample.mov", output_file="sample.mp4", remux_only=True)
    #
    # 2. Batch directory conversion (saves .mp4 files into ./converted_videos):
    batch_convert_directory(
        folder_path="./videos",
        output_dir="./converted_videos",
        remux_only=True,
    )