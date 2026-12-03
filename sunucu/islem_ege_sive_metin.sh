#!/bin/bash
# Salt okunur: verilen YouTube videolarının başlığını (oEmbed) ve Türkçe altyazısını zaman damgalı yazdırır (Ege şivesi skill'i için). Ses indirilmez, klon yapılmaz.
set -u
T=/tmp/egesive_$$; python3 -m venv $T >/dev/null 2>&1 && $T/bin/pip -q install youtube-transcript-api yt-dlp >/dev/null 2>&1
$T/bin/python - <<'PY'
import json, urllib.request, urllib.parse
from youtube_transcript_api import YouTubeTranscriptApi
V = ["83IpmHJHMfk", "cioCcMC_rGc", "O4LgupOuPNI", "7bJDvW-FoDM", "7gWfkpp_kkI"]
api = YouTubeTranscriptApi()
for v in V:
    try:
        o = json.load(urllib.request.urlopen("https://www.youtube.com/oembed?format=json&url=" + urllib.parse.quote("https://www.youtube.com/watch?v=" + v), timeout=30))
        print(f"VIDEO {v} | {o.get('title')} | {o.get('author_name')}")
    except Exception as e: print(f"VIDEO {v} | başlık yok {str(e)[:60]}")
    try:
        t = api.fetch(v, languages=["tr"])
        for s in t: print(f"S {v} {s.start:7.1f} {s.text.replace(chr(10),' ')}")
    except Exception as e: print(f"HATA {v} {str(e)[:200]}")
PY
rm -rf $T
