import { Toon, flap, blinkAt, PLUM } from '/engine/src/toon.js';
const W=1080,H=1920,cv=document.getElementById('out'),g=cv.getContext('2d');
const Z={add(){},userData:{}};
const PK={headW:262,headH:244,longHair:'#e2b13c',hairLen:300,cloth:'#c4552a',pattern:'hstripes',stripe:'#6a2a1c',skirt:'#4f7fb8',boots:'#9a5a2e',blush:'#f2a0a0',collar:false,bodyW:170,drop:120,height:1.05,scarf:'#2f6ab0',scarfY:150};
const LM={headW:276,headH:254,mane:'#e0a03a',ears:true,nose:'#6a3a2a',cloth:'#e2b45a',collar:false,scarf:'#c8323a',scarfY:150,tail:'#d08a2a',tailSide:1,bodyW:230,drop:150,height:1.45};
const PM={headW:250,headH:226,catEars:'#8c8c9a',tabby:'#8c8c9a',whiskers:true,nose:'#e88a9a',cloth:'#8c8c9a',pattern:'hstripes',stripe:'#6c6c7a',tail:'#8c8c9a',tailSide:1,scarf:'#e07a2a',scarfY:40,collar:false,bodyW:200,body:'sit',drop:60,height:.5};
const pk=new Toon(PK,Z),lm=new Toon(LM,Z),pm=new Toon(PM,Z);
const J=async f=>(await fetch(f+'?'+Math.random())).json();
const D=await J('/p7/zaman.json'),env=await J('/p7/env.json'),PT={};
for(const w of D.words){const p=PT[w.part]||={s:w.start,e:w.end};p.e=w.end;}
const DUR=D.duration,P=(k,f=0)=>{const p=PT['P'+String(k).padStart(2,'0')];return p.s+(p.e-p.s)*f;},PS=k=>P(k),PE=k=>P(k,1);
const wt=(part,n)=>D.words.filter(w=>w.part==='P'+String(part).padStart(2,'0'))[n].start;
const cl=x=>Math.max(0,Math.min(1,x)),S=x=>{x=cl(x);return x*x*(3-2*x);},ra=(t,a,b)=>S((t-a)/(b-a)),mx=(a,b,u)=>a+(b-a)*u,bk=x=>{x=cl(x);const c=1.9;return 1+(c+1)*(x-1)**3+c*(x-1)**2;};
const hs=(i,k=0)=>{const x=Math.sin(i*12.9898+k*78.233)*43758.5453;return x-Math.floor(x);};
const MONO='"DejaVu Sans Mono"';
// olay zamanlari
const E={dag:wt(2,5),dagOk:wt(2,7),neh:wt(3,0),nehOk:wt(3,2),pen:wt(3,3),penOk:wt(3,5),lim:PS(4),kabT:P(5,.1),rain:wt(7,5)-.1,yut:wt(8,3),eTus:wt(8,4),
 yuva:[P(11,.02),P(11,.2),P(11,.38),P(11,.5)],evOk:PE(11)+.15,hik:PE(12)+.55,ev2:PE(12)+.95};
window.__E=E;
function toon(T,x,y,h,p,{sx=1,rot=0,sh=1}={}){ // x,y: ayak noktasi; h: tasarim 1000 birimin piksel boyu
  T.draw({lit:-1,shade:'#ddd2ec',rim:{color:'#ffd9a0',a:.35},...p});const k=h/1000;
  if(sh){g.save();g.globalAlpha=.34*sh;g.fillStyle='#1c1026';g.filter='blur(7px)';g.beginPath();g.ellipse(x+h*.05,y,h*.2,h*.035,0,0,6.29);g.fill();g.restore();}
  g.save();g.translate(x,y);g.rotate(rot);g.scale(k*sx,k);g.drawImage(T.c,-384,-1160,768,1184);g.restore();}
