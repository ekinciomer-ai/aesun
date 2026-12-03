#!/bin/bash
# Kitap Arşivi durumu (salt okunur)
tail -n 15 /var/log/aesun-kitap.log 2>/dev/null | grep '^NOT:'
echo "NOT: zamanlayıcı: $(systemctl list-timers aesun-kitap.timer --no-legend | awk '{print $1,$2,$3}')"
for a in ekitapligim_eposta ekitapligim_sifre; do /opt/aesun/kasa_coz.sh $a >/dev/null 2>&1 && echo "NOT: kasa $a: girildi" || echo "NOT: kasa $a: bekleniyor"; done
