#!/bin/bash
# Günlük disk bakımını kurar ve hemen bir kez çalıştırır (Ömer onayı 9 Ara 2026).
# Betik: /opt/aesun/bakim/disk_bakim.sh · zamanlayıcı: aesun-disk-bakim.timer (her gece 04:45, yedekten sonra).
set -u
B=/opt/aesun/bakim; mkdir -p $B
install -m 700 sunucu/bakim/disk_bakim.sh sunucu/bakim/medya_arsiv.py sunucu/bakim/medya_geri.sh $B/
# depodaki betik/iş akışı metni: sunucuda olmayan ama ileride çalıştırılacak imaj adları da korunur
find sunucu .github 2>/dev/null -type f -size -2M \( -name '*.sh' -o -name '*.py' -o -name '*.yml' -o -name 'Dockerfile*' -o -name '*.yaml' \) -print0 | xargs -0 cat > $B/repo_kaynak.txt 2>/dev/null
cat > /etc/systemd/system/aesun-disk-bakim.service <<S
[Unit]
Description=aesun günlük disk bakımı (yeniden üretilebilen önbellek ve kullanılmayan imajlar)
[Service]
Type=oneshot
Nice=15
IOSchedulingClass=idle
ExecStart=/usr/bin/flock -w 3600 /var/lock/aesun_islem.lock $B/disk_bakim.sh
S
cat > /etc/systemd/system/aesun-disk-bakim.timer <<S
[Unit]
Description=aesun günlük disk bakımı
[Timer]
OnCalendar=*-*-* 04:45
Persistent=true
[Install]
WantedBy=timers.target
S
systemctl daemon-reload && systemctl enable --now aesun-disk-bakim.timer >/dev/null 2>&1
echo "NOT: zamanlayıcı: $(systemctl is-active aesun-disk-bakim.timer) · sonraki $(systemctl show aesun-disk-bakim.timer -p NextElapseUSecRealtime --value)"
# şimdi bir kez (bu işlem zaten kilidin içinde çalıştığından kilitsiz)
echo "NOT: $($B/disk_bakim.sh)"
# tek seferlik: 4 haftadır duran slidev denemesinin playwright imajı (3,4 GB, yeniden indirilebilir; gerekirse slidev betiği kendisi indirir)
if [ -z "$(docker ps -aq --filter ancestor=mcr.microsoft.com/playwright:v1.58.2-noble)" ]; then docker rmi mcr.microsoft.com/playwright:v1.58.2-noble >/dev/null 2>&1 && echo "NOT: slidev playwright imajı silindi (3,4 GB)"; fi
echo "NOT: son boş alan $(df -h / | tail -1 | awk '{print $4}')"
L=$(python3 -c "import json;print(json.load(open('$B/durum.json'))['kayit'])")
echo "NOT: en büyük silinenler: $(grep '^SİLİNDİ' $L | sort -k2 -rn | head -8 | cut -d' ' -f2-4 | tr '\n' ';')"
echo "NOT: tutulan yerel derleme: $(grep -c '^TUT yerel' $L) · başvurulu: $(grep -c '^TUT başvurulu' $L)"
echo "NOT: kapsayıcılar ayakta: $(docker ps -q | wc -l) · aesun: $(docker ps --filter name=aesun- --format '{{.Names}}:{{.Status}}' | cut -c1-40 | tr '\n' ' ')"
echo "NOT: siteler: api $(curl -s -o /dev/null -w '%{http_code}' --max-time 10 https://api.aksarayenerji.net/v1/saglik) · portal $(curl -s -o /dev/null -w '%{http_code}' --max-time 10 https://portal.aksarayenerji.net/) · cutkoda $(curl -s -o /dev/null -w '%{http_code}' --max-time 10 https://cutkoda.com/)"
