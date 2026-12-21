#!/bin/bash
# Medeniyet Evleri #1 Çatalhöyük: videoyu havuza teslim eder, Ömer'in onayını (karar dosyası) uygular ve yalnız kontrol temizse kuyruğa hazırlar.
set -u
kod=AS_ME_01_CATALHOYUK; Y=/opt/aesun/havuz/yonetici.py
mkdir -p /opt/aesun/video_bekleyen
install -m 644 "sunucu/havuz/gelen/${kod}.mp4" "/opt/aesun/video_bekleyen/${kod}_kaynak.mp4" || { echo "NOT: HATA ${kod} kopyalanamadı"; exit 1; }
python3 $Y teslim "sunucu/havuz/teslim/${kod}.json"
python3 - <<PY
import json,subprocess
k=json.load(open("sunucu/havuz/karar/${kod}.json",encoding="utf-8"))
subprocess.run(["python3","$Y","onay",k["kod"],k["karar"],k["not"],k["yayin_zamani"]])
PY
python3 $Y yonlendir
python3 $Y durum --json | python3 -c "import sys,json
j=json.loads(sys.stdin.read()); o=[x for x in (j if isinstance(j,list) else j.get('isler',j.get('videolar',[]))) if x.get('kod')=='$kod']; print('NOT: durum',json.dumps(o,ensure_ascii=False)[:700])"
