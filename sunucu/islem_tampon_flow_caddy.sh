#!/bin/bash
# flow-tampon Caddy düzeltmesi: şifre kontrolü her yoldan önce çalışsın (route içinde sıra sabit). Başka siteye dokunmaz.
set -uo pipefail
EK=/opt/cutkoda/caddy-ek/tampon_flow.caddy
[ -f $EK ] || { echo "NOT: HATA $EK yok"; exit 1; }
ESKI=$(cat $EK)
AD=$(grep -m1 -oE '^[a-z0-9.-]+\.sslip\.io' $EK)
HASH=$(grep -m1 -oE 'omer [^ ]+' $EK | cut -d' ' -f2)
# Kasada flow_panel_sifre varsa onu kullan (unutulan şifre yenilenir); yoksa mevcut şifre kalır
SIF=$(/opt/aesun/kasa_coz.sh flow_panel_sifre 2>/dev/null || true)
if [ ${#SIF} -ge 10 ]; then HASH=$(docker exec ck-caddy caddy hash-password --plaintext "$SIF"); echo "NOT: şifre kaynağı: flow_panel_sifre (yeni)"; else echo "NOT: kasada flow_panel_sifre yok/kısa, mevcut şifre korunuyor"; fi
unset SIF
[ -n "$AD" ] && [ -n "$HASH" ] || { echo "NOT: HATA ek dosya okunamadı"; exit 1; }
cat > $EK <<C
# Google Flow giriş ekranı (flow-tampon, noVNC) — tampon bölge
$AD {
	header {
		Strict-Transport-Security "max-age=31536000"
		X-Robots-Tag "noindex, nofollow"
		Referrer-Policy no-referrer
		-Server
	}
	route {
		basic_auth {
			omer $HASH
		}
		redir / /vnc.html?autoconnect=true&resize=remote&reconnect=true 302
		reverse_proxy flow-tampon:6080
	}
}
C
unset HASH
if docker exec ck-caddy caddy validate --config /etc/caddy/Caddyfile --adapter caddyfile >/tmp/fc.txt 2>&1 && docker exec ck-caddy caddy reload --config /etc/caddy/Caddyfile --adapter caddyfile >>/tmp/fc.txt 2>&1; then
  echo "NOT: Caddy yenilendi"
else
  echo "NOT: Caddy HATA, geri alındı: $(grep -i error /tmp/fc.txt | tail -1 | cut -c1-250)"
  echo "$ESKI" > $EK; docker exec ck-caddy caddy reload --config /etc/caddy/Caddyfile --adapter caddyfile >/dev/null 2>&1; exit 1
fi
sleep 3
U=https://$AD
for y in / /vnc.html /websockify /app/ui.js; do echo "NOT: şifresiz $y → $(curl -s -o /dev/null -w '%{http_code}' --max-time 15 $U$y) (401 beklenir)"; done
echo "NOT: kapsayıcı $(docker ps --filter name=flow-tampon --format '{{.Status}}') · diğer siteler: cutkoda $(curl -s -o /dev/null -w '%{http_code}' --max-time 10 https://cutkoda.com/) · portal $(curl -s -o /dev/null -w '%{http_code}' --max-time 10 https://portal.aksarayenerji.net/)"
