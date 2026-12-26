#!/bin/bash
# Kara Kutu · Sayaç serisini plan sırasında öne alır (Ömer kararı 26.12.2026: "1" = Sayaç günde 2, onay bekleyen Mit serisi beklesin).
# Yalnız Sayaç kartlarının sira değeri değişir ve plan önerisi yeniden hesaplanır. Onay yok, yayın yok, silme yok; onaylı/kuyruktaki işlere dokunulmaz.
# Geri alma: sira değerini -100 çıkarılmış hâlden eski hâline (+100) getirip planla çalıştır.
set -eu
Y=$(ls -d /opt/aesun/hav?z | head -1); export Y
python3 - <<'PY'
import sys, os, json
sys.path.insert(0, os.environ["Y"]); import yonetici as M
idx = M.yukle(); json.dump({k: [v.get("durum"), v["kart"].get("yayin_zamani")] for k, v in idx.items()}, open("/tmp/kk_sayac_once.json", "w")); n = 0
for k, it in idx.items():
    if k.startswith("KK_SAYAC_") and it.get("durum") == "onay_bekliyor":
        s = int(k.split("_")[2]) - 100
        if it["kart"].get("sira") != s: it["kart"]["sira"] = s; M.olay(it, "Ömer kararı 26.12: Sayaç günde 2, plan sırasında öne alındı"); n += 1
M.kaydet(idx); print("NOT: öne alınan", n)
PY
timeout 300 python3 "$Y/yonetici.py" planla > /dev/null
python3 - <<'PY'
import sys, os, json, collections
sys.path.insert(0, os.environ["Y"]); import yonetici as M
idx = M.yukle(); o = json.load(open("/tmp/kk_sayac_once.json"))
print("NOT: durumu/yayın saati değişen iş:", [k for k, v in o.items() if k in idx and [idx[k].get("durum"), idx[k]["kart"].get("yayin_zamani")] != v] or "yok")
s = sorted((str(v["kart"].get("plan_zamani"))[:16], k) for k, v in idx.items() if k.startswith("KK_SAYAC_")); c = collections.Counter(z[:10] for z, _ in s)
for z, k in s: print("SIRA", z, k)
print("NOT: Sayaç", len(s), "bölüm,", s[0][0], "->", s[-1][0], "| günlük dağılım", dict(collections.Counter(c.values())), "| durum", dict(collections.Counter(v.get("durum") for k, v in idx.items() if k.startswith("KK_SAYAC_"))))
m = sorted((str(v["kart"].get("plan_zamani"))[:16], k) for k, v in idx.items() if v["kart"].get("kanal") == "KK_TR" and v.get("durum") == "onay_bekliyor" and not k.startswith("KK_SAYAC_") and v["kart"].get("plan_zamani"))
print("NOT: bekleyen Mit ve diğerleri", len(m), "iş,", m[0] if m else "-", "->", m[-1] if m else "-")
PY
