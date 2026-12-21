#!/bin/bash
# Tarım Teknik #1: Pixabay klip adayları ve küçük resim panoları. YAYINLAMAZ, yalnız arar. Anahtar günlüğe basılmaz.
# Panolar /opt/tampon/tt01/aday/pano altında kalır; tarim_teknik.yml (adim=aday_al) bunları "tt01-calisma" dalına koyar.
set -u
KOK=/opt/tampon/tt01/aday; rm -rf $KOK; mkdir -p $KOK
df -h / | tail -1 | awk '{print "NOT: disk " $5 " dolu, boş " $4}'
PIX=$(/opt/aesun/kasa_coz.sh pixabay_anahtari 2>/dev/null || true)
[ -n "$PIX" ] || { echo "NOT: HATA pixabay anahtarı kasada yok"; exit 1; }
export PIX KOK
python3 sunucu/orman/aday.py sunucu/tarim_teknik/aday_sorgu_tt01.json || { echo "NOT: HATA aday betiği"; exit 1; }
echo "NOT: panolar hazır $(ls $KOK/pano/*.jpg | wc -l)"
rm -rf $KOK/k_*
