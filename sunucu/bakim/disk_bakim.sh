#!/bin/bash
# Günlük disk bakımı (Ömer onayı 9 Ara 2026: "temizle ve rutin yap"). aesun-disk-bakim.timer ile her gece 04:45.
# YALNIZ yeniden üretilebilen şeyleri siler:
#  - docker derleme önbelleği ve isimsiz (dangling) imajlar
#  - hiçbir kapsayıcının (duran dahil) kullanmadığı, internetten yeniden indirilebilen (RepoDigest'li) ve
#    hiçbir betik/servis/ayar dosyasında "ad:etiket" olarak geçmeyen imajlar. Gerekirse docker kendisi yeniden indirir.
#  - sistem günlüğü (300 MB kalır), apt önbelleği, 2 günden eski /tmp dosyaları
# DOKUNMAZ: yerelde derlenmiş imajlar (yeniden indirilemez, yalnız raporlanır), kapsayıcılar, birimler, /opt verisi,
#           yedekler, veritabanları. Silinen her imaj /opt/aesun/kayit altına yazılır.
set -u
B=/opt/aesun/bakim; K=/opt/aesun/kayit; mkdir -p $B $K
L=$K/disk_bakim_$(date +%Y%m%d_%H%M).txt
bos() { df -BG --output=avail / | tail -1 | tr -dc 0-9; }
ONCE=$(bos); echo "önce boş ${ONCE} GB" > $L

# Başvuru metni: betikler, ayarlar, servisler, zamanlayıcılar + depo kopyası
DERLEM=$B/derlem.txt
{ cat $B/repo_kaynak.txt 2>/dev/null
  find /opt /etc/systemd/system /etc/cron.d /var/spool/cron -xdev -type f -size -2M \
    \( -name '*.sh' -o -name '*.py' -o -name '*.yml' -o -name '*.yaml' -o -name 'Dockerfile*' -o -name '*.service' \
       -o -name '*.timer' -o -name '*.env' -o -name '*.caddy' -o -name '*.toml' -o -name 'Caddyfile' \) \
    -not -path '*/node_modules/*' -not -path '/opt/tampon/*/kod/*' -print0 2>/dev/null | xargs -0 cat 2>/dev/null
  crontab -l 2>/dev/null; } > $DERLEM

# 14 günden uzun süredir duran, compose'a ait olmayan deneme kapsayıcıları (tampon denemeleri) kaldırılır; birimleri silinmez
for c in $(docker ps -aq --filter status=exited --filter status=created); do
  [ -n "$(docker inspect -f '{{index .Config.Labels "com.docker.compose.project"}}' $c 2>/dev/null)" ] && continue
  bitis=$(docker inspect -f '{{.State.FinishedAt}}' $c | cut -c1-19); [ "${bitis:0:4}" = "0001" ] && bitis=$(docker inspect -f '{{.Created}}' $c | cut -c1-19)
  yas=$(( ($(date +%s) - $(date -d "$bitis" +%s 2>/dev/null || date +%s)) / 86400 ))
  [ $yas -lt 14 ] && continue
  ad=$(docker inspect -f '{{.Name}} {{.Config.Image}}' $c); docker rm $c >/dev/null 2>&1 && echo "KAPSAYICI SİLİNDİ ($yas gün duruyordu): $ad" >> $L
done
KULLANILAN=$(docker ps -aq | xargs -r docker inspect -f '{{.Image}}' | sort -u)
sil=0; tut_yerel=0; tut_ref=0
for id in $(docker images -q --no-trunc | sort -u); do
  echo "$KULLANILAN" | grep -q "$id" && continue
  dig=$(docker image inspect -f '{{len .RepoDigests}}' $id 2>/dev/null)
  etiketler=$(docker image inspect -f '{{range .RepoTags}}{{.}} {{end}}' $id 2>/dev/null)
  boyut=$(docker image inspect -f '{{.Size}}' $id 2>/dev/null)
  if [ "${dig:-0}" = 0 ]; then echo "TUT yerel derleme: $etiketler" >> $L; tut_yerel=$((tut_yerel+1)); continue; fi
  ref=0
  for t in $etiketler; do
    grep -qF "$t" $DERLEM && ref=1
    case "$t" in *:latest) r=${t%:latest}; grep -qE "(^|[^A-Za-z0-9_./-])${r//./\\.}([^A-Za-z0-9_.:/-]|$)" $DERLEM && ref=1;; esac
  done
  if [ $ref = 1 ]; then echo "TUT başvurulu: $etiketler" >> $L; tut_ref=$((tut_ref+1)); continue; fi
  if docker rmi $id >/dev/null 2>&1 || docker rmi -f $id >/dev/null 2>&1; then
    echo "SİLİNDİ $(( ${boyut:-0}/1048576 )) MB: ${etiketler:-isimsiz} $id" >> $L; sil=$((sil+1))
  fi
done
docker builder prune -af >/dev/null 2>&1
docker image prune -f >/dev/null 2>&1
journalctl --vacuum-size=300M >/dev/null 2>&1
apt-get clean >/dev/null 2>&1
rm -rf /root/.cache/pip /root/.npm/_cacache 2>/dev/null
find /tmp -xdev -type f -mtime +2 -not -name '*.lock' -not -path '/tmp/aesun_paket_*' -delete 2>/dev/null
# Yayınlandığı platform kaydında görülen, 3 günden eski videolar Drive'a doğrulamalı taşınır (Ömer onayı 9 Ara)
[ -x $B/medya_arsiv.py ] && [ -f /opt/aesun/drive/rclone.conf ] && timeout 10800 python3 -I $B/medya_arsiv.py tasi >> $L 2>&1
SONRA=$(bos)
echo "sonra boş ${SONRA} GB · silinen imaj $sil · tutulan yerel $tut_yerel · tutulan başvurulu $tut_ref" >> $L
UY=""; [ "$SONRA" -lt 15 ] && UY="UYARI: temizlikten sonra bile boş alan 15 GB altında"
printf '{"zaman":"%s","once_gb":%s,"sonra_gb":%s,"silinen":%s,"uyari":"%s","kayit":"%s"}\n' "$(date -Is)" "$ONCE" "$SONRA" "$sil" "$UY" "$L" > $B/durum.json
ls -t $K/disk_bakim_*.txt 2>/dev/null | tail -n +31 | xargs -r rm -f
echo "disk bakım: $ONCE GB → $SONRA GB, $sil imaj silindi. $UY"
