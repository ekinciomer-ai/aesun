#!/bin/bash
# kullanım: ascii_hepsi.sh  (sıra: a04tr a04en a01en a02en a03en)
H=/home/user/aesun/icerik/kozmos/hat/ascii; O=/tmp/kz/out; mkdir -p $O
is(){ kod=$1; seri=$2; dil=$3; d=/tmp/kz/$4
  [ -f $O/$kod.mp4 ] && { echo "var $kod"; return; }
  S=$(python3 -c "import json;print(','.join(map(str,json.load(open('$d/plan.json'))['sureler'])))")
  ST=$(python3 -c "import json;print(','.join(map(str,json.load(open('$d/plan.json'))['starts'])))")
  cd $H/$seri
  echo ">> $kod $(date +%T)"
  DIL=$dil SURELER=$S ALTYAZI=$d/altyazi.json DIL_EKSIK=$O/${kod}_eksik.json PYTHONPATH=$H/ortak python3 render_$seri.py $O/${kod}_v.mp4 > $O/${kod}.log 2>&1 || { echo "HATA $kod"; return; }
  STARTS=$ST python3 audio_$seri.py $O/${kod}_m.wav >> $O/${kod}.log 2>&1 || { echo "HATA ses $kod"; return; }
  ffmpeg -y -loglevel error -i $O/${kod}_v.mp4 -i $O/${kod}_m.wav -i $d/ses_zaman.wav -filter_complex "[1:a]volume=0.5[m];[2:a]aresample=44100[v];[m][v]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -ar 44100 -shortest $O/$kod.mp4 && echo "ok $kod $(date +%T)"
}
is KZ_ASCII_04_SALINCAK salincak tr a04tr
is KZEN_ASCII_04_SALINCAK salincak en a04en
is KZEN_ASCII_01_DONME_DOLAP dolap en a01en
is KZEN_ASCII_02_HIZ_TRENI tren en a02en
is KZEN_ASCII_03_ATLIKARINCA karusel en a03en
echo BITTI
