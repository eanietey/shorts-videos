P=/home/claude/shorts-videos/engine_unsaid/v/bin/python; set -e; $P voice.py | tail -4; $P sound.py; ffmpeg -nostdin -loglevel error -y -i mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k a.m4a
N=$(python3 -c "import json;print(int(json.load(open('time.json'))['total']*30))");M=$((N/2)); (node film.js render 0 $M a.mp4 & node film.js render $M $N b.mp4 & wait)
ffmpeg -nostdin -loglevel error -y -f concat -i l.txt -i a.m4a -map 0:v -map 1:a -c copy -shortest -movflags +faststart out.mp4; ffprobe -v error -show_entries format=duration -of csv=p=0 out.mp4; cp out.mp4 "/home/claude/out/Relationship Black Box sample.mp4"
ffmpeg -nostdin -loglevel error -y -i out.mp4 -vf "fps=1/3,scale=200:-1,tile=10x2" -frames:v 1 c.jpg
