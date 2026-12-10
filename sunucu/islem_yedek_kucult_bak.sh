#!/bin/bash
# Salt okunur: yedek küçültme durumu. Yalnız sayılar.
L=/var/log/aesun-yedek-kucult.log
g(){ awk -v b="$1" 'BEGIN{printf "%.1fG", b/1073741824}'; }
echo "NOT: E1 durum: $(systemctl is-active aesun-yedek-kucult 2>/dev/null) · adımlar: $(grep -oE 'ADIM[0-9a-z]+ [^ ]+( [^ ]+)?|DURDU.*|BITTI' $L 2>/dev/null | tr '\n' ';')"
b=$(grep -m1 BASLADI $L | grep -oE 'depo=[0-9]+' | cut -d= -f2); s=$(grep BITTI $L | tail -1 | grep -oE 'depo=[0-9]+' | cut -d= -f2)
echo "NOT: E2 yedek deposu: önce $(g ${b:-0}) · şimdi $(du -sh /var/yedek/restic | cut -f1) · $(grep BITTI $L | grep -oE 'anlik=[0-9]+')"
echo "NOT: E3 disk boş: $(df -h / | awk 'NR==2{print $4" ("$5" dolu)"}') · çalışan konteyner: $(docker ps -q | wc -l)/$(docker ps -aq | wc -l)"
exit 0
