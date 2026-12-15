#!/usr/bin/env bash
# Yolu Seç ! · Hayvan Hikâyeleri 01 (Kutup) — uzun video 3 parçadan birleştirilir + 3 Short; teslim, plan, Ömer onayı (15.12 23:06)
set -euo pipefail
mkdir -p /opt/aesun/havuz/gelen /opt/aesun/havuz/teslim
G=sunucu/havuz/gelen
H=/opt/aesun/havuz/gelen
for p in 0 1 2; do cp -f "$G/YR_HAYVAN_01_KUTUP_p$p.mp4" "$H/YR_HAYVAN_01_KUTUP_p$p.mp4"; done
printf "file '%s'\n" "$H/YR_HAYVAN_01_KUTUP_p0.mp4" "$H/YR_HAYVAN_01_KUTUP_p1.mp4" "$H/YR_HAYVAN_01_KUTUP_p2.mp4" > "$H/yrh01.txt"
ffmpeg -loglevel error -y -f concat -safe 0 -i "$H/yrh01.txt" -c copy -movflags +faststart "$H/YR_HAYVAN_01_KUTUP.mp4"
rm -f "$H/yrh01.txt" "$H"/YR_HAYVAN_01_KUTUP_p?.mp4
echo "NOT: uzun video birlesti $(ffprobe -v error -show_entries format=duration -of csv=p=0 /opt/aesun/havuz/gelen/YR_HAYVAN_01_KUTUP.mp4) sn"
for K in YR_HAYVAN_01_S1 YR_HAYVAN_01_S2 YR_HAYVAN_01_S3; do cp -f "$G/${K}.mp4" "/opt/aesun/havuz/gelen/${K}.mp4"; done
for K in YR_HAYVAN_01_KUTUP YR_HAYVAN_01_S1 YR_HAYVAN_01_S2 YR_HAYVAN_01_S3; do
  cp -f "sunucu/havuz/teslim/${K}.json" "/opt/aesun/havuz/teslim/${K}.json"
  echo "NOT: teslim -> ${K}"
  python3 /opt/aesun/havuz/yonetici.py teslim "/opt/aesun/havuz/teslim/${K}.json" || true
done
python3 /opt/aesun/havuz/yonetici.py planla >/dev/null || true
for K in YR_HAYVAN_01_KUTUP YR_HAYVAN_01_S1 YR_HAYVAN_01_S2 YR_HAYVAN_01_S3; do
  python3 /opt/aesun/havuz/yonetici.py onay "$K" evet "Ömer 15.12 23:06: yayınlayalım" "" || true
done
python3 /opt/aesun/havuz/yonetici.py planla >/dev/null || true
python3 /opt/aesun/havuz/yonetici.py yonlendir || true
python3 /opt/aesun/havuz/yonetici.py durum --json | python3 -c "
import json,sys
d=json.load(sys.stdin); I=d.get('isler',d)
for k,v in (I.items() if isinstance(I,dict) else []):
  if k.startswith('YR_HAYVAN_01'): print('NOT:',k,v.get('durum'),v.get('yayin_zamani') or v.get('plan'),(v.get('kontrol') or {}).get('engel'))
" || true
