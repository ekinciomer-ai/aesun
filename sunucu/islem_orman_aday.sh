#!/bin/bash
# Kozmos Lab · Türkiye ormanları: Pixabay klip adayları ve küçük resim panoları. YAYINLAMAZ, yalnız arar.
# Çıktı: /opt/tampon/disari/orman_aday.tgz (GitHub artifact). Anahtar ekrana/günlüğe basılmaz.
set -u
KOK=/opt/tampon/orman/aday; rm -rf $KOK; mkdir -p $KOK /opt/tampon/disari
df -h / | tail -1 | awk '{print "NOT: disk " $5 " dolu, boş " $4}'
command -v fc-list >/dev/null && fc-list | grep -qi dejavu || { apt-get install -y -qq fonts-dejavu-core >/dev/null 2>&1 && echo "NOT: font kuruldu"; }
PIX=$(/opt/aesun/kasa_coz.sh pixabay_anahtari 2>/dev/null || true)
[ -n "$PIX" ] || { echo "NOT: HATA pixabay anahtarı kasada yok"; exit 1; }
export PIX KOK
python3 sunucu/orman/aday.py sunucu/orman/aday_sorgu.json || { echo "NOT: HATA aday betiği"; exit 1; }
tar czf /opt/tampon/disari/orman_aday.tgz -C $KOK pano && echo "NOT: panolar hazır $(ls $KOK/pano/*.jpg | wc -l)"
rm -rf $KOK/k_*
