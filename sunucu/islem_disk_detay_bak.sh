#!/bin/bash
# Yalnız okur: diskte geri kazanılabilecek yerin ayrıntısı.
echo "NOT: disk boş $(df -h / | tail -1 | awk '{print $4" ("$5" dolu)"}')"
echo "NOT: duran kapsayıcılar: $(docker ps -a --filter status=exited --filter status=created --format '{{.Names}}|{{.Image}}|{{.Status}}' | tr '\n' ';' | cut -c1-900)"
echo "NOT: en büyük imajlar: $(docker images --format '{{.Size}} {{.Repository}}:{{.Tag}}' | sort -rh | head -14 | tr '\n' ';')"
echo "NOT: imaj kullanan kapsayıcı sayısı: $(for i in $(docker images --format '{{.Repository}}:{{.Tag}}' | head -60); do n=$(docker ps -a --filter ancestor=$i -q | wc -l); r=$(docker ps --filter ancestor=$i -q | wc -l); echo "$i=$r/$n"; done | tr '\n' ' ' | cut -c1-1200)"
echo "NOT: /opt/aesun: $(du -xsh /opt/aesun/* 2>/dev/null | sort -rh | head -10 | awk '{print $2" "$1}' | tr '\n' ';')"
echo "NOT: /opt/aesun 2. seviye: $(du -xh --max-depth=2 /opt/aesun 2>/dev/null | sort -rh | sed -n '2,12p' | awk '{print $2" "$1}' | tr '\n' ';')"
echo "NOT: /opt/cutkoda: $(du -xsh /opt/cutkoda/* 2>/dev/null | sort -rh | head -6 | awk '{print $2" "$1}' | tr '\n' ';')"
echo "NOT: /var/lib: $(du -xsh /var/lib/* 2>/dev/null | sort -rh | head -5 | awk '{print $2" "$1}' | tr '\n' ';')"
echo "NOT: /root: $(du -xsh /root/* /root/.[a-z]* 2>/dev/null | sort -rh | head -6 | awk '{print $2" "$1}' | tr '\n' ';')"
echo "NOT: /tmp: $(du -xsh /tmp/* 2>/dev/null | sort -rh | head -5 | awk '{print $2" "$1}' | tr '\n' ';')"
echo "NOT: tampon son kullanım (gün): $(for d in /opt/tampon/*/; do echo "$(basename $d)=$(( ($(date +%s)-$(find $d -xdev -type f -printf '%T@\n' 2>/dev/null | sort -n | tail -1 | cut -d. -f1))/86400 ))g/$(du -sh $d | cut -f1)"; done | tr '\n' ' ')"
echo "NOT: restic kopyalar: $(RESTIC_REPOSITORY=/var/yedek/restic RESTIC_PASSWORD_FILE=/opt/aesun/sir/restic.pass timeout 120 restic snapshots --compact 2>/dev/null | tail -3 | tr '\n' ' ' | cut -c1-300)"
