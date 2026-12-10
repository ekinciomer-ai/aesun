#!/bin/bash
# flowstudio-tampon teşhis (salt okuma): durum, son günlük satırları (e-posta gizlenir), başlangıç betiği var mı.
set -uo pipefail
echo "NOT: durum $(docker ps -a --filter name=flowstudio-tampon --format '{{.Status}}') · çıkış $(docker inspect flowstudio-tampon -f '{{.State.ExitCode}} {{.State.Error}}' 2>&1)"
docker logs --tail 25 flowstudio-tampon 2>&1 | sed -E 's/[[:alnum:]._%+-]+@[[:alnum:].-]+/<e-posta>/g' | cut -c1-200 | sed 's/^/NOT: günlük: /'
IMAJ=$(docker inspect flowstudio-tampon -f '{{.Config.Image}}')
echo "NOT: imaj $IMAJ · entrypoint $(docker inspect $IMAJ -f '{{json .Config.Entrypoint}} {{json .Config.Cmd}}')"
docker run --rm --entrypoint sh $IMAJ -c 'ls -la /usr/local/bin/ /usr/bin/tini 2>&1 | tail -8; head -3 /usr/local/bin/flow-container-start 2>&1; ls /app/dist | head -5' 2>&1 | sed 's/^/NOT: imaj içi: /'
echo "NOT: docker buildx: $(docker buildx version 2>&1 | head -1)"
