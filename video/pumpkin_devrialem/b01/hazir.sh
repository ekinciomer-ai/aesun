#!/bin/bash
cd /home/claude/p7
if [ "$1" = a ]; then ./foto 0 132 tf.txt | ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgb24 -s 810x1440 -i - -q:v 2 -start_number 1 site/d1/kap/%04d.jpg; node uc.mjs ist.json; else ./foto 132 264 tf.txt | ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgb24 -s 810x1440 -i - -q:v 2 -start_number 133 site/d1/kap/%04d.jpg; node uc.mjs dun.json dune.json; fi
echo tamam > hazir_$1.txt
