#!/bin/bash
# Kara Kutu · Sayaç: eksik kalan bölümleri tekrar teslim eder (indirme hatasında bekleyip yeniden dener), sonra hangi saatin neden dolu olduğunu yazar.
# Yayın yok, onay yok, silme yok, plan değişmez.
set -u
Y=$(ls -d /opt/aesun/hav?z | head -1); export Y
eksik() { python3 -c "
import json,os,glob
d=json.load(open(os.environ['Y']+'/'+os.path.basename(os.environ['Y'])+'.json'))
print(' '.join(sorted(k for k in (os.path.basename(f)[:-5] for f in glob.glob('sunucu/kk_sayac/*.json')) if k not in d or d[k].get('durum')=='kontrol_hatasi')))"; }
for tur in 1 2 3 4 5; do E=$(eksik); [ -z "$E" ] && break; echo "NOT: tur $tur eksik: $E"; for k in $E; do timeout 400 python3 "$Y/yonetici.py" teslim "sunucu/kk_sayac/$k.json" 2>&1 | sed 's/^NOT: //' | cut -c1-160; sleep 6; done; sleep 15; done
echo "NOT: kalan eksik: $(eksik)"
python3 - <<'PY'
import sys, os, json, collections
from datetime import datetime, timedelta
sys.path.insert(0, os.environ["Y"]); import yonetici as Y
idx = Y.yukle(); print("AYAR", Y.sinir_al("KK_TR"), Y.saatler_al("KK_TR"), Y.saat_sirasi("KK_TR"), json.dumps(Y.ayar_al("KK_TR"), ensure_ascii=False))
pl = []; ot = []
for k, it in idx.items():
    c = it["kart"]; z = Y.zaman_oku(c.get("yayin_zamani")) if it.get("durum") in ("kuyrukta", "yayinda", "onaylandi") else None
    if z:
        for p in c.get("platformlar", []): pl.append((c.get("kanal"), p, z, c.get("seri")))
        if c.get("kanal") == "KK_TR" and z > datetime.now(Y.IST): ot.append((z.isoformat()[:16], k, c.get("seri")))
for k, it in idx.items():
    c = it["kart"]
    if c.get("kanal") == "KK_TR" and it.get("durum") == "onay_bekliyor" and not k.startswith("KK_SAYAC"): ot.append((str(c.get("plan_zamani"))[:16], k + " (onay bekliyor)", c.get("seri")))
for x in sorted(ot): print("DOLU", *x)
k = dict(idx["KK_SAYAC_02_DEPREM"]["kart"]); g0 = datetime.now(Y.IST).replace(hour=0, minute=0, second=0, microsecond=0)
for g in range(1, 24):
    r = []
    for h in (9, 10, 11, 12, 14, 16, 17, 18, 20, 21, 23):
        z = (g0 + timedelta(days=g)).replace(hour=h); n = Y.kilit_kontrol("DENEME", dict(k, yayin_zamani=z.isoformat(timespec="minutes")), "youtube", pl); r.append(f"{h}:{'BOS' if n is None else str(n[0])[:46]}")
    print("SAAT", f"{g0 + timedelta(days=g):%d.%m}", " | ".join(r))
PY
