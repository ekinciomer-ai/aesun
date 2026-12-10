#!/bin/bash
# Kozmos Lab EN: "T-minus 5… Liftoff!" Short — havuza teslim, planla, Ömer'in sohbet onayı (10.12.2026 19:59 "GÜZEL YAYINLA").
set -u
Y=/opt/aesun/havuz/yonetici.py; K=KZ_EN_UZAY_CIKIS_01
mkdir -p /opt/aesun/video_bekleyen
install -m 644 "sunucu/havuz/gelen/${K}.mp4" "/opt/aesun/video_bekleyen/${K}_kaynak.mp4" || { echo "NOT: HATA kopyalanamadı"; exit 1; }
timeout 360 python3 $Y teslim "sunucu/havuz/teslim/${K}.json" 2>&1 | grep -E "NOT:|${K}|engel|HATA" | cut -c1-250
timeout 120 python3 $Y planla 2>&1 | grep -E "${K}|PLAN" | head -5
python3 $Y onay "$K" evet "Ömer sohbette onayladı 10.12.2026 19:59"
python3 $Y durum 2>/dev/null | grep -E "${K}" | sed 's/^/NOT: /' | head -4
