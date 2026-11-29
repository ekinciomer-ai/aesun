#!/bin/bash
# Ses Üretim Atölyesi kurulumu (29.11.2026; güncellemeler: say, depo_al tetik kilidi, video analiz kuyruğu, tam klon modu + 5 yeni erkek ses): sunucu betiği + dakikalık tetik zamanlayıcısı + tohum ses kütüphanesi + aesun-api (ses.py).
# Var olan kütüphane/işler korunur (tohum yalnız kütüphane yoksa yazılır). API güncellemesi islem_api_guncelle.sh ile (yedek + sağlık + geri alma).
set -uo pipefail
mkdir -p /opt/aesun/ses
install -m 700 sunucu/ses_atolyesi/sunucu_ses.sh /opt/aesun/ses/sunucu_ses.sh
V=$(docker volume inspect aesun_aesun_veri -f '{{.Mountpoint}}')/ses
mkdir -p $V/kuyruk $V/isleniyor $V/durum $V/cikti $V/referans
# Tohum sesleri birleştir: eksik sesi ekler, tohum seste eksik ref_metin'i doldurur; Ömer'in eklediği/sildiği seslere dokunmaz
python3 - "$V" sunucu/ses_atolyesi/tohum <<'PY'
import json, os, shutil, sys
V, T = sys.argv[1], sys.argv[2]
p = os.path.join(V, "kutuphane.json")
k = json.load(open(p, encoding="utf-8")) if os.path.isfile(p) else {"sesler": []}
try: silinen = {s.get("id") for s in json.load(open(os.path.join(V, "kutuphane_arsiv.json"), encoding="utf-8"))}
except Exception: silinen = set()
var = {s["id"]: s for s in k["sesler"]}
eklenen = guncel = 0
for t in json.load(open(os.path.join(T, "kutuphane.json"), encoding="utf-8"))["sesler"]:
    if t["ref"] and not os.path.isfile(os.path.join(V, "referans", t["ref"])):
        shutil.copy(os.path.join(T, t["ref"]), os.path.join(V, "referans", t["ref"]))
    if t["id"] in var:
        if not var[t["id"]].get("ref_metin") and var[t["id"]].get("ref") == t["ref"]:
            var[t["id"]]["ref_metin"] = t["ref_metin"]; guncel += 1
    elif t["id"] not in silinen:
        k["sesler"].append(t); eklenen += 1
json.dump(k, open(p + ".tmp", "w", encoding="utf-8"), ensure_ascii=False, indent=1); os.replace(p + ".tmp", p)
print(f"NOT: kütüphane: {eklenen} ses eklendi, {guncel} sese referans metni yazıldı, toplam {len(k['sesler'])}")
PY
[ -f $V/tetik.json ] || echo '{"calisiyor": false, "t": 0}' > $V/tetik.json
chown -R 1001:1001 $V
cat > /etc/systemd/system/aesun-ses-tetik.service <<'U'
[Unit]
Description=Ses Atölyesi kuyruk tetikleyici
[Service]
Type=oneshot
ExecStart=/bin/bash /opt/aesun/ses/sunucu_ses.sh tetik
Nice=10
U
cat > /etc/systemd/system/aesun-ses-tetik.timer <<'U'
[Unit]
Description=Ses Atölyesi kuyruk tetikleyici (dakikada bir)
[Timer]
OnBootSec=2min
OnUnitActiveSec=60s
AccuracySec=10s
[Install]
WantedBy=timers.target
U
systemctl daemon-reload && systemctl enable --now aesun-ses-tetik.timer >/dev/null 2>&1
echo "NOT: tetik zamanlayıcısı: $(systemctl is-active aesun-ses-tetik.timer)"
grep -q '^GH_TOKEN=' /opt/aesun/isler.env 2>/dev/null && echo "NOT: GitHub belirteci mevcut (değer yazdırılmadı)" || echo "NOT: UYARI isler.env içinde GH_TOKEN yok, otomatik başlatma çalışmaz"
bash sunucu/islem_api_guncelle.sh || exit 1
k=$(curl -s -o /dev/null -w '%{http_code}' --max-time 10 https://api.aksarayenerji.net/v1/ses/durum)
echo "NOT: /v1/ses/durum yetkisiz: $k (401 beklenir)"
