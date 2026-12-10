#!/bin/bash
# Flow Studio deneme. TUR=gorsel (varsayılan): 1 dikey 9:16 görsel, 2K (ücretsiz).
# TUR=video: o görselden başlayan 6 sn dikey video (Omni 1.2 Flash, 720p, kredi tavanı 25).
# Yalnız üretilen dosyalar iş çıktısı olarak geri gelir. Başka hiçbir şeye dokunmaz.
set -uo pipefail
TUR=${TUR:-gorsel}
D=/opt/tampon/flowstudio; P=Kapadokya_Deneme
docker ps --filter name=flowstudio-tampon --format '{{.Status}}' | grep -q Up || { echo "NOT: HATA flowstudio-tampon çalışmıyor"; exit 1; }
if [ "$TUR" = video ]; then
  ILK=$(ls -t $D/data/output/$P/*.png $D/data/output/$P/*.jpg $D/data/output/$P/*.jpeg $D/data/output/$P/*.webp 2>/dev/null | head -1)
  [ -z "$ILK" ] && { echo "NOT: HATA önce görsel denemesi gerekli"; exit 1; }
  ILK=/data/output/$P/$(basename "$ILK")
  SAHNE="{\"prompt\":\"Slow cinematic drone push-in over Cappadocia fairy chimneys at sunrise, hot air balloons gently rising and drifting, soft morning mist moving through the valley, warm golden light, ambient wind sound\",\"type\":\"video\",\"model\":\"Omni 1.2 Flash\",\"aspect_ratio\":\"9:16\",\"duration\":6,\"resolution\":\"720p\",\"max_credits\":25,\"first_frame\":\"$ILK\"}"
else
  SAHNE='{"prompt":"Cappadocia fairy chimneys at sunrise, dozens of colorful hot air balloons floating over the valley, warm golden light, soft mist, vertical portrait 9:16 aspect ratio, tall frame, cinematic composition, highly detailed, photorealistic","type":"image","max_credits":0,"download_quality":"upscaled"}'
fi
cat > /tmp/fs_dene.mjs <<'J'
import fs from 'fs';
const token = fs.readFileSync('/data/config/token', 'utf8').trim();
const api = async (m, body) => { const r = await fetch('http://127.0.0.1:8787/api/' + m, { method: 'POST', headers: { 'content-type': 'application/json', 'x-flow-token': token, 'host': '127.0.0.1:8787' }, body: JSON.stringify(body) }); return r.json(); };
const kisa = o => JSON.stringify(o).replace(/[\w.+-]+@[\w-]+\.[\w.]+/g, '<e-posta>').slice(0, 500);
try { console.log('NOT: durum ' + kisa(await api('status', { detailed: true }))); } catch (e) { console.log('NOT: durum HATA ' + e.message); }
// Flow'da açık proje yoksa en yenisini aç (yoksa yeni proje oluştur)
try { const st = await api('status', { detailed: false }); const pr = st?.flow?.projects || [];
  const ad = pr.find(x => x === 'Tampon Deneme') || pr[0];
  const o = ad ? await api('open_project', { project: ad }) : await api('new_project', { title: 'Tampon Deneme' });
  console.log('NOT: proje açıldı ' + kisa(o).slice(0, 160)); } catch (e) { console.log('NOT: proje açma HATA ' + e.message); }
const t0 = Date.now();
const g = await api('generate', { project: process.env.P, scenes: [JSON.parse(process.env.SAHNE)] });
console.log('NOT: gönderildi ' + kisa(g));
const ids = (g.jobs || []).map(j => j.id);
let son, is;
for (let i = 0; i < 60; i++) {
  son = await api('wait', { job_ids: ids, timeout_seconds: 60 });
  is = (son.jobs || []).filter(j => ids.includes(j.id));
  if (is.length && is.every(j => !['queued', 'running'].includes(j.status))) break;
  if (i % 3 === 0) console.log(`NOT: bekleniyor (${Math.round((Date.now() - t0) / 1000)} sn) ${is.map(j => j.status + ' ' + (j.progress || '')).join(' ; ').slice(0, 160)}`);
  await new Promise(r => setTimeout(r, 5000));
}
son = is;
console.log(`NOT: bitti (${Math.round((Date.now() - t0) / 1000)} sn) ` + (son || []).map(j => `${j.status} dosya=${(j.files||[]).length} ${(j.error||j.note||"").replace(/[\w.+-]+@[\w-]+\.[\w.]+/g,"<e-posta>").slice(0,1500)}`).join(" ; "));
J
docker cp /tmp/fs_dene.mjs flowstudio-tampon:/tmp/fs_dene.mjs >/dev/null
timeout 3600 docker exec -e P=$P -e SAHNE="$SAHNE" flowstudio-tampon node /tmp/fs_dene.mjs 2>/tmp/fs_dene.err | grep '^NOT:'
k=${PIPESTATUS[0]}; rm -f /tmp/fs_dene.mjs
[ $k -ne 0 ] && echo "NOT: çalışma kodu $k · $(tail -3 /tmp/fs_dene.err | tr '\n' ' ' | sed -E 's/[[:alnum:]._%+-]+@[[:alnum:].-]+/<e-posta>/g' | cut -c1-300)"
rm -f /tmp/fs_dene.err
echo "NOT: proje klasörü: $(ls -t $D/data/output/$P 2>/dev/null | head -8 | tr '\n' ' ')"
mkdir -p /opt/tampon/disari
YENI=$(find $D/data/output/$P -type f \( -name '*.png' -o -name '*.jpg' -o -name '*.jpeg' -o -name '*.webp' -o -name '*.mp4' \) -mmin -70 2>/dev/null)
[ -n "$YENI" ] && tar czf /opt/tampon/disari/flow_$TUR.tgz --transform 's#.*/#flow_#' $YENI && echo "NOT: geri gönderildi $(du -h /opt/tampon/disari/flow_$TUR.tgz | cut -f1)"
