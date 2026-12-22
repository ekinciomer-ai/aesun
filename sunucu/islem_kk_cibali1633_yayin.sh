#!/bin/bash
# Kara Kutu · Cibali 1633: Ömer'in onayını (karar dosyası) işler, yayın kilidine uyan ilk saati verir, YouTube kuyruk kartını yazdırır. Yalnız bu koda dokunur.
set -e
python3 - <<'PY'
import sys, json, os, shutil
from datetime import datetime, timedelta
sys.path.insert(0, "/opt/aesun/havuz")
import yonetici as Y
kod = "KK_CIBALI1633"; idx = Y.yukle(); it = idx[kod]; kr = json.load(open(f"sunucu/havuz/karar/{kod}.json", encoding="utf-8"))
if kr["karar"] != "evet" or it.get("durum") not in ("onay_bekliyor", "onaylandi"):
    print("NOT: işlem yapılmadı, durum:", it.get("durum")); sys.exit(0)
planli = []
for q in idx.values():
    z = Y.zaman_oku(q["kart"].get("yayin_zamani")) if q.get("durum") in ("kuyrukta", "yayinda", "onaylandi") else None
    if z and q is not it:
        for p in q["kart"].get("platformlar", []): planli.append((q["kart"].get("kanal"), p, z, q["kart"].get("seri")))
simdi = datetime.now(Y.IST); g0 = simdi.replace(hour=0, minute=0, second=0, microsecond=0)
for g in range(20):
    for h in (14, 18, 21):
        z = (g0 + timedelta(days=g)).replace(hour=h)
        if z < simdi + timedelta(minutes=60): continue
        k = dict(it["kart"], yayin_zamani=z.isoformat(timespec="minutes")); neden = Y.kilit_kontrol(kod, k, "youtube", planli)
        if neden is None: break
        print(f"NOT: {z:%d.%m %H:%M} uygun değil: {neden[0]}")
    else: continue
    break
else: print("NOT: HATA zamanlanamadı"); sys.exit(1)
kk = it["kart"]; kk["yayin_zamani"] = k["yayin_zamani"]; it["durum"] = "kuyrukta"; it["onay"] = {"karar": "evet", "zaman": Y.simdi(), "not": kr["not"]}
Y.olay(it, f"Ömer kararı: evet · {kr['not']} · yayın {z:%d.%m %H:%M}")
shutil.copy2(it["dosya"], f"/opt/aesun/video_bekleyen/{kod}.mp4"); Y.kaydet(idx)
c = {"kod": kod, "kanal": kk["kanal"], "baslik": kk["baslik"], "aciklama": kk["aciklama"], "etiketler": kk.get("etiketler", []), "kategori": kk.get("kategori", "27"), "publishAt": kk["yayin_zamani"],
     "sentetik": bool(kk["sentetik"]), "seri": kk["seri"], "tur": kk["format"], "sunucu_video": f"{kod}.mp4", "ureten": "Claude", "havuz": True, "ust_bant_izinli": True}
print(f"NOT: {kod} -> {z:%d.%m %H:%M}"); print("===KARTLAR===" + json.dumps([c], ensure_ascii=False) + "===SON===")
PY