const KEYS=['QWERTYUIOP','ASDFGHJKL','ZXCVBNM'];
function daktilo(x,y,s,{press='',noE=false,paper='',eGlow=0,shake=0}={}){
  g.save();g.translate(x+shake*Math.sin(T0*70)*5,y);g.scale(s,s);g.lineJoin='round';g.lineCap='round';
  const R=(X,Y,w,h,r,f,lw=8)=>{g.beginPath();g.roundRect(X,Y,w,h,r);g.fillStyle=f;g.fill();if(lw){g.lineWidth=lw;g.strokeStyle=PLUM;g.stroke();}};
  g.save();g.globalAlpha=.36;g.fillStyle='#1c1026';g.filter='blur(9px)';g.beginPath();g.ellipse(12,2,330,34,0,0,6.29);g.fill();g.restore();
  R(-165,-560,330,300,8,'#fffaf0');                                      // kagit
  g.save();g.fillStyle='#2a1a2c';g.textAlign='center';g.textBaseline='middle';const n=paper.length||1;g.font=`bold ${Math.min(118,300/n/.62)}px ${MONO}`;g.fillText(paper,0,-462);g.restore();
  R(-250,-332,500,54,27,'#3a3f52');R(-292,-324,46,38,12,'#d8b44a');R(246,-324,46,38,12,'#d8b44a');     // merdane
  g.beginPath();g.moveTo(-228,-290);g.lineTo(228,-290);g.lineTo(312,-20);g.quadraticCurveTo(312,0,290,0);g.lineTo(-290,0);g.quadraticCurveTo(-312,0,-312,-20);g.closePath();
  const gr=g.createLinearGradient(-300,0,300,0);gr.addColorStop(0,'#2fa79a');gr.addColorStop(.6,'#1f8a82');gr.addColorStop(1,'#14635f');g.fillStyle=gr;g.fill();g.lineWidth=9;g.strokeStyle=PLUM;g.stroke();
  R(-120,-276,240,40,14,'#0f4f4d',6);g.strokeStyle='#d8b44a';g.lineWidth=4;for(let i=-9;i<=9;i++){g.beginPath();g.moveTo(i*6,-268);g.lineTo(i*11,-242);g.stroke();}
  KEYS.forEach((r,j)=>{const w=[48,50,52][j],y0=-196+j*62;[...r].forEach((c,i)=>{const X=(i-(r.length-1)/2)*w*1.06,dn=press===c?9:0,gone=noE&&c==='E';
    g.beginPath();g.arc(X,y0+7,22,0,6.29);g.fillStyle=PLUM;g.fill();
    if(gone){g.beginPath();g.arc(X,y0+5,17,0,6.29);g.fillStyle='#07050c';g.fill();g.strokeStyle='#ff5a4a';g.lineWidth=5;g.beginPath();g.arc(X,y0+3,27+3*Math.sin(T0*9),0,6.29);g.stroke();return;}
    g.beginPath();g.arc(X,y0+dn,21,0,6.29);g.fillStyle=c==='E'?'#ffcf3a':press===c?'#ffe9a8':'#fbf4e4';g.fill();g.lineWidth=5;g.strokeStyle=PLUM;g.stroke();
    if(c==='E'&&eGlow){g.save();g.globalAlpha=eGlow;g.strokeStyle='#fff6c0';g.lineWidth=7;g.beginPath();g.arc(X,y0,31,0,6.29);g.stroke();g.restore();}
    g.fillStyle='#2a1a2c';g.font=`bold 25px ${MONO}`;g.textAlign='center';g.textBaseline='middle';g.fillText(c,X,y0+dn+2);});});
  g.restore();}
function kutuk(x,y,w,h){g.save();g.lineWidth=9;g.strokeStyle=PLUM;g.fillStyle='#8a5a34';g.beginPath();g.moveTo(x-w/2,y-h);g.lineTo(x-w/2-10,y);g.quadraticCurveTo(x,y+34,x+w/2+10,y);g.lineTo(x+w/2,y-h);g.closePath();g.fill();g.stroke();
  g.strokeStyle='#5e3a20';g.lineWidth=5;for(let i=-3;i<=3;i++){g.beginPath();g.moveTo(x+i*w*.13,y-h+26);g.lineTo(x+i*w*.135,y-4);g.stroke();}
  g.fillStyle='#d8a368';g.strokeStyle=PLUM;g.lineWidth=9;g.beginPath();g.ellipse(x,y-h,w/2,w*.085,0,0,6.29);g.fill();g.stroke();g.restore();}
