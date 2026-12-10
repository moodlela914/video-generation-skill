#!/usr/bin/env bash
# Combine 6 video clips + narration mix + KTV ASS subtitles into a final MP4.
# Usage: ./combine_video.sh <project_dir> <slug> [total_seconds]
# Example: ./combine_video.sh ~/workspace/video-example-60s muse-example-60s 60
# Expects in <project_dir>:
#   concat.txt, audio/narration_mix.mp3, subtitles-ktv.ass
# Produces: <project_dir>/output/<slug>-final.mp4
set -euo pipefail

PROJECT="${1:?project dir required}"
SLUG="${2:?slug required}"
TOTAL="${3:-60}"

cd "$PROJECT"
mkdir -p output

echo "== 1. concat clips =="
ffmpeg -y -v error -f concat -safe 0 -i concat.txt -c copy output/combined_raw.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 output/combined_raw.mp4

echo "== 2. final mix (KTV ASS + audio) =="
ffmpeg -y -v error -i output/combined_raw.mp4 -i audio/narration_mix.mp3 \
  -filter_complex "[0:v]subtitles='$PROJECT/subtitles-ktv.ass'[v];[0:a]volume=0.15[bgm];[1:a]volume=1.0[nar];[bgm][nar]amix=inputs=2:normalize=0[aout]" \
  -map "[v]" -map "[aout]" -c:v libx264 -preset medium -crf 20 -c:a aac -b:a 192k -t "$TOTAL" \
  "output/${SLUG}-final.mp4"

ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_name,width,height -of default=noprint_wrappers=1 "output/${SLUG}-final.mp4"
ls -lh "output/${SLUG}-final.mp4"
echo "Done."
