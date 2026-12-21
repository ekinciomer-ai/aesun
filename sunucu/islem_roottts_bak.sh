#!/bin/bash
# Salt okur: /root/tts içeriği (silme yok).
du -sh /root/tts/* /root/tts/.[a-z]* 2>/dev/null | sort -rh | head -12 | sed 's/^/NOT: /'
echo "NOT: son değişiklik: $(find /root/tts -type f -printf '%TY-%Tm-%Td\n' 2>/dev/null | sort | tail -1) · en eski: $(find /root/tts -type f -printf '%TY-%Tm-%Td\n' 2>/dev/null | sort | head -1)"
ls -la /root/tts 2>/dev/null | head -15 | sed 's/^/NOT: ls /'
grep -rl "/root/tts" /etc/systemd /etc/cron* /opt/aesun/*.sh 2>/dev/null | head -5 | sed 's/^/NOT: kullanan /'
