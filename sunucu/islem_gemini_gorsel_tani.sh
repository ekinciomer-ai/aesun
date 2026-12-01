#!/bin/bash
# Salt okunur teşhis: kasadaki gemini anahtarlarıyla tek bir küçük görsel isteği dener, sadece durum kodu ve hata özetini basar (anahtar basılmaz).
V=$(docker volume inspect aesun_aesun_veri -f '{{.Mountpoint}}' 2>/dev/null)
for f in $(ls "$V"/kasa/*.sifreli 2>/dev/null | xargs -n1 basename | sed 's/\.sifreli$//' | grep -i gemini); do
  K=$(/opt/aesun/kasa_coz.sh "$f" 2>/dev/null) || continue
  python3 - "$K" "$f" <<'PY'
import json, sys, urllib.request, urllib.error
K, ad = sys.argv[1:3]; U = "https://generativelanguage.googleapis.com/v1beta"
for m in ["gemini-2.5-flash-image", "gemini-3.1-flash-image-preview", "gemini-3-pro-image-preview"]:
    g = {"contents": [{"parts": [{"text": "a small red bean cartoon, white background"}]}], "generationConfig": {"responseModalities": ["IMAGE"]}}
    r = urllib.request.Request(f"{U}/models/{m}:generateContent", data=json.dumps(g).encode(), headers={"x-goog-api-key": K, "Content-Type": "application/json"}, method="POST")
    try:
        y = json.load(urllib.request.urlopen(r, timeout=120)); ok = any("inlineData" in p for p in y["candidates"][0]["content"]["parts"])
        print(f"NOT: {ad} {m} OK görsel={'var' if ok else 'yok'}")
    except urllib.error.HTTPError as e:
        b = e.read().decode("utf-8", "replace"); 
        try: j = json.loads(b)["error"]; msg = j.get("message", "")[:220]
        except Exception: msg = b[:200]
        print(f"NOT: {ad} {m} HTTP {e.code} {msg}")
    except Exception as e: print(f"NOT: {ad} {m} {str(e)[:120]}")
PY
done
