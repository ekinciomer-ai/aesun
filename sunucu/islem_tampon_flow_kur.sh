#!/bin/bash
# Tampon bölge: Google Flow otomasyonu (gabrielgargiulodev/google-flow-mcp, MIT, sabit sürüm).
# Ayrı kapsayıcı flow-tampon: sanal ekran (Xvfb) + Google Chrome + noVNC (telefondan bir kez giriş için) + flow-mcp kodu.
# Başka uygulamaya dokunmaz; ck-caddy'ye yalnız kendi ek dosyası (tampon_flow.caddy) eklenir, hata olursa geri alınır.
# Giriş sayfası şifre korumalı (kasa: flow_panel_sifre; yoksa aleph_panel_sifre). Şifre yoksa site açılmaz.
# Chrome profili (Google oturumu) kalıcı: /opt/tampon/flow/profil. Hiçbir sır okunmaz/yazdırılmaz.
set -uo pipefail
SURUM=aae58a79aecd640a00f853e454e16e101bb7a756
D=/opt/tampon/flow; EK=/opt/cutkoda/caddy-ek/tampon_flow.caddy; IMAJ=flow-tampon:${SURUM:0:7}

BOS_GB=$(df -BG / | tail -1 | awk '{gsub("G","",$4); print $4}')
[ "${BOS_GB:-0}" -lt 6 ] && { echo "NOT: HATA disk boş alanı 6 GB altında"; exit 1; }
mkdir -p $D/profil $D/cikti $D/ayar

# 1) Kod (sabit sürüm) + güvenlik ön taraması
rm -rf $D/kod.yeni && git clone -q https://github.com/gabrielgargiulodev/google-flow-mcp $D/kod.yeni && git -C $D/kod.yeni checkout -q $SURUM \
  || { echo "NOT: HATA kod indirilemedi"; rm -rf $D/kod.yeni; exit 1; }
rm -rf $D/kod && mv $D/kod.yeni $D/kod
# Uyum yaması: Flow artık flow.google.com'da; göreli proje bağlantısı sayfanın kendi adresine göre açılsın
sed -i "s#'https://labs.google' + href#location.origin + href#" $D/kod/src/navigation/project-navigator.js
echo "NOT: sürüm $(git -C $D/kod log -1 --format='%h %cs') · lisans $(head -1 $D/kod/LICENSE)"
say() { grep -rIl --exclude-dir=.git -E "$1" $D/kod 2>/dev/null | wc -l; }
echo "NOT: tarama: curl|sh=$(say 'curl[^|]*\|[[:space:]]*(ba)?sh') eval=$(say '[^a-z_]eval\(') ssh=$(say '\.ssh/') çerez-dosyası=$(say 'Login Data') dış-adres=$(grep -rIohE --exclude-dir=.git 'https?://[a-z0-9.-]+' $D/kod/src | sort -u | tr '\n' ' ')"

# 2) Ayar (sunucuya göre)
cat > $D/ayar/flow.config.json <<'J'
{
  "flowUrl": "https://flow.google.com/?hl=en",
  "expectedAccount": "",
  "chromeUserDataDir": "/veri/profil",
  "chromePath": "/usr/bin/google-chrome",
  "cdpPort": 9222,
  "headless": false,
  "videoGenerationTimeoutMs": 600000,
  "imageModels": { "Nano Banana 3": "nano-banana-3", "Nano Banana Pro": "nano-banana-pro", "Nano Banana 2": "nano-banana-2", "Imagen 4": "imagen-4" },
  "videoModels": { "Omni Flash": "omni-flash", "Veo 3.1 - Lite": "veo-3.1-lite", "Veo 3.1 - Fast": "veo-3.1-fast", "Veo 3.1 - Quality": "veo-3.1-quality" },
  "ratios": ["16:9", "4:3", "1:1", "3:4", "9:16"],
  "videoRatios": ["9:16", "16:9"],
  "durations": ["4s", "6s", "8s", "10s"],
  "outputDir": "/veri/cikti"
}
J

