#!/bin/bash
echo "NOT: kapsayıcılar: $(docker ps --filter name=aesun --format '{{.Names}} {{.Status}}' | tr '\n' ' ')"
echo "NOT: işler: $(docker exec aesun-isler cat /veri/durum.json 2>&1 | cut -c1-600)"
echo "NOT: api: $(curl -s --max-time 15 https://api.aksarayenerji.net/v1/saglik | cut -c1-300)"
echo "NOT: açık uç: veri.json $(curl -s -o /dev/null -w "%{http_code}" https://api.aksarayenerji.net/v1/acik/portal/veri.json) · canli_anahtar $(curl -s -o /dev/null -w "%{http_code}" https://api.aksarayenerji.net/v1/acik/n8n/canli_anahtar.json) · yasak $(curl -s -o /dev/null -w "%{http_code}" https://api.aksarayenerji.net/v1/acik/maden_maliyet.json) · canli.php $(curl -s --max-time 15 "https://portal.aksarayenerji.net/api/canli.php?s=9999999999" | grep -o '"durum":"[a-z]*"' | head -1)"
echo "NOT: başka aesun zamanlayıcı: $(crontab -l 2>/dev/null | grep -i aesun | cut -c1-120 | tr '\n' ' ') $(systemctl list-timers --all --no-legend 2>/dev/null | grep -i aesun | tr '\n' ' ') $(ls /opt/aesun | tr '\n' ' ')"
echo "NOT: monitoring: $(curl -s -o /dev/null -w "%{http_code}" https://portal.aksarayenerji.net/monitoring/)"
echo "NOT: bellek: $(free -m | awk '/Mem/{print "kullanılabilir "$7" MB / "$2" MB"}') · disk $(df -h / | tail -1 | awk '{print $5}')"
echo "NOT: ns1 depo yazımları (son 8): $(docker exec aesun-api tail -8 /veri/depo_yazim.log 2>/dev/null | awk -F'\t' '{print substr($1,12,8)" "$2" "$3}' | tr '\n' ';')"
echo "NOT: depo dosya: $(docker exec aesun-api find /veri/depo -name '*.json' | wc -l)"
echo "NOT: musteri durum (özet, isimsiz): $(docker exec aesun-musteri cat /musteri/durum.json 2>/dev/null | python3 -c 'import sys,json
try:
 d=json.load(sys.stdin); h=d.get("hesaplar",{}); print("hesap", len(h), "· sorunsuz", sum(1 for v in h.values() if v.get("tamam")), "· hatalı", sum(1 for v in h.values() if not v.get("tamam")), "· santral", d.get("santral"))
except Exception: print("okunamadı")')"
echo "NOT: musteri log: $(docker logs --tail 15 aesun-musteri 2>&1 | tr '\n' ' ')"
echo "NOT: musteri ps: $(docker exec aesun-musteri ps -eo pid,etimes,comm,args 2>/dev/null | tr '\n' ';')"
echo "NOT: musteri kok: $(docker exec aesun-musteri ls -lh /musteri 2>/dev/null | tr '\n' ';')"
echo "NOT: has45387414: $(docker exec aesun-musteri ls -1 /musteri/45387414 2>/dev/null | tr '\n' ' ')"
