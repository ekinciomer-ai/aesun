#!/bin/bash
# Salt okur: temizlik adayları ayrıntısı (silme yok).
du -sh /root/* /root/.[a-z]* 2>/dev/null | sort -rh | head -6 | sed 's/^/NOT: root /'
echo "NOT: video_bekleyen: $(ls /opt/aesun/video_bekleyen | wc -l) dosya; 30 günden eski: $(find /opt/aesun/video_bekleyen -type f -mtime +30 | wc -l) adet $(find /opt/aesun/video_bekleyen -type f -mtime +30 -print0 | du -ch --files0-from=- 2>/dev/null | tail -1 | cut -f1)"
echo "NOT: video_bekleyen 7 günden eski: $(find /opt/aesun/video_bekleyen -type f -mtime +7 -print0 | du -ch --files0-from=- 2>/dev/null | tail -1 | cut -f1)"
du -sh /opt/aesun/havuz/* 2>/dev/null | sort -rh | head -5 | sed 's/^/NOT: havuz /'
echo "NOT: kullanılmayan imajlar:"; docker images --format '{{.Repository}}:{{.Tag}} {{.Size}} {{.ID}}' | while read n s i; do docker ps -a -q --filter ancestor=$i | grep -q . || echo "NOT:   $n $s"; done
echo "NOT: sarkan imaj: $(docker images -f dangling=true -q | wc -l)"
echo "NOT: journal: $(journalctl --disk-usage 2>/dev/null)"
echo "NOT: apt önbellek: $(du -sh /var/cache/apt 2>/dev/null | cut -f1)"
RESTIC_REPOSITORY=/var/yedek/restic RESTIC_PASSWORD_FILE=/opt/aesun/sir/restic.pass timeout 120 restic snapshots --compact 2>/dev/null | tail -3 | sed 's/^/NOT: restic /'
exit 0
