// Kâğıt kukla çizim kütüphanesi (karakterler.html'den). g: global 2D bağlam, R: global titreme rastgelesi.
let g, R;
const shade=(h,k)=>{const n=parseInt(h.slice(1),16);let r=n>>16,gg=n>>8&255,b=n&255;const f=v=>Math.max(0,Math.min(255,Math.round(v*k)));return`rgb(${f(r)},${f(gg)},${f(b)})`};
function rng(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}

// ---- kâğıt zemin
function kraft(){
  g.fillStyle='#cfae84'; g.fillRect(0,0,cv.width,cv.height);
  const r=rng(3);
  for(let i=0;i<26000;i++){g.fillStyle=`rgba(${r()<.5?'90,60,30':'255,240,215'},${r()*.07})`;g.fillRect(r()*cv.width,r()*cv.height,1+r()*2,1+r()*2)}
  g.lineWidth=.8; for(let i=0;i<900;i++){const x=r()*cv.width,y=r()*cv.height,a=r()*6.28,l=6+r()*18;g.strokeStyle=`rgba(110,75,40,${.05+r()*.08})`;g.beginPath();g.moveTo(x,y);g.quadraticCurveTo(x+Math.cos(a)*l*.5+r()*4,y+Math.sin(a)*l*.5,x+Math.cos(a)*l,y+Math.sin(a)*l);g.stroke()}
  const vg=g.createRadialGradient(cv.width/2,cv.height/2,200,cv.width/2,cv.height/2,cv.width);vg.addColorStop(0,'rgba(0,0,0,0)');vg.addColorStop(1,'rgba(70,40,15,.35)');g.fillStyle=vg;g.fillRect(0,0,cv.width,cv.height);
}
// ---- şekil → hafif titrek kenarlı poligon (makasla kesilmiş)
function ell(cx,cy,rx,ry,n=40,a0=0,a1=6.2832){const p=[];for(let i=0;i<=n;i++){const a=a0+(a1-a0)*i/n;p.push([cx+Math.cos(a)*rx,cy+Math.sin(a)*ry])}return p}
function cut(pts,j=1.4){return pts.map(([x,y])=>[x+(R()-.5)*j*2,y+(R()-.5)*j*2])}
function path(pts){g.beginPath();pts.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y));g.closePath()}
// Tek kâğıt parçası: gölge + düz renk + lif dokusu + açık kesik kenar
function piece(pts,col,o={}){
  const P=cut(pts,o.j??1.3);
  g.save();g.shadowColor='rgba(55,30,10,.42)';g.shadowBlur=o.sb??9;g.shadowOffsetX=o.sx??4;g.shadowOffsetY=o.sy??6;path(P);g.fillStyle=col;g.fill();g.restore();
  g.save();path(P);g.clip();
  let minx=1e9,miny=1e9,maxx=-1e9,maxy=-1e9;P.forEach(([x,y])=>{minx=Math.min(minx,x);maxx=Math.max(maxx,x);miny=Math.min(miny,y);maxy=Math.max(maxy,y)});
  const gr=g.createLinearGradient(minx,miny,maxx,maxy);gr.addColorStop(0,'rgba(255,250,235,.16)');gr.addColorStop(1,'rgba(40,20,5,.14)');g.fillStyle=gr;g.fillRect(minx,miny,maxx-minx,maxy-miny);
  const r=rng(Math.round(minx*7+miny*13));
  for(let i=0;i<(maxx-minx)*(maxy-miny)/(window.__TEXDIV||60);i++){g.fillStyle=`rgba(${r()<.5?'0,0,0':'255,255,255'},${r()*.06})`;g.fillRect(minx+r()*(maxx-minx),miny+r()*(maxy-miny),1.5,1.5)}
  g.restore();
  g.save();path(P);g.strokeStyle=o.edge||'rgba(255,248,230,.55)';g.lineWidth=1.6;g.stroke();g.restore();
}
function brad(x,y){g.save();g.shadowColor='rgba(40,20,0,.5)';g.shadowBlur=3;g.shadowOffsetY=1.5;g.fillStyle='#b8902e';g.beginPath();g.arc(x,y,4.6,0,6.29);g.fill();g.restore();g.fillStyle='#f0d27a';g.beginPath();g.arc(x-1.3,y-1.3,1.8,0,6.29);g.fill()}
// kol/bacak: iki parça, eklemde pirinç çivi (kâğıt kuklanın imzası)
function limb(x,y,a1,a2,l1,l2,w,col,hand){
  const D=Math.PI/180,x1=x+Math.sin(a1*D)*l1,y1=y+Math.cos(a1*D)*l1,x2=x1+Math.sin((a1+a2)*D)*l2,y2=y1+Math.cos((a1+a2)*D)*l2;
  const seg=(ax,ay,bx,by,ww)=>{const dx=bx-ax,dy=by-ay,L=Math.hypot(dx,dy),nx=-dy/L*ww/2,ny=dx/L*ww/2;
    piece([[ax+nx,ay+ny],...ell(bx,by,ww/2,ww/2,10,Math.atan2(ny,nx),Math.atan2(ny,nx)-Math.PI).slice(0),[ax-nx,ay-ny],...ell(ax,ay,ww/2,ww/2,10,Math.atan2(-ny,-nx),Math.atan2(-ny,-nx)-Math.PI)],col,{sb:6,sx:3,sy:4,j:.8})};
  seg(x,y,x1,y1,w);seg(x1,y1,x2,y2,w*.9);
  if(hand)piece(ell(x2,y2+3,w*.55,w*.6,16),hand,{sb:5,sx:2,sy:3,j:.6});
  brad(x,y);brad(x1,y1);return[x2,y2];
}
// ---- yüz
function face(cx,cy,r,ex,o={}){
  const ink='#3a2618';g.fillStyle=ink;g.strokeStyle=ink;g.lineCap='round';
  const ey=cy-r*.05,dx=r*.36;
  for(const s of[-1,1]){
    if(ex==='dua'){g.lineWidth=3;g.beginPath();g.arc(cx+s*dx,ey,r*.11,Math.PI*.15,Math.PI*.85);g.stroke()}
    else{g.beginPath();g.ellipse(cx+s*dx,ey,r*.085,r*.11,0,0,6.29);g.fill();g.fillStyle='#fff6e0';g.beginPath();g.arc(cx+s*dx-r*.03,ey-r*.04,r*.03,0,6.29);g.fill();g.fillStyle=ink}
    g.lineWidth=3.2;g.beginPath();
    if(ex==='huzun'){g.moveTo(cx+s*dx*.55,ey-r*.36);g.lineTo(cx+s*dx*1.35,ey-r*.24)}
    else{g.moveTo(cx+s*dx*.6,ey-r*.27);g.quadraticCurveTo(cx+s*dx,ey-r*.33,cx+s*dx*1.35,ey-r*.27)}
    g.stroke();
    g.fillStyle='rgba(214,110,90,.35)';g.beginPath();g.ellipse(cx+s*r*.55,cy+r*.2,r*.13,r*.08,0,0,6.29);g.fill();g.fillStyle=ink;
  }
  if(o.noMouth)return;
  g.lineWidth=3.2;g.beginPath();const my=cy+r*.36;
  if(ex==='huzun'){g.arc(cx,my+r*.12,r*.16,Math.PI*1.2,Math.PI*1.8)}
  else if(ex==='konus'){g.fillStyle='#5a2a22';g.ellipse(cx,my,r*.1,r*.08,0,0,6.29);g.fill();return}
  else if(ex==='dua'){g.moveTo(cx-r*.1,my);g.lineTo(cx+r*.1,my)}
  else{g.arc(cx,my-r*.1,r*.15,Math.PI*.25,Math.PI*.75)}
  g.stroke();
}
// ---- karakterler (ayak y=0, merkez x=0)
const SKIN=['#f2d3b1','#e3b48a','#d7a578','#c98f63'];
const C={
  imam:{skin:SKIN[0],cloth:'#2f6a58',h:1,draw(ex){robe(this.cloth,'#e9dfc4',1);arms(this,ex,'#2f6a58');head(this,ex,()=>{beard('#f3eee6',70,1.15)},()=>sarik())}},
  ogul:{skin:SKIN[1],cloth:'#3e5878',h:.98,draw(ex){legs('#2b2b33');coat(this.cloth);arms(this,ex,this.cloth);head(this,ex,()=>{mustache('#3a2818')},()=>cap('#33333b'))}},
  anne:{skin:SKIN[0],cloth:'#5c4f78',h:.93,draw(ex){robe(this.cloth,null,.95);arms(this,ex,this.cloth);head(this,ex,null,()=>scarf('#8a76aa','#efe6f6'),true)}},
  komsu:{skin:SKIN[2],cloth:'#8e5c3c',h:.9,draw(ex){robe(this.cloth,null,.92);apron();arms(this,ex,this.cloth);head(this,ex,()=>{glasses()},()=>scarf('#55755f',null),true)}},
  torun:{skin:SKIN[1],cloth:'#d0683c',h:.7,draw(ex){legs('#3a4a6a',.7);coat(this.cloth,.72);arms(this,ex,this.cloth,.72);head(this,ex,null,()=>hair('#4a2e1c'))}},
  gassal:{skin:SKIN[3],cloth:'#ece6d8',h:.97,draw(ex){robe(this.cloth,null,.98);arms(this,ex,this.cloth);head(this,ex,()=>{beard('#4e3a2c',58,.9)},()=>takke('#f6f1e6'))}},
};
let K; // aktif karakter ölçüsü
function robe(col,trim,s=1){const w=70*s,t=-K.hs*1.55;piece([[ -w*.42,t],[w*.42,t],[w*.95,-8],[ -w*.95,-8]],col);
  if(trim)piece([[-7,t+6],[7,t+6],[9,-10],[-9,-10]],trim,{sb:3,sx:1,sy:2});
  piece(ell(-24,-6,18,8,14),'#3a2a22',{sb:4,sx:2,sy:2});piece(ell(24,-6,18,8,14),'#3a2a22',{sb:4,sx:2,sy:2})}
