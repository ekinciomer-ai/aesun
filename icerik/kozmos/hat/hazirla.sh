#!/bin/bash
# Kozmos Lab günlük üretim ortamı: araçlar + /mnt/project-files yolları (betikler bu yolları bekler).
# Kullanım: bash icerik/kozmos/hat/hazirla.sh   (depo kökünden)
set -e
H=$(cd "$(dirname "$0")" && pwd)
bag(){ # $1 hedef yol (betiklerin beklediği), $2 depodaki kopya
  if [ ! -e "$1" ]; then mkdir -p "$(dirname "$1")"; ln -s "$2" "$1"; echo "bağlandı: $1"; fi; }
bag /mnt/project-files/testit3d/kaynak "$H/cizim/kaynak"
bag /mnt/project-files/testit3d/video "$H/cizim/video"
mkdir -p /mnt/project-files/testit3d/kareler /mnt/project-files/testit3d/kareler_en 2>/dev/null || true
bag /mnt/project-files/ascii-video/kaynak "$H/ascii"
bag /mnt/project-files/how-its-wired/kaynak "$H/devre"
bag /mnt/project-files/so-thats-how/kodla_3d "$H/nasil"
python3 -c "import bpy" 2>/dev/null || pip install -q bpy || echo "UYARI: bpy kurulamadı (Aslında Nasıl Çalışır render'ı yapılamaz)"
python3 -c "import numpy, PIL" || pip install -q numpy pillow
[ -d /opt/node22/lib/node_modules/playwright ] || npm i -g playwright >/dev/null
[ -x /usr/bin/google-chrome ] || echo "UYARI: google-chrome yok (Çizim Seti / Devre Atölyesi sayfa çekimi için gerekli)"
ls /usr/share/fonts/opentype/inter/InterDisplay-Bold.otf >/dev/null 2>&1 || echo "UYARI: Inter yazı tipi yok"
echo hazır
