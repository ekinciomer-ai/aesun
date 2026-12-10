#!/bin/bash
# Tampon bölge: Flow Studio (Pho3niX90/flow-mcp, ISC — MIT eşdeğeri izinli lisans, sabit sürüm), projenin kendi Dockerfile'ı.
# Eski flow-tampon DURDURULUR (silinmez; geri dönüş: docker stop flowstudio-tampon && docker start flow-tampon + caddy eski hedef).
# Google oturumu eski profilden kopyalanır (eski profil yerinde kalır). Giriş ekranı aynı adres: flow.<ip>.sslip.io (Caddy şifresi aynı).
# noVNC ikinci kez VNC şifresi sorar: aynı şifre (VNC yalnız ilk 8 karakteri kullanır). Hiçbir sır yazdırılmaz.
set -uo pipefail
SURUM=df7b8f4456c9ad9be15e941c8408e350fd20d43d
D=/opt/tampon/flowstudio; ESKI=/opt/tampon/flow; EK=/opt/cutkoda/caddy-ek/tampon_flow.caddy; IMAJ=flowstudio-tampon:${SURUM:0:7}
BOS_GB=$(df -BG / | tail -1 | awk '{gsub("G","",$4); print $4}')
[ "${BOS_GB:-0}" -lt 8 ] && { echo "NOT: HATA disk boş alanı 8 GB altında"; exit 1; }
mkdir -p $D/data/config $D/data/output

# 1) Kod + tarama
rm -rf $D/kod.yeni && git clone -q https://github.com/Pho3niX90/flow-mcp $D/kod.yeni && git -C $D/kod.yeni checkout -q $SURUM \
  || { echo "NOT: HATA kod indirilemedi"; rm -rf $D/kod.yeni; exit 1; }
rm -rf $D/kod && mv $D/kod.yeni $D/kod
echo "NOT: sürüm $(git -C $D/kod log -1 --format='%h %cs') · lisans $(head -1 $D/kod/LICENSE)"
say() { grep -rIl --exclude-dir=.git -E "$1" $D/kod/src 2>/dev/null | wc -l; }
echo "NOT: tarama: curl|sh=$(say 'curl[^|]*\|[[:space:]]*(ba)?sh') eval=$(say '[^a-zA-Z_.]eval\(') ssh=$(say '\.ssh/') dış-adres=$(grep -rIohE 'https?://[a-z0-9.-]+' $D/kod/src | sort -u | grep -v 127.0.0.1 | tr '\n' ' ')"

# 2) İmaj (projenin kendi Dockerfile'ı)
docker build -q -t $IMAJ $D/kod >/tmp/fsb.txt 2>&1 || { tail -6 /tmp/fsb.txt | sed 's/^/NOT: /'; echo "NOT: HATA imaj kurulamadı"; exit 1; }
echo "NOT: imaj hazır $(docker image inspect $IMAJ --format '{{.Size}}' | awk '{printf "%.1f GB", $1/1e9}')"
# Sunucunun eski Docker yapıcısı RUN <<heredoc çalıştırmıyor: başlangıç betiği ek katmanla konur
mkdir -p $D/ek && awk "/cat > \/usr\/local\/bin\/flow-container-start <<'EOF'/{f=1;next} /^EOF\$/{f=0} f" $D/kod/Dockerfile > $D/ek/flow-container-start && chmod 755 $D/ek/flow-container-start
printf 'FROM %s\nUSER root\nCOPY flow-container-start /usr/local/bin/flow-container-start\nRUN chmod 755 /usr/local/bin/flow-container-start\nUSER node\n' "$IMAJ" > $D/ek/Dockerfile
docker build -q -t ${IMAJ}-onar $D/ek >/dev/null 2>&1 && IMAJ=${IMAJ}-onar || { echo "NOT: HATA ek imaj kurulamadı"; exit 1; }
UIDN=$(docker run --rm --entrypoint id $IMAJ -u)

