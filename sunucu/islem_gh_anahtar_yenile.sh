#!/bin/bash
# Merkez sunucu (159.198.76.80, eski adı ns1): GitHub anahtarını (PAT_TOKEN) sunucuda yeniler.
# Ön koşul: epias-ptf → Settings → Secrets → PAT_TOKEN güncellendi ve "Sırları merkez sunucuya aktar" (sunucuya_sir.yml, etkin=1) çalıştırıldı.
# Yaptığı: şifreli sır paketinden (n8n/ns1_isler.sifreli.json) GH_TOKEN'ı sunucunun kendi özel anahtarıyla çözer,
# GitHub'da geçerli mi diye dener, geçerliyse /opt/aesun/.env (AESUN_GH_OKU — API eşitlemesi) ve /opt/aesun/isler.env (GH_TOKEN)
# satırlarını değiştirir, aesun-api ve aesun-isler kapsayıcılarını yeniden başlatır. Anahtar hiçbir yere yazdırılmaz.
set -u
PAKET=$(docker exec aesun-isler sh -c 'cd /veri/epias-ptf && timeout 60 git fetch -q --depth 5 origin +refs/heads/main:refs/remotes/origin/main 2>&1 | tail -1 >&2; git show origin/main:n8n/ns1_isler.sifreli.json' 2>/tmp/gh_yenile_hata)
echo "NOT: sır paketi okundu: $(printf '%s' "$PAKET" | wc -c) bayt · git: $(head -c 200 /tmp/gh_yenile_hata | tr '\n' ' ')"
TOK=$(printf '%s' "$PAKET" | docker exec -i aesun-isler python3 -c '
import sys, json, base64
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
j = json.load(sys.stdin); b = base64.b64decode
oz = serialization.load_pem_private_key(open("/sir/ozel.pem", "rb").read(), None)
k = oz.decrypt(b(j["ak"]), padding.OAEP(mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None))
v = json.loads(AESGCM(k).decrypt(b(j["iv"]), b(j["ct"]), None))
sys.stderr.write("adlar: " + ",".join(sorted(v)) + "\n")
print(v.get("GH_TOKEN", ""))
' 2>/tmp/gh_yenile_hata)
echo "NOT: çözme: $(grep -v '^ ' /tmp/gh_yenile_hata | tail -2 | cut -c1-200 | tr '\n' ' ')"
rm -f /tmp/gh_yenile_hata
[ -n "$TOK" ] || { echo "NOT: HATA sır paketinden GH_TOKEN çözülemedi (önce sunucuya_sir.yml çalıştırıldı mı?)"; exit 1; }
KOD=$(curl -s -o /dev/null -w '%{http_code}' --max-time 15 -H "Authorization: Bearer $TOK" https://api.github.com/repos/ekinciomer-ai/epias-ptf)
echo "NOT: yeni anahtar GitHub denemesi (epias-ptf okuma): HTTP $KOD"
[ "$KOD" = "200" ] || { echo "NOT: HATA anahtar geçersiz ya da epias-ptf'e erişimi yok — hiçbir dosya değiştirilmedi"; unset TOK; exit 1; }
for F in /opt/aesun/.env /opt/aesun/isler.env; do
  [ -f "$F" ] || continue
  cp -p "$F" "$F.yedek_$(date +%Y%m%d%H%M)"
  ANAHTAR=AESUN_GH_OKU; [ "$F" = /opt/aesun/isler.env ] && ANAHTAR=GH_TOKEN
  grep -v "^${ANAHTAR}=" "$F" > "$F.yeni"; printf '%s=%s\n' "$ANAHTAR" "$TOK" >> "$F.yeni"
  chmod 600 "$F.yeni"; mv "$F.yeni" "$F"
  echo "NOT: $F içinde $ANAHTAR güncellendi (değer yazdırılmadı)"
done
unset TOK
find /opt/aesun -maxdepth 1 -name '*.env.yedek_*' -mtime +7 -delete 2>/dev/null
cd /opt/aesun && docker compose up -d --force-recreate api isler >/dev/null 2>&1
sleep 60
echo "NOT: kapsayıcılar: $(docker ps --filter name=aesun- --format '{{.Names}} {{.Status}}' | tr '\n' ' ')"
echo "NOT: api sağlık: $(curl -s --max-time 15 https://api.aksarayenerji.net/v1/saglik | cut -c1-200)"
echo "NOT: api günlüğü: $(docker logs --since 1m aesun-api 2>&1 | grep -i 'token\|eşitle\|esitle' | tail -3 | cut -c1-200 | tr '\n' '|')"
