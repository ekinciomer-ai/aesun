#!/bin/bash
# EÇED PTD koordinat çıkarıcı (yalnız okur): Drive'daki PTD PDF'lerini sırayla indirir, proje alanı
# köşe koordinatlarını çıkarır, PDF'i hemen siler. Sonuç /opt/aesun/eced/koord.json; günlüğe sıkıştırılmış verilir.
set -u
D=/opt/aesun/eced; C=/opt/aesun/drive/rclone_oku.conf
mkdir -p $D/tmp
[ -f $C ] || { echo "NOT: HATA rclone ayarı yok"; exit 1; }
command -v pdftotext >/dev/null || { DEBIAN_FRONTEND=noninteractive apt-get install -y -qq poppler-utils >/dev/null 2>&1; }
command -v pdftotext >/dev/null || { echo "NOT: HATA pdftotext kurulamadı"; exit 1; }
timeout 300 rclone --config $C --drive-root-folder-id 1KTwZCXwoPmq_4TYjcJwYdZiQf2iFAzKk lsjson gdrive: --files-only > $D/liste.json 2>/tmp/eced_ls.err || { echo "NOT: HATA Drive klasörü okunamadı: $(head -c 200 /tmp/eced_ls.err)"; exit 1; }
echo "NOT: Drive klasöründe $(python3 -c "import json;print(len(json.load(open('$D/liste.json'))))") dosya; disk boş $(df -h / | tail -1 | awk '{print $4}')"
SURE=${SURE:-2400} python3 sunucu/eced_koord.py $D
python3 - <<'P'
import json,gzip,base64
k=json.load(open('/opt/aesun/eced/koord.json'))
o={v['id']:{'a':a.split('_',1)[-1].rsplit('_',1)[0],'m':v['merkez'],'n':v.get('nokta',[])} for a,v in k.items() if v.get('merkez')}
b=base64.b64encode(gzip.compress(json.dumps(o,separators=(',',':')).encode())).decode()
for i in range(0,len(b),3000): print('KOORD64:'+b[i:i+3000])
P
