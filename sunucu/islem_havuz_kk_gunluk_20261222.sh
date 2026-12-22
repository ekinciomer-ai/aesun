#!/bin/bash
# Kara Kutu (KK_TR) · "Mit mi Gerçek mi?" 22.12.2026 günlük üretim: #94, #95, #96 videolarını sunucuya koyar, Yükleme Yöneticisi'ne teslim eder ve planlar. Yayın yalnız Ömer onayıyla.
set -u
mkdir -p /opt/aesun/video_bekleyen
for kod in KK_MIT_94_SOLLAMA_HIZ KK_MIT_95_EV_HANIMI KK_MIT_96_VIRAJ_LEVHA; do
  [ -f "sunucu/havuz/gelen/${kod}.mp4" ] || { echo "NOT: ${kod} videosu yok, atlandı"; continue; }
  [ -f "sunucu/havuz/teslim/${kod}.json" ] || { echo "NOT: ${kod} kartı yok, atlandı"; continue; }
  install -m 644 "sunucu/havuz/gelen/${kod}.mp4" "/opt/aesun/video_bekleyen/${kod}_kaynak.mp4" || { echo "NOT: HATA ${kod} kopyalanamadı"; continue; }
  python3 /opt/aesun/havuz/yonetici.py teslim "sunucu/havuz/teslim/${kod}.json"
done
python3 /opt/aesun/havuz/yonetici.py planla | grep -E "KK_MIT" || true
