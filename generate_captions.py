"""Single-line Caption Generator & Video Burn-in Tool for EOP101 Tech Jargon.

Features:
- Single-line captions only (compact, non-intrusive, never crowds the screen).
- Accurately synchronized to context/EOP.mp4 (96.9s duration).
- Highlights the 10 IT jargons (BUG, COOKIE, BOOT, PATCH, DRIVER, CLOUD, VIRUS, FREEZES, CRASHES, SPAM).
- Exports:
    1. captions/captions.srt: Clean single-line SRT for CapCut import (no broken HTML tags).
    2. captions/captions.ass: Styled ASS with exact 720x1280 coordinates (MarginV: 320, Fontsize: 32)
       and vibrant gold highlighting.
    3. Optional direct video burning via FFmpeg: burns captions directly into context/EOP.mp4.
"""

import subprocess
from pathlib import Path

# The 10 IT Jargon terms to highlight
HIGHLIGHT_TERMS = [
    "BUG",
    "COOKIE",
    "BOOT",
    "PATCH",
    "DRIVER",
    "CLOUD",
    "VIRUS",
    "FREEZES",
    "CRASHES",
    "SPAM",
]

# Single-line segments timed accurately to speech in context/EOP.mp4 (96.9s total)
SINGLE_LINE_SEGMENTS = [
    ("00:00:00.20", "00:00:02.80", "Welcome back to my EOP101 study corner."),
    ("00:00:03.00", "00:00:05.50", "Today, we're decoding ten everyday words"),
    (
        "00:00:05.60",
        "00:00:08.30",
        "that mean something completely different in IT jargon.",
    ),
    ("00:00:08.50", "00:00:10.50", "Starting with a BUG—"),
    ("00:00:10.60", "00:00:12.70", "it’s not an insect,"),
    ("00:00:13.00", "00:00:16.80", "but an unexpected code defect."),
    ("00:00:17.50", "00:00:20.20", "And a COOKIE isn’t a baked snack,"),
    (
        "00:00:20.50",
        "00:00:24.20",
        "but client-side session data stored in your browser.",
    ),
    ("00:00:25.00", "00:00:27.60", "To BOOT doesn't mean footwear;"),
    ("00:00:27.80", "00:00:31.80", "it's loading the OS kernel into volatile RAM."),
    ("00:00:32.40", "00:00:34.80", "Need a PATCH?"),
    ("00:00:34.90", "00:00:37.20", "We aren't mending torn clothes,"),
    ("00:00:37.30", "00:00:39.80", "but applying a targeted security update."),
    ("00:00:40.50", "00:00:43.20", "A DRIVER isn't a vehicle operator—"),
    (
        "00:00:43.50",
        "00:00:47.80",
        "it's specialized software enabling OS-hardware communication.",
    ),
    ("00:00:48.50", "00:00:51.00", "And the CLOUD isn't sky vapor;"),
    (
        "00:00:51.20",
        "00:00:55.60",
        "it's a distributed network of remote hyperscale servers.",
    ),
    ("00:00:56.50", "00:00:58.80", "Watch out for a VIRUS—"),
    ("00:00:58.90", "00:01:01.20", "it's not a biological illness,"),
    (
        "00:01:01.30",
        "00:01:05.80",
        "but self-replicating malicious code targeting system vulnerabilities.",
    ),
    ("00:01:07.00", "00:01:10.50", "When a system FREEZES, it's not sub-zero ice—"),
    ("00:01:10.80", "00:01:14.00", "the UI thread is locked and unresponsive."),
    ("00:01:14.50", "00:01:17.50", "If it CRASHES, that's no physical collision—"),
    ("00:01:17.80", "00:01:21.00", "it's a fatal abnormal process termination."),
    ("00:01:21.50", "00:01:24.50", "Finally, SPAM isn't canned luncheon meat—"),
    (
        "00:01:24.80",
        "00:01:29.00",
        "it's unsolicited bulk digital messaging flooding your inbox.",
    ),
    (
        "00:01:30.00",
        "00:01:34.00",
        "And that’s ten occupational tech terms mastered for EOP101.",
    ),
    ("00:01:34.20", "00:01:36.50", "Happy studying!"),
]


def format_srt_time(time_str: str) -> str:
    """Converts 00:00:00.50 to SRT time format: 00:00:00,500."""
    parts = time_str.split(".")
    millis = (parts[1] + "000")[:3]
    return f"{parts[0]},{millis}"


