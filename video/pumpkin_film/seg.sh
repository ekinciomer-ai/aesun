#!/bin/bash
# seg.sh <story> <n1> <n2> <from> <to> <out>  — iki yarıyı birleştirir, segmentin mix sesini ekler (1080x1920 değil, ara dosya)
S=/root/tampon/yumurta-stili/stories/$1/out
printf "file '%s'\nfile '%s'\n" $S/$2.mp4 $S/$3.mp4 > /tmp/l_$6.txt
ffmpeg -v error -y -f concat -safe 0 -i /tmp/l_$6.txt -ss $4 -t $(python3 -c "print($5-$4)") -i /root/tampon/yumurta-stili/stories/$1/audio/mix.wav -map 0:v -map 1:a -c:v libx264 -crf 14 -preset fast -pix_fmt yuv420p -c:a pcm_s16le -shortest /home/claude/film/$6.mkv
ffprobe -v error -show_entries format=duration -of csv=p=0 /home/claude/film/$6.mkv
