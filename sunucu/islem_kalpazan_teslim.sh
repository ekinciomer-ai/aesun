#!/bin/bash
# Kalpazan (Gündem + Tarih): video sunucuda (/opt/aesun/video_bekleyen/KALPAZAN_TR.mp4). Kartı havuza teslim eder; yayın Ömer onayıyla.
set -u
[ -f /opt/aesun/video_bekleyen/KALPAZAN_TR.mp4 ] || { echo "NOT: HATA KALPAZAN_TR.mp4 yok"; exit 1; }
install -m 755 sunucu/havuz/yonetici.py /opt/aesun/havuz/yonetici.py
python3 /opt/aesun/havuz/yonetici.py teslim sunucu/havuz/teslim/AS_GT_KALPAZAN.json
