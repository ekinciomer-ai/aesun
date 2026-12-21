#!/bin/bash
# Salt okur: yedek seyreltme durumu.
tail -3 /var/log/aesun-yedek-seyrelt.log 2>/dev/null | sed 's/^/NOT: /'
tail -2 /var/log/aesun-yedek-seyrelt.log.ayrinti 2>/dev/null | cut -c1-160 | sed 's/^/NOT: ayrıntı /'
echo "NOT: boş yer $(df -h / | awk 'NR==2{print $4" ("$5" dolu)"}')"
