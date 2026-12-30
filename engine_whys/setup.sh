#!/bin/bash
# one-time setup: python voice, canvas for node, the voice model (about 1 minute)
cd "$(dirname "$0")"; [ -d v ] || python3 -m venv v; v/bin/pip -q install kokoro-onnx soundfile numpy 2>&1 | tail -1
for f in voices-v1.0.bin kokoro-v1.0.onnx; do [ -s $f ] || curl -sL -o $f https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f; done
[ -d node_modules ] || npm i --silent --no-fund --no-audit @napi-rs/canvas 2>&1 | tail -1; ls -la *.onnx *.bin | wc -l; node -e "require('@napi-rs/canvas');console.log('canvas ok')"
