#!/bin/bash
# İstenen EÇED proje numaralarının PTD metinlerini (pdftotext) çıkarır, tampon çıkışına koyar (yalnız okur).
set -u
D=/opt/aesun/eced; C=/opt/aesun/drive/rclone_oku.conf; KOK=1KTwZCXwoPmq_4TYjcJwYdZiQf2iFAzKk
mkdir -p $D/metin $D/tmp /opt/tampon/disari
timeout 300 rclone --config $C --drive-root-folder-id $KOK lsf gdrive: --files-only > $D/lsf.txt 2>/dev/null
n=0
while read -r id; do
  [ -z "$id" ] && continue
  grep "^${id}_" $D/lsf.txt | while read -r ad; do
    timeout 1800 rclone --config $C --drive-root-folder-id $KOK copyto "gdrive:$ad" $D/tmp/m.pdf && pdftotext -layout $D/tmp/m.pdf "$D/metin/${id}.txt" 2>/dev/null
    rm -f $D/tmp/m.pdf
  done
  [ -s "$D/metin/${id}.txt" ] && n=$((n+1))
done < sunucu/eced_metin_istek.txt
L=""; while read -r id; do [ -s "$D/metin/${id}.txt" ] && L="$L ${id}.txt"; done < sunucu/eced_metin_istek.txt
[ -n "$L" ] && (cd $D/metin && tar czf /opt/tampon/disari/eced_metin.tgz $L)
echo "NOT: metin hazır: $(ls $D/metin | wc -l) dosya; paket $(du -h /opt/tampon/disari/eced_metin.tgz 2>/dev/null | cut -f1)"
