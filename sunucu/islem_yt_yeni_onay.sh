#!/bin/bash
# Yeni YouTube kanalı bağlama, aşama 1: YouTube izin adresi ve sunucunun açık anahtarı yazılır (sır yok).
# Aşama 2 mevcut islem_yt_kur.sh ile: sunucu/yt/kod.sifreli → yenileme anahtarı → /opt/aesun/youtube/kanallar/<kanal>.json
set -u
I=/opt/aesun/youtube/istemci.json; A=/opt/aesun/sir/ozel.pem
python3 - "$I" <<'PY'
import json,sys,urllib.parse
c=json.load(open(sys.argv[1]))
sc="https://www.googleapis.com/auth/youtube.upload https://www.googleapis.com/auth/youtube https://www.googleapis.com/auth/youtube.force-ssl"
q={"client_id":c["client_id"],"redirect_uri":"http://127.0.0.1:8765","response_type":"code","scope":sc,"access_type":"offline","prompt":"consent select_account"}
print("NOT: ONAY_ADRESI https://accounts.google.com/o/oauth2/v2/auth?"+urllib.parse.urlencode(q))
PY
echo "NOT: ACIK $(openssl pkey -in $A -pubout 2>/dev/null | grep -v -- '-----' | tr -d '\n')"
ls /opt/aesun/youtube/kanallar | wc -l | sed 's/^/NOT: bağlı kanal dosyası sayısı /'
