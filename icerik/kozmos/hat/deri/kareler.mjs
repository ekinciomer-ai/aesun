// kullanım: node kareler.mjs <sayfa.html> <cikti_dir> <ilk_kare> <son_kare> [fps]  |  TEK=t1,t2 ile tek kareler
import { chromium } from '/opt/node22/lib/node_modules/playwright/index.mjs';
const [,, sayfa, out, a, b, fpsS] = process.argv; const fps=+(fpsS||30);
const br = await chromium.launch({executablePath:'/usr/bin/google-chrome', args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files']});
const p = await br.newPage({viewport:{width:1080,height:1920}, deviceScaleFactor:1});
p.on('console', m=>console.log('[page]', m.text())); p.on('pageerror', e=>console.log('[err]', e.message));
await p.goto(`http://127.0.0.1:8767/${sayfa}?t=0`,{waitUntil:'commit',timeout:300000});
await p.waitForSelector('body[data-ready="1"]', {state:'attached', timeout:600000});
const list = process.env.TEK ? process.env.TEK.split(',').map(Number) : null;
const N = list ? list.length : (+b - +a + 1);
const t0=Date.now();
for (let i=0;i<N;i++){
  const t = list ? list[i] : (+a+i)/fps; const name = list ? `t${list[i]}` : String(+a+i).padStart(5,'0');
  await p.evaluate(t=>window.kare(t), t);
  await p.screenshot({path:`${out}/${name}.${list?'png':'jpg'}`, type:list?'png':'jpeg', quality:list?undefined:94});
  if(i%60===0) console.log('kare', name, ((Date.now()-t0)/(i+1)).toFixed(0),'ms/kare');
}
await br.close();
