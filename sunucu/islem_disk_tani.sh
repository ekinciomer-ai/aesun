#!/bin/bash
# Salt okunur teşhis: disk dolu mu, yer nereye gitti? Hiçbir şey silmez/değiştirmez.
echo "NOT: df: $(df -h / /tmp /var/lib/docker 2>/dev/null | awk 'NR>1{print $6" "$2" dolu "$3" boş "$4" "$5}' | sort -u | tr '\n' ';')"
echo "NOT: inode: $(df -i / | tail -1 | awk '{print $5}')"
for d in / /opt /var /var/lib/docker /tmp /var/yedek /opt/aesun /opt/tampon /var/log /root /home; do
  echo "NOT: du $d → $(timeout 120 du -xsh --exclude=/proc "$d" 2>/dev/null | cut -f1)"; done
echo "NOT: /opt alt: $(timeout 120 du -xsh /opt/* 2>/dev/null | sort -rh | head -10 | tr '\t\n' ' ;')"
echo "NOT: /var alt: $(timeout 120 du -xsh /var/* 2>/dev/null | sort -rh | head -8 | tr '\t\n' ' ;')"
echo "NOT: /tmp alt: $(timeout 120 du -xsh /tmp/* /tmp/.[!.]* 2>/dev/null | sort -rh | head -12 | tr '\t\n' ' ;')"
echo "NOT: /opt/aesun alt: $(timeout 120 du -xsh /opt/aesun/* 2>/dev/null | sort -rh | head -10 | tr '\t\n' ' ;')"
echo "NOT: /var/yedek alt: $(timeout 120 du -xsh /var/yedek/* 2>/dev/null | sort -rh | head -6 | tr '\t\n' ' ;')"
echo "NOT: docker df: $(timeout 120 docker system df 2>/dev/null | tr -s ' ' | tr '\n' ';')"
echo "NOT: büyük birimler: $(timeout 180 du -xsh /var/lib/docker/volumes/* 2>/dev/null | sort -rh | head -8 | tr '\t\n' ' ;')"
echo "NOT: 1 GB üstü dosyalar: $(timeout 180 find / -xdev -type f -size +1G -printf '%s %p\n' 2>/dev/null | sort -rn | head -12 | awk '{printf "%.1fG %s; ", $1/1e9, $2}')"
echo "NOT: son 6 saatte büyüyen (>200MB): $(timeout 180 find / -xdev -type f -size +200M -mmin -360 -printf '%s %p\n' 2>/dev/null | sort -rn | head -12 | awk '{printf "%.1fG %s; ", $1/1e9, $2}')"
echo "NOT: journal: $(journalctl --disk-usage 2>/dev/null)"
exit 0
