#!/bin/bash
# Ömer onayı 21.12.2026 "YEDEK VE YÜKLEME TAMAMLANAN TÜM VİDEOLARI DRİVE ALALIM".
# Arka planda çalışır (durum: drive_tasi_bak). Hiçbir dosya Drive kopyası doğrulanmadan silinmez.
#  A) Havuzda "yayinda" olan videoların sunucudaki tüm kopyaları → gdrive:sunucu-arsiv/videolar/<kod>/  (rclone move: aktarım+doğrulama sonrası siler)
#     Kayıt: /opt/aesun/havuz/arsiv_drive.json (kod → Drive yolları)
#  B) Yedek deposu: son eşitleme → Drive'daki depo restic ile doğrulanır → yedekle.sh Drive'ı kullanır → gece dış kopya kancası kaldırılır → yerel depo silinir
set -u
install -m 700 sunucu/aesun/yedek/yedekle.sh /opt/aesun/yedek/yedekle.sh.drive
W=/opt/aesun/drive/tasi_calis.sh; L=/var/log/aesun-drive-tasi.log
cat > $W <<'EOS'
#!/bin/bash
set -u
L=/var/log/aesun-drive-tasi.log; C=/opt/aesun/drive/rclone.conf; RC="rclone --config $C"
log(){ echo "$(date -Is) $*" >> $L; }
exec 8>/var/lock/aesun-drive-tasi.lock; flock -n 8 || { log "ZATEN_CALISIYOR"; exit 0; }
log "BASLADI bos=$(df -h --output=avail / | tail -1)"
# ---- A) yayınlanmış videolar
python3 - > /tmp/drive_tasi_liste.txt <<'P'
import json, os, glob
idx = json.load(open('/opt/aesun/havuz/havuz.json'))
for kod, it in idx.items():
    if not isinstance(it, dict) or it.get('durum') != 'yayinda': continue
    kart = it.get('kart', {}) or {}
    adaylar = {it.get('dosya'), kart.get('kaynak_dosya'), kart.get('kapak_dosya'),
               f'/opt/aesun/video_bekleyen/{kod}.mp4', f'/opt/aesun/youtube/medya/{kod}.mp4'}
    adaylar |= set(glob.glob(f'/opt/aesun/havuz/video/{kod}.*'))
    for f in sorted(a for a in adaylar if a and os.path.isfile(a)):
        print(f'{kod}\t{f}')
P
n=0; hata=0
while IFS=$'\t' read -r kod f; do
  hedef="gdrive:sunucu-arsiv/videolar/$kod/$(echo "$f" | sed 's#^/opt/aesun/##; s#/#__#g')"
  if $RC moveto "$f" "$hedef" --checksum >> $L.ayrinti 2>&1 && [ ! -e "$f" ]; then
    n=$((n+1)); echo "$kod	$f	$hedef" >> /opt/aesun/havuz/arsiv_drive.tsv
  else hata=$((hata+1)); fi
done < /tmp/drive_tasi_liste.txt
log "A_VIDEO tasinan=$n hata=$hata bos=$(df -h --output=avail / | tail -1)"
# ---- B) yedek deposu
export RESTIC_PASSWORD_FILE=/opt/aesun/sir/restic.pass RCLONE_CONFIG=$C
exec 7>/var/lock/aesun-yedek.lock; flock -w 7200 7 || { log "DURDU yedek kilidi alınamadı"; exit 1; }
systemctl stop aesun-yedek.timer 2>/dev/null
timeout 10800 $RC sync /var/yedek/restic gdrive:aesun-yedek/restic --transfers 6 --checksum >> $L.ayrinti 2>&1; k=$?
f=$($RC check /var/yedek/restic gdrive:aesun-yedek/restic --one-way 2>&1 | grep -oE '[0-9]+ differences' | grep -oE '^[0-9]+'); f=${f:-0}
log "B1_ESITLEME kod=$k fark=$f"
[ $k -eq 0 ] && [ "$f" = 0 ] || { systemctl start aesun-yedek.timer; log "DURDU eşitleme doğrulanamadı; yerel depo korunuyor"; exit 1; }
yn=$(RESTIC_REPOSITORY=/var/yedek/restic restic snapshots --json 2>/dev/null | python3 -c 'import sys,json;print(len(json.load(sys.stdin)))')
dn=$(RESTIC_REPOSITORY=rclone:gdrive:aesun-yedek/restic timeout 1800 restic snapshots --json 2>>$L.ayrinti | python3 -c 'import sys,json;print(len(json.load(sys.stdin)))')
RESTIC_REPOSITORY=rclone:gdrive:aesun-yedek/restic timeout 5400 nice restic check >> $L.ayrinti 2>&1; ck=$?
log "B2_DOGRULAMA yerel_anlik=$yn drive_anlik=$dn denetim=$ck"
[ -n "$yn" ] && [ "$yn" = "$dn" ] && [ $ck -eq 0 ] || { systemctl start aesun-yedek.timer; log "DURDU Drive deposu doğrulanamadı; yerel depo korunuyor"; exit 1; }
cp /opt/aesun/yedek/yedekle.sh /opt/aesun/yedek/yedekle.sh.yerel_eski
mv /opt/aesun/yedek/yedekle.sh.drive /opt/aesun/yedek/yedekle.sh && chmod 700 /opt/aesun/yedek/yedekle.sh
rm -f /etc/systemd/system/aesun-yedek.service.d/dis-kopya.conf; systemctl daemon-reload
systemctl start aesun-yedek.timer
timeout 1800 /opt/aesun/yedek/yedekle.sh elle; dk=$?
log "B3_DRIVE_ILK_YEDEK kod=$dk"
[ $dk -eq 0 ] || { cp /opt/aesun/yedek/yedekle.sh.yerel_eski /opt/aesun/yedek/yedekle.sh; log "DURDU Drive'a yedek alınamadı; yerel düzene dönüldü, yerel depo korunuyor"; exit 1; }
rm -rf --one-file-system /var/yedek/restic
log "BITTI yerel depo silindi bos=$(df -h --output=avail / | tail -1)"
EOS
chmod 700 $W; nohup setsid $W >/dev/null 2>&1 &
echo "NOT: Drive'a taşıma arka planda başladı (durum: drive_tasi_bak) · boş yer $(df -h / | awk 'NR==2{print $4}')"
