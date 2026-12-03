#!/bin/bash
# Salt okunur analiz: 5 videonun sesini geçici indirir, faster-whisper (small, CPU) ile zaman damgalı yazıya döker, sesi siler. Klon/yayın yok.
set -u
T=/tmp/egew_$$; mkdir -p $T/a; python3 -m venv $T/v >/dev/null 2>&1 && $T/v/bin/pip -q install yt-dlp faster-whisper >/dev/null 2>&1 || { echo "NOT: kurulum hatası"; exit 0; }
for v in 83IpmHJHMfk cioCcMC_rGc O4LgupOuPNI 7bJDvW-FoDM 7gWfkpp_kkI; do
  timeout 300 $T/v/bin/yt-dlp -q -f "bestaudio" -x --audio-format mp3 -o "$T/a/$v.%(ext)s" "https://www.youtube.com/watch?v=$v" 2>&1 | tail -2 | sed 's/^/NOT: ytdlp /'
done
ls $T/a | sed 's/^/NOT: dosya /'
timeout 7000 $T/v/bin/python - "$T/a" <<'PY'
import sys, os
from faster_whisper import WhisperModel
m = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=2)
for f in sorted(os.listdir(sys.argv[1])):
    v = f.split(".")[0]
    seg, info = m.transcribe(os.path.join(sys.argv[1], f), language="tr", beam_size=3, vad_filter=True)
    print(f"VIDEO {v} süre {info.duration:.0f} sn", flush=True)
    for s in seg: print(f"S {v} {s.start:6.1f}-{s.end:6.1f} {s.text.strip()}", flush=True)
PY
rm -rf $T