function harf(c,x,y,s,rot=0,a=1,col='#ffd84a'){g.save();g.globalAlpha=a;g.translate(x,y);g.rotate(rot);g.font=`bold ${s}px ${MONO}`;g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';g.strokeStyle=PLUM;g.lineWidth=s*.17;g.strokeText(c,0,s*.05);g.strokeText(c,0,0);g.fillStyle=col;g.fillText(c,0,0);g.restore();}
// daktilodan firlayip gokte kelime olan harfler; sonra dagilip sahneye karisir
function kelime(w,times,off,from,y=560,s=210){const n=w.length,M=g.getTransform();from=[from[0]*M.a+M.e,from[1]*M.a+M.f];g.save();g.setTransform(1,0,0,1,0,0);[...w].forEach((c,i)=>{const u=(T0-times[i])/.42;if(u<0)return;const q=bk(u),X=W/2+(i-(n-1)/2)*Math.min(s*.78,940/n);
  const x=mx(from[0],X,S(u)),yy=mx(from[1],y,q)-Math.sin(cl(u)*3.14)*60,o=cl((T0-off-i*.05)/.4);if(o>=1)return;harf(c,x,yy+o*260,s*mx(.3,1,S(u))*(1+o*.5),(1-S(u))*(i%2?1:-1)+o*.4*(i%2?1:-1),1-o);});g.restore();}
function esle(w,t0,t1){return [...w].map((_,i)=>mx(t0,t1,w.length>1?i/(w.length-1):0));}
function yazi(){ // altyazi: tek/iki kelime, ustte
  const G=window.__G||=(()=>{const o=[],ws=D.words;for(let i=0;i<ws.length;i++){const w=ws[i],n=ws[i+1],b=w.word.replace(/[^\p{L}]/gu,'');if(n&&n.part===w.part&&b.length<=4&&!/[.,:!?]$/.test(w.word)&&(w.word+n.word).length<=13){o.push({t:w.word+' '+n.word,s:w.start,e:n.end,p:w.part});i++;}else o.push({t:w.word,s:w.start,e:w.end,p:w.part});}
    o.forEach((x,i)=>x.u=o[i+1]&&o[i+1].s-x.e<.35?o[i+1].s:x.e+.3);return o;})();
  const c=G.find(c=>T0>=c.s-.02&&T0<c.u);if(!c)return;const age=T0-c.s,s=92*(age<.08?1.1-age/.08*.1:1);
  g.save();g.font=`900 ${s}px Poppins,"DejaVu Sans",sans-serif`;g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';g.shadowColor='rgba(10,6,20,.6)';g.shadowBlur=18;g.strokeStyle='#140c1c';g.lineWidth=s*.22;g.strokeText(c.t,W/2,300);g.shadowColor='transparent';g.fillStyle='#fff';g.fillText(c.t,W/2,300);g.restore();}
let T0=0,bgI=-1,bg=null;const BF=D.bgfps||12;
async function arka(t){const i=Math.min(Math.floor(t*BF),D.bgn-1);if(i!==bgI){const im=new Image();im.src=`/p7/bg/${String(i+1).padStart(4,'0')}.jpg`;await im.decode();bg=im;bgI=i;}}
// kamera: [zoom, odakX, odakY] (sahne koordinati); arka plan daha az buyur (derinlik)
function kam(t){const K=[[0,1.12,540,1250],[PE(1)+.3,1.0,540,960],[PS(2)-.02,1.26,455,1430,1],[E.dag+.1,1.2,470,1400],[E.dagOk-.05,1.0,540,960,2],[PS(3),1.0,540,960],[PE(3)+.2,1.06,540,1000],
  [PS(4)-.02,1.08,540,1400,1],[PE(4)+.2,1.16,580,1400],[PS(5)-.05,1.0,540,960,2],[PE(5)+.6,1.05,540,1050],[PS(6)-.1,1.2,560,1330,1],[PE(6)+.4,1.28,570,1320],[PS(7)-.02,1.1,540,1200,1],[E.rain,1.0,540,960],[PE(7)+.2,1.0,540,960],
  [PS(8)-.02,1.2,590,1290,1],[PE(8)+.4,1.3,600,1290],[PS(9)-.02,1.16,460,1400,1],[PE(9)+.4,1.26,440,1400],[PS(10)-.02,1.0,540,960,1],[PE(10)+.3,1.1,540,1200],[PS(11)-.1,1.26,440,1420,1],[E.yuva[3]+.2,1.2,450,1400],[E.evOk+.1,1.0,540,960,2],[PE(12)+.4,1.05,520,1100],[E.hik,1.05,520,1100],[E.ev2+.25,1.0,540,960],[DUR,1.04,540,1000]];
  let i=0;while(i<K.length-1&&t>=K[i+1][0])i++;const a=K[i],b=K[i+1]||a;if(b[4]===1)return a.slice(1,4).map((v,j)=>v+(j?0:.012*(t-a[0])));const u=b===a?0:b[4]===2?ra(t,Math.max(a[0],b[0]-.3),b[0]):S((t-a[0])/(b[0]-a[0]));return [0,1,2].map(j=>mx(a[j+1],b[j+1],u));}
const bl=(s,...w)=>blinkAt(T0,s,w);
const idle=(i,a=3)=>Math.sin(T0*2.1+i*1.7)*a;
function sahne(t){
  const talk=(a,b)=>t>=a&&t<=b?flap(env,t):0,sar=t>E.dagOk&&t<E.dagOk+.35?1:0;
  let [z,fx,fy]=kam(t);const imp=[E.dagOk,E.nehOk,E.kabT,E.yut,E.evOk,E.ev2+.25].reduce((m,e)=>t>=e?Math.max(m,Math.exp(-(t-e)*7)):m,0);const sx=Math.sin(t*61)*imp*14,sy=Math.cos(t*53)*imp*16;
  const bz=1+(z-1)*.55;g.setTransform(1,0,0,1,0,0);g.fillStyle='#000';g.fillRect(0,0,W,H);
  g.save();const cx=mx(540,fx,.55),cy=mx(960,fy,.55);let ox=W/2-cx*bz,oy=H/2-cy*bz;ox=Math.min(0,Math.max(W-W*bz,ox));oy=Math.min(0,Math.max(H-H*bz,oy));g.imageSmoothingQuality='high';g.drawImage(bg,ox+sx*.4-6,oy+sy*.4-6,W*bz+12,H*bz+12);g.restore();
  let X=W/2-fx*z,Y=H/2-fy*z;X=Math.min(0,Math.max(W-W*z,X));Y=Math.min(0,Math.max(H-H*z,Y));g.setTransform(z,0,0,z,X+sx,Y+sy);
  const night=t>=PS(9)-.02&&t<E.evOk+.5?1:0,dark=t>=PS(2)-.02&&t<E.nehOk?1:0;
  const F=1770; // zemin
  const base=night?{rim:{color:'#8aa0ff',a:.3},shade:'#b8b4dc'}:{};
  if(dark&&t<E.dagOk){const q=g.createRadialGradient(540,1500,60,540,1500,620);q.addColorStop(0,'rgba(255,205,120,.42)');q.addColorStop(1,'rgba(255,190,100,0)');g.fillStyle=q;g.fillRect(-200,600,1500,1500);}
  if(t<PS(2)-.02){ // KANCA
    for(let i=0;i<26;i++){const u=((t*.42+hs(i))%1);harf('ABCÇDEFGĞHIİKLMN'[i%15],hs(i,2)*W,H*(.62-u*.75),40+hs(i,3)*60,Math.sin(t*2+i),(1-u)*.85*cl(t*3),i%3?'#ffd84a':'#aef2cf');}
    toon(lm,835,F-20,860,{...base,expr:'worried',look:-.5,blink:bl(2),armL:[120+idle(1,6),70],armR:[120+idle(2,6),70],bob:Math.sin(t*16)*3});
    toon(pk,430,F,820,{...base,expr:t<wt(1,3)?'surprised':'worried',mouth:talk(0,PE(1)),look:t<wt(1,3)?-.6:0,blink:bl(1),armL:t<wt(1,3)?[75,20]:[60,120],armR:[30,60],sweat:1});
    toon(pm,170,F+20,600,{...base,expr:'smug',look:.4,blink:bl(3),wag:Math.sin(t*3)});
  }else if(t<PS(4)-.02){ // DAKTILO + DAG + NEHIR + PENCERE
    const wr=t<E.dag+.5?'DAĞ':t<E.pen-.1&&t>=PS(3)-.1?'NEHİR':t>=E.pen-.1?'PENCERE':'DAĞ',st=wr==='DAĞ'?esle(wr,E.dag-.05,E.dag+.45):wr==='NEHİR'?esle(wr,E.neh-.1,E.neh+.4):esle(wr,E.pen-.1,E.pen+.4),of=wr==='DAĞ'?E.dagOk-.15:wr==='NEHİR'?E.nehOk-.1:E.penOk-.1;
    const n=st.filter(q=>t>=q).length,pr=st.findIndex(q=>t>=q&&t<q+.09),sm={'Ğ':'G','İ':'I'},hit=pr>=0;
    kutuk(600,F+30,560,170);daktilo(600,F-140,.92,{press:hit?(sm[wr[pr]]||wr[pr]):'',paper:t<E.dag-.05?'':wr.slice(0,n)});
    const wow=(t>E.dagOk&&t<PS(3)-.1)||(t>E.nehOk&&t<E.pen-.1)||t>E.penOk;
    toon(pk,205,F+10,830,{...base,expr:wow?'grin':'smile',mouth:talk(PS(2),PE(3)),look:wow?.3:.7,lookY:wow?-.8:.5,blink:bl(1,E.dagOk),armR:wow?[150,20+idle(1,12)]:[62+(hit?-9:0),42],armL:wow?[150,20]:[18,14],bob:wow?-Math.abs(Math.sin(t*9))*26:0,lean:wow?0:3});
    if(t>PS(3)-.1){toon(lm,930,F+20,760,{...base,expr:wow?'surprised':'smile',look:-.5,lookY:wow?-.6:.2,blink:bl(2),armL:[20,10],armR:[20,10]});}
    kelime(wr,st,of,[600,F-560]);
  }else if(t<PS(6)-.1){ // LIMON YAZIYOR, KABAK
    const w='KABAK',yz=t>=P(4,.35)&&!(t>=E.kabT),st=[...esle('KA',P(4,.4),P(4,.8)),E.kabT-.3,E.kabT-.2,E.kabT-.1],n=st.filter(q=>t>=q).length,pr=st.findIndex(q=>t>=q&&t<q+.12),k=t>=E.kabT;
    toon(pk,k?250:215,F+10,790,{...base,expr:k?'surprised':'smile',mouth:talk(PS(4),PE(5)),look:k?.4:.6,lookY:k?-.5:.2,blink:bl(1,E.kabT),armL:k?[70,120]:[16,10],armR:k?[70,120]:[16,10]});
    kutuk(560,F+40,520,150);daktilo(560,F-110,.86,{press:pr>=0?w[pr]:'',paper:w.slice(0,n)});
    toon(lm,890,F+20,860,{...base,expr:k?'worried':'focused',look:k?-.2:-.6,lookY:k?-.6:.5,blink:bl(2,E.kabT),armL:k?[150,40]:[52+(pr>=0?-14:0),yz?30:20],armR:k?[150,40]:[20,20],bob:pr>=0?6:0});
    kelime(w,st.map((_,i)=>E.kabT-.12+i*.05),E.kabT+.75,[560,F-480],560,230);
  }else if(t<PS(7)-.02){ // BANA OYLE BAKMA
    const a=PS(6),turn=S((t-a+.05)/.35); // Limon once kabaga, sonra Pumpkin'e bakar
        toon(lm,790,F+20,880,{...base,expr:t<a+.2?'smile':'smug',look:mx(-.5,-.9,turn),lookY:mx(.95,.1,turn),blink:bl(2),armL:[20,20],armR:[20+idle(1),20],tilt:mx(4,-6,turn)});
    toon(pk,370,F+10,840,{...base,expr:t<a?'neutral':'angry',mouth:talk(a,PE(6)),look:.7,lookY:-.2,blink:bl(1),armL:[34,-120],armR:[34,-120]});kabak2d(585,F+50,105);
  }else if(t<PS(8)-.02){ // PAMUK TUSLARDA, HARF YAGMURU
    const u=cl((t-PS(7)+.05)/(E.rain-PS(7)+.35)),r=t>=E.rain;
    toon(pk,190,F+10,790,{...base,expr:r?'surprised':'worried',mouth:talk(PS(7),PE(7)),look:.4,lookY:r?-.9:.1,blink:bl(1,E.rain),armL:r?[150,60]:[70,60],armR:r?[150,60]:[70,60],bob:r?Math.sin(t*20)*6:0});
    toon(lm,915,F+20,800,{...base,expr:r?'worried':'surprised',look:-.4,lookY:r?-.8:.1,blink:bl(2,E.rain),armL:r?[165,60]:[20,20],armR:r?[165,60]:[20,20]});
    const step=Math.floor(t*9),pk1='SDFGHJKLWTYU'[step%12];kutuk(560,F+40,540,150);daktilo(560,F-110,.9,{press:pk1,paper:'ŞĞÜIÖÇ'.slice(0,1+step%6),shake:.6});
    toon(pm,mx(380,740,S(u)),F-250-Math.abs(Math.sin(t*13))*20,400,{...base,expr:'proud',look:.5,blink:bl(3),wag:Math.sin(t*8)},{sh:0,rot:Math.sin(t*13)*.07});
    if(r)yagmur(t-E.rain,1);
  }else if(t<PS(9)-.02){ // YUTMA
    const y=E.yut,e=E.eTus,ate=t>=y+.12;kutuk(600,F+40,620,150);daktilo(600,F-110,1,{noE:t>=y-.35,paper:'ŞĞÜIÖ',eGlow:t<y-.35?.5+.5*Math.sin(t*14):0});
    const gul=t>=y+.12?Math.exp(-(t-y-.12)*4)*Math.sin((t-y)*24):0;
    toon(pm,600,F-392,600,{...base,expr:t<y-.35?'neutral':t<y+.12?'surprised':t<e+.3?'surprised':'smug',look:t>e+.2?0:0,lookY:t<y?.8:0,mouth:t>=y-.35&&t<y+.12?1:0,blink:bl(3),bob:gul*16,wag:Math.sin(t*4)},{sh:0});
    if(t>=y-.35&&t<y+.12){const q=(t-y+.35)/.47;harf('E',mx(450,600,S(q)),mx(F-306,F-790,S(q))-Math.sin(q*3.14)*150,mx(50,90,Math.sin(q*3.14))*(q>.85?(1-q)/.15:1),q*7);}
    if(t>=e)harf('E?',860,F-820-40*S((t-e)*3),120*bk((t-e)*4),.15,1);
  }else if(t<PS(10)-.02){ // EV YAZAMIYORUM
    const pr=Math.sin(t*22)>.2;kutuk(620,F+40,560,150);daktilo(620,F-110,.98,{noE:true,paper:'_V',press:pr?'V':'',shake:.4});
    toon(pk,225,F+10,880,{...base,expr:'worried',mouth:talk(PS(9),PE(9)),look:t<P(9,.55)?.6:0,lookY:t<P(9,.55)?.4:-.3,blink:bl(1),sweat:1,armR:t<P(9,.55)?[62+(pr?-12:0),42]:[150,40],armL:t<P(9,.55)?[62,80]:[150,40],bob:Math.sin(t*30)*4});
    if(t>P(9,.55)){const q=bk((t-P(9,.55))*4);g.save();g.setTransform(1,0,0,1,0,0);harf('E',W/2,620,260*q,Math.sin(t*3)*.1,.95,'#ff6a5a');g.save();g.strokeStyle='#ff6a5a';g.lineWidth=30*q;g.lineCap='round';g.beginPath();g.moveTo(W/2-130,750);g.lineTo(W/2-130+260*q,750-260*q);g.stroke();g.restore();g.restore();}
  }else if(t<PS(11)-.1){ // UCU YAN YANA
    const a=wt(10,1),b=wt(10,3),c=wt(10,4),think=t>c;
    toon(lm,810,F+10,850,{...base,expr:'worried',look:-.1,lookY:.5,blink:t>a?1:0,bob:Math.abs(Math.sin(t*7))*12,armL:[80,135],armR:[80,135],tilt:Math.sin(t*7)*3});
    if(t>a)for(let i=0;i<8;i++){const u=(t*1.3+i*.25)%1,s=i%2?1:-1;g.save();g.fillStyle='#9fd4ff';g.strokeStyle=PLUM;g.lineWidth=4;g.globalAlpha=1-u*u;g.beginPath();g.arc(810+s*(70+u*95),F-530+u*u*330-u*80,12,0,6.29);g.fill();g.stroke();g.restore();}
    toon(pk,430,F+10,840,{...base,expr:think?'focused':'worried',mouth:talk(c,PE(10)),look:think?.2:0,lookY:think?-.6:.4,blink:bl(1),armR:think?[48,125]:[12,8],armL:think?[30,-60]:[12,8],tilt:think?5:0});
    const hk=t>b?Math.max(0,Math.sin((t-b)*7))**8:0;toon(pm,150,F+20,600,{...base,expr:hk>.2?'surprised':'worried',look:.3,blink:bl(3),bob:-hk*30});if(hk>.25)harf('hık',170,F-660-hk*40,70,-.12,hk,'#fff');
  }else if(t<E.evOk-.1){ // YUVA
    const w='YUVA',n=E.yuva.filter(q=>t>=q).length,pr=E.yuva.findIndex(q=>t>=q&&t<q+.12);kutuk(620,F+40,560,150);
    const q=g.createRadialGradient(620,F-500,60,620,F-500,520);q.addColorStop(0,'rgba(255,215,130,.4)');q.addColorStop(1,'rgba(255,190,100,0)');g.fillStyle=q;g.fillRect(-100,500,1300,1500);
    daktilo(620,F-110,.98,{noE:true,paper:w.slice(0,n),press:pr>=0?w[pr]:''});
    toon(pk,225,F+10,880,{...base,rim:{color:'#ffd08a',a:.5},expr:n>=4?'grin':'focused',mouth:talk(PS(11),PE(11)),look:.6,lookY:.4,blink:bl(1),armR:[62+(pr>=0?-10:0),42],armL:[16,10]});
    kelime(w,E.yuva,E.evOk-.25,[620,F-600],640,250);
  }else{ // YUVA GELDI, SARILMA, HIK
    const h=E.hik,late=t>=h,hik=late?Math.exp(-(t-h)*6):0,sv=t>PS(12)-.1?ra(t,PS(12),PS(12)+.6):0,la=t>=E.ev2+.25;
    toon(lm,mx(900,800,sv),F+40,640,{...base,expr:la?'surprised':late?'surprised':'laugh',look:late?-.3:-.5,lookY:la?-.7:0,blink:bl(2,h),armL:late?[30,40]:[mx(20,62,sv),mx(10,40,sv)],armR:late?[70,100]:[20,10],tilt:late?0:-5*sv});
    toon(pk,mx(560,640,sv),F+50,630,{...base,expr:t<PS(12)?'grin':la?(t>=PS(13)-.1?'angry':'surprised'):late?'surprised':'smile',mouth:talk(PS(12),PE(13)),look:late?-.8:0,lookY:la&&t<PS(13)-.1?-.7:0,blink:t>PS(12)+.6&&t<h-.4?1:bl(1,h),armR:late?(t>=PS(13)-.1?[34,-120]:[20,40]):[mx(20,58,sv),mx(10,50,sv)],armL:late?(t>=PS(13)-.1?[34,-120]:[20,40]):[mx(20,50,sv),mx(10,40,sv)],tilt:late?0:6*sv});
    toon(pm,330,F+60,470,{...base,expr:late&&t<h+.35?'surprised':t>=PS(13)-.1?'smug':'smile',mouth:hik,look:t>=PS(13)-.1?.6:.2,blink:bl(3,h),bob:-hik*46,wag:Math.sin(t*4)});
    if(late){const u=(t-h)/.5;if(u<1.25){const q=cl(u);harf('E',mx(335,640,q),mx(F-330,640,bk(q)),mx(60,240,S(q)),q*6.28,1-cl((u-1)/.25));}if(t<h+.5)harf('HIK!',400,F-520,110*bk((t-h)*8),-.15,1-cl((t-h-.35)/.15),'#fff');}
    if(t>PS(12)&&t<h)for(let i=0;i<7;i++){const u=((t-PS(12))*.4+i*.143)%1;kalp(720+Math.sin(i*2.4+t)*230,F-520-u*380,26+hs(i)*20,(1-u)*.9*cl((t-PS(12))*2));}
    if(t>DUR-.6){g.setTransform(1,0,0,1,0,0);}
  }
  g.setTransform(1,0,0,1,0,0);
  const v=g.createRadialGradient(540,900,700,540,960,1350);v.addColorStop(0,'rgba(10,4,24,0)');v.addColorStop(1,'rgba(10,4,24,.42)');g.fillStyle=v;g.fillRect(0,0,W,H);
  yazi();
  if(t>DUR-.35){g.fillStyle=`rgba(4,3,10,${cl((t-DUR+.35)/.35)})`;g.fillRect(0,0,W,H);}
}
function kalp(x,y,s,a){g.save();g.globalAlpha=a;g.translate(x,y);g.scale(s/20,s/20);g.fillStyle='#ff6a7a';g.strokeStyle=PLUM;g.lineWidth=4;g.beginPath();g.moveTo(0,16);g.bezierCurveTo(-26,-4,-14,-24,0,-9);g.bezierCurveTo(14,-24,26,-4,0,16);g.fill();g.stroke();g.restore();}
function kabak2d(x,y,r){g.save();g.translate(x,y);g.lineWidth=9;g.strokeStyle=PLUM;g.fillStyle='rgba(28,16,38,.34)';g.beginPath();g.ellipse(10,4,r*1.05,r*.14,0,0,6.29);g.fill();
  for(const k of [-.62,.62,-.34,.34,0]){g.fillStyle=k===0?'#ffa13a':Math.abs(k)<.5?'#f58a22':'#dd6f14';g.beginPath();g.ellipse(k*r,-r*.72,r*(.42-.06*Math.abs(k)),r*.74,0,0,6.29);g.fill();g.stroke();}
  g.fillStyle='#5a8a34';g.beginPath();g.moveTo(-r*.13,-r*1.38);g.quadraticCurveTo(-r*.05,-r*1.75,r*.25,-r*1.85);g.lineTo(r*.34,-r*1.68);g.quadraticCurveTo(r*.13,-r*1.6,r*.13,-r*1.38);g.closePath();g.fill();g.stroke();g.restore();}
function yagmur(t,k){const A='ŞĞÜIÖÇKJHGFDSA';for(let i=0;i<46;i++){const d=hs(i,5)*.9,v=900+hs(i,1)*700,y=-120+(t-d)*v;if(t<d)continue;const x=hs(i,2)*W,s=70+hs(i,3)*110;let Yy=((y)%(H+500));harf(A[i%A.length],x+Math.sin(t*2+i)*12,Yy,s,(hs(i,4)-.5)*1.2+t*(hs(i,6)-.5)*3,.96,['#ffd84a','#aef2cf','#ffb0a0','#fff'][i%4]);}}
await document.fonts.load('bold 40px "DejaVu Sans Mono"');
window.render=async t=>{T0=t;await arka(t);sahne(t);};window.__meta={DUR,E,PT};window.__ready=true;
