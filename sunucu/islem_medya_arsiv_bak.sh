#!/bin/bash
# Yalnız okur: Drive'a taşınabilecek yayınlanmış videolar ve Drive kotası/yedek dış kopyası.
set -u
[ -f /opt/aesun/drive/rclone.conf ] || { echo "NOT: HATA Drive bağlantısı yok"; exit 1; }
python3 -I sunucu/bakim/medya_arsiv.py plan
echo "NOT: yedek dış kopya Drive'da: $(timeout 180 rclone --config /opt/aesun/drive/rclone.conf size gdrive:aesun-yedek/restic 2>&1 | tr '\n' ' ' | head -c 160)"
echo "NOT: dış kopya son kayıt: $(tail -2 /var/log/aesun-dis-kopya.log 2>/dev/null | tr '\n' ' ')"
echo "NOT: disk boş $(df -h / | tail -1 | awk '{print $4}')"
