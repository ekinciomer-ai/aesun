#!/bin/bash
# son.sh <konu> <iş klasörü> <müzik.mp3> <KOD> : makine-<konu> dalındaki parçaları alır; miks, üst katman ve son birleştirmeyi yapar. <iş>/<KOD>.mp4 (≈55 MB) çıkar.
set -e; K=$1; W=$2; M=$3; KOD=$4; B=$(cd "$(dirname "$0")" && pwd); cd "$B"; mkdir -p "$W"
if [ -z "$HAZIR" ]; then git fetch -q origin "makine-$K"; rm -rf "$W/p"; mkdir -p "$W/p"; git -C "$(git rev-parse --show-toplevel)" archive FETCH_HEAD | tar x -C "$W/p"
for f in "$W"/p/parca_*.mp4; do echo "file '$f'"; done > "$W/l.txt"; ffmpeg -nostdin -loglevel error -y -f concat -safe 0 -i "$W/l.txt" -c copy "$W/ham.mp4"; fi   # HAZIR=1: ham.mp4 elle hazırlandı (ek.py)
ffmpeg -nostdin -loglevel error -y -i $K/anlatim.m4a -ac 1 -ar 48000 "$W/an.wav"; python3 miks.py $K/nokta.json "$W/an.wav" "$M" "$W/ses.wav"
N=$(python3 -c "import json;print(len(json.load(open('$K/nokta.json'))['K']))"); H=$((N / 2)); [ "$(ffprobe -v error -count_packets -show_entries stream=nb_read_packets -of csv=p=0 "$W/ham.mp4")" = "$N" ]
A=0 B=$H python3 ust.py "$W/ham.mp4" $K/nokta.json $K/alt.json x "$W/g1.mp4" & p1=$!; A=$H B=$N python3 ust.py "$W/ham.mp4" $K/nokta.json $K/alt.json x "$W/g2.mp4" & p2=$!; wait $p1; wait $p2
printf "file '$W/g1.mp4'\nfile '$W/g2.mp4'\n" > "$W/g.txt"
ffmpeg -nostdin -loglevel error -y -f concat -safe 0 -i "$W/g.txt" -i "$W/ses.wav" -map 0:v -map 1:a -c:v libx264 -preset medium -b:v 6500k -maxrate 11M -bufsize 16M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 256k -movflags +faststart -shortest "$W/$KOD.mp4"
ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_name,width,height,nb_frames -of csv=p=0 "$W/$KOD.mp4"
