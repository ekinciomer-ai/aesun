#!/bin/bash
# flow-tampon deneme: Google oturumunu kontrol eder, ekran görüntüsü alır; giriş varsa 1 ücretsiz görsel üretir.
# Çıktı: /opt/tampon/flow/cikti/<zaman>/ ve iş çıktısı olarak /opt/tampon/disari/flow_dene.tgz. Başka hiçbir şeye dokunmaz.
set -uo pipefail
D=/opt/tampon/flow; Z=$(date +%Y%m%d_%H%M%S); C=$D/cikti/$Z
docker ps --filter name=flow-tampon --format '{{.Status}}' | grep -q Up || { echo "NOT: HATA flow-tampon çalışmıyor"; exit 1; }
mkdir -p $C && chown 1500:1500 $C
# Ayar dosyası kur betiğindeki tam sürümle değiştirilir (model listeleri dahil)
cat > /tmp/flow_ayar.json <<'A'
{
  "flowUrl": "https://flow.google.com/?hl=en",
  "expectedAccount": "",
  "chromeUserDataDir": "/veri/profil",
  "chromePath": "/usr/bin/google-chrome",
  "cdpPort": 9222,
  "headless": false,
  "videoGenerationTimeoutMs": 600000,
  "imageModels": { "Nano Banana 3": "nano-banana-3", "Nano Banana Pro": "nano-banana-pro", "Nano Banana 2": "nano-banana-2", "Imagen 4": "imagen-4" },
  "videoModels": { "Omni Flash": "omni-flash", "Veo 3.1 - Lite": "veo-3.1-lite", "Veo 3.1 - Fast": "veo-3.1-fast", "Veo 3.1 - Quality": "veo-3.1-quality" },
  "ratios": ["16:9", "4:3", "1:1", "3:4", "9:16"],
  "videoRatios": ["9:16", "16:9"],
  "durations": ["4s", "6s", "8s", "10s"],
  "outputDir": "/veri/cikti"
}
A
cp /tmp/flow_ayar.json $D/ayar/flow.config.json; docker cp /tmp/flow_ayar.json flow-tampon:/app/config/flow.config.json >/dev/null; rm -f /tmp/flow_ayar.json
# Çalışan kapsayıcıya: İngilizce arayüz adresi + flow.google.com uyum yaması (kur betiğiyle aynı)
docker exec flow-tampon sh -c "sed -i 's#\"flowUrl\": \"[^\"]*\"#\"flowUrl\": \"https://flow.google.com/?hl=en\"#' /app/config/flow.config.json && sed -i \"s#'https://labs.google' + href#location.origin + href#\" /app/src/navigation/project-navigator.js" \
  && echo "NOT: ayar: $(docker exec flow-tampon grep -o '"flowUrl": "[^"]*"' /app/config/flow.config.json) · yama $(docker exec flow-tampon grep -c 'location.origin + href' /app/src/navigation/project-navigator.js)"
cat > /tmp/flow_dene.mjs <<'J'
import fs from 'fs';
const C = process.env.C;
const { chromium } = await import('/app/node_modules/playwright/index.mjs');
const b = await chromium.connectOverCDP('http://127.0.0.1:9222');
const ctx = b.contexts()[0];
let pg = ctx.pages().find(p => p.url().includes('flow')) || ctx.pages()[0];
await pg.bringToFront();
await pg.goto('https://flow.google.com/?hl=en', { waitUntil: 'domcontentloaded', timeout: 45000 }).catch(e => console.log('NOT: gezinme uyarısı ' + e.message.slice(0, 80)));
await pg.waitForTimeout(6000);
// Tanıtım/karşılama pencerelerini kapat (Next/Got it/Skip/Close/Done), en çok 8 kez
const dugmeler = async () => pg.evaluate(() => [...document.querySelectorAll('button,a,[role=button],[role=tab]')]
  .filter(e => e.offsetParent !== null).map(e => (e.innerText || e.getAttribute('aria-label') || '').trim().replace(/\s+/g, ' '))
  .filter(x => x && x.length < 40 && !x.includes('@')));
for (let i = 0; i < 8; i++) {
  let tik = false;
  for (const ad of ['Next', 'Got it', 'Skip', 'Done', 'Close', 'Dismiss', 'Get started', 'Continue', 'Accept', 'I agree']) {
    const l = pg.getByRole('button', { name: ad, exact: true }).first();
    if (await l.isVisible().catch(() => false)) { await l.click({ timeout: 5000 }).catch(() => {}); tik = true; console.log('NOT: tanıtım düğmesi: ' + ad); await pg.waitForTimeout(1500); break; }
  }
  if (!tik) { await pg.keyboard.press('Escape').catch(() => {}); break; }
}
console.log('NOT: ana ekran düğmeleri: ' + [...new Set(await dugmeler())].slice(0, 30).join(' | ').slice(0, 700));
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
const kapat = async () => { const { getPage } = await import('/app/src/browser/connect.js'); const p = getPage();
  for (const ad of [/^get started$/i, /^got it$/i, /^close$/i, /^dismiss$/i, /^done$/i]) { const l = p.getByRole('button', { name: ad }).first();
    if (await l.isVisible().catch(() => false)) { await l.click({ timeout: 5000 }).catch(() => {}); console.log('NOT: proje içi pencere kapatıldı: ' + ad); await p.waitForTimeout(1500); } }
  await p.keyboard.press('Escape').catch(() => {}); };
for (let deneme = 1; deneme <= 2; deneme++) {
try {
  const r = await gi.handleGenerateImage({
    prompt: 'Cappadocia fairy chimneys at sunrise, dozens of colorful hot air balloons floating over the valley, warm golden light, soft mist, cinematic wide composition, highly detailed, photorealistic',
    model: 'Nano Banana 3', ratio: '9:16', auto_confirm: true, project_name: 'Tampon Deneme',
  });
  const txt = JSON.stringify(r).slice(0, 600);
  console.log(`NOT: üretim sonucu (${Math.round((Date.now() - t0) / 1000)} sn): ${txt}`);
  break;
} catch (e) {
  console.log(`NOT: üretim HATA (${Math.round((Date.now() - t0) / 1000)} sn): ${String(e.message || e).slice(0, 300)}`);
  try { const { getPage } = await import('/app/src/browser/connect.js'); const p = getPage();
    console.log('NOT: hata anı adres ' + p.url().slice(0, 80));
    console.log('NOT: hata anı düğmeler: ' + [...new Set(await p.evaluate(() => [...document.querySelectorAll('button,a,[role=button],[role=tab]')].filter(e => e.offsetParent !== null).map(e => (e.innerText || e.getAttribute('aria-label') || '').trim().replace(/\s+/g, ' ')).filter(x => x && x.length < 40 && !x.includes('@'))))].slice(0, 40).join(' | ').slice(0, 900)); } catch {}
  if (deneme === 1) { await kapat().catch(() => {}); console.log('NOT: ikinci deneme'); }
}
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
