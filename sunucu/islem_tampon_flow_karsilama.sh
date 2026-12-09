#!/bin/bash
# flow-tampon: ilk giriş karşılama/şart penceresini tamamlar (sona kaydır → Continue/I agree), "New project" görününce
# deneme görselini (islem_tampon_flow_dene.sh) çalıştırır. Başka hiçbir şeye dokunmaz. E-posta içeren yazı yazdırılmaz.
set -uo pipefail
docker ps --filter name=flow-tampon --format '{{.Status}}' | grep -q Up || { echo "NOT: HATA flow-tampon çalışmıyor"; exit 1; }
cat > /tmp/flow_kars.mjs <<'J'
const { chromium } = await import('/app/node_modules/playwright/index.mjs');
const b = await chromium.connectOverCDP('http://127.0.0.1:9222');
const pg = b.contexts()[0].pages()[0];
await pg.goto('https://flow.google.com/?hl=en', { waitUntil: 'domcontentloaded', timeout: 45000 }).catch(() => {});
await pg.waitForTimeout(7000);
const temiz = a => [...new Set(a)].filter(x => x && x.length < 60 && !x.includes('@'));
const dugmeler = () => pg.evaluate(() => [...document.querySelectorAll('button,a,[role=button],[role=checkbox],input[type=checkbox]')]
  .filter(e => e.offsetParent !== null).map(e => (e.innerText || e.getAttribute('aria-label') || e.type || '').trim().replace(/\s+/g, ' ')));
const pencere = () => pg.evaluate(() => [...document.querySelectorAll('[role=dialog] h1,[role=dialog] h2,[role=dialog] h3,[role=alertdialog] h2,h1,h2')]
  .filter(e => e.offsetParent !== null).map(e => e.innerText.trim().replace(/\s+/g, ' ').slice(0, 70)).slice(0, 4).join(' / '));
const yeni = () => pg.getByRole('button', { name: /new project/i }).first().isVisible().catch(() => false);
for (let i = 0; i < 20 && !(await yeni()); i++) {
  console.log(`NOT: adım ${i + 1}: başlık «${(await pencere()).replace(/@\S+/g, '')}»`);
  // pencerenin kaydırılabilir alanlarını sona kaydır
  await pg.evaluate(() => document.querySelectorAll('*').forEach(e => { if (e.scrollHeight > e.clientHeight + 20 && getComputedStyle(e).overflowY.match(/auto|scroll/)) e.scrollTop = e.scrollHeight; }));
  const sb = pg.getByRole('button', { name: /scroll to bottom/i }).first();
  if (await sb.isVisible().catch(() => false)) { await sb.click({ timeout: 5000 }).catch(() => {}); await pg.waitForTimeout(800); }
  // görünür işaretlenmemiş onay kutuları
  for (const cb of await pg.getByRole('checkbox').all()) { if (await cb.isVisible().catch(() => false) && !(await cb.isChecked().catch(() => true))) await cb.check({ timeout: 4000 }).catch(() => {}); }
  let tik = '';
  for (const ad of [/^i agree$/i, /^accept/i, /^agree/i, /^get started$/i, /^done$/i, /^got it$/i, /^start creating/i, /^continue$/i, /^next$/i]) {
    const l = pg.getByRole('button', { name: ad }).first();
    if (await l.isVisible().catch(() => false) && await l.isEnabled().catch(() => false)) { await l.click({ timeout: 5000 }).catch(() => {}); tik = String(ad); break; }
  }
  console.log(`NOT:   tıklanan: ${tik || 'yok'}`);
  await pg.waitForTimeout(2000);
  if (!tik) break;
}
const ok = await yeni();
console.log(`NOT: New project düğmesi: ${ok ? 'GÖRÜNÜYOR' : 'YOK'} · adres ${pg.url().slice(0, 60)}`);
console.log('NOT: son düğmeler: ' + temiz(await dugmeler()).slice(0, 40).join(' | ').slice(0, 900));
await b.close().catch(() => {});
process.exit(ok ? 0 : 4);
J
docker cp /tmp/flow_kars.mjs flow-tampon:/tmp/flow_kars.mjs >/dev/null
timeout 400 docker exec flow-tampon node /tmp/flow_kars.mjs 2>/tmp/flow_kars.err | grep '^NOT:'
k=${PIPESTATUS[0]}; rm -f /tmp/flow_kars.mjs
[ $k -ne 0 ] && [ $k -ne 4 ] && echo "NOT: çalışma kodu $k · $(tail -2 /tmp/flow_kars.err | tr '\n' ' ' | cut -c1-250)"
rm -f /tmp/flow_kars.err
if [ $k -eq 0 ]; then echo "NOT: karşılama tamam → deneme görseli"; bash "$(dirname "$0")/islem_tampon_flow_dene.sh"; fi
