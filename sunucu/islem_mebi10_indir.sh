#!/bin/bash
# MEB OGM Materyal · 10. sınıf "Bireysel Öğrenme Etkinlikleri" kitaplarını (resmî, ücretsiz PDF) sunucuya indirir.
# Hedef: /opt/aesun/egitim/mebi10/<Ders>.pdf  · Var olan ve boyutu tutan dosya yeniden indirilmez; yarım iniş eski dosyanın üstüne yazmaz.
set -uo pipefail
H=/opt/aesun/egitim/mebi10
mkdir -p "$H"
K=https://ogm-large-cdn.eba.gov.tr/materyal/Etkilesimlikitap
while read -r ad id; do
  [ -z "$ad" ] && continue
  u="$K/$id/pdf.pdf"; f="$H/$ad.pdf"
  uz=$(curl -sIL -m 30 "$u" | tr -d '\r' | awk 'tolower($1)=="content-length:"{v=$2} END{print v+0}')
  if [ -s "$f" ] && [ "$uz" -gt 0 ] && [ "$(stat -c %s "$f")" = "$uz" ]; then echo "NOT: $ad zaten var ($((uz/1048576)) MB)"; continue; fi
  if curl -sfL --retry 3 --retry-delay 5 -m 900 -o "$f.part" "$u" && head -c 5 "$f.part" | grep -q '%PDF'; then
    mv -f "$f.part" "$f"; echo "NOT: $ad indirildi ($(( $(stat -c %s "$f") / 1048576 )) MB)"
  else
    rm -f "$f.part"; echo "NOT: HATA $ad indirilemedi"
  fi
done <<'LISTE'
Biyoloji f0ba1b7f-3a68-4dbc-bcb2-fb166a439502
Cografya 8ecb7554-c04d-4a11-8d76-337c0b627788
Din_Kulturu 13e0f9bd-eb6c-4a65-a716-3cd64823b77a
Felsefe d3e154c8-4e3f-44c6-adb0-ba71c681b5b4
Fizik 1360c7fc-98ad-4178-9dcc-92256be6a755
Ingilizce a4fa006d-4380-4c45-a1f7-f175c7707b85
Kimya ece54038-a54d-465d-84bd-be6dfd786a4b
Matematik d909ccf0-014b-40d1-a7d5-581170663b47
Tarih a245cea9-bb96-4e02-9ce3-0c733c7ac18b
Turk_Dili_ve_Edebiyati 86714090-c7d9-4b8f-af05-ebcd508d76fc
LISTE
echo "NOT: klasör toplamı $(du -sh "$H" | cut -f1) · $(ls "$H"/*.pdf 2>/dev/null | wc -l) kitap"
