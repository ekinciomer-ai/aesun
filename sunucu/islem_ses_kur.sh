#!/bin/bash
# Ses Üretim Atölyesi kurulumu (29.11.2026; güncellemeler: say, depo_al tetik kilidi, video analiz kuyruğu, tam klon modu + 5 yeni erkek ses, tüm sesler tek kütüphanede: Gemini + ElevenLabs + Vox, içerik sesi seçimi; 5 dk yoklama; 04.12: Chatterbox motoru + 4 klon ses): sunucu betiği + dakikalık tetik zamanlayıcısı + tohum ses kütüphanesi + aesun-api (ses.py).
# Var olan kütüphane/işler korunur (tohum yalnız kütüphane yoksa yazılır). API güncellemesi islem_api_guncelle.sh ile (yedek + sağlık + geri alma).
set -uo pipefail
mkdir -p /opt/aesun/ses
install -m 700 sunucu/ses_atolyesi/sunucu_ses.sh /opt/aesun/ses/sunucu_ses.sh
V=$(docker volume inspect aesun_aesun_veri -f '{{.Mountpoint}}')/ses
mkdir -p $V/kuyruk $V/isleniyor $V/durum $V/cikti $V/referans
# Tohum sesleri birleştir: eksik sesi ekler, tohum seste eksik ref_metin'i doldurur; Ömer'in eklediği/sildiği seslere dokunmaz
OZEL_SES=$(dirname "$V")/epias-ptf/ozel/ses_kutuphane_ozel.json   # ElevenLabs sesleri (voice_id gizli depoda)
python3 - "$V" sunucu/ses_atolyesi/tohum "$OZEL_SES" <<'PY'
import json, os, shutil, sys
V, T, OZ = sys.argv[1], sys.argv[2], sys.argv[3]
p = os.path.join(V, "kutuphane.json")
k = json.load(open(p, encoding="utf-8")) if os.path.isfile(p) else {"sesler": []}
try: silinen = {s.get("id") for s in json.load(open(os.path.join(V, "kutuphane_arsiv.json"), encoding="utf-8"))}
except Exception: silinen = set()
var = {s["id"]: s for s in k["sesler"]}
eklenen = guncel = 0
tohum = json.load(open(os.path.join(T, "kutuphane.json"), encoding="utf-8"))["sesler"]
try: tohum += json.load(open(OZ, encoding="utf-8"))["sesler"]
except Exception as e: print(f"NOT: uyarı gizli ses listesi okunamadı ({type(e).__name__})")
for t in tohum:
    for alan in ("ref", "ornek"):
        if t.get(alan) and not os.path.isfile(os.path.join(V, "referans", t[alan])) and os.path.isfile(os.path.join(T, t[alan])):
            shutil.copy(os.path.join(T, t[alan]), os.path.join(V, "referans", t[alan]))
    if t["id"] in var:
        v = var[t["id"]]
        if not v.get("ref_metin") and t.get("ref_metin") and v.get("ref") == t.get("ref"):
            v["ref_metin"] = t["ref_metin"]; guncel += 1
        for alan in ("motor", "voice_id", "model", "ayar", "gemini_ses", "ornek"):   # motor bilgisi her kurulumda güncel
            if t.get(alan) is not None and v.get(alan) != t[alan]:
                v[alan] = t[alan]; guncel += 1
    elif t["id"] not in silinen:
        k["sesler"].append(t); eklenen += 1
json.dump(k, open(p + ".tmp", "w", encoding="utf-8"), ensure_ascii=False, indent=1); os.replace(p + ".tmp", p)
print(f"NOT: kütüphane: {eklenen} ses eklendi, {guncel} alan güncellendi, toplam {len(k['sesler'])}")
PY
[ -f $V/varsayilan.json ] || { echo '{"genel": "gm_charon"}' > $V/varsayilan.json; touch $V/varsayilan.degisti; echo "NOT: içerik sesi: Charon (Gemini) — atölyeden değiştirilebilir"; }
# Gemini / ElevenLabs işleri için motor dosyaları (mevcut, denenmiş betikler)
mkdir -p /opt/aesun/ses/motor
install -m 700 sunucu/ses_atolyesi/diger_motor.py /opt/aesun/ses/diger_motor.py
cp sunucu/tts/uret.py sunucu/islem_tts_kuyruk.sh sunucu/islem_ses_kuyruk.sh sunucu/tts/kutuphane/SES_KUTUPHANESI.json /opt/aesun/ses/motor/
docker image inspect aesun-tts:1 >/dev/null 2>&1 && echo "NOT: ses motoru imajı hazır" || echo "NOT: uyarı aesun-tts:1 imajı yok; ilk Gemini işinde kurulur"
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
echo "NOT: tetik günlüğü (son 6): $(tail -6 /var/log/aesun-ses.log 2>/dev/null | cut -c1-90 | tr '\n' '|')"
GHT=$(grep -h '^GH_TOKEN=' /opt/aesun/isler.env 2>/dev/null | head -1 | cut -d= -f2- | tr -d '\r"')
echo "NOT: belirteç aesun erişimi: $(curl -s -o /dev/null -w '%{http_code}' --max-time 15 -H "Authorization: Bearer $GHT" https://api.github.com/repos/ekinciomer-ai/aesun/actions/workflows/ses_varsayilan.yml) (200 beklenir)"; unset GHT
k=$(curl -s -o /dev/null -w '%{http_code}' --max-time 10 https://api.aksarayenerji.net/v1/ses/durum)
echo "NOT: /v1/ses/durum yetkisiz: $k (401 beklenir)"
