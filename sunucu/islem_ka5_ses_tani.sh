#!/bin/bash
# Kuyunun Ağzı v2: zaman aşımına uğrayan Vox işinin bitmiş ka5 seslerini geri getirir (salt okunur; yalnız kopya alır).
V=$(docker volume inspect aesun_aesun_veri -f '{{.Mountpoint}}' 2>/dev/null)/ses
mkdir -p /opt/tampon/disari
cd $V/cikti || { echo "NOT: HATA cikti yok"; exit 1; }
ls *ka5*.mp3 2>/dev/null | sed 's/^/NOT: hazir /'
for f in $V/durum/*ka5*.json $V/isleniyor/*ka5*.json $V/kuyruk/*ka5*.json; do [ -f "$f" ] && echo "NOT: durum $(basename $(dirname $f))/$(basename $f) $(python3 -c "import json,sys;print(json.load(open(sys.argv[1])).get('durum',''))" "$f" 2>/dev/null)"; done
tar czf /opt/tampon/disari/ka5_sesler.tgz *ka5*.mp3 2>/dev/null && echo "NOT: paket hazir"
exit 0
