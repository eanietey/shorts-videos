node film.js still $* && ffmpeg -nostdin -loglevel error -y -pattern_type glob -i 's/*.jpg' -vf scale=300:-1,tile=${TILE:-7x4} -frames:v 1 sheet.jpg
