// Seri kadrosu, her çizim stilinde. K.tip: hangi yüz/saç kalıbı; çocuk: gövde ölçeği; eşarp, kasket, gözlük ekleri. Kol: [a1,a2,kapalı,alet] ya da {h:[x,y] (el hedefi, baş uzayında), ic, ka, alet}. bacak:{y,yur,renk}. Köken = çene ucu; baş ~230 birim. st: {ink,w,renk(c),golge}
const L=(a,b,t)=>a+(b-a)*t;
export const mix=(a,b,t)=>{const p=s=>[1,3,5].map(i=>parseInt(s.slice(i,i+2),16)),A=p(a),B=p(b);return'#'+A.map((v,i)=>Math.round(L(v,B[i],t)).toString(16).padStart(2,'0')).join('')};
export const KART={
 anne:{ten:'#f0c09c',sac:'#7a4a34',kas:'#5a3424',ust:'#cf6a80',yaka:'#f3e4d2'},
 baba:{ten:'#e3b18a',sac:'#c9c6cc',kas:'#a9a5ae',ust:'#7f9160',yaka:'#f1ead8',biyik:'#bdb9c2'},
 ogul:{ten:'#e9b78f',sac:'#3a2620',kas:'#2e1c16',ust:'#4d82b4',yaka:'#e8eef4'},
 // ek kadro
 babag:{tip:'baba',ten:'#e3b18a',sac:'#33241f',kas:'#2a1c18',ust:'#8a5a3c',yaka:'#f1e6d0',biyik:'#33241f',genc:1},
 dede:{tip:'baba',ten:'#e0ab84',sac:'#ece9ee',kas:'#d8d4dc',ust:'#6d6a86',yaka:'#f3efe4',biyik:'#e4e0e8',gozluk:1},
 usta:{tip:'baba',ten:'#dba67c',sac:'#a8a2a6',kas:'#8c868c',ust:'#5a7a8c',yaka:'#efe6d2',biyik:'#a39ca0',kasket:'#5c4a3c'},
 nine:{tip:'anne',ten:'#edc0a0',sac:'#dcd8de',kas:'#b8b0b8',ust:'#8a6a9c',yaka:'#f3e4d2',esarp:'#f4efe2',sal:0},
 teyze:{tip:'anne',ten:'#efc3a0',sac:'#a89aa0',kas:'#8c7c84',ust:'#4f8a86',yaka:'#f3e4d2',gozluk:1,sal:0},
 kadin:{tip:'anne',ten:'#efbf9a',sac:'#2e2024',kas:'#2a1a1c',ust:'#c98a3c',yaka:'#f3e4d2',sal:0},
 adam:{tip:'ogul',ten:'#e4b088',sac:'#5a4436',kas:'#4a3428',ust:'#6a8a5c',yaka:'#eef0e6'},
 kiz:{tip:'anne',ten:'#f2c6a2',sac:'#5e3a28',kas:'#4c2e20',ust:'#f0b23e',yaka:'#fff',cocuk:.66,sal:0,orgu:'#e2506a'},
 cocuk:{tip:'ogul',ten:'#eebc94',sac:'#3a2620',kas:'#2e1c16',ust:'#d9583f',yaka:'#fff6e6',cocuk:.66}};
const IK=(s,hx,hy,sy,ic)=>{const sx=s*122,dx=hx-sx,dy=hy-sy,A=150,B=150,d=Math.min(Math.hypot(dx,dy),A+B-2),b=Math.atan2(dy,dx),al=Math.acos(Math.max(-1,Math.min(1,(A*A+d*d-B*B)/(2*A*d)))),op=[b+al,b-al].sort((p,q)=>s*(Math.cos(q)-Math.cos(p))),a1=op[ic?1:0];return[a1,Math.atan2(sy+Math.sin(b)*d-sy-Math.sin(a1)*A,Math.cos(b)*d-Math.cos(a1)*A)]};
export function sk(g,ciz,c,st,ic){const p=new Path2D();ciz(p);if(st.golge){g.save();g.shadowColor=st.golge;g.shadowBlur=st.gb||16;g.shadowOffsetY=st.gy||8;g.shadowOffsetX=4;g.fillStyle=st.renk(c);g.fill(p);g.restore()}
 if(st.dolgu!==0){g.fillStyle=st.renk(c);g.fill(p);if(ic&&st.ic!==0){g.save();g.clip(p);ic(g);g.restore()}}else{g.fillStyle=st.zemin||'#fdfbf4';g.fill(p)}
 if(st.w){g.lineWidth=st.w;g.strokeStyle=st.ink;g.lineJoin=g.lineCap='round';g.stroke(p)}return p}
