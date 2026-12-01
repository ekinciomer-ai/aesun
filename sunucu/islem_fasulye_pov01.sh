#!/bin/bash
# Savaşlar ve Fasulyeler · POV deneme 01 (Nusret'in 26 mayını). Yöntem: karakter kartı → karta bağlı sahne görselleri → tek parça seslendirme.
# Gemini görsel + TTS (kasa: gemini_api_anahtar). Çıktı: /opt/tampon/disari/fasulye_pov01.tgz (iş akışı geri getirir). Önbellek: /opt/tampon/fasulye_pov
set -u
G=$(/opt/aesun/kasa_coz.sh gemini_api_anahtar 2>/dev/null) || G=$(/opt/aesun/kasa_coz.sh gemini_api_key 2>/dev/null) || G=""
[ -n "$G" ] || { echo "NOT: gemini anahtarı yok"; exit 0; }
ONB=/opt/tampon/fasulye_pov; mkdir -p "$ONB" /opt/tampon/disari
python3 - "$G" "$ONB" "sunucu/fasulye_pov01.json" <<'PY'
import json, sys, os, base64, time, hashlib, wave, urllib.request, urllib.error
G, ONB, IST = sys.argv[1], sys.argv[2], sys.argv[3]
U = "https://generativelanguage.googleapis.com/v1beta"
d = json.load(open(IST, encoding="utf-8"))
def get(u): return json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"x-goog-api-key": G}), timeout=30))
def post(model, g, t=240):
    r = urllib.request.Request(f"{U}/models/{model}:generateContent", data=json.dumps(g).encode(), headers={"x-goog-api-key": G, "Content-Type": "application/json"}, method="POST")
    return json.load(urllib.request.urlopen(r, timeout=t))
tum = [m["name"].split("/")[1] for m in get(f"{U}/models?pageSize=200").get("models", []) if "generateContent" in m.get("supportedGenerationMethods", [])]
gm = [m for m in tum if "image" in m and "flash" in m] + [m for m in tum if "image" in m and "flash" not in m]
tm = [m for m in tum if "tts" in m and "flash" in m] + [m for m in tum if "tts" in m and "flash" not in m]
print("NOT: görsel modeller " + ",".join(gm[:4]) + " · ses " + ",".join(tm[:3]))
def gorsel(ad, istem, oran, ref=None):
    h = hashlib.md5((istem + oran + (ref or "")).encode()).hexdigest()[:10]; f = f"{ONB}/{ad}_{h}.png"
    if os.path.exists(f): print(f"NOT: {ad} önbellekten"); return f
    parts = []
    if ref: parts.append({"inlineData": {"mimeType": "image/png", "data": base64.b64encode(open(ref, "rb").read()).decode()}})
    parts.append({"text": istem})
    for model in gm:
        for den in range(2):
            try:
                y = post(model, {"contents": [{"parts": parts}], "generationConfig": {"responseModalities": ["IMAGE"], "imageConfig": {"aspectRatio": oran}}})
                for p in y["candidates"][0]["content"]["parts"]:
                    if "inlineData" in p:
                        open(f, "wb").write(base64.b64decode(p["inlineData"]["data"])); print(f"NOT: {ad} tamam ({model})"); return f
                print(f"NOT: {ad} {model} görsel dönmedi")
            except urllib.error.HTTPError as e: print(f"NOT: {ad} {model} HTTP {e.code} {e.read().decode('utf-8','replace')[:140]}")
            except Exception as e: print(f"NOT: {ad} {model} {str(e)[:140]}")
            time.sleep(8)
    return None
S = d["stil"]; K = d["karakter"]
kart = gorsel("00_kart", d["kart_istem"].replace("{STIL}", S).replace("{KARAKTER}", K), "1:1")
cik = []
for sh in d["sahneler"]:
    ist = (("Use the attached character sheet: keep these bean characters EXACTLY the same (body shape, colors, face, uniform). " if kart else "")
           + S + " " + K + " Scene: " + sh["istem"] + " Vertical 9:16 composition, main subject in the middle third. No text, no letters, no captions, no watermark.")
    f = gorsel(sh["ad"], ist, "9:16", kart); cik.append(f); time.sleep(4)
# seslendirme: tek istek, tek ses (Charon) — ses baştan sona aynı kalır
sf = f"{ONB}/ses_" + hashlib.md5((d["ses_yonerge"] + d["metin"]).encode()).hexdigest()[:10] + ".wav"
if not os.path.exists(sf):
    for model in tm:
        try:
            y = post(model, {"contents": [{"parts": [{"text": d["ses_yonerge"] + "\n\n" + d["metin"]}]}], "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": d.get("ses", "Charon")}}}}}, 300)
            pcm = base64.b64decode(y["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
            w = wave.open(sf, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm); w.close()
            print(f"NOT: ses tamam ({model}, {len(pcm)/48000:.1f} sn)"); break
        except urllib.error.HTTPError as e: print(f"NOT: ses {model} HTTP {e.code} {e.read().decode('utf-8','replace')[:140]}")
        except Exception as e: print(f"NOT: ses {model} {str(e)[:140]}")
else: print("NOT: ses önbellekten")
import tarfile
t = tarfile.open("/opt/tampon/disari/fasulye_pov01.tgz", "w:gz")
for f in [kart] + cik:
    if f: t.add(f, arcname=os.path.basename(f).rsplit("_", 1)[0] + ".png")
if os.path.exists(sf): t.add(sf, arcname="ses.wav")
t.close(); print(f"NOT: paket hazır · görsel {sum(1 for f in cik if f)}/{len(cik)} · kart {'var' if kart else 'yok'}")
PY
