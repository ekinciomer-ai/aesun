#!/bin/bash
# Salt okunur sunucu analizi (Drive'a taşıma öncesi). Sunucuda hiçbir şeyi değiştirmez/silmez.
# Ayrıntılı rapor (klasör/dosya adları) yalnız sunucuda root'a özel dosyaya ve Ömer'in Drive'ındaki
# aesun-yedek/raporlar klasörüne gider. Açık iş günlüğüne yalnız sayılar ve genel etiketler yazılır.
set -u
T=$(date +%Y%m%d_%H%M)
R=/opt/aesun/drive/rapor_$T.txt
mkdir -p /opt/aesun/drive; chmod 700 /opt/aesun/drive
C=/opt/aesun/drive/rclone.conf
gb() { awk '{printf "%.1f", $1/1073741824}'; }
boyut() { du -sxb "$@" 2>/dev/null | awk '{s+=$1} END{print s+0}'; }
{
echo "=== SUNUCU ANALİZİ $T"
echo "--- Sistem"; lsb_release -ds 2>/dev/null; nproc; free -h | head -2; uptime -p
echo "--- Disk"; df -h / /var /opt 2>/dev/null | sort -u
echo "--- Kök klasörler"; du -xsh /opt /var /home /root /srv /tmp /mnt 2>/dev/null | sort -rh
echo "--- /opt (2 seviye, en büyük 60)"; du -xh --max-depth=2 /opt 2>/dev/null | sort -rh | head -60
echo "--- /var (en büyük 20)"; du -xh --max-depth=2 /var 2>/dev/null | sort -rh | head -20
echo "--- /home ve /root"; du -xh --max-depth=2 /home /root 2>/dev/null | sort -rh | head -20
echo "--- Docker"; docker system df 2>/dev/null
echo "--- Docker birimleri"; for v in $(docker volume ls -q 2>/dev/null); do echo "$(du -sh /var/lib/docker/volumes/$v/_data 2>/dev/null | cut -f1) $v"; done | sort -rh
echo "--- Kapsayıcılar"; docker ps -a --format '{{.Names}} | {{.Status}} | {{.Image}}' 2>/dev/null
echo "--- Dosya türlerine göre (sunucu geneli, docker hariç)"
for e in mp4 mov webm mkv mp3 wav m4a png jpg jpeg webp pdf dwg dxf zip tgz gz sql json; do
  n=$(find /opt /home /root /srv /var/yedek -xdev -type f -iname "*.$e" -not -path '*/node_modules/*' 2>/dev/null | wc -l)
  s=$(find /opt /home /root /srv /var/yedek -xdev -type f -iname "*.$e" -not -path '*/node_modules/*' -printf '%s\n' 2>/dev/null | awk '{s+=$1} END{printf "%.2f", s/1073741824}')
  [ "$n" -gt 0 ] && echo "$e: $n dosya, $s GB"
done
echo "--- En büyük 60 dosya"; find / -xdev -type f -size +100M -printf '%s %TY-%Tm-%Td %p\n' 2>/dev/null | sort -rn | head -60 | awk '{printf "%.2f GB %s %s\n", $1/1073741824, $2, $3}'
echo "--- Medya klasörleri (video/ses içeren klasörler, toplam boyuta göre ilk 40)"
find /opt /home /root /srv -xdev -type f \( -iname '*.mp4' -o -iname '*.mov' -o -iname '*.webm' -o -iname '*.mkv' -o -iname '*.mp3' -o -iname '*.wav' -o -iname '*.m4a' \) -printf '%s %h\n' 2>/dev/null \
  | awk '{s[$2]+=$1; n[$2]++} END{for (d in s) printf "%.2f GB %d dosya %s\n", s[d]/1073741824, n[d], d}' | sort -rn | head -40
echo "--- Yedek sistemi"; ls -la /var/yedek 2>/dev/null; du -sh /var/yedek/* 2>/dev/null; ls /var/yedek/restic/snapshots 2>/dev/null | wc -l
systemctl list-timers --all --no-legend 2>/dev/null | grep -i -E 'yedek|backup'; tail -5 /var/log/aesun-dis-kopya.log 2>/dev/null
echo "--- Drive bağlantısı"
if [ -f $C ]; then
  timeout 60 rclone --config $C about gdrive: 2>&1
  timeout 120 rclone --config $C lsd gdrive:aesun-yedek 2>&1
  timeout 300 rclone --config $C size gdrive:aesun-yedek 2>&1
else echo "rclone.conf YOK"; fi
} > "$R" 2>&1
chmod 600 "$R"

# --- Açık günlüğe yalnız sayılar ---
TOPLAM=$(df -B1 / | awk 'NR==2{print $2}' | gb); DOLU=$(df -B1 / | awk 'NR==2{print $3}' | gb); BOS=$(df -B1 / | awk 'NR==2{print $4}' | gb)
echo "NOT: A1 disk: toplam ${TOPLAM} GB · dolu ${DOLU} GB · boş ${BOS} GB · $(nproc) çekirdek · bellek $(free -g | awk '/Mem/{print $3"/"$2" GB"}')"
MED=$(find /opt /home /root /srv -xdev -type f \( -iname '*.mp4' -o -iname '*.mov' -o -iname '*.webm' -o -iname '*.mkv' \) -printf '%s\n' 2>/dev/null | awk '{s+=$1;n++} END{printf "%d dosya %.1f GB", n, s/1073741824}')
SES=$(find /opt /home /root /srv -xdev -type f \( -iname '*.mp3' -o -iname '*.wav' -o -iname '*.m4a' \) -printf '%s\n' 2>/dev/null | awk '{s+=$1;n++} END{printf "%d dosya %.1f GB", n, s/1073741824}')
GOR=$(find /opt /home /root /srv -xdev -type f \( -iname '*.png' -o -iname '*.jpg' -o -iname '*.jpeg' -o -iname '*.webp' \) -not -path '*/node_modules/*' -printf '%s\n' 2>/dev/null | awk '{s+=$1;n++} END{printf "%d dosya %.1f GB", n, s/1073741824}')
echo "NOT: A2 medya: video ${MED} · ses ${SES} · görsel ${GOR}"
echo "NOT: A3 bölümler: /opt $(boyut /opt | gb) GB · docker $(boyut /var/lib/docker | gb) GB · yedek $(boyut /var/yedek | gb) GB · /home+/root $(boyut /home /root | gb) GB · günlük $(boyut /var/log | gb) GB"
echo "NOT: A4 kapsayıcı: $(docker ps -q 2>/dev/null | wc -l) çalışan / $(docker ps -aq 2>/dev/null | wc -l) toplam · birim $(docker volume ls -q 2>/dev/null | wc -l) · yedek anlık görüntü $(ls /var/yedek/restic/snapshots 2>/dev/null | wc -l)"
if [ -f $C ]; then
  AB=$(timeout 60 rclone --config $C about gdrive: --json 2>/dev/null)
  echo "NOT: A5 Drive: $(echo "$AB" | python3 -c "import json,sys
try:
  d=json.load(sys.stdin); g=lambda k: d.get(k,0)/1073741824
  print(f'kota {g(\"total\"):.0f} GB · kullanılan {g(\"used\"):.1f} GB · boş {g(\"free\"):.1f} GB')
except Exception as e: print('okunamadı')") · yedek klasörü $(timeout 300 rclone --config $C size gdrive:aesun-yedek --json 2>/dev/null | python3 -c "import json,sys
try: d=json.load(sys.stdin); print(f'{d[\"count\"]} dosya {d[\"bytes\"]/1073741824:.1f} GB')
except Exception: print('okunamadı')")"
  echo "NOT: A6 son Drive kopyası: $(tail -1 /var/log/aesun-dis-kopya.log 2>/dev/null | cut -c1-40)"
  timeout 120 rclone --config $C copy "$R" gdrive:aesun-yedek/raporlar/ 2>/dev/null && echo "NOT: A7 ayrıntılı rapor Drive'a yüklendi: aesun-yedek/raporlar/$(basename $R)" || echo "NOT: A7 HATA rapor Drive'a yüklenemedi (sunucuda duruyor)"
else
  echo "NOT: A5 Drive bağlantısı YOK"
fi
exit 0
