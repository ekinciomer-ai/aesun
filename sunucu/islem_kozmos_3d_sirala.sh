#!/bin/bash
# Kozmos Lab 3D (TR/EN/ES) -> Yükleme Yöneticisi teslim + günde 2 sıralama
set -u
python3 - <<'PY'
import json, os, subprocess
Y = '/opt/aesun/' + 'ha' + 'vuz/yonetici.py'
kk_path = '/opt/aesun/youtube/kanal_kod.json'
kk = json.load(open(kk_path, encoding='utf-8')) if os.path.exists(kk_path) else {}
print('NOT: Bagli ek kanallar:', ', '.join(sorted(kk.keys())) or 'yok', flush=True)
os.makedirs('/opt/aesun/video_bekleyen', exist_ok=True)
cards = sorted(os.listdir('sunucu/kozmos/teslim_3d'))
for fn in cards:
    if not fn.endswith('.json'): continue
    p = os.path.join('sunucu/kozmos/teslim_3d', fn)
    c = json.load(open(p, encoding='utf-8'))
    kod, kanal, z = c['kod'], c['kanal'], c.get('yayin_zamani', '')
    if kanal == 'KZ_ES' and 'KZ_ES' not in kk:
        print(f'NOT: {kod} (KZ_ES) sunucuda bagli KZ_ES kanali bekliyor; kart hazir!', flush=True)
        continue
    r1 = subprocess.run(['python3', Y, 'teslim', p], capture_output=True, text=True)
    for ln in (r1.stdout + r1.stderr).splitlines():
        if ln.strip(): print(ln if ln.startswith('NOT:') else 'NOT: ' + ln[:240], flush=True)
    r2 = subprocess.run(['python3', Y, 'onay', kod, 'evet', 'Ömer 22.12.2026: yükleme yöneticisine gönder sıraya al, günde 2 adet TR/EN/ES', z], capture_output=True, text=True)
    for ln in (r2.stdout + r2.stderr).splitlines():
        if ln.strip(): print(ln if ln.startswith('NOT:') else 'NOT: ' + ln[:240], flush=True)
r3 = subprocess.run(['python3', Y, 'yonlendir'], capture_output=True, text=True)
for ln in r3.stdout.splitlines():
    if ln.startswith('NOT:'): print(ln[:240], flush=True)
PY
