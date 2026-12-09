#!/bin/bash
# Ömer onayı (9 Ara 2026, "taşı ve sil"): yayınlanmış videolar Drive'a taşınır; yerel kopya ancak Drive md5'i eşleşince silinir.
# Ön yedek atlanır: medya zaten taşınmadan önce Drive'a doğrulanarak yükleniyor.
set -u
[ -f /opt/aesun/drive/rclone.conf ] || { echo "NOT: HATA Drive bağlantısı yok"; exit 1; }
mkdir -p /opt/aesun/bakim && install -m 700 sunucu/bakim/medya_arsiv.py sunucu/bakim/medya_geri.sh /opt/aesun/bakim/
echo "NOT: önce boş $(df -h / | tail -1 | awk '{print $4}')"
python3 -I /opt/aesun/bakim/medya_arsiv.py tasi
echo "NOT: sonra boş $(df -h / | tail -1 | awk '{print $4" ("$5" dolu)"}')"
echo "NOT: siteler: api $(curl -s -o /dev/null -w '%{http_code}' --max-time 10 https://api.aksarayenerji.net/v1/saglik) · portal $(curl -s -o /dev/null -w '%{http_code}' --max-time 10 https://portal.aksarayenerji.net/)"