# 3) Başlatıcı: sanal ekran, VNC (yalnız içeride), noVNC (6080), Chrome (kapanırsa yeniden açılır)
cat > $D/baslat.sh <<'B'
#!/bin/bash
export DISPLAY=:99 HOME=/home/flow
rm -f /veri/profil/Singleton* 2>/dev/null
Xvfb :99 -screen 0 1440x900x24 -nolisten tcp >/dev/null 2>&1 &
sleep 1
fluxbox >/dev/null 2>&1 &
x11vnc -display :99 -localhost -nopw -forever -shared -quiet -rfbport 5900 >/dev/null 2>&1 &
websockify --web /usr/share/novnc 0.0.0.0:6080 127.0.0.1:5900 >/dev/null 2>&1 &
while true; do
  google-chrome --no-sandbox --remote-debugging-port=9222 --remote-debugging-address=127.0.0.1 \
    --user-data-dir=/veri/profil --no-first-run --no-default-browser-check --password-store=basic \
    --disable-blink-features=AutomationControlled --disable-dev-shm-usage --start-maximized --lang=tr \
    https://flow.google.com/?hl=en >/dev/null 2>&1
  rm -f /veri/profil/Singleton* 2>/dev/null; sleep 3
done
B
chmod +x $D/baslat.sh

