// Dil destekli pafta çekimi: DIL=en SAYFA=ges ONEK=KZEN_GES node render_dil.mjs <çıkış> kare1 kare2 ...
// Çevirisi eksik metinleri <çıkış>/<ONEK>_eksik.json'a yazar (boşsa çeviri tam).
import { chromium } from '/opt/node22/lib/node_modules/playwright/index.mjs';
import fs from 'fs';
const [,, out, ...kareler] = process.argv;
const DIL = process.env.DIL||'tr', SAYFA = process.env.SAYFA, ONEK = process.env.ONEK, PORT = process.env.PORT||8765;
const b = await chromium.launch({executablePath:'/usr/bin/google-chrome', args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files']});
const p = await b.newPage({viewport:{width:1080,height:1920}, deviceScaleFactor:2});
p.on('pageerror', e=>console.log('[err]', e.message));
const eksik = new Set();
for (const k of kareler){
  await p.goto(`http://127.0.0.1:${PORT}/${SAYFA}.html?kare=${k}&dil=${DIL}`);
  await p.waitForSelector('body[data-ready="1"]', {state:'attached', timeout:120000});
  await p.waitForTimeout(300);
  for (const s of JSON.parse(await p.evaluate(()=>document.body.dataset.eksik||'[]'))) eksik.add(s);
  if (process.env.SADECE_EKSIK!=='1'){
    await p.screenshot({path:`${out}/${ONEK}_${k}.png`});
    fs.writeFileSync(`${out}/${ONEK}_${k}.json`, await p.evaluate(()=>document.body.dataset.anchors||'[]'));
  }
  console.log('ok', k);
}
fs.writeFileSync(`${out}/${ONEK}_eksik.json`, JSON.stringify([...eksik], null, 1));
console.log('eksik', eksik.size);
await b.close();
