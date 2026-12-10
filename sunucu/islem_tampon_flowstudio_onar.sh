#!/bin/bash
# flowstudio-tampon onarımı: sunucunun Docker'ı (eski yapıcı) Dockerfile içindeki RUN <<heredoc bloğunu çalıştırmadı,
# başlangıç betiği imajda yok. Betik Dockerfile'dan aynen çıkarılır, üst imaja COPY ile eklenir, kapsayıcı yeniden kurulur.
# Başarısız olursa eski flow-tampon + Caddy eski hedef geri açılır. Profil/veri korunur.
set -uo pipefail
D=/opt/tampon/flowstudio; EK=/opt/cutkoda/caddy-ek/tampon_flow.caddy
TABAN=$(docker image ls --format '{{.Repository}}:{{.Tag}}' | grep -m1 '^flowstudio-tampon:' | grep -v -- '-onar$')
[ -z "$TABAN" ] && { echo "NOT: HATA taban imaj yok"; exit 1; }
mkdir -p $D/ek
awk "/cat > \/usr\/local\/bin\/flow-container-start <<'EOF'/{f=1;next} /^EOF\$/{f=0} f" $D/kod/Dockerfile > $D/ek/flow-container-start
echo "NOT: başlangıç betiği $(wc -l < $D/ek/flow-container-start) satır · ilk satır $(head -1 $D/ek/flow-container-start)"
[ "$(head -1 $D/ek/flow-container-start)" = "#!/bin/sh" ] || { echo "NOT: HATA betik çıkarılamadı"; exit 1; }
chmod 755 $D/ek/flow-container-start
printf 'FROM %s\nUSER root\nCOPY flow-container-start /usr/local/bin/flow-container-start\nRUN chmod 755 /usr/local/bin/flow-container-start\nUSER node\n' "$TABAN" > $D/ek/Dockerfile
YENI="${TABAN}-onar"
docker build -q -t "$YENI" $D/ek >/tmp/fso.txt 2>&1 || { tail -4 /tmp/fso.txt | sed 's/^/NOT: /'; echo "NOT: HATA ek imaj kurulamadı"; exit 1; }
AG=$(docker inspect ck-caddy -f '{{range $k,$v := .NetworkSettings.Networks}}{{$k}} {{end}}' | tr ' ' '\n' | grep -m1 'ck-dis')
docker rm -f flowstudio-tampon >/dev/null 2>&1
docker run -d --name flowstudio-tampon --restart unless-stopped --network "$AG" -m 3g --cpus 2 --shm-size 1g --pids-limit 2048 \
  --security-opt no-new-privileges --cap-drop ALL \
  -v $D/data:/data -v $D/vnc.pass:/run/vnc.pass:ro -e FLOW_VNC_PASSWORD_FILE=/run/vnc.pass \
  --log-opt max-size=5m --log-opt max-file=2 "$YENI" >/dev/null
sleep 30
DURUM=$(docker ps --filter name=flowstudio-tampon --format '{{.Status}}')
echo "NOT: kapsayıcı $DURUM"
docker logs --tail 8 flowstudio-tampon 2>&1 | sed -E 's/[[:alnum:]._%+-]+@[[:alnum:].-]+/<e-posta>/g' | cut -c1-180 | sed 's/^/NOT: günlük: /'
if ! echo "$DURUM" | grep -q '^Up'; then
  echo "NOT: HATA hâlâ açılmıyor → eski kuruluma dönülüyor"
  docker update --restart unless-stopped flow-tampon >/dev/null 2>&1; docker start flow-tampon >/dev/null 2>&1
  sed -i 's#reverse_proxy flowstudio-tampon:6080#reverse_proxy flow-tampon:6080#' $EK
  docker exec ck-caddy caddy reload --config /etc/caddy/Caddyfile --adapter caddyfile >/dev/null 2>&1; docker stop flowstudio-tampon >/dev/null 2>&1
  echo "NOT: eski kurulum geri açıldı: $(docker ps --filter name=flow-tampon --format '{{.Status}}')"; exit 1
fi
echo "NOT: panel sağlık: $(docker exec flowstudio-tampon node -e "fetch('http://127.0.0.1:8787/api/health').then(r=>r.text()).then(t=>console.log(t.slice(0,200))).catch(e=>console.log('yok '+e.message))" 2>&1)"
echo "NOT: chrome sekmeleri: $(docker exec flowstudio-tampon node -e "
const fs=require('fs');let p=9333;try{p=JSON.parse(fs.readFileSync('/data/config/chrome.json','utf8')).port}catch{}
fetch('http://127.0.0.1:'+p+'/json').then(r=>r.json()).then(j=>console.log('port '+p+': '+j.filter(x=>x.type=='page').map(x=>x.url.slice(0,60)).join(' ; '))).catch(e=>console.log('yok '+e.message))" 2>&1)"
echo "NOT: noVNC iç: $(docker exec ck-caddy wget -qO- http://flowstudio-tampon:6080/vnc.html 2>/dev/null | grep -o '<title>[^<]*' | cut -c8-)"
