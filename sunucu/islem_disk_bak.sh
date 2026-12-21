#!/bin/bash
# Salt okur: diski en çok dolduran klasörler (silme yok).
df -h / | tail -1 | awk '{print "NOT: disk boş "$4" / "$2}'
for d in /opt /var/lib/docker /var/yedek /var/log /tmp /root /home /srv; do [ -e $d ] && echo "NOT: $(du -sh $d 2>/dev/null | cut -f1) $d"; done
echo "NOT: --- /opt alt"; du -sh /opt/* 2>/dev/null | sort -rh | head -12 | sed 's/^/NOT: /'
echo "NOT: --- /opt ikinci düzey"; du -sh /opt/*/* 2>/dev/null | sort -rh | head -15 | sed 's/^/NOT: /'
echo "NOT: --- /var/yedek"; du -sh /var/yedek/* 2>/dev/null | sort -rh | head -5 | sed 's/^/NOT: /'
echo "NOT: --- docker"; timeout 120 docker system df 2>/dev/null | sed 's/^/NOT: /'
echo "NOT: --- docker birimleri"; du -sh /var/lib/docker/volumes/* 2>/dev/null | sort -rh | head -10 | sed 's/^/NOT: /'
echo "NOT: --- büyük dosyalar"; find / -xdev -type f -size +2G 2>/dev/null | head -20 | while read f; do echo "NOT: $(du -h "$f" | cut -f1) $f"; done
exit 0
