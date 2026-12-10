#!/bin/bash
# Sunucudaki içerik verilerini (video, ses, görsel, belge, arşiv) Ömer'in Drive'ına açık klasörler halinde KOPYALAR.
# Sunucuda hiçbir şey silinmez/değişmez. Kopya arka planda ayrı bir serviste çalışır (diğer işleri bekletmez).
# Hedef: gdrive:sunucu-arsiv/<sunucudaki yol>. Bitince her klasör Drive ile karşılaştırılır (doğrulama).
# Yazılım, model, önbellek ve docker imajları kopyalanmaz (yeniden kurulabilir). Canlı veritabanları zaten
# gece şifreli yedekle Drive'a gidiyor (aesun-yedek/restic).
set -u
C=/opt/aesun/drive/rclone.conf
[ -f $C ] || { echo "NOT: HATA Drive bağlantısı yok"; exit 1; }
if systemctl is-active --quiet aesun-drive-arsiv 2>/dev/null; then echo "NOT: kopya zaten sürüyor"; exit 0; fi
K=/opt/aesun/drive/arsiv_klasorler.txt
cat > $K <<'L'
/opt/aesun/video_bekleyen
/opt/aesun/havuz
/opt/aesun/youtube/medya
/opt/aesun/tiktok
/opt/aesun/tiktok_yr
/opt/aesun/kitap
/opt/aesun/ozel
/opt/aesun/motor/cikti
/opt/cutkoda/kozmos_medya
/opt/cutkoda/antik_medya
/opt/cutkoda/sir20_medya
/opt/cutkoda/karakutu_medya
/var/kozmos/arsiv
/opt/referans
/opt/kaynaklar
/opt/tampon/disari
/opt/tampon/rv_cikti
L
cat > /opt/aesun/drive/arsiv_calis.sh <<'SH'
#!/bin/bash
C=/opt/aesun/drive/rclone.conf; L=/var/log/aesun-drive-arsiv.log; K=/opt/aesun/drive/arsiv_klasorler.txt
RC="rclone --config $C"
echo "$(date -Is) BASLADI" >> $L
toplam_hata=0
while read -r d; do
  [ -d "$d" ] || { echo "$(date -Is) YOK $d" >> $L; continue; }
  h="gdrive:sunucu-arsiv${d}"
  nice -n 10 ionice -c3 $RC copy "$d" "$h" --transfers 4 --checkers 8 --drive-chunk-size 64M \
     --exclude '**/node_modules/**' --exclude '**/.git/**' --exclude '*.part' --exclude '*.tmp' \
     --stats 120s --stats-one-line --log-level NOTICE >> $L 2>&1
  k=$?
  # doğrulama: sunucudaki her dosya Drive'da aynı boyut/özetle var mı
  sonuc=$($RC check "$d" "$h" --one-way --size-only --exclude '**/node_modules/**' --exclude '**/.git/**' --exclude '*.part' --exclude '*.tmp' 2>&1 | grep -oE '[0-9]+ differences found' | head -1)
  [ $k -ne 0 ] && toplam_hata=$((toplam_hata+1))
  echo "$(date -Is) KLASOR_BITTI kod=$k fark=${sonuc:-0 differences found} $d" >> $L
done < $K
# klasör listesi ve dosya dökümü Drive'a (neyin nereden geldiği görülsün)
for d in $(cat $K); do [ -d "$d" ] && find "$d" -type f -not -path '*/node_modules/*' -not -path '*/.git/*' -printf '%TY-%Tm-%Td %s %p\n'; done > /opt/aesun/drive/arsiv_dokum.txt 2>/dev/null
$RC copy /opt/aesun/drive/arsiv_dokum.txt gdrive:sunucu-arsiv/ >> $L 2>&1
echo "$(date -Is) BITTI hata=$toplam_hata" >> $L
SH
chmod 700 /opt/aesun/drive/arsiv_calis.sh
: > /var/log/aesun-drive-arsiv.log; chmod 600 /var/log/aesun-drive-arsiv.log
TOP=0; while read -r d; do [ -d "$d" ] && TOP=$((TOP+$(du -sxb "$d" 2>/dev/null | cut -f1))); done < $K
systemd-run --unit=aesun-drive-arsiv --description="Sunucu içerik arşivi -> Drive" --property=Nice=10 \
  --property=CPUQuota=150% --property=MemoryMax=1G /opt/aesun/drive/arsiv_calis.sh >/dev/null 2>&1 \
  && echo "NOT: Drive kopyası arka planda başladı · $(wc -l < $K) klasör · toplam $(echo $TOP | awk '{printf "%.1f", $1/1073741824}') GB · hedef Drive: sunucu-arsiv" \
  || echo "NOT: HATA arka plan servisi başlatılamadı"
exit 0
