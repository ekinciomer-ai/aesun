// Yumurta kafa karakter + at + ortak çizim yardımcıları (2B, kodla). Ethem kartı: ETHEM
import {cl,lp,rng} from './ortak.js';
export const INK='#241812';
const PI=Math.PI;
const hx=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16));
export const mix=(a,b,t)=>{const A=hx(a),B=hx(b);return'#'+A.map((v,i)=>Math.round(lp(v,B[i],cl(t))).toString(16).padStart(2,'0')).join('')};
export const koyu=(c,t=.3)=>mix(c,'#1b1026',t),acik=(c,t=.3)=>mix(c,'#fff3d6',t);
export function sek(g,f,c,o={}){const p=new Path2D();f(p);g.fillStyle=c;g.fill(p);if(o.ic){g.save();g.clip(p);o.ic(g);g.restore()}if(o.ink!==0){g.lineWidth=o.w||4.5;g.strokeStyle=o.ik||INK;g.lineJoin=g.lineCap='round';g.stroke(p)}return p}
export const cz=(g,c,w,...P)=>{g.strokeStyle=c;g.lineWidth=w;g.lineCap='round';g.beginPath();g.moveTo(P[0],P[1]);P.length==4?g.lineTo(P[2],P[3]):P.length==6?g.quadraticCurveTo(...P.slice(2)):g.bezierCurveTo(...P.slice(2));g.stroke()};
export const ETHEM={kalpak:'#2a211f',biyik:'#a8743c',c:'#5b2a2e',pantolon:'#2f3140',fisek:1,kemer:'#caa24a'};
export const ESKIYA={kalpak:'#4a3a2e',biyik:'#3a2618',c:'#4d5a3c',pantolon:'#3a3228',fisek:1,kemer:'#8a5a34'};
export const ASKER={kabalak:'#7c7a4e',c:'#8a8656',pantolon:'#726f48',kemer:'#5a3a22',biyik:'#33231a'};
export const SUBAY={kalpak:'#3b3a3a',c:'#7d7f5c',pantolon:'#5d6044',kemer:'#5a3a22',biyik:'#2a1c14',yaka:'#b8362c'};
export const KOYLU={takke:'#c9a56a',c:'#6b7d8a',pantolon:'#4a4038',biyik:'#4a3424',kemer:'#b8442e'};
// kafa: beyaz yumurta; e duygu: mutlu,kizgin,uzgun,saskin,ciddi,yorgun
export function kafa(g,k,o){
 const e=o.e||'ciddi',b=o.bak||0,by=o.by||0,R=o.renk||'#fbf6ea',gz=o.goz??1,al=o.isik||'#ffffff',go=o.golge||'#b9a9b4';
 g.save();g.scale(k,k);
 sek(g,p=>{p.moveTo(-52,-6);p.bezierCurveTo(-54,-52,-30,-78,0,-78);p.bezierCurveTo(30,-78,54,-52,52,-6);p.bezierCurveTo(50,36,26,58,0,58);p.bezierCurveTo(-26,58,-50,36,-52,-6)},R,{ic:g=>{let q=g.createRadialGradient(-20,-34,8,4,-4,86);q.addColorStop(0,al);q.addColorStop(.55,R);q.addColorStop(1,go);g.fillStyle=q;g.fillRect(-70,-90,140,160);if(o.yanak!==0){g.fillStyle='rgba(232,120,96,.22)';for(const s of[-1,1]){g.beginPath();g.ellipse(s*27+b*7,17,11,7,0,0,7);g.fill()}}}});
 const kiz=e=='kizgin',uz=e=='uzgun'||e=='yorgun',sa=e=='saskin',mu=e=='mutlu';
 for(const s of[-1,1]){const x=s*19+b*10,y=-6+by*5,h=(sa?13:mu?9.5:uz?8.5:10)*gz;if(gz<.25){cz(g,INK,4.5,x-8,y,x,y+3,x+8,y)}else{g.fillStyle=INK;g.beginPath();g.ellipse(x,y,sa?8.5:7,h,0,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(x-2+b*2,y-h*.36,2.6,0,7);g.fill();if(e=='yorgun'||kiz){g.fillStyle=R;g.beginPath();g.rect(x-12,y-h-3,24,h*.75);g.fill();cz(g,INK,3.4,x-9,y-h*.32,x+9,y-h*.32)}}
  const ic=-s;const K=kiz?[9,-3]:uz?[-6,5]:sa?[-7,-7]:mu?[-4,-3]:[2,-1];cz(g,o.kas||o.biyik||'#4a3222',6.5,x+ic*11,y-19+K[0],x-ic*11,y-20+K[1])}
 cz(g,koyu(R,.32),3.4,b*13-1,4,b*17+5,14,b*13-1,17);
 if(o.ag){g.fillStyle='#4a1512';g.beginPath();g.ellipse(b*10,38,8+o.ag*3,3+o.ag*9,0,0,7);g.fill()}
 else if(mu)cz(g,INK,4,-12+b*10,33,b*10,43,12+b*10,33);else if(uz||kiz)cz(g,INK,4,-10+b*10,40,b*10,33,10+b*10,40);else if(sa){g.fillStyle='#4a1512';g.beginPath();g.ellipse(b*10,38,6,8,0,0,7);g.fill()}else cz(g,INK,4,-9+b*10,37,9+b*10,36);
 if(o.biyik)sek(g,p=>{const X=b*11;p.moveTo(X,22);p.bezierCurveTo(X-12,16,X-24,27,X-38,17);p.bezierCurveTo(X-32,37,X-10,35,X,29);p.bezierCurveTo(X+10,35,X+32,37,X+38,17);p.bezierCurveTo(X+24,27,X+12,16,X,22)},o.biyik,{w:3});
 if(o.sakal)sek(g,p=>{p.moveTo(-49,8);p.bezierCurveTo(-46,52,-22,84,0,86);p.bezierCurveTo(22,84,46,52,49,8);p.quadraticCurveTo(34,34,14,30);p.quadraticCurveTo(0,26,-14,30);p.quadraticCurveTo(-34,34,-49,8)},o.sakal,{w:3.5});
 if(o.kalpak){const c=o.kalpak;sek(g,p=>{p.moveTo(-55,-36);p.bezierCurveTo(-62,-74,-60,-116,-46,-124);p.quadraticCurveTo(0,-136,46,-124);p.bezierCurveTo(60,-116,62,-74,55,-36);p.quadraticCurveTo(0,-22,-55,-36)},c,{ic:g=>{let q=g.createLinearGradient(-60,0,60,0);q.addColorStop(0,acik(c,.22));q.addColorStop(.35,c);q.addColorStop(1,koyu(c,.55));g.fillStyle=q;g.fillRect(-70,-140,140,120);const r=rng(5);for(let i=0;i<120;i++){const x=-60+r()*120,y=-134+r()*106;cz(g,i%3?koyu(c,.4):acik(c,.24),2.4,x,y,x+4-r()*8,y+5,x+(r()-.5)*7,y+10)}}});if(o.arma){g.fillStyle=o.arma;g.beginPath();g.arc(b*16,-82,7,0,7);g.fill()}}
 if(o.kabalak){const c=o.kabalak;sek(g,p=>{p.moveTo(-57,-30);p.bezierCurveTo(-60,-80,-34,-108,0,-108);p.bezierCurveTo(34,-108,60,-80,57,-30);p.quadraticCurveTo(0,-46,-57,-30)},c,{ic:g=>{let q=g.createLinearGradient(-50,0,60,0);q.addColorStop(0,acik(c,.2));q.addColorStop(1,koyu(c,.4));g.fillStyle=q;g.fillRect(-70,-120,140,100);for(let i=0;i<4;i++)cz(g,koyu(c,.35),3,-60,-40-i*16,0,-66-i*13,60,-46-i*15)}})}
 if(o.takke)sek(g,p=>{p.moveTo(-50,-38);p.quadraticCurveTo(-48,-88,0,-90);p.quadraticCurveTo(48,-88,50,-38);p.quadraticCurveTo(0,-52,-50,-38)},o.takke,{ic:g=>{for(let i=-3;i<4;i++)cz(g,koyu(o.takke,.3),3,i*6,-90,i*16,-40)}});
 if(o.sac)sek(g,p=>{p.moveTo(-52,-22);p.bezierCurveTo(-58,-70,-28,-92,4,-88);p.bezierCurveTo(38,-90,58,-62,52,-22);p.quadraticCurveTo(38,-54,8,-50);p.quadraticCurveTo(-30,-46,-52,-22)},o.sac,{});
 o.ust&&o.ust(g);
 g.restore()}
function uzuv(g,x,y,a1,L1,a2,L2,w1,w2,c,o={}){const ex=x+Math.cos(a1)*L1,ey=y+Math.sin(a1)*L1,wx=ex+Math.cos(a2)*L2,wy=ey+Math.sin(a2)*L2;for(const[k,q]of[[9,INK],[0,c]]){g.lineCap=g.lineJoin='round';g.strokeStyle=q;g.lineWidth=w1+k;g.beginPath();g.moveTo(x,y);g.lineTo(ex,ey);g.stroke();g.lineWidth=w2+k;g.beginPath();g.moveTo(ex,ey);g.lineTo(wx,wy);g.stroke()}
 g.lineWidth=w2*.24;g.strokeStyle=acik(c,.26);const n=[Math.sin(a2)*w2*.2,-Math.cos(a2)*w2*.2];g.beginPath();g.moveTo(ex+n[0],ey+n[1]);g.lineTo(wx+n[0],wy+n[1]);g.stroke();
 if(o.el){sek(g,p=>p.arc(wx+Math.cos(a2)*9,wy+Math.sin(a2)*9,14,0,7),'#fbf6ea',{w:4});cz(g,INK,2.6,wx+Math.cos(a2)*14,wy+Math.sin(a2)*14,wx+Math.cos(a2)*22,wy+Math.sin(a2)*22)}
 return[wx+Math.cos(a2)*9,wy+Math.sin(a2)*9]}
// adam: ayak tabanı (x,y), s ölçek, kol [sol üst, sol alt, sağ üst, sağ alt] açı; yuru faz; otur
export function adam(g,o){const c=o.c,t=o.t||0,nf=Math.sin(t*2.2+(o.f||0))*2;g.save();g.translate(o.x,o.y);g.scale((o.s||1)*(o.yon||1),o.s||1);if(o.don)g.rotate(o.don);
 if(!o.at&&o.gs!==0){g.fillStyle=o.gk||'rgba(20,8,20,.32)';g.beginPath();g.ellipse(0,2,78,12,0,0,7);g.fill()}
 const K=o.kol||[PI*.6,PI*.5,PI*.4,PI*.5],y=o.yuru;
 if(!o.at){if(o.otur){g.translate(0,44)}
  else for(const s of[-1,1]){const w=y==null?0:Math.sin(y+(s>0?0:PI))*.5,kk=y==null?0:Math.max(0,Math.cos(y+(s>0?0:PI)))*.6;const p=uzuv(g,s*20,-132,PI/2-w,56,PI/2-w+kk,50,36,30,s<0?koyu(o.pantolon,.15):o.pantolon);sek(g,q=>{q.moveTo(p[0]-15,p[1]-26);q.lineTo(p[0]+15,p[1]-26);q.lineTo(p[0]+16,p[1]);q.quadraticCurveTo(p[0]+34,p[1]+2,p[0]+34,p[1]+14);q.lineTo(p[0]-16,p[1]+14);q.closePath()},'#2a1a14',{ic:g=>{g.fillStyle='rgba(255,230,200,.25)';g.fillRect(p[0]-11,p[1]-26,6,34)}})}}
 g.translate(0,nf+(y==null?0:-Math.abs(Math.sin(y))*7));g.save();g.translate(0,-140);g.rotate(o.eg||0);g.translate(0,140);
 if(o.pelerin){const c2=o.pelerin,w=Math.sin(t*4)*10*(o.ruz||1);sek(g,p=>{p.moveTo(-44,-258);p.bezierCurveTo(-96,-200,-112-w*(o.ruz||0)*2,-120,-98-w-(o.ruz||0)*70,-44);p.quadraticCurveTo(0,-26,84,-44);p.bezierCurveTo(84,-140,72,-210,44,-258)},c2,{ic:g=>{let q=g.createLinearGradient(-110,0,90,0);q.addColorStop(0,acik(c2,.12));q.addColorStop(1,koyu(c2,.5));g.fillStyle=q;g.fillRect(-240,-270,420,260);for(const k of[-70,-40,40,64])cz(g,koyu(c2,.5),4,k*.5,-240,k,-150,k*1.1-w,-40)}})}
 uzuv(g,-46,-236,K[0],52,K[1],50,32,27,koyu(c,.18),{el:1});
 const et=o.etek===0?0:1,sv=Math.sin(t*3.1)*3;
 sek(g,p=>{p.moveTo(-40,-262);p.quadraticCurveTo(-62,-256,-60,-226);p.quadraticCurveTo(-50,-180,-46,-160);if(et){p.lineTo(-68+sv,-82);p.quadraticCurveTo(0,-68,68+sv,-82)}else{p.lineTo(-46,-124);p.quadraticCurveTo(0,-114,46,-124)}p.lineTo(46,-160);p.quadraticCurveTo(50,-180,60,-226);p.quadraticCurveTo(62,-256,40,-262);p.quadraticCurveTo(0,-250,-40,-262)},c,{ic:g=>{let q=g.createLinearGradient(-60,0,64,0);q.addColorStop(0,acik(c,.22));q.addColorStop(.38,c);q.addColorStop(1,koyu(c,.5));g.fillStyle=q;g.fillRect(-90,-270,180,220);
  for(const k of[-34,-14,12,34])cz(g,koyu(c,.45),3.4,k*.8,-150,k,-118,k*1.5+sv,-78);cz(g,koyu(c,.6),3.6,0,-250,2,-160,2+sv,-76);
  if(o.fisek)for(const s of[-1,1])for(let i=0;i<5;i++){const x=s*30-14+i*7;sek(g,p=>p.roundRect(x-2.6,-222,5.4,24,2),'#d8b45a',{w:1.8});g.fillStyle='#fff0c0';g.fillRect(x-1.4,-220,1.8,9)}
  if(!o.fisek&&(o.kabalak||o.arma))for(const s of[-1,1]){sek(g,p=>p.roundRect(s*27-12,-222,24,20,3),koyu(c,.1),{w:2.4})}
  if(!o.fisek)for(let i=0;i<4;i++){g.fillStyle='#e8d08a';g.beginPath();g.arc(1,-236+i*22,3.4,0,7);g.fill()}}});
 if(o.yaka)sek(g,p=>{p.moveTo(-26,-266);p.quadraticCurveTo(0,-252,26,-266);p.lineTo(22,-250);p.quadraticCurveTo(0,-238,-22,-250)},o.yaka,{w:3});
 sek(g,p=>{p.moveTo(-48,-170);p.quadraticCurveTo(0,-160,48,-170);p.lineTo(48,-150);p.quadraticCurveTo(0,-140,-48,-150)},o.kemer||'#5a3a22',{w:3.6});
 if(o.fisek){g.save();g.translate(-8,-152);g.rotate(.5);sek(g,p=>{p.moveTo(-7,-22);p.lineTo(7,-22);p.lineTo(5,42);p.lineTo(0,54);p.lineTo(-5,42)},'#3a2a24',{w:3});sek(g,p=>p.roundRect(-9,-40,18,20,4),'#d9d2c4',{w:3});g.restore()}
 g.save();g.translate(o.kx||0,-318+(o.ky||0));g.rotate(o.ke||0);kafa(g,1.06,o);g.restore();
 if(o.otur)for(const s of[-1,1]){sek(g,p=>p.roundRect(s*27-19,-128,38,70,14),o.pantolon,{ic:g=>{g.fillStyle='rgba(0,0,0,.25)';g.fillRect(s*27+4,-128,20,80)}});sek(g,p=>p.ellipse(s*27,-122,23,20,0,0,7),acik(o.pantolon,.08));sek(g,p=>{p.moveTo(s*27-17,-84);p.lineTo(s*27+17,-84);p.lineTo(s*27+17,-56);p.quadraticCurveTo(s*27+s*30,-54,s*27+s*28,-44);p.lineTo(s*27-s*18,-44);p.closePath()},'#2a1a14')}
 const w=uzuv(g,46,-236,K[2],52,K[3],50,32,27,c,{el:1});o.elde&&o.elde(g,w,K[3]);g.restore();g.restore()}
// at: profil sağa bakar; faz dörtnal; binici
export function at(g,o){const c=o.c||'#6b4226',f=o.faz||0,D=o.dur?0:1,ye=o.yele||koyu(c,.6);g.save();g.translate(o.x,o.y);g.scale((o.s||1)*(o.yon||1),o.s||1);if(o.gs!==0){g.fillStyle='rgba(20,8,20,.3)';g.beginPath();g.ellipse(10,4,190,16,0,0,7);g.fill()}
 const zip=D*(-18*Math.max(0,Math.sin(f)))+Math.sin((o.t||0)*2)*1.4*(1-D);g.translate(0,zip);g.rotate(D*.05*Math.cos(f));
 const bac=(x,y,ph,arka,cc)=>{// uyluk, incik, topuk
  const s=Math.sin(f+ph),k=Math.cos(f+ph);let a,b2;if(D){a=PI/2-s*.78+(arka?.12:-.1);b2=arka?a+.18+.75*Math.max(0,k):a+.15+1.15*Math.max(0,k)}else{a=PI/2+(arka?.12:0);b2=PI/2+(arka?-.1:0)}
  if(arka&&D)b2=a+.35+.7*Math.max(0,k);const L1=62,L2=66,ex=x+Math.cos(a)*L1,ey=y+Math.sin(a)*L1,wx=ex+Math.cos(b2)*L2,wy=ey+Math.sin(b2)*L2;
  const n=(q,w)=>[-Math.sin(q)*w,Math.cos(q)*w],A=n(a,arka?31:23),B=n((a+b2)/2,12.5),C=n(b2,7.5);
  sek(g,p=>{p.moveTo(x+A[0],y+A[1]);p.quadraticCurveTo(lp(x,ex,.6)+A[0]*.8,lp(y,ey,.6)+A[1]*.8,ex+B[0],ey+B[1]);p.lineTo(wx+C[0],wy+C[1]);p.lineTo(wx-C[0],wy-C[1]);p.lineTo(ex-B[0],ey-B[1]);p.quadraticCurveTo(lp(x,ex,.6)-A[0]*.8,lp(y,ey,.6)-A[1]*.8,x-A[0],y-A[1])},cc,{w:4.5});
  g.save();g.translate(wx,wy);g.rotate(b2-PI/2);sek(g,p=>{p.moveTo(-8,-14);p.lineTo(8,-14);p.lineTo(17,8);p.lineTo(-9,8)},o.sekil?'#f4ead8':koyu(c,.65),{w:4});g.restore()};
 const uz=koyu(c,.38);bac(96,-128,.55,0,uz);bac(-104,-138,PI+.5,1,uz);
 // kuyruk
 const kq=Math.sin(f*1+1)*14*D+Math.sin((o.t||0)*2.3)*5;sek(g,p=>{p.moveTo(-136,-190);p.bezierCurveTo(-190-D*30,-206+kq,-216-D*50,-150+kq,-206-D*70,-92+D*-40+kq);p.bezierCurveTo(-186-D*20,-108+kq,-170,-132,-134,-166)},ye,{w:4.5});
 // gövde + boyun + baş
 const bs=D*Math.sin(f+.6)*9;
 sek(g,p=>{p.moveTo(-138,-176);p.bezierCurveTo(-134,-222,-84,-226,-40,-212);p.bezierCurveTo(0,-204,40,-208,70,-218);p.bezierCurveTo(100,-240,126,-284,154,-312+bs);p.bezierCurveTo(166,-324+bs,182,-322+bs,190,-312+bs);p.lineTo(242,-262+bs);p.bezierCurveTo(256,-250+bs,250,-232+bs,234,-230+bs);p.quadraticCurveTo(222,-228+bs,212,-240+bs);p.quadraticCurveTo(194,-252+bs,182,-252+bs);p.bezierCurveTo(166,-226,154,-190,140,-158);p.bezierCurveTo(128,-122,96,-112,56,-112);p.bezierCurveTo(10,-104,-40,-118,-70,-122);p.bezierCurveTo(-112,-116,-142,-136,-138,-176)},c,{w:5,ic:g=>{let q=g.createLinearGradient(0,-300,0,-100);q.addColorStop(0,acik(c,.24));q.addColorStop(.5,c);q.addColorStop(1,koyu(c,.55));g.fillStyle=q;g.fillRect(-160,-340,430,260);cz(g,koyu(c,.4),4,72,-206,58,-160,84,-122);cz(g,koyu(c,.4),4,-74,-206,-52,-160,-78,-126);if(o.akitma){g.fillStyle='#f4ead8';g.beginPath();g.ellipse(214,-276+bs,8,34,-.8,0,7);g.fill()}}});
 sek(g,p=>{p.moveTo(156,-310+bs);p.lineTo(160,-346+bs);p.quadraticCurveTo(178,-336+bs,178,-316+bs)},c,{w:4.5});g.fillStyle=INK;g.beginPath();g.ellipse(190,-288+bs,5.5,7,0,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(188,-291+bs,2,0,7);g.fill();g.fillStyle=INK;g.beginPath();g.arc(238,-248+bs,3.6,0,7);g.fill();
 sek(g,p=>{p.moveTo(162,-320+bs);for(let i=0;i<7;i++){const u=i/6,x=lp(156,64,u),y=lp(-316+bs,-216,u),k=Math.sin(f+i*.8)*8*D;p.quadraticCurveTo(x-34-D*22,y-16+k,x-20-D*8,y+18+k*.5)}p.lineTo(82,-222);p.quadraticCurveTo(120,-262,162,-320+bs)},ye,{w:4});
 cz(g,'#3a2014',5,196,-312+bs,186,-280+bs,206,-246+bs);cz(g,'#3a2014',5,226,-272+bs,214,-250+bs);
 // eyer
 sek(g,p=>{p.moveTo(-58,-216);p.quadraticCurveTo(0,-226,56,-214);p.lineTo(50,-150);p.quadraticCurveTo(0,-140,-52,-152)},o.ortu||'#a8322c',{w:4,ic:g=>{g.lineWidth=7;g.strokeStyle='#e6bd5a';g.strokeRect(-50,-230,98,74)}});sek(g,p=>{p.moveTo(-40,-222);p.quadraticCurveTo(-44,-244,-30,-240);p.quadraticCurveTo(0,-216,34,-236);p.quadraticCurveTo(46,-238,40,-216);p.quadraticCurveTo(0,-206,-40,-222)},'#5a3420',{w:4});
 bac(110,-126,0,0,c);bac(-92,-136,PI,1,c);
 for(const[X,Y,rx,ry]of[[106,-140,24,28],[-96,-150,34,32]]){const q=g.createRadialGradient(X,Y,4,X,Y,rx);q.addColorStop(0,koyu(c,.2));q.addColorStop(.75,koyu(c,.24));q.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=koyu(c,.2);g.beginPath();g.ellipse(X,Y,rx,ry,0,0,7);g.fill()}
 if(o.bin){const b=o.bin;g.save();const u=uzuv;adam(g,{...b,x:0,y:-92+D*Math.sin(f+.8)*5,s:.86,at:1,etek:0,eg:(b.eg||0)+D*.12,t:o.t});u(g,6,-212,PI*.30,52,PI*.56,50,32,26,b.pantolon);sek(g,p=>{p.moveTo(10,-128);p.lineTo(36,-124);p.lineTo(34,-104);p.lineTo(58,-98);p.lineTo(56,-88);p.lineTo(8,-92)},'#2a1a14',{w:4});cz(g,'#3a2014',4,56,-214+D*4,130,-250,212,-250+bs);g.restore()}
 g.restore()}
