import {Toon,PLUM} from '/engine/src/toon.js';
const c=document.getElementById('out'),g=c.getContext('2d'),W=1600,H=2240,{geoNaturalEarth1,geoPath,geoGraticule10,geoInterpolate,land}=window.GEO;
const F=(s,b=700)=>`${b} ${s}px Poppins,"DejaVu Sans",sans-serif`;
const S=[ // ad, boylam, enlem, etiket kaymasi
['Kapadokya',34.8,38.6,0,-30],['İstanbul',29,41,-62,-12],['Kahire',31.2,30,-52,22],['Petra',35.4,30.3,46,8],['Agra',78,27.2,-40,22],['Everest',86.9,28,10,-26],['Çin Seddi',116.5,40.4,-6,-26],['Tokyo',139.7,35.7,52,-8],['Mariana Çukuru',142.2,11.4,74,26],['Sidney',151.2,-33.9,0,36],['Paskalya Adası',-109.4,-27.1,0,36],['Machu Picchu',-72.5,-13.2,86,20],['Chichén Itzá',-88.6,20.7,-80,-4],['New York',-74,40.7,-60,-16],['Marakeş',-8,31.6,-58,14],['Paris',2.35,48.9,-38,-18],['Roma',12.5,41.9,-6,30],['Kapadokya',34.8,38.6,0,0]];
const R=[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17],RC=['#ff5a4a','#ff9a2e','#ffd23a','#7ed957','#2fc7b0','#3aa0ff','#8a7bff','#e06bff','#ff6fae','#ff5a4a'];
const B=[['1','Gün 1–8','Kapadokya, İstanbul','Balon',1],['2','Gün 9–16','Kahire, Petra','Bisiklet, deve',3],['3','Gün 17–23','Agra','Üç tekerlekli taksi',4],['4','Gün 24–31','Everest: 8.849 m','Yürüyerek, yakla',5],['5','Gün 32–39','Çin Seddi, Tokyo','Kaykay, hızlı tren',7],['6','Gün 40–45','Mariana: yaklaşık 10.900 m','Denizaltı',8],['7','Gün 46–54','Sidney, Paskalya Adası','Yelkenli',10],['8','Gün 55–63','Machu Picchu, Chichén Itzá','Eski otobüs, bisiklet',12],['9','Gün 64–71','New York, Marakeş','Araba, yük gemisi',14],['10','Gün 72–80','Paris, Roma, Kapadokya','Kaykay, balon',17]];
const bol=i=>B.findIndex(b=>i<=b[4]);
const bg=g.createLinearGradient(0,0,0,H);bg.addColorStop(0,'#17306b');bg.addColorStop(1,'#2a1a5a');g.fillStyle=bg;g.fillRect(0,0,W,H);
g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';
g.font=F(84,900);g.strokeStyle=PLUM;g.lineWidth=20;g.strokeText('80 GÜNDE DEVRİÂLEM',W/2,86);g.fillStyle='#ffd84a';g.fillText('80 GÜNDE DEVRİÂLEM',W/2,86);
g.font=F(38);g.fillStyle='#fff';g.fillText('Pumpkin, Limon ve Pamuk',W/2,156);
const pr=geoNaturalEarth1().fitExtent([[24,200],[W-24,990]],{type:'Sphere'}),P=geoPath(pr,g);
g.beginPath();P({type:'Sphere'});g.fillStyle='#2f86c9';g.fill();g.lineWidth=8;g.strokeStyle='#fff3d0';g.stroke();
g.beginPath();P(geoGraticule10());g.strokeStyle='rgba(255,255,255,.13)';g.lineWidth=1.5;g.stroke();
g.save();g.shadowColor='rgba(8,20,50,.55)';g.shadowOffsetY=6;g.shadowBlur=6;g.beginPath();P(land);g.fillStyle='#8ecb62';g.fill();g.restore();
const COL=['#9ad36a','#f2c65a','#f09a5a','#7fc6a0','#e6d77a','#c9a0dc'];land.features.forEach((f,i)=>{g.beginPath();P(f);g.fillStyle=f.id==='010'?'#f4f8ff':COL[(i*7+3)%6];g.fill();g.strokeStyle='rgba(60,40,60,.45)';g.lineWidth=1.3;g.stroke();});
for(let i=1;i<R.length;i++){const a=S[R[i-1]],b=S[R[i]],L={type:'LineString',coordinates:[[a[1],a[2]],[b[1],b[2]]]};g.beginPath();P(L);g.lineCap='round';g.strokeStyle='#fff';g.lineWidth=12;g.stroke();g.beginPath();P(L);g.strokeStyle=RC[bol(i)]==='#ffd23a'?'#e0a800':RC[bol(i)];g.lineWidth=7;g.setLineDash([16,11]);g.stroke();g.setLineDash([]);}
const lb=(t,x,y)=>{g.font=F(25,800);g.strokeStyle='#1c1238';g.lineWidth=8;g.strokeText(t,x,y);g.fillStyle='#fff';g.fillText(t,x,y);};
S.slice(0,-1).forEach((s,i)=>{const [x,y]=pr([s[1],s[2]]);g.beginPath();g.arc(x,y,i?10:15,0,7);g.fillStyle=i?RC[bol(i)]:'#fff';g.fill();g.lineWidth=5;g.strokeStyle='#1c1238';g.stroke();});
S.slice(0,-1).forEach((s,i)=>{const [x,y]=pr([s[1],s[2]]);if(i===0)lb(s[0],x+82,y-22);else lb(s[0],x+s[3],y+s[4]);});
B.forEach((b,i)=>{const col=i%2,row=Math.floor(i/2),x=40+col*770,y=1030+row*158,w=750,h=142;g.beginPath();g.roundRect(x,y,w,h,26);g.fillStyle='rgba(255,255,255,.95)';g.fill();
 g.beginPath();g.arc(x+70,y+h/2,46,0,7);g.fillStyle=RC[i];g.fill();g.lineWidth=6;g.strokeStyle='#1c1238';g.stroke();g.font=F(46,900);g.fillStyle='#1c1238';g.fillText(b[0],x+70,y+h/2+3);
 g.textAlign='left';g.font=F(25,700);g.fillStyle='#7a4a9a';g.fillText(b[1],x+138,y+32);g.font=F(36,800);g.fillStyle='#1c1238';g.fillText(b[2],x+138,y+72,w-160);g.font=F(27,500);g.fillStyle='#4a4460';g.fillText(b[3],x+138,y+112,w-160);g.textAlign='center';});
