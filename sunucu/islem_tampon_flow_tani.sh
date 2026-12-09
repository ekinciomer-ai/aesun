#!/bin/bash
# flow-tampon teşhis (salt okuma): Flow ekranındaki düğme/bağlantı yazılarını listeler (dil tespiti), ?hl=en ile karşılaştırır.
# E-posta içeren yazılar ve uzun metinler yazdırılmaz.
set -uo pipefail
docker ps --filter name=flow-tampon --format '{{.Status}}' | grep -q Up || { echo "NOT: HATA flow-tampon çalışmıyor"; exit 1; }
cat > /tmp/flow_tani.mjs <<'J'
const { chromium } = await import('/app/node_modules/playwright/index.mjs');
const b = await chromium.connectOverCDP('http://127.0.0.1:9222');
const pg = b.contexts()[0].pages()[0];
for (const u of ['https://labs.google/fx/tools/flow', 'https://labs.google/fx/tools/flow?hl=en']) {
  await pg.goto(u, { waitUntil: 'domcontentloaded', timeout: 45000 }).catch(() => {});
  await pg.waitForTimeout(7000);
  const t = await pg.evaluate(() => [...document.querySelectorAll('button,a,[role=button],[role=tab]')]
    .filter(e => e.offsetParent !== null)
    .map(e => (e.innerText || e.getAttribute('aria-label') || '').trim().replace(/\s+/g, ' '))
    .filter(x => x && x.length < 40 && !x.includes('@')));
  console.log(`NOT: [${u.includes('hl=') ? 'hl=en' : 'varsayılan'}] ${pg.url().slice(0, 60)} lang=${await pg.evaluate(() => document.documentElement.lang)}`);
  console.log(`NOT:   düğmeler: ${[...new Set(t)].slice(0, 40).join(' | ').slice(0, 900)}`);
}
await b.close().catch(() => {});
J
docker cp /tmp/flow_tani.mjs flow-tampon:/tmp/flow_tani.mjs >/dev/null
timeout 300 docker exec flow-tampon node /tmp/flow_tani.mjs 2>&1 | grep '^NOT:' || echo "NOT: HATA teşhis çalışmadı"
rm -f /tmp/flow_tani.mjs
