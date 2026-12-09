#!/bin/bash
# flow-tampon: son Flow projesindeki üretilmiş görselleri oturum içinden indirir (/opt/tampon/flow/cikti/<zaman>/),
# yalnız görselleri iş çıktısı olarak geri gönderir. Ekran görüntüsü dışarı çıkmaz. Başka hiçbir şeye dokunmaz.
set -uo pipefail
D=/opt/tampon/flow; Z=indir_$(date +%Y%m%d_%H%M%S); C=$D/cikti/$Z
docker ps --filter name=flow-tampon --format '{{.Status}}' | grep -q Up || { echo "NOT: HATA flow-tampon çalışmıyor"; exit 1; }
mkdir -p $C && chown 1500:1500 $C
cat > /tmp/flow_indir.mjs <<'J'
import fs from 'fs';
const C = process.env.C;
const { chromium } = await import('/app/node_modules/playwright/index.mjs');
const b = await chromium.connectOverCDP('http://127.0.0.1:9222');
const ctx = b.contexts()[0];
const pg = ctx.pages()[0];
await pg.goto('https://flow.google.com/?hl=en', { waitUntil: 'domcontentloaded', timeout: 45000 }).catch(() => {});
await pg.waitForTimeout(6000);
const proje = await pg.evaluate(() => { const a = document.querySelector('a[href*="/project/"]'); return a ? a.href : null; });
console.log('NOT: proje ' + (proje || 'YOK').replace(/^https:\/\/flow\.google\.com/, ''));
if (!proje) process.exit(5);
await pg.goto(proje, { waitUntil: 'domcontentloaded', timeout: 45000 }).catch(() => {});
await pg.waitForTimeout(9000);
for (const ad of [/^get started$/i, /^got it$/i, /^close$/i]) { const l = pg.getByRole('button', { name: ad }).first(); if (await l.isVisible().catch(() => false)) await l.click({ timeout: 4000 }).catch(() => {}); }
const imgs = await pg.evaluate(() => [...document.querySelectorAll('img')]
  .map(i => ({ src: i.currentSrc || i.src, w: i.naturalWidth, h: i.naturalHeight, alt: (i.alt || '').slice(0, 60) }))
  .filter(x => x.src && x.w >= 256 && x.h >= 256 && !/googleusercontent\.com\/a\//.test(x.src)));
const tekil = [...new Map(imgs.map(x => [x.src, x])).values()];
console.log(`NOT: görsel adayı ${tekil.length}: ` + tekil.map(x => `${x.w}x${x.h} ${x.alt}`).join(' ; ').slice(0, 400));
let n = 0;
for (const x of tekil.slice(0, 6)) {
  try {
    let buf;
    if (x.src.startsWith('data:')) buf = Buffer.from(x.src.split(',')[1], 'base64');
    else { const r = await ctx.request.get(x.src, { timeout: 60000 }); if (!r.ok()) throw new Error('HTTP ' + r.status()); buf = await r.body(); }
    const tur = buf[0] === 0x89 ? 'png' : buf[0] === 0xff ? 'jpg' : buf.slice(8, 12).toString() === 'WEBP' ? 'webp' : 'bin';
    n++; fs.writeFileSync(`${C}/flow_${String(n).padStart(2, '0')}.${tur}`, buf);
    console.log(`NOT: indirildi flow_${String(n).padStart(2, '0')}.${tur} ${(buf.length / 1024).toFixed(0)} KB ${x.w}x${x.h}`);
  } catch (e) { console.log('NOT: indirme hatası ' + String(e.message).slice(0, 120)); }
}
await b.close().catch(() => {});
process.exit(n ? 0 : 6);
J
docker cp /tmp/flow_indir.mjs flow-tampon:/tmp/flow_indir.mjs >/dev/null
timeout 400 docker exec -e C=/veri/cikti/$Z flow-tampon node /tmp/flow_indir.mjs 2>/tmp/flow_indir.err | grep '^NOT:'
k=${PIPESTATUS[0]}; rm -f /tmp/flow_indir.mjs
[ $k -ne 0 ] && echo "NOT: çalışma kodu $k · $(tail -2 /tmp/flow_indir.err | tr '\n' ' ' | cut -c1-250)"
rm -f /tmp/flow_indir.err
mkdir -p /opt/tampon/disari
(cd $C && ls flow_* >/dev/null 2>&1 && tar czf /opt/tampon/disari/flow_gorsel.tgz flow_*) && echo "NOT: geri gönderildi $(du -h /opt/tampon/disari/flow_gorsel.tgz | cut -f1)"
