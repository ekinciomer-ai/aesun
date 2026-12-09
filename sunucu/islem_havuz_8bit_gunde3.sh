#!/bin/bash
# 8-Bit Bilim: onaylı 8 videoyu günde 3 yayına yeniden zamanlar (Ömer 10.12.2026: "her gün 3 yayın") ve YouTube kuyruk kartlarını yazdırır.
# Yalnız KZ_8BIT kodlarına dokunur; kanal kilidi (günlük sınır + ara süre) kontrol edilir. Önce havuz dizininin yedeği alınır.
set -e
install -m 755 sunucu/havuz/yonetici.py /opt/aesun/havuz/yonetici.py
cp -a /opt/aesun/havuz/plan.json /opt/aesun/havuz/plan.json.yedek_$(date +%Y%m%d_%H%M%S) 2>/dev/null || true
python3 - <<'PY'
import sys, json, os, shutil
from datetime import datetime, timedelta
sys.path.insert(0, "/opt/aesun/havuz")
import yonetici as Y
idx = Y.yukle()
kods = sorted(k for k in idx if k.startswith("KZ_8BIT_"))
planli = []
for kod, it in idx.items():
    if kod in kods: continue
    if it.get("durum") in ("kuyrukta", "yayinda", "onaylandi"):
        z = Y.zaman_oku(it["kart"].get("yayin_zamani"))
        if z:
            for p in it["kart"].get("platformlar", []): planli.append((it["kart"].get("kanal"), p, z))
bas = (datetime.now(Y.IST) + timedelta(days=1)).replace(hour=0, minute=0, second=0, microsecond=0)
SAAT = ["09:00", "14:00", "19:00", "11:30", "16:30", "21:30"]
sira = list(kods); cikti = []
for gun in range(30):
    if not sira: break
    n = 0
    for hm in SAAT:
        if not sira or n >= 3: break
        h, m = map(int, hm.split(":"))
        aday = (bas + timedelta(days=gun)).replace(hour=h, minute=m)
        kod = sira[0]; it = idx[kod]; k = dict(it["kart"], yayin_zamani=aday.isoformat(timespec="minutes"))
        if Y.kilit_kontrol(kod, k, "youtube", planli) is None:
            it["kart"]["yayin_zamani"] = k["yayin_zamani"]; it["durum"] = "kuyrukta"
            Y.olay(it, f"Ömer isteği (günde 3): yayın {aday:%d.%m %H:%M}")
            planli.append((k["kanal"], "youtube", aday)); sira.pop(0); n += 1
            os.makedirs("/opt/aesun/video_bekleyen", exist_ok=True)
            shutil.copy2(it["dosya"], f"/opt/aesun/video_bekleyen/{kod}.mp4")
            kk = it["kart"]
            cikti.append({"kod": kod, "kanal": kk["kanal"], "baslik": kk["baslik"], "aciklama": kk["aciklama"], "etiketler": kk.get("etiketler", []),
                          "kategori": kk.get("kategori", "27"), "publishAt": kk["yayin_zamani"], "sentetik": bool(kk["sentetik"]), "seri": kk["seri"],
                          "tur": kk["format"], "sunucu_video": f"{kod}.mp4", "ureten": kk.get("ureten", "Claude"), "havuz": True, "ust_bant_izinli": True})
            print(f"NOT: {kod} -> {aday:%d.%m %H:%M}")
Y.kaydet(idx)
if sira: print("NOT: HATA zamanlanamayan:", ",".join(sira))
print("===KARTLAR===" + json.dumps(cikti, ensure_ascii=False) + "===SON===")
PY
python3 /opt/aesun/havuz/yonetici.py planla >/dev/null 2>&1 && echo "NOT: plan yenilendi"