export const cz=(g,c,w,...P)=>{g.strokeStyle=c;g.lineWidth=w;g.lineCap='round';g.lineJoin='round';g.beginPath();g.moveTo(P[0],P[1]);for(let i=2;i<P.length;i+=4)P.length-i>=4?g.quadraticCurveTo(P[i],P[i+1],P[i+2],P[i+3]):g.lineTo(P[i],P[i+1]);g.stroke()};
function el(g,x,y,a,ten,st,kapali){g.save();g.translate(x,y);g.rotate(a);for(const[r,len,w]of kapali?[[.5,30,19],[.2,30,19],[-.1,30,19],[-.4,28,18]]:[[.42,46,16],[.14,52,16],[-.12,52,16],[-.4,45,15]])sk(g,p=>{const c=Math.cos(r),s=Math.sin(r),q=w/2;p.moveTo(16-s*q,s*34+c*q);p.lineTo(16+c*len-s*q,s*(34+len)+c*q);p.arc(16+c*len,s*(34+len),q,r+1.57,r-1.57,true);p.lineTo(16+s*q,s*34-c*q);p.closePath()},ten,st);
 sk(g,p=>p.ellipse(10,0,30,28,0,0,7),ten,st);sk(g,p=>{p.moveTo(-6,-22);p.quadraticCurveTo(14,-50,34,-40);p.quadraticCurveTo(36,-26,18,-14);p.closePath()},ten,st);g.fillStyle=st.dolgu===0?(st.zemin||'#fdfbf4'):st.renk(ten);g.beginPath();g.ellipse(8,-4,23,19,0,0,7);g.fill();g.restore()}
