#!/bin/bash
# Disk dolunca güvenli temizlik. YALNIZ yeniden üretilebilen şeyleri siler:
#  - docker build önbelleği, hiçbir konteynerin (duran dahil) kullanmadığı imajlar
#  - systemd günlükleri (son 300 MB kalır), apt önbelleği, 2 günden eski /tmp dosyaları
# Veri klasörlerine (/opt/*, docker volume'ları, medya, modeller) DOKUNMAZ.
once=$(df -BG / | awk 'NR==2{print $4}')
echo "NOT: önce boş alan $once ($(df -h / | awk 'NR==2{print $5}') dolu)"
docker builder prune -af >/dev/null 2>&1 && echo "NOT: docker build önbelleği temizlendi"
# hiçbir konteynerin kullanmadığı imajlar; KORU listesindekiler kalır (seslendirme imajı yeniden kurulumu uzun sürer)
KORU=" aesun-tts:1 "
for i in $(docker images --format '{{.Repository}}:{{.Tag}}|{{.ID}}'); do n=${i%%|*}; id=${i##*|}
  case "$KORU" in *" $n "*) continue;; esac
  docker ps -a -q --filter ancestor=$id | grep -q . && continue
  docker rmi "$n" >/dev/null 2>&1 && echo "NOT: imaj silindi: $n"
done
journalctl --vacuum-size=200M >/dev/null 2>&1 && echo "NOT: sistem günlükleri 200 MB'a indirildi"
apt-get clean >/dev/null 2>&1
find /tmp -xdev -type f -mtime +2 -not -name '*.lock' -delete 2>/dev/null
echo "NOT: sonra boş alan $(df -BG / | awk 'NR==2{print $4}') ($(df -h / | awk 'NR==2{print $5}') dolu)"
# kullanıcı listesi kopyasının eşitleme durumu (yalnız sonuç)
echo "NOT: eşitleme $(curl -s --max-time 15 https://api.aksarayenerji.net/v1/saglik | python3 -c 'import sys,json;d=json.load(sys.stdin);print(d.get("durum"), (d.get("hata") or "")[:80])' 2>&1)"
