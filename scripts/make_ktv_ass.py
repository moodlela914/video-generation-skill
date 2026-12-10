#!/usr/bin/env python3
"""Generate a KTV-style ASS subtitle file from ElevenLabs word timings.

Usage:
  python3 make_ktv_ass.py --segments segments.json --output subtitles-ktv.ass

segments.json format:
  [
    {"start_offset": 0, "words": [{"text": "在", "start": 0.0, "end": 0.32}, ...]},
    {"start_offset": 10, "words": [...]},
    ...
  ]

Each word gets a \\k tag with duration in centiseconds (10 ms units),
rounded to the nearest integer. Punctuation attached to the previous
word stays in that word's \\k span; it is not a separate \\k.
Sung text turns yellow (PrimaryColour), unsung stays white (SecondaryColour).
"""
import argparse
import json
import sys


def fmt_time(seconds: float) -> str:
    seconds = max(0.0, float(seconds))
    h = int(seconds // 3600)
    m = int((seconds % 3600) // 60)
    s = int(seconds % 60)
    cs = int(round((seconds - int(seconds)) * 100))
    if cs == 100:
        s += 1
        cs = 0
    return f"{h}:{m:02d}:{s:02d}.{cs:02d}"


def build_dialogue(segment: dict) -> str:
    offset = float(segment.get("start_offset", 0))
    words = segment.get("words", [])
    if not words:
        return ""
    parts = []
    for w in words:
        text = str(w.get("text", "")).strip()
        if not text:
            continue
        dur = float(w.get("end", 0)) - float(w.get("start", 0))
        k = max(1, int(round(dur * 100)))
        parts.append(f"{{\\k{k}}}{text}")
    if not parts:
        return ""
    start = offset + float(words[0].get("start", 0))
    end = offset + float(words[-1].get("end", 0))
    body = "".join(parts)
    return f"Dialogue: 0,{fmt_time(start)},{fmt_time(end)},Default,,0,0,0,,{body}"


HEADER = """[Script Info]
Title: KTV Subtitles
ScriptType: v4.00+
PlayResX: 1280
PlayResY: 720
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,Noto Sans CJK TC,28,&H00FFFF,&HFFFFFF,&H80000000,&H80000000,0,0,0,0,100,100,0,0,1,2,0,2,10,10,36,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""


def main() -> int:
    ap = argparse.ArgumentParser(description="Make KTV ASS from ElevenLabs word timings")
    ap.add_argument("--segments", required=True, help="JSON file with segments and words")
    ap.add_argument("--output", required=True, help="Output .ass file")
    args = ap.parse_args()

    with open(args.segments, encoding="utf-8") as f:
        segments = json.load(f)

    lines = [HEADER]
    for seg in segments:
        line = build_dialogue(seg)
        if line:
            lines.append(line)

    with open(args.output, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    print(f"Wrote {args.output} with {len(lines) - 1} dialogue lines")
    return 0


if __name__ == "__main__":
    sys.exit(main())
