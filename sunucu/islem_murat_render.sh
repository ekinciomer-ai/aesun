#!/bin/bash
# Hayatta Kalma · tampon: MPFB kur, CC0 varlıkları yerleştir, Murat'ı oluştur ve gece sahnesinde render et; sonucu Drive'a koy.
set -u
P=$(pwd)
T=/opt/tampon/insan; B=/opt/tampon/blender36; O=/opt/tampon/disari/hayatta_kalma; mkdir -p $O; cd $T
A=/root/.config/blender/3.6/scripts/addons
# 2.0.8 yanlış (düz) açılmıştı: yalnız o zip'in koyduğu dosyaları temizle
if [ -f mpfb-2.0.8.zip ] && [ -f $A/blender_manifest.toml ]; then unzip -Z1 mpfb-2.0.8.zip | awk -F/ '{print $1}' | sort -u | while read -r x; do [ -n "$x" ] && rm -rf "$A/$x"; done; echo "NOT: hatalı kurulum temizlendi"; fi
[ -f mpfb-2.0-b1.zip ] || curl -sL -m 600 -o mpfb-2.0-b1.zip https://github.com/makehumancommunity/mpfb2/releases/download/v2.0-b1/mpfb-2.0-b1.zip
echo "NOT: zip kökü $(unzip -Z1 mpfb-2.0-b1.zip | awk -F/ '{print $1}' | sort -u | head -3 | tr '\n' ' ')"
mkdir -p $A; rm -rf $A/mpfb
if unzip -Z1 mpfb-2.0-b1.zip | grep -q '^mpfb/'; then unzip -qo mpfb-2.0-b1.zip -d $A; else mkdir -p $A/mpfb && unzip -qo mpfb-2.0-b1.zip -d $A/mpfb; fi
grep -q bl_info $A/mpfb/__init__.py && echo "NOT: mpfb eklentisi yerinde (bl_info var)"
timeout 300 $B/blender -b --python-expr "import addon_utils;addon_utils.enable('mpfb',default_set=True);import bpy;bpy.ops.wm.save_userpref();from mpfb.services.locationservice import LocationService as L;print('NOT: USER',L.get_user_data())" > kur36.log 2>&1
grep '^NOT:' kur36.log; grep -iE 'error|traceback' kur36.log | head -4 | sed 's/^/NOT: kur /'
U=$(grep -oP '^NOT: USER \K.*' kur36.log | head -1)
if [ -n "$U" ] && [ ! -d "$U/skins" ]; then mkdir -p "$U" && unzip -qo makehuman_system_assets_cc0.zip -d "$U" && echo "NOT: varlıklar açıldı: $(ls "$U" | tr '\n' ' ')"; fi
cp "$P/sunucu/hayatta_kalma/murat.py" $T/murat.py
ORNEK=${ORNEK:-128} timeout 3000 nice -n 19 $B/blender -b --python-exit-code 1 -P $T/murat.py -- $O/murat_deneme1.png > $T/murat.log 2>&1
grep '^NOT:' $T/murat.log | head -40; grep -iE 'error|traceback' $T/murat.log | grep -v '^NOT' | head -6 | sed 's/^/NOT: log /'
if [ -f $O/murat_deneme1.png ]; then
  rclone --config /opt/aesun/drive/rclone.conf copyto $O/murat_deneme1.png "gdrive:Hayatta Kalma 3D/murat_deneme1.png" && echo "NOT: Drive'a kondu"
fi
