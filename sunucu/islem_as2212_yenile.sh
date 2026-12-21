#!/bin/bash
# 22.12 Antik Stüdyo 4 video: kapanış kartı sesle birlikte erken kesiliyordu; tam süreli kayıt havuzdaki kopyanın yerine konur.
# Yalnız "onay_bekliyor" durumundaki kart değişir; eski kopya .eski olarak saklanır. Yayın/karar durumu değişmez.
set -u
( cd /opt/aesun/havuz && python3 - EVLENME1921 CELSIUS1742 ROMAN1774 TAKVIM1926 <<'PY'
import shutil, sys, os, subprocess
sys.path.insert(0, "/opt/aesun/havuz"); import yonetici as y
idx = y.yukle()
for u in sys.argv[1:]:
    k = "AS_GT_" + u; src = f"/opt/aesun/video_bekleyen/{u}_TR.mp4"; it = idx.get(k)
    if not it or it.get("durum") != "onay_bekliyor": print(f"NOT: HATA {k} onay beklemiyor ({it and it.get('durum')})"); continue
    sn = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",src]))
    h = it["dosya"]
    if y.sha(src) == it.get("sha256"): print(f"NOT: {k}: zaten güncel ({sn:.1f} sn)"); continue
    shutil.copy2(h, h + ".eski"); shutil.copy2(src, h)
    engel, uyari, kk = y.kontrol(it["kart"], h, {a: b for a, b in idx.items() if a != k})
    it.update(sha256=y.sha(h), boyut=os.path.getsize(h), kontrol={"engel": engel, "uyari": uyari, "olcum": kk.get("olcum", {})}, durum="kontrol_hatasi" if engel else "onay_bekliyor")
    y.olay(it, "video yenilendi: kapanış kartı tam süre")
    print(f"NOT: {k}: video yenilendi ({it['durum']}, {sn:.1f} sn)" + (f" engel: {engel}" if engel else ""))
y.kaydet(idx)
PY
)
