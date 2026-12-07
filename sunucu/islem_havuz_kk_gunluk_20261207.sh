#!/bin/bash
# Kara Kutu (KK_TR) · "Mit mi Gerçek mi?" 07.12.2026 günlük üretim: #49, #50, #51 (yeni) + #46, #47, #48 (06.12 seslendirme kotası nedeniyle kalan bölümler): videoları sunucuya koyar, Yükleme Yöneticisi'ne teslim eder ve planlar. Yayın yalnız Ömer onayıyla.
set -u
mkdir -p /opt/aesun/video_bekleyen
for kod in KK_MIT_46_U_DONUSU KK_MIT_47_CEKICI KK_MIT_48_KORKULUK KK_MIT_49_YAGMUR KK_MIT_50_KALDIRIM KK_MIT_51_KOPEK; do
  [ -f "sunucu/havuz/gelen/${kod}.mp4" ] || { echo "NOT: ${kod} videosu yok, atlandı"; continue; }
  [ -f "sunucu/havuz/teslim/${kod}.json" ] || { echo "NOT: ${kod} kartı yok, atlandı"; continue; }
  install -m 644 "sunucu/havuz/gelen/${kod}.mp4" "/opt/aesun/video_bekleyen/${kod}_kaynak.mp4" || { echo "NOT: HATA ${kod} kopyalanamadı"; continue; }
  python3 /opt/aesun/havuz/yonetici.py teslim "sunucu/havuz/teslim/${kod}.json"
done
python3 /opt/aesun/havuz/yonetici.py planla | grep -E "KK_MIT" || true
