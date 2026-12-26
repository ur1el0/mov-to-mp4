import argparse
import os
import shutil
import subprocess
import sys
import tempfile
import whisper

def format_timestamp(seconds: float) -> str:
    """Convert seconds into SubRip (SRT) format: HH:MM:SS,mmm"""
    millisec = int((seconds % 1) * 1000)
    seconds = int(seconds)
    mins, secs = divmod(seconds, 60)
    hours, mins = divmod(mins, 60)
    return f"{hours:02d}:{mins:02d}:{secs:02d},{millisec:03d}"

def generate_srt(segments, srt_path: str):
    """Write Whisper transcription segments to an SRT file."""
    with open(srt_path, "w", encoding="utf-8") as f:
        for idx, segment in enumerate(segments, start=1):
            start = format_timestamp(segment["start"])
            end = format_timestamp(segment["end"])
            text = segment["text"].strip()
            f.write(f"{idx}\n{start} --> {end}\n{text}\n\n")

def process_video(
    input_path: str,
    output_path: str = None,
    model_size: str = "base",
    burn_captions: bool = True,
    keep_srt: bool = False
):
    if not os.path.exists(input_path):
        print(f"Error: Input file '{input_path}' not found.")
        sys.exit(1)

    base_name = os.path.splitext(input_path)[0]
    if output_path is None:
        output_path = f"{base_name}_converted.mp4"

    srt_path = f"{base_name}.srt"

    if burn_captions:
        print(f"Loading Whisper '{model_size}' model...")
        model = whisper.load_model(model_size)

        print(f"Extracting and transcribing audio from {input_path}...")
        result = model.transcribe(input_path, fp16=False)
        generate_srt(result["segments"], srt_path)
        print(f"Generated subtitles: {srt_path}")

        print(f"Converting MOV to MP4 and burning captions...")
        # Run FFmpeg with a sanitized temporary subtitle file name so special
        # characters (quotes, colons, brackets) in user paths never break or
        # inject into the libass filtergraph.
        abs_input = os.path.abspath(input_path)
        abs_output = os.path.abspath(output_path)
        subtitle_filter = (
            "subtitles=captions.srt:"
            "force_style='FontSize=16,PrimaryColour=&H00FFFFFF,Outline=1'"
        )

        ffmpeg_cmd = [
            "ffmpeg", "-y",
            "-i", abs_input,
            "-vf", subtitle_filter,
            "-c:v", "libx264",
            "-pix_fmt", "yuv420p",
            "-c:a", "aac",
            "-b:a", "192k",
            abs_output
        ]
        with tempfile.TemporaryDirectory() as tmp_dir:
            shutil.copyfile(srt_path, os.path.join(tmp_dir, "captions.srt"))
            subprocess.run(ffmpeg_cmd, check=True, cwd=tmp_dir)
    else:
        print(f"Converting {input_path} to {output_path} without captions...")
        ffmpeg_cmd = [
            "ffmpeg", "-y",
            "-i", input_path,
            "-c:v", "libx264",
            "-pix_fmt", "yuv420p",
            "-c:a", "aac",
            "-b:a", "192k",
            output_path
        ]
        subprocess.run(ffmpeg_cmd, check=True)
    print(f"Output saved to: {output_path}")

    # Clean up generated .srt unless requested
    if burn_captions and not keep_srt and os.path.exists(srt_path):
        os.remove(srt_path)

def main():
    parser = argparse.ArgumentParser(
        description="Convert MOV videos to MP4 with optional Whisper auto-captioning."
    )
    parser.add_argument("input", help="Path to input .mov file")
    parser.add_argument("-o", "--output", help="Path to output .mp4 file (optional)")
    parser.add_argument(
        "--model",
        default="base",
        choices=["tiny", "base", "small", "medium", "large"],
        help="Whisper model size (default: base)"
    )
    parser.add_argument(
        "--no-captions",
        action="store_true",
        help="Convert MOV to MP4 without generating or burning captions"
    )
    parser.add_argument(
        "--keep-srt",
        action="store_true",
        help="Keep the standalone .srt file after embedding"
    )

    args = parser.parse_args()

    process_video(
        input_path=args.input,
        output_path=args.output,
        model_size=args.model,
        burn_captions=not args.no_captions,
        keep_srt=args.keep_srt
    )

if __name__ == "__main__":
    main()