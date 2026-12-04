#!/bin/bash
# Hayatta Kalma · tampon: Blender + MPFB (MakeHuman, varlıklar CC0) kurulumu ve keşfi. Yalnız /opt/tampon altına yazar.
set -u
T=/opt/tampon/insan; B=/opt/tampon/blender; mkdir -p $T; cd $T
if [ ! -x $B/blender ]; then
  V=4.5.0; curl -s -L --max-time 900 -o /tmp/bl.tar.xz https://download.blender.org/release/Blender4.5/blender-$V-linux-x64.tar.xz || { echo "NOT: HATA Blender indirilemedi"; exit 1; }
  mkdir -p $B && tar xJf /tmp/bl.tar.xz -C $B --strip-components=1 && rm -f /tmp/bl.tar.xz
fi
echo "NOT: $($B/blender --version 2>/dev/null | head -1)"
ls -la $T | head -20 | sed 's/^/NOT: tampon /'
# MPFB eklentisi (GPL kod, CC0 varlık): resmi eklenti deposundan
if [ ! -f $T/mpfb.zip ]; then
  for u in "https://extensions.blender.org/download/sha256:/add-ons/mpfb/" "https://api.github.com/repos/makehumancommunity/mpfb2/releases/latest"; do echo "NOT: deneme $u"; done
  J=$(curl -sL -m 60 "https://extensions.blender.org/api/v1/extensions/?id=mpfb" 2>/dev/null | head -c 3000)
  echo "NOT: api $(echo "$J" | head -c 300)"
  U=$(echo "$J" | grep -oE '"archive_url": *"[^"]+"' | head -1 | sed 's/.*"\(http[^"]*\)"/\1/')
  [ -z "$U" ] && U=$(curl -sL -m 60 https://api.github.com/repos/makehumancommunity/mpfb2/releases/latest | grep -oE '"browser_download_url": *"[^"]+\.zip"' | head -1 | sed 's/.*"\(http[^"]*\)"/\1/')
  echo "NOT: mpfb adres $U"
  [ -n "$U" ] && curl -sL -m 600 -o $T/mpfb.zip "$U"
fi
echo "NOT: mpfb.zip $(du -h $T/mpfb.zip 2>/dev/null | cut -f1)"
$B/blender -b --command extension install-file -r user_default -e $T/mpfb.zip > $T/kur.log 2>&1; tail -3 $T/kur.log | sed 's/^/NOT: kur /'
cat > $T/kesif.py <<'PY'
import bpy, os, glob, inspect
try:
    import addon_utils
    mods=[m.__name__ for m in addon_utils.modules() if 'mpfb' in m.__name__.lower()]
    print("NOT: eklenti", mods)
    for m in mods: addon_utils.enable(m, default_set=True)
    import importlib; mp=importlib.import_module(mods[0])
    from importlib import import_module
    base=mods[0]
    HS=import_module(base+'.services.humanservice').HumanService
    print("NOT: HumanService", [n for n in dir(HS) if not n.startswith('_')][:60])
    LS=import_module(base+'.services.locationservice').LocationService
    print("NOT: veri dizini", LS.get_user_data(), "|", LS.get_mpfb_data())
except Exception as e:
    import traceback; print("NOT: HATA", repr(e)); traceback.print_exc()
PY
timeout 600 $B/blender -b --python-exit-code 1 -P $T/kesif.py > $T/kesif.log 2>&1; grep '^NOT:' $T/kesif.log | head -30; grep -i error $T/kesif.log | head -5 | sed 's/^/NOT: log /'
ls $T/*.zip 2>/dev/null | sed 's/^/NOT: zip /'
for z in $T/*.zip; do case "$z" in *mpfb*) continue;; esac; unzip -l "$z" | awk '{print $4}' | cut -d/ -f1-2 | sort -u | head -20 | sed "s|^|NOT: $(basename $z) |"; done
