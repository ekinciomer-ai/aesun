#!/bin/bash
# AE Göz teşhis (salt okunur): güncel motor kodunu geçici olarak kapsayıcıya kopyalar, örnekleri yeniden dener,
# işaretli sonuçların küçük resimlerini günlüğe yazar (örnekler açık lisanslı görüntülerdir).
set -u
D=/opt/tampon/goz; K="$(cd "$(dirname "$0")" && pwd)/goz"
UA="AE-Goz-deneme/1.0"
cd $D/ornek
[ -s yaya.avi ] || { curl -sfL -A "$UA" -o yaya.avi https://raw.githubusercontent.com/opencv/opencv/master/samples/data/vtest.avi && echo "NOT: yaya videosu indirildi" || echo "NOT: yaya videosu indirilemedi"; }
chmod 644 $D/ornek/*; echo "NOT: örnekler: $(ls -la $D/ornek | awk 'NR>1{print $5" "$9}' | tr '\n' ';')"
docker exec -u 0 goz-servis rm -rf /tmp/kod /tmp/ornek /tmp/c /tmp/g
docker exec goz-servis mkdir -p /tmp/kod
for f in motor.py sozluk.py deneme.py tani.py; do docker cp $K/$f goz-servis:/tmp/kod/$f >/dev/null; done
docker cp $D/ornek goz-servis:/tmp/ornek >/dev/null; echo "NOT: kapsayıcıda: $(docker exec goz-servis ls /tmp/ornek | tr '\n' ' ')"
docker exec -w /tmp/kod -e PYTHONPATH=/tmp/kod goz-servis python /tmp/kod/deneme.py /tmp/ornek /tmp/c 2>&1 | grep -E '^NOT:|Error' | tail -20
docker exec -w /tmp/kod goz-servis sh -c 'mkdir -p /tmp/g; for d in /tmp/c/*/; do n=$(basename $d); for f in $d/kucuk_cikti.jpg $d/kare0.jpg $d/kare1.jpg; do [ -f $f ] && cp $f /tmp/g/${n}_$(basename $f); done; done; cp /tmp/ornek/bus.jpg /tmp/g/; cp /tmp/ornek/domates.jpg /tmp/g/ham_domates.jpg; true'
docker exec -w /tmp/kod -e PYTHONPATH=/tmp/kod goz-servis python /tmp/kod/tani.py /tmp/g 2>&1 | grep -E '^NOT:|^GOZIMG|Error'
docker exec -u 0 goz-servis rm -rf /tmp/kod /tmp/ornek /tmp/c /tmp/g
