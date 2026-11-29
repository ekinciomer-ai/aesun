#!/bin/bash
# Ömer onayı (29.11.2026 21:07): disk dolunca aesun-isler içindeki /veri/epias-ptf yarım kaldı → işler duruyor.
# Bozuk klasör SİLİNMEZ, yanına taşınır (.bozuk_20261129); kapsayıcı yeniden başlatılınca kendisi temiz klonlar.
set -u
C=aesun-isler
if docker exec $C test -d /veri/epias-ptf/.git; then echo "NOT: klon zaten sağlam, dokunulmadı"; else
  echo "NOT: bozuk klasör boyutu: $(docker exec $C du -sh /veri/epias-ptf 2>/dev/null | cut -f1)"
  docker exec $C sh -c 'test -e /veri/epias-ptf.bozuk_20261129 && mv /veri/epias-ptf.bozuk_20261129 /veri/epias-ptf.bozuk_20261129_$(date +%s); mv /veri/epias-ptf /veri/epias-ptf.bozuk_20261129' && echo "NOT: bozuk klasör kenara alındı"
  docker restart $C >/dev/null && echo "NOT: aesun-isler yeniden başlatıldı"
fi
for i in $(seq 1 30); do docker exec $C test -d /veri/epias-ptf/.git 2>/dev/null && break; sleep 6; done
echo "NOT: klon: $(docker exec $C sh -c 'test -d /veri/epias-ptf/.git && git -C /veri/epias-ptf log -1 --format=%cr || echo YOK' 2>&1 | head -1)"
exit 0