function coat(col,s=1){const t=-K.hs*1.55,b=-K.hs*.62;piece([[-46*s,t],[46*s,t],[54*s,b],[-54*s,b]],col);for(let y=t+22;y<b-8;y+=24)brad(0,y)}
function legs(col,s=1){const b=-K.hs*.66;limb(-20*s,b,4,-4,K.hs*.32,K.hs*.3,22*s,col);limb(20*s,b,-4,4,K.hs*.32,K.hs*.3,22*s,col);piece(ell(-26*s,-6,20*s,9,14),'#2a1e18',{sb:4,sx:2,sy:2});piece(ell(26*s,-6,20*s,9,14),'#2a1e18',{sb:4,sx:2,sy:2})}
function apron(){const t=-K.hs*1.2;piece([[-32,t],[32,t],[40,-24],[-40,-24]],'#f4ecda',{sb:5})}
function arms(c,ex,col,s=1){const y=-K.hs*1.45,x=44*s;
  if(ex==='dua'){limb(-x,y,40,-130,K.hs*.32,K.hs*.3,22*s,col,c.skin);limb(x,y,-40,130,K.hs*.32,K.hs*.3,22*s,col,c.skin)}
  else if(ex==='konus'){limb(-x,y,18,10,K.hs*.32,K.hs*.3,22*s,col,c.skin);limb(x,y,105,40,K.hs*.32,K.hs*.3,22*s,col,c.skin)}
  else{limb(-x,y,14,6,K.hs*.34,K.hs*.32,22*s,col,c.skin);limb(x,y,-14,-6,K.hs*.34,K.hs*.32,22*s,col,c.skin)}}
