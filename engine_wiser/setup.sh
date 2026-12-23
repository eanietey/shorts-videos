#!/bin/bash
# one-time setup: python packages, the channel's voice and its fonts
cd "$(dirname "$0")"; python3 -m venv v 2>/dev/null; v/bin/pip -q install kokoro-onnx soundfile numpy scipy cairocffi opencv-python-headless fonttools 2>&1 | tail -1
for f in voices-v1.0.bin kokoro-v1.0.onnx; do [ -s $f ] || curl -sL -o $f https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f; done
mkdir -p f; for p in cormorantgaramond/CormorantGaramond ebgaramond/EBGaramond cormorantgaramond/CormorantGaramond-Italic; do o=f/$(basename $p)-VF.ttf; [ -s $o ] || curl -sL -o $o "https://raw.githubusercontent.com/google/fonts/main/ofl/$p%5Bwght%5D.ttf"; done
v/bin/python prep.py && fc-cache -f && ls -la *.onnx *.bin && fc-list | grep -c Wise
