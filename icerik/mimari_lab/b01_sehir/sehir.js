import {T,Parca,klon,sahne,kamera,ortam,ciz,uzat,yum,zip,kar,rs} from './motor.js';
const K={ot:0x9acb68,ot2:0x8fc562,asf:0x5a5f6b,cizgi:0xf6f3ea,kald:0xe9dcc3,bis:0xe2705a,bej:0xf4ead6,beyaz:0xfaf6ee,ahsap:0xb9804e,koyu:0x343844,cam:0x8fc6dc,kiremit:0xd9694a,sari:0xf6b93b,mavi:0x3f8fd0,yesil:0x3f9d6b,gri:0xb9bcc2,krem:0xf0dcb6,pembe:0xf09a86,su:0x4bb8d8,parke:0xd9a871,mor:0x7a6ab8};
const HEP=[]; // {m,T0,d,tip,s}
const A=(m,T0,tip='y',d=.55)=>{HEP.push({m,T0,d,tip,s:m.userData.s||1,y:m.position.y});return m;};
const Z={}; // zaman çizelgesi
let KAM=[],LAMBA=[];
const B=[];// yürüyen/araç güncelleyicileri
export function kur(E){ Object.assign(Z,E);
// ---------- ARAZİ
{const p=new Parca();p.k3(500,9,560,-260.5,-9,-60,K.ot,2);p.k3(500,9,560,260.5,-9,-60,K.ot,2);p.k3(21,9,356,0,-9,-162,K.ot,2);p.k3(21,9,160,0,-9,138,K.ot,2);p.k3(21,1,42,0,-9,37,0x7a6a5a,12);p.ag();}
const kapak=new Parca().k3(20.96,1.1,41.96,0,-1.12,37,K.ot,2).ag();
// uzak çevre: tarlalar, ağaçlık
{const p=new Parca(),r=[0xc9c65a,0xa9c85a,0xdcc67a,0x9fc463,0xbfd070];for(let i=0;i<46;i++){const x=(i%8-3.5)*58+rs()*14,z=-330+Math.floor(i/8)*62+rs()*10;if(Math.abs(x)<105&&z>-120)continue;p.k3(44+rs()*12,.12,44+rs()*12,x,0,z,r[i%5],2);}p.ag();}
// ---------- YERALTI
const bor=(r,x,y,renk,pat,uz=42)=>new Parca().sil(r,r,uz,0,0,0,renk,pat,{rx:Math.PI/2,yat:1,s:26});
const boru=(r,x,y,renk,pat=16)=>{const q=bor(r,0,0,renk,pat);for(let z=-18;z<=18;z+=6)q.sil(r*1.16,r*1.16,.5,0,0,z,renk,0,{rx:Math.PI/2,yat:1,s:26});const m=q.ag(x,y,37);m.rotation.x=0;return m;};
const yk=[ [boru(1.25,-5.2,-6.4,0xb5653a),Z.kanal,.0],[boru(.68,1.2,-4.1,0x2f86d6),Z.su,0] ];
for(let i=0;i<3;i++)yk.push([boru(.34,5.2+i*1.0,-2.7,0xe24b3c),Z.elek,i*.09]);
for(let i=0;i<2;i++)yk.push([boru(.30,-8.8+i*.95,-2.2,0xf2b230),Z.net,i*.09]);
const baca=new Parca().halka(.95,1.35,5.0,0,0,0,0xc3beb4,10).ag(-5.2,-5.4,30);baca.userData.b=1;
yk[0][0].rotation.x=-.022;
// dolgu + yol katmanları
const dolgu=new Parca().k3(20.9,1,41.9,0,0,37,0x8c6a4a,12).ag(0,-8,0);
const KT=[['iri',1.35,41.8,0xa49a8c,11],['ince',1.0,33,0xc9bfae,17],['bitum',.65,25,0x54525c,17],['asfalt',.45,17.5,0x6d727e,3]];
const kat=[];{let y=-3.45;for(const [ad,h,uz,renk,pat] of KT){const p=new Parca().k3(15,h,uz,0,0,16.1+uz/2,renk,pat);if(ad=='asfalt')for(let z=18;z<32;z+=4)p.k3(.22,.03,2,0,h,z,K.cizgi,0);const m=p.ag(0,y,0);m.userData.y=y;kat.push(m);y+=h;}}
// ---------- YOL AĞI
const yol=new Parca();
for(const s of[1,-1]){yol.k3(8,.08,120,0,0,s*72,K.asf,18);yol.k3(120,.08,8,s*72,0,0,K.asf,18);}
for(const s of[1,-1])for(const e of[1,-1]){yol.k3(7,.08,270,s*76,.0,e*0-0,K.asf,18);yol.k3(270,.08,7,0,.0,s*76,K.asf,18);break;}
const yolM=yol.ag(0,.02,0);
const ser=new Parca();for(const s of[1,-1]){for(let i=26;i<130;i+=5){if(Math.abs(i-76)<7)continue;ser.k3(.2,.02,2.4,0,0,s*i,K.cizgi);ser.k3(2.4,.02,.2,s*i,0,0,K.cizgi);}for(let j=-3.5;j<=3.6;j+=1)if(1){ser.k3(.55,.02,3,j,0,s*21.8,K.cizgi);ser.k3(3,.02,.55,s*21.8,0,j,K.cizgi);}}
const serM=ser.ag(0,.12,0);
const YAY=(cx,cz,R_,a,b,n)=>Array.from({length:n+1},(_,i)=>[cx+R_*Math.cos(a+(b-a)*i/n),cz+R_*Math.sin(a+(b-a)*i/n)]);
const DONEL=(xe,ze,R_,f)=>{const h=Math.sqrt((R_+f)**2-(xe+f)**2),p1=Math.atan2(h,xe+f),p2=Math.atan2(ze+f,h),I=Math.PI;return[...YAY(xe+f,h,f,I,I+p1,8),...YAY(0,0,R_,p1,p2,14),...YAY(h,ze+f,f,I+p2,I*1.5,8)];};
const halkaY=(()=>{const Q=DONEL(4.3,4.3,17,7.6),t=[[1,1,1],[-1,1,0],[-1,-1,1],[1,-1,0]].flatMap(([a,b,y])=>{const q=Q.map(e=>[e[0]*a,-e[1]*b]);return y?q.reverse():q;});return new Parca().sekil(t,.1,0,0,0,K.asf,3,{rx:-Math.PI/2}).ag(0,.03,0);})();const KOSE_=[];
const ada=new Parca();ada.halka(5.6,6.9,.28,0,0,0,0xd8b49a,4).halka(0,5.6,.5,0,0,0,K.ot,2).halka(2.2,3.1,.72,0,0,0,K.pembe,14);
for(let i=0;i<14;i++){const a=i/14*6.283;ada.top(.42,Math.cos(a)*2.65,.85,Math.sin(a)*2.65,[0xf25f6b,0xffd34d,0xffffff][i%3],0,{d:1});}
ada.sil(.9,1.2,.9,0,.4,0,K.beyaz,10).sil(.16,.5,6.2,0,1.2,0,0xd8dbe0,0,{s:12}).halka(1.15,1.55,.35,0,5.6,0,K.sari,0).top(.62,0,7.9,0,K.kiremit);
const adaM=ada.ag();
const refuj=new Parca();for(const s of[1,-1]){refuj.sekil([[-.9,0],[.9,0],[0,3.6]],.22,0,.05,s*17.6,K.ot,2,{rx:s>0?Math.PI/2:-Math.PI/2});refuj.sekil([[-.9,0],[.9,0],[0,3.6]],.22,s*17.6,.05,0,K.ot,2,{rx:-Math.PI/2,ry:s>0?-Math.PI/2:Math.PI/2});}
const refM=refuj.ag(0,.12,0);
// şeritler: ağaç bandı, bisiklet, kaldırım
const bant=(a,b,h,renk,pat,r0)=>{const p=new Parca(),w=b-a,o=(a+b)/2;for(const s of[1,-1])for(const t of[1,-1]){p.k3(w,h,73-r0,s*o,0,t*(r0+73)/2,renk,pat);p.k3(73-r0,h,w,t*(r0+73)/2,0,s*o,renk,pat);}return p;};
const serit=bant(4.0,5.7,.26,K.ot,2,23).ag();
const bis=bant(5.7,7.7,.16,K.bis,13,23);for(const s of[1,-1])for(let i=24;i<70;i+=9){for(const e of[1,-1]){bis.k3(.12,.02,1.2,e*6.7,.16,s*i,K.cizgi).k3(1.2,.02,.12,s*i,.16,e*6.7,K.cizgi);}}
const bisM=bis.ag();
const kal=bant(7.7,11,.24,K.kald,4,19);
for(const [sx,sz] of[[1,1],[1,-1],[-1,1],[-1,-1]]){const P=[...DONEL(4,4,16.6,8),[23,4],[23,11],[11,23],[4,23]];KOSE_.push(P.map(p=>[sx*p[0],sz*p[1]]));const Q=P.map(p=>[sx*p[0],-sz*p[1]]);if(sx*sz>0)Q.reverse();kal.sekil(Q,.2,0,0,0,K.kald,4,{rx:-Math.PI/2});}
const kalM=kal.ag();
// ada zeminleri (parseller)
const par=new Parca();for(const s of[1,-1])for(const t of[1,-1])par.k3(60.5,.2,60.5,s*42.75,0,t*42.75,(s>0&&t>0)?K.ot2:(s<0&&t>0)?K.ot:0xe3d5bb,(t>0)?2:4);
const parM=par.ag(0,.02,0);
// ---------- AĞAÇ
const agac=(r1,r2,h=1)=>{const p=new Parca();p.sil(.16,.26,2.3*h,0,0,0,0x7a5236,5,{s:9});p.top(1.55,0,3.5*h,0,r1,14).top(1.12,1.0,2.95*h,.35,r2,14).top(1.05,-.85,3.0*h,-.45,r1,14).top(.95,.15,4.6*h,-.2,r2,14);return p.geo();};
const AG=[agac(0x5aa845,0x6fbb52),agac(0x4a9a52,0x5bad5c,1.12),agac(0x86b83f,0x9cc84e,.95),agac(0xe99a3c,0xf2b04e,.92)];
const servi=(()=>{const p=new Parca();p.sil(.15,.2,1,0,0,0,0x7a5236,5,{s:8});p.top(1,0,3.6,0,0x3f8a4c,14,{sy:3.1});return p.geo();})();
const cali=(()=>{const p=new Parca();p.top(.6,0,.45,0,0x58a24a,14).top(.45,.55,.35,.1,0x6cb457,14);return p.geo();})();
const dik=(x,z,T0,i=0,s=1)=>A(klon(AG[i%4],x,.2,z,rs()*6,s*(.92+rs()*.2)),T0,'pop',.5);
{let n=0;for(let i=23;i<72;i+=7.5)for(const s of[1,-1])for(const e of[1,-1]){dik(e*4.85,s*i,Z.agac+n*.02,n%7==3?2:n%2,.86);dik(s*i,e*4.85,Z.agac+n*.02+.05,(n+1)%2,.86);n++;}}
// ---------- LAMBA DİREĞİ
const dir=(()=>{const p=new Parca();p.sil(.09,.13,5.6,0,0,0,K.koyu,0,{s:8}).k3(1.7,.12,.16,-.75,5.5,0,K.koyu).k3(.7,.1,.3,-1.4,5.4,0,0xfff0c0,15);return p.geo();})();
for(const s of[1,-1])for(const i of[21,37,53]){for(const [x,z,r] of[[5.0,s*i,0],[-5.0,s*(i+7),Math.PI],[s*i,5.0,-Math.PI/2],[s*(i+7),-5.0,Math.PI/2]])A(klon(dir,x,.2,z,r),Z.kald+.15+i*.006,'y',.4);}
LAMBA=[[0,9,0,1.6],[3,5,21,1],[-3,5,28,1],[-3,5,-28,1],[3,5,-37,1],[21,5,3,1],[28,5,-3,1],[-28,5,-3,1],[-37,5,3,1],[-28,3,-12,1.3],[28,3,-9,1.4],[32,3,32,1.1],[-32,3,24,1],[-10,3,-30,.8]];
// ---------- KAHRAMAN APARTMAN
const AP=new T.Group();AP.position.set(-29,.22,-25);sahne.add(AP);
const duvar=(p,x0,z0,x1,z1,h,renk,ac=[],pat=0,kl=.26)=>{const yx=Math.abs(x1-x0)>Math.abs(z1-z0),L=yx?x1-x0:z1-z0;const kutu=(a,b,y,hh,r,pt=0,t=kl)=>{const o=(a+b)/2,w=b-a;if(w<.01)return;yx?p.k3(w,hh,t,x0+o,y,z0,r,pt):p.k3(t,hh,w,x0,y,z0+o,r,pt);};let s=0;
 for(const [a,b,tip] of ac){kutu(s,a,0,h,renk,pat);const al=tip=='p'?.9:0,us=2.45;if(al)kutu(a,b,0,al,renk,pat);if(h>us+.05)kutu(a,b,us,h-us,renk,pat);if(tip!='b'){kutu(a,b,al,Math.min(h,us)-al,K.cam,6,.1);kutu(a,b,al,.09,K.koyu,0,kl+.06);kutu((a+b)/2-.05,(a+b)/2+.05,al,Math.min(h,us)-al,K.koyu,0,.15);}s=b;}kutu(s,L,0,h,renk,pat);};
const KH=3.1,YK=6,katG=[];
const esya=(p,s)=>{ // s=±1 daire aynası
 const k=(w,h,d,x,y,z,r,pt=0)=>p.k3(w,h,d,s*x,y+.22,z,r,pt);
 p.k3(12,.02,6.4,s*6,.22,3.7,K.parke,5);p.k3(6,.02,7.4,s*9,.22,-3.2,0xe4bd8c,5);p.k3(3,.02,3.4,s*4.5,.22,-5.2,0xd8ecf0,9);p.k3(3,.02,4,s*4.5,.22,-1.5,0xf0e6d2,9);
 // salon
 k(4.6,.04,3.2,4.3,.02,3.9,s>0?0xe8795f:0x5b9bc8,13);k(3.4,.45,1.1,4.3,0,5.4,s>0?0x3f7f8f:0xd9694a);k(3.4,.95,.35,4.3,0,5.95,s>0?0x3f7f8f:0xd9694a);k(.35,.7,1.1,2.5,0,5.4,s>0?0x35707f:0xc25a3d);k(.35,.7,1.1,6.1,0,5.4,s>0?0x35707f:0xc25a3d);k(1.5,.4,.8,4.3,0,3.7,0x8a5a3a,5);k(2.4,.5,.45,4.3,0,1.0,0xf4ead6);k(1.9,1.1,.1,4.3,.55,.95,0x20242e);
 k(1.7,.75,1.1,1.3,0,2.5,0xa8703f,5);for(const [a,b] of[[.75,1.6],[1.85,1.6],[.75,3.4],[1.85,3.4]])k(.45,.9,.45,a,0,b,0xf6b93b);
 // çocuk odası
 k(1.1,.55,2.2,11.1,0,5.3,0xfaf6ee);k(1.1,.2,1.5,11.1,.5,5.6,0x7ac1a0,13);k(.9,.18,.5,11.1,.55,4.5,0xffffff);k(1.5,.75,.6,9.3,0,6.3,0xe9c08d,5);k(1.8,.03,1.8,9.7,.02,3.2,0xf6d365,13);
 // yatak odası
 k(2.2,.5,2.4,9.2,0,-5.2,0xfaf6ee);k(2.2,.22,1.5,9.2,.45,-4.75,s>0?0x5b7fb8:0xb86a8a,13);k(.85,.2,.5,8.65,.5,-6.1,0xffffff);k(.85,.2,.5,9.75,.5,-6.1,0xffffff);k(2.6,1.3,.15,9.2,0,-6.5,0xa8703f,5);k(.7,2.2,2.4,11.4,0,-1.6,0xd8b083,5);
 // banyo + mutfak
 k(.85,.6,2.0,5.4,0,-5.6,0xffffff);k(.6,.12,1.7,5.4,.5,-5.6,0x9ad7ea,8);k(.5,.45,.7,3.6,0,-6.2,0xffffff);k(.8,.85,.5,3.7,0,-3.95,0xffffff);
 k(2.5,.9,.65,4.5,0,-3.05,0x4f9a86);k(2.5,.08,.7,4.5,.9,-3.05,0xf7efe0);k(.65,.9,1.6,5.6,0,-1.9,0x4f9a86);k(.7,1.9,.7,5.6,0,-.7,0xe4e8ec);
};
const VU=[0xd9694a,0x3f9d6b,0xf6b93b,0x3f8fd0];
for(let i=0;i<YK;i++){const p=new Parca(),h=i?KH-.02:3.7;
 p.k3(24.5,.22,14.5,0,0,0,i?0xe9e2d4:0xcfc7b8,10);
 if(i){const D=K.beyaz,v=0xe0805f;
  duvar(p,-12,7,12,7,h,D,[[1,3.4,'p'],[5,10.2,'k'],[13.8,19,'k'],[20.6,23,'p']]);
  duvar(p,-12,-7,12,-7,h,D,[[2,4.2,'p'],[7,7.8,'p'],[10,11.4,'p'],[16.2,17,'p'],[19.8,22,'p']]);
  duvar(p,-12,-7,-12,7,h,v,[[2,4,'p'],[9,11.4,'p']],1);duvar(p,12,-7,12,7,h,v,[[2,4,'p'],[9,11.4,'p']],1);
  for(const s of[1,-1]){const ic=0xf3e8d6,t=.16;const dz=(a,b,c,d,o)=>s>0?duvar(p,a,b,c,d,2.75,ic,o,0,t):duvar(p,-c,b,-a,d,2.75,ic,o.map(q=>a==c?q:[c-a-q[1],c-a-q[0],q[2]]).reverse(),0,t);
   dz(6,-7,6,.5,[[5.9,6.9,'b']]);dz(3,-3.45,6,-3.45,[[.2,1.1,'b']]);dz(3,.5,12,.5,[[.4,2.2,'b'],[4.1,5.1,'b']]);dz(8,.5,8,7,[[.5,1.5,'b']]);esya(p,s);}
  duvar(p,0,.5,0,7,2.75,0xe9dcc6,[],0,.22);
  // balkon
  for(const s of[1,-1]){p.k3(6.6,.2,1.9,s*4.4,0,8.0,0xe9e2d4,10);p.k3(6.6,.85,.07,s*4.4,.3,8.9,0xa9d8e4,6);p.k3(6.7,.08,.12,s*4.4,1.15,8.9,K.koyu);for(const e of[1.12,7.68]){p.k3(.07,.85,1.8,s*e,.3,8.0,0xa9d8e4,6);p.k3(.12,.08,1.9,s*e,1.15,8.0,K.koyu);}p.k3(1.1,.5,.45,s*(i%2?6.8:2.2),.2,8.5,0xb5653a).top(.42,s*(i%2?6.8:2.2),.95,8.5,0x5aa845,14,{d:1});if((i+s)%2)p.k3(.9,.75,.9,s*4.6,.2,8.1,VU[i%4]);}
 }else{ // dükkânlar
  duvar(p,-12,7,12,7,3.7,0xe9e2d4,[[.5,5.4,'k'],[6.2,10.4,'k'],[11,13,'k'],[13.6,17.8,'k'],[18.6,23.5,'k']],10,.35);duvar(p,-12,-7,12,-7,3.7,0xd9cdb8,[[3,5,'p'],[11,13,'k'],[19,21,'p']],1);duvar(p,-12,-7,-12,7,3.7,0xd9cdb8,[[8,13,'k']],1);duvar(p,12,-7,12,7,3.7,0xd9cdb8,[[2,6,'k'],[8,13,'k']],1);
  for(const x of[-6,-1.4,1.4,6])duvar(p,x,-7,x,7,3.4,0xf0e6d4,[],0,.2);
  [[-9,5.4],[-3.7,4.4],[3.7,4.4],[9,5.4]].forEach(([x,w],n)=>{p.k3(w-.2,.03,13.4,x,.22,0,[0xe4bd8c,0xd8ecf0,0xe9dcc6,0xd9a871][n],n%2?9:5);for(let k=0;k<3;k++){p.k3(w-1.6,1.5,.6,x,.22,-5+k*2.9,VU[(n+k)%4]).k3(w-1.6,.1,.7,x,1.72,-5+k*2.9,0xffffff);}p.k3(1.8,1,.7,x,.22,4.4,0xa8703f,5);
   for(let k=0;k<8;k++)p.k3((w)/8,.1,1.9,x-w/2+(k+.5)*w/8,2.75,8.0,k%2?0xffffff:VU[n],0,{rx:.34});p.k3(w-.5,.62,.16,x,3.05,7.25,VU[n]).k3(w-1.6,.2,.05,x,3.26,7.36,0xfff3cf,15);});
  p.k3(2.5,.03,13.4,0,.22,0,0xf4f0e6,9);
 }
 // çekirdek
 const yh=i?2.75:3.4;duvar(p,-3,-7,-3,-1.2,yh,0xc9ced6,[],10,.22);duvar(p,3,-7,3,-1.2,yh,0xc9ced6,[],10,.22);duvar(p,.35,-7,.35,-1.2,yh,0xc9ced6,[],10,.2);duvar(p,.35,-1.2,3,-1.2,yh,0xc9ced6,[[.7,2,'b']],10,.2);
 for(let k=0;k<9;k++){p.k3(1.45,.16,.5,-2.1,.2+k*.165,-1.6-k*.5,K.sari).k3(1.45,.16,.5,-.55,1.7+k*.12,-5.7+k*.5,K.sari);}p.k3(3,.16,1,-1.3,1.62,-6.35,K.sari);
 p.k3(2,2.2,2.2,1.68,.25,-5.2,0x59616f).k3(.9,1.9,.06,1.25,.3,-4.06,0xd4dae2).k3(.9,1.9,.06,2.15,.3,-4.06,0xc2c9d3);
 if(i){p.k3(5.8,.02,1.6,0,.22,-.35,0xe4dccb,9);}
 const m=p.ag(0,0,0,AP);katG.push(m);}
const cat=new Parca();cat.k3(24.6,.3,14.6,0,0,0,0xd8d2c6,10);for(const s of[1,-1]){cat.k3(24.6,.8,.3,0,.3,s*7.15,K.beyaz).k3(.3,.8,14.6,s*12.15,.3,0,K.beyaz);}cat.k3(6.4,2.6,5.6,0,.3,-3.9,0xe0805f,1).k3(6.8,.25,6,0,2.9,-3.9,0xe9e2d4).k3(1.1,2,.1,-1.6,.3,-1.08,K.koyu);cat.k3(1.6,1.1,1.2,9.8,.3,-4.6,0xdfe3e8).sil(.45,.45,.1,9.8,1.4,-4.6,K.koyu,0).k3(1.6,1.1,1.2,-9.8,.3,-4.6,0xdfe3e8).sil(.45,.45,.1,-9.8,1.4,-4.6,K.koyu,0);
const catM=cat.ag(0,0,0,AP);
const panel=[];for(let r=0;r<2;r++)for(let i=0;i<5;i++){const x=(i-2)*4.4,z=1.7+r*3.3;if(0)continue;const p=new Parca();p.k3(4.0,.12,2.0,0,.75,0,0x1f3f7a,7,{rx:.42}).k3(.1,.95,.1,-1.6,0,-.7,K.gri).k3(.1,.95,.1,1.6,0,-.7,K.gri).k3(.1,.35,.1,-1.6,0,.7,K.gri).k3(.1,.35,.1,1.6,0,.7,K.gri);const m=p.ag(x,.3,z,catM);m.userData.i=r*5+i;panel.push(m);}
// yağmur deposu (kesitli)
const depo=new Parca();depo.halka(1.75,1.95,.35,0,0,0,K.koyu).halka(1.75,1.95,.25,0,4.2,0,K.koyu);for(let i=0;i<6;i++){const a=i/6*6.283;depo.k3(.14,4,.14,Math.cos(a)*1.85,.3,Math.sin(a)*1.85,K.koyu);}depo.sil(.14,.14,17.4,-3.0,4.3,0,0x59616f,0,{s:10}).k3(3.1,.28,.28,-1.5,4.3,0,0x59616f);const depoM=depo.ag(-13.2,.2,-27);
const suM=new Parca().sil(1.72,1.72,1,0,0,0,K.su,8,{s:30}).ag(-13.2,.35,-27);
// ---------- DİĞER BİNALAR
const blok=(x,z,w,d,n,renk,o={})=>{const p=new Parca(),z0=o.zem??4,H=z0+n*3.2,pt=o.pt||20;p.k3(w+.5,.25,d+.5,0,0,0,0xcfc7b8,10);p.k3(w,z0-.25,d,0,.25,0,o.zr||0x8fc6dc,o.dolu?10:6);for(const a of[-1,1])for(const b of[-1,1])p.k3(.9,z0-.25,.9,a*(w/2-.4),.25,b*(d/2-.4),0xf0e8da);
 const g=new T.BoxGeometry(w,n*3.2,d);g.translate(0,n*1.6,0);{const M=new T.Matrix4();const yer=p.p.length/3;p.ekle(g,M,renk,pt);for(let i=yer;i<p.p.length/3;i++)p.p[i*3+1]+=0;}
 const m=new T.Group();
 // gövdeyi z0'a kaldır: ayrı parça (doku y=0'dan başlasın)
 const gv=new Parca();{const M=new T.Matrix4();gv.ekle(g,M,renk,pt);}p.p.length-=72;p.n.length-=72;p.c.length-=72;p.i.length-=48;p.x.length-=36;p.k-=24;
 for(let i=0;i<=n;i++)if(pt==20||i%4==0)gv.k3(w+.36,.24,d+.36,0,i*3.2-.12,0,o.bnt||0xf7f1e6);
 if(o.bal)for(let i=0;i<n;i++)for(let k=0;k<o.bal;k++){const bx=(k-(o.bal-1)/2)*6;gv.k3(4.2,.18,1.5,bx,i*3.2+.1,d/2+.75,0xe9e2d4).k3(4.2,.85,.08,bx,i*3.2+.28,d/2+1.48,o.br||0xa9d8e4,o.br?5:6).k3(.08,.85,1.4,bx-2.06,i*3.2+.28,d/2+.75,o.br||0xa9d8e4,o.br?5:6).k3(.08,.85,1.4,bx+2.06,i*3.2+.28,d/2+.75,o.br||0xa9d8e4,o.br?5:6);}
 const ty=n*3.2;for(const s of[1,-1])gv.k3(w+.3,.8,.3,0,ty,s*d/2,0xf7f1e6).k3(.3,.8,d+.3,s*w/2,ty,0,0xf7f1e6);
 if(o.cati=='bahce'){gv.k3(w-1,.25,d-1,0,ty,0,K.ot,2);for(let i=0;i<5;i++)gv.top(.9+rs()*.5,(rs()-.5)*(w-4),ty+1,(rs()-.5)*(d-4),i%2?0x5aa845:0x7dbb4a,14);gv.k3(3,.4,1.2,1,ty+.25,1,0xb9804e,5);}
 else{gv.k3(w-.6,.12,d-.6,0,ty,0,0xd8d2c6,10).k3(4.5,2.5,4,-w/4,ty,-d/5,renk).k3(4.8,.2,4.3,-w/4,ty+2.5,-d/5,0xf7f1e6).k3(1.6,1.1,1.2,w/4,ty,-d/4,0xdfe3e8).sil(1.0,1.0,1.7,w/4,ty,d/6,0x59616f,0);if(o.gun)for(let r=0;r<2;r++)gv.k3(w*.72,.12,1.9,0,ty+.75,d*.12+r*2.7,0x1f3f7a,7,{rx:.42});}
 if(o.ten)for(let k=0;k<Math.floor(w/1.0);k++)p.k3(1.0,.1,1.6,-w/2+.5+k,3.0,d/2+.75,k%2?0xffffff:o.ten,0,{rx:.32});
 sahne.add(m);m.position.set(x,.22,z);p.ag(0,0,0,m);gv.ag(0,z0,0,m);return m;};
const D=Z.diger,ds=(m,i)=>A(m,D+i*.055,'y',.75);
ds(blok(-29,-50,24,14,6,0x7fb8a8,{bal:3,gun:1}),2);ds(blok(-58,-24,16,16,5,0xf0c274,{bal:2,br:0xb9804e,ten:0x3f8fd0,cati:'bahce'}),1);ds(blok(-58,-52,18,18,11,0xe08a6a,{bal:2}),3);
ds(blok(31,-50,20,16,13,0x6fa3c4,{pt:21,bnt:0xdfe8ee}),4);ds(blok(58,-24,16,18,6,0xe9836e,{bal:2,ten:0x3f9d6b,gun:1}),2);ds(blok(58,-53,18,16,8,0xf3e3c3,{bal:2,br:0x7a6ab8}),5);
// market
{const p=new Parca();p.k3(27,.25,15,0,0,0,0xcfc7b8,10);duvar(p,-13,7,13,7,4.6,0xfaf6ee,[[1,8,'k'],[9.5,16.5,'k'],[18,25,'k']],0,.4);p.k3(26,4.6,.4,0,0,-7,0xfaf6ee,0).k3(.4,4.6,14,-13,0,0,0x3f9d6b,1).k3(.4,4.6,14,13,0,0,0x3f9d6b,1);p.k3(27,.5,15,0,4.6,0,0x3f9d6b).k3(26,.2,14,0,5.1,0,K.ot,2);for(let i=0;i<3;i++)p.k3(5,.12,2.4,-8+i*8,5.9,-1,0x1f3f7a,7,{rx:.42}).k3(.1,.8,.1,-8+i*8,5.2,-1.6,K.gri);p.k3(9,1.7,.4,0,5.0,7.5,0xf6b93b).k3(8.2,1.0,.1,0,5.35,7.74,0xfff6da,15);for(let k=0;k<22;k++)p.k3(1.15,.1,2.2,-12.1+k*1.15,3.3,8.2,k%2?0xffffff:0x3f9d6b,0,{rx:.3});for(let i=0;i<6;i++){p.k3(1.6,.7,1,-10+i*4,.25,9.2,0xb9804e,5);for(let j=0;j<4;j++)p.top(.24,-10.5+i*4+j*.35,1.05,9.2,[0xe24b3c,0xf6b93b,0x7dbb4a][i%3],0,{d:1});}
 ds(p.ag(29,.22,-24),0);}
// okul
{const p=new Parca(),r=0xf6c667;p.k3(35,.25,15,0,0,-6,0xcfc7b8,10).k3(12,.25,16,11.4,0,8,0xcfc7b8,10);const g1=new T.BoxGeometry(34,6.4,13);g1.translate(0,3.2,0);const m1=new T.Matrix4().makeTranslation(0,.25,-6);
 const q=new Parca().ekle(g1,new T.Matrix4(),r,20);const g2=new T.BoxGeometry(11,6.4,14);g2.translate(0,3.2,0);const q2=new Parca().ekle(g2,new T.Matrix4(),0xe9836e,20);
 p.k3(35,.5,14,0,6.6,-6,0xfaf6ee).k3(34,.15,13,0,7.05,-6,0xd8d2c6,10).k3(12,.5,15,11.4,6.6,8,0xfaf6ee).k3(11,.15,14,11.4,7.05,8,K.ot,2);for(let i=0;i<3;i++)p.k3(9,.12,2,-10+i*10,7.9,-6,0x1f3f7a,7,{rx:.42});
 p.k3(5,3.6,1.6,-4,.25,1.2,0xfaf6ee).k3(3.4,2.7,.1,-4,.25,2.05,K.cam,6).k3(5.4,.3,2.2,-4,3.8,1.3,0x3f8fd0);p.sil(.08,.1,8,-13,0,6,0xd4dae2,0,{s:8}).k3(2.2,1.4,.06,-11.9,6.4,6,0xe24b3c);
 // saha
 p.k3(18,.08,12,-7,.02,16,0xd9694a,13).k3(16,.03,10,-7,.1,16,0x4f9a86,13);p.k3(16,.02,.15,-7,.14,11,K.cizgi).k3(16,.02,.15,-7,.14,21,K.cizgi).k3(.15,.02,10,-15,.14,16,K.cizgi).k3(.15,.02,10,1,.14,16,K.cizgi).k3(.15,.02,10,-7,.14,16,K.cizgi).halka(1.5,1.65,.02,-7,.14,16,K.cizgi);for(const s of[1,-1])p.sil(.1,.12,3.2,-7+s*8.3,0,16,K.koyu,0,{s:8}).k3(.12,1.1,1.7,-7+s*7.9,2.5,16,0xffffff);
 const G=new T.Group();G.position.set(-36,.22,32);sahne.add(G);p.ag(0,0,0,G);q.ag(0,.25,-6,G);q2.ag(11.4,.25,8,G);ds(G,1);}
// park
{const p=new Parca();const y=[[-24,-22],[-20,-24],[24,20],[22,24]];p.k3(3,.06,66,0,0,0,0xf0e2c4,13,{ry:.72}).k3(3,.06,60,0,.01,0,0xf0e2c4,13,{ry:-.80}).halka(0,8.2,.08,0,0,0,0xf0e2c4,4);
 const ge=[];for(let i=0;i<40;i++){const a=i/40*6.283;const r=8+1.6*Math.sin(a*2+1)+1.0*Math.sin(a*3);ge.push([Math.cos(a)*r*1.25,Math.sin(a)*r*.85]);}
 p.sekil(ge.map(([a,b])=>[a*1.12,b*1.14]),.22,12,0,14,0xd8cbb0,17,{rx:-Math.PI/2});p.sekil(ge,.26,12,0,14,K.su,8,{rx:-Math.PI/2});
 p.halka(3.2,3.7,.7,0,0,0,0xe9e2d4,10).halka(0,3.2,.5,0,0,0,K.su,8).sil(.5,.8,1.8,0,0,0,0xe9e2d4,10).halka(0,1.3,.2,0,1.7,0,0xe9e2d4).sil(.12,.3,1.5,0,1.9,0,0xbfeaf5,8,{s:10});
 p.halka(0,6.2,.1,-15,0,13,0xf6b93b,13).halka(0,3.4,.03,-15,.1,13,0xe9836e,13);p.k3(.25,3,.25,-17,0,11,0xe24b3c).k3(.25,3,.25,-13,0,11,0xe24b3c).k3(4.4,.25,.25,-15,3,11,0xe24b3c).k3(.8,.1,.4,-16,.8,11.2,K.koyu).k3(.8,.1,.4,-14,.8,11.2,K.koyu).k3(.05,2.2,.05,-16,.8,11,K.koyu).k3(.05,2.2,.05,-14,.8,11,K.koyu);p.k3(1.1,.12,4.4,-15,1.15,15.2,0x3f8fd0,0,{rx:.5}).k3(1.3,2.3,1.2,-15,0,13,0x3f9d6b);
 p.sil(0,3.4,1.5,15,2.7,-13,0xd9694a,0,{s:8}).halka(0,3.1,.2,15,0,-13,0xb9804e,5);for(let i=0;i<8;i++){const a=i/8*6.283;p.sil(.09,.09,2.7,15+Math.cos(a)*2.7,0,-13+Math.sin(a)*2.7,K.beyaz,0,{s:8});}
 for(let i=0;i<8;i++){const a=i/8*6.283+.2;p.k3(1.6,.42,.5,Math.cos(a)*6.4,.08,Math.sin(a)*6.4,0xb9804e,5,{ry:-a+Math.PI/2});}
 A(p.ag(42,.24,42),Z.park,'y',.5);let n=0;for(const [x,z] of[[-26,-26],[-25,-14],[-26,2],[-24,23],[-6,-22],[4,-26],[9,-14],[24,-25],[26,-4],[-9,24],[0,27],[27,5],[25,26],[-12,-8],[-20,-4],[12,1],[-6,14],[24,16],[22,-14],[-15,-20]])dik(42+x,42+z,Z.park+.12+n++*.03,n%6==4?3:n%3,1.18);
 for(let i=0;i<14;i++)A(klon(cali,42+(rs()-.5)*50,.24,42+(rs()-.5)*50,rs()*6,1.2),Z.park+.3,'pop',.4);}
// bahçe / avlu ağaçları
{let n=0;for(const [x,z] of[[-44,-16],[-45,-37],[-14,-38],[-44,-60],[-14,-57],[-68,-38],[45,-38],[14.5,-37],[45,-60],[16,-62],[68,-38],[-60,48],[-66,30],[-66,16],[-17,52],[-15,17],[-62,64],[-44,60],[-30,62],[-13,64]])dik(x,z,D+.3+n++*.03,n%5==2?3:n%3,1.15);for(const [x,z] of[[-43,-39],[-42.5,-14],[43.5,-14],[15,-14],[-19,17]])A(klon(servi,x,.2,z,0,1.05),D+.4,'pop',.5);}
// plaza: masa, şemsiye, saksı (apartman önü)
{const p=new Parca();for(const [x,r] of[[-38,0xe24b3c],[-33,0xf6b93b],[-25,0x3f8fd0],[-20.5,0x3f9d6b]]){p.sil(.06,.06,2.5,x,0,-14.2,K.beyaz,0,{s:8}).sil(.05,1.65,.7,x,2.3,-14.2,r,0,{s:8}).sil(.55,.55,.08,x,.75,-14.2,K.beyaz).sil(.06,.06,.75,x,0,-14.2,K.koyu,0,{s:8});for(const s of[1,-1])p.k3(.5,.5,.5,x+s*1.05,0,-14.2,0xb9804e,5);}for(const x of[-41,-29.8,-28.2,-17.5]){p.k3(1.1,.7,1.1,x,0,-12.6,0xc9beaa,10).top(.75,x,1.2,-12.6,0x5aa845,14,{d:2});}A(p.ag(0,.22,0),Z.ap+.9,'pop',.5);}
// otobüs durağı
{const p=new Parca();p.k3(5.2,.14,1.7,0,2.7,0,0x3f8fd0).k3(5,2.3,.08,0,.3,.7,0xa9d8e4,6).k3(.12,2.7,.12,-2.4,0,.7,K.koyu).k3(.12,2.7,.12,2.4,0,.7,K.koyu).k3(3.4,.12,.5,0,.65,.3,0xb9804e,5).k3(.12,.65,.4,-1.4,0,.3,K.koyu).k3(.12,.65,.4,1.4,0,.3,K.koyu).sil(.06,.06,3.4,3.6,0,-.2,K.koyu,0,{s:8}).sil(.55,.55,.1,3.6,3.7,-.2,K.mavi,0,{rx:Math.PI/2});A(p.ag(31,.24,9.9),D+.2,'pop',.5);}
// dış mahalle
{const R=[0xf0c274,0xe9836e,0x8fc0b0,0xf3e3c3,0xe0a070,0x9ab8d0,0xd9a0a0];let n=0;for(let gx=-3;gx<=3;gx++)for(let gz=-3;gz<=2;gz++){if(Math.abs(gx)<=1&&gz>=-1&&gz<=1)continue;const X=gx*62,Zz=gz*62+(gz<0?-6:8);for(const [a,b] of[[-14,-13],[14,-13],[-14,15],[14,15]]){if(rs()<.12)continue;const nn=2+Math.floor(rs()*6);const g=new T.BoxGeometry(17+rs()*5,1,14+rs()*4);const p=new Parca(),w=g.parameters.width,d=g.parameters.depth,h=nn*3.2;const gg=new T.BoxGeometry(w,h,d);gg.translate(0,h/2,0);const r=R[n%7];p.ekle(gg,new T.Matrix4(),r,20).k3(w+.4,.7,d+.4,0,h,0,0xf7f1e6).k3(w-.6,.1,d-.6,0,h+.7,0,0xd8d2c6,10).k3(4,2.2,3.5,-w/5,h+.7,-2,r);if(n%3==0)p.k3(w*.7,.12,2,0,h+1.5,3,0x1f3f7a,7,{rx:.42});const m=p.ag(X+a,.05,Zz+b);A(m,D+.35+Math.hypot(X,Zz)*.0028,'y',.8);n++;if(n%2)dik(X+a*.05,Zz+b*1.0,D+.6+rs()*.4,n%3,1.3);}}
 const p=new Parca();for(const s of[-138,138])p.k3(8,.08,420,s,0,-60,K.asf,3).k3(420,.08,8,0,0,s>0?145:-138,K.asf,3);A(p.ag(0,.03,0),D,'pop',.2);}
// boş arazi kazıkları
const kazik=new Parca();for(const x of[-11,11])for(const z of[15.5,58.5])kazik.k3(.35,2.4,.35,x,0,z,0xd9964a,5).k3(1.4,.8,.06,x+.8,1.6,z,0xe24b3c);for(const x of[-11,11])kazik.k3(.09,.09,43,x,1.3,37,0xffffff);for(const z of[15.5,58.5])kazik.k3(22,.09,.09,0,1.3,z,0xffffff);const kazM=kazik.ag();
// ---------- ARAÇLAR
const araba=(renk,tip=0)=>{const p=new Parca(),L=tip==2?9.5:tip?5.2:4.3,g=tip==2?2.5:1.85;const pr=tip==2?[[-L/2,.45],[L/2,.45],[L/2,2.6],[L/2-.35,3.05],[-L/2,3.05]]:tip?[[-L/2,.4],[L/2,.4],[L/2,1.1],[L/2-.5,1.35],[L/2-1.3,2.2],[-L/2,2.25]]:[[-L/2,.38],[L/2,.38],[L/2,.85],[L/2-.9,1.02],[L/2-1.6,1.52],[-L/2+.85,1.52],[-L/2+.15,1.02],[-L/2,.95]];
 p.sekil(pr,g,-g/2,0,0,renk,0,{ry:Math.PI/2});p.sekil; // gövde: x genişlik, z boy (ön -z)
 const c=0x35506a;if(tip==2){p.k3(g+.04,1.1,L-1.4,0,1.5,.3,c,6).k3(g-.3,1.4,.06,0,1.3,-L/2-.02,c,6).k3(g+.05,.25,L-.1,0,.75,0,0xffffff);}else if(tip){p.k3(g+.03,.62,1.1,0,1.35,-L/2+1.75,c,6);}else{p.k3(g+.03,.36,2.0,0,1.05,.05,c,6).k3(g-.35,.42,.05,0,1.05,-L/2+1.22,c,6,{rx:-.95});}
 for(const s of[1,-1])for(const z of[-L/2+.85,L/2-.85])p.sil(.38,.38,.28,s*(g/2-.06),.38,z,0x20242e,0,{rz:Math.PI/2,yat:1,s:14}).sil(.18,.18,.3,s*(g/2-.05),.38,z,0xd4dae2,0,{rz:Math.PI/2,yat:1,s:10});
 for(const s of[1,-1])p.k3(.38,.2,.06,s*(g/2-.35),.7,-L/2-.02,0xfff3c0,15).k3(.38,.18,.06,s*(g/2-.35),.75,L/2+.02,0xe23a2e,15);return p.geo();};
const AR=[araba(0xe24b3c),araba(0xf6b93b),araba(0x3f8fd0),araba(0xfaf6ee),araba(0x3f9d6b),araba(0xf6f3ea,1),araba(0xe9836e,2),araba(0x7a6ab8)];
const yolE=(()=>{const P=[[2,130],[2,90],[2,45],[2,27]];for(let z=20;z>=-20;z-=2)P.push([2+9*Math.cos(Math.PI*z/40)**2,z]);P.push([2,-27],[2,-45],[2,-90],[2,-130]);const c=new T.CatmullRomCurve3(P.map(p=>new T.Vector3(p[0],0,p[1])),false,'centripetal');c.arcLengthDivisions=600;return c;})();
const ARC=[];window.ARABALAR=ARC;window.ADALAR=KOSE_;const Lg=yolE.getLength(),v1=new T.Vector3(),v2=new T.Vector3();let na=0;
for(let r=0;r<4;r++)for(let k=0;k<7;k++){if((r*3+k*5)%4==1)continue;const m=klon(AR[(na*5+r)%8],0,-50,0);ARC.push(m);const of=k*Lg/7;na++;B.push(t=>{const b=Z.arac;const s=((t-60)*7.6+of+Lg*40)%Lg;yolE.getPointAt(s/Lg,v1);yolE.getPointAt(Math.min(1,(s+.6)/Lg),v2);const a=r*Math.PI/2,c=Math.cos(a),q=Math.sin(a);const x=v1.x*c+v1.z*q,z=-v1.x*q+v1.z*c,x2=v2.x*c+v2.z*q,z2=-v2.x*q+v2.z*c;m.position.set(x,.13,z);m.rotation.y=Math.atan2(-(x2-x),-(z2-z));const kk=t<Z.bitis?1:zip((t-b-(of/Lg)*.5)/.4);m.visible=kk>.01;m.scale.setScalar(Math.max(.01,kk));});}
// park etmiş araçlar yok; bisikletli + yayalar
const insan=(g,p2,ten=0xe9b48c,sac=0x3a2a22)=>{const p=new Parca();p.k3(.2,.75,.24,-.13,0,0,p2).k3(.2,.75,.24,.13,0,0,p2).k3(.56,.68,.32,0,.72,0,g).k3(.14,.6,.18,-.36,.76,0,g).k3(.14,.6,.18,.36,.76,0,g).top(.23,0,1.62,0,ten,0).k3(.44,.2,.42,0,1.68,.04,sac);return p.geo();};
const IN=[insan(0xe24b3c,0x35506a),insan(0xf6b93b,0x343844,0xc98a62),insan(0x3f9d6b,0x7a5236),insan(0xfaf6ee,0x3f6fa0),insan(0x7a6ab8,0x343844,0xf0c4a0,0xb5653a),insan(0x3f8fd0,0xe9dcc3)];
const tek=(()=>{const p=new Parca();for(const z of[-.6,.6])p.halka(.3,.36,.06,0,0,0,0x20242e);const q=new Parca();for(const z of[-.62,.62])q.sil(.36,.36,.05,0,.36,z,0x20242e,0,{rz:Math.PI/2,yat:1,s:18}).sil(.29,.29,.06,0,.36,z,0xcfd6de,0,{rz:Math.PI/2,yat:1,s:18});q.k3(.07,.07,1.1,0,.75,0,0xe24b3c).k3(.07,.5,.07,0,.4,.2,0xe24b3c).k3(.6,.07,.07,0,1.05,-.5,K.koyu).k3(.2,.6,.3,0,.75,.15,0x35506a).k3(.5,.65,.3,0,1.2,.1,0xf6b93b).top(.22,0,2.05,0,0xe9b48c).top(.26,0,2.12,.03,0x3f8fd0,0,{sy:.8});return q.geo();})();
let ni=0;const yuru=(x0,z0,x1,z1,h,T0,g,f=0)=>{const m=klon(g,x0,0,z0);const L=Math.hypot(x1-x0,z1-z0),i=ni++;B.push(t=>{let s=((t*h+f*L)%(2*L)+2*L)%(2*L),d=1;if(s>L){s=2*L-s;d=-1;}const u=s/L;m.position.set(kar(x0,x1,u),.24+(h<2.5?Math.abs(Math.sin(t*h*3.6+i))*.09:0),kar(z0,z1,u));m.rotation.y=Math.atan2(-(x1-x0)*d,-(z1-z0)*d);m.rotation.z=h<2.5?Math.sin(t*h*3.6+i)*.06:0;const k=t<Z.bitis?1:zip((t-T0-(i%7)*.05)/.4);m.visible=k>.01;m.scale.setScalar(Math.max(.01,k*1.12));});};
for(let i=0;i<22;i++){const s=i%2?1:-1,e=i%4<2?1:-1,o=8.6+(i%3)*.8;const T0=Z.kald+.4;i%8<4?yuru(e*o,s*20,e*o,s*66,1.25+(i%5)*.12,T0,IN[i%6],i*.23):yuru(s*20,e*o,s*66,e*o,1.25+(i%5)*.12,T0,IN[i%6],i*.31);}
for(let i=0;i<6;i++){const e=i%2?1:-1;i<3?yuru(e*6.7,20,e*6.7,68,4.6,Z.bisk+.5,tek,i*.37):yuru(20,e*6.7,68,e*6.7,4.4,Z.bisk+.5,tek,i*.41);}
yuru(-6.7,-20,-6.7,-66,4.5,Z.bisk+.5,tek,.3);yuru(-20,-6.7,-66,-6.7,4.5,Z.bisk+.5,tek,.7);
for(let i=0;i<9;i++)yuru(42+(rs()-.5)*40,42+(rs()-.5)*40,42+(rs()-.5)*44,42+(rs()-.5)*44,.9,Z.park+.6,IN[(i*2+1)%6],rs());
for(let i=0;i<5;i++)yuru(-38+i*4.6,-12.9,-36+i*4.4,-11.8,.35,Z.ap+1.2,IN[(i+2)%6],rs());
// yürüme halkası
const hal=new Parca().halka(.985,1,.35,0,0,0,K.sari,15).ag(0,.5,0);
const nok=[];for(let k=0;k<4;k++)for(const d of[-.52,.52]){const a=k*Math.PI/2+d;nok.push(new Parca().sil(.95,.95,.16,0,0,0,K.sari,15).halka(.95,1.25,.2,0,0,0,0x20242e).ag(Math.cos(a)*13,.2,Math.sin(a)*13));}
const ok=[];for(const x of[-35.5,-22.5]){const p=new Parca();p.k3(.75,.2,6.5,0,0,1.2,K.sari,15).sekil([[-1.3,0],[1.3,0],[0,2.3]],.2,0,0,-2.0,K.sari,15,{rx:-Math.PI/2});const m=p.ag(x,14.5,-12);m.rotation.x=.42;ok.push(m);}
// ---------- KAMERA: [zaman, hedefx,y,z, uzaklık, açı°, yükseklik°]
KAM=Z.kam;
// ---------- KARE
const G=(T0,d=.5)=>t=>yum((t-T0)/d);
window.kare=(t)=>{
 const once=t<Z.bitis, cok=uzat((t-Z.bitis)/.8); // önce bitmiş şehir → çöker → boş arazi
 const v=(T0,d=.55,gec=0)=>once?1:(t<Z.bitis+1.4&&t<T0)?1-yum((t-Z.bitis-gec)/.55):zip((t-T0)/d);
 for(const h of HEP){const r=Math.min(.45,Math.hypot(h.m.position.x,h.m.position.z)*.003);const k=v(h.T0,h.d,r);h.m.visible=k>.005;if(!h.m.visible)continue;if(h.tip=='y')h.m.scale.set(h.s,h.s*Math.max(.005,k),h.s);else h.m.scale.setScalar(h.s*Math.max(.005,k));}
 const bos=!once&&t<Z.kaz+.2;kazM.visible=!once&&t>Z.bitis+.7&&t<Z.sur+.4;
 {const k=zip((t-Z.bitis-.7)/.5);kazM.scale.y=Math.max(.01,k*(1-yum((t-Z.sur)/.4)));}
 // kapak
 const ka=yum((t-Z.kaz)/1.0);kapak.visible=!(ka>=1)||once;kapak.position.set(ka*0,ka*30,-ka*18);kapak.rotation.x=-ka*.9;if(ka>.98&&!once)kapak.visible=false;if(once||t>Z.ag+.5){kapak.visible=true;kapak.position.set(0,0,0);kapak.rotation.x=0;}
 for(const [m,T0,g] of yk){const k=yum((t-T0-g)/.55);m.visible=k>.01&&t<Z.ag+1;m.position.z=37+(1-k)*70;}
 {const k=zip((t-Z.kanal-.35)/.5);baca.visible=k>.01&&t<Z.ag;baca.scale.set(1,Math.max(.01,k),1);}
 {const k=yum((t-Z.dolgu)/.9);dolgu.visible=k>.005;dolgu.scale.y=Math.max(.01,k*4.5);}
 kat.forEach((m,i)=>{const T0=Z.katT[i],k=yum((t-T0)/.5);let ac=yum((t-Z.ac)/.7)*(1-yum((t-Z.kapa)/.6));m.visible=k>.01&&t<Z.ag+1.3;m.position.y=m.userData.y+(1-k)*26+ac*(i+0)*4.4;});
 {const k=once?1:yum((t-Z.ag)/1.4)*1;const kk=t<Z.bitis+1.2&&!once?1-yum((t-Z.bitis-.35)/.5):k;yolM.visible=serM.visible=kk>.01;ortam.yolR.value=kk>=.999?999:kk*kk*170;serM.visible=kk>.96;}
 const gor=(m,T0,d=.55,eks='y')=>{const k=v(T0,d,.2);m.visible=k>.005;const s=Math.max(.005,k);eks=='y'?m.scale.set(1,s,1):m.scale.setScalar(s);};
 gor(halkaY,Z.gobek,.5,'a');gor(adaM,Z.gobek+.3,.6,'a');gor(refM,Z.gobek+.5,.4);gor(serit,Z.agac-.15,.4);gor(bisM,Z.bisk,.4);gor(kalM,Z.kald,.4);gor(parM,Z.kald+.25,.4);
 // apartman
 const kapali=t<Z.acil,aA=yum((t-Z.acil)/.9),aK=yum((t-Z.s7)/.8),aS=yum((t-Z.s8)/.8);const ARA=5.6;
 let y=0;katG.forEach((m,i)=>{const k=v(Z.ap+i*.11,.4);m.visible=k>.01;const h=i?KH:3.72;const acik=aA*(1-aK);const uc=(i>3?1:0)*aK*(1-aS);m.position.y=y+acik*i*ARA+(1-Math.min(1,k))*8+uc*(46+(i-4)*6);m.scale.setScalar(1);if(uc>.97)m.visible=false;if(k<1&&!once)m.scale.set(1,Math.max(.01,Math.min(1,k)),1);y+=h;});
 {const k=v(Z.ap+YK*.11,.4);catM.visible=k>.01;const uc=aK*(1-aS);catM.position.y=y+aA*(1-aK)*YK*ARA+(1-Math.min(1,k))*10+uc*64;if(uc>.97)catM.visible=false;}
 for(const m of panel){const k=once?1:t<Z.bitis+1?1:zip((t-Z.panel-m.userData.i*.06)/.4);m.visible=k>.01;m.scale.setScalar(Math.max(.01,k));}
 {const k=v(Z.depo,.5);depoM.visible=k>.01;depoM.scale.set(1,Math.max(.01,k),1);const d=once?.7:yum((t-Z.depo-.5)/2.2)*.85;suM.visible=depoM.visible&&d>.02;suM.scale.y=Math.max(.01,d*3.8);}
 {const k=yum((t-Z.cember)/1.6),s=1-yum((t-Z.cember-2.6)/.5);hal.visible=k>.01&&s>.01;hal.scale.set(8+k*62,s,8+k*62);}
 nok.forEach((m,i)=>{const k=zip((t-Z.nok-i*.07)/.35)*(1-yum((t-Z.agac+.3)/.4));m.visible=!once&&k>.01;m.scale.setScalar(Math.max(.01,k*(1+.12*Math.sin(t*7+i))));});
 ok.forEach((m,i)=>{const k=zip((t-Z.gunok-i*.12)/.4)*(1-yum((t-Z.s8)/.3));m.visible=!once&&k>.01;m.scale.setScalar(Math.max(.01,k));const b=(t*1.1)%1;m.position.set(m.position.x,15.2-b*1.0,-11-b*2.2);});
 for(const f of B)f(t);
 // gece
 const ge=yum((t-Z.gece)/1.9);ortam.gece.value=ge;ortam.t.value=t;ortam.sis.value.setRGB(kar(.80,.10,ge),kar(.90,.13,ge),kar(.95,.27,ge));
 for(let i=0;i<LAMBA.length;i++){const l=LAMBA[i];ortam.lamba.value[i].set(l[0],l[1],l[2],l[3]);}
 const ga=.62-.25*yum((t-2)/60);ortam.gunes.value.set(.62,.95,.55+.1*ga).normalize();
 // kamera
 let i=0;while(i<KAM.length-2&&t>=KAM[i+1][0])i++;const a=KAM[i],b=KAM[i+1]||a;const u=uzat((t-a[0])/Math.max(.001,b[0]-a[0])),e=b[7]=='l'?u:yum(u);const c=[1,2,3,4,5,6].map(j=>j==4?Math.exp(kar(Math.log(a[4]),Math.log(b[4]),e)):kar(a[j],b[j],e));
 const az=c[4]*Math.PI/180,el=c[5]*Math.PI/180,hd=new T.Vector3(c[0],c[1],c[2]);kamera.position.set(c[0]+Math.sin(az)*Math.cos(el)*c[3],c[1]+Math.sin(el)*c[3],c[2]+Math.cos(az)*Math.cos(el)*c[3]);kamera.near=Math.max(8,c[3]*.22);kamera.far=c[3]*3+420;kamera.updateProjectionMatrix();window.PSnf(kamera.near,kamera.far);kamera.lookAt(hd);
 const cv=ciz(hd,uzat(c[3]*.62,34,175));const M=new T.Matrix4().multiplyMatrices(kamera.projectionMatrix,kamera.matrixWorldInverse).elements;
 return {j:window.GOR===0?'':cv.toDataURL('image/jpeg',.95).slice(23),M:[...M]};};
window.HAZIR=1;}
window.kur=kur;window.YUKLU=1;
