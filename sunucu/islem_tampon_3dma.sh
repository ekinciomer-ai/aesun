#!/bin/bash
# Tampon bölge: 3D Model Anything (wesbos/3d-model-anything, kod+skill MIT; örnek ofis verisi ayrı şartlı, yalnız görüntüleme).
# Ömer onayı (9 Ara 2026). Sabit sürüm 31b2dc9. Yalnız /opt/tampon/3dma'ya yazar.
# Derleme kapsayıcı içinde ağsız değil ama sır görmez; kurulum betikleri (npm postinstall) kapalı.
# Yayın: 3dmodel.<ip>.sslip.io (salt GET, noindex), ck-caddy'ye yalnız kendi ek dosyası eklenir; hata olursa geri alınır.
set -uo pipefail
SHA=31b2dc9da3fb541e501f2f0936e55b32afb70ee8
T=/opt/tampon/3dma; K=$T/kod; S=$T/site
BOS=$(df -BG --output=avail / | tail -1 | tr -dc 0-9)
echo "NOT: disk boş ${BOS} GB"
[ "${BOS:-0}" -lt 4 ] && { echo "NOT: HATA disk 4 GB'tan az, kurulum yapılmadı"; exit 1; }
mkdir -p $T

# 1) Kaynak (sabit sürüm)
rm -rf $K.yeni && git clone -q https://github.com/wesbos/3d-model-anything $K.yeni && git -C $K.yeni checkout -q $SHA \
  || { echo "NOT: HATA depo indirilemedi"; rm -rf $K.yeni; exit 1; }
rm -rf $K && mv $K.yeni $K
echo "NOT: kaynak $(git -C $K log -1 --format='%h %ci') · $(du -sh $K | cut -f1)"
echo "NOT: lisans: $(head -1 $K/LICENSE)"

# 2) Güvenlik taraması: gizli komut / veri sızdırma kalıpları
R=$(grep -rnE "curl |wget |sendBeacon|navigator\.sendBeacon|eval\(|new Function|child_process|ignore (all|previous) instructions|api[_-]?key" \
    $K --include=*.ts --include=*.js --include=*.mjs --include=*.py --include=*.sh --include=*.md 2>/dev/null | grep -v node_modules | wc -l)
echo "NOT: şüpheli kalıp sayısı $R"
grep -rnE "curl |wget |eval\(|new Function|child_process|ignore (all|previous)" $K --include=*.ts --include=*.js --include=*.mjs --include=*.py --include=*.sh --include=*.md 2>/dev/null \
  | grep -v node_modules | head -8 | cut -c1-200 | sed "s#$K/##; s/^/NOT: kalıp: /"

# 3) Derleme (node 22, postinstall betikleri kapalı, 2 GB / 2 çekirdek sınırı)
docker run --rm -m 2g --cpus 2 -v $K:/k -w /k node:22-alpine sh -c \
  "npm ci --ignore-scripts --no-audit --no-fund >/tmp/n.log 2>&1 || { tail -5 /tmp/n.log; exit 1; }; npm audit --omit=dev 2>/dev/null | tail -3; npm run build >/tmp/b.log 2>&1 || { tail -15 /tmp/b.log; exit 1; }" \
  > $T/derleme.txt 2>&1
KOD=$?
sed 's/^/NOT: derleme: /' $T/derleme.txt | tail -12
[ $KOD -ne 0 ] && { echo "NOT: HATA derleme başarısız"; exit 1; }
[ -f $K/apps/room-viewer/dist/index.html ] || { echo "NOT: HATA dist yok"; exit 1; }
rm -rf $S.yeni && cp -a $K/apps/room-viewer/dist $S.yeni && rm -rf $S.eski && { [ -d $S ] && mv $S $S.eski; true; } && mv $S.yeni $S
# Hız (9 Ara): dokular telefonda gereksiz büyük → en uzun kenar 1024 px, JPG kalite 80. Dosya adları değişmez.
ONCE_MB=$(du -sm $S | cut -f1)
docker run --rm -m 1g --cpus 2 -v $S:/s python:3.12-slim sh -c "pip install -q Pillow >/dev/null 2>&1; python3 -I - <<'PY'
import os
from PIL import Image
n=0
for k,_,fs in os.walk('/s'):
  for f in fs:
    p=os.path.join(k,f); e=f.lower().rsplit('.',1)[-1]
    if e not in ('jpg','jpeg','png') or os.path.getsize(p)<120000: continue
    try:
      im=Image.open(p); im.load(); w,h=im.size; m=max(w,h)
      if m>1024: im=im.resize((round(w*1024/m),round(h*1024/m)),Image.LANCZOS)
      if e=='png': im.save(p,optimize=True)
      else: im.convert('RGB').save(p,quality=80,optimize=True,progressive=True)
      n+=1
    except Exception as x: print('atla',f,x)
