#!/bin/bash
# Yedek geçmişini seyreltme (Ömer onayı 21.12.2026). restic: her grup için son 10 + 7 günlük + 4 haftalık + 3 aylık kalır, gerisi silinir ve depo sıkıştırılır.
# Drive'daki şifreli kopya (gdrive:aesun-yedek) ayrıca durur. Arka planda çalışır; durum: yedek_seyrelt_bak
W=/opt/aesun/yedek/seyrelt_calis.sh; L=/var/log/aesun-yedek-seyrelt.log
echo "NOT: önce boş yer $(df -h / | awk 'NR==2{print $4" ("$5" dolu)"}') · depo $(du -sh /var/yedek/restic | cut -f1)"
cat > $W <<'EOS'
#!/bin/bash
export RESTIC_REPOSITORY=/var/yedek/restic RESTIC_PASSWORD_FILE=/opt/aesun/sir/restic.pass
L=/var/log/aesun-yedek-seyrelt.log
exec 8>/var/lock/aesun-yedek-seyrelt.lock; flock -n 8 || { echo "$(date -Is) ZATEN_CALISIYOR" >> $L; exit 0; }
exec 7>/var/lock/aesun-yedek.lock; flock -w 3600 7   # gece yedeğiyle çakışmasın
echo "$(date -Is) BASLADI depo=$(du -sh /var/yedek/restic | cut -f1) bos=$(df -h --output=avail / | tail -1)" >> $L
nice -n 15 ionice -c3 restic forget --group-by host,tags --keep-last 10 --keep-daily 7 --keep-weekly 4 --keep-monthly 3 --prune >> $L.ayrinti 2>&1
echo "$(date -Is) BITTI kod=$? anlik=$(restic snapshots --json 2>/dev/null | python3 -c 'import sys,json;print(len(json.load(sys.stdin)))') depo=$(du -sh /var/yedek/restic | cut -f1) bos=$(df -h --output=avail / | tail -1)" >> $L
EOS
chmod 700 $W; nohup setsid $W >/dev/null 2>&1 &
echo "NOT: seyreltme arka planda başladı (durum: yedek_seyrelt_bak)"
