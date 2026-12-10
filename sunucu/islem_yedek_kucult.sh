#!/bin/bash
# Yedeklerden yer açma (Ömer onayı 10.12.2026 "EVET YER AÇ").
# Sıra (her adım bir öncekinin başarısına bağlı; hiçbir şey kalıcı kaybolmaz):
#  1) Drive'daki şifreli yedek deposunun TAM arşiv kopyası (Drive içinde kopya, sunucu diski kullanılmaz)
#  2) Eski merkezi sistem yedek klasörleri (yedek_api_*) → Drive (en yeni 2'si sunucuda kalır)
#  3) Yedek deposundan, Drive'a taşınmış/arşivlenmiş klasörler çıkarılır ve depo sıkıştırılır
# Günlüğe yalnız sayılar yazılır. Arka planda çalışır; durum: yedek_kucult_bak
W=/opt/aesun/drive/kucult_calis.sh; L=/var/log/aesun-yedek-kucult.log
echo "NOT: K0 başlangıç boş yer: $(df -h / | awk 'NR==2{print $4" ("$5" dolu)"}') · yedek deposu: $(du -sh /var/yedek/restic | cut -f1) · restic: $(restic version 2>/dev/null | awk '{print $2}')"
cat > $W <<'EOS'
#!/bin/bash
set -u
C=/opt/aesun/drive/rclone.conf; L=/var/log/aesun-yedek-kucult.log; RC="rclone --config $C"
export RESTIC_REPOSITORY=/var/yedek/restic RESTIC_PASSWORD_FILE=/opt/aesun/sir/restic.pass
log(){ echo "$(date -Is) $*" >> $L; }
exec 8>/var/lock/aesun-yedek-kucult.lock; flock -n 8 || { log "ZATEN_CALISIYOR"; exit 0; }
log "BASLADI depo=$(du -sb /var/yedek/restic | cut -f1) bos=$(df -B1 --output=avail / | tail -1)"

# 1) Drive arşiv kopyası
A=gdrive:aesun-yedek/restic_arsiv_20261210
$RC copy gdrive:aesun-yedek/restic $A --transfers 8 --checkers 16 --drive-server-side-across-configs >> $L.ayrinti 2>&1; k=$?
f=$($RC check gdrive:aesun-yedek/restic $A --one-way --size-only 2>&1 | grep -oE '[0-9]+ differences' | grep -oE '^[0-9]+'); f=${f:-0}
log "ADIM1 kod=$k fark=$f"
[ $k -eq 0 ] && [ "$f" = 0 ] || { log "DURDU adim1 basarisiz, baska degisiklik yapilmadi"; exit 1; }

# 2) yedek_api_* → Drive (en yeni 2 kalır)
n=0
for d in $(ls -1d /opt/aesun/yedek_api_* 2>/dev/null | sort | head -n -2); do
  $RC move "$d" "gdrive:sunucu-arsiv$d" --transfers 4 --delete-empty-src-dirs >> $L.ayrinti 2>&1 && rmdir "$d" 2>/dev/null; [ -d "$d" ] || n=$((n+1))
done
log "ADIM2 tasinan_klasor=$n bos=$(df -B1 --output=avail / | tail -1)"

# 3) Depodan Drive'da duran klasörleri çıkar + sıkıştır
DIS=(--exclude /opt/cutkoda/kozmos_medya --exclude /opt/cutkoda/antik_medya --exclude /opt/cutkoda/sir20_medya
     --exclude /opt/aesun/motor/cikti --exclude '/opt/aesun/yedek_api_*')
if restic rewrite --help >/dev/null 2>&1; then
  nice -n 15 ionice -c3 restic rewrite --forget "${DIS[@]}" >> $L.ayrinti 2>&1; k=$?
  log "ADIM3a yeniden_yazma kod=$k"
else
  k=9; log "ADIM3a restic surumu rewrite desteklemiyor, atlandi"
fi
nice -n 15 ionice -c3 restic prune >> $L.ayrinti 2>&1; p=$?
nice -n 15 restic check >> $L.ayrinti 2>&1; c=$?
log "ADIM3b sikistirma kod=$p denetim kod=$c"
log "BITTI depo=$(du -sb /var/yedek/restic | cut -f1) bos=$(df -B1 --output=avail / | tail -1) anlik=$(restic snapshots --json 2>/dev/null | python3 -c 'import json,sys;print(len(json.load(sys.stdin)))')"
chmod 600 $L.ayrinti
EOS
chmod 700 $W
systemctl reset-failed aesun-yedek-kucult 2>/dev/null
systemd-run --unit=aesun-yedek-kucult -p Nice=10 -p CPUQuota=150% -p MemoryMax=2G $W >/dev/null 2>&1 \
  && echo "NOT: K1 yedek küçültme arka planda başladı (önce Drive'da tam arşiv kopyası alınıyor)" \
  || echo "NOT: K1 HATA başlatılamadı"
exit 0
