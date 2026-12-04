#!/bin/bash
# salt okunur: Murat denemesi kayıtları
for f in /opt/tampon/insan/kur36.log /opt/tampon/insan/murat.log; do echo "NOT: === $(basename $f)"; grep -v '^$' $f | tail -14 | cut -c1-230 | sed 's/^/NOT: /'; done
ls /root/.config/blender/3.6/scripts/addons 2>/dev/null | head | sed 's/^/NOT: addon /'
