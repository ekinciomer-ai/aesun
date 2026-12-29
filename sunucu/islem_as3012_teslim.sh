#!/bin/bash
# Antik Stüdyo 30.12 (4 Short): GitHub koşucuları doluyken yerelde kaydedilen videolar depodan (sunucu/video_tasima) sunucuya taşınır,
# sonra 4 kart havuza teslim edilir (onay_bekliyor). Yayın Ömer onayıyla.
set -u
mkdir -p /opt/aesun/video_bekleyen
for c in MARGARIN1869 SAKSAGAN1869 COOK1768 TRANSFER1905; do
  [ -f sunucu/video_tasima/${c}_TR.mp4 ] && install -m 644 sunucu/video_tasima/${c}_TR.mp4 /opt/aesun/video_bekleyen/${c}_TR.mp4
  [ -f /opt/aesun/video_bekleyen/${c}_TR.mp4 ] || { echo "NOT: HATA ${c}_TR.mp4 yok"; continue; }
  ffprobe -v error -show_entries stream=width,height -of csv=p=0 /opt/aesun/video_bekleyen/${c}_TR.mp4 | head -1 | sed "s/^/NOT: ${c} çözünürlük /"
done
install -m 755 sunucu/havuz/yonetici.py /opt/aesun/havuz/yonetici.py
for k in AS_GT_MARGARIN1869 AS_TB_SAKSAGAN1869 AS_GT_COOK1768 AS_SP_TRANSFER1905; do
  echo "NOT: --- $k"; python3 /opt/aesun/havuz/yonetici.py teslim sunucu/havuz/teslim/$k.json
done
