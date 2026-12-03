#!/bin/bash
# Kitap Arşivi kurulumu: indirme programı + günlük zamanlayıcı + kasada beklenen 2 kayıt.
# Kuyruk yalnız ilk kurulumda (ya da sunucudaki kuyruk boşsa) yazılır; sunucudaki ilerleme ezilmez.
set -u
K=/opt/aesun/kitap; mkdir -p $K/arsiv; chmod 700 $K
install -m 700 sunucu/kitap/indir.py $K/indir.py
if [ ! -s $K/kuyruk.json ] || [ "$(python3 -c "import json;print(len(json.load(open('$K/kuyruk.json'))))" 2>/dev/null)" = "0" ]; then
  install -m 600 sunucu/kitap/kuyruk.json $K/kuyruk.json; echo "NOT: kuyruk yazıldı"
fi
F=/var/lib/docker/volumes/aesun_aesun_veri/_data/kasa/istenen.json
python3 - "$F" <<'PY'
import json,sys,os
f=sys.argv[1]
try: d=json.load(open(f))
except Exception: d={}
d["ekitapligim_eposta"]="ekitapligim hesabının e-posta adresi (Kitap Arşivi günlük indirme için)."
d["ekitapligim_sifre"]="ekitapligim şifresi: sitede Hesabım → Güvenlik → yeni şifre e-postası ile belirlediğiniz şifre."
json.dump(d,open(f,"w"),ensure_ascii=False,indent=1)
PY
chown 1001:1001 $F; chmod 600 $F
cat > /etc/systemd/system/aesun-kitap.service <<'U'
[Unit]
Description=Kitap Arşivi günlük indirme (ekitapligim → Drive)
After=network-online.target
[Service]
Type=oneshot
Environment=BIRAK=1
ExecStart=/usr/bin/flock -n /var/lock/aesun_kitap.lock /usr/bin/python3 /opt/aesun/kitap/indir.py
StandardOutput=append:/var/log/aesun-kitap.log
StandardError=append:/var/log/aesun-kitap.log
TimeoutStartSec=3600
U
cat > /etc/systemd/system/aesun-kitap.timer <<'U'
[Unit]
Description=Kitap Arşivi her gün 09:17
[Timer]
OnCalendar=*-*-* 09:17:00 Europe/Istanbul
Persistent=true
[Install]
WantedBy=timers.target
U
systemctl daemon-reload && systemctl enable --now aesun-kitap.timer >/dev/null 2>&1
echo "NOT: zamanlayıcı: $(systemctl list-timers aesun-kitap.timer --no-legend | awk '{print $1,$2,$3}')"
echo "NOT: Drive bağlantısı: $([ -f /opt/aesun/drive/rclone.conf ] && echo var || echo YOK)"
for a in ekitapligim_eposta ekitapligim_sifre; do
  /opt/aesun/kasa_coz.sh $a >/dev/null 2>&1 && echo "NOT: kasa $a: girildi" || echo "NOT: kasa $a: bekleniyor"
done