function head(c,ex,front,top,wrapped){const r=K.hs*.5,cy=-K.hs*1.55-r*.92;K.r=r;K.cy=cy;
  if(top&&wrapped)top('back');
  piece(ell(0,cy,r,r*1.02,44),c.skin,{sb:10});
  if(top&&!wrapped)top();
  face(0,cy,r,ex,{});
  if(front)front(ex);
  if(top&&wrapped)top('front');}
function beard(col,len,w){const r=K.r,cy=K.cy;const p=[];for(let i=0;i<=8;i++){const t=i/8,x=-r*.78*w+t*r*1.56*w;p.push([x,cy+r*.5+(i%2?len*1.15:len)*(1-Math.abs(t-.5)*.9)])}
  piece([[-r*.82*w,cy+r*.15],...p.reverse().reverse(),[r*.82*w,cy+r*.15],[r*.5,cy+r*.52],[0,cy+r*.62],[-r*.5,cy+r*.52]],col,{sb:6});
  g.fillStyle='#5a2a22';g.beginPath();g.ellipse(0,cy+r*.42,r*.1,r*.05,0,0,6.29);g.fill()}
function mustache(col){const r=K.r,cy=K.cy;piece([[-r*.36,cy+r*.3],[0,cy+r*.2],[r*.36,cy+r*.3],[r*.2,cy+r*.4],[0,cy+r*.3],[-r*.2,cy+r*.4]],col,{sb:3,sx:1,sy:2,j:.6})}
function glasses(){const r=K.r,cy=K.cy-r*.05;g.strokeStyle='#3a2618';g.lineWidth=2.6;for(const s of[-1,1]){g.beginPath();g.arc(s*r*.36,cy,r*.2,0,6.29);g.stroke()}g.beginPath();g.moveTo(-r*.16,cy);g.lineTo(r*.16,cy);g.stroke()}
function sarik(){const r=K.r,cy=K.cy;piece(ell(0,cy-r*.95,r*.42,r*.3,24),'#b8343a');
  for(let k=0;k<4;k++){const y=cy-r*.55-k*r*.2,w=r*(1.12-k*.1);piece([[-w,y+r*.1],[w,y+r*.1],[w*.92,y-r*.14],[-w*.92,y-r*.14]],k%2?'#f6f1e6':'#ffffff',{sb:5,sx:2,sy:3,j:.9})}}
