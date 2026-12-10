#!/bin/bash
# Yer açma (Ömer onayı 10.12.2026 "İkisi"):
# 1) Kullanılmayan temel docker imajları (yeniden indirilebilir olanlar). Araç imajları (foto, tts, tampon, playwright) KORUNUR.
# 2) Drive'a kopyası doğrulanmış eski medya: rclone move ile — dosya Drive'da aynı boyut/tarihle yoksa önce yüklenir,
#    doğrulanınca sunucudan kaldırılır. Canlı kuyruklar, konteynere bağlı ve kaynak klasörler hariç.
# Günlüğe yalnız sayılar yazılır. Geri getirme: rclone copy gdrive:sunucu-arsiv<yol> <yol>
C=/opt/aesun/drive/rclone.conf
L=/var/log/aesun-yer-ac.log
W=/opt/aesun/drive/yerac_calis.sh
echo "NOT: Z1 başlangıç boş yer: $(df -h / | awk 'NR==2{print $4" ("$5" dolu)"}')"

# 1) Docker temel imajlar — kullanan konteyner varsa docker zaten reddeder
n=0
for t in php:8.3-apache python:3.12-slim-bookworm node:22-alpine python:3.12-slim python:3.11-slim node:22-bookworm-slim; do
  docker rmi "$t" >/dev/null 2>&1 && n=$((n+1))
done
docker image prune -f >/dev/null 2>&1
echo "NOT: Z2 kaldırılan temel imaj: $n/6 · boş yer: $(df -h / | awk 'NR==2{print $4}')"

# 2) Medya taşıma işi (arka planda)
cat > $W <<'EOS'
#!/bin/bash
C=/opt/aesun/drive/rclone.conf; L=/var/log/aesun-yer-ac.log
TS=$(date +%Y%m%d_%H%M); M=/opt/aesun/drive/yerac_tasinan_$TS.txt
echo "$(date -Is) BASLADI" >> $L
H=0
# klasör|yaş
for s in "/opt/cutkoda/kozmos_medya|30d" "/opt/cutkoda/antik_medya|30d" "/var/kozmos/arsiv|30d" \
         "/opt/cutkoda/sir20_medya|7d" "/opt/aesun/motor/cikti|30d" "/opt/tampon/rv_cikti|30d"; do
  d=${s%|*}; a=${s#*|}
  [ -d "$d" ] || continue
  once=$(du -sb "$d" | cut -f1)
  nice -n 10 ionice -c3 rclone --config $C move "$d" "gdrive:sunucu-arsiv$d" --min-age $a \
     --exclude 'node_modules/**' --exclude '.git/**' --exclude '*.part' --exclude '*.tmp' \
     --transfers 4 --checkers 8 --log-level INFO --log-file $M.tmp
  k=$?; [ $k -ne 0 ] && H=$((H+1))
  sonra=$(du -sb "$d" | cut -f1)
  echo "$(date -Is) KLASOR_BITTI kod=$k acilan=$((once-sonra))" >> $L
  cat $M.tmp >> $M; rm -f $M.tmp
done
chmod 600 $M
rclone --config $C copy $M gdrive:sunucu-arsiv/ 2>/dev/null
echo "$(date -Is) BITTI hata=$H tasinan=$(grep -cE 'Moved|Deleted' $M)" >> $L
EOS
chmod 700 $W
systemctl reset-failed aesun-yer-ac 2>/dev/null
systemd-run --unit=aesun-yer-ac -p Nice=10 -p CPUQuota=150% -p MemoryMax=1G $W >/dev/null 2>&1 \
  && echo "NOT: Z3 medya taşıma arka planda başladı · 6 klasör · yalnız 30 günden eski dosyalar (biri 7 gün) · canlı kuyruklar ve kaynaklar hariç" \
  || echo "NOT: Z3 HATA taşıma başlatılamadı"
exit 0