cat > $D/Dockerfile <<'F'
FROM node:22-bookworm-slim
RUN apt-get update && apt-get install -y --no-install-recommends wget ca-certificates gnupg \
    xvfb x11vnc fluxbox novnc websockify fonts-dejavu fonts-noto-color-emoji fonts-liberation \
 && wget -q -O /tmp/chrome.deb https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb \
 && apt-get install -y --no-install-recommends /tmp/chrome.deb && rm -f /tmp/chrome.deb \
 && rm -rf /var/lib/apt/lists/*
RUN useradd -m -u 1500 flow
COPY kod /app
COPY ayar/flow.config.json /app/config/flow.config.json
RUN cd /app && npm ci --omit=dev --ignore-scripts --no-audit --no-fund && chown -R 1500:1500 /app
COPY baslat.sh /baslat.sh
USER flow
WORKDIR /app
CMD ["/baslat.sh"]
F
docker build -q -t $IMAJ $D >/tmp/fb.txt 2>&1 || { tail -5 /tmp/fb.txt | sed 's/^/NOT: /'; echo "NOT: HATA imaj kurulamadı"; exit 1; }
echo "NOT: imaj hazır $(docker image inspect $IMAJ --format '{{.Size}}' | awk '{printf "%.1f GB", $1/1e9}') · chrome $(docker run --rm --entrypoint google-chrome $IMAJ --version 2>/dev/null)"

# 4) Kapsayıcı (profil korunur; eski kapsayıcı yalnız yenisi için kaldırılır)
chown -R 1500:1500 $D/profil $D/cikti
AG=$(docker inspect ck-caddy -f '{{range $k,$v := .NetworkSettings.Networks}}{{$k}} {{end}}' | tr ' ' '\n' | grep -m1 'ck-dis')
docker rm -f flow-tampon >/dev/null 2>&1
docker run -d --name flow-tampon --restart unless-stopped --network "$AG" -m 2500m --cpus 2 --shm-size 1g --pids-limit 1024 \
  --security-opt no-new-privileges --cap-drop ALL \
  -v $D/profil:/veri/profil -v $D/cikti:/veri/cikti --log-opt max-size=5m --log-opt max-file=2 \
  $IMAJ >/dev/null || { echo "NOT: HATA kapsayıcı başlamadı"; exit 1; }
sleep 12
echo "NOT: kapsayıcı $(docker ps --filter name=flow-tampon --format '{{.Status}}')"
echo "NOT: chrome sekmesi: $(docker exec flow-tampon node -e "fetch('http://127.0.0.1:9222/json').then(r=>r.json()).then(j=>console.log(j.filter(x=>x.type=='page').map(x=>x.url.slice(0,80)+' | '+x.title.slice(0,40)).join(' ; '))).catch(e=>console.log('yok',e.message))" 2>&1)"
echo "NOT: noVNC iç: $(docker exec ck-caddy wget -qO- http://flow-tampon:6080/vnc.html 2>/dev/null | grep -o '<title>[^<]*' | cut -c8-)"

# 5) Kasa: şifre isteği ekle (silmeden)
F=/var/lib/docker/volumes/aesun_aesun_veri/_data/kasa/istenen.json
python3 - "$F" <<'P'
import json, sys, os
p = sys.argv[1]; d = json.load(open(p)) if os.path.exists(p) else {}
d["flow_panel_sifre"] = "Google Flow giriş ekranı şifresi: kendiniz belirleyin (en az 10 karakter). Kullanıcı adı: omer. Girilmezse Aleph paneli şifresi kullanılır."
json.dump(d, open(p, "w"), ensure_ascii=False, indent=1)
P
chown 1001:1001 $F; chmod 600 $F
KAYNAK=flow_panel_sifre; SIF=$(/opt/aesun/kasa_coz.sh flow_panel_sifre 2>/dev/null || true)
if [ ${#SIF} -lt 10 ]; then KAYNAK=aleph_panel_sifre; SIF=$(/opt/aesun/kasa_coz.sh aleph_panel_sifre 2>/dev/null || true); fi
if [ ${#SIF} -lt 10 ]; then echo "NOT: KASA_BEKLIYOR şifre yok; giriş sitesi açılmadı"; exit 0; fi
echo "NOT: şifre kaynağı: $KAYNAK"

# 6) Site: flow.<ip>.sslip.io (şifreli, noindex)
IP=$(curl -s4 --max-time 5 https://api.ipify.org || hostname -I | awk '{print $1}')
AD="flow.$(echo $IP | tr . -).sslip.io"
HASH=$(docker exec ck-caddy caddy hash-password --plaintext "$SIF"); unset SIF
ESKI=""; [ -f $EK ] && ESKI=$(cat $EK)
cat > $EK <<C
# Google Flow giriş ekranı (flow-tampon, noVNC) — tampon bölge
$AD {
	basic_auth {
		omer $HASH
	}
	header {
		Strict-Transport-Security "max-age=31536000"
		X-Robots-Tag "noindex, nofollow"
		Referrer-Policy no-referrer
		-Server
	}
	redir / /vnc.html?autoconnect=true&resize=remote&reconnect=true 302
	reverse_proxy flow-tampon:6080
}
C
if docker exec ck-caddy caddy validate --config /etc/caddy/Caddyfile --adapter caddyfile >/tmp/fc.txt 2>&1 && docker exec ck-caddy caddy reload --config /etc/caddy/Caddyfile --adapter caddyfile >>/tmp/fc.txt 2>&1; then
  echo "NOT: Caddy yenilendi"
else
  echo "NOT: Caddy HATA, geri alındı: $(grep -i error /tmp/fc.txt | tail -1 | cut -c1-250)"
  if [ -n "$ESKI" ]; then echo "$ESKI" > $EK; else rm -f $EK; fi
  docker exec ck-caddy caddy reload --config /etc/caddy/Caddyfile --adapter caddyfile >/dev/null 2>&1; exit 1
fi
U=https://$AD
for i in $(seq 1 18); do curl -s -o /dev/null --max-time 8 $U/ && break; sleep 10; done
echo "NOT: site $U · şifresiz $(curl -s -o /dev/null -w '%{http_code}' --max-time 15 $U/) (401 beklenir)"
echo "NOT: diğer siteler: cutkoda $(curl -s -o /dev/null -w '%{http_code}' --max-time 10 https://cutkoda.com/) · portal $(curl -s -o /dev/null -w '%{http_code}' --max-time 10 https://portal.aksarayenerji.net/) · api $(curl -s -o /dev/null -w '%{http_code}' --max-time 10 https://api.aksarayenerji.net/v1/saglik)"
echo "NOT: flow tampon kurulumu tamam"
