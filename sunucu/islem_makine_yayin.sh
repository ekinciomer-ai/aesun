#!/bin/bash
# Makinenin İçinde (NY_MAKINE_*): teslim → kalite kapısı → onay → YouTube kuyruk kartı (seri günde 2: 13:00, 19:00). Yalnız NY_MAKINE kodlarına dokunur.
# Dayanak: Ömer 22.12.2026 12:09 "bu formatı kaydet, böyle devam et, içerik üret ve yayınla, günde 2 video".
# Kalite kapısından geçmeyen (kontrol_hatasi) video yayına gitmez. Karar dosyası: sunucu/havuz/karar/<KOD>.json (yayin_zamani isteğe bağlı).
set -e
install -m 755 sunucu/havuz/yonetici.py /opt/aesun/havuz/yonetici.py
Y=$(date +%Y%m%d_%H%M%S); for f in sinirlar.json plan.json; do cp -a /opt/aesun/havuz/$f /opt/aesun/havuz/$f.yedek_$Y 2>/dev/null || true; done
# Kartın "surum" alanı değişmişse ve video henüz yayına yüklenmemişse eski kopya yenisiyle değiştirilir (yedek kalır)
python3 - <<'PY'
import sys, json, glob, os
sys.path.insert(0, "/opt/aesun/havuz")
import yonetici as Y
idx = Y.yukle(); yuk = {}
try: yuk = json.load(open("/opt/aesun/youtube/yuklenen_kuyruk.json", encoding="utf-8"))
except Exception: pass
for f in glob.glob("sunucu/havuz/teslim/NY_MAKINE_*.json"):
    k = json.load(open(f, encoding="utf-8")); it = idx.get(k["kod"])
    if it and it.get("durum") in ("onay_bekliyor", "kuyrukta", "onaylandi") and it["kart"].get("surum") != k.get("surum") and k["kod"] not in yuk:
        it["durum"] = "kontrol_hatasi"; Y.olay(it, f"yeni sürüm bekleniyor: {k.get('surum')}")
        if os.path.exists(k["kaynak_dosya"]): os.replace(k["kaynak_dosya"], k["kaynak_dosya"] + ".eski")
        print(f"NOT: {k['kod']} yeni sürümle değiştirilecek")
Y.kaydet(idx)
PY
for k in sunucu/havuz/teslim/NY_MAKINE_*.json; do python3 /opt/aesun/havuz/yonetici.py teslim "$k" || true; done
python3 - <<'PY'
import sys, json, os, glob, shutil
from datetime import datetime, timedelta
sys.path.insert(0, "/opt/aesun/havuz")
import yonetici as Y
S = Y.SINIR_DOSYA
d = json.load(open(S, encoding="utf-8")) if os.path.exists(S) else {}
print("NOT: NY sınırı önce", Y.sinir_al("NY"), Y.saatler_al("NY"))
# 22.12: ilk sürüm kanal sınırını 4'ten 2'ye düşürmüştü; günde 2 yalnız bu serinin hedefidir, kanalın genel ayarı geri alınır.
if d.get("NY") == {"gunluk": 2, "ara_saat": 5, "saatler": ["13:00", "19:00"]}:
    del d["NY"]
    json.dump(d, open(S + ".tmp", "w", encoding="utf-8"), ensure_ascii=False, indent=1); os.replace(S + ".tmp", S)
print("NOT: NY sınırı sonra", Y.sinir_al("NY"), Y.saatler_al("NY"))
idx = Y.yukle(); planli = []
for it in idx.values():
    z = Y.zaman_oku(it["kart"].get("yayin_zamani")) if it.get("durum") in ("kuyrukta", "yayinda", "onaylandi") else None
    if z:
        for p in it["kart"].get("platformlar", []): planli.append((it["kart"].get("kanal"), p, z, it["kart"].get("seri")))
simdi = datetime.now(Y.IST); cikti = []
for kod in sorted(k for k in idx if k.startswith("NY_MAKINE_")):
    it = idx[kod]; kf = f"sunucu/havuz/karar/{kod}.json"
    if it.get("durum") != "onay_bekliyor" or not os.path.isfile(kf): print(f"NOT: {kod} {it.get('durum')}"); continue
    kr = json.load(open(kf, encoding="utf-8"))
    if kr.get("karar") != "evet": continue
    aday = []
    if kr.get("yayin_zamani"): aday.append(Y.zaman_oku(kr["yayin_zamani"]))
    g0 = simdi.replace(hour=0, minute=0, second=0, microsecond=0)
    for g in range(45):
        for hm in ("13:00", "19:00"): h, m = map(int, hm.split(":")); aday.append((g0 + timedelta(days=g)).replace(hour=h, minute=m))
    for z in aday:
        if not z or z < simdi + timedelta(minutes=90): continue
        k = dict(it["kart"], yayin_zamani=z.isoformat(timespec="minutes"))
        neden = Y.kilit_kontrol(kod, k, "youtube", planli)
        if neden is None: break
        print(f"NOT: {kod} {z:%d.%m %H:%M} uygun değil: {neden[0]}")
    else: print(f"NOT: HATA {kod} zamanlanamadı"); continue
    kk = it["kart"]; kk["yayin_zamani"] = k["yayin_zamani"]; it["durum"] = "kuyrukta"; it["onay"] = {"karar": "evet", "zaman": Y.simdi(), "not": kr.get("not", "")}
    Y.olay(it, f"Ömer kararı: evet · {kr.get('not','')} · yayın {z:%d.%m %H:%M}"); planli.append((kk["kanal"], "youtube", z, kk["seri"]))
    os.makedirs("/opt/aesun/video_bekleyen", exist_ok=True); shutil.copy2(it["dosya"], f"/opt/aesun/video_bekleyen/{kod}.mp4")
    cikti.append({"kod": kod, "kanal": kk["kanal"], "baslik": kk["baslik"], "aciklama": kk["aciklama"], "etiketler": kk.get("etiketler", []), "kategori": kk.get("kategori", "27"),
                  "publishAt": kk["yayin_zamani"], "sentetik": bool(kk["sentetik"]), "seri": kk["seri"], "tur": kk["format"], "sunucu_video": f"{kod}.mp4",
                  "ureten": "Claude", "havuz": True, "ust_bant_izinli": True})
    print(f"NOT: {kod} -> {z:%d.%m %H:%M}")
Y.kaydet(idx); print("===KARTLAR===" + json.dumps(cikti, ensure_ascii=False) + "===SON===")
PY
python3 /opt/aesun/havuz/yonetici.py planla >/dev/null 2>&1 && echo "NOT: plan yenilendi"
