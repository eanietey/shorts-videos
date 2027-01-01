#!/bin/bash
# in the film folder: bash build.sh voice | stills [t t ...] | full
set -e; E="$(cd "$(dirname "$(readlink -f "$0")")" && pwd)"; export WH="$E/../engine_whys"; P=$WH/v/bin/python
case "$1" in
voice) $P $E/voice.py;;
stills) cat kit.js scenes.js tail.js > film.js; shift; T="$*"; [ -n "$T" ] || T=$(python3 -c "
import json
T=json.load(open('time.json'))['lines'];print(*[round(l['t']+l['d']*.8,2) for l in T])")
  node film.js still $T; ffmpeg -nostdin -loglevel error -y -pattern_type glob -i 's/*.jpg' -vf scale=270:-1,tile=9x6 -frames:v 1 sheet.jpg; echo "look at sheet.jpg";;
full) cat kit.js scenes.js tail.js > film.js; $P $E/sound.py; ffmpeg -nostdin -loglevel error -y -i mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k a.m4a
N=$(python3 -c "import json;print(int(json.load(open('time.json'))['total']*30))"); M=$((N/2)); node film.js render 0 $M a.mp4 & p=$!; node film.js render $M $N b.mp4; wait $p
printf "file a.mp4\nfile b.mp4\n">l.txt; ffmpeg -nostdin -loglevel error -y -f concat -i l.txt -i a.m4a -map 0:v -map 1:a -c copy -shortest -movflags +faststart out.mp4; ffprobe -v error -show_entries format=duration,size -of csv=p=0 out.mp4
ffmpeg -nostdin -loglevel error -y -i out.mp4 -vf "fps=1/3,scale=240:-1,tile=8x3" -frames:v 1 frames.jpg; echo "look at frames.jpg";;
esac
