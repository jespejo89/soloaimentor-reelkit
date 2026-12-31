#!/usr/bin/env bash
# One-time setup for a fresh session. Safe to run again.
set -e
cd "$(dirname "$0")"
pip install -q --break-system-packages kokoro-onnx soundfile numpy playwright >/dev/null 2>&1 || pip install -q kokoro-onnx soundfile numpy playwright
[ -d node_modules/gsap ] || npm install --silent --no-save gsap@3 >/dev/null
if ! command -v google-chrome >/dev/null && ! command -v chromium >/dev/null; then python3 -m playwright install chromium >/dev/null; fi
command -v ffmpeg >/dev/null || (apt-get install -y -q ffmpeg >/dev/null 2>&1 || true)
mkdir -p models
R=https://github.com/thewh1teagle/kokoro-onnx/releases/download
# The v1.1 build of kokoro-v1.0.onnx reports when each sound is spoken (needed for exact captions).
[ -s models/kokoro-v1.0-timed.onnx ] || curl -sSL -o models/kokoro-v1.0-timed.onnx $R/model-files-v1.1/kokoro-v1.0.onnx
[ -s models/voices-v1.0.bin ] || curl -sSL -o models/voices-v1.0.bin $R/model-files-v1.0/voices-v1.0.bin
echo "setup ok"
