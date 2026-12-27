#!/bin/bash
# Ömür Dediğin Kısa Hikâyeler #1: videoyu havuza teslim eder, Ömer'in onayını (karar dosyası) uygular ve yalnız kontrol temizse kuyruğa hazırlar.
set -u
kod=OD_HIKAYE_01_KAPANMAYAN_HAT; Y=/opt/aesun/havuz/yonetici.py
mkdir -p /opt/aesun/video_bekleyen
install -m 644 "sunucu/havuz/gelen/${kod}.mp4" "/opt/aesun/video_bekleyen/${kod}_kaynak.mp4" || { echo "NOT: HATA ${kod} kopyalanamadı"; exit 1; }
python3 $Y teslim "sunucu/havuz/teslim/${kod}.json"
python3 - <<PY
import json,subprocess
k=json.load(open("sunucu/havuz/karar/${kod}.json",encoding="utf-8"))
subprocess.run(["python3","$Y","onay",k["kod"],k["karar"],k["not"],k["yayin_zamani"]])
PY
python3 $Y yonlendir
