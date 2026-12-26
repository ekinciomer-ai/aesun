import {W,H,cl,lp,io,eo,bk,rng,cv,T} from './ortak.js';
import {INK,sek,cz} from './yumurta.js';import {KISI} from './portre.js';
const PI=Math.PI,M9='M9',Q=4/3;
const rg=(g,x,y,r,...S)=>{const q=g.createRadialGradient(x,y,0,x,y,r);S.forEach(([a,c])=>q.addColorStop(a,c));return q};
// yerleşim 2-3-3-2
const FW=292,FH=246,YR=[500,810,1120,1430],XR=[[355,725],[190,540,890],[190,540,890],[355,725]];
export const YER=[];XR.forEach((r,j)=>r.forEach(x=>YER.push([x,YR[j]])));
const SIRA=[0,4,2,1,3,7,5,6,8,9]; // duvardaki sıra (KISI indeksi)
const once={};const onb=(k,w,h,f)=>{if(!once[k]){const c=cv(w*Q,h*Q),g=c.getContext('2d');g.scale(Q,Q);f(g);once[k]=c}return once[k]};
const DUVAR=()=>onb('d',W,H,g=>{const q=g.createLinearGradient(0,0,0,H);q.addColorStop(0,'#5a1f26');q.addColorStop(.5,'#7a2c30');q.addColorStop(1,'#43161c');g.fillStyle=q;g.fillRect(0,0,W,H);
 // damask desen
 for(let j=-1;j<14;j++)for(let i=-1;i<8;i++){g.save();g.translate(i*160+(j%2?80:0),j*150);g.strokeStyle='rgba(255,196,150,.085)';g.fillStyle='rgba(255,196,150,.055)';g.lineWidth=5;g.beginPath();g.moveTo(0,-66);g.bezierCurveTo(46,-30,46,24,0,62);g.bezierCurveTo(-46,24,-46,-30,0,-66);g.stroke();g.beginPath();g.moveTo(0,-34);g.bezierCurveTo(22,-12,22,12,0,32);g.bezierCurveTo(-22,12,-22,-12,0,-34);g.fill();for(const s of[-1,1]){g.beginPath();g.arc(s*46,40,13,0,7);g.stroke()}g.restore()}
 // lambri
 g.fillStyle='#3a1d16';g.fillRect(0,1810,W,120);g.fillStyle='#6a3a26';g.fillRect(0,1796,W,16);g.fillStyle='#b8823a';g.fillRect(0,1790,W,6)});
const CERCEVE=()=>onb('c',FW+60,FH+60,g=>{g.translate(30+FW/2,30+FH/2);g.shadowColor='rgba(0,0,0,.6)';g.shadowBlur=18*Q;g.shadowOffsetY=9*Q;g.fillStyle='#8a5a1c';g.fillRect(-FW/2-16,-FH/2-16,FW+32,FH+32);g.shadowColor='transparent';
 const w=FW/2+16,h=FH/2+16;for(const[a,b,c]of[[0,16,'#f2cf78'],[4,12,'#c48a2c'],[9,6,'#f7e09a'],[13,3,'#6a4212']]){g.fillStyle=c;g.beginPath();g.rect(-w+a,-h+a,2*(w-a),2*(h-a));g.rect(-w+a+Math.max(2,b/3),-h+a+Math.max(2,b/3),2*(w-a-Math.max(2,b/3)),2*(h-a-Math.max(2,b/3)));g.fill('evenodd')}
 g.globalCompositeOperation='destination-out';g.fillRect(-FW/2,-FH/2,FW,FH);g.globalCompositeOperation='source-over';for(const x of[-1,1])for(const y of[-1,1])sek(g,p=>{for(let i=0;i<16;i++){const r=i%2?9:18,a=i*PI/8;p.lineTo(x*(w-7)+Math.cos(a)*r,y*(h-7)+Math.sin(a)*r)}p.closePath()},'#f2cf78',{w:2.6});});
