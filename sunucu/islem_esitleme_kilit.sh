#!/bin/bash
# Portal verisi eşitlemesini kilitleyen eski git kilit dosyasını (10 dk'dan eski) temizler; çalışan git işine dokunmaz.
# 16.12.2026 (kullanıcı onayıyla): /veri/epias-ptf/.git/index.lock ≈10 Ara'dan beri eşitlemeyi durduruyordu (panelde 9–15 Ara boş).
set -u
echo "NOT: önce: $(curl -s --max-time 10 https://api.aksarayenerji.net/v1/saglik | cut -c1-160)"
docker exec aesun-api sh -c 'find /veri/epias-ptf/.git -maxdepth 1 -name "*.lock" -mmin +10 -print -delete' 2>&1 | sed 's/^/NOT: silindi: /'
docker exec aesun-api sh -c 'ls -la /veri/epias-ptf/.git/*.lock 2>/dev/null' | sed 's/^/NOT: kalan kilit: /'
sleep 90
echo "NOT: sonra: $(curl -s --max-time 10 https://api.aksarayenerji.net/v1/saglik | cut -c1-200)"
echo "NOT: son commit: $(docker exec aesun-api sh -c 'cd /veri/epias-ptf && git log -1 --format="%h %ci %s"' 2>&1 | cut -c1-160)"
