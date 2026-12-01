#!/bin/bash
# Salt okunur: fasulye POV deneme sesini (önbellek) iş günlüğüne base64 olarak basar (artifact indirilemeyen ortam için).
F=$(ls -t /opt/tampon/fasulye_pov/ses_*.wav 2>/dev/null | head -1)
[ -n "$F" ] || { echo "NOT: ses yok"; exit 0; }
T=/tmp/fses_$$.bin
if command -v ffmpeg >/dev/null; then ffmpeg -loglevel error -y -i "$F" -c:a libopus -b:a 48k -f ogg "$T" && K=ogg
else docker run --rm -v /opt/tampon/fasulye_pov:/i:ro aesun-tts:1 sh -c "ffmpeg -loglevel error -i /i/$(basename "$F") -c:a libopus -b:a 48k -f ogg -" > "$T" 2>/dev/null && [ -s "$T" ] && K=ogg || { gzip -c "$F" > "$T"; K=wavgz; }; fi
echo "NOT: ses $K $(stat -c %s "$T") bayt"
echo "SESBASLA $K"; base64 -w 100 "$T" | sed 's/^/B64:/'; echo "SESBITTI"; rm -f "$T"