print('kucultulen',n)
PY" 2>&1 | tail -2 | sed 's/^/NOT: doku: /'
chmod -R a+rX $T
echo "NOT: site ${ONCE_MB} MB → $(du -sm $S | cut -f1) MB, $(find $S -type f | wc -l) dosya"

# 4) Skill testi (Python + Pillow, ayrı kapsayıcı)
docker run --rm -m 1g --cpus 1 -v $K:/k -w /k python:3.12-slim sh -c \
  "pip install -q Pillow >/dev/null 2>&1; python3 .agents/skills/scan-to-threejs/scripts/test_house_import.py 2>&1 | tail -4" \
  | sed 's/^/NOT: skill testi: /'

# 5) Yayın kapsayıcısı (nginx, salt okunur)
IP=$(curl -s4 --max-time 5 https://api.ipify.org || hostname -I | awk '{print $1}')
AD="3dmodel.$(echo $IP | tr . -).sslip.io"
EK=/opt/cutkoda/caddy-ek/tampon_3dma.caddy
AG=$(docker inspect ck-caddy -f '{{range $k,$v := .NetworkSettings.Networks}}{{$k}} {{end}}' | tr ' ' '\n' | grep -m1 'ck-dis')
docker rm -f tampon-3dma-web >/dev/null 2>&1
docker run -d --name tampon-3dma-web --restart unless-stopped --network "$AG" -m 96m --cpus 0.5 --read-only \
  --tmpfs /var/cache/nginx --tmpfs /var/run --tmpfs /tmp \
  -v $S:/usr/share/nginx/html:ro --log-opt max-size=5m --log-opt max-file=2 nginx:1.27-alpine >/dev/null \
  || { echo "NOT: HATA kapsayıcı başlatılamadı"; exit 1; }
sleep 3
ESKI=""; [ -f $EK ] && ESKI=$(cat $EK)
cat > $EK <<C
# Tampon bölge · 3D Model Anything görüntüleyici (tampon-3dma-web)
$AD {
	encode zstd gzip
	header {
		Strict-Transport-Security "max-age=31536000"
		X-Robots-Tag "noindex, nofollow"
		X-Content-Type-Options nosniff
		Referrer-Policy no-referrer
		Permissions-Policy "camera=(), microphone=(), geolocation=()"
		-Server
	}
	@kalici path /assets/*
	header @kalici Cache-Control "public, max-age=31536000, immutable"
	@doku path *.jpg *.jpeg *.png *.webp *.glb *.ktx2 *.bin
	header @doku Cache-Control "public, max-age=2592000"
	@yaz not method GET HEAD
	respond @yaz 405
	reverse_proxy tampon-3dma-web:80
}
C
if docker exec ck-caddy caddy validate --config /etc/caddy/Caddyfile --adapter caddyfile >/tmp/3d.txt 2>&1 && docker exec ck-caddy caddy reload --config /etc/caddy/Caddyfile --adapter caddyfile >>/tmp/3d.txt 2>&1; then
  echo "NOT: Caddy yenilendi"
else
  echo "NOT: Caddy HATA, geri alındı: $(grep -i error /tmp/3d.txt | tail -1 | cut -c1-250)"
  if [ -n "$ESKI" ]; then echo "$ESKI" > $EK; else rm -f $EK; fi
  docker exec ck-caddy caddy reload --config /etc/caddy/Caddyfile --adapter caddyfile >/dev/null 2>&1; exit 1
fi
U=https://$AD
for i in $(seq 1 18); do curl -s -o /dev/null --max-time 8 $U/ && break; sleep 10; done
echo "NOT: adres $U"
echo "NOT: site: $(curl -s -o /tmp/k.html -w '%{http_code}' --max-time 15 $U/ || echo SERTIFIKA_YOK) $(grep -o '<title>[^<]*' /tmp/k.html 2>/dev/null | cut -c8-) · play $(curl -s -o /dev/null -w '%{http_code}' --max-time 15 "$U/play.html") · POST $(curl -s -o /dev/null -w '%{http_code}' -X POST --max-time 10 $U/)"
echo "NOT: diğer siteler: cutkoda $(curl -s -o /dev/null -w '%{http_code}' --max-time 10 https://cutkoda.com/) · api $(curl -s -o /dev/null -w '%{http_code}' --max-time 10 https://api.aksarayenerji.net/v1/saglik) · portal $(curl -s -o /dev/null -w '%{http_code}' --max-time 10 https://portal.aksarayenerji.net/) · gursesyapi $(curl -s -o /dev/null -w '%{http_code}' --max-time 10 https://gursesyapi.$(echo $IP | tr . -).sslip.io/)"
echo "NOT: tampon klasörü $(du -sh $T | cut -f1) · disk boş $(df -BG --output=avail / | tail -1 | tr -dc 0-9) GB"