function cap(col){const r=K.r,cy=K.cy;piece([...ell(0,cy-r*.55,r*.82,r*.6,24,Math.PI,2*Math.PI)],col);piece([[-r*1.05,cy-r*.5],[r*1.05,cy-r*.5],[r*1.0,cy-r*.36],[-r*1.0,cy-r*.36]],shade('#33333b',.8),{sb:5})}
function takke(col){const r=K.r,cy=K.cy;piece([...ell(0,cy-r*.5,r*.86,r*.62,24,Math.PI,2*Math.PI)],col);for(let i=-3;i<=3;i++){g.strokeStyle='rgba(120,100,70,.5)';g.lineWidth=1.5;g.beginPath();g.moveTo(i*r*.2,cy-r*.52);g.lineTo(i*r*.15,cy-r*.95);g.stroke()}}
function hair(col){const r=K.r,cy=K.cy;piece([...ell(0,cy-r*.15,r*1.03,r*.95,24,Math.PI*1.03,Math.PI*1.97),[r*.6,cy-r*.45],[r*.2,cy-r*.3],[-r*.3,cy-r*.42]],col,{sb:5})}
function scarf(col,trim){return part=>{const r=K.r,cy=K.cy;
  if(part==='back')piece([...ell(0,cy,r*1.28,r*1.3,36,Math.PI*.82,Math.PI*2.18),[r*1.5,cy+r*1.75],[-r*1.5,cy+r*1.75]],col,{sb:10});
  else{piece([...ell(0,cy-r*.02,r*1.2,r*1.2,36,Math.PI*1.05,Math.PI*1.95),...ell(0,cy+r*.06,r*.98,r*1.0,30,Math.PI*1.95,Math.PI*1.05).reverse().reverse()].length?[...ell(0,cy,r*1.22,r*1.22,30,Math.PI*1.02,Math.PI*1.98),...ell(0,cy+r*.05,r*1.0,r*.98,30,Math.PI*1.98,Math.PI*1.02,)]:[],shade(col,1.08),{sb:4,sx:1,sy:2});
    if(trim){g.strokeStyle=trim;g.lineWidth=5;g.beginPath();g.arc(0,cy+r*.05,r*1.01,Math.PI*1.04,Math.PI*1.96);g.stroke()}
    piece([[-r*.9,cy+r*.75],[r*.9,cy+r*.75],[r*.55,cy+r*1.25],[-r*.55,cy+r*1.25]],shade(col,.9),{sb:5,sx:2,sy:3});}}}
for(const k of['anne','komsu']){const c=C[k],col=k==='anne'?'#8a76aa':'#55755f',tr=k==='anne'?'#efe6f6':null;c.draw=function(ex){robe(this.cloth,null,k==='anne'?.95:.92);if(k==='komsu')apron();arms(this,ex,this.cloth);head(this,ex,k==='komsu'?()=>glasses():null,scarf(col,tr),true)}}

