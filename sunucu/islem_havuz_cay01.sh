#!/bin/bash
# Nasıl Yapıldı · NY_CAY_01_DEMLEME: videoyu önizleme dalından indirir, kartı havuza teslim eder, Ömer'in onayını işler (17.12 "paylaş ve seri yap").
set -u
mkdir -p /opt/aesun/video_bekleyen
curl -sSfL -o /opt/aesun/video_bekleyen/NY_CAY_01_DEMLEME_kaynak.mp4 "https://raw.githubusercontent.com/ekinciomer-ai/aesun/video-onizleme/NY_CAY_01_DEMLEME.mp4" || { echo "NOT: HATA video indirilemedi"; exit 1; }
ffprobe -v error -show_entries stream=width,height -of csv=p=0 /opt/aesun/video_bekleyen/NY_CAY_01_DEMLEME_kaynak.mp4 | head -1 | sed 's/^/NOT: çözünürlük /'
install -m 755 sunucu/havuz/yonetici.py /opt/aesun/havuz/yonetici.py
python3 /opt/aesun/havuz/yonetici.py teslim sunucu/havuz/teslim/NY_CAY_01_DEMLEME.json
python3 /opt/aesun/havuz/yonetici.py onay NY_CAY_01_DEMLEME evet "Ömer 17.12 22:50: paylaş ve seri yap"
python3 /opt/aesun/havuz/yonetici.py planla
python3 /opt/aesun/havuz/yonetici.py durum | grep -i -A2 NY_CAY_01 || true
