#!/bin/bash
# ACİL (9.12, Ömer "sunucuyu çöz"): disk %100 → aesun-isler "No space left" ile yeniden başlama döngüsünde.
# 1) GitHub'da iptal edilmiş eski "Sunucu işlemi" kalıntıları (3 GB'lık paketi /tmp'ye açan tar ve kilidi bekleyen bash) durdurulur, /tmp/aesun_paket_* silinir.
# 2) Güvenli temizlik: docker derleme önbelleği, isimsiz imajlar, sistem günlüğü 300 MB, apport çökme dökümleri.
# DOKUNMAZ: çalışan/etiketli imajlar, kapsayıcılar, birimler, /opt, yedekler, veritabanları. Sır yazdırmaz.
set -u
echo "NOT: önce: $(df -h / | awk 'NR==2{print $4" boş, "$5" dolu"}')"
BEN=$$; ATA=$PPID
for p in $(pgrep -f 'aesun_islem.lock|aesun_paket_' ); do
  [ "$p" = "$BEN" ] || [ "$p" = "$ATA" ] && continue
  grep -q 'aesun_sistem.lock' /proc/$p/cmdline 2>/dev/null && continue
  echo "NOT: durduruldu: $p $(ps -o etime=,args= -p $p 2>/dev/null | cut -c1-90)"; kill $p 2>/dev/null
done
sleep 3
for d in /tmp/aesun_paket_*; do [ -d "$d" ] || continue; case "$d" in *_$BEN|*_$ATA) continue;; esac; rm -rf "$d"; done
echo "NOT: paket kalıntıları silindi: $(df -h / | awk 'NR==2{print $4" boş"}')"
rm -f /var/crash/* 2>/dev/null
echo "NOT: günlük: $(journalctl --vacuum-size=300M 2>&1 | tail -1)"
echo "NOT: derleme önbelleği: $(timeout 600 docker builder prune -f 2>&1 | tail -1)"
echo "NOT: isimsiz imajlar: $(timeout 600 docker image prune -f 2>&1 | tail -1)"
echo "NOT: sonra: $(df -h / | awk 'NR==2{print $4" boş, "$5" dolu"}')"
echo "NOT: en büyük klasörler: $(timeout 60 du -xh --max-depth=2 /opt /var /tmp /root /home 2>/dev/null | sort -h | tail -8 | tr '\n' '|')"
sleep 20
echo "NOT: kapsayıcılar: $(docker ps --filter name=aesun- --format '{{.Names}} {{.Status}}' | tr '\n' ' ')"
