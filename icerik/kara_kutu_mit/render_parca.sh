#!/bin/bash
# kullanım: ./render_parca.sh N END  — 6 sn'lik parçalarla, her parça yeni tarayıcı; takılırsa timeout ile yeniden
N=$1; END=$2; cd /home/claude/aesun/icerik/kara_kutu_mit; mkdir -p fm$N
EXP=$(python3 -c "print(round(($END+0.05)*24))")
for pass in 1 2 3 4 5 6; do
  t=0
  while python3 -c "import sys;sys.exit(0 if $t<$END+0.05 else 1)"; do
    t2=$(python3 -c "print(min($t+6,$END+0.05))")
    a=$(python3 -c "print(round($t*24))"); b=$(python3 -c "print(round($t2*24))"); miss=0
    for ((i=a;i<b;i++)); do [ -f fm$N/$(printf 'f_%05d.jpg' $i) ] || { miss=1; break; }; done
    if [ $miss = 1 ]; then RF=renderMit$N timeout 300 node render.mjs 540 960 24 $t $t2 fm$N > lrp$N.txt 2>&1; pkill -f "chrome-linux64/chrome" ; fi
    t=$t2
  done
  NF=$(ls fm$N | wc -l); echo "pass $pass kare $NF / $EXP"; [ $NF -ge $((EXP-1)) ] && break
done
echo RENDER_BITTI $N
