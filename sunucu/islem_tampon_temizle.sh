#!/bin/bash
# Tampon bölgede onaylanmamış / kullanılmayan deneme kurulumlarını siler (Ömer onayı, 6 Ara 2026).
# Yalnız: hiçbir betik, konteyner, servis ya da zamanlayıcının kullanmadığı deneme klasörleri.
# Üretim klasörlerine (video15, antik_b01, kozmos, lvlmax, futbol, fasulye_*), ses motorlarına (ses),
# çalışan servislere (aleph, mpt) ve onaylı araçlara dokunmaz. Silinen dosya listesi sunucuda saklanır.
SIL="argos istem jarvis mimo proto filee ny_g"
K=/opt/aesun/kayit; mkdir -p "$K"; L="$K/tampon_silinen_$(date +%Y%m%d_%H%M).txt"
echo "NOT: önce boş alan $(df -BG / | awk 'NR==2{print $4}')"
kullanim=$( (crontab -l 2>/dev/null; cat /etc/systemd/system/*.service 2>/dev/null; for c in $(docker ps -aq); do docker inspect -f '{{range .Mounts}}{{.Source}} {{end}}' $c; done) | tr ' ' '\n')
for d in $SIL; do
  p=/opt/tampon/$d; [ -d "$p" ] || { echo "NOT: $d yok, atlandı"; continue; }
  if echo "$kullanim" | grep -q "^$p\(/\|$\)"; then echo "NOT: $d kullanımda, SİLİNMEDİ"; continue; fi
  b=$(du -sh "$p" | cut -f1); find "$p" -type f -printf "%s %p\n" > "$L.$d" 2>/dev/null
  rm -rf "$p" && echo "NOT: $d silindi ($b)"
done
cat "$L".* > "$L" 2>/dev/null; rm -f "$L".*
docker volume rm tampon-jarvis-ol >/dev/null 2>&1 && echo "NOT: jarvis birimi silindi"
echo "NOT: sonra boş alan $(df -BG / | awk 'NR==2{print $4}') ($(df -h / | awk 'NR==2{print $5}') dolu) · liste: $L"
