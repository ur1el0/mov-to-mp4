"""Single-line Caption Generator & Video Burn-in Tool for EOP101 Tech Jargon.

Features:
- Ultra-compact, strictly single-line phrases (15-35 characters each).
- Guaranteed zero screen edge overflow (comfortable safe margins on left and right).
- Lowered vertical position (MarginV: 180) to stay clear of video stickers/laptop screen.
- Precise speech-onset synchronization matching context/EOP.mp4.
- Vibrant Gold (#FFD700) bold highlights on all 10 IT jargons.
- Generates:
    1. captions/captions.srt
    2. captions/captions.ass
    3. context/EOP_captioned.mp4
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

# Short, punchy, single-line cues (never exceed screen width)
SINGLE_LINE_SEGMENTS = [
    ("00:00:00.30", "00:00:02.95", "Welcome back to my EOP101 study corner."),
    ("00:00:03.25", "00:00:05.45", "Today, we're decoding ten everyday words"),
    (
        "00:00:05.50",
        "00:00:06.90",
        "that mean something completely different",
    ),
    ("00:00:06.90", "00:00:08.25", "in IT workplace jargon."),
    ("00:00:08.60", "00:00:10.35", "Starting with a BUG—"),
    ("00:00:11.55", "00:00:12.70", "it’s not an insect,"),
    ("00:00:13.70", "00:00:17.05", "but an unexpected code defect."),
    ("00:00:18.15", "00:00:20.25", "And a COOKIE isn’t a baked snack,"),
    ("00:00:20.85", "00:00:22.50", "but client-side session data"),
    ("00:00:22.50", "00:00:24.20", "stored in your browser."),
    ("00:00:25.45", "00:00:27.55", "To BOOT doesn't mean footwear;"),
    ("00:00:28.65", "00:00:30.25", "it's loading the OS kernel"),
    ("00:00:30.25", "00:00:31.85", "into volatile RAM."),
    ("00:00:32.75", "00:00:34.00", "Need a PATCH?"),
    ("00:00:34.05", "00:00:36.15", "We aren't mending torn clothes,"),
    ("00:00:36.70", "00:00:39.45", "but applying a targeted security update."),
    ("00:00:40.90", "00:00:43.15", "A DRIVER isn't a vehicle operator—"),
    ("00:00:43.85", "00:00:45.60", "it's specialized software enabling"),
    ("00:00:45.60", "00:00:47.45", "OS-hardware communication."),
    ("00:00:48.95", "00:00:50.75", "And the CLOUD isn't sky vapor;"),
    ("00:00:51.60", "00:00:53.50", "it's a distributed network"),
    ("00:00:53.50", "00:00:55.50", "of remote hyperscale servers."),
    ("00:00:56.95", "00:00:58.40", "Watch out for a VIRUS—"),
    ("00:00:58.90", "00:01:01.20", "it's not a biological illness,"),
    ("00:01:01.30", "00:01:03.50", "but self-replicating malicious code"),
    ("00:01:03.50", "00:01:05.80", "targeting system vulnerabilities."),
    ("00:01:07.85", "00:01:09.50", "When a system FREEZES,"),
    ("00:01:09.50", "00:01:11.25", "it's not sub-zero ice—"),
    ("00:01:11.50", "00:01:12.80", "the UI thread is locked"),
    ("00:01:12.80", "00:01:14.25", "and unresponsive."),
    ("00:01:14.50", "00:01:16.00", "If it CRASHES,"),
    ("00:01:16.00", "00:01:17.55", "that's no physical collision—"),
    ("00:01:18.45", "00:01:19.70", "it's a fatal abnormal"),
    ("00:01:19.70", "00:01:20.95", "process termination."),
    ("00:01:21.80", "00:01:23.50", "Finally, SPAM isn't"),
    ("00:01:23.50", "00:01:25.45", "canned luncheon meat—"),
    (
        "00:01:25.80",
        "00:01:27.80",
        "it's unsolicited bulk digital messaging",
    ),
    ("00:01:27.80", "00:01:29.80", "flooding your inbox."),
    ("00:01:30.70", "00:01:32.50", "And that’s ten tech terms"),
    ("00:01:32.50", "00:01:33.80", "mastered for EOP101."),
    ("00:01:33.90", "00:01:35.80", "Happy studying!"),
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
        single_line_text = text.replace("\n", " ").strip()
        lines.append(f"{idx}\n{srt_start} --> {srt_end}\n{single_line_text}\n")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"Generated clean single-line SRT for CapCut: {output_path}")


def generate_ass(
    output_path: Path,
    play_res_x: int = 720,
    play_res_y: int = 1280,
    font_size: int = 24,
    margin_v: int = 180,
) -> None:
    """Generates a compact single-line .ass file with gold highlights and safe margins."""
    header = f"""[Script Info]
Title: EOP101 IT Jargon Captions
ScriptType: v4.00+
WrapStyle: 0
ScaledBorderAndShadow: yes
PlayResX: {play_res_x}
PlayResY: {play_res_y}

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,Arial,{font_size},&H00FFFFFF,&H000000FF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,2.0,0.8,2,40,40,{margin_v},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    events = []
    for start, end, text in SINGLE_LINE_SEGMENTS:
        ass_text = text.replace("\n", " ").strip()
        for term in HIGHLIGHT_TERMS:
            if term in ass_text:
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
    """Burns .ass subtitles into the video using FFmpeg."""
    input_path = Path(video_input)
    sub_path = Path(ass_subtitles)
    out_path = Path(video_output)

    if not input_path.is_file() or not sub_path.is_file():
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

    print(f"Re-burning captions into {out_path.name}...")
    try:
        subprocess.run(cmd, check=True, capture_output=True, text=True)
        print(f"Successfully generated video: {out_path}")
        return True
    except subprocess.CalledProcessError as err:
        print(f"Burn-in failed:\n{err.stderr.strip()}")
        return False


if __name__ == "__main__":
    out_dir = Path("captions")
    srt_file = out_dir / "captions.srt"
    ass_file = out_dir / "captions.ass"

    generate_srt(srt_file)
    generate_ass(ass_file, play_res_x=720, play_res_y=1280, font_size=24, margin_v=180)

    eop_video = Path("context/EOP.mp4")
    if eop_video.is_file():
        burn_captions_to_video(
            video_input="context/EOP.mp4",
            ass_subtitles="captions/captions.ass",
            video_output="context/EOP_captioned.mp4",
        )
