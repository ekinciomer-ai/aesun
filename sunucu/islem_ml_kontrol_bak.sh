#!/bin/bash
# Mimari Lab: ML_* kanalları sunucuya bağlı mı, plan saatleri ne? Salt okunur, kimlik yazılmaz.
python3 - <<'PY'
import json, os
D = "/opt/aesun/youtube"; f = D + "/kanal_kod.json"
kk = json.load(open(f)) if os.path.exists(f) else {}
for k in ("ML_TR", "ML_EN", "ML_ES", "TL_TR"):
    v = kk.get(k); print("NOT:", k, "bağlı" if v and os.path.exists(f"{D}/kanallar/{v['id']}.json") else "bağlı değil")
s = "/opt/aesun/havuz/sinirlar.json"; d = json.load(open(s)) if os.path.exists(s) else {}
print("NOT: ML_TR ayar", json.dumps(d.get("ML_TR"), ensure_ascii=False))
h = json.load(open("/opt/aesun/havuz/havuz.json"))
print("NOT: ML işleri", [(k, v.get("durum"), v["kart"].get("yayin_zamani")) for k, v in h.items() if str(v["kart"].get("kanal", "")).startswith("ML_")])
PY
python3 -c "import subprocess;print('NOT: kalite kapısı var')" && grep -n "engel.append\|uyari.append" /opt/aesun/kalite_kapisi.py | cut -c1-200 | sed 's/^/NOT: /' | head -30
