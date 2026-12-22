#!/bin/bash
# Yeni oturumda hibrit motoru kurar. Kullanım: bash icerik/medeniyet_evleri/motor_hibrit/hazirla.sh [bolum_klasoru]
# Çalışma klasörü sabittir: /home/claude/c (betiklerde yol böyle geçer). Blender: /home/claude/w/bl
set -e
R=$(cd "$(dirname "$0")/.." && pwd); mkdir -p /home/claude/c/{exr,anim,tek} /home/claude/w
cp "$R"/motor_hibrit/*.py /home/claude/c/; cp "$R"/motor_hibrit/zaman_tek_ses.py /home/claude/c/zaman.py
[ -n "$1" ] && cp "$R/$1"/*.py /home/claude/c/ || true
pip install -q --break-system-packages OpenEXR opencv-python-headless numpy scipy pillow 2>&1 | tail -1
[ -x /home/claude/w/bl/bin/python ] || { P=$(command -v python3.13 || command -v python3); $P -m venv /home/claude/w/bl; }
/home/claude/w/bl/bin/python -c "import bpy" 2>/dev/null || /home/claude/w/bl/bin/pip install -q bpy
[ -f /home/claude/c/muzik.mp3 ] || (cd /home/claude/c && python3 muzik_saz.py muzik.wav 90 && ffmpeg -y -v error -i muzik.wav -b:a 192k muzik.mp3)
ls "/usr/share/fonts/truetype/google-fonts/ofl/montserrat/" >/dev/null && echo "yazı tipi var"
/home/claude/w/bl/bin/python -c "import bpy;print('Blender',bpy.app.version_string)"
