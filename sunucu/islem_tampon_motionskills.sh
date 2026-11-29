#!/bin/bash
# Tampon bölge: iart-ai motion-skills (MIT) seçili paketler — tiktok-video, kinetic-typography, data-animation, manim.
# Paketler yalıtılmış klasöre iner, reklam paragrafları temizlenir, güvenlik taraması yapılır, deneme Shorts'u Remotion ile üretilir.
# Yer: /opt/tampon/motionskills · Kapsayıcı --rm, port açmaz, sır okumaz, telemetri kapalı. Diğer uygulamalara dokunmaz.
set -u
KOK=/opt/tampon/motionskills
echo "NOT: sunucu: $(nproc) çekirdek · bellek kullanılabilir $(free -m | awk '/Mem/{print $7}') MB · disk boş $(df -h / | tail -1 | awk '{print $4}')"
BOS_GB=$(df -BG / | tail -1 | awk '{gsub("G","",$4); print $4}')
[ "${BOS_GB:-0}" -lt 8 ] && { echo "NOT: HATA disk boş alanı 8 GB altında, durduruldu"; exit 1; }
command -v docker >/dev/null || { echo "NOT: HATA docker yok"; exit 1; }
mkdir -p $KOK/repo $KOK/is $KOK/cikti $KOK/log $KOK/.home $KOK/onizleme
rm -f $KOK/log/*

# 1) Paketler + tarama + reklam temizliği
for n in tiktok-video-skills kinetic-typography-skills data-animation-skills manim-skills; do
  d=$KOK/repo/$n
  if [ -d $d/.git ]; then git -C $d fetch -q --depth 1 origin HEAD && git -C $d reset -q --hard FETCH_HEAD; else git clone -q --depth 1 https://github.com/iart-ai/$n.git $d; fi
  say() { grep -rIliE "$1" $d --exclude-dir=.git 2>/dev/null | wc -l; }
  python3 - "$d" <<'PY'
import re,glob,sys
for f in glob.glob(sys.argv[1]+'/skills/**/*.md',recursive=True):
    s=open(f).read()
    t=re.sub(r'\n## Built by the team behind iart\.ai.*\Z','\n',s,flags=re.S)
    t='\n'.join(l for l in t.split('\n') if 'iart' not in l)
    if t!=s: open(f,'w').write(t)
PY
  echo "NOT: paket $n @$(git -C $d log -1 --format=%h) · skill=$(find $d/skills -name SKILL.md | wc -l) · lisans=$(head -1 $d/LICENSE) · curl|sh=$(say 'curl[^|]*\|[[:space:]]*(ba)?sh') · gizli-komut=$(say 'ignore (all|previous) instructions|do not tell the user|system prompt') · ssh/çerez=$(say '\.ssh/id_|Login Data|Cookies\.sqlite') · kalan-reklam(skills)=$(grep -rli iart $d/skills | wc -l)"
done

# 2) İmaj: video15 tampon imajı varsa onu kullan, yoksa aynısını kur
IMAJ=tampon-video15:2
if ! docker image inspect $IMAJ >/dev/null 2>&1; then
  IMAJ=tampon-motionskills:1
  cat > $KOK/Dockerfile <<'DF'
FROM node:22-bookworm-slim
RUN apt-get update && apt-get install -y --no-install-recommends \
    python3 git ffmpeg ca-certificates curl \
    libnss3 libdbus-1-3 libatk1.0-0 libatk-bridge2.0-0 libgbm1 libasound2 libxrandr2 libxkbcommon0 libxshmfence1 \
    libxfixes3 libxcomposite1 libxdamage1 libpango-1.0-0 libcairo2 libcups2 libdrm2 libxss1 libgtk-3-0 libatomic1 \
    fonts-dejavu fonts-noto-color-emoji fonts-liberation \
 && rm -rf /var/lib/apt/lists/*
RUN useradd -m -u 1500 tampon
USER tampon
DF
  docker build -q -t $IMAJ $KOK >/dev/null 2>$KOK/log/build.err || { echo "NOT: HATA imaj: $(tail -3 $KOK/log/build.err | tr '\n' ' ' | cut -c1-200)"; exit 1; }
fi
echo "NOT: imaj $IMAJ"

rm -rf $KOK/is/*; cp -r sunucu/tampon_motionskills/* $KOK/is/
chown -R 1500:1500 $KOK
RUN="docker run --rm --memory 4096m --cpus 3 --pids-limit 2048 --shm-size 1g --security-opt no-new-privileges --cap-drop ALL \
 -e HOME=/work/.home -e DO_NOT_TRACK=1 -e REMOTION_DISABLE_TELEMETRY=1 -e NPM_CONFIG_UPDATE_NOTIFIER=false -e NPM_CONFIG_FUND=false -e NPM_CONFIG_AUDIT=false \
 -v $KOK:/work -w /work $IMAJ"

# 3) Deneme Shorts'u (skill kurallarıyla yazılmış Remotion sahnesi)
b=$(date +%s)
$RUN timeout 1500 bash -c "cd /work/is/lvl_short && npm install -s >/dev/null && npx remotion render src/index.ts Short /work/cikti/lvl_en_yuksek_5_bina.mp4 --codec h264 --crf 20 --concurrency 3" > $KOK/log/render.log 2>&1
k=$?; echo "NOT: TEST render: $([ $k -eq 0 ] && echo BAŞARILI || echo "HATA kod=$k") · $(( $(date +%s) - b )) sn · $(grep -v '^\s*$' $KOK/log/render.log | tail -1 | tr -d '\r' | cut -c1-150)"
[ $k -ne 0 ] && grep -v '^\s*$' $KOK/log/render.log | tail -12 | cut -c1-180 | sed 's/^/NOT: [render] /'

for f in $KOK/cikti/*.mp4; do [ -f "$f" ] || continue
  echo "NOT: ÇIKTI $(basename $f): $(du -h $f | cut -f1) · $(ffprobe -v error -show_entries stream=width,height -show_entries format=duration -of csv=p=0 $f 2>/dev/null | tr '\n' ' ')"
done
mkdir -p /opt/tampon/disari && cd $KOK && tar czf /opt/tampon/disari/motionskills.tgz cikti && echo "NOT: paket $(du -h /opt/tampon/disari/motionskills.tgz | cut -f1)"
echo "NOT: tampon disk: $(du -sh $KOK | cut -f1)"
