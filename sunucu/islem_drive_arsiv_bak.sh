#!/bin/bash
# Salt okunur: sunucu → Drive içerik kopyasının ilerlemesi. Yalnız sayılar yazar (klasör/dosya adı yazmaz).
L=/var/log/aesun-drive-arsiv.log
D=$(systemctl is-active aesun-drive-arsiv 2>/dev/null)
echo "NOT: B1 durum: ${D:-yok} · başlangıç $(grep -m1 BASLADI $L 2>/dev/null | cut -c1-16) · $(grep BITTI $L 2>/dev/null | grep -v KLASOR | tail -1 | cut -c1-16)"
echo "NOT: B2 klasör: $(grep -c KLASOR_BITTI $L 2>/dev/null)/$(wc -l < /opt/aesun/drive/arsiv_klasorler.txt 2>/dev/null) bitti · farklı dosya toplamı: $(grep -oE 'fark=[0-9]+' $L 2>/dev/null | cut -d= -f2 | awk '{s+=$1} END{print s+0}') · kopya hatası: $(grep KLASOR_BITTI $L 2>/dev/null | grep -vc 'kod=0')"
echo "NOT: B3 son istatistik: $(grep -oE 'Transferred:.*|[0-9.]+ [KMGT]?i?B / [0-9.]+ [KMGT]?i?B, [0-9]+%.*' $L 2>/dev/null | tail -1 | cut -c1-120)"
echo "NOT: B4 disk boş: $(df -h / | awk 'NR==2{print $4" ("$5" dolu)"}')"
exit 0
