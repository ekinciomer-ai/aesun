#!/bin/bash
# Yükleme Yöneticisi: Antik Stüdyo (TR) günde 4 yayın, saatler 10:00 / 13:00 / 16:30 / 19:30 · Ömer isteği 23.11.2026.
# Önce yedek alır, diğer kanallara dokunmaz. Toplam günlük sınır (8) yonetici.py'de değişmeden kalır.
set -e
F=/opt/aesun/havuz/sinirlar.json
[ -f "$F" ] && cp "$F" "$F.yedek_$(date +%Y%m%d_%H%M%S)" && echo "NOT: yedek alındı"
python3 - "$F" <<'PY'
import json,sys,os
f=sys.argv[1];d=json.load(open(f,encoding='utf-8')) if os.path.exists(f) else {}
k=d.get("TR",{});print("önce TR:",k)
k.update({"gunluk":4,"ara_saat":3,"saatler":["10:00","13:00","16:30","19:30"],"not":"Ömer isteği 23.11.2026: günde 4 yayın"})
d["TR"]=k;tmp=f+".tmp";json.dump(d,open(tmp,"w",encoding="utf-8"),ensure_ascii=False,indent=1);os.replace(tmp,f)
print("sonra TR:",d["TR"])
print("NOT: TR günde 4, saatler 10:00/13:00/16:30/19:30")
PY
python3 /opt/aesun/havuz/yonetici.py planla | grep -E "Antik|TR\b" | head -20 || true
