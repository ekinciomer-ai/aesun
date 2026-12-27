#!/bin/bash
# Müzik Üret kuyruğu: her parça biter bitmez depoya yazılır. Uzun iş yarıda kalsa ya da depo o sırada
# değişse bile biten parça kaybolmaz; başka koşunun bitirdiği parça ikinci kez üretilmez.
# Ayar (sınama için): URET=üretim komutu, BEKLE=yeniden deneme arası sn
set -u
K=sunucu/muzik_kuyruk; T=$(mktemp -d); hata=0
cp $K/uret.py "$T/uret.py"; URET=${URET:-python3 $T/uret.py /tmp/modeller/audio.cpp/flash-q4.json}; BEKLE=${BEKLE:-7}
git config user.name "aesun-muzik"; git config user.email "muzik@users.noreply.github.com"
guncel() { for _ in 1 2 3 4 5; do git fetch -q --depth=1 origin main && git reset -q --hard FETCH_HEAD && return 0; sleep "$BEKLE"; done; return 1; }
yaz() { # $1 istek dosyası, $2 mp3 (yoksa boş), $3 ad
  for _ in $(seq 1 12); do
    if guncel; then
      mkdir -p $K/cikti $K/tamam
      [ -n "$2" ] && cp "$2" "$K/cikti/$3.mp3"
      cp "$T/istek.json" "$K/tamam/$(basename "$1")"
      # istek bu sırada yenilendiyse kuyrukta bırak, yeni hâli de üretilsin
      [ -f "$1" ] && cmp -s "$1" "$T/istek.json" && rm "$1"
      git add -A $K; git diff --cached --quiet && return 0
      git commit -qm "Müzik Üret: $3" && git push -q origin HEAD:main && return 0
    fi
    sleep $((BEKLE + RANDOM % (BEKLE + 1)))
  done
  return 1
}
guncel || { echo "::error::Depo okunamadı"; exit 1; }
while f=$(ls $K/*.json 2>/dev/null | head -1); [ -n "$f" ]; do
  cp "$f" "$T/istek.json"
  if ! python3 - "$T" "$(basename "$f" .json)" > "$T/ayar" <<'P'
import json,re,sys
t,ad=sys.argv[1:]; j=json.load(open(t+'/istek.json',encoding='utf-8'))
print(re.sub(r'[^A-Za-z0-9_-]','_',j.get('ad') or ad), min(180,max(5,float(j.get('sure',30)))), int(j.get('seed',42)))
open(t+'/aciklama.txt','w').write(j['aciklama']); open(t+'/soz.txt','w').write(j.get('soz',''))
P
  then echo "::warning::$(basename "$f") okunamadı"; hata=1; yaz "$f" "" "$(basename "$f" .json) (istek bozuk)" || exit 1; continue; fi
  read -r ad sure seed < "$T/ayar"
  S=(); [ -s "$T/soz.txt" ] && S=(--soz "$T/soz.txt")
  bas=$(date +%s); rm -f "$T/ses.wav" "$T/ses.mp3"
  $URET "$T/ses.wav" "$(cat "$T/aciklama.txt")" "${S[@]}" --sure "$sure" --seed "$seed" 2>&1 | grep '^NOT:' | sed 's/^NOT: */::notice::/'
  mp3=""
  if [ -s "$T/ses.wav" ] && ffmpeg -nostdin -loglevel error -y -i "$T/ses.wav" -af loudnorm=I=-16:TP=-1.5 -b:a 192k "$T/ses.mp3" && [ -s "$T/ses.mp3" ]; then mp3="$T/ses.mp3"
  else echo "::warning::$ad üretilemedi"; hata=1; fi
  if yaz "$f" "$mp3" "$ad"; then [ -n "$mp3" ] && echo "::notice::$ad hazır ve kaydedildi · $(( $(date +%s)-bas )) sn"
  else echo "::error::$ad depoya yazılamadı"; exit 1; fi
done
exit $hata
