#!/bin/bash
# TripoSR denemesi (tampon bölge): tek görselden 3D. CPU, ağsız kapsayıcı, kaynak sınırlı; hiçbir canlı sisteme dokunmaz.
set -u
D=/opt/tampon/triposr; IMAJ=aesun-triposr:1
BOS=$(df -BG --output=avail / | tail -1 | tr -dc 0-9); BEL=$(free -m | awk '/Mem/{print $7}')
echo "NOT: disk boş ${BOS} GB · bellek boş ${BEL} MB"
[ "$BOS" -ge 15 ] || { echo "NOT: HATA disk yetersiz (en az 15 GB), kurulmadı"; exit 1; }
[ "$BEL" -ge 5000 ] || { echo "NOT: HATA bellek yetersiz (en az 5 GB), başlatılmadı"; exit 1; }
mkdir -p $D/girdi $D/cikti
cp sunucu/tampon_triposr/{Dockerfile,torchmcubes.py,rembg.py,uret.py} $D/
cp sunucu/tampon_triposr/girdi/*.png $D/girdi/
S=$(cat $D/Dockerfile $D/*.py | sha256sum | cut -c1-12)
if [ "$(cat $D/surum 2>/dev/null)" != "$S" ] || ! docker image inspect $IMAJ >/dev/null 2>&1; then
  t0=$(date +%s); printf 'girdi\ncikti\n' > $D/.dockerignore
  if timeout 2400 nice -n 10 docker build -q -t $IMAJ $D >$D/kurulum.log 2>&1; then
    echo "$S" > $D/surum; echo "NOT: imaj hazır ($(( $(date +%s)-t0 )) sn)"
  else echo "NOT: HATA imaj kurulamadı"; tail -12 $D/kurulum.log | cut -c1-300 | sed 's/^/NOT: /'; exit 1; fi
fi
rm -f $D/cikti/*.glb; chmod 777 $D/cikti
timeout 1800 docker run --rm --name tampon-triposr --network none --cpus 4 --cpu-shares 256 --memory 5g --memory-swap 5g --pids-limit 256 \
  --cap-drop ALL --security-opt no-new-privileges -e OMP_NUM_THREADS=4 \
  -v $D/girdi:/girdi:ro -v $D/cikti:/cikti $IMAJ /girdi /cikti 2>$D/hata.log | grep '^NOT:'
ls $D/cikti/*.glb >/dev/null 2>&1 || { echo "NOT: HATA çıktı yok"; tail -8 $D/hata.log | cut -c1-300 | sed 's/^/NOT: /'; exit 1; }
# herkese açık örnek görsellerin modelleri; gizli veri yok, günlük üzerinden alınır
echo "TS_BASLA"; tar cJf - -C $D/cikti . | base64 -w 2000 | sed 's/^/TS:/'; echo "TS_BITTI"
echo "NOT: tamam"
