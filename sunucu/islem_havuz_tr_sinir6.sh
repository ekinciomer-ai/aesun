#!/bin/bash
# Yükleme Yöneticisi: Antik Stüdyo (TR) günde 4 (konu verilen günlerde 6) yayın · Ömer isteği 29.11.2026.
# Ana saatler 10:00/13:00/16:30/19:30; 6 olan günlerde ek saatler 07:30 ve 22:00 (iş kartında açıkça verilir). İki yayın arası en az 2,5 saat.
# Önce yedek alır, diğer kanallara dokunmaz. Toplam 8/gün sınırı değişmez; 6'lı günlerde ek iki kartta "toplam_sinir_istisna" kullanılır.
set -e
F=/opt/aesun/havuz/sinirlar.json
[ -f "$F" ] && cp "$F" "$F.yedek_$(date +%Y%m%d_%H%M%S)" && echo "NOT: yedek alındı"
install -m 755 sunucu/havuz/yonetici.py /opt/aesun/havuz/yonetici.py
python3 - "$F" <<'PY'
import json,sys,os
f=sys.argv[1];d=json.load(open(f,encoding='utf-8')) if os.path.exists(f) else {}
k=d.get("TR",{});print("önce TR:",k)
k.update({"gunluk":6,"ust":6,"ara_saat":2.5,"saatler":["10:00","13:00","16:30","19:30"],"not":"Ömer 29.11.2026: günde 4, konu verilen günlerde 6 (ek saatler 07:30, 22:00)"})
d["TR"]=k;tmp=f+".tmp";json.dump(d,open(tmp,"w",encoding="utf-8"),ensure_ascii=False,indent=1);os.replace(tmp,f)
print("NOT: TR sınırı:",d["TR"])
PY
python3 /opt/aesun/havuz/yonetici.py planla >/dev/null && echo "NOT: plan yenilendi"
