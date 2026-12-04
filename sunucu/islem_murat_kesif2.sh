#!/bin/bash
# Hayatta Kalma · tampon: işlemci uyumu + Blender 3.6 LTS denemesi + MPFB sürüm listesi. Yalnız /opt/tampon.
set -u
T=/opt/tampon/insan; B=/opt/tampon/blender36; cd $T
F=$(grep -m1 '^flags' /proc/cpuinfo); for x in sse4_1 sse4_2 avx avx2 popcnt; do echo "$F" | grep -qw $x && echo "NOT: cpu $x var" || echo "NOT: cpu $x YOK"; done
echo "NOT: cpu $(grep -m1 'model name' /proc/cpuinfo | cut -d: -f2)"
if [ ! -x $B/blender ]; then
  curl -s -L --max-time 900 -o /tmp/bl36.tar.xz https://download.blender.org/release/Blender3.6/blender-3.6.18-linux-x64.tar.xz && mkdir -p $B && tar xJf /tmp/bl36.tar.xz -C $B --strip-components=1; rm -f /tmp/bl36.tar.xz
fi
timeout 120 $B/blender -b --version 2>&1 | head -3 | sed 's/^/NOT: b36 /'
curl -sL -m 60 https://api.github.com/repos/makehumancommunity/mpfb2/releases | grep -oE '"(tag_name|browser_download_url)": *"[^"]+"' | head -12 | sed 's/^/NOT: rel /'
curl -sL -m 60 https://api.github.com/repos/makehumancommunity/mpfb2/tags | grep -oE '"name": *"[^"]+"' | head -8 | sed 's/^/NOT: tag /'
rm -f $T/mpfb.zip
