#!/bin/bash
# Kara Kutu (KK_TR) · "Mit mi Gerçek mi?" #25, #26, #27 (29.11.2026 günlük üretim): videoları sunucuya koyar, Yükleme Yöneticisi'ne teslim eder ve planlar. Yayın yalnız Ömer onayıyla.
set -u
mkdir -p /opt/aesun/video_bekleyen
for kod in KK_MIT_25_SU_BIRIKINTISI KK_MIT_26_ANA_YOL KK_MIT_27_DEGER_KAYBI; do
  [ -f "sunucu/havuz/gelen/${kod}.mp4" ] || { echo "NOT: ${kod} videosu yok, atlandı"; continue; }
  install -m 644 "sunucu/havuz/gelen/${kod}.mp4" "/opt/aesun/video_bekleyen/${kod}_kaynak.mp4" || { echo "NOT: HATA ${kod} kopyalanamadı"; continue; }
  python3 /opt/aesun/havuz/yonetici.py teslim "sunucu/havuz/teslim/${kod}.json"
done
python3 /opt/aesun/havuz/yonetici.py planla | grep -E "KK_MIT" || true
