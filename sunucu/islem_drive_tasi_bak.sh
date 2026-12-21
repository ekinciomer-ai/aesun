#!/bin/bash
# Salt okur: Drive'a taşıma durumu.
tail -6 /var/log/aesun-drive-tasi.log 2>/dev/null | sed 's/^/NOT: /'
tail -2 /var/log/aesun-drive-tasi.log.ayrinti 2>/dev/null | cut -c1-160 | sed 's/^/NOT: ayrıntı /'
echo "NOT: taşınan video dosyası: $(wc -l < /opt/aesun/havuz/arsiv_drive.tsv 2>/dev/null || echo 0) · boş yer $(df -h / | awk 'NR==2{print $4" ("$5" dolu)"}') · çalışıyor: $(pgrep -f tasi_calis.sh >/dev/null && echo evet || echo hayır)"
