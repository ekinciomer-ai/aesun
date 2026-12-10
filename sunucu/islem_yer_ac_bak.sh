#!/bin/bash
# Salt okunur: yer açma ön analizi. Docker kullanılmayan imajlar + Drive'a kopyalanmış medya klasörlerinin yaş/kullanım durumu.
# Herkese açık günlüğe yalnız sayılar yazılır; klasör adları ve ayrıntılar root'a özel rapora ve Drive'a gider.
C=/opt/aesun/drive/rclone.conf
K=/opt/aesun/drive/arsiv_klasorler.txt
TS=$(date +%Y%m%d_%H%M); R=/opt/aesun/drive/yerac_rapor_$TS.txt
umask 077
{
echo "=== YER AÇMA ÖN ANALİZİ $TS ==="
df -h /
echo; echo "=== DOCKER ==="
docker system df 2>&1
USED=$(docker ps -aq | xargs -r docker inspect --format '{{.Image}}' | sort -u)
echo; echo "--- Kullanılmayan imajlar (id | boyut | etiket | registry özeti var mı) ---"
for id in $(docker images -q --no-trunc | sort -u); do
  echo "$USED" | grep -q "$id" && continue
  sz=$(docker image inspect -f '{{.Size}}' $id); tag=$(docker image inspect -f '{{join .RepoTags ","}}' $id); dg=$(docker image inspect -f '{{len .RepoDigests}}' $id)
  echo "$id | $sz | ${tag:-<etiketsiz>} | digest=$dg"
done
echo; echo "=== MEDYA KLASÖRLERİ ==="
CODE=$(mktemp); find /opt /etc/systemd/system /etc/cron.d /var/spool/cron -xdev -type f -size -2M \
  \( -name '*.sh' -o -name '*.py' -o -name '*.js' -o -name '*.mjs' -o -name '*.ts' -o -name '*.yml' -o -name '*.yaml' -o -name '*.json' -o -name '*.service' -o -name '*.timer' -o -name '*.env' -o -name '*.conf' -o -path '/var/spool/cron/*' -o -path '/etc/cron.d/*' \) \
  -not -path '*/node_modules/*' -not -path '*/.git/*' -not -path '/opt/aesun/drive/*' 2>/dev/null > $CODE
MOUNTS=$(docker ps -q | xargs -r docker inspect --format '{{.Name}} {{range .Mounts}}{{.Source}};{{end}}')
i=0
while read -r d; do
  i=$((i+1)); [ -d "$d" ] || { echo "M$i $d YOK"; continue; }
  top=$(du -sb "$d" 2>/dev/null | cut -f1)
  e7=$(find "$d" -type f -mtime +7 -printf '%s\n' 2>/dev/null | awk '{s+=$1}END{print s+0}')
  e30=$(find "$d" -type f -mtime +30 -printf '%s\n' 2>/dev/null | awk '{s+=$1}END{print s+0}')
  y1=$(find "$d" -type f -mmin -1440 2>/dev/null | wc -l)
  refs=$(xargs -a $CODE grep -lF "$d" 2>/dev/null | grep -v "^$d/")
  nref=$(echo -n "$refs" | grep -c .)
  mnt=$(echo "$MOUNTS" | grep -F "$d" | awk '{print $1}' | tr '\n' ' ')
  echo; echo "M$i $d | toplam=$top | 7g+=$e7 | 30g+=$e30 | son24s_değişen=$y1 | kod_referansı=$nref | konteyner_bağlama=${mnt:-yok}"
  echo "$refs" | head -25 | sed 's/^/    ref: /'
  printf "M%d|%s|%s|%s|%s|%s|%s\n" $i $top $e7 $e30 $y1 $nref "$( [ -n "$mnt" ] && echo var || echo yok)" >> $R.ozet
done < $K
rm -f $CODE
} > $R 2>&1
chmod 600 $R
gb(){ awk -v b="$1" 'BEGIN{printf "%.1fG", b/1073741824}'; }
U=$(grep -c ' | digest=' $R); UL=$(grep -c ' | digest=0$' $R)
US=$(grep ' | digest=' $R | awk -F' \\| ' '{s+=$2}END{print s+0}'); ULS=$(grep ' | digest=0$' $R | awk -F' \\| ' '{s+=$2}END{print s+0}')
echo "NOT: Y1 disk boş: $(df -h / | awk 'NR==2{print $4" ("$5" dolu)"}')"
echo "NOT: Y2 kullanılmayan imaj: $U adet ($(gb $US)) · bunların yerelde üretilmiş olanı: $UL adet ($(gb $ULS)) · yapı önbelleği: $(docker system df --format '{{.Type}} {{.Reclaimable}}' | grep -i build | cut -d' ' -f2-)"
while IFS='|' read -r m t e7 e30 y nr mn; do
  echo "NOT: $m toplam $(gb $t) · 7 günden eski $(gb $e7) · 30 günden eski $(gb $e30) · son 24 saatte değişen $y dosya · koddan referans $nr · konteynere bağlı: $mn"
done < $R.ozet
rm -f $R.ozet
timeout 120 rclone --config $C copy "$R" gdrive:aesun-yedek/raporlar/ 2>/dev/null && echo "NOT: Y3 ayrıntılı rapor Drive'da: aesun-yedek/raporlar/$(basename $R)" || echo "NOT: Y3 rapor Drive'a yüklenemedi (sunucuda duruyor)"
exit 0
