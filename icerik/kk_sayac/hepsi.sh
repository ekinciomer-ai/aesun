#!/bin/bash
cd "$(dirname "$0")"
is(){ n=$1; kod=$(node -p "require('./bolum.js')[$n-1].kod"); s=$(printf %02d $n); [ -s out/$kod.mp4 ] && return; node motor.js r $n 0 9999 out/_$s.mp4 && ffmpeg -y -loglevel error -i out/_$s.mp4 -i ses/$s.wav -c:v libx264 -preset veryfast -threads 1 -b:v 5M -maxrate 8M -bufsize 12M -pix_fmt yuv420p -af "loudnorm=I=-14.5:TP=-2:LRA=9,aresample=48000,alimiter=limit=0.75:level=false" -c:a aac -b:a 160k -shortest -movflags +faststart out/$kod.tmp.mp4 && mv out/$kod.tmp.mp4 out/$kod.mp4; rm -f out/_$s.mp4; echo "$n $kod"; }
export -f is; seq 1 40 | xargs -P 2 -I{} bash -c 'is {}'
