#!/bin/bash
# NY_DUGUM_01_IZBARCO: havuzdaki videoyu hışırtısız v3 ile değiştirir (yalnız onay_bekliyor durumundaysa).
set -u
python3 - <<'PY'
import sys, os, shutil, urllib.request
sys.path.insert(0, "/opt/aesun/havuz")
import yonetici as y
kod = "NY_DUGUM_01_IZBARCO"
idx = y.yukle(); it = idx.get(kod)
if not it or it.get("durum") != "onay_bekliyor":
    print("NOT: HATA", kod, "onay_bekliyor değil:", it and it.get("durum")); sys.exit(0)
url = it["kart"]["kaynak_url"]; src = it["kart"]["kaynak_dosya"]
with urllib.request.urlopen(url, timeout=60) as r, open(src + ".tmp", "wb") as w: shutil.copyfileobj(r, w)
os.replace(src + ".tmp", src); shutil.copy2(src, it["dosya"])
it.update(sha256=y.sha(it["dosya"]), boyut=os.path.getsize(it["dosya"]))
y.olay(it, "video v3 ile değiştirildi (arka plan hışırtısı kaldırıldı)")
idx[kod] = it; y.kaydet(idx)
print("NOT:", kod, "v3 yerleşti ·", it["boyut"], "bayt · durum", it["durum"])
PY
