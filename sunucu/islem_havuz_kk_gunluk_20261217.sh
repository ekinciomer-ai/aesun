#!/bin/bash
# Kara Kutu (KK_TR) · "Mit mi Gerçek mi?" 17.12.2026 günlük üretim: #79, #80, #81 videolarını sunucuya koyar, Yükleme Yöneticisi'ne teslim eder ve planlar. Yayın yalnız Ömer onayıyla.
set -u
mkdir -p /opt/aesun/video_bekleyen
for kod in KK_MIT_79_UYUKLAMA KK_MIT_80_ROMORK KK_MIT_81_YOL_CALISMASI; do
  [ -f "sunucu/havuz/gelen/${kod}.mp4" ] || { echo "NOT: ${kod} videosu yok, atlandı"; continue; }
  [ -f "sunucu/havuz/teslim/${kod}.json" ] || { echo "NOT: ${kod} kartı yok, atlandı"; continue; }
  install -m 644 "sunucu/havuz/gelen/${kod}.mp4" "/opt/aesun/video_bekleyen/${kod}_kaynak.mp4" || { echo "NOT: HATA ${kod} kopyalanamadı"; continue; }
  python3 /opt/aesun/havuz/yonetici.py teslim "sunucu/havuz/teslim/${kod}.json"
done
python3 /opt/aesun/havuz/yonetici.py planla | grep -E "KK_MIT" || true