export function kisi(g,o){const K={...KART[o.k],...o.kart},B=K.tip||o.k,q0=K.cocuk||1,GV=f=>{g.save();g.translate(0,20);g.scale(q0,q0);g.translate(0,-20);f();g.restore()},st=o.st,T=K.ten,br=Math.sin((o.t||0)*1.8)*2.5,koyu=(c,q=.3)=>st.renk(mix(c,'#3a1c30',q)),ink=st.ink,w=st.w||0,b=o.bak||0;
 g.save();g.translate(o.x,o.y);g.scale((o.yon||1)*o.s,o.s);
 const kol=(s,A)=>{if(!A)return;if(A.h)A=[...IK(s,A.h[0]/q0,(A.h[1]-20)/q0+20,112+br,A.ic),A.ka,A.alet];const[a1,a2,ka,alet]=A,sx=s*122,sy=112+br,ex=sx+Math.cos(a1)*150,ey=sy+Math.sin(a1)*150,hx=ex+Math.cos(a2)*138,hy=ey+Math.sin(a2)*138,n=(a,q)=>[-Math.sin(a)*q,Math.cos(a)*q],p1=n(a1,42),p2=n((a1+a2)/2,36),p3=n(a2,29);
  if(alet&&alet.arka)alet.arka(g,hx+Math.cos(a2)*26,hy+Math.sin(a2)*26,a2);el(g,hx+Math.cos(a2)*8,hy+Math.sin(a2)*8,a2,T,st,ka);
  sk(g,p=>{p.moveTo(sx+p1[0],sy+p1[1]);p.quadraticCurveTo(ex+p2[0]*1.2,ey+p2[1]*1.2,hx+p3[0],hy+p3[1]);p.lineTo(hx-p3[0],hy-p3[1]);p.quadraticCurveTo(ex-p2[0]*1.2,ey-p2[1]*1.2,sx-p1[0],sy-p1[1]);p.arc(sx,sy,42,a1-1.57,a1+1.57,true);p.closePath()},K.ust,st,g=>{g.strokeStyle=koyu(K.ust,.3);g.lineWidth=5;g.beginPath();g.moveTo(ex-p2[0]*.8,ey-p2[1]*.8);g.lineTo(ex+p2[0]*.3,ey+p2[1]*.3);g.stroke();g.fillStyle=koyu(K.ust,.22);g.globalAlpha=.55;g.beginPath();g.moveTo(sx+p1[0],sy+p1[1]);g.quadraticCurveTo(ex+p2[0]*1.2,ey+p2[1]*1.2,hx+p3[0],hy+p3[1]);g.lineTo(hx+p3[0]*.1,hy+p3[1]*.1);g.quadraticCurveTo(ex+p2[0]*.2,ey+p2[1]*.2,sx,sy);g.fill();g.globalAlpha=1});alet&&alet.on&&alet.on(g,hx+Math.cos(a2)*26,hy+Math.sin(a2)*26,a2)};
 if(o.yalnizKol){GV(()=>kol(1,o.kol?.[1]));g.restore();return}
 // arka saç
 if(K.orgu)for(const e of[-1,1]){const yy=Math.sin((o.t||0)*2+e)*4;sk(g,p=>{p.moveTo(e*84,-120);p.bezierCurveTo(e*170,-130+yy,e*168,-20+yy,e*126,34+yy);p.bezierCurveTo(e*112,-10,e*110,-50,e*80,-70);p.closePath()},K.sac,st);sk(g,p=>p.ellipse(e*98,-108,17,22,e*.5,0,7),K.orgu,st)}else if(B=='anne')sk(g,p=>{p.moveTo(-88,-150);p.bezierCurveTo(-128,-60,-136,40,-112,122+br);p.quadraticCurveTo(-60,150,-20,100);p.lineTo(20,100);p.quadraticCurveTo(70,150,116,118+br);p.bezierCurveTo(134,30,126,-70,88,-150);p.closePath()},mix(K.sac,'#2a1420',.2),st);
 GV(()=>{const H=o.boy||520;
 if(o.bacak){const b=o.bacak,yr=b.yur||0,r=b.renk||'#3c4660';for(const e of[-1,1]){const d=Math.sin(yr+(e>0?0:3.14)),kx=e*50+d*46,ky=H+(b.uz||230)-Math.max(0,Math.cos(yr+(e>0?0:3.14)))*(b.yur!=null?34:0);sk(g,p=>{p.moveTo(e*50-46,H-60);p.lineTo(e*50+46,H-60);p.lineTo(kx+34,ky);p.lineTo(kx-34,ky);p.closePath()},b.etek?K.ten:r,st);sk(g,p=>{p.moveTo(kx-36,ky-8);p.lineTo(kx+36,ky-8);p.quadraticCurveTo(kx+40+(e*14),ky+20,kx+52*(o.don||e),ky+34);p.lineTo(kx-40,ky+34);p.closePath()},b.pabuc||'#2e2226',st)}if(b.etek)sk(g,p=>{p.moveTo(-120,H-150);p.lineTo(120,H-150);p.quadraticCurveTo(170,H,176+Math.sin(yr)*10,H+(b.etekUz||110));p.quadraticCurveTo(0,H+(b.etekUz||110)+24,-176+Math.sin(yr)*10,H+(b.etekUz||110));p.quadraticCurveTo(-170,H,-120,H-150)},b.etek,st)}
 if(!o.kolOn)kol(-1,o.kol?.[0]);
 // boyun + gövde
 sk(g,p=>{p.moveTo(-40,-40);p.lineTo(-44,64);p.lineTo(44,64);p.lineTo(40,-40)},mix(T,'#a05038',.22),st);
 sk(g,p=>{p.moveTo(-46,44+br);p.quadraticCurveTo(-140,62+br,-158,116+br);p.bezierCurveTo(-152,220,-140,330,-150,H);p.lineTo(150,H);p.bezierCurveTo(140,330,152,220,158,116+br);p.quadraticCurveTo(140,62+br,46,44+br);p.quadraticCurveTo(0,84+br,-46,44+br)},K.ust,st,g=>{const q=g.createLinearGradient(-150,0,160,0);q.addColorStop(.45,'rgba(40,10,50,0)');q.addColorStop(1,'rgba(40,10,50,.34)');g.fillStyle=q;g.fillRect(-170,0,340,H);for(const s of[-1,1])cz(g,koyu(K.ust,.3),5,s*96,190,s*84,260,s*98,340)});
 if(B!='anne'){sk(g,p=>{p.moveTo(-50,40+br);p.lineTo(0,112+br);p.lineTo(50,40+br);p.lineTo(64,66+br);p.lineTo(8,150+br);p.lineTo(0,132+br);p.lineTo(-8,150+br);p.lineTo(-64,66+br);p.closePath()},K.yaka,st)}
 if(B=='baba'){if(w)cz(g,ink,w*.8,0,150+br,2,H);else cz(g,koyu(K.ust,.4),4,0,150,2,H);for(let i=0;i<4&&190+i*72<H-24;i++)sk(g,p=>p.arc(14,190+i*72+br,8,0,7),'#d9b25a',st)}
 if(B=='anne'){if(K.sal!==0){sk(g,p=>{p.moveTo(-70,46+br);p.quadraticCurveTo(0,104,70,46+br);p.quadraticCurveTo(84,78,60,96+br);p.quadraticCurveTo(0,132,-60,96+br);p.quadraticCurveTo(-84,78,-70,46+br)},'#f2c65e',st);sk(g,p=>{p.moveTo(30,98);p.quadraticCurveTo(66,150,52,226+br);p.lineTo(94,212+br);p.quadraticCurveTo(92,140,58,88);p.closePath()},'#f2c65e',st)}
  if(o.onluk)sk(g,p=>{p.moveTo(-86,196);p.lineTo(86,196);p.lineTo(120,H);p.lineTo(-120,H);p.closePath()},'#f6ecdc',st,g=>{g.fillStyle=st.renk('#d97a86');for(let i=0;i<24;i++){g.beginPath();g.arc(-110+(i%6)*44+(i/6|0)%2*22,226+(i/6|0)*52,6,0,7);g.fill()}})}
});
 // baş
 g.save();g.translate(0,-20);g.rotate(o.eg||0);g.translate(0,20);
 for(const s of[-1,1])sk(g,p=>p.ellipse(s*90-b*7,-98,15,25,s*.12,0,7),s>0?mix(T,'#a05038',.2):T,st);
 sk(g,p=>{p.moveTo(-88,-130);p.bezierCurveTo(-94,-60,-74,-18,-36,-3);p.quadraticCurveTo(0,8,36,-3);p.bezierCurveTo(74,-18,94,-60,88,-130);p.bezierCurveTo(84,-236,-84,-236,-88,-130)},T,st,g=>{const q=g.createLinearGradient(-60,0,96,20);q.addColorStop(.5,'rgba(150,60,50,0)');q.addColorStop(1,'rgba(150,60,50,.32)');g.fillStyle=q;g.fillRect(-100,-240,200,260);g.fillStyle=`rgba(226,96,84,${B=='anne'?.32:.18})`;for(const s of[-1,1]){g.beginPath();g.ellipse(s*52+b*8,-62,21,14,0,0,7);g.fill()}});
 if(st.yuzsuz){}else{const F=st.w?ink:koyu(T,.62),gz=o.goz??1,ks=o.kas||0;
 for(const s of[-1,1]){const x=s*37+b*12,y=-104;if(gz<.18)cz(g,F,6,x-20,y,x,y+(o.kapGul?-11:9),x+20,y);else{g.save();const p=new Path2D();p.moveTo(x-22,y+2);p.quadraticCurveTo(x-2,y-25*gz,x+22,y+1);p.quadraticCurveTo(x,y+18*gz,x-22,y+2);g.fillStyle='#fffdf6';g.fill(p);g.clip(p);g.fillStyle=B=='ogul'?'#4a3020':'#5a3a22';g.beginPath();g.arc(x+b*7,y-1+(o.by||0)*6,11.5,0,7);g.fill();g.fillStyle='#140a08';g.beginPath();g.arc(x+b*7,y-1+(o.by||0)*6,6,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(x+b*7-4,y-6+(o.by||0)*6,3.2,0,7);g.fill();g.restore();cz(g,F,B=='anne'?7:5.5,x-23,y+2,x-2,y-25*gz,x+23,y+1);if(B=='anne')cz(g,F,4,x+s*22,y,x+s*30,y-8);cz(g,F,2.4,x-15,y+13*gz,x,y+19*gz,x+15,y+12*gz)}
  cz(g,st.renk(K.kas),B=='anne'?7:11,x-s*22,y-34-ks*12-(o.uz||0)*10,x,y-44-Math.max(0,ks)*4,x+s*26,y-30+(o.uz||0)*8);
  if(B=='baba'&&!K.genc){cz(g,F,2.6,x+s*30,y+2,x+s*42,y-4);cz(g,F,2.6,x+s*30,y+9,x+s*42,y+10);cz(g,F,2.4,s*30+b*8,-52,s*44+b*6,-38,s*42+b*5,-24)}}
 if(B=='baba'&&!K.genc)for(const y of[-172,-184])cz(g,koyu(T,.4),3,-34+b*8,y,b*8,y-7,36+b*8,y);
 cz(g,F,4,b*14+3,-94,b*20+17,-62,b*16+2,-57);
 const mx=b*13,my=-30,ac=o.ac||0,gu=o.gul||0;
 if(ac>.12){sk(g,p=>{p.moveTo(mx-22-gu*4,my-2-gu*4);p.quadraticCurveTo(mx,my-4,mx+22+gu*4,my-2-gu*4);p.quadraticCurveTo(mx,my+10+ac*34,mx-22-gu*4,my-2-gu*4)},'#7a2a30',{...st,golge:0,dolgu:1,renk:c=>c,w:st.w?st.w*.7:0});g.fillStyle='#fff8ee';g.fillRect(mx-13,my-1,26,5)}
 else cz(g,F,5,mx-24,my-gu*7,mx,my+gu*13,mx+24,my-gu*7);
 if(B=='anne'&&!K.cocuk){g.globalAlpha=.55;cz(g,st.renk('#c84a5a'),5,mx-12,my+10+ac*20,mx,my+15+ac*22,mx+12,my+10+ac*20);g.globalAlpha=1}
 if(K.biyik)sk(g,p=>{p.moveTo(mx,-53);p.bezierCurveTo(mx-24,-62,mx-46,-46,mx-58,-36);p.bezierCurveTo(mx-44,-24,mx-14,-32,mx,-40);p.bezierCurveTo(mx+14,-32,mx+44,-24,mx+58,-36);p.bezierCurveTo(mx+46,-46,mx+24,-62,mx,-53)},K.biyik,{...st,golge:0});
 }
 // ön saç
 const tel=(P)=>P.forEach(q=>cz(g,koyu(K.sac,.35),3.2,...q));
 if(B=='anne'){sk(g,p=>{p.moveTo(6,-216);p.bezierCurveTo(-70,-240,-118,-180,-104,-88);p.bezierCurveTo(-102,-60,-104,-40,-98,-22);p.bezierCurveTo(-84,-60,-88,-110,-66,-140);p.bezierCurveTo(-44,-166,-14,-180,6,-216)},K.sac,st);sk(g,p=>{p.moveTo(-2,-216);p.bezierCurveTo(70,-242,118,-180,104,-88);p.bezierCurveTo(102,-60,106,-40,98,-20);p.bezierCurveTo(84,-60,90,-112,68,-140);p.bezierCurveTo(46,-166,16,-180,-2,-216)},K.sac,st);if(st.ic!==0||st.w)tel([[-20,-204,-84,-170,-92,-80],[20,-204,84,-170,92,-80]])}
 if(B=='baba'){sk(g,p=>{p.moveTo(-92,-96);p.bezierCurveTo(-112,-150,-100,-206,-52,-226);p.bezierCurveTo(-10,-246,60,-240,86,-196);p.bezierCurveTo(108,-164,104,-126,93,-96);p.bezierCurveTo(88,-128,84,-150,72,-166);p.bezierCurveTo(40,-200,-30,-204,-66,-168);p.bezierCurveTo(-82,-150,-86,-128,-92,-96)},K.sac,st);if(st.ic!==0||st.w)tel([[-60,-196,-10,-226,50,-206],[-84,-150,-80,-180,-50,-204]])}
 if(B=='ogul'){sk(g,p=>{p.moveTo(-93,-98);p.bezierCurveTo(-118,-168,-96,-232,-30,-240);p.bezierCurveTo(20,-262,92,-242,102,-180);p.bezierCurveTo(108,-150,102,-122,93,-98);p.bezierCurveTo(90,-130,84,-150,70,-162);p.bezierCurveTo(50,-148,10,-150,-14,-172);p.bezierCurveTo(-30,-150,-60,-146,-74,-150);p.bezierCurveTo(-84,-134,-88,-120,-93,-98)},K.sac,st);if(st.ic!==0||st.w)tel([[-14,-172,10,-210,56,-222],[-60,-150,-66,-196,-30,-224]])}
 if(K.esarp){sk(g,p=>{p.moveTo(-60,4);p.bezierCurveTo(-128,-40,-130,-236,0,-250);p.bezierCurveTo(130,-236,128,-40,60,4);p.quadraticCurveTo(84,-60,80,-120);p.bezierCurveTo(70,-196,-70,-196,-80,-120);p.quadraticCurveTo(-84,-60,-60,4)},K.esarp,st,g=>{g.fillStyle=st.renk('#c8607a');for(let i=0;i<14;i++){const a=3.3+i*.2;g.beginPath();g.arc(Math.cos(a)*106,-120+Math.sin(a)*112,5,0,7);g.fill()}});sk(g,p=>{p.moveTo(-58,0);p.quadraticCurveTo(0,40,58,0);p.quadraticCurveTo(40,44,14,40);p.lineTo(34,96);p.lineTo(0,56);p.lineTo(-34,96);p.lineTo(-14,40);p.quadraticCurveTo(-40,44,-58,0)},K.esarp,st)}
 if(K.kasket){sk(g,p=>{p.moveTo(-100,-158);p.bezierCurveTo(-116,-250,116,-256,102,-158);p.quadraticCurveTo(0,-190,-100,-158)},K.kasket,st);sk(g,p=>{p.moveTo(-84,-168);p.quadraticCurveTo(0,-196,84,-168);p.quadraticCurveTo(70,-138,0,-146);p.quadraticCurveTo(-70,-138,-84,-168)},mix(K.kasket,'#1a1014',.25),st)}
 if(K.gozluk&&!st.yuzsuz){const c=st.w?st.ink:st.renk('#3a2c34');g.strokeStyle=c;g.lineWidth=5;for(const e of[-1,1]){g.beginPath();g.ellipse(e*38+b*12,-100,31,28,0,0,7);g.stroke()}cz(g,c,5,-7+b*12,-102,b*12,-108,7+b*12,-102)}
 if(o.yuz)o.yuz(g);
 g.restore();GV(()=>{if(o.kolOn)kol(-1,o.kol?.[0]);kol(1,o.kol?.[1])});g.restore()}

// fotoğraf makinesi (yüzde ya da elde) ve onu tutan adamın gölgesi
export function makine(g,x,y,k,st,a=0){g.save();g.translate(x,y);g.rotate(a);g.scale(k,k);sk(g,p=>p.roundRect(-92,-58,184,116,14),'#3a3436',st);sk(g,p=>p.roundRect(-92,-58,184,34,10),'#c9c4bd',st);sk(g,p=>p.roundRect(-34,-80,68,30,7),'#c9c4bd',st);sk(g,p=>p.arc(0,6,44,0,7),'#1f1b1e',st);sk(g,p=>p.arc(0,6,29,0,7),'#46607a',{...st,golge:0});g.fillStyle='rgba(255,255,255,.75)';g.beginPath();g.ellipse(-10,-5,8,5,-.6,0,7);g.fill();sk(g,p=>p.roundRect(54,-70,24,14,4),'#c9c4bd',{...st,golge:0});g.restore()}
// birim: ayak (0,0), baş tepesi y=-1000; kollar yana açık, eller yüzde
export const golgeYol=()=>{const p=new Path2D();p.moveTo(-250,760);p.lineTo(-96,-430);p.lineTo(-128,-700);p.quadraticCurveTo(-140,-742,-96,-752);p.lineTo(-44,-768);p.lineTo(-44,-796);p.bezierCurveTo(-96,-820,-104,-985,0,-996);p.bezierCurveTo(104,-985,96,-820,44,-796);p.lineTo(44,-768);p.lineTo(96,-752);p.quadraticCurveTo(140,-742,128,-700);p.lineTo(96,-430);p.lineTo(250,760);p.lineTo(60,760);p.lineTo(4,-360);p.lineTo(-4,-360);p.lineTo(-60,760);p.closePath();for(const e of[-1,1]){p.moveTo(e*92,-742);p.lineTo(e*250,-690);p.quadraticCurveTo(e*286,-690,e*272,-730);p.lineTo(e*104,-900);p.lineTo(e*70,-866);p.lineTo(e*190,-742);p.lineTo(e*100,-712);p.closePath()}p.roundRect(-112,-936,224,86,16);p.roundRect(-34,-958,68,30,8);return p};
const GY=golgeYol();export function golge(g,x,y,kx,ky,c,a,eg=0){g.save();g.transform(kx,0,eg,ky,x,y);g.globalAlpha*=a;g.globalCompositeOperation='multiply';g.fillStyle=c;g.fill(GY,'nonzero');g.restore()}