# 3) VNC şifresi (kasa) → yalnız okunur dosya
SIF=$(/opt/aesun/kasa_coz.sh flow_panel_sifre 2>/dev/null || true)
[ ${#SIF} -lt 8 ] && { echo "NOT: HATA kasada flow_panel_sifre yok"; exit 1; }
umask 077; printf '%s\n' "$SIF" > $D/vnc.pass; unset SIF; chown $UIDN $D/vnc.pass; chmod 400 $D/vnc.pass; umask 022

# 4) Eskiyi durdur, Google oturumunu kopyala (eski profil yerinde kalır)
docker stop flow-tampon >/dev/null 2>&1 && echo "NOT: eski flow-tampon durduruldu (silinmedi)"
docker update --restart no flow-tampon >/dev/null 2>&1
if [ ! -d $D/data/config/chrome-profile ] && [ -d $ESKI/profil ]; then
  cp -a $ESKI/profil $D/data/config/chrome-profile && rm -f $D/data/config/chrome-profile/Singleton* && echo "NOT: Google oturumu kopyalandı ($(du -sh $D/data/config/chrome-profile | cut -f1))"
fi
chown -R $UIDN:$UIDN $D/data

# 5) Kapsayıcı (CDP ve panel API'si yalnız içeride; dışarı yalnız noVNC 6080, Caddy üzerinden)
AG=$(docker inspect ck-caddy -f '{{range $k,$v := .NetworkSettings.Networks}}{{$k}} {{end}}' | tr ' ' '\n' | grep -m1 'ck-dis')
docker rm -f flowstudio-tampon >/dev/null 2>&1
docker run -d --name flowstudio-tampon --restart unless-stopped --network "$AG" -m 3g --cpus 2 --shm-size 1g --pids-limit 2048 \
  --security-opt no-new-privileges --cap-drop ALL \
  -v $D/data:/data -v $D/vnc.pass:/run/vnc.pass:ro -e FLOW_VNC_PASSWORD_FILE=/run/vnc.pass \
  --log-opt max-size=5m --log-opt max-file=2 $IMAJ >/dev/null || { echo "NOT: HATA kapsayıcı başlamadı; eski geri açılıyor"; docker start flow-tampon >/dev/null; exit 1; }
sleep 25
echo "NOT: kapsayıcı $(docker ps --filter name=flowstudio-tampon --format '{{.Status}}')"
echo "NOT: panel sağlık: $(docker exec flowstudio-tampon node -e "fetch('http://127.0.0.1:8787/api/health').then(r=>r.text()).then(t=>console.log(t.slice(0,200))).catch(e=>console.log('yok '+e.message))" 2>&1)"
echo "NOT: chrome sekmeleri: $(docker exec flowstudio-tampon node -e "
const fs=require('fs');let p=9333;try{p=JSON.parse(fs.readFileSync('/data/config/chrome.json','utf8')).port}catch{}
fetch('http://127.0.0.1:'+p+'/json').then(r=>r.json()).then(j=>console.log('port '+p+': '+j.filter(x=>x.type=='page').map(x=>x.url.slice(0,60)).join(' ; '))).catch(e=>console.log('yok '+e.message))" 2>&1)"

# 6) Caddy: aynı adres, yeni hedef (hata olursa geri)
ESKI_EK=$(cat $EK)
sed -i 's#reverse_proxy flow-tampon:6080#reverse_proxy flowstudio-tampon:6080#' $EK
if docker exec ck-caddy caddy validate --config /etc/caddy/Caddyfile --adapter caddyfile >/tmp/fsc.txt 2>&1 && docker exec ck-caddy caddy reload --config /etc/caddy/Caddyfile --adapter caddyfile >>/tmp/fsc.txt 2>&1; then
  echo "NOT: Caddy yeni hedefe yönlendi"
else
  echo "$ESKI_EK" > $EK; docker exec ck-caddy caddy reload --config /etc/caddy/Caddyfile --adapter caddyfile >/dev/null 2>&1; echo "NOT: Caddy HATA, geri alındı"
fi
AD=$(grep -m1 -oE '^[a-z0-9.-]+\.sslip\.io' $EK)
echo "NOT: şifresiz / → $(curl -s -o /dev/null -w '%{http_code}' --max-time 15 https://$AD/) (401 beklenir) · diğer siteler: cutkoda $(curl -s -o /dev/null -w '%{http_code}' --max-time 10 https://cutkoda.com/) · portal $(curl -s -o /dev/null -w '%{http_code}' --max-time 10 https://portal.aksarayenerji.net/)"
echo "NOT: flowstudio kurulumu tamam"
