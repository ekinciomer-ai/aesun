#!/bin/bash
# Fasulye POV deneme: seslendirmeyi iki parçada üretir (Gemini TTS uzun metinde yarıda kesiyor), birleştirir, günlüğe base64 basar.
set -u
G=$(/opt/aesun/kasa_coz.sh gemini_api_anahtar 2>/dev/null) || G=$(/opt/aesun/kasa_coz.sh gemini_api_key 2>/dev/null) || G=""
[ -n "$G" ] || { echo "NOT: gemini anahtarı yok"; exit 0; }
O=/opt/tampon/fasulye_pov; mkdir -p $O
python3 - "$G" "$O" sunucu/fasulye_pov01.json <<'PY'
import json, sys, base64, wave, time, urllib.request, urllib.error
G, O, IST = sys.argv[1:4]; U = "https://generativelanguage.googleapis.com/v1beta"
d = json.load(open(IST, encoding="utf-8")); satir = d["metin"].split("\n")
yon = ("Aşağıdaki Türkçe metni derin, tok, sinematik bir belgesel anlatıcısı gibi oku. Tempolu ve akıcı oku, sıkıcı ve yavaş olma; "
       "merak uyandır, gerilimli yerlerde sesini alçalt. Gemilerin battığı cümleleri ağır ve saygılı oku. "
       "Satırlar arasında sadece yarım saniye dur. Sadece metni oku, başka hiçbir şey söyleme:\n\n")
parca = [satir[:6], satir[6:]]; pcm = b""
for i, p in enumerate(parca):
    for model in ["gemini-2.5-flash-preview-tts", "gemini-3.1-flash-tts-preview", "gemini-2.5-pro-preview-tts"]:
        try:
            g = {"contents": [{"parts": [{"text": yon + "\n".join(p)}]}], "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": "Charon"}}}}}
            r = urllib.request.Request(f"{U}/models/{model}:generateContent", data=json.dumps(g).encode(), headers={"x-goog-api-key": G, "Content-Type": "application/json"}, method="POST")
            y = json.load(urllib.request.urlopen(r, timeout=300)); b = base64.b64decode(y["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
            print(f"NOT: parça {i+1} tamam ({model}, {len(b)/48000:.1f} sn)"); pcm += b + b"\x00\x00" * 12000; break
        except urllib.error.HTTPError as e: print(f"NOT: parça {i+1} {model} HTTP {e.code} {e.read().decode('utf-8','replace')[:120]}")
        except Exception as e: print(f"NOT: parça {i+1} {model} {str(e)[:120]}")
    time.sleep(3)
w = wave.open(f"{O}/ses2.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm); w.close()
PY
F=$O/ses2.wav; T=/tmp/fses_$$.bin; K=
if command -v ffmpeg >/dev/null; then ffmpeg -loglevel error -y -i "$F" -c:a libopus -b:a 48k -f ogg "$T" && K=ogg; fi
[ -n "$K" ] || { docker run --rm -v $O:/i:ro aesun-tts:1 sh -c "ffmpeg -loglevel error -i /i/ses2.wav -c:a libopus -b:a 48k -f ogg -" > "$T" 2>/dev/null && [ -s "$T" ] && K=ogg || { gzip -c "$F" > "$T"; K=wavgz; }; }
echo "NOT: ses2 $K $(stat -c %s "$T") bayt · $(md5sum < "$T" | cut -c1-8)"
echo "SESBASLA $K"; base64 -w 100 "$T" | sed 's/^/B64:/'; echo "SESBITTI"; rm -f "$T"
