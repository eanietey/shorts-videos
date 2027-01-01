#!/bin/bash
# one-time setup: shares python, the voice model and canvas with engine_whys
set -e; E="$(cd "$(dirname "$0")" && pwd)"; bash "$E/../engine_whys/setup.sh"; "$E/../engine_whys/v/bin/pip" -q install scipy 2>&1 | tail -1; ln -sfn "$E/../engine_whys/node_modules" "$E/node_modules"; echo "couple engine ready"
