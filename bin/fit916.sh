#!/usr/bin/env bash
# Usage: fit916.sh <in image> <out.jpg>  -> 1080x1920: whole photo, scaled to 1080 wide, over a blurred cover-crop of itself
set -euo pipefail
[ -e "$2" ] && { echo "refusing to overwrite $2"; exit 1; }
convert "$1" -auto-orient \( +clone -resize 1080x1920^ -gravity center -extent 1080x1920 -blur 0x30 -modulate 70 \) \
  \( -clone 0 -resize 1350x1920 -gravity center -crop 1080x0+0+0 +repage \) -delete 0 -gravity center -geometry +0-230 -composite -quality 92 "$2"
