#!/bin/bash
# Yükleme Yöneticisi: Kozmos Lab TR günde 6 yayın · Ömer isteği 10.12.2026 (sohbet: "video sayısını 6'ya çıkaralım").
# Önce yedek alır, diğer kanallara dokunmaz. Tüm kanallar toplamı sınırı (8/gün) değişmez.
set -e
F=/opt/aesun/havuz/sinirlar.json
[ -f "$F" ] && cp "$F" "$F.yedek_$(date +%Y%m%d_%H%M%S)" && echo "NOT: yedek alındı"
python3 - "$F" <<'PY'
import json,sys,os
f=sys.argv[1];d=json.load(open(f,encoding='utf-8')) if os.path.exists(f) else {}
k=d.get("KZ_TR",{});print("NOT: önce KZ_TR:",k)
k.update({"gunluk":6,"ust":6,"ara_saat":2,"saatler":["09:00","11:30","14:00","16:30","19:00","21:30"],"not":"Ömer 10.12.2026: günde 6 (8-bit bilim 3 + diğer seriler)"})
d["KZ_TR"]=k;tmp=f+".tmp";json.dump(d,open(tmp,"w",encoding="utf-8"),ensure_ascii=False,indent=1);os.replace(tmp,f)
print("NOT: KZ_TR sınırı:",d["KZ_TR"]); print("NOT: varsayılan:",d.get("varsayilan"))
PY
python3 /opt/aesun/havuz/yonetici.py planla 2>&1 | grep -E "KZ_8BIT" | cut -c1-200 | sed 's/^/NOT: /'
echo "NOT: plan yenilendi"
