#!/bin/bash
# AE Göz · Görüntü İşleme (tampon bölge): kurar/günceller, sağlık kontrolü yapar, örneklerle dener.
# Kapsayıcı: goz-servis (4 çekirdek, 5 GB bellek sınırı), veri /opt/tampon/goz/veri. Portal Tek Giriş korumalı.
# Güncellemede yeni sürüm sağlık kontrolünü geçmezse eski kapsayıcı geri açılır.
set -uo pipefail
KAYNAK="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/goz"
D=/opt/tampon/goz
EK=/opt/cutkoda/caddy-ek/goz.caddy
mkdir -p $D/kod $D/veri $D/ornek /opt/tampon/disari
chown -R 1600:1600 $D/veri

BOS=$(df --output=avail -BG / | tail -1 | tr -dc 0-9)
# ilk kurulum ~6 GB ister; güncellemede ağır katmanlar önbellekte olduğu için yalnız kod katmanı eklenir
GEREK=12; docker images --format '{{.Repository}}' | grep -qx goz-servis && GEREK=4
[ "${BOS:-0}" -ge $GEREK ] || { echo "NOT: HATA diskte yer az (${BOS} GB boş, gereken $GEREK), kurulum yapılmadı"; exit 1; }

cp "$KAYNAK"/{Dockerfile,indir.py,sozluk.py,motor.py,app.py,arayuz.html,canli.html,deneme.py} $D/kod/
SURUM=$(cat $D/kod/* | sha256sum | cut -c1-12)
IMAJ=goz-servis:$SURUM

# 1) imaj (ağırlıklar ilk seferde indirilir; sonraki güncellemelerde katmanlar önbellekten gelir)
if ! docker image inspect $IMAJ >/dev/null 2>&1; then
  echo "NOT: imaj kuruluyor (ilk seferde 15-25 dk)"
  t0=$(date +%s)
  if timeout 3600 docker build -t $IMAJ $D/kod >$D/kurulum.log 2>&1; then
    echo "NOT: imaj hazır ($(( $(date +%s)-t0 )) sn, $(docker image inspect $IMAJ --format '{{.Size}}' | awk '{printf "%.1f GB", $1/1e9}'))"
    grep -E "^#[0-9]+ [0-9.]+ (model |  [0-9]+ MB|kutuphaneler)" $D/kurulum.log | sed 's/^#[0-9]* [0-9.]* /NOT: /' | head -12
  else
    echo "NOT: HATA imaj kurulamadı"; grep -v '^\s*$' $D/kurulum.log | tail -15 | cut -c1-220 | sed 's/^/NOT: /'; exit 1
  fi
fi

# 2) kapsayıcı (eskisi yedekte bekler)
IP=$(curl -s4 --max-time 5 https://api.ipify.org || hostname -I | awk '{print $1}')
AG=$(docker inspect ck-caddy -f '{{range $k,$v := .NetworkSettings.Networks}}{{$k}} {{end}}' | tr ' ' '\n' | grep -m1 'ck-dis')
ESKI=""
if docker ps -a --format '{{.Names}}' | grep -qx goz-servis; then
  docker rm -f goz-servis-eski >/dev/null 2>&1 || true
  docker stop goz-servis >/dev/null 2>&1; docker rename goz-servis goz-servis-eski && ESKI=1
fi
docker run -d --name goz-servis --restart unless-stopped --network "$AG" \
  --cpus 4 -m 5g --memory-swap 6g --pids-limit 512 --security-opt no-new-privileges --cap-drop ALL \
  -e GOZ_CEKIRDEK=4 -v $D/veri:/veri \
  --add-host "api.aksarayenerji.net:$IP" --add-host "portal.aksarayenerji.net:$IP" \
  --log-opt max-size=5m --log-opt max-file=2 $IMAJ >/dev/null || echo "NOT: HATA goz-servis başlatılamadı"

SAGLIK=""
for i in $(seq 1 40); do
  SAGLIK=$(docker exec ck-caddy wget -qO- http://goz-servis:8300/saglik 2>/dev/null || true)
  echo "$SAGLIK" | grep -q '"tamam":true' && break
  sleep 3
done
if ! echo "$SAGLIK" | grep -q '"tamam":true'; then
  echo "NOT: HATA yeni sürüm sağlık kontrolünü geçemedi"; docker logs --tail 15 goz-servis 2>&1 | cut -c1-200 | sed 's/^/NOT: /'
  docker rm -f goz-servis >/dev/null 2>&1
  if [ -n "$ESKI" ]; then docker rename goz-servis-eski goz-servis && docker start goz-servis >/dev/null && echo "NOT: eski sürüme geri dönüldü"; fi
  exit 1
fi
[ -n "$ESKI" ] && docker rm -f goz-servis-eski >/dev/null 2>&1
echo "NOT: goz-servis çalışıyor: $SAGLIK"
for i in $(docker images goz-servis --format '{{.Repository}}:{{.Tag}}'); do [ "$i" = "$IMAJ" ] || docker rmi "$i" >/dev/null 2>&1; done

# 3) Caddy: goz.<ip>.sslip.io -> goz-servis:8300
AD="goz.$(echo "$IP" | tr . -).sslip.io"
YEDEK=""; [ -f "$EK" ] && YEDEK=$(cat "$EK")
cat > "$EK" <<C
# AE Göz · Görüntü İşleme (Portal SSO korumalı)
$AD {
	encode zstd gzip
	request_body {
		max_size 750MB
	}
	header {
		Strict-Transport-Security "max-age=31536000"
		X-Robots-Tag "noindex, nofollow"
		-Server
	}
	reverse_proxy goz-servis:8300 {
		transport http {
			read_timeout 15m
			write_timeout 15m
		}
	}
}
C
if docker exec ck-caddy caddy validate --config /etc/caddy/Caddyfile --adapter caddyfile >/tmp/goz_caddy.txt 2>&1 \
   && docker exec ck-caddy caddy reload --config /etc/caddy/Caddyfile --adapter caddyfile >>/tmp/goz_caddy.txt 2>&1; then
  echo "NOT: yayında: https://$AD/"
else
  echo "NOT: HATA Caddy: $(grep -i error /tmp/goz_caddy.txt | tail -1 | cut -c1-250)"
  if [ -n "$YEDEK" ]; then printf '%s\n' "$YEDEK" > "$EK"; else rm -f "$EK"; fi
  docker exec ck-caddy caddy reload --config /etc/caddy/Caddyfile --adapter caddyfile >/dev/null 2>&1 || true
  exit 1
fi
for i in $(seq 1 15); do
  K=$(curl -s -o /dev/null -w '%{http_code}' --max-time 8 "https://$AD/saglik" || true); [ "$K" = 200 ] && break; sleep 4
done
echo "NOT: canlı dosyaları: $(docker exec goz-servis ls -la /app/canli_lib | awk 'NR>3{printf "%s %.1fMB; ", $9, $5/1e6}')"
echo "NOT: dış kontrol: canli=$(curl -s -o /dev/null -w '%{http_code}' --max-time 8 "https://$AD/canli") (302 beklenir) · saglik=$K · kok=$(curl -s -o /dev/null -w '%{http_code}' --max-time 8 "https://$AD/") (302 beklenir) · api=$(curl -s -o /dev/null -w '%{http_code}' --max-time 8 "https://$AD/api/isler") (401 beklenir)"

# 4) örneklerle deneme: yalnız ilk kurulumda (sonraki denemeler: islem_goz_tani)
if [ -d $D/veri/deneme_cikti ]; then echo "NOT: bellek $(docker stats --no-stream --format '{{.MemUsage}}' goz-servis)"; exit 0; fi
 (açık lisanslı örnekler; sonuç küçük resimleri iş çıktısı olarak geri gelir)
UA="AE-Goz-deneme/1.0 (tampon test)"
cd $D/ornek
[ -s bus.jpg ] || curl -sfL -A "$UA" -o bus.jpg https://ultralytics.com/images/bus.jpg || true
if [ ! -s arac.mp4 ]; then
  curl -sfL -A "$UA" -o arac_tam.mp4 https://media.roboflow.com/supervision/video-examples/vehicles.mp4 \
    && docker run --rm -v $D/ornek:/o --entrypoint ffmpeg $IMAJ -loglevel error -y -i /o/arac_tam.mp4 -t 20 -an -c:v libx264 -preset veryfast /o/arac.mp4 \
    && rm -f arac_tam.mp4 || true
fi
python3 - <<'PY'
import json, os, urllib.parse, urllib.request
ARA = {"domates.jpg": "tomato plant fruits greenhouse", "tavuk.jpg": "chickens flock farm",
       "erik.jpg": "plum tree fruits", "bulut.jpg": "cumulus clouds blue sky", "bitki.jpg": "tomato plant pot"}
UA = {"User-Agent": "AE-Goz-deneme/1.0 (tampon test)"}
for ad, q in ARA.items():
    if os.path.exists(ad) and os.path.getsize(ad) > 0:
        continue
    try:
        u = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({
            "action": "query", "generator": "search", "gsrsearch": f"filetype:bitmap {q}", "gsrnamespace": 6,
            "gsrlimit": 1, "prop": "imageinfo", "iiprop": "url|extmetadata", "iiurlwidth": 1600, "format": "json"})
        v = json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=20))
        s = next(iter(v["query"]["pages"].values()))
        ii = s["imageinfo"][0]
        with urllib.request.urlopen(urllib.request.Request(ii["thumburl"], headers=UA), timeout=30) as y, open(ad, "wb") as f:
            f.write(y.read())
        lic = ii.get("extmetadata", {}).get("LicenseShortName", {}).get("value", "?")
        print(f"NOT: örnek {ad}: {s['title'][:70]} ({lic})")
    except Exception as e:
        print(f"NOT: örnek {ad} indirilemedi: {e}")
PY
chmod 644 $D/ornek/* 2>/dev/null
rm -rf $D/veri/deneme_cikti
docker cp $D/ornek goz-servis:/tmp/ornek >/dev/null 2>&1 && docker exec goz-servis python /app/deneme.py /tmp/ornek /veri/deneme_cikti 2>&1 | grep -E '^NOT:|Error|error' | tail -20
if [ -d $D/veri/deneme_cikti ]; then
  tar czf /opt/tampon/disari/goz_deneme.tgz --exclude='*.mp4' -C $D/veri deneme_cikti 2>/dev/null
  echo "NOT: deneme çıktısı paketlendi ($(du -sh /opt/tampon/disari/goz_deneme.tgz | cut -f1))"
fi
echo "NOT: bellek $(docker stats --no-stream --format '{{.MemUsage}} {{.CPUPerc}}' goz-servis)"
