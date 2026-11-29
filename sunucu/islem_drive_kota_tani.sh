#!/bin/bash
# Salt okunur: sunucunun Drive bağlantısı ve kotası. Hiçbir şey yazmaz/silmez.
set -u
C=/opt/aesun/drive/rclone.conf
[ -f $C ] || { echo "NOT: Drive bağlantısı YOK (rclone.conf yok)"; exit 0; }
echo "NOT: KOTA: $(timeout 60 rclone --config $C about gdrive: 2>&1 | tr '\n' ' ' | head -c 300)"
echo "NOT: YEDEK_KLASOR: $(timeout 120 rclone --config $C size gdrive:aesun-yedek 2>&1 | tr '\n' ' ' | head -c 200)"
echo "NOT: SON_ESITLEME: $(ls -l --time-style=+%F_%R $C 2>/dev/null | awk '{print $6}') · restic yerel: $(du -sh /var/yedek/restic | cut -f1) · snapshot: $(ls /var/yedek/restic/snapshots 2>/dev/null | wc -l)"
exit 0
