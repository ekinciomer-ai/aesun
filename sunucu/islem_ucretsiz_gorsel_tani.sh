#!/bin/bash
# Salt okunur teşhis: ücretsiz görsel yolları (Gemini ücretsiz anahtar, Pollinations) tek istemle dener; sonucu küçük JPEG base64 olarak günlüğe basar. Anahtar basılmaz.
set -u
T=/tmp/ugt_$$; mkdir -p $T; cd $T
ISTEM="Stylized 3D Pixar style character reference, Turkish male doctor age 52, bald with grey sides, round glasses, grey moustache, white lab coat, stethoscope, friendly tired eyes, capsule-shaped head, expressive brows, full body standing, front view, neutral studio background, soft cinematic lighting, highly detailed textures, no text"
G=$(/opt/aesun/kasa_coz.sh gemini_api_anahtar 2>/dev/null) || G=$(/opt/aesun/kasa_coz.sh gemini_api_key 2>/dev/null) || G=""
python3 - "$G" "$ISTEM" <<'PY'
import json, sys, base64, urllib.request, urllib.error, urllib.parse
G, I = sys.argv[1:3]; U = "https://generativelanguage.googleapis.com/v1beta"
if G:
    for m in ["gemini-2.5-flash-image", "gemini-3.1-flash-image-preview", "imagen-4.0-fast-generate-001"]:
        try:
            if m.startswith("imagen"):
                r = urllib.request.Request(f"{U}/models/{m}:predict", data=json.dumps({"instances": [{"prompt": I}], "parameters": {"sampleCount": 1}}).encode(), headers={"x-goog-api-key": G, "Content-Type": "application/json"})
                y = json.load(urllib.request.urlopen(r, timeout=180)); b = base64.b64decode(y["predictions"][0]["bytesBase64Encoded"])
            else:
                g = {"contents": [{"parts": [{"text": I}]}], "generationConfig": {"responseModalities": ["IMAGE"]}}
                r = urllib.request.Request(f"{U}/models/{m}:generateContent", data=json.dumps(g).encode(), headers={"x-goog-api-key": G, "Content-Type": "application/json"})
                y = json.load(urllib.request.urlopen(r, timeout=180))
                b = next(base64.b64decode(p["inlineData"]["data"]) for p in y["candidates"][0]["content"]["parts"] if "inlineData" in p)
            open(f"gem_{m}.png", "wb").write(b); print(f"NOT: gemini {m} OK"); break
        except urllib.error.HTTPError as e:
            t = e.read().decode("utf-8", "replace")
            try: t = json.loads(t)["error"]["message"]
            except Exception: pass
            print(f"NOT: gemini {m} HTTP {e.code} {t[:160]}")
        except Exception as e: print(f"NOT: gemini {m} {str(e)[:120]}")
else: print("NOT: gemini anahtarı kasada yok")
for model in ["flux", "turbo"]:
    u = "https://image.pollinations.ai/prompt/" + urllib.parse.quote(I) + f"?width=768&height=1024&model={model}&nologo=true&seed=7&private=true"
    try:
        b = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=240).read()
        if len(b) > 10000: open(f"pol_{model}.jpg", "wb").write(b); print(f"NOT: pollinations {model} OK {len(b)//1024}KB")
        else: print(f"NOT: pollinations {model} kısa yanıt {b[:100]}")
    except urllib.error.HTTPError as e: print(f"NOT: pollinations {model} HTTP {e.code} {e.read()[:120]}")
    except Exception as e: print(f"NOT: pollinations {model} {str(e)[:120]}")
PY
for f in *.png *.jpg; do [ -f "$f" ] || continue
  ffmpeg -loglevel error -y -i "$f" -vf "scale=480:-2" -q:v 4 "k_${f%.*}.jpg" && { echo "GORSEL_BASLA ${f%.*}"; base64 -w 0 "k_${f%.*}.jpg"; echo; echo "GORSEL_BITIS"; }
done
cd /; rm -rf $T
