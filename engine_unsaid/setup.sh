#!/bin/bash
# one-time setup: python packages, the voice model and the channel's fonts
cd "$(dirname "$0")"; python3 -m venv v 2>/dev/null; v/bin/pip -q install kokoro-onnx soundfile numpy scipy cairocffi opencv-python-headless 2>&1 | tail -1
for f in voices-v1.0.bin kokoro-v1.0.onnx; do [ -s $f ] || curl -sL -o $f https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f; done
mkdir -p ~/.fonts && cp fonts/*.ttf ~/.fonts/ && fc-cache -f >/dev/null 2>&1; ls -la kokoro-v1.0.onnx voices-v1.0.bin; fc-list | grep -c Uns
