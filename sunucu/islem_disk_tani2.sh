#!/bin/bash
# Salt okunur: /var ve /opt alt klasörlerini tek satırda özetler. Hiçbir şey silmez.
set -u
ozet(){ timeout 300 du -xh --max-depth=$2 "$1" 2>/dev/null | sort -rh | sed -n "2,${3}p" | awk '{printf "%s %s; ",$1,$2}'; }
echo "NOT: VAR: $(ozet /var 2 14)"
echo "NOT: OPT: $(ozet /opt 2 14)"
echo "NOT: YEDEK: $(ls -la --block-size=M /var/yedek 2>/dev/null | tail -n +4 | awk '{printf "%s %s; ",$5,$9}' | head -c 1500)"
echo "NOT: DOCKER: $(timeout 120 docker system df --format '{{.Type}}={{.Size}}/geri:{{.Reclaimable}}' 2>/dev/null | tr '\n' ' ')"
echo "NOT: ROOT: $(ozet /root 1 8)"
echo "NOT: BUYUK: $(timeout 300 find / -xdev -type f -size +2G -printf '%s %p\n' 2>/dev/null | sort -rn | head -12 | awk '{printf "%.1fG %s; ", $1/1073741824, $2}')"
exit 0
