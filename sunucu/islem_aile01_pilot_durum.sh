#!/bin/bash
# Salt okunur: pilot öncelikli satırların durumu ve Gemini sırası.
V=$(docker volume inspect aesun_aesun_veri -f '{{.Mountpoint}}' 2>/dev/null)/ses
for f in $V/durum/pilot_aile01_*.json; do echo "NOT: $(basename $f .json): $(python3 -c "import json,sys;d=json.load(open(sys.argv[1]));print(d.get('durum'),d.get('motor',''),d.get('hata','')[:80])" $f)"; done
echo "NOT: gemini işleniyor/sırada: $(grep -l gm_ $V/kuyruk/*.json $V/isleniyor/*.json 2>/dev/null | wc -l)"
pgrep -af diger_motor | head -2 | sed 's/^/NOT: süreç /'
tail -3 /var/log/aesun-ses.log | sed 's/^/NOT: log /'
