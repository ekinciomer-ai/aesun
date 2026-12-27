S[9]=(g,t,d)=>{yuz(g,t,1.0+.06*t/d);const A=[an(9,'kahraman',.18),an(9,'hain',.36),an(9,'ikisi',.58)];T(g,'SENCE HANGİSİ?',540,250,122,M9,'#fff',{max:960,st:26,sc:'#1a0a14',a:cl(t*6)});[['KAHRAMAN','#e09a1c'],['HAİN','#c8281e'],['İKİSİ DE','#5a3a8a']].forEach(([s,c],i)=>{const q=t-A[i];if(q<0)return;const k=lp(.5,1,bk(0,.35,q)),y=[1395,1395,1532][i],x=[290,790,540][i];g.save();g.translate(x,y);g.scale(k,k);g.globalAlpha=cl(q*9);g.fillStyle='rgba(10,4,10,.5)';g.beginPath();g.roundRect(-226,-56,460,128,30);g.fill();g.fillStyle=c;g.beginPath();g.roundRect(-230,-64,460,128,30);g.fill();g.lineWidth=7;g.strokeStyle='#fff';g.stroke();T(g,s,0,3,76,M9,'#fff',{max:410});g.restore()})};
// ---- altyazı, geçiş, son işlem
function altyazi(g,t){const q=ALT.find(a=>t>=a.a&&t<a.b);if(!q)return;const y=1660;g.save();g.font=`78px ${M9}`;const bo=20,ws=q.w.map(w=>g.measureText(w.t).width),top=ws.reduce((a,b)=>a+b,0)+bo*(ws.length-1),s=Math.min(1,960/top);g.translate(540,y);g.scale(s,s);let x=-top/2;q.w.forEach((w,i)=>{const ak=t>=w.a&&t<(q.w[i+1]?.a??q.b);if(ak){g.fillStyle='#d8301f';g.beginPath();g.roundRect(x-14,-52,ws[i]+28,104,18);g.fill()}T(g,w.t,x+ws[i]/2,4,78,M9,'#fff',{st:ak?0.01:18,sc:'#140a10'});x+=ws[i]+bo});g.restore()}
const c0=cv(W*Q,H*Q),g0=c0.getContext('2d'),c1=cv(W*Q,H*Q),g1=c1.getContext('2d');g0.scale(Q,Q);g1.scale(Q,Q);g0.imageSmoothingQuality=g1.imageSmoothingQuality='high';
const ciz=(g,i,t)=>{g.save();S[i](g,t,D[i]);g.restore()};
window.kur=(d,kel,alt,hr)=>{D=d;KEL=kel;ALT=alt;HR=hr;T0=[0];d.forEach((x,i)=>T0.push(T0[i]+x));return T0};
const GS=.42;
window.kare=(t,q=.93)=>{let i=0;while(i<D.length-1&&t>=T0[i+1])i++;ciz(g0,i,t-T0[i]);
 const u=t-T0[i];if(i&&u<GS){// yanan kâğıt geçişi: eski sahne delik delik açılır
  ciz(g1,i-1,D[i-1]+u);const p=lp(-.08,1.12,u/GS);for(let k=0;k<NG.length;k++){const x=k%135,v=cl((NG[k]-.28)/.46)*.72+(x/135)*.28,a=cl((v-p)*14);mI.data[k*4+3]=a*255}mg.putImageData(mI,0,0);
  g1.save();g1.globalCompositeOperation='destination-in';g1.imageSmoothingQuality='high';g1.drawImage(mc,0,0,W,H);g1.restore();
  for(let k=0;k<NG.length;k++){const x=k%135,v=cl((NG[k]-.28)/.46)*.72+(x/135)*.28,e=1-Math.abs(v-p-.035)/.05;mI.data.set([255,lp(90,210,cl(e)),40,cl(e)*255],k*4)}mg.putImageData(mI,0,0);g0.drawImage(c1,0,0,W,H);g0.drawImage(mc,0,0,W,H);mI.data.fill(0)}
 altyazi(g0,t);g0.save();g0.globalAlpha=.06;g0.globalCompositeOperation='overlay';g0.drawImage(GREN[Math.floor(t*12)%3],0,0,W,H);g0.restore();return c0.toDataURL('image/jpeg',q)};
window.akare=(t,A,S,alt,q=.95)=>{g0.save();acilis(g0,t,A,S,yuz);g0.restore();const e=ALT;ALT=alt;altyazi(g0,t);ALT=e;g0.save();g0.globalAlpha=.06;g0.globalCompositeOperation='overlay';g0.drawImage(GREN[Math.floor(t*12)%3],0,0,W,H);g0.restore();return c0.toDataURL('image/jpeg',q)};
await Promise.all(['900 20px M9','700 20px M7','700 20px Caveat','900 20px "Playfair Display"','20px "Special Elite"'].map(f=>document.fonts.load(f,'ağışİŞç')));window.HAZIR=1;
