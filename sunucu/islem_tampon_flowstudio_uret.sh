#!/bin/bash
# Flow Studio üretim: sunucu/flowstudio_is/<IS>.json içindeki sahneleri sırayla üretir (her sahnenin kendi kredi tavanı var),
# çıkan dosyaları iş çıktısı olarak geri gönderir. IS varsayılanı: en yeni json. Başka hiçbir şeye dokunmaz.
set -uo pipefail
K=$(cd "$(dirname "$0")" && pwd)/flowstudio_is
F=${IS:+$K/$IS.json}; F=${F:-$(ls -t $K/*.json | head -1)}
[ -f "$F" ] || { echo "NOT: HATA iş dosyası yok"; exit 1; }
P=$(python3 -c "import json,sys;print(json.load(open(sys.argv[1]))['proje'])" "$F")
D=/opt/tampon/flowstudio
docker ps --filter name=flowstudio-tampon --format '{{.Status}}' | grep -q Up || { echo "NOT: HATA flowstudio-tampon çalışmıyor"; exit 1; }
echo "NOT: iş $(basename $F) · proje $P · $(python3 -c "import json,sys;print(len(json.load(open(sys.argv[1]))['sahneler']))" "$F") sahne"
docker cp "$F" flowstudio-tampon:/tmp/fs_is.json >/dev/null
cat > /tmp/fs_uret.mjs <<'J'
import fs from 'fs';
const is = JSON.parse(fs.readFileSync('/tmp/fs_is.json', 'utf8'));
const token = fs.readFileSync('/data/config/token', 'utf8').trim();
const api = async (m, body) => { const r = await fetch('http://127.0.0.1:8787/api/' + m, { method: 'POST', headers: { 'content-type': 'application/json', 'x-flow-token': token }, body: JSON.stringify(body) }); return r.json(); };
const gizle = s => String(s || '').replace(/[\w.+-]+@[\w-]+\.[\w.]+/g, '<e-posta>');
const o = await api('new_project', { title: is.proje.replace(/_/g, ' ') });
console.log('NOT: proje ' + gizle(o.title || o.error || '').slice(0, 80));
const t0 = Date.now();
const g = await api('generate', { project: is.proje, scenes: is.sahneler });
const ids = (g.jobs || []).map(j => j.id);
console.log(`NOT: gönderildi ${ids.length} iş ${gizle(g.error || '').slice(0, 300)}`);
let son = [];
for (let i = 0; i < 120 && ids.length; i++) {
  const w = await api('wait', { job_ids: ids, timeout_seconds: 60 });
  son = (w.jobs || []).filter(j => ids.includes(j.id));
  if (son.length && son.every(j => !['queued', 'running'].includes(j.status))) break;
  if (i % 3 === 0) console.log(`NOT: bekleniyor (${Math.round((Date.now() - t0) / 1000)} sn) ${son.map(j => j.status + ' ' + (j.progress || '')).join(' ; ').slice(0, 200)}`);
  await new Promise(r => setTimeout(r, 5000));
}
console.log(`NOT: bitti (${Math.round((Date.now() - t0) / 1000)} sn)`);
son.forEach((j, n) => console.log(`NOT:  sahne ${n + 1}: ${j.status} dosya=${(j.files || []).length} kredi=${j.credits ?? j.cost ?? '?'} ${gizle(j.error || j.note || '').slice(0, 400)}`));
J
docker cp /tmp/fs_uret.mjs flowstudio-tampon:/tmp/fs_uret.mjs >/dev/null
timeout 5400 docker exec flowstudio-tampon node /tmp/fs_uret.mjs 2>/tmp/fs_uret.err | grep '^NOT:'
k=${PIPESTATUS[0]}; rm -f /tmp/fs_uret.mjs
[ $k -ne 0 ] && echo "NOT: çalışma kodu $k · $(tail -3 /tmp/fs_uret.err | tr '\n' ' ' | sed -E 's/[[:alnum:]._%+-]+@[[:alnum:].-]+/<e-posta>/g' | cut -c1-300)"
rm -f /tmp/fs_uret.err
echo "NOT: klasör: $(ls $D/data/output/$P 2>/dev/null | tr '\n' ' ')"
Y=$(find $D/data/output/$P -type f \( -name '*.mp4' -o -name '*.jpeg' -o -name '*.jpg' -o -name '*.png' \) -mmin -120 2>/dev/null | sort)
mkdir -p /opt/tampon/disari; [ -n "$Y" ] && tar czf /opt/tampon/disari/flow_uret.tgz --transform 's#.*/#flow_#' $Y && echo "NOT: geri gönderildi $(du -h /opt/tampon/disari/flow_uret.tgz | cut -f1)"
