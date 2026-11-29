#!/bin/bash
# Ses Üretim Atölyesi · sunucu tarafı (kurulum: islem_ses_kur.sh → /opt/aesun/ses/sunucu_ses.sh, root).
# Veri aesun-api biriminde: <aesun_aesun_veri>/ses (kapsayıcıda /veri/ses, sahibi uid 1001).
#   tetik         : (zamanlayıcı, dakikada bir) kuyrukta iş varsa ve üretim çalışmıyorsa GitHub'daki ses_atolyesi.yml işini başlatır
#   al <run>      : kuyruktaki işleri isleniyor/'a alır, kütüphane+referans+işleri tar olarak stdout'a verir
#   teslim <kod>  : stdin'deki tar'dan cikti/<kod>.mp3 + durum/<kod>.json'u yerleştirir
#   kutuphane     : işçinin ürettiği tasarım sesi örneklerini kütüphaneye işler (yalnız ref alanı; diğer değişiklikleri ezmez)
#   bitir <run>   : yarıda kalan işleri "hata" yapar, çalışıyor işaretini kaldırır
#   say           : kuyruktaki iş sayısı
#   analiz_ver    : sıradaki video analiz isteklerini verir (alındı yapar) · analiz_bitti <kod>
#   depo_al       : stdin'deki tar'daki işleri (sohbetten gelen) kuyruğa ekler
set -uo pipefail
V=$(docker volume inspect aesun_aesun_veri -f '{{.Mountpoint}}' 2>/dev/null)/ses
[ -d "${V%/ses}" ] || { echo "NOT: HATA aesun_veri birimi yok" >&2; exit 1; }
mkdir -p $V/kuyruk $V/isleniyor $V/durum $V/cikti $V/referans
sahip() { chown -R 1001:1001 "$V" 2>/dev/null || true; }
LOG=/var/log/aesun-ses.log
py() { python3 - "$@"; }

