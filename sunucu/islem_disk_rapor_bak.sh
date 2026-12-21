#!/bin/bash
# Salt okur (21.12.2026): disk yeri açma görevi için güncel tablo. Silme, durdurma, değişiklik yok; sır yazdırmaz.
t(){ tr '\n' ';' | sed 's/;$//'; }
D(){ timeout 300 du -xsh "$@" 2>/dev/null | sort -rh; }
echo "NOT: R1 disk: $(df -h / | tail -1 | awk '{print "toplam "$2", dolu "$3", boş "$4" ("$5")"}') · inode $(df -i / | tail -1 | awk '{print $5}')"
echo "NOT: R2 kök: $(D /opt /var /home /root /tmp /usr /srv /snap | awk '{print $2" "$1}' | t)"
echo "NOT: R3 /opt: $(D /opt/* | head -10 | awk '{print $2" "$1}' | t)"
echo "NOT: R4 /opt ikinci: $(D /opt/*/* | head -14 | awk '{print $2" "$1}' | t)"
echo "NOT: R5 tampon: $(D /opt/tampon/* | head -12 | awk '{print $2" "$1}' | t)"
echo "NOT: R6 /var: $(D /var/* | head -6 | awk '{print $2" "$1}' | t) · lib: $(D /var/lib/* | head -5 | awk '{print $2" "$1}' | t)"
echo "NOT: R7 containerd: $(D /var/lib/containerd/* | head -4 | awk '{print $2" "$1}' | t)"
echo "NOT: R8 docker: $(timeout 180 docker system df 2>/dev/null | tail -n +2 | awk '{print $1"="$(NF-2)" geri="$(NF-1)$NF}' | t)"
echo "NOT: R9 sahipsiz imaj: $(docker images -f dangling=true -q 2>/dev/null | wc -l) · toplam imaj: $(docker images -q 2>/dev/null | sort -u | wc -l) · durmuş kapsayıcı: $(docker ps -a -f status=exited -q | wc -l) · çalışan: $(docker ps -q | wc -l)"
echo "NOT: R10 en büyük imajlar: $(docker images --format '{{.Repository}}:{{.Tag}} {{.Size}}' 2>/dev/null | sort -k2 -rh | head -8 | t)"
echo "NOT: R11 sahipsiz birim: $(docker volume ls -f dangling=true -q 2>/dev/null | wc -l) · en büyük birimler: $(D /var/lib/docker/volumes/* | head -6 | awk '{print $2" "$1}' | sed 's#/var/lib/docker/volumes/##' | t)"
echo "NOT: R12 günlükler: journal $(journalctl --disk-usage 2>/dev/null | grep -oE '[0-9.]+[KMGT]') · /var/log $(D /var/log | cut -f1) · docker kapsayıcı günlükleri $(find /var/lib/docker/containers -name '*-json.log' -printf '%s\n' 2>/dev/null | awk '{s+=$1}END{printf "%.1fG",s/1e9}')"
echo "NOT: R13 önbellek: apt $(D /var/cache/apt | cut -f1) · pip $(D /root/.cache | cut -f1) · /tmp $(D /tmp | cut -f1) · eski paket klasörleri $(ls -d /tmp/aesun_paket_* 2>/dev/null | wc -l)"
echo "NOT: R14 yedek: yerel restic $( [ -d /var/yedek/restic ] && D /var/yedek/restic | cut -f1 || echo yok) · dump $(D /var/yedek/dump | cut -f1) · zamanlayıcı $(systemctl is-active aesun-yedek.timer 2>/dev/null) sonraki $(systemctl list-timers aesun-yedek.timer --no-legend 2>/dev/null | awk '{print $1" "$2" "$3}')"
echo "NOT: R15 yedek durumu: $(python3 -c "import json;d=json.load(open('/opt/aesun/yedek/durum.json'));print({k:d[k] for k in list(d)[:8]})" 2>/dev/null | cut -c1-400)"
echo "NOT: R16 yedek hedefi: $(grep -oE 'RESTIC_REPOSITORY=[^ ;]+' /opt/aesun/yedek/yedekle.sh 2>/dev/null | head -2 | t) · son satırlar: $(tail -3 /var/log/aesun-yedek.log 2>/dev/null | cut -c1-140 | t)"
echo "NOT: R17 Drive taşıma son: $(tail -3 /var/log/aesun-drive-tasi.log 2>/dev/null | cut -c1-120 | t)"
echo "NOT: R18 büyük dosyalar: $(timeout 240 find / -xdev -type f -size +1G -printf '%s %p\n' 2>/dev/null | sort -rn | head -12 | awk '{printf "%s %.1fG;", $2, $1/1e9}')"
echo "NOT: R19 genişletilebilir mi: $(lsblk -b -dn -o NAME,SIZE,TYPE 2>/dev/null | awk '$3=="disk"{printf "%s %.0fG;", $1, $2/1e9}') · bölüm: $(lsblk -n -o NAME,SIZE,MOUNTPOINT 2>/dev/null | grep -E ' /$' | tr -s ' ')"
exit 0
