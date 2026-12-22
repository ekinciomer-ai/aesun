#!/bin/bash
# Tarım Lab (TL_TR) · TL_01_YER_FISTIGI: kanal bağlıysa Yükleme Yöneticisi'ne teslim eder, Ömer'in 22.12.2026 08:20 sohbet onayını işler ve planlar.
# Kanal bağlı değilse hiçbir şey yapmaz, yalnız durumu yazar.
set -u
Y=/opt/aesun/havuz/yonetici.py; K=TL_01_YER_FISTIGI
python3 - <<'PY' || exit 0
import json, os, sys
f = "/opt/aesun/youtube/kanal_kod.json"; d = json.load(open(f, encoding="utf-8")) if os.path.exists(f) else {}
print("NOT: bağlı yeni kanal kodları:", ", ".join(sorted(d)) or "yok")
if "TL_TR" not in d: print("NOT: TL_TR henüz bağlı değil, teslim yapılmadı"); sys.exit(1)
PY
mkdir -p /opt/aesun/video_bekleyen
install -m 644 "sunucu/havuz/gelen/$K.mp4" "/opt/aesun/video_bekleyen/${K}_kaynak.mp4" || { echo "NOT: HATA video kopyalanamadı"; exit 1; }
python3 $Y teslim "sunucu/havuz/teslim/$K.json" | sed 's/^/NOT: /' | cut -c1-400
python3 $Y onay $K evet "Ömer sohbette onayladı 22.12.2026 08:20: 'evet hazırla ve yayınla'" | sed 's/^/NOT: /' | cut -c1-400
python3 $Y planla | grep TL_ | sed 's/^/NOT: /'
python3 $Y durum 2>/dev/null | grep TL_ | sed 's/^/NOT: /' | head
