#!/bin/bash
# AS_GT_KADINMITING1919 (Gündem + Tarih): video sunucuda (/opt/aesun/video_bekleyen/KADINMITING1919_TR.mp4). Kartı havuza teslim eder; yayın Ömer onayıyla.
set -u
[ -f /opt/aesun/video_bekleyen/KADINMITING1919_TR.mp4 ] || { echo "NOT: HATA KADINMITING1919_TR.mp4 yok"; exit 1; }
ffprobe -v error -show_entries stream=width,height -of csv=p=0 /opt/aesun/video_bekleyen/KADINMITING1919_TR.mp4 | head -1 | sed 's/^/NOT: çözünürlük /'
install -m 755 sunucu/havuz/yonetici.py /opt/aesun/havuz/yonetici.py
python3 /opt/aesun/havuz/yonetici.py teslim sunucu/havuz/teslim/AS_GT_KADINMITING1919.json
