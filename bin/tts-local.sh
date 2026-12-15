#!/usr/bin/env bash
# Usage: tts-local.sh "<text>" out.wav  -> free offline German voice (Piper, Thorsten, CC0)
# SPEED: Piper length_scale, <1 = faster (default 0.85)
set -euo pipefail
M="$(dirname "$0")/../assets/voices/de_DE-thorsten-high.onnx"
echo "$1" | piper -m "$M" --length-scale "${SPEED:-0.85}" -f "$2" >/dev/null 2>&1
