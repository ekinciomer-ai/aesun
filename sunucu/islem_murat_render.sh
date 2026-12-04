#!/bin/bash
# Hayatta Kalma · tampon: MPFB kur, CC0 varlıkları yerleştir, Murat'ı oluştur ve gece sahnesinde render et; sonucu Drive'a koy.
set -u
P=$(pwd)
T=/opt/tampon/insan; B=/opt/tampon/blender36; O=/opt/tampon/disari/hayatta_kalma; mkdir -p $O; cd $T
[ -f mpfb-2.0.8.zip ] || curl -sL -m 600 -o mpfb-2.0.8.zip https://github.com/makehumancommunity/mpfb2/releases/download/v2.0.8/mpfb-2.0.8.zip
echo "NOT: mpfb zip $(du -h mpfb-2.0.8.zip | cut -f1)"
timeout 300 $B/blender -b --python-expr "import bpy,addon_utils;bpy.ops.preferences.addon_install(filepath='$T/mpfb-2.0.8.zip',overwrite=True);addon_utils.enable('mpfb',default_set=True);bpy.ops.wm.save_userpref();from mpfb.services.locationservice import LocationService as L;print('NOT: USER',L.get_user_data())" > kur36.log 2>&1
grep '^NOT:' kur36.log; grep -iE 'error|traceback' kur36.log | head -4 | sed 's/^/NOT: kur /'
U=$(grep -oP '^NOT: USER \K.*' kur36.log | head -1)
if [ -n "$U" ] && [ ! -d "$U/skins" ]; then mkdir -p "$U" && unzip -qo makehuman_system_assets_cc0.zip -d "$U" && echo "NOT: varlıklar açıldı: $(ls "$U" | tr '\n' ' ')"; fi
cp "$P/sunucu/hayatta_kalma/murat.py" $T/murat.py
ORNEK=${ORNEK:-128} timeout 3000 nice -n 19 $B/blender -b --python-exit-code 1 -P $T/murat.py -- $O/murat_deneme1.png > $T/murat.log 2>&1
grep '^NOT:' $T/murat.log | head -40; grep -iE 'error|traceback' $T/murat.log | grep -v '^NOT' | head -6 | sed 's/^/NOT: log /'
if [ -f $O/murat_deneme1.png ]; then
  rclone --config /opt/aesun/drive/rclone.conf copyto $O/murat_deneme1.png "gdrive:Hayatta Kalma 3D/murat_deneme1.png" && echo "NOT: Drive'a kondu"
fi
