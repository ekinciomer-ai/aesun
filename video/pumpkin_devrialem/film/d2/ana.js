import {ascii,alt,plakaKur,D,KM,MT,KOD,PT,DUR,dunya,T0kur,W,H,g,s,e,cl,ortu,plaka} from './film.js';import {SAH} from './sahneler.js';import {DUN} from './plakalar.js';
// plan listesi: [baslangic, plaka|null, cizim]; dunya gecisleri otomatik
const LS=[];for(const[k,t0,pl,fn]of SAH())LS.push({id:k,s:t0,pl,fn});for(const k in DUN){if(k==='B2')continue;const i=MT.sahne.indexOf(k),o=MT.sahne[i-1];LS.push({id:'dun_'+k,s:e(o)+.35,dun:k});}LS.sort((a,b)=>a.s-b.s);LS.forEach((x,i)=>x.e=LS[i+1]?.s??DUR);
const ARA=plakaKur(LS);for(const k of['l2'])ARA[k]=[0,1];
const GC=[];LS.forEach((x,i)=>{if(x.dun)GC.push([x.s,.24],[x.e,.26]);});
window.render=async t=>{T0kur(t);g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.filter='none';let i=LS.length-1;while(i>0&&t<LS[i].s)i--;const x=LS[i];if(x.dun)await dunya(x.dun,t,x.s,x.e);else{if(x.pl)await plaka(x.pl,t);g.save();const r=x.fn(t,x.s,x.e);if(r?.then)await r;g.restore();}
  T0kur(t);g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;for(const[a,d]of GC){const q=1-Math.abs(t-a)/d;if(q>0)ascii(Math.min(1,q*1.3),t>=a?1:0);}if(t<.7)ascii(1-t/.7,1);
  const v=g.createRadialGradient(960,520,620,960,540,1180);v.addColorStop(0,'rgba(10,4,24,0)');v.addColorStop(1,'rgba(10,4,24,.34)');g.fillStyle=v;g.fillRect(0,0,W,H);if(!x.dun)alt();if(t>DUR-.5)ortu('#04030a',cl((t-DUR+.5)/.5));};
await document.fonts.load('900 40px Poppins').catch(()=>{});
window.__meta={DUR,PT,KOD:Object.fromEntries(MT.sahne.map(k=>[k,[s(k),e(k),KOD[k].w.map(x=>x.start)]])),LS:LS.map(x=>({id:x.id,s:x.s,e:x.e,pl:x.pl||null,dun:x.dun||null})),ARA};window.__ready=true;
