#!/usr/bin/env bash
# Usage: qc.sh <video.mp4> [outdir]  -> spec check + one frame every 2s + contact sheet
set -euo pipefail
V="$1"; O="${2:-$(dirname "$V")/qc_$(basename "$V" .mp4)}"; mkdir -p "$O"
s=$(ffprobe -v error -select_streams v:0 -show_entries stream=codec_name,width,height,r_frame_rate,pix_fmt -of csv=p=0 "$V" | sed "s/,*$//")
a=$(ffprobe -v error -select_streams a:0 -show_entries stream=codec_name -of csv=p=0 "$V" || true)
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$V" | sed "s/,*$//")
echo "video: $s | audio: ${a:-NONE} | ${d}s"
[ "$s" = "h264,1080,1920,yuv420p,30/1" ] && [ "$a" = "aac" ] && echo "SPEC OK" || echo "SPEC FAIL (want h264,1080,1920,yuv420p,30/1 + aac)"
ffmpeg -hide_banner -loglevel error -y -i "$V" -vf fps=1/2 "$O/frame_%03d.jpg"
ffmpeg -hide_banner -loglevel error -y -i "$V" -vf "fps=1/2,scale=270:480,tile=6x3" -frames:v 1 "$O/contact_sheet.jpg"
ffmpeg -hide_banner -i "$V" -af "loudnorm=print_format=summary" -f null - 2>&1 | grep -E "Input Integrated|True Peak" || true
ffmpeg -hide_banner -i "$V" -vf "blackdetect=d=0.5:pix_th=0.05" -an -f null - 2>&1 | grep -o "black_start.*" || echo "no black segments >0.5s"
echo "frames: $O"
