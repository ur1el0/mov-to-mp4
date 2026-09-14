"""Caption generator for EOP101 Tech Jargon video.

Generates:
1. captions/captions.srt: Standard SRT with HTML color tags for CapCut / video players.
2. captions/captions.ass: Advanced SubStation Alpha format with exact positioning (MarginV: 480),
   font size (44pt), center alignment, and gold highlight tags.
"""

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

# Timed caption segments aligned with the 01:36 CapCut timeline
SEGMENTS = [
    (
        "00:00:00.50",
        "00:00:04.50",
        "Welcome back to my EOP101 study corner.",
    ),
    (
        "00:00:04.60",
        "00:00:09.80",
        "Today, we're decoding ten everyday words that\nmean something completely different in IT jargon.",
    ),
    (
        "00:00:10.00",
        "00:00:13.20",
        "Starting with a BUG—\nit’s not an insect,",
    ),
    (
        "00:00:13.30",
        "00:00:16.30",
        "but an unexpected code defect.",
    ),
    (
        "00:00:16.50",
        "00:00:19.20",
        "And a COOKIE isn’t a baked snack,",
    ),
    (
        "00:00:19.30",
        "00:00:23.00",
        "but client-side session data\nstored in your browser.",
    ),
    (
        "00:00:23.20",
        "00:00:26.20",
        "To BOOT doesn't mean footwear;",
    ),
    (
        "00:00:26.30",
        "00:00:30.00",
        "it's loading the OS kernel\ninto volatile RAM.",
    ),
    (
        "00:00:30.20",
        "00:00:33.00",
        "Need a PATCH?\nWe aren't mending torn clothes,",
    ),
    (
        "00:00:33.10",
        "00:00:37.00",
        "but applying a targeted\nsecurity update.",
    ),
    (
        "00:00:37.20",
        "00:00:40.50",
        "A DRIVER isn't a vehicle operator—",
    ),
    (
        "00:00:40.60",
        "00:00:45.00",
        "it's specialized software enabling\nOS-hardware communication.",
    ),
    (
        "00:00:45.20",
        "00:00:48.30",
        "And the CLOUD isn't sky vapor;",
    ),
    (
        "00:00:48.40",
        "00:00:53.00",
        "it's a distributed network\nof remote hyperscale servers.",
    ),
    (
        "00:00:53.20",
        "00:00:56.30",
        "Watch out for a VIRUS—\nit's not a biological illness,",
    ),
    (
        "00:00:56.40",
        "00:01:01.00",
        "but self-replicating malicious code\ntargeting system vulnerabilities.",
    ),
    (
        "00:01:01.20",
        "00:01:04.50",
        "When a system FREEZES,\nit's not sub-zero ice—",
    ),
    (
        "00:01:04.60",
        "00:01:08.80",
        "the UI thread is locked\nand unresponsive.",
    ),
    (
        "00:01:09.00",
        "00:01:12.20",
        "If it CRASHES,\nthat's no physical collision—",
    ),
    (
        "00:01:12.30",
        "00:01:16.50",
        "it's a fatal abnormal\nprocess termination.",
    ),
    (
        "00:01:16.80",
        "00:01:20.00",
        "Finally, SPAM isn't\ncanned luncheon meat—",
    ),
    (
        "00:01:20.10",
        "00:01:24.50",
        "it's unsolicited bulk digital messaging\nflooding your inbox.",
    ),
    (
        "00:01:24.80",
        "00:01:30.00",
        "And that’s ten occupational tech terms\nmastered for EOP101.",
    ),
    (
        "00:01:30.20",
        "00:01:34.50",
        "Happy studying!",
    ),
]


def format_srt_time(time_str: str) -> str:
    """Converts 00:00:00.50 to SRT time format: 00:00:00,500."""
    parts = time_str.split(".")
    millis = (parts[1] + "000")[:3]
    return f"{parts[0]},{millis}"


def generate_srt(output_path: Path, color_hex: str = "#FFD700") -> None:
    """Generates an .srt file with HTML font color highlighting."""
    lines = []
    for idx, (start, end, text) in enumerate(SEGMENTS, start=1):
        srt_start = format_srt_time(start)
        srt_end = format_srt_time(end)

        styled_text = text
        for term in HIGHLIGHT_TERMS:
            styled_text = styled_text.replace(
                term, f'<font color="{color_hex}"><b>{term}</b></font>'
            )

        lines.append(f"{idx}\n{srt_start} --> {srt_end}\n{styled_text}\n")

    output_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"Generated SRT: {output_path}")


def generate_ass(output_path: Path, font_size: int = 44, margin_v: int = 480) -> None:
    """Generates an .ass file with exact visual coordinates matching CapCut preview."""
    header = f"""[Script Info]
Title: EOP101 IT Jargon Captions
ScriptType: v4.00+
WrapStyle: 0
ScaledBorderAndShadow: yes
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,Arial,{font_size},&H00FFFFFF,&H000000FF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,2.5,1,2,40,40,{margin_v},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    events = []
    for start, end, text in SEGMENTS:
        # Convert newlines to ASS line breaks (\N)
        ass_text = text.replace("\n", "\\N")
        for term in HIGHLIGHT_TERMS:
            ass_text = ass_text.replace(
                term, f"{{\\c&H00D7FF&}}{{\\b1}}{term}{{\\b0}}{{\\c&HFFFFFF&}}"
            )
        events.append(f"Dialogue: 0,{start},{end},Default,,0,0,0,,{ass_text}")

    output_path.write_text(header + "\n".join(events) + "\n", encoding="utf-8")
    print(f"Generated ASS: {output_path}")


if __name__ == "__main__":
    out_dir = Path("captions")
    out_dir.mkdir(exist_ok=True)

    generate_srt(out_dir / "captions.srt")
    generate_ass(out_dir / "captions.ass")
