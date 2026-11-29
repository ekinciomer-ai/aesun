#!/bin/bash
# Takvimin İsimleri TR (3 bölüm): videolar sunucuda. Kartları havuza teslim eder; yayın Ömer onayıyla.
set -u
install -m 755 sunucu/havuz/yonetici.py /opt/aesun/havuz/yonetici.py
[ -f /opt/aesun/video_bekleyen/TAKVIM_GUNLER_TR.mp4 ] || { echo "NOT: HATA TAKVIM_GUNLER_TR.mp4 yok"; exit 1; }
python3 /opt/aesun/havuz/yonetici.py teslim sunucu/havuz/teslim/AS_TK_GUNLER.json
[ -f /opt/aesun/video_bekleyen/TAKVIM_AYLAR_TR.mp4 ] || { echo "NOT: HATA TAKVIM_AYLAR_TR.mp4 yok"; exit 1; }
python3 /opt/aesun/havuz/yonetici.py teslim sunucu/havuz/teslim/AS_TK_AYLAR.json
[ -f /opt/aesun/video_bekleyen/TAKVIM_MEVSIMLER_TR.mp4 ] || { echo "NOT: HATA TAKVIM_MEVSIMLER_TR.mp4 yok"; exit 1; }
python3 /opt/aesun/havuz/yonetici.py teslim sunucu/havuz/teslim/AS_TK_MEVSIMLER.json
