#!/bin/bash
# Yükleme Yöneticisi: bütün kanallarda günde 6 (kartta istenirse 8) yayın · Ömer isteği 10.12.2026 (sohbet: "toplam 6-8 yayın/kanala çıkaralım").
# Önce yedek alır. Açılışı 30 günden yeni hesapların kilidine DOKUNMAZ (günde 1 kalır). Toplam sınır kanal sayısına göre açılır.
set -e
F=/opt/aesun/havuz/sinirlar.json
[ -f "$F" ] && cp "$F" "$F.yedek_$(date +%Y%m%d_%H%M%S)" && echo "NOT: yedek alındı"
python3 - "$F" <<'PY'
import json,sys,os
from datetime import datetime,timedelta
f=sys.argv[1];d=json.load(open(f,encoding='utf-8')) if os.path.exists(f) else {}
TR=["08:30","11:00","13:30","16:00","18:30","21:00"]
EN=["16:00","18:30","21:00","23:30","02:00","04:30"]
ES=["17:00","19:30","22:00","00:30","03:00","05:30"]
K={"OD":TR,"KZ_TR":TR,"TR":TR,"YR":TR,"NY":TR,"LM":TR,"KK_TR":TR,"KZ_EN":EN,"EN":EN,"KK_EN":EN,"ES":ES,"KK_ES":ES,"KZ_ES":ES}
n=0
for kanal,saat in K.items():
    k=d.get(kanal,{})
    yeni=False
    if k.get("acilis"):
        try: yeni=(datetime.now()-datetime.fromisoformat(str(k["acilis"])[:10]))<timedelta(days=30)
        except Exception: pass
    if yeni:
        print(f"NOT: {kanal} yeni hesap (açılış {k['acilis']}): kilit korundu, değişmedi"); continue
    k.update({"gunluk":6,"ust":8,"ara_saat":2})
    if len(k.get("saatler",[]))<6: k["saatler"]=saat
    k["not"]="Ömer 10.12.2026: günde 6, kartta istenirse 8"
    d[kanal]=k;n+=1
v=d.get("varsayilan",{});v["toplam_gunluk"]=max(int(v.get("toplam_gunluk",8)),n*8);d["varsayilan"]=v
tmp=f+".tmp";json.dump(d,open(tmp,"w",encoding="utf-8"),ensure_ascii=False,indent=1);os.replace(tmp,f)
print(f"NOT: {n} kanal günde 6 (üst 8); toplam sınır {v['toplam_gunluk']}/gün")
PY
python3 /opt/aesun/havuz/yonetici.py planla 2>&1 | grep -E "KZ_8BIT" | cut -c1-200 | sed 's/^/NOT: /'
echo "NOT: plan yenilendi"
