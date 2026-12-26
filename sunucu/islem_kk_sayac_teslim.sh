#!/bin/bash
# Kara Kutu · Sayaç serisi (40 bölüm): kartları Yükleme Yöneticisi'ne teslim eder; videoyu yönetici kaynak_url'den indirir. Plan ÖNERİR.
# Yayın yalnız Ömer onayıyla (durum: onay_bekliyor). Silme yok; zaten teslim edilmiş bölüm atlanır, tekrar çalıştırmak güvenlidir.
# Kartlar sunucu/kk_sayac altında tutulur ki iş paketi 6 GB'lık medya klasörünü sunucuya taşımasın (disk).
set -u
Y=$(ls -d /opt/aesun/hav?z | head -1); [ -f "$Y/yonetici.py" ] || { echo "NOT: HATA yönetici bulunamadı"; exit 1; }
bos=$(df --output=avail -BG /opt | tail -1 | tr -dc 0-9); echo "NOT: boş disk ${bos} GB"; [ "$bos" -ge 6 ] || { echo "NOT: HATA disk az, teslim yapılmadı"; exit 1; }
mkdir -p /opt/aesun/video_bekleyen
for k in sunucu/kk_sayac/KK_SAYAC_*.json; do timeout 400 python3 "$Y/yonetici.py" teslim "$k" 2>&1 | sed 's/^NOT: //' | cut -c1-240; done
timeout 180 python3 "$Y/yonetici.py" planla 2>&1 | grep KK_SAYAC | sed 's/^NOT: //'
Y="$Y" python3 - <<'PY'
import json, collections, os
d = json.load(open(os.environ["Y"] + "/" + os.path.basename(os.environ["Y"]) + ".json", encoding="utf-8")); s = {k: v for k, v in d.items() if k.startswith("KK_SAYAC_")}
print("NOT: Sayaç durum", dict(collections.Counter(v.get("durum") for v in s.values())))
z = sorted(str(v["kart"].get("plan_zamani") or v["kart"].get("yayin_zamani")) for v in s.values()); print("NOT: plan", z[0] if z else "-", "->", z[-1] if z else "-")
for k, v in sorted(s.items()):
    e = (v.get("kontrol") or {}).get("engel")
    if e: print("NOT: ENGEL", k, str(e)[:160])
PY
