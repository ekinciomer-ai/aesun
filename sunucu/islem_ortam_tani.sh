#!/bin/bash
# Salt okunur teşhis: Freesound arama sayfasının biçimini ve önizleme bağlantı kalıbını gösterir.
python3 <<'PY'
import urllib.request, re
u = "https://freesound.org/search/?q=waves+night&f=license:%22Creative+Commons+0%22"
try:
    r = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36"}), timeout=60)
    h = r.read().decode("utf-8", "replace"); print("NOT: durum", r.status, "boyut", len(h))
    for k in set(re.findall(r'https?://[^"\' ]*previews[^"\' ]*', h))[:5] if False else list(set(re.findall(r'https?://[^"\' ]*previews[^"\' ]*', h)))[:6]: print("NOT: ön", k)
    for k in list(set(re.findall(r'/people/[^/"]+/sounds/[0-9]+/', h)))[:6]: print("NOT: ses", k)
    i = h.find("mp3"); print("NOT: parça", h[max(0,i-300):i+100].replace("\n"," ")[:400])
except Exception as e: print("NOT: hata", str(e)[:200])
PY
