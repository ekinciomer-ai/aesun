#!/bin/bash
# AS_GT_RAMAN1946: yeni sürüm ("Batman" telaffuzu düzeltildi, Ömer 10.12) havuzdaki videonun yerine konur; durum değişmez (onay_bekliyor). Eskisi .eski olarak saklanır.
set -u
Y=/opt/aesun/video_bekleyen/RAMAN1946_TR.mp4
[ -f "$Y" ] || { echo "NOT: HATA RAMAN1946_TR.mp4 yok"; exit 1; }
echo "NOT: sunucudaki dosya $(date -r "$Y" '+%d.%m %H:%M') · $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$Y") sn"
install -m 755 sunucu/havuz/yonetici.py /opt/aesun/havuz/yonetici.py
( cd /opt/aesun/havuz && python3 - <<'PY'
import shutil, sys, os
sys.path.insert(0, "/opt/aesun/havuz"); import yonetici as y
k = "AS_GT_RAMAN1946"; idx = y.yukle(); it = idx.get(k)
if not it: print(f"NOT: HATA {k} havuzda yok"); sys.exit(1)
if it.get("durum") in ("yayinda", "yuklendi", "planlandi"): print(f"NOT: HATA {k} zaten ileri aşamada ({it['durum']})"); sys.exit(1)
h = it.get("dosya")
if h and os.path.exists(h): shutil.copy2(h, h + ".eski")
shutil.copy2("/opt/aesun/video_bekleyen/RAMAN1946_TR.mp4", h); it.update(sha256=y.sha(h), boyut=os.path.getsize(h))
y.olay(it, "video yenilendi: 'Batman' telaffuzu düzeltildi (Ömer 10.12)"); idx[k] = it; y.kaydet(idx); print(f"NOT: {k}: video yenilendi ({it['durum']})")
PY
)
