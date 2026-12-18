#!/bin/bash
# kullanım: uret.sh <sayfa> <ONEK> kare1 kare2 kare3
set -e
D=/mnt/project-files/testit3d; K=$D/kaynak; O=$D/kareler
curl -s -o /dev/null http://127.0.0.1:8765/ || (cd $K && nohup python3 -m http.server 8765 --bind 127.0.0.1 >/tmp/srv.log 2>&1 &); sleep 1
S=$1; P=$2; shift 2
SAYFA=$S ONEK=$P timeout 600 node $K/render.mjs x $O "$@" 2>&1 | grep -E "^ok|err" || true
args=(); f=""; i=0
for k in "$@"; do args+=(-i $O/${P}_$k.png); f="$f[$i]scale=720:-1[v$i];"; i=$((i+1)); done
st=""; for j in $(seq 0 $((i-1))); do st="$st[v$j]"; done
ffmpeg -loglevel error -y "${args[@]}" -filter_complex "${f}${st}hstack=$i" -q:v 3 $O/${P}_pano.jpg && echo pano
