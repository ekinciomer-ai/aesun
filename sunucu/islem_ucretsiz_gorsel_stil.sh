#!/bin/bash
# Salt okunur deneme: 2D çizgi film stil kartıyla ücretsiz Pollinations (Flux) görselleri; logo şeridi kırpılır, 16:9 JPEG base64 günlüğe basılır.
set -u
T=/tmp/ugs_$$; mkdir -p $T; cd $T
python3 <<'PY'
import urllib.request, urllib.parse, time
STIL = ("2D cartoon animation still, western animated TV series style, clean thin dark outlines, soft cel shading, "
        "big expressive eyes, detailed painterly textured background, cinematic lighting, rich saturated colors, 16:9, no text, no watermark")
IS = [
 ("selim", "a 52 year old Turkish doctor, bald top with grey hair on sides, round glasses, grey moustache, white lab coat over blue shirt and dark red tie, stethoscope, standing in his small seaside clinic at evening, warm desk lamp light, medium shot"),
 ("nergis", "a 21 year old Turkish nurse woman, long dark brown hair, light blue nurse scrubs, worried eyes, standing by a clinic window at night with the sea outside, cold blue moonlight on her face, medium shot"),
 ("esarpli", "a mysterious woman in a dark navy headscarf and beige trench coat standing at a clinic door on a cobblestone seaside street at night, face half in shadow, warm street lamp behind her, wide shot"),
 ("sahil", "empty cobblestone seaside street of a small Aegean town at night, old stone houses with warm lit windows, a small clinic with a glowing sign, a tea house with red awning across the street, street lamps, calm dark sea and moon, extreme wide shot, no people"),
]
for ad, d in IS:
    u = "https://image.pollinations.ai/prompt/" + urllib.parse.quote(STIL + ", " + d) + "?width=1344&height=816&model=flux&nologo=true&seed=21&private=true"
    for den in range(3):
        try:
            b = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=300).read()
            if len(b) > 20000: open(ad + ".jpg", "wb").write(b); print(f"NOT: {ad} OK"); break
        except Exception as e: print(f"NOT: {ad} deneme {den} {str(e)[:90]}")
        time.sleep(50)
    time.sleep(50)
PY
for f in *.jpg; do [ -f "$f" ] || continue
  ffmpeg -loglevel error -y -i "$f" -vf "crop=iw:ih-60:0:0,scale=960:-2" -q:v 3 "k_$f" && { echo "GORSEL_BASLA ${f%.*}"; base64 -w 0 "k_$f"; echo; echo "GORSEL_BITIS"; }
done
cd /; rm -rf $T
