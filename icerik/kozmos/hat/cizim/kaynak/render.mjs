import { chromium } from '/opt/node22/lib/node_modules/playwright/index.mjs';
const [,, dir, out, ...kareler] = process.argv;
const b = await chromium.launch({executablePath:'/usr/bin/google-chrome', args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files']});
const p = await b.newPage({viewport:{width:1080,height:1920}, deviceScaleFactor:2});
p.on('console', m=>console.log('[page]', m.text())); p.on('pageerror', e=>console.log('[err]', e.message));
for (const k of kareler){
  await p.goto(`http://127.0.0.1:8765/${process.env.SAYFA||"rezervuar"}.html?kare=${k}`);
  await p.waitForSelector('body[data-ready="1"]', {state:'attached', timeout:90000});
  await p.waitForTimeout(300);
  await p.screenshot({path:`${out}/${process.env.ONEK||"KZ_REZERVUAR"}_${k}.png`});
  const an = await p.evaluate(()=>document.body.dataset.anchors||'[]');
  (await import('fs')).writeFileSync(`${out}/${process.env.ONEK||"KZ_REZERVUAR"}_${k}.json`, an);
  console.log('ok', k);
}
await b.close();
