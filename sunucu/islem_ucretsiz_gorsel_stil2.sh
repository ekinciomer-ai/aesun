#!/bin/bash
# Salt okunur deneme: TikTok 2D çizgi film stiline yakın istem varyantları (ücretsiz Pollinations); model listesi + görseller base64.
set -u
T=/tmp/ugs2_$$; mkdir -p $T; cd $T
python3 <<'PY'
import urllib.request, urllib.parse, time, json
try:
    m = urllib.request.urlopen(urllib.request.Request("https://image.pollinations.ai/models", headers={"User-Agent": "Mozilla/5.0"}), timeout=60).read().decode()[:400]
    print("NOT: modeller " + m.replace("\n", " "))
except Exception as e: print("NOT: model listesi " + str(e)[:80])
A = ("flat 2D cartoon illustration, hand-drawn animated series frame, simple rounded character shapes, oversized round head, "
     "big round cartoon eyes with small pupils, thick clean black ink outlines, flat cel colors with one soft shadow tone, "
     "not realistic, not 3D, painted storybook background with texture, moody cinematic lighting, 16:9")
B = ("cartoon network style 2D animation still, comic cartoon character with exaggerated simple proportions, "
     "bold black outlines, flat colors, grainy painted background, dramatic lighting, children's animated adventure series look, 16:9")
D = ("a bald chubby middle-aged doctor with grey hair on the sides, round glasses, grey moustache, wearing a white doctor coat and stethoscope, "
     "standing in a small clinic room at night beside a desk lamp, worried expression, medium shot")
N = ("a young nurse girl with long dark brown hair and light blue nurse scrubs, standing at a clinic window at night, "
     "sea and moon outside, cold blue light, sad worried face, medium shot")
IS = [("d_A_flux", A, D, "flux"), ("d_B_flux", B, D, "flux"), ("n_A_flux", A, N, "flux"), ("d_A_kontext", A, D, "kontext"), ("d_A_gpt", A, D, "gptimage")]
for ad, s, d, mdl in IS:
    u = "https://image.pollinations.ai/prompt/" + urllib.parse.quote(s + ", " + d + ", no text") + f"?width=1344&height=816&model={mdl}&nologo=true&seed=5&private=true&enhance=false"
    for den in range(3):
        try:
            b = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=300).read()
            if len(b) > 20000: open(ad + ".jpg", "wb").write(b); print(f"NOT: {ad} OK"); break
            print(f"NOT: {ad} kısa {b[:120]}"); break
        except urllib.error.HTTPError as e: print(f"NOT: {ad} HTTP {e.code} {e.read()[:140]}"); 
        except Exception as e: print(f"NOT: {ad} {str(e)[:90]}")
        time.sleep(50)
    time.sleep(50)
PY
for f in *.jpg; do [ -f "$f" ] || continue
  ffmpeg -loglevel error -y -i "$f" -vf "crop=iw:ih-60:0:0,scale=800:-2" -q:v 3 "k_$f" && { echo "GORSEL_BASLA ${f%.*}"; base64 -w 0 "k_$f"; echo; echo "GORSEL_BITIS"; }
done
cd /; rm -rf $T
