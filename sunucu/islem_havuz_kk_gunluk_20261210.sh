#!/bin/bash
# Kara Kutu (KK_TR) · "Mit mi Gerçek mi?" 10.12.2026 günlük üretim: yeni #58, #59, #60 + 09.12'den ertelenen #55, #56, #57: videoları sunucuya koyar, Yükleme Yöneticisi'ne teslim eder ve planlar. Yayın yalnız Ömer onayıyla.
set -u
mkdir -p /opt/aesun/video_bekleyen
for kod in KK_MIT_55_GERI_MANEVRA KK_MIT_56_KASIS KK_MIT_57_HAYVAN_OLUSU KK_MIT_58_SERIT_DEGISTIRME KK_MIT_59_OKUL_SERVISI KK_MIT_60_AKARYAKIT; do
  [ -f "sunucu/havuz/gelen/${kod}.mp4" ] || { echo "NOT: ${kod} videosu yok, atlandı"; continue; }
  [ -f "sunucu/havuz/teslim/${kod}.json" ] || { echo "NOT: ${kod} kartı yok, atlandı"; continue; }
  install -m 644 "sunucu/havuz/gelen/${kod}.mp4" "/opt/aesun/video_bekleyen/${kod}_kaynak.mp4" || { echo "NOT: HATA ${kod} kopyalanamadı"; continue; }
  python3 /opt/aesun/havuz/yonetici.py teslim "sunucu/havuz/teslim/${kod}.json"
done
python3 /opt/aesun/havuz/yonetici.py planla | grep -E "KK_MIT" || true
