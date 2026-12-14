#!/bin/bash
# vids-tampon teşhis (salt okuma): Chrome'daki Vids sekmesinin başlığı, görünen metni (e-posta gizli) ve ekran görüntüsü.
set -uo pipefail
docker ps --filter name=vids-tampon --format '{{.Status}}' | grep -q Up || { echo "NOT: HATA vids-tampon çalışmıyor"; exit 1; }
cat > /tmp/vt.mjs <<'J'
import { chromium } from 'playwright-core';
const b = await chromium.connectOverCDP('http://127.0.0.1:' + (process.env.VIDS_MCP_CDP_PORT || 9333));
const ps = b.contexts()[0].pages();
const gizle = s => s.replace(/[\w.+-]+@[\w-]+\.[\w.]+/g, '<e-posta>');
console.log('NOT: sekmeler: ' + ps.map(p => p.url().slice(0, 70)).join(' ; '));
const p = ps.find(x => /docs\.google\.com\/videos|accounts\.google\.com/.test(x.url()));
if (p) {
  console.log('NOT: vids sekmesi başlık: ' + gizle(await p.title()));
  const t = await p.evaluate(() => document.body.innerText).catch(() => '');
  console.log('NOT: görünen metin: ' + gizle(t.replace(/\s+/g, ' ')).slice(0, 700));
  await p.screenshot({ path: '/data/vids/home/tani.png' });
}
process.exit(0);
J
docker cp /tmp/vt.mjs vids-tampon:/app/vt.mjs >/dev/null 2>&1 || cp /tmp/vt.mjs /opt/tampon/flowstudio/data/vids/home/vt.mjs
timeout 120 docker exec -w /app vids-tampon node vt.mjs 2>&1 | grep '^NOT:' ; rm -f /tmp/vt.mjs
mkdir -p /opt/tampon/disari
[ -f /opt/tampon/flowstudio/data/vids/home/tani.png ] && tar czf /opt/tampon/disari/vids_tani.tgz -C /opt/tampon/flowstudio/data/vids/home tani.png && echo "NOT: ekran görüntüsü geri gönderildi"
