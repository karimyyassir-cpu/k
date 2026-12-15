#!/usr/bin/env bash
# Usage: tts-local.sh "<text>" out.wav [lang]  -> offline placeholder voice (robotic; final voice via paid API)
set -euo pipefail
espeak-ng -v "${3:-de}" -s 150 -w "$2" "$1"
