#!/bin/bash
# Tarım Lab videolarının havuz ve yayın durumu (salt okunur).
set -u
Y=/opt/aesun/havuz/yonetici.py
python3 $Y durum 2>/dev/null | grep 'TL_' | sed 's/^NOT: //; s/^/NOT: /' | cut -c1-300 | head -8
grep -rlE 'TL_01_YER_FISTIGI' /opt/aesun/youtube /opt/aesun/havuz --include=*.json 2>/dev/null | head -8 | sed 's#.*/##; s/^/NOT: kayıt: /'
python3 - <<'PY'
import json,glob
def ara(o,yol=""):
    if isinstance(o,dict):
        if any(str(v).startswith("TL_01") for v in o.values() if isinstance(v,str)):
            print("NOT:",{k:(str(v)[:160]) for k,v in o.items() if k in("kod","durum","kilit","hata","plan_zamani","yayin_zamani","video_id","youtube_id","gizlilik","sonuc","deneme","son_hata")})
        for k,v in o.items(): ara(v)
    elif isinstance(o,list):
        for v in o: ara(v)
for f in glob.glob("/opt/aesun/havuz/*.json")+glob.glob("/opt/aesun/youtube/*.json"):
    try: ara(json.load(open(f,encoding="utf-8")))
    except Exception: pass
PY
