#!/bin/bash
# Salt okunur: portal kullanıcı listesinin sunucu kopyası (api /v1/acik/portal/veri.json) GitHub ile eşit mi?
# İsim/kullanıcı adı yazdırmaz; yalnız sayı, sha ve eşitleme durumu.
U="https://api.aksarayenerji.net/v1/acik/portal/veri.json"
H=$(curl -s -D - -o /tmp/vk.json --max-time 20 "$U?t=$(date +%s)")
echo "NOT: açık uç http $(echo "$H" | head -1 | tr -d '\r') · X-Veri-Sha $(echo "$H" | grep -i '^x-veri-sha' | cut -d' ' -f2 | tr -d '\r')"
echo "NOT: sunucu kopyası kullanıcı sayısı $(python3 -c 'import json;print(len(json.load(open("/tmp/vk.json"))["kullanicilar"]))' 2>&1 | tail -1)"
echo "NOT: kopya klasörü HEAD $(docker exec aesun-api sh -c 'cd /veri/depo 2>/dev/null && git log -1 --format="%h %ci %s"' 2>&1 | head -1) $(docker exec aesun-api sh -c 'ls -d /veri/*/ 2>/dev/null' | tr '\n' ' ')"
echo "NOT: eşitleme durumu $(curl -s --max-time 15 https://api.aksarayenerji.net/v1/saglik | cut -c1-300)"
echo "NOT: api log $(docker logs --tail 8 aesun-api 2>&1 | grep -iv 'GET /v1' | tail -5 | cut -c1-200 | tr '\n' ' ')"
rm -f /tmp/vk.json
