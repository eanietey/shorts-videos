#!/bin/bash
# bash <engine>/new.sh /tmp/film : a film folder, ready for lines.py, scenes.js, sfx.py
E="$(cd "$(dirname "$0")" && pwd)"; mkdir -p "$1/sample"; cd "$1"; for f in lib.js outro.js kit.js tail.js fonts node_modules build.sh; do ln -sfn "$E/$f" $f; done; echo "ready: $1"
