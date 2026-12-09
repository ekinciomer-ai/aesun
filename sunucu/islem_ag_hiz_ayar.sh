#!/bin/bash
# Ağ hızı (Ömer onayı 9 Ara 2026, "YAP"): Caddy HTTP/3 (QUIC) için UDP tamponları küçük → indirme ~130 KB/s'de kalıyordu.
# quic-go'nun önerdiği değerler (7,5 MB) kalıcı yazılır; TCP için BBR. Geri alma: /etc/sysctl.d/90-aesun-ag.conf silinip sysctl --system.
set -u
echo "NOT: önce: rmem_max=$(sysctl -n net.core.rmem_max) wmem_max=$(sysctl -n net.core.wmem_max) cc=$(sysctl -n net.ipv4.tcp_congestion_control) qdisc=$(sysctl -n net.core.default_qdisc) · yük $(cut -d' ' -f1-3 /proc/loadavg)"
cat > /etc/sysctl.d/90-aesun-ag.conf <<C
net.core.rmem_max=7500000
net.core.wmem_max=7500000
net.core.default_qdisc=fq
net.ipv4.tcp_congestion_control=bbr
C
modprobe tcp_bbr 2>/dev/null
sysctl -p /etc/sysctl.d/90-aesun-ag.conf >/dev/null 2>&1
echo "NOT: sonra: rmem_max=$(sysctl -n net.core.rmem_max) wmem_max=$(sysctl -n net.core.wmem_max) cc=$(sysctl -n net.ipv4.tcp_congestion_control) qdisc=$(sysctl -n net.core.default_qdisc)"
docker restart ck-caddy >/dev/null && sleep 5
echo "NOT: caddy: $(docker ps --filter name=ck-caddy --format '{{.Status}}') · udp tampon uyarısı: $(docker logs --since 1m ck-caddy 2>&1 | grep -ci 'buffer size')"
for i in 1 2 3 4 5 6; do curl -s -o /dev/null --max-time 8 https://portal.aksarayenerji.net/ && break; sleep 5; done
echo "NOT: siteler: cutkoda $(curl -s -o /dev/null -w '%{http_code}' --max-time 10 https://cutkoda.com/) · api $(curl -s -o /dev/null -w '%{http_code}' --max-time 10 https://api.aksarayenerji.net/v1/saglik) · portal $(curl -s -o /dev/null -w '%{http_code}' --max-time 10 https://portal.aksarayenerji.net/) · 3d $(curl -s -o /dev/null -w '%{http_code}' --max-time 10 https://3dmodel.$(curl -s4 --max-time 5 https://api.ipify.org | tr . -).sslip.io/)"
