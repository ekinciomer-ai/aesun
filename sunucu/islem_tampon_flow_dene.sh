#!/bin/bash
# flow-tampon deneme: Google oturumunu kontrol eder, ekran görüntüsü alır; giriş varsa 1 ücretsiz görsel üretir.
# Çıktı: /opt/tampon/flow/cikti/<zaman>/ ve iş çıktısı olarak /opt/tampon/disari/flow_dene.tgz. Başka hiçbir şeye dokunmaz.
set -uo pipefail
D=/opt/tampon/flow; Z=$(date +%Y%m%d_%H%M%S); C=$D/cikti/$Z
docker ps --filter name=flow-tampon --format '{{.Status}}' | grep -q Up || { echo "NOT: HATA flow-tampon çalışmıyor"; exit 1; }
mkdir -p $C && chown 1500:1500 $C
cat > /tmp/flow_dene.mjs <<'J'
import fs from 'fs';
const C = process.env.C;
const { chromium } = await import('/app/node_modules/playwright/index.mjs');
const b = await chromium.connectOverCDP('http://127.0.0.1:9222');
const ctx = b.contexts()[0];
let pg = ctx.pages().find(p => p.url().includes('flow')) || ctx.pages()[0];
await pg.bringToFront();
await pg.goto('https://labs.google/fx/tools/flow', { waitUntil: 'domcontentloaded', timeout: 45000 }).catch(e => console.log('NOT: gezinme uyarısı ' + e.message.slice(0, 80)));
await pg.waitForTimeout(6000);
const url = pg.url(), baslik = await pg.title();
await pg.screenshot({ path: `${C}/ekran_once.png` });
const giris = !/accounts\.google|\/about/.test(url);
console.log(`NOT: sayfa ${url.slice(0, 70)} | ${baslik.slice(0, 40)} | giriş ${giris ? 'VAR' : 'YOK'}`);
await b.close().catch(() => {});
if (!giris) process.exit(3);
const lp = await import('/app/src/browser/launch-profile.js');
const gi = await import('/app/src/tools/generate-image.js');
await lp.launchKiaraProfile(false);
const t0 = Date.now();
try {
  const r = await gi.handleGenerateImage({
    prompt: 'Cappadocia fairy chimneys at sunrise, dozens of colorful hot air balloons floating over the valley, warm golden light, soft mist, cinematic wide composition, highly detailed, photorealistic',
    model: 'Nano Banana 2', ratio: '9:16', auto_confirm: true, project_name: 'Tampon Deneme',
  });
  const txt = JSON.stringify(r).slice(0, 600);
  console.log(`NOT: üretim sonucu (${Math.round((Date.now() - t0) / 1000)} sn): ${txt}`);
} catch (e) {
  console.log(`NOT: üretim HATA (${Math.round((Date.now() - t0) / 1000)} sn): ${String(e.message || e).slice(0, 300)}`);
}
const { getPage } = await import('/app/src/browser/connect.js');
try { await getPage().screenshot({ path: `${C}/ekran_sonra.png` }); } catch {}
process.exit(0);
J
docker cp /tmp/flow_dene.mjs flow-tampon:/tmp/flow_dene.mjs >/dev/null
timeout 900 docker exec -e C=/veri/cikti/$Z flow-tampon node /tmp/flow_dene.mjs 2>/tmp/flow_dene.err | grep '^NOT:'
k=${PIPESTATUS[0]}
[ $k -eq 3 ] && echo "NOT: GIRIS_YOK Google Flow oturumu açık değil"
[ $k -ne 0 ] && [ $k -ne 3 ] && echo "NOT: çalışma kodu $k · $(grep -iE 'error|hata' /tmp/flow_dene.err | tail -2 | tr '\n' ' ' | cut -c1-300)"
# Ekran görüntüleri (hesap bilgisi görünebilir) sunucuda kalır; dışarı yalnız üretilen görsel gider (açık depo kuralı).
# Üretilen dosyaları kalıcı klasöre al (kapsayıcı içi outputs → /veri/cikti)
docker exec flow-tampon sh -c "cp -r /app/outputs/images/. /veri/cikti/$Z/ 2>/dev/null; cp /app/screenshots-debug/*.png /veri/cikti/$Z/ 2>/dev/null; true"
echo "NOT: çıktı dosyaları: $(ls $C | tr '\n' ' ' | cut -c1-300)"
mkdir -p /opt/tampon/disari && (cd $C && ls flow_*.png >/dev/null 2>&1 && tar czf /opt/tampon/disari/flow_dene.tgz flow_*.png) && echo "NOT: geri gönderildi $(du -h /opt/tampon/disari/flow_dene.tgz | cut -f1)"
rm -f /tmp/flow_dene.mjs /tmp/flow_dene.err
