#!/usr/bin/env bash
# Reinstall everything the studio needs in a fresh container
set -euo pipefail
cd "$(dirname "$0")"
apt-get update -qq && apt-get install -y -qq espeak-ng sox fonts-dejavu-core fonts-liberation fonts-noto-core && pip3 install -q --break-system-packages piper-tts
pip3 install -q --break-system-packages yt-dlp faster-whisper
(cd templates/remotion && npm install --silent)
for p in projects/*/remotion; do ln -sfn ../../../templates/remotion/node_modules "$p/node_modules"; done   # relative, so links survive moving the repo
V=assets/voices; mkdir -p $V; for f in de_DE-thorsten-high.onnx de_DE-thorsten-high.onnx.json; do [ -s $V/$f ] || curl -sfL -o $V/$f https://huggingface.co/rhasspy/piper-voices/resolve/main/de/de_DE/thorsten/high/$f; done
