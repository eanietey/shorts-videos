#!/bin/bash
# in the film folder: bash build.sh voice | stills [t t ...] | full
set -e; export LW="$(cd "$(dirname "$(readlink -f "$0")")" && pwd)"; P=$LW/v/bin/python; cat kit.js scenes.js tail.js > film.js 2>/dev/null || true
case "$1" in
voice) $P $LW/voice.py | tee v.txt; cp voice.wav v_raw.wav;;
stills) shift; T="$*"; [ -n "$T" ] || T=$(python3 -c "
import json
T=json.load(open('time.json'))['lines'];print(*[round(l['t']+l['d']*f,2) for l in T[:-2] for f in(.35,.92)],round(T[-1]['t']+.9,2))"); rm -f sample/*; node film.js still $T 2>&1 | grep -v ' ms$\|true' || true
  ffmpeg -nostdin -loglevel error -y -pattern_type glob -i 'sample/s_*.jpg' -vf scale=270:-1,tile=9x4 -frames:v 1 sheet.jpg; echo "look at sheet.jpg";;
full) ffmpeg -nostdin -loglevel error -y -i v_raw.wav -af "bass=g=5:f=130:w=0.8,equalizer=f=350:t=q:w=1:g=-2,equalizer=f=4000:t=q:w=1:g=3,acompressor=threshold=-20dB:ratio=3.5:attack=6:release=90:makeup=2" -ar 48000 v_eq.wav
$P -c "
import soundfile as sf,numpy as np
a,s=sf.read('v_raw.wav');b,s=sf.read('v_eq.wav');r=lambda x:np.sqrt(np.mean(x[np.abs(x)>.02]**2)); sf.write('voice.wav',b*r(a)/r(b)*1.05,s)"
$P $LW/sound.py; ffmpeg -nostdin -loglevel error -y -i mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=9 -ar 48000 -c:a aac -b:a 192k a.m4a
N=$(python3 -c "import json;print(int(json.load(open('time.json'))['total']*30))"); M=$((N/2)); node film.js render 0 $M a.mp4 & node film.js render $M $N b.mp4 & wait
printf "file a.mp4\nfile b.mp4\n">l.txt; ffmpeg -nostdin -loglevel error -y -f concat -i l.txt -i a.m4a -map 0:v -map 1:a -c copy -shortest -movflags +faststart out.mp4; ffprobe -v error -show_entries format=duration,size -of csv=p=0 out.mp4;;
esac
