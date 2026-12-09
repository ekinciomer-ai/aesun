#!/bin/bash
# Kozmos Lab 8-Bit Bilim (8 video): sunucuya koyar, Yükleme Yöneticisi havuzuna teslim eder, planlar, Ömer'in sohbetteki onayını yalnız bu 8 koda uygular.
set -u
install -m 755 sunucu/havuz/yonetici.py /opt/aesun/havuz/yonetici.py
mkdir -p /opt/aesun/video_bekleyen
Y=/opt/aesun/havuz/yonetici.py
for kod in KZ_8BIT_01_GUNES KZ_8BIT_02_AY KZ_8BIT_03_RUZGAR KZ_8BIT_04_KUMANDA KZ_8BIT_05_HGS KZ_8BIT_06_ARI KZ_8BIT_07_YEMEK_UYKU KZ_8BIT_08_SIVILCE; do
  install -m 644 "sunucu/havuz/gelen/${kod}.mp4" "/opt/aesun/video_bekleyen/${kod}_kaynak.mp4" || { echo "NOT: HATA ${kod} kopyalanamadı"; continue; }
  timeout 360 python3 $Y teslim "sunucu/havuz/teslim/${kod}.json" 2>&1 | grep -E "NOT:|${kod}" | cut -c1-220
done
timeout 120 python3 $Y planla 2>&1 | grep -E "KZ_8BIT|PLAN" | head -12
for kod in KZ_8BIT_01_GUNES KZ_8BIT_02_AY KZ_8BIT_03_RUZGAR KZ_8BIT_04_KUMANDA KZ_8BIT_05_HGS KZ_8BIT_06_ARI KZ_8BIT_07_YEMEK_UYKU KZ_8BIT_08_SIVILCE; do
  python3 $Y onay "$kod" evet "Ömer 09.12.2026 sohbette onayladı" 2>&1 | cut -c1-200
done
python3 $Y planla >/dev/null 2>&1
python3 $Y yonlendir 2>&1 | grep -E "KZ_8BIT|NOT:" | cut -c1-200 | head -30
python3 $Y durum --json 2>/dev/null | python3 -c "import sys,json
try:
  j=json.loads(sys.stdin.read()); L=j if isinstance(j,list) else j.get('videolar',[])
  for x in L:
    if str(x.get('kod','')).startswith('KZ_8BIT'): print('NOT: durum', x.get('kod'), x.get('durum'), x.get('plan') or x.get('yayin_zamani'))
except Exception as e: print('NOT: durum okunamadı', str(e)[:80])"
