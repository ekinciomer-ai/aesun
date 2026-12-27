#!/bin/bash
# teslim.sh AD NN : ör. teslim.sh VUCUT_02_GUNES 02 — /home/user/v/rc içindeki TR/EN videoyu kopyalar, 540p önizleme, whisper dökümü, kare panosu
A=$1; N=$2; H=$(cd $(dirname $0); pwd); PY=/home/user/v/venv/bin/python; cd /home/user/v/rc; D=/mnt/project-files/vucut-serisi/; mkdir -p $D
cp ${A}_TR.mp4 ${A}_EN.mp4 $D &
# önizleme ~6,6 MB olacak bit hızı (Drive aracı sınırı 7 MB)
for l in TR EN; do V=$(ffprobe -v error -show_entries format=duration -of csv=p=0 ${A}_$l.mp4 | awk '{v=int(6600*8/$1-100);print (v>850?850:v)}'); ffmpeg -v error -y -i ${A}_$l.mp4 -vf scale=540:960:flags=lanczos -c:v libx264 -preset medium -b:v ${V}k -maxrate $((V*2))k -bufsize $((V*4))k -pix_fmt yuv420p -c:a aac -b:a 96k -movflags +faststart onizleme_${N}_$l.mp4 & done; wait
$PY $H/denetle.py $N 2>/dev/null
for l in TR EN; do rm -f s_${l}_*.jpg; for t in 1 5 9 13 17 21 25 29 33 37 41 45 49 53 57 61 65 69 73 77 81 85 89 93; do ffmpeg -v error -y -ss $t -i onizleme_${N}_$l.mp4 -frames:v 1 s_${l}_$(printf %02d $t).jpg; done; $PY $H/pano.py s$l.jpg 640 s_${l}_*.jpg; done
ls -l onizleme_${N}_*; sha256sum onizleme_${N}_*
