#!/bin/bash
# Makinenin İçinde (NY_MAKINE_*): yeni kartları havuza teslim eder, kalite kapısından geçirir. Yayın zamanı ve onay ayrı adımdır.
set -u
install -m 755 sunucu/havuz/yonetici.py /opt/aesun/havuz/yonetici.py
for k in sunucu/havuz/teslim/NY_MAKINE_*.json; do [ -f "$k" ] && python3 /opt/aesun/havuz/yonetici.py teslim "$k"; done
python3 - <<'PY'
import sys; sys.path.insert(0, "/opt/aesun/havuz")
import yonetici as Y
g, a, t = Y.sinir_al("NY"); print(f"NOT: NY sınırı günde {g}, ara {a} saat ({t}); saatler {Y.saatler_al('NY')}")
idx = Y.yukle(); from collections import Counter
print("NOT: NY havuz durumu", dict(Counter(i.get("durum") for i in idx.values() if i.get("kart", {}).get("kanal") == "NY")))
PY
