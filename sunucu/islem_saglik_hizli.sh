#!/bin/bash
# SALT OKUMA, hızlı (her komut zaman sınırlı): sunucu yükü, docker, kilitler, aesun kapsayıcıları. Sır yazdırmaz.
t(){ timeout "$1" bash -c "$2" 2>&1 | head -c 600 | tr '\n' '|'; }
echo "NOT: bağlandı $(date '+%H:%M:%S') · up: $(uptime -p) · yük: $(cut -d' ' -f1-3 /proc/loadavg) · çekirdek: $(nproc)"
echo "NOT: bellek: $(free -m | awk '/Mem/{print $3"/"$2" MB"}') · takas: $(free -m | awk '/Swap/{print $3"/"$2" MB"}') · disk /: $(df -h / | awk 'NR==2{print $5" dolu, "$4" boş"}')"
echo "NOT: docker ps: $(t 20 "docker ps --format '{{.Names}} {{.Status}}' | grep -E 'aesun|caddy' ")"
echo "NOT: docker info yanıt: $(t 15 'docker info --format {{.ServerVersion}}')"
echo "NOT: islem kilidi tutan: $(t 10 'fuser -v /var/lock/aesun_islem.lock 2>&1 | tail -n +2')"
echo "NOT: islem kilidini bekleyen/çalışan betikler: $(t 10 "ps -eo pid,etime,args | grep -E 'islem_|flock|aesun_paket' | grep -v grep | cut -c1-140")"
echo "NOT: en çok CPU: $(t 10 "ps -eo pid,pcpu,pmem,etime,comm --sort=-pcpu | head -8")"
echo "NOT: D durumundaki süreçler: $(t 10 "ps -eo pid,stat,etime,comm | awk '\$2 ~ /D/' | head -10")"
echo "NOT: api günlüğü: $(t 15 'docker logs --since 10m aesun-api 2>&1 | tail -4 | cut -c1-160')"
echo "NOT: isler günlüğü: $(t 15 'docker logs --since 30m aesun-isler 2>&1 | tail -6 | cut -c1-160')"
echo "NOT: bekçi günlüğü: $(t 5 'tail -4 /opt/aesun/bekci.log | cut -c1-160')"
