#!/bin/bash
# 8-Bit Bilim: plan ve durum özeti (yalnız okur)
set -u
python3 /opt/aesun/havuz/yonetici.py planla 2>&1 | grep -E "KZ_8BIT" | cut -c1-200
python3 - <<'PY'
import json,glob,os
for f in ("/opt/aesun/havuz/plan.json","/opt/aesun/havuz/durum.json","/opt/aesun/havuz/havuz.json"):
    if not os.path.exists(f): continue
    try: j=json.load(open(f,encoding="utf-8"))
    except Exception as e: print("NOT:",f,"okunamadı"); continue
    def yuru(o,yol=""):
        if isinstance(o,dict):
            if str(o.get("kod","")).startswith("KZ_8BIT"):
                print("NOT:",os.path.basename(f),o.get("kod"),o.get("durum",""),o.get("yayin_zamani") or o.get("plan") or o.get("zaman") or "")
            for k,v in o.items():
                if k.startswith("KZ_8BIT") and isinstance(v,dict):
                    print("NOT:",os.path.basename(f),k,v.get("durum",""),v.get("yayin_zamani") or v.get("plan") or (v.get("onay") or {}).get("yayin_zamani") or "")
                yuru(v)
        elif isinstance(o,list):
            for v in o: yuru(v)
    yuru(j)
PY
