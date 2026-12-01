#!/bin/bash
# Salt okunur teşhis: ücretsiz görsel üretim yolları (Gemini kota + Pollinations Flux) çalışıyor mu? Test görsellerini günlüğe base64 basar.
G=$(/opt/aesun/kasa_coz.sh gemini_api_anahtar 2>/dev/null) || G=""
python3 - "$G" <<'PY'
import json, sys, base64, urllib.request, urllib.error, urllib.parse, io
G = sys.argv[1]
P = ("2D cartoon illustration for an animated history explainer, thick clean dark outlines, cel shading, rich painterly background. "
     "A cute bean-shaped character (one smooth kidney-bean body, no neck, big round white eyes, small black moustache, short stubby arms) "
     "wearing a 1915 Ottoman navy sailor top with white collar stripes and a dark red fez, standing on a small ship deck at night, lantern light, "
     "Ottoman red flag with white crescent and star. Wide 16:9 shot. No text.")
def bas(ad, b):
    print(f"GORSEL {ad} {len(b)}"); print("\n".join("B64:" + b64 for b64 in [base64.b64encode(b).decode()[i:i+100] for i in range(0, len(base64.b64encode(b)), 100)])); print(f"GORSELBITTI {ad}")
if G:
    for m in ["gemini-2.5-flash-image", "gemini-3.1-flash-image-preview"]:
        try:
            r = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent", data=json.dumps({"contents": [{"parts": [{"text": P}]}], "generationConfig": {"responseModalities": ["IMAGE"], "imageConfig": {"aspectRatio": "16:9"}}}).encode(), headers={"x-goog-api-key": G, "Content-Type": "application/json"})
            y = json.load(urllib.request.urlopen(r, timeout=120))
            for p in y["candidates"][0]["content"]["parts"]:
                if "inlineData" in p: print(f"NOT: gemini {m} ÇALIŞIYOR"); break
        except urllib.error.HTTPError as e:
            t = e.read().decode("utf-8", "replace"); i = t.find("quota"); print(f"NOT: gemini {m} HTTP {e.code} " + t[max(0,i-60):i+220].replace("\n", " "))
        except Exception as e: print(f"NOT: gemini {m} {str(e)[:150]}")
for model in ["flux", "kontext"]:
    u = "https://image.pollinations.ai/prompt/" + urllib.parse.quote(P) + f"?width=1280&height=720&model={model}&nologo=true&seed=7"
    try:
        b = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=180).read()
        print(f"NOT: pollinations {model} {len(b)} bayt"); bas("poll_" + model, b) if b[:4] in (b"\x89PNG", b"\xff\xd8\xff\xe0", b"\xff\xd8\xff\xe1", b"\xff\xd8\xff\xdb") else print("NOT: görsel değil " + b[:120].decode("utf-8","replace"))
    except urllib.error.HTTPError as e: print(f"NOT: pollinations {model} HTTP {e.code} {e.read()[:150]}")
    except Exception as e: print(f"NOT: pollinations {model} {str(e)[:150]}")
PY
