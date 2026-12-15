#!/usr/bin/env bash
# Usage: export.sh <input> <output.mp4>  -> MP4 1080x1920 9:16 30fps H.264 + AAC, -14 LUFS. Never overwrites.
set -euo pipefail
[ $# -eq 2 ] || { echo "usage: $0 <in> <out.mp4>"; exit 1; }
[ -e "$2" ] && { echo "refusing to overwrite $2"; exit 1; }
ffmpeg -hide_banner -loglevel error -n -i "$1" \
  -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1,format=yuv420p" \
  -c:v libx264 -profile:v high -preset slow -crf 18 -movflags +faststart \
  -af "loudnorm=I=-14:TP=-1.5:LRA=11" -c:a aac -b:a 192k -ar 48000 "$2"
echo "exported $2"
