#!/bin/bash
# Ses Üretim Atölyesi kurulumu (29.11.2026; güncelleme: say + depo_al tetik kilidi + video analiz kuyruğu): sunucu betiği + dakikalık tetik zamanlayıcısı + tohum ses kütüphanesi + aesun-api (ses.py).
# Var olan kütüphane/işler korunur (tohum yalnız kütüphane yoksa yazılır). API güncellemesi islem_api_guncelle.sh ile (yedek + sağlık + geri alma).
set -uo pipefail
mkdir -p /opt/aesun/ses
install -m 700 sunucu/ses_atolyesi/sunucu_ses.sh /opt/aesun/ses/sunucu_ses.sh
V=$(docker volume inspect aesun_aesun_veri -f '{{.Mountpoint}}')/ses
mkdir -p $V/kuyruk $V/isleniyor $V/durum $V/cikti $V/referans
if [ ! -f $V/kutuphane.json ]; then
  cp sunucu/ses_atolyesi/tohum/kutuphane.json $V/kutuphane.json
  cp sunucu/ses_atolyesi/tohum/*.mp3 $V/referans/
  echo "NOT: tohum kütüphane yazıldı (3 ses)"
else echo "NOT: kütüphane zaten var, dokunulmadı"; fi
[ -f $V/tetik.json ] || echo '{"calisiyor": false, "t": 0}' > $V/tetik.json
chown -R 1001:1001 $V
cat > /etc/systemd/system/aesun-ses-tetik.service <<'U'
[Unit]
Description=Ses Atölyesi kuyruk tetikleyici
[Service]
Type=oneshot
ExecStart=/bin/bash /opt/aesun/ses/sunucu_ses.sh tetik
Nice=10
U
cat > /etc/systemd/system/aesun-ses-tetik.timer <<'U'
[Unit]
Description=Ses Atölyesi kuyruk tetikleyici (dakikada bir)
[Timer]
OnBootSec=2min
OnUnitActiveSec=60s
AccuracySec=10s
[Install]
WantedBy=timers.target
U
systemctl daemon-reload && systemctl enable --now aesun-ses-tetik.timer >/dev/null 2>&1
echo "NOT: tetik zamanlayıcısı: $(systemctl is-active aesun-ses-tetik.timer)"
grep -q '^GH_TOKEN=' /opt/aesun/isler.env 2>/dev/null && echo "NOT: GitHub belirteci mevcut (değer yazdırılmadı)" || echo "NOT: UYARI isler.env içinde GH_TOKEN yok, otomatik başlatma çalışmaz"
bash sunucu/islem_api_guncelle.sh || exit 1
k=$(curl -s -o /dev/null -w '%{http_code}' --max-time 10 https://api.aksarayenerji.net/v1/ses/durum)
echo "NOT: /v1/ses/durum yetkisiz: $k (401 beklenir)"
