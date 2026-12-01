#!/bin/bash
# EÇED PTD koordinat işi için AYRI, yalnız okuma (drive.readonly) Drive bağlantısı. Mevcut yedek bağlantısına dokunmaz.
# Aşama 1 (kod yoksa): onay adresi ve sunucunun açık anahtarı yazılır.
# Aşama 2 (sunucu/drive/eced_kod.sifreli varsa): kod belirtece çevrilir, /opt/aesun/drive/rclone_oku.conf yazılır (yalnız root okur).
set -u
D=/opt/aesun/drive; mkdir -p $D; chmod 700 $D
I=/opt/aesun/youtube/istemci.json; A=/opt/aesun/sir/ozel.pem; K=sunucu/drive/eced_kod.sifreli
SC="https://www.googleapis.com/auth/drive.readonly"
if [ ! -f $D/rclone_oku.conf ] && [ ! -f $K ]; then
  python3 - "$I" "$SC" <<'PY'
import json,sys,urllib.parse
c=json.load(open(sys.argv[1]))
q={"client_id":c["client_id"],"redirect_uri":"http://127.0.0.1:8765","response_type":"code","scope":sys.argv[2],"access_type":"offline","prompt":"consent"}
print("NOT: ONAY_ADRESI https://accounts.google.com/o/oauth2/v2/auth?"+urllib.parse.urlencode(q))
PY
  echo "NOT: ACIK $(openssl pkey -in $A -pubout 2>/dev/null | grep -v -- '-----' | tr -d '\n')"
  exit 0
fi
if [ ! -f $D/rclone_oku.conf ]; then
python3 - "$K" "$D/kod_oku.txt" "$A" <<'PY0'
import base64, json, subprocess, sys, tempfile, os
d = json.load(open(sys.argv[1])); out, key = sys.argv[2], sys.argv[3]
with tempfile.TemporaryDirectory() as t:
    open(t+"/ak","wb").write(base64.b64decode(d["ak"])); open(t+"/ct","wb").write(base64.b64decode(d["ct"]))
    subprocess.run(["openssl","pkeyutl","-decrypt","-inkey",key,"-pkeyopt","rsa_padding_mode:oaep","-pkeyopt","rsa_oaep_md:sha256","-in",t+"/ak","-out",t+"/k"],check=True)
    k = open(t+"/k","rb").read().hex()
    subprocess.run(["openssl","enc","-d","-aes-256-cbc","-K",k,"-iv",d["iv"],"-in",t+"/ct","-out",out],check=True)
os.chmod(out, 0o600)
PY0
python3 - "$I" "$D" <<'PY'
import json,sys,urllib.request,urllib.parse,urllib.error,datetime
I,D=sys.argv[1],sys.argv[2]; c=json.load(open(I)); kod=open(D+"/kod_oku.txt").read().strip()
b=urllib.parse.urlencode({"code":kod,"client_id":c["client_id"],"client_secret":c["client_secret"],"redirect_uri":"http://127.0.0.1:8765","grant_type":"authorization_code"}).encode()
try: tok=json.load(urllib.request.urlopen(urllib.request.Request("https://oauth2.googleapis.com/token",data=b),timeout=30))
except urllib.error.HTTPError as e: raise SystemExit("NOT: HATA kod belirtece çevrilemedi: %s %s"%(e.code,e.read().decode()[:120]))
son=(datetime.datetime.utcnow()+datetime.timedelta(seconds=tok.get("expires_in",3600))).strftime("%Y-%m-%dT%H:%M:%SZ")
t=json.dumps({"access_token":tok["access_token"],"token_type":"Bearer","refresh_token":tok.get("refresh_token",""),"expiry":son})
open(D+"/rclone_oku.conf","w").write(f"[gdrive]\ntype = drive\nclient_id = {c['client_id']}\nclient_secret = {c['client_secret']}\nscope = drive.readonly\ntoken = {t}\n")
print("NOT: yalnız okuma belirteci alındı · yenileme belirteci:", "var" if tok.get("refresh_token") else "YOK")
PY
rm -f $D/kod_oku.txt; chmod 600 $D/rclone_oku.conf 2>/dev/null
fi
[ -f $D/rclone_oku.conf ] && echo "NOT: EÇED klasöründe görünen dosya: $(timeout 120 rclone --config $D/rclone_oku.conf --drive-root-folder-id 1KTwZCXwoPmq_4TYjcJwYdZiQf2iFAzKk lsf gdrive: 2>/dev/null | wc -l)"