case "${1:-}" in
tetik)
  ls $V/kuyruk/*.json >/dev/null 2>&1 || exit 0
  py "$V" <<'PY' || exit 0
import json, sys, time, os
p = os.path.join(sys.argv[1], "tetik.json")
try: t = json.load(open(p))
except Exception: t = {}
# çalışıyor işareti 5 saatten eskiyse (iş düştüyse) yeniden başlatılabilir
sys.exit(1 if t.get("calisiyor") and time.time() - t.get("t", 0) < 5 * 3600 else 0)
PY
  GHT=$(grep -h '^GH_TOKEN=' /opt/aesun/isler.env 2>/dev/null | head -1 | cut -d= -f2- | tr -d '\r"')
  [ -n "$GHT" ] || { echo "$(date -Is) tetik: GH_TOKEN yok" >> $LOG; exit 1; }
  k=$(curl -s -o /dev/null -w '%{http_code}' --max-time 20 -X POST -H "Authorization: Bearer $GHT" -H "Accept: application/vnd.github+json" \
      https://api.github.com/repos/ekinciomer-ai/aesun/actions/workflows/ses_atolyesi.yml/dispatches -d '{"ref":"main"}')
  if [ "$k" = 204 ]; then
    printf '{"calisiyor": true, "t": %s, "kaynak": "tetik"}' "$(date +%s)" > $V/tetik.json; sahip
    echo "$(date -Is) tetik: iş başlatıldı" >> $LOG
  else echo "$(date -Is) tetik: GitHub yanıtı $k" >> $LOG; fi
  ;;
al)
  RUN=${2:-0}
  printf '{"calisiyor": true, "t": %s, "run": "%s"}' "$(date +%s)" "$RUN" > $V/tetik.json
  for f in $V/kuyruk/*.json; do [ -f "$f" ] || continue; mv "$f" $V/isleniyor/; done
  py "$V" <<'PY'
import json, os, sys, time
V = sys.argv[1]
for f in os.listdir(os.path.join(V, "isleniyor")):
    if not f.endswith(".json"): continue
    p = os.path.join(V, "durum", f)
    try: d = json.load(open(p, encoding="utf-8"))
    except Exception: d = {}
    d.update(durum="işleniyor", basla=int(time.time()))   # metin sunucuda kalır (portalda "tekrar" için)
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
PY
  sahip
  T=$(mktemp -d); mkdir -p $T/kuyruk $T/referans
  cp $V/isleniyor/*.json $T/kuyruk/ 2>/dev/null || true
  cp $V/kutuphane.json $T/ 2>/dev/null || echo '{"sesler":[]}' > $T/kutuphane.json
  find $V/referans -maxdepth 1 -type f -exec cp {} $T/referans/ \;
  tar czf - -C $T .; rm -rf $T
  ;;
teslim)
  K=${2:?}; case "$K" in *[!a-z0-9_]*) exit 1;; esac
  T=$(mktemp -d); tar xzf - -C $T
  [ -f $T/cikti/$K.mp3 ] && mv $T/cikti/$K.mp3 $V/cikti/
  [ -f $T/durum/$K.json ] && py "$T/durum/$K.json" "$V/durum/$K.json" <<'PY'
import json, os, sys
yeni = json.load(open(sys.argv[1], encoding="utf-8"))
try: eski = json.load(open(sys.argv[2], encoding="utf-8"))
except Exception: eski = {}
if "metin" in eski: yeni["metin"] = eski["metin"]   # işçi metni geri yollamaz; sunucudaki korunur
json.dump(yeni, open(sys.argv[2] + ".tmp", "w", encoding="utf-8"), ensure_ascii=False, indent=1); os.replace(sys.argv[2] + ".tmp", sys.argv[2])
PY
  rm -f $V/isleniyor/$K.json; rm -rf $T; sahip
  ;;
kutuphane)
  T=$(mktemp -d); tar xzf - -C $T
  py "$V" "$T" <<'PY'
import json, os, shutil, sys
V, T = sys.argv[1], sys.argv[2]
yeni = {s["id"]: s for s in json.load(open(os.path.join(T, "kutuphane_guncel.json"), encoding="utf-8")).get("sesler", [])}
p = os.path.join(V, "kutuphane.json")
k = json.load(open(p, encoding="utf-8"))
for s in k.get("sesler", []):
    y = yeni.get(s["id"])
    if y and y.get("ref") and not s.get("ref"):
        src = os.path.join(T, "referans", y["ref"])
        if os.path.isfile(src):
            shutil.copy(src, os.path.join(V, "referans", y["ref"])); s["ref"] = y["ref"]; s["ref_metin"] = y.get("ref_metin", "")
json.dump(k, open(p + ".tmp", "w", encoding="utf-8"), ensure_ascii=False, indent=1); os.replace(p + ".tmp", p)
PY
  rm -rf $T; sahip
  ;;
bitir)
  py "$V" <<'PY'
import json, os, sys, time
V = sys.argv[1]
for f in os.listdir(os.path.join(V, "isleniyor")):
    if not f.endswith(".json"): continue
    p = os.path.join(V, "durum", f)
    try: d = json.load(open(p, encoding="utf-8"))
    except Exception: d = {}
    d.update(durum="hata", hata="üretim yarıda kaldı; tekrar gönderebilirsin", bitti=int(time.time()))
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    os.replace(os.path.join(V, "isleniyor", f), os.path.join(V, "isleniyor", f + ".yarim"))
PY
  printf '{"calisiyor": false, "t": %s}' "$(date +%s)" > $V/tetik.json; sahip
  ;;
depo_al)
  T=$(mktemp -d); tar xzf - -C $T
  for f in $T/*.json; do [ -f "$f" ] || continue
    b=$(basename $f); cp $f $V/kuyruk/$b
    py "$f" "$V/durum/$b" <<'PY'
import json, sys
d = json.load(open(sys.argv[1], encoding="utf-8")); d["durum"] = "sırada"
json.dump(d, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
PY
  done
  printf '{"calisiyor": true, "t": %s, "kaynak": "depo"}' "$(date +%s)" > $V/tetik.json   # iş akışı zaten çalışıyor; tetik ikinciyi başlatmasın
  rm -rf $T; sahip
  ;;
say)
  ls $V/kuyruk/*.json 2>/dev/null | wc -l
  ;;
analiz_ver)
  # sıradaki analiz isteklerini stdout'a JSON listesi olarak verir ve "alındı" yapar (Claude/Anti/GPT işler)
  mkdir -p $V/analiz
  py "$V" <<'PY'
import json, os, sys, time
V = os.path.join(sys.argv[1], "analiz"); out = []
for f in sorted(os.listdir(V)):
    if not f.endswith(".json"): continue
    p = os.path.join(V, f); d = json.load(open(p, encoding="utf-8"))
    if d.get("durum") == "sırada":
        out.append(dict(d)); d.update(durum="alındı", alindi=int(time.time()))
        json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False))
PY
  sahip
  ;;
analiz_bitti)
  K=${2:?}; case "$K" in *[!a-z0-9_]*) exit 1;; esac
  py "$V/analiz/$K.json" <<'PY'
import json, sys, time
p = sys.argv[1]; d = json.load(open(p, encoding="utf-8")); d.update(durum="tamam", bitti=int(time.time()))
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
PY
  sahip
  ;;
*) echo "kullanım: tetik|al|teslim|kutuphane|bitir|depo_al" >&2; exit 1;;
esac
