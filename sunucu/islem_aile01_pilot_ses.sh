#!/bin/bash
# Salt okunur: aile01 (Toprak Uğruna) seslendirme durumunu sayar, örnek bölümün hazır seslerini günlüğe aktarır.
V=$(docker volume inspect aesun_aesun_veri -f '{{.Mountpoint}}' 2>/dev/null)/ses
[ -d "$V" ] || { echo "NOT: HATA ses klasörü yok"; exit 1; }
echo "NOT: hazır mp3: $(ls $V/cikti/*_aile01_*.mp3 2>/dev/null | wc -l) · kuyrukta: $(ls $V/kuyruk/*aile01_* 2>/dev/null | wc -l) · işleniyor: $(ls $V/isleniyor/*aile01_* 2>/dev/null | wc -l)"
grep -l '"durum": "hata"' $V/durum/*_aile01_*.json 2>/dev/null | head -5 | sed 's/^/NOT: hata /'
T=/tmp/pilot_ses; rm -rf $T; mkdir -p $T
for n in 000 001 002 010 105 106 107 108 109 110 111 112 113 114 115 116 117; do
  f=$(ls -t $V/cikti/*aile01_${n}_r.mp3 2>/dev/null | head -1); [ -n "$f" ] || f=$(ls -t $V/cikti/*_aile01_${n}.mp3 2>/dev/null | head -1)
  [ -n "$f" ] && { cp "$f" $T/aile01_${n}.mp3; echo "NOT: $n <- $(basename $f)"; } || echo "NOT: eksik $n"
done
echo "NOT: pilot için hazır: $(ls $T | wc -l)/17"
echo "SES_BASLA"; tar czf - -C $T . | base64 -w 0; echo; echo "SES_BITIS"; rm -rf $T
