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
if [ -f sunucu/yt/kod.sifreli ]; then
  coz sunucu/yt/kod.sifreli $D/kod.txt
  python3 - $D <<'PY'
# Girdi iki biçimde olabilir: (a) boşlukla ayrılmış aday kodlar (tek kanal), (b) JSON listesi:
#   [{"anahtar":"TL_TR","tutamac":"@...","ad":"...","acilis":"YYYY-MM-DD","saatler":[..],"kod":["aday1","aday2"]}]  (çok kanal; hepsi şifreli gelir)
# Kanal adı/kimliği günlüğe yazılmaz (Ömer 29.11 yasağı); eşleme yalnız sunucuda: kanal_kod.json
import json, os, sys, urllib.request, urllib.parse, urllib.error
D = sys.argv[1]; c = json.load(open(D+"/istemci.json"))
ham = open(D+"/kod.txt", encoding="utf-8").read().strip()
isler = json.loads(ham) if ham.startswith("[") else [{"kod": ham.split()}]
def yaz(yol, veri):
    json.dump(veri, open(yol+".tmp", "w", encoding="utf-8"), ensure_ascii=False, indent=1); os.chmod(yol+".tmp", 0o600); os.replace(yol+".tmp", yol)
def oku(yol):
    return json.load(open(yol, encoding="utf-8")) if os.path.exists(yol) else {}
os.makedirs(D+"/kanallar", exist_ok=True); hata = 0
for n, it in enumerate(isler, 1):
    et = it.get("anahtar") or f"iş {n}"; r = None
    for kod in it["kod"]:  # ekrandan okunan kodun aday yazımları
        body = urllib.parse.urlencode({"code": kod, "client_id": c["client_id"], "client_secret": c["client_secret"],
            "redirect_uri": "http://127.0.0.1:8765", "grant_type": "authorization_code"}).encode()
        try:
            r = json.load(urllib.request.urlopen("https://oauth2.googleapis.com/token", body, timeout=30)); break
        except urllib.error.HTTPError as e:
            print(f"NOT: {et} aday kod reddedildi:", json.load(e).get("error_description", e.code))
    if not r or "refresh_token" not in r:
        print(f"NOT: HATA {et} bağlanamadı (kod ya da yenileme anahtarı yok)"); hata += 1; continue
    q = urllib.request.Request("https://www.googleapis.com/youtube/v3/channels?part=snippet&mine=true", headers={"Authorization": "Bearer " + r["access_token"]})
    kn = (json.load(urllib.request.urlopen(q, timeout=30)).get("items") or [None])[0]
    if not kn: print(f"NOT: HATA {et} izin verilen hesapta kanal yok"); hata += 1; continue
    if it.get("tutamac") and (kn["snippet"].get("customUrl") or "").lower().lstrip("@") != it["tutamac"].lower().lstrip("@"):
        print(f"NOT: HATA {et} izin ekranında başka kanal seçilmiş; kaydedilmedi"); hata += 1; continue
    yaz(D+"/kanallar/"+kn["id"]+".json", {"refresh_token": r["refresh_token"], "scope": r.get("scope", "")})
    if it.get("anahtar"):
        kk = oku(D+"/kanal_kod.json"); kk[it["anahtar"]] = {"id": kn["id"], "ad": it.get("ad") or kn["snippet"]["title"]}; yaz(D+"/kanal_kod.json", kk)
        sy = "/opt/aesun/havuz/sinirlar.json"; sn = oku(sy)
        if it["anahtar"] not in sn:  # yeni hesap kilidi (30 gün günde 1) ve yayın saatleri
            if os.path.exists(sy): yaz(sy+".yedek_kanal_ekle", sn)
            sn[it["anahtar"]] = {"acilis": it.get("acilis"), "saatler": it.get("saatler") or ["19:30"]}; yaz(sy, sn)
    print(f"NOT: {et} bağlandı · izinler:", " ".join(x.rsplit("/", 1)[-1] for x in r.get("scope", "").split()))
if hata == len(isler): sys.exit(1)
PY
  rm -f $D/kod.txt
fi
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
echo "NOT: ACIK $(openssl pkey -in $A -pubout 2>/dev/null | grep -v -- '-----' | tr -d '\n')"
