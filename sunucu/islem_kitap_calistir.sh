#!/bin/bash
# Kitap Arşivi'ni hemen çalıştırır (zamanlayıcıyı beklemeden) ve özetini yazar.
set -u
for a in ekitapligim_eposta ekitapligim_sifre; do
  /opt/aesun/kasa_coz.sh $a >/dev/null 2>&1 || { echo "NOT: HATA kasada $a yok — portal Kasa sayfasından girilmeli"; exit 1; }
done
install -m 700 sunucu/kitap/indir.py /opt/aesun/kitap/indir.py
BIRAK=${BIRAK:-1} timeout 3000 flock -n /var/lock/aesun_kitap.lock python3 /opt/aesun/kitap/indir.py 2>&1 | tee -a /var/log/aesun-kitap.log | grep '^NOT:'
