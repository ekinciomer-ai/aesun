#!/bin/bash
# Son film: iki parça paralel çizim + ses.  bash motor/film.sh kh_02_golge "/home/claude/Aile Albumunde Babam Hic Yoktu.mp4"
set -e; cd "$(dirname "$0")"; B=$1; C=$2; K=../../$B; N=$(python3 -c "import json;print(round(json.load(open('$K/zaman.json'))['DUR']*30))"); H=$((N/2)); mkdir -p /tmp/$B
curl -sI http://127.0.0.1:8140/aesun/video/kisa_hikayeler/motor/index.html | grep -q 200 || { (cd /home/claude && nohup python3 -m http.server 8140 >/dev/null 2>&1 </dev/null &); sleep 2; }
python3 cek.py $B --video /tmp/$B/a.mp4 0 $H </dev/null & python3 cek.py $B --video /tmp/$B/b.mp4 $H $N </dev/null & wait
printf "file '/tmp/$B/a.mp4'\nfile '/tmp/$B/b.mp4'\n" > /tmp/$B/l.txt
ffmpeg -v error -y -f concat -safe 0 -i /tmp/$B/l.txt -i $K/mix.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 19 -maxrate 9M -bufsize 18M -pix_fmt yuv420p -c:a aac -b:a 224k -movflags +faststart -shortest "$C" </dev/null
ffprobe -v error -show_entries stream=width,height,nb_frames,duration -of csv "$C"; ffmpeg -hide_banner -nostats -i "$C" -vf blackdetect=d=0.1:pix_th=0.06 -af silencedetect=n=-45dB:d=1.2,ebur128=peak=true -f null - </dev/null 2>&1 | grep -E "black_start|silence_start|I:|Peak:" | tail -8
