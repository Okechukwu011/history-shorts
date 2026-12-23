#!/bin/bash
# Prepares a fresh machine: voice model (free, open source) + Python packages.
set -e; cd "$(dirname "$0")"; mkdir -p models out
for f in kokoro-v1.0.int8.onnx voices-v1.0.bin; do [ -s models/$f ] || { curl -fsSL -o models/$f.part https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f && mv models/$f.part models/$f; }; done
pip install --break-system-packages -q kokoro-onnx soundfile cairocffi numpy
fc-list | grep -q Anton || echo "WARNING: Anton font missing; captions will use a fallback font"
command -v ffmpeg >/dev/null || { echo "ffmpeg missing"; exit 1; }; echo ready