const Z={add(){},userData:{}},pk=new Toon({headW:262,headH:244,longHair:'#e2b13c',hairLen:300,cloth:'#c4552a',pattern:'hstripes',stripe:'#6a2a1c',skirt:'#4f7fb8',boots:'#9a5a2e',blush:'#f2a0a0',collar:false,bodyW:170,drop:120,height:1.05,scarf:'#2f6ab0',scarfY:150},Z),lm=new Toon({headW:276,headH:254,mane:'#e0a03a',ears:true,nose:'#6a3a2a',cloth:'#e2b45a',collar:false,scarf:'#c8323a',scarfY:150,tail:'#d08a2a',tailSide:1,bodyW:230,drop:150,height:1.45},Z),pm=new Toon({headW:250,headH:226,catEars:'#8c8c9a',tabby:'#8c8c9a',whiskers:true,nose:'#e88a9a',cloth:'#8c8c9a',pattern:'hstripes',stripe:'#6c6c7a',tail:'#8c8c9a',tailSide:1,scarf:'#e07a2a',scarfY:40,collar:false,bodyW:200,body:'sit',drop:60,height:.5},Z);
g.fillStyle='#4f8a3a';g.beginPath();g.ellipse(W/2,H+60,1050,150,0,0,7);g.fill();
const T=(t,x,y,h,p)=>{t.draw({lit:-1,shade:'#ddd2ec',rim:{color:'#ffd9a0',a:.35},...p});const k=h/1000;g.drawImage(t.c,x-384*k,y-1160*k,768*k,1184*k);};
T(pm,560,2200,300,{expr:'smug',look:.4});T(lm,980,2200,400,{expr:'worried',look:-.6,armL:[150,30],armR:[20,20]});T(pk,770,2205,390,{expr:'grin',look:0,armL:[150,20],armR:[150,20]});
window.render=async()=>{};window.__meta={DUR:1};window.__ready=true;
