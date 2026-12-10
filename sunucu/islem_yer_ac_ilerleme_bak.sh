#!/bin/bash
# Salt okunur: yer açma işinin durumu. Yalnız sayılar.
L=/var/log/aesun-yer-ac.log
echo "NOT: D1 durum: $(systemctl is-active aesun-yer-ac 2>/dev/null) · $(grep BITTI $L 2>/dev/null | grep -v KLASOR | tail -1 | cut -c1-16)"
echo "NOT: D2 klasör: $(grep -c KLASOR_BITTI $L 2>/dev/null)/6 · hata: $(grep KLASOR_BITTI $L 2>/dev/null | grep -vc 'kod=0') · açılan: $(grep -oE 'acilan=-?[0-9]+' $L 2>/dev/null | cut -d= -f2 | awk '{s+=$1}END{printf "%.1fG", s/1073741824}') · $(grep -oE 'tasinan=[0-9]+' $L | tail -1)"
echo "NOT: D3 disk boş: $(df -h / | awk 'NR==2{print $4" ("$5" dolu)"}') · çalışan konteyner: $(docker ps -q | wc -l)/$(docker ps -aq | wc -l)"
exit 0
