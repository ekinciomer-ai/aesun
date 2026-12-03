#!/bin/bash
# Salt okunur: Freesound'da yalnız CC0 lisanslı ortam seslerini arar, önizleme mp3'lerini indirir, 25 sn'ye kırpıp base64 günlüğe basar (kaynak id + yazar ile).
set -u
T=/tmp/ortam_$$; mkdir -p $T; cd $T
python3 <<'PY'
import urllib.request, urllib.parse, re, json, time
Q = {"dalga_gece": "waves night shore calm", "kahvehane": "turkish coffee house ambience", "tavla": "backgammon dice", "adim_tas": "footsteps cobblestone",
     "kapi_zili": "door bell shop", "kapi_ac": "wooden door open close", "ruzgar": "night wind street", "kopek_uzak": "distant dog barking night",
     "oda_sessiz": "room tone quiet night", "cay_bardak": "tea glass spoon"}
H = {"User-Agent": "Mozilla/5.0"}
for ad, q in Q.items():
    u = "https://freesound.org/search/?q=" + urllib.parse.quote(q) + "&f=license:%22Creative+Commons+0%22&s=Rating+highest+first"
    try:
        h = urllib.request.urlopen(urllib.request.Request(u, headers=H), timeout=60).read().decode("utf-8", "replace")
        url = re.findall(r'https://cdn\.freesound\.org/previews/[0-9]+/([0-9]+)_[0-9]+-lq\.(?:mp3|ogg)', h)
        tam = re.findall(r'https://cdn\.freesound\.org/previews/[0-9]+/[0-9]+_[0-9]+-lq\.(?:mp3|ogg)', h)
        if not tam: print(f"NOT: {ad} bulunamadı"); continue
        sec = None
        for t, i in zip(tam, url):
            hq = re.sub(r'-lq\.(mp3|ogg)$', '-hq.mp3', t)
            try:
                b = urllib.request.urlopen(urllib.request.Request(hq, headers=H), timeout=60).read()
                if len(b) > 150000: sec = (hq, i, b); break
            except Exception: pass
        if not sec: print(f"NOT: {ad} uygun uzunlukta yok"); continue
        yazar = re.findall(r'/people/([^/"]+)/sounds/' + sec[1] + '/', h)
        open(ad + ".mp3", "wb").write(sec[2]); print(f"NOT: {ad} OK id={sec[1]} yazar={yazar[0] if yazar else '?'} lisans=CC0")
    except Exception as e: print(f"NOT: {ad} hata {str(e)[:80]}")
    time.sleep(2)
PY
for f in *.mp3; do [ -f "$f" ] || continue
  ffmpeg -loglevel error -y -i "$f" -t 25 -ac 2 -ar 44100 -b:a 96k "k_$f" && { echo "SES_BASLA ${f%.*}"; base64 -w 0 "k_$f"; echo; echo "SES_BITIS"; }
done
cd /; rm -rf $T
