import {W,H,cl,lp,io,eo,bk,rng,cv,noise,T,poly} from './ortak.js';
import {INK,koyu,acik,mix,sek,cz,kafa,adam,at,ETHEM,ESKIYA,ASKER,SUBAY,KOYLU} from './yumurta.js';
import {acilis} from './acilis.js';
import {alev} from './ortak.js';import {KISI,boya,biyik,sakal,fes,uzunsac} from './portre.js';
const PI=Math.PI,M9='M9',M7='M7',EL='Caveat',PF='"Playfair Display"',DK='"Special Elite"',KR='#c8281e',SA='#ffc93c';
const Q=4/3;const ON={};const once=(k,f,w=W,h=H)=>{if(!ON[k]){const c=cv(w*Q,h*Q),g=c.getContext('2d');g.scale(Q,Q);f(g,w,h);ON[k]=c}return ON[k]};
const px=(w,h,f)=>{const c=cv(w,h),g=c.getContext('2d'),I=g.createImageData(w,h);for(let i=0;i<w*h;i++)I.data.set(f(i%w,i/w|0,i),i*4);g.putImageData(I,0,0);return c};
const n1=noise(1080,1920,120,3),n2=noise(1080,1920,5,8,3);
const KAGIT=px(1080,1920,(x,y,i)=>{const v=(n1[i]-.5)*26+(n2[i]-.5)*22,e=Math.min(x,1080-x,y,1920-y),k=cl(1-e/260)*26;return[244+v-k*.7,233+v-k,209+v-k*1.3,255]});
const GREN=[0,1,2].map(k=>{const r=rng(k+50);return px(270,480,()=>{const v=r()*255;return[v,v,v,255]})});
const NG=noise(135,240,26,91,4);const mc=cv(135,240),mg=mc.getContext('2d'),mI=mg.createImageData(135,240);
const gr=(g,x0,y0,x1,y1,...S)=>{const q=g.createLinearGradient(x0,y0,x1,y1);S.forEach(([a,c])=>q.addColorStop(a,c));return q};
const rg=(g,x,y,r,...S)=>{const q=g.createRadialGradient(x,y,0,x,y,r);S.forEach(([a,c])=>q.addColorStop(a,c));return q};
const full=(g,c)=>{g.fillStyle=c;g.fillRect(-300,-300,W+600,H+600)};
let T0,D,ALT,KEL;
const nrm=w=>w.toLocaleLowerCase('tr').replace(/[^a-zçğıöşü0-9]/g,'');
const an=(i,k,y=.5,n=0)=>{const a=T0[i],b=T0[i+1]??1e9;let c=0;for(const w of KEL)if(w.b>=a-.05&&w.b<b&&nrm(w.k).startsWith(k)){if(c++==n)return w.b-a}return D[i]*y};
// etiket: koyu kutu
function etiket(g,t,a,b,y=300,c=SA){const k=bk(0,.4,t);if(t<0)return;g.save();g.globalAlpha*=cl(t*7);g.translate(540,y);g.scale(lp(.7,1,k),lp(.7,1,k));g.font=`100px ${M9}`;const m=Math.min(960,g.measureText(a).width+90);g.fillStyle='rgba(20,12,18,.88)';g.beginPath();g.roundRect(-m/2,-74,m,148,26);g.fill();T(g,a,0,4,100,M9,c,{max:870});g.restore();if(b)T(g,b,540,y+126,56,M9,'#fff',{a:cl(t*5-1),st:14,sc:'#1a1016',max:940})}
function damga(g,t,x,y,s,r,b=230,c=KR){if(t<0)return;const k=lp(2.4,1,eo(0,.17,t));g.save();g.translate(x,y);g.rotate(r);g.scale(k,k);g.globalAlpha=cl(t*12)*.95;g.font=`${b}px ${M9}`;const m=g.measureText(s).width;g.lineWidth=16;g.strokeStyle=c;g.beginPath();g.roundRect(-m/2-46,-b*.62,m+92,b*1.2,14);g.fillStyle='rgba(250,240,220,.16)';g.fill();g.stroke();T(g,s,0,6,b,M9,c);g.restore()}
const toz=(g,x,y,t,n,c,s=1)=>{for(let i=0;i<n;i++){const p=(t*.9+i/n)%1,X=x-p*230*s+Math.sin(i*7)*24,Y=y-p*60*Math.abs(s)+Math.cos(i*5)*12;g.fillStyle=c.replace('A',(.42*(1-p)).toFixed(3));g.beginPath();g.arc(X,Y,(12+p*52)*Math.abs(s),0,7);g.fill()}};
const tepe=(g,y,a,seed,c,x0=-200,x1=1500)=>{const r=rng(seed),p=[r()*6,r()*6,r()*6];g.fillStyle=c;g.beginPath();g.moveTo(x0,H+100);for(let x=x0;x<=x1;x+=8)g.lineTo(x,y+Math.sin(x*.0042+p[0])*a+Math.sin(x*.011+p[1])*a*.42+Math.sin(x*.031+p[2])*a*.12);g.lineTo(x1,H+100);g.fill()};
const kg=g=>g.drawImage(KAGIT,0,0);const KL='#33291f';
const esk=(g,P,w=5,c=KL,s=1,k=1)=>{for(let q=0;q<2;q++){const r=rng(s*31+q);g.strokeStyle=c;g.lineWidth=q?w*.45:w;g.lineCap=g.lineJoin='round';g.beginPath();const n=Math.max(2,Math.ceil(P.length*k));P.slice(0,n).forEach(([x,y],i)=>{const X=x+(r()-.5)*5,Y=y+(r()-.5)*5;i?g.lineTo(X,Y):g.moveTo(X,Y)});g.stroke()}};
const daire=(g,x,y,a,b,k,c=KR,w=11)=>{if(k<=0)return;g.strokeStyle=c;g.lineWidth=w;g.lineCap='round';g.beginPath();for(let i=0;i<=60*k;i++){const q=-1.9+i/60*6.9,R=1+i/60*.07;const X=x+Math.cos(q)*a*R,Y=y+Math.sin(q)*b*R;i?g.lineTo(X,Y):g.moveTo(X,Y)}g.stroke()};