const ISIN=(g,yari,s)=>{g.fillStyle=s?rg(g,0,-10,230,[0,'#5f7fae'],[.6,'#2b4270'],[1,'#141d38']):rg(g,0,-10,230,[0,'#ffeeb4'],[.55,'#f0b04a'],[1,'#b0601c']);g.fillRect(-FW/2,-FH/2,FW,FH)};
function resim(g,i,t,m){// m: -1 hain (mavi) .. 1 kahraman (altın), 0 bölünmüş
 const K=KISI[SIRA[i]],[x,y]=YER[i];g.save();g.translate(x,y);g.save();g.beginPath();g.rect(-FW/2,-FH/2,FW,FH);g.clip();const b=lp(0,FW/2,-m);// ayrım çizgisi konumu
 const X=m*FW/2;ISIN(g,0,1);g.save();g.beginPath();g.rect(-FW/2,-FH/2,FW/2+X,FH);g.clip();ISIN(g,0,0);for(let k=0;k<14;k++){g.fillStyle='rgba(255,250,215,.22)';g.beginPath();const a=k*PI/7+t*.12;g.moveTo(0,-6);g.lineTo(Math.cos(a)*300,-6+Math.sin(a)*300);g.lineTo(Math.cos(a+.2)*300,-6+Math.sin(a+.2)*300);g.fill()}g.restore();
 g.translate(0,10+Math.sin(t*1.5+i)*1.2);g.scale(1.03,1.03);K[2](g,{goz:((t+i*.83)%2.9)>2.8?.1:1,bak:Math.sin(t*.8+i*1.7)*.22,golge:'#c9b6a8'});g.restore();
 g.save();g.beginPath();g.rect(-FW/2+Math.max(0,FW/2+X),-FH/2,FW/2-X,FH);g.clip();g.globalCompositeOperation='multiply';g.fillStyle='#a9bbe6';g.fillRect(-FW/2,-FH/2,FW,FH);g.restore();if(Math.abs(m)<.98){g.fillStyle='rgba(255,255,255,.9)';g.fillRect(X-1.5,-FH/2,3,FH)}
 g.drawImage(CERCEVE(),-FW/2-30,-FH/2-30,FW+60,FH+60);
 // pirinç levha
 g.font=`30px ${M9}`;const w=Math.min(FW-6,g.measureText(K[1]).width+34);sek(g,p=>p.roundRect(-w/2,FH/2-19,w,42,6),'#f0cf7a',{w:3,ic:g=>{const q=g.createLinearGradient(0,FH/2-19,0,FH/2+23);q.addColorStop(0,'#fff0bc');q.addColorStop(1,'#c8932f');g.fillStyle=q;g.fillRect(-w/2,FH/2-19,w,42)}});T(g,K[1],0,FH/2+3,30,M9,'#3a1d10',{max:FW-34});g.restore()}
// a: kelime zamanları {kah,hain,on,dosya}, S süre
export function acilis(g,t,A,S,yuz){
 const m=lp(0,1,io(A.kah-.25,A.kah+.2,t))+lp(0,-2,io(A.hain-.25,A.hain+.2,t))+lp(0,1,io(A.on-.35,A.on+.1,t));
 const z=io(A.dosya,S-.12,t),Zs=lp(1,4.61/1.03,z*z*(3-2*z)*.999+.001),[ex,ey]=YER[0],hx=ex,hy=ey+10;const cx=lp(540,hx,Math.min(1,z*1.15)),cy=lp(960,hy,Math.min(1,z*1.15)),kx=lp(1.0,1.03,io(0,A.dosya,t));
 g.save();g.translate(540,lp(960,1070,z));g.scale(Zs*kx/lp(1,kx,z),Zs*kx/lp(1,kx,z));g.translate(-cx,-cy);g.drawImage(DUVAR(),0,0,W,H);
 for(let i=0;i<10;i++)resim(g,i,t,Math.max(-1,Math.min(1,m)));
 // müze spotu: dosya anında diğerleri kararır
 const k=io(A.dosya-.15,A.dosya+.35,t);if(k>0){g.save();g.beginPath();g.rect(-400,-400,W+800,H+800);g.rect(ex-FW/2-16,ey-FH/2-16,FW+32,FH+32);g.clip('evenodd');g.fillStyle=`rgba(12,4,10,${.72*k})`;g.fillRect(-400,-400,W+800,H+800);g.restore()}g.restore();
 const h=1-io(A.dosya-.1,A.dosya+.25,t);if(h>0){g.save();g.globalAlpha=h;T(g,'KAHRAMAN MI?',540,150,118,M9,'#ffc93c',{max:940,st:24,sc:'#2a0c10'});T(g,'HAİN Mİ?',540,276,118,M9,'#ff5a48',{max:940,st:24,sc:'#1a0610'});g.restore()}
 const f=io(S-.3,S,t);if(f>0){g.save();g.globalAlpha=f;yuz(g,0,1.06);T(g,'KAHRAMAN MI?',540,190,128,M9,'#ffc93c',{max:960,st:26,sc:'#3a1a0a'});T(g,'HAİN Mİ?',540,335,150,M9,'#ff5a48',{st:26,sc:'#1a0a14',max:960});g.restore()}
}
