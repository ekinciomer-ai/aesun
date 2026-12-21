#!/bin/bash
# Ömer onayı 21.12.2026 "SİL": /root/tts (28 Ekim Kokoro ses denemesi kalıntısı; pip önbelleği, HF modelleri, onnx) kalıcı silinir. Hiçbir sistem kullanmıyor (roottts_bak).
set -u
echo "NOT: önce boş yer $(df -h / | awk 'NR==2{print $4" ("$5" dolu)"}')"
[ -d /root/tts ] && rm -rf --one-file-system /root/tts && echo "NOT: /root/tts silindi"
echo "NOT: sonra boş yer $(df -h / | awk 'NR==2{print $4" ("$5" dolu)"}')"
tail -2 /var/log/aesun-yedek-seyrelt.log 2>/dev/null | sed 's/^/NOT: yedek seyreltme /'
python3 -c "import json;d=json.load(open('/opt/aesun/havuz/havuz.json'));v=d.get('videolar',d) if isinstance(d,dict) else d;import sys
for x in (v.values() if isinstance(v,dict) else v):
  if isinstance(x,dict) and x.get('kod')=='NY_SIRA_01_YUKSEK': print('NOT: havuz', x.get('kod'), x.get('durum'))" 2>/dev/null
exit 0