def generate_srt(output_path: Path) -> None:
    """Generates a clean single-line .srt file for CapCut without broken HTML tags."""
    lines = []
    for idx, (start, end, text) in enumerate(SINGLE_LINE_SEGMENTS, start=1):
        srt_start = format_srt_time(start)
        srt_end = format_srt_time(end)
        # Ensure text has no line breaks
        single_line_text = text.replace("\n", " ").strip()
        lines.append(f"{idx}\n{srt_start} --> {srt_end}\n{single_line_text}\n")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"Generated clean single-line SRT for CapCut: {output_path}")


def generate_ass(
    output_path: Path,
    play_res_x: int = 720,
    play_res_y: int = 1280,
    font_size: int = 30,
    margin_v: int = 320,
) -> None:
    """Generates a single-line .ass file matching the video aspect ratio and position.

    :param output_path: Target path for the .ass file.
    :param play_res_x: Video width (720 for EOP.mp4).
    :param play_res_y: Video height (1280 for EOP.mp4).
    :param font_size: Compact font size in points (30pt looks sleek and compact on 720x1280).
    :param margin_v: Vertical distance from bottom (320px positions it at lower-third over wrist).
    """
    header = f"""[Script Info]
Title: EOP101 IT Jargon Captions
ScriptType: v4.00+
WrapStyle: 2
ScaledBorderAndShadow: yes
PlayResX: {play_res_x}
PlayResY: {play_res_y}

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,Arial,{font_size},&H00FFFFFF,&H000000FF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,2.0,1.0,2,30,30,{margin_v},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    events = []
    for start, end, text in SINGLE_LINE_SEGMENTS:
        # Guarantee single line: replace any newlines with space
        ass_text = text.replace("\n", " ").strip()

        # Apply vibrant gold/yellow highlight & bold to each jargon term
        for term in HIGHLIGHT_TERMS:
            if term in ass_text:
                # &H00D7FF& in ASS BGR format is #FFD700 (Gold)
                ass_text = ass_text.replace(
                    term, f"{{\\c&H00D7FF&}}{{\\b1}}{term}{{\\b0}}{{\\c&HFFFFFF&}}"
                )
        events.append(f"Dialogue: 0,{start},{end},Default,,0,0,0,,{ass_text}")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(header + "\n".join(events) + "\n", encoding="utf-8")
    print(f"Generated single-line ASS with gold highlights: {output_path}")


def burn_captions_to_video(
    video_input: str, ass_subtitles: str, video_output: str
) -> bool:
    """Burns .ass subtitles into the video using FFmpeg.

    Preserves original audio without re-encoding, and encodes video with libopenh264
    for 100% native compatibility on Fedora.
    """
    input_path = Path(video_input)
    sub_path = Path(ass_subtitles)
    out_path = Path(video_output)

    if not input_path.is_file():
        print(f"Input video not found: {video_input}")
        return False
    if not sub_path.is_file():
        print(f"Subtitle file not found: {ass_subtitles}")
        return False

    out_path.parent.mkdir(parents=True, exist_ok=True)

    cmd = [
        "ffmpeg",
        "-y",
        "-i",
        str(input_path),
        "-vf",
        f"subtitles={sub_path}",
        "-c:v",
        "libopenh264",
        "-b:v",
        "4000k",
        "-c:a",
        "copy",
        str(out_path),
    ]

    print(f"Burning captions into {out_path.name} using FFmpeg...")
    try:
        subprocess.run(cmd, check=True, capture_output=True, text=True)
        print(f"Successfully generated captioned video: {out_path}")
        return True
    except subprocess.CalledProcessError as err:
        print(f"Burn-in failed:\n{err.stderr.strip()}")
        return False


if __name__ == "__main__":
    out_dir = Path("captions")
    srt_file = out_dir / "captions.srt"
    ass_file = out_dir / "captions.ass"

    # 1. Generate single-line caption files
    generate_srt(srt_file)
    generate_ass(ass_file, play_res_x=720, play_res_y=1280, font_size=30, margin_v=320)

    # 2. Burn captions into context/EOP.mp4 to produce a ready-to-view video
    eop_video = Path("context/EOP.mp4")
    if eop_video.is_file():
        burn_captions_to_video(
            video_input="context/EOP.mp4",
            ass_subtitles="captions/captions.ass",
            video_output="context/EOP_captioned.mp4",
        )
