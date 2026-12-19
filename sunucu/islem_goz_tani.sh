#!/bin/bash
# AE Göz teşhis (salt okunur): güncel motor kodunu geçici olarak kapsayıcıya kopyalar, örnekleri yeniden dener,
# işaretli sonuçların küçük resimlerini günlüğe yazar (örnekler açık lisanslı görüntülerdir).
set -u
D=/opt/tampon/goz; K="$(cd "$(dirname "$0")" && pwd)/goz"
UA="AE-Goz-deneme/1.0"
cd $D/ornek
if [ ! -s arac.mp4 ]; then
  curl -sfL -A "$UA" -o arac_tam.mp4 https://github.com/intel-iot-devkit/sample-videos/raw/master/car-detection.mp4 && \
  docker run --rm -v $D/ornek:/o --entrypoint ffmpeg $(docker inspect goz-servis --format '{{.Config.Image}}') -loglevel error -y -i /o/arac_tam.mp4 -t 20 -an -c:v libx264 -preset veryfast /o/arac.mp4 && rm -f arac_tam.mp4 \
  && echo "NOT: araç videosu indirildi" || echo "NOT: araç videosu indirilemedi"
fi
chmod 644 $D/ornek/*
docker exec goz-servis rm -rf /tmp/kod /tmp/ornek /tmp/c
docker exec goz-servis mkdir -p /tmp/kod
for f in motor.py sozluk.py deneme.py tani.py; do docker cp $K/$f goz-servis:/tmp/kod/$f >/dev/null; done
docker cp $D/ornek goz-servis:/tmp/ornek >/dev/null
docker exec -w /tmp/kod -e PYTHONPATH=/tmp/kod goz-servis python /tmp/kod/deneme.py /tmp/ornek /tmp/c 2>&1 | grep -E '^NOT:|Error' | tail -20
docker exec -w /tmp/kod goz-servis sh -c 'mkdir -p /tmp/g; for d in /tmp/c/*/; do n=$(basename $d); for f in $d/kucuk_cikti.jpg $d/kare0.jpg $d/kare1.jpg; do [ -f $f ] && cp $f /tmp/g/${n}_$(basename $f); done; done; cp /tmp/ornek/bus.jpg /tmp/g/; true'
docker exec -w /tmp/kod -e PYTHONPATH=/tmp/kod goz-servis python /tmp/kod/tani.py /tmp/g 2>&1 | grep -E '^NOT:|^GOZIMG|Error'
docker exec goz-servis rm -rf /tmp/kod /tmp/ornek /tmp/c /tmp/g
