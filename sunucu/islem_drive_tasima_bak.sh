#!/bin/bash
# Salt okur: Drive'a taşıma ön kontrolü (kota, yedek kopyasının güncelliği, yayınlanmış videoların boyutu). Silme/yazma yok.
C=/opt/aesun/drive/rclone.conf; RC="timeout 180 rclone --config $C"
echo "NOT: disk boş $(df -h / | awk 'NR==2{print $4" ("$5" dolu)"}')"
echo "NOT: Drive kota: $($RC about gdrive: 2>&1 | tr '\n' ' ' | head -c 200)"
echo "NOT: Drive yedek: $($RC size gdrive:aesun-yedek/restic 2>&1 | tr '\n' ' ' | head -c 160)"
echo "NOT: yerel yedek: $(du -sh /var/yedek/restic | cut -f1) · son dış kopya: $(tail -1 /var/log/aesun-dis-kopya.log 2>/dev/null | cut -c1-120)"
python3 - <<'P'
import json, os, glob
d = json.load(open('/opt/aesun/havuz/havuz.json'))
it = d.get('videolar', d) if isinstance(d, dict) else d
it = list(it.values()) if isinstance(it, dict) else it
dur = {}
for x in it:
    if isinstance(x, dict) and x.get('kod'): dur[x['kod']] = x.get('durum')
from collections import Counter
print('NOT: havuz durumları:', dict(Counter(dur.values())))
def boy(fs): return sum(os.path.getsize(f) for f in fs) / 1e9
hv = glob.glob('/opt/aesun/havuz/video/*')
yay = [f for f in hv if dur.get(os.path.splitext(os.path.basename(f))[0]) == 'yayinda']
print(f'NOT: havuz/video toplam {boy(hv):.1f} GB, yayında olanlar {len(yay)} dosya {boy(yay):.1f} GB')
vb = glob.glob('/opt/aesun/video_bekleyen/*')
vy = [f for f in vb if dur.get(os.path.splitext(os.path.basename(f))[0]) == 'yayinda']
vh = [f for f in vb if os.path.splitext(os.path.basename(f))[0] in dur]
print(f'NOT: video_bekleyen toplam {boy(vb):.1f} GB ({len(vb)}), havuza teslim edilmiş adla eşleşen {len(vh)} dosya {boy(vh):.1f} GB, yayında {len(vy)} dosya {boy(vy):.1f} GB')
for k in ('/opt/aesun/youtube/medya', '/opt/aesun/tiktok'):
    fs = glob.glob(k + '/**/*.mp4', recursive=True)
    print(f'NOT: {k}: {len(fs)} mp4 {boy(fs):.1f} GB')
P
exit 0
