// node kontak.js <dizin> <cikti.png> [kurgu.json]  -> her sahnenin ortasından + geçişlerden kare, 4 sütunlu kontak sayfası
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
(async()=>{const [dir,out,kf]=process.argv.slice(2);const K=JSON.parse(fs.readFileSync(kf||path.join(dir,'kurgu_tr.json')));
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:540,height:960}});const err=[];p.on('pageerror',e=>err.push(e.message));p.on('console',m=>{if(m.type()==='error')err.push(m.text())});
 await p.goto('file://'+path.resolve(dir,'sahne.html'));await p.waitForFunction(()=>window.HAZIR===true,null,{timeout:10000});
 await p.evaluate(k=>window.kurgu(k),K);const T=[];K.sahneler.forEach(s=>{T.push(s.bas+Math.min(1.6,(s.son-s.bas)*0.6))});T.push(K.toplam-0.9);
 const imgs=[];for(const t of T){await p.evaluate(t=>window.kare(t),t);imgs.push((await p.screenshot()).toString('base64'))}
 const h=`<html><body style="margin:0;background:#333;display:grid;grid-template-columns:repeat(4,270px);gap:4px">${imgs.map((d,i)=>`<div style="position:relative"><img src="data:image/png;base64,${d}" width="270"><span style="position:absolute;top:2px;left:2px;background:#000;color:#fff;font:12px sans-serif">${T[i].toFixed(1)}</span></div>`).join('')}</body></html>`;
 const q=await b.newPage({viewport:{width:1096,height:100}});await q.setContent(h);await q.screenshot({path:out,fullPage:true});
 console.log('HATA:',err.length?err.join(' | '):'yok');await b.close()})();
