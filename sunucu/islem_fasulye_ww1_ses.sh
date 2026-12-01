#!/bin/bash
# Savaşlar ve Fasulyeler · 1. Dünya Savaşı: seslendirme parça parça (Gemini TTS, tek ses Charon, tek model kilitli), önbellekli.
# Çıktı: birleşik ses + parça süreleri; iş günlüğüne base64 (artifact indirilemeyen ortam için). Önbellek: /opt/tampon/fasulye_ww1
set -u
G=$(/opt/aesun/kasa_coz.sh gemini_api_anahtar 2>/dev/null) || G=""
[ -n "$G" ] || { echo "NOT: gemini anahtarı yok"; exit 0; }
O=/opt/tampon/fasulye_ww1; mkdir -p $O
python3 - "$G" "$O" video/fasulye_ww1/metin_tr.json <<'PY'
import json, sys, base64, wave, time, hashlib, os, urllib.request, urllib.error
G, O, IST = sys.argv[1:4]; U = "https://generativelanguage.googleapis.com/v1beta"
d = json.load(open(IST, encoding="utf-8")); M = d["model"]
yon = ("Aşağıdaki Türkçe metni derin, tok, sinematik bir belgesel anlatıcısı gibi oku. Tempolu ve akıcı oku, sıkıcı olma; "
       "merak uyandır, esprili cümlelerde hafif gülümseyen bir ton kullan, kayıp ve ölüm anlatılan cümlelerde ağır ve saygılı oku. "
       "Cümleler arasında kısa dur. Sadece metni oku, başka hiçbir şey söyleme:\n\n")
sure = {}; pcm_all = b""
for p in d["parcalar"]:
    f = f"{O}/{p['id']}_" + hashlib.md5((yon + p["metin"] + M + d["ses"]).encode()).hexdigest()[:8] + ".pcm"
    if not os.path.exists(f):
        for den in range(3):
            try:
                g = {"contents": [{"parts": [{"text": yon + p["metin"]}]}], "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": d["ses"]}}}}}
                r = urllib.request.Request(f"{U}/models/{M}:generateContent", data=json.dumps(g).encode(), headers={"x-goog-api-key": G, "Content-Type": "application/json"}, method="POST")
                y = json.load(urllib.request.urlopen(r, timeout=300)); b = base64.b64decode(y["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
                open(f, "wb").write(b); break
            except urllib.error.HTTPError as e: print(f"NOT: {p['id']} HTTP {e.code} {e.read().decode('utf-8','replace')[:120]}"); time.sleep(20)
            except Exception as e: print(f"NOT: {p['id']} {str(e)[:120]}"); time.sleep(10)
        time.sleep(2)
    if os.path.exists(f):
        b = open(f, "rb").read(); sure[p["id"]] = round(len(b) / 48000, 2); pcm_all += b + b"\x00\x00" * 14400  # 0,6 sn ara
    else: sure[p["id"]] = None
w = wave.open(f"{O}/ses.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm_all); w.close()
json.dump(sure, open(f"{O}/sure.json", "w"))
print(f"NOT: ses {len(pcm_all)/48000/60:.1f} dk · eksik parça: {[k for k,v in sure.items() if not v]}")
print("SURELER " + json.dumps(sure))
PY
T=/tmp/fses_$$.bin; K=
if command -v ffmpeg >/dev/null; then ffmpeg -loglevel error -y -i $O/ses.wav -c:a libopus -b:a 40k -f ogg "$T" && K=ogg; fi
[ -n "$K" ] || { docker run --rm -v $O:/i:ro aesun-tts:1 sh -c "ffmpeg -loglevel error -i /i/ses.wav -c:a libopus -b:a 40k -f ogg -" > "$T" 2>/dev/null && [ -s "$T" ] && K=ogg; }
echo "NOT: ses paketi $K $(stat -c %s "$T") bayt · $(md5sum < "$T" | cut -c1-8)"
echo "SESBASLA $K"; base64 -w 100 "$T" | sed 's/^/B64:/'; echo "SESBITTI"; rm -f "$T"
