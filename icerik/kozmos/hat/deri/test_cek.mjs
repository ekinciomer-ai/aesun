import { chromium } from '/opt/node22/lib/node_modules/playwright/index.mjs';
const br=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await br.newPage({viewport:{width:1080,height:1920}}); p.on('console',m=>console.log(m.text())); p.on('pageerror',e=>console.log('ERR',e.message));
for(const m of ['bas']){ await p.goto(`http://127.0.0.1:8767/test_model.html?m=${m}`); await p.waitForSelector('body[data-ready="1"]',{state:'attached',timeout:120000}); await p.screenshot({path:`/tmp/dk/m_${m}.png`}); }
await br.close();
