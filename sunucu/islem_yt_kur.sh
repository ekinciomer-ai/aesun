#!/bin/bash
# YouTube bağlantısı (Kanal Yönetim uygulaması). Sırlar depoda yalnız şifreli durur; çözülmüş hali yalnız sunucuda root'a özeldir.
#  1) sunucu/yt/istemci.sifreli  → /opt/aesun/youtube/istemci.json   (OAuth istemci kimliği)
#  2) sunucu/yt/kod.sifreli varsa → kodu yenileme anahtarına çevirir → /opt/aesun/youtube/token.json
#  3) token varsa: erişimi doğrular (kanal adı, abone, video sayısı) — çıktıda sır yok
set -euo pipefail
D=/opt/aesun/youtube; A=/opt/aesun/sir/ozel.pem; umask 077; mkdir -p $D; chmod 700 $D
coz() {  # coz <şifreli json> <çıktı>
  python3 - "$1" "$2" "$A" <<'PY'
import base64, json, subprocess, sys, tempfile, os
d = json.load(open(sys.argv[1])); out, key = sys.argv[2], sys.argv[3]
with tempfile.TemporaryDirectory() as t:
    open(t+"/ak","wb").write(base64.b64decode(d["ak"])); open(t+"/ct","wb").write(base64.b64decode(d["ct"]))
    subprocess.run(["openssl","pkeyutl","-decrypt","-inkey",key,"-pkeyopt","rsa_padding_mode:oaep","-pkeyopt","rsa_oaep_md:sha256","-in",t+"/ak","-out",t+"/k"],check=True)
    k = open(t+"/k","rb").read().hex()
    subprocess.run(["openssl","enc","-d","-aes-256-cbc","-K",k,"-iv",d["iv"],"-in",t+"/ct","-out",out],check=True)
os.chmod(out, 0o600)
PY
}
[ -f sunucu/yt/istemci.sifreli ] && coz sunucu/yt/istemci.sifreli $D/istemci.json && echo "NOT: istemci kimliği yazıldı"
# Kasa yolu (tercih edilen): Ömer izin sonrası adresi portal Kasa'ya yapıştırır; kayıt gelince systemd anında bağlar.
install -m 700 sunucu/yt/bagla.py $D/bagla.py
cat > /etc/systemd/system/aesun-yt-izin.service <<'EOF'
[Unit]
Description=Kasaya girilen YouTube iznini kanala baglar
[Service]
Type=oneshot
ExecStart=/usr/bin/python3 /opt/aesun/youtube/bagla.py --kasa
EOF
cat > /etc/systemd/system/aesun-yt-izin.path <<'EOF'
[Unit]
Description=Kasada youtube_izin kaydini izler
[Path]
PathExists=/var/lib/docker/volumes/aesun_aesun_veri/_data/kasa/youtube_izin.sifreli
[Install]
WantedBy=multi-user.target
EOF
# Depo yolu: şifreli izin paketi gelince GitHub iş sırası beklenmeden (dakikada bir bakılır) alınır; kodlar 10 dk'da ölür.
cat > /etc/systemd/system/aesun-yt-paket.service <<'EOF'
[Unit]
Description=Depodaki sifreli YouTube izin paketini alir
[Service]
Type=oneshot
ExecStart=/usr/bin/python3 /opt/aesun/youtube/bagla.py --depo
EOF
cat > /etc/systemd/system/aesun-yt-paket.timer <<'EOF'
[Unit]
Description=Sifreli YouTube izin paketi (dakikalik)
[Timer]
OnCalendar=minutely
AccuracySec=5s
[Install]
WantedBy=timers.target
EOF
systemctl daemon-reload; systemctl enable --now aesun-yt-paket.timer >/dev/null 2>&1 || true
echo "NOT: paket izleyici $(systemctl is-active aesun-yt-paket.timer)"
systemctl daemon-reload; systemctl enable --now aesun-yt-izin.path >/dev/null 2>&1 || true
python3 $D/bagla.py --durum; echo "NOT: kasa izleyici $(systemctl is-active aesun-yt-izin.path)"
# Yükleme Yöneticisi yeni kanalları sunucudaki eşlemeden okusun
[ -d /opt/aesun/havuz ] && { cp -a /opt/aesun/havuz/yonetici.py /opt/aesun/havuz/yonetici.py.onceki; install -m 755 sunucu/havuz/yonetici.py /opt/aesun/havuz/yonetici.py; python3 /opt/aesun/havuz/yonetici.py durum >/dev/null && echo "NOT: yönetici güncellendi" || { mv /opt/aesun/havuz/yonetici.py.onceki /opt/aesun/havuz/yonetici.py; echo "NOT: HATA yönetici geri alındı"; }; }
python3 $D/bagla.py --depo || true
if ls $D/kanallar/*.json >/dev/null 2>&1; then
  python3 - $D <<'PY'
import json, os, sys, urllib.request, urllib.parse, glob
D = sys.argv[1]; c = json.load(open(D+"/istemci.json"))
kk = json.load(open(D+"/kanal_kod.json", encoding="utf-8")) if os.path.exists(D+"/kanal_kod.json") else {}
ters = {v["id"]: k for k, v in kk.items()}; tamam = 0; bozuk = 0; yeni = []
for f in sorted(glob.glob(D+"/kanallar/*.json")):
  cid = os.path.basename(f)[:-5]
  try:
    t = json.load(open(f))
    body = urllib.parse.urlencode({"client_id": c["client_id"], "client_secret": c["client_secret"], "refresh_token": t["refresh_token"], "grant_type": "refresh_token"}).encode()
    at = json.load(urllib.request.urlopen("https://oauth2.googleapis.com/token", body, timeout=30))["access_token"]
    q = urllib.request.Request("https://www.googleapis.com/youtube/v3/channels?part=id&mine=true", headers={"Authorization": "Bearer " + at})
    ok = any(x["id"] == cid for x in json.load(urllib.request.urlopen(q, timeout=30)).get("items", []))
  except Exception: ok = False
  tamam += ok; bozuk += (not ok)
  if cid in ters: yeni.append(ters[cid] + (" çalışıyor" if ok else " HATA"))
print(f"NOT: bağlı kanal dosyası: {tamam} çalışıyor, {bozuk} sorunlu")
if yeni: print("NOT: kodla kayıtlı kanallar:", " · ".join(sorted(yeni)))
PY
else
  echo "NOT: henüz yenileme anahtarı yok (izin adımı bekleniyor)"
fi
