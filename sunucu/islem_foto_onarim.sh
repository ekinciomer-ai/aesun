#!/bin/bash
# Foto Onarım (tampon bölge): Real-ESRGAN + GFPGAN, CPU, ağsız kapsayıcı, kaynak sınırlı.
# Gizlilik: fotoğraflar depoya yalnız sunucunun açık anahtarıyla şifreli girer (sunucu/foto_kuyruk/<kod>.sifreli);
# sonuç yalnız iş sahibinin açık anahtarıyla (sunucu/foto_kuyruk/<kod>.alici.pem) şifreli döner (/opt/tampon/disari).
# Düz fotoğraf depoya, günlüğe ya da iş çıktısına girmez; çalışma klasörü iş bitince silinir.
set -u
D=/opt/tampon/foto_onarim; IMAJ=aesun-foto:1
mkdir -p $D /opt/tampon/disari
cp sunucu/foto_onarim/Dockerfile sunucu/foto_onarim/onar.py $D/
if ! docker image inspect $IMAJ >/dev/null 2>&1 || [ "$(cat $D/surum 2>/dev/null)" != "$(cat $D/Dockerfile $D/onar.py | sha256sum | cut -c1-12)" ]; then
  echo "NOT: motor imajı kuruluyor (ilk seferde ~10 dk)"
  t0=$(date +%s)
  if timeout 2400 docker build -q -t $IMAJ $D >$D/kurulum.log 2>&1; then
    cat $D/Dockerfile $D/onar.py | sha256sum | cut -c1-12 > $D/surum
    echo "NOT: imaj hazır ($(( $(date +%s)-t0 )) sn, $(docker image inspect $IMAJ --format '{{.Size}}' | awk '{printf "%.1f GB", $1/1e9}'))"
  else
    echo "NOT: HATA imaj kurulamadı"; tail -15 $D/kurulum.log | sed 's/^/NOT: /'; exit 1
  fi
fi
umask 077
find $D/sonuc -name '*.sifreli' -mtime +7 -delete 2>/dev/null   # şifreli sonuçlar 7 gün tutulur
for S in sunucu/foto_kuyruk/*.sifreli; do
  [ -f "$S" ] || { echo "NOT: kuyruk boş"; break; }
  KOD=$(basename "$S" .sifreli); A="sunucu/foto_kuyruk/$KOD.alici.pem"
  case "$KOD" in *[!a-z0-9_-]*) echo "NOT: geçersiz kod atlandı"; continue;; esac
  [ -f "$A" ] || { echo "NOT: $KOD için alıcı anahtarı yok, atlandı"; continue; }
  if [ -s "$D/sonuc/foto_$KOD.sifreli" ]; then
    echo "NOT: $KOD daha önce işlendi, şifreli sonuç günlüğe yeniden yazılıyor"
    echo "FS_BASLA $KOD"; fold -w 2000 "$D/sonuc/foto_$KOD.sifreli" | sed 's/^/FS:/'; echo "FS_BITTI $KOD"; continue
  fi
  T=$(mktemp -d /root/foto.XXXXXX)
  python3 - "$S" "$T" <<'PY'
import base64, json, sys
d = json.load(open(sys.argv[1])); t = sys.argv[2]
open(t+"/ak", "wb").write(base64.b64decode(d["ak"])); open(t+"/ct", "wb").write(base64.b64decode(d["ct"])); open(t+"/iv", "w").write(d["iv"])
PY
  if ! openssl pkeyutl -decrypt -inkey /opt/aesun/sir/ozel.pem -pkeyopt rsa_padding_mode:oaep -pkeyopt rsa_oaep_md:sha256 -pkeyopt rsa_mgf1_md:sha256 -in $T/ak -out $T/k 2>/dev/null; then
    echo "NOT: HATA $KOD anahtarı çözülemedi"; rm -rf $T; continue; fi
  mkdir -p $T/girdi $T/cikti
  openssl enc -d -aes-256-cbc -K "$(xxd -p -c 64 $T/k)" -iv "$(cat $T/iv)" -in $T/ct -out $T/g.tgz && tar xzf $T/g.tgz -C $T/girdi
  rm -f $T/ak $T/ct $T/iv $T/k $T/g.tgz
  chmod 755 $T $T/girdi $T/cikti; chmod 644 $T/girdi/* 2>/dev/null; chmod 777 $T/cikti
  echo "NOT: $KOD: $(ls $T/girdi | wc -l) fotoğraf işleniyor"
  timeout 3600 docker run --rm --network none --cpus 6 --memory 8g --pids-limit 256 \
    -v $T/girdi:/girdi:ro -v $T/cikti:/cikti $IMAJ /girdi /cikti 2>$T/hata.log | grep '^NOT:'
  N=$(ls $T/cikti/*.jpg 2>/dev/null | wc -l)
  [ "$N" -gt 0 ] || { echo "NOT: HATA $KOD çıktı üretilmedi"; tail -8 $T/hata.log | grep -v '^\s*$' | cut -c1-200 | sed 's/^/NOT: /'; rm -rf $T; continue; }
  tar czf $T/c.tgz -C $T/cikti .
  openssl rand 32 > $T/k2; IV=$(openssl rand -hex 16)
  openssl enc -aes-256-cbc -K "$(xxd -p -c 64 $T/k2)" -iv "$IV" -in $T/c.tgz -out $T/c.ct
  openssl pkeyutl -encrypt -pubin -inkey "$A" -pkeyopt rsa_padding_mode:oaep -pkeyopt rsa_oaep_md:sha256 -pkeyopt rsa_mgf1_md:sha256 -in $T/k2 -out $T/k2.ak
  python3 -c "import base64,json,sys;print(json.dumps({'ak':base64.b64encode(open(sys.argv[1],'rb').read()).decode(),'ct':base64.b64encode(open(sys.argv[2],'rb').read()).decode(),'iv':sys.argv[3]}))" $T/k2.ak $T/c.ct $IV > $T/foto_$KOD.sifreli
  tar czf /opt/tampon/disari/foto_$KOD.tgz -C $T foto_$KOD.sifreli
  mkdir -p $D/bitti $D/sonuc; date -Is > $D/bitti/$KOD; cp $T/foto_$KOD.sifreli $D/sonuc/
  rm -rf $T
  echo "NOT: $KOD: $N dosya hazır (şifreli)"
  # şifreli sonuç iş günlüğüne de yazılır (yalnız alıcının anahtarıyla açılır)
  echo "FS_BASLA $KOD"; fold -w 2000 "$D/sonuc/foto_$KOD.sifreli" | sed 's/^/FS:/'; echo "FS_BITTI $KOD"
done
