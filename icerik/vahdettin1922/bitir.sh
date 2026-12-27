#!/bin/bash
# bitir.sh <muzik.mp3> : tıs'sız miks + sınırlayıcı + filme ekle
set -e; F="Kahraman mi Hain mi - Bolum 3 Sultan Vahdettin.mp4"
python3 miks2.py nokta2.json ses/anl3.wav "$1" mix4.wav efekt3.py
ffmpeg -v error -y -i mix4.wav -af "highpass=f=30,lowpass=f=16000,aresample=192000,alimiter=limit=0.62:attack=1:release=80:level=disabled,aresample=48000" -c:a aac -b:a 320k -aac_coder twoloop s.m4a
ffmpeg -v error -y -i "$F" -i s.m4a -map 0:v -map 1:a -c copy -movflags +faststart y.mp4; mv y.mp4 "$F"
ffprobe -v error -show_entries format=duration -of csv=p=0 "$F"; ffmpeg -hide_banner -i "$F" -af ebur128=peak=true -f null - 2>&1 | grep -E " I:|Peak:" | tail -2
