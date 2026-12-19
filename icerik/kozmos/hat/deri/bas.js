// Kozmos Lab · Deri Atlası — gerçek tarama baş/omuz modeli (Lee Perry-Smith, Infinite-Realities, CC BY 3.0)
// üzerine kodla gerçekçi deri oluşumları (çıkartma + kabarıklık)
import * as THREE from 'three';
import {GLTFLoader} from './lib/GLTFLoader.js';
import {DecalGeometry} from './lib/DecalGeometry.js';

function yukle(src){ return new Promise(r=>{ const i=new Image(); i.onload=()=>r(i); i.src=src; }); }
function rng(s){return ()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;}}

// lezyon dokuları (yumuşak kenarlı, ince ayrıntılı)
function doku(tip){
  const N=256, c=document.createElement('canvas'); c.width=c.height=N; const x=c.getContext('2d'); const R=rng(tip.length*7+3); const m=N/2;
  const rad=(stops,r=m)=>{ const g=x.createRadialGradient(m,m,0,m,m,r); stops.forEach(([o,col])=>g.addColorStop(o,col)); x.fillStyle=g; x.fillRect(0,0,N,N); };
  if(tip==='siyah'){ rad([[0,'rgba(18,10,7,1)'],[.28,'rgba(28,16,10,.95)'],[.42,'rgba(70,42,28,.55)'],[.7,'rgba(120,80,60,.12)'],[1,'rgba(120,80,60,0)']]);
    for(let i=0;i<30;i++){ x.fillStyle=`rgba(60,35,22,${R()*.5})`; x.beginPath(); x.arc(m+(R()-.5)*60,m+(R()-.5)*60,2+R()*4,0,7); x.fill(); } }
  if(tip==='beyaz'){ rad([[0,'rgba(255,248,226,1)'],[.3,'rgba(250,236,205,.95)'],[.5,'rgba(235,170,150,.55)'],[.8,'rgba(225,140,125,.18)'],[1,'rgba(225,140,125,0)']]); }
  if(tip==='milia'){ rad([[0,'rgba(255,255,252,1)'],[.35,'rgba(250,246,236,.95)'],[.5,'rgba(240,215,200,.4)'],[1,'rgba(240,215,200,0)']]); }
  if(tip==='ben'){ x.save(); x.translate(m,m); x.beginPath(); for(let i=0;i<=60;i++){ const a=i/60*6.283, r=m*.62*(1+.06*Math.sin(a*5+1)+.04*Math.sin(a*11)); i?x.lineTo(Math.cos(a)*r,Math.sin(a)*r):x.moveTo(Math.cos(a)*r,Math.sin(a)*r);} x.closePath();
    const g=x.createRadialGradient(-10,-10,5,0,0,m*.66); g.addColorStop(0,'#5d3420'); g.addColorStop(.75,'#4a2817'); g.addColorStop(1,'#6e4630'); x.fillStyle=g; x.filter='blur(3px)'; x.fill(); x.filter='none';
    for(let i=0;i<140;i++){ x.fillStyle=`rgba(${30+R()*40|0},${15+R()*20|0},10,${R()*.35})`; x.beginPath(); x.arc((R()-.5)*m*1.1,(R()-.5)*m*1.1,1+R()*3,0,7); x.fill(); } x.restore();
    x.globalCompositeOperation='destination-in'; rad([[0,'#000'],[.6,'#000'],[.72,'rgba(0,0,0,0)'],[1,'rgba(0,0,0,0)']]); x.globalCompositeOperation='source-over'; }
  if(tip==='kirmizi'){ rad([[0,'rgba(196,14,40,1)'],[.38,'rgba(180,12,36,1)'],[.5,'rgba(200,60,70,.5)'],[.75,'rgba(220,120,120,.12)'],[1,'rgba(220,120,120,0)']]); }
  if(tip==='leke'){ x.save(); x.filter='blur(10px)'; for(let i=0;i<40;i++){ const a=R()*6.28, r=R()*m*.45; x.fillStyle=`rgba(125,78,46,${.10+R()*.12})`; x.beginPath(); x.ellipse(m+Math.cos(a)*r,m+Math.sin(a)*r,20+R()*30,15+R()*25,R(),0,7); x.fill(); } x.restore(); }
  if(tip==='et'){ rad([[0,'rgba(160,100,80,.5)'],[.4,'rgba(170,110,90,.25)'],[1,'rgba(170,110,90,0)']]); }
  const t=new THREE.CanvasTexture(c); t.colorSpace=THREE.SRGBColorSpace; return t;
}

export async function basKur(){
  const G=new THREE.Group();
  const g=await new GLTFLoader().loadAsync('model/LeePerrySmith.glb'); const mesh=g.scene.children[0];
  // renk dokusu: boyundaki taramadan kalan sakal izini temizle
  const img=await yukle('model/Map-COL.jpg'); const cv=document.createElement('canvas'); cv.width=img.width; cv.height=img.height; const cx=cv.getContext('2d'); cx.drawImage(img,0,0);
  const map=new THREE.CanvasTexture(cv); map.colorSpace=THREE.SRGBColorSpace; map.flipY=false; map.anisotropy=8;
  const tl=new THREE.TextureLoader(); const nm=await tl.loadAsync('model/Infinite-Level_02_Tangent_SmoothUV.jpg'); nm.flipY=false;
  const mat=new THREE.MeshPhysicalMaterial({map,normalMap:nm,normalScale:new THREE.Vector2(.9,.9),roughness:.5,sheen:.5,sheenRoughness:.45,sheenColor:new THREE.Color('#ff8f78'),specularIntensity:.45,clearcoat:.05});
  mesh.material=mat; G.add(mesh); mesh.updateMatrixWorld(true);
  const ray=new THREE.Raycaster();
  const vur=(o,d)=>{ ray.set(new THREE.Vector3(...o),new THREE.Vector3(...d).normalize()); return ray.intersectObject(mesh,false)[0]; };
  { // sakal izi temizliği (UV uzayında komşu deri rengiyle boya)
    const ref=vur([0,-2.9,10],[0,0,-1]); const W=cv.width,H=cv.height; const px=cx.getImageData(Math.floor(ref.uv.x*W),Math.floor(ref.uv.y*H),1,1).data;
    for(let y=-2.45;y<=-1.0;y+=.035) for(let xx=-1.5;xx<=1.5;xx+=.035){ for(const d of [[0,0,-1],[xx>0?-1:1,0,-.6]]){ const h=vur([xx,y,10],[0,0,-1]); if(!h||h.point.y>-.95) continue;
      const u=h.uv.x*W, v=h.uv.y*H; const gr=cx.createRadialGradient(u,v,0,u,v,7); gr.addColorStop(0,`rgba(${px[0]},${px[1]},${px[2]},.55)`); gr.addColorStop(1,`rgba(${px[0]},${px[1]},${px[2]},0)`); cx.fillStyle=gr; cx.beginPath(); cx.arc(u,v,7,0,7); cx.fill(); break; } }
    map.needsUpdate=true; }
  const NOK=[]; const DOK={}; const yard=new THREE.Object3D();
  function koy(o,d,tip,boy,kabar=0,renkK=null){
    const h=vur(o,d); if(!h) return null; const n=h.face.normal.clone().transformDirection(mesh.matrixWorld).normalize();
    yard.position.copy(h.point); yard.lookAt(h.point.clone().add(n));
    DOK[tip]=DOK[tip]||doku(tip);
    const dg=new DecalGeometry(mesh,h.point,yard.rotation.clone(),new THREE.Vector3(boy,boy,boy));
    const dm=new THREE.Mesh(dg,new THREE.MeshPhysicalMaterial({map:DOK[tip],transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-4,roughness:tip==='kirmizi'?.3:.55,sheen:.3,sheenColor:new THREE.Color('#ff9a80')}));
    G.add(dm); let bm=null;
    if(kabar){ const r=boy*.26; const geo=tip==='et'? etGeo(r): new THREE.SphereGeometry(r,24,16);
      bm=new THREE.Mesh(geo,new THREE.MeshPhysicalMaterial({color:renkK,roughness:tip==='kirmizi'?.22:(tip==='milia'?.25:.5),clearcoat:tip==='kirmizi'||tip==='milia'?.6:.1,sheen:.4,sheenColor:new THREE.Color('#ffb0a0'),transparent:tip!=='et',opacity:tip==='et'?1:.92}));
      bm.position.copy(h.point); bm.quaternion.setFromUnitVectors(new THREE.Vector3(0,tip==='et'?1:0,tip==='et'?0:1),n);
      if(tip!=='et') bm.scale.set(1,1,kabar); G.add(bm); }
    const k={tip,p:h.point.clone(),n,dm,bm}; NOK.push(k); return k; }
  function etGeo(r){ const pts=[]; for(let i=0;i<=24;i++){ const s=i/24; let rr,y; if(s<.4){ y=s/.4*r*1.4; rr=r*.42; } else { const a=-Math.PI/2+(s-.4)/.6*Math.PI; y=r*1.4+r*.75+Math.sin(a)*r*.75; rr=Math.max(.0005,Math.cos(a)*r*.95); } pts.push(new THREE.Vector2(rr,y)); } return new THREE.LatheGeometry(pts,24); }
  const F=[0,0,-1];
  // siyah nokta: burun ve kanatları
  for(const [x,y] of [[-.12,1.25],[.1,1.3],[-.2,1.05],[.22,1.0],[0,1.45],[-.06,1.15],[.07,1.55],[-.3,.9],[.32,.92],[.15,1.18],[-.15,1.4],[.02,1.7]]) koy([x,y,10],F,'siyah',.09);
  // beyaz nokta: alın ve çene
  for(const [x,y] of [[-.4,2.6],[.3,2.75],[.6,2.45],[-.1,2.95],[.05,-.65],[-.3,-.55],[.35,-.7]]) koy([x,y,10],F,'beyaz',.16,.55,'#f7ead6');
  // milia: göz altı ve kapak
  for(const [x,y] of [[-.55,1.42],[-.8,1.45],[.6,1.4],[.85,1.47],[-.45,1.85],[.5,1.88]]) koy([x,y,10],F,'milia',.08,.75,'#fffdf6');
  // benler: omuz ve göğüs üstü
  for(const [x,y,b,d] of [[-1.15,.55,.17],[-.95,-.15,.1],[1.25,.35,.12],[-2.2,-2.3,.2],[2.4,-2.6,.17],[-1.6,-3.0,.14]]) koy([x,y,10],F,'ben',b,.25,'#4c2a19');
  // et beni: boyun
  for(const [x,y] of [[-.55,-1.55],[-.35,-1.85],[.5,-1.7],[.7,-1.45]]) koy([x,y,10],F,'et',.12,1,'#d49a80');
  // kırmızı ben: göğüs
  for(const [x,y,b] of [[-.6,-3.2,.16],[.5,-3.0,.13],[1.0,-3.5,.12],[-1.2,-3.6,.13],[.1,-3.6,.1],[-.2,-2.85,.09]]) koy([x,y,10],F,'kirmizi',b,.55,'#c3102c');
  return {G,NOK,mesh};
}

// el üstü: yakın çekim deri yaması (kodla doku + normal haritası), güneş lekeleriyle
export function elKur(){
  const N=1024, R=rng(91);
  const hc=document.createElement('canvas'); hc.width=hc.height=N; const h=hc.getContext('2d');
  h.fillStyle='#808080'; h.fillRect(0,0,N,N);
  // çapraz ince kırışıklıklar (eşkenar dörtgen deri deseni)
  for(let i=0;i<900;i++){ const x=R()*N,y=R()*N,a=(i%2?.6:-.7)+(R()-.5)*.25,L=30+R()*60; h.strokeStyle=`rgba(40,40,40,${.25+R()*.3})`; h.lineWidth=1.2+R()*1.5; h.beginPath(); h.moveTo(x,y); h.lineTo(x+Math.cos(a)*L,y+Math.sin(a)*L); h.stroke(); }
  // eklem kırışıkları
  for(let k=0;k<3;k++){ const cy=120+k*35; for(let i=0;i<5;i++){ h.strokeStyle='rgba(30,30,30,.5)'; h.lineWidth=2.5; h.beginPath(); h.moveTo(0,cy+i*7); for(let x=0;x<=N;x+=40) h.lineTo(x,cy+i*7+Math.sin(x*.01+i)*6); h.stroke(); } }
  for(let i=0;i<6000;i++){ h.fillStyle=`rgba(50,50,50,${.3+R()*.3})`; h.beginPath(); h.arc(R()*N,R()*N,.8+R()*1.4,0,7); h.fill(); }
  // damarlar (kabarık)
  h.filter='blur(14px)'; for(const [x0,x1] of [[300,380],[560,520],[760,820]]){ h.strokeStyle='rgba(200,200,200,.8)'; h.lineWidth=26; h.beginPath(); h.moveTo(x0,N); h.bezierCurveTo(x0+60,700,x1-50,400,x1,0); h.stroke(); } h.filter='none';
  const hd=h.getImageData(0,0,N,N).data; const nc=document.createElement('canvas'); nc.width=nc.height=N; const nx=nc.getContext('2d'); const nd=nx.createImageData(N,N);
  const H=(x,y)=>hd[((((y+N)%N)*N+((x+N)%N))*4)]/255;
  for(let y=0;y<N;y++) for(let x=0;x<N;x++){ const dx=(H(x+1,y)-H(x-1,y))*3, dy=(H(x,y+1)-H(x,y-1))*3; const l=Math.hypot(dx,dy,1); const o=(y*N+x)*4;
    nd.data[o]=(-dx/l*.5+.5)*255; nd.data[o+1]=(dy/l*.5+.5)*255; nd.data[o+2]=(1/l*.5+.5)*255; nd.data[o+3]=255; }
  nx.putImageData(nd,0,0);
  // renk
  const cc=document.createElement('canvas'); cc.width=cc.height=N; const c=cc.getContext('2d');
  c.fillStyle='#d9a387'; c.fillRect(0,0,N,N);
  c.filter='blur(30px)'; for(let i=0;i<120;i++){ c.fillStyle=`rgba(${200+R()*40|0},${130+R()*40|0},${110+R()*30|0},.25)`; c.beginPath(); c.arc(R()*N,R()*N,40+R()*90,0,7); c.fill(); }
  for(const [x0,x1] of [[300,380],[560,520],[760,820]]){ c.strokeStyle='rgba(120,120,170,.35)'; c.lineWidth=22; c.beginPath(); c.moveTo(x0,N); c.bezierCurveTo(x0+60,700,x1-50,400,x1,0); c.stroke(); }
  // güneş lekeleri
  for(const [x,y,r] of [[420,560,90],[640,380,60],[300,300,45],[700,700,70],[520,820,40],[820,520,35]]){ for(let i=0;i<8;i++){ c.fillStyle=`rgba(120,70,40,${.18+R()*.12})`; c.beginPath(); c.ellipse(x+(R()-.5)*r*.6,y+(R()-.5)*r*.6,r*(.6+R()*.4),r*(.5+R()*.4),R()*3,0,7); c.fill(); } }
  c.filter='none'; c.globalAlpha=.5; c.drawImage(hc,0,0); c.globalAlpha=1; c.globalCompositeOperation='multiply'; c.fillStyle='#e7b49a'; c.fillRect(0,0,N,N); c.globalCompositeOperation='source-over';
  // ince kıllar
  for(let i=0;i<260;i++){ const x=R()*N,y=R()*N,a=-1.3+(R()-.5)*.4,L=25+R()*35; c.strokeStyle=`rgba(70,45,30,${.35+R()*.3})`; c.lineWidth=1.2; c.beginPath(); c.moveTo(x,y); c.quadraticCurveTo(x+Math.cos(a)*L*.5+4,y+Math.sin(a)*L*.5,x+Math.cos(a)*L,y+Math.sin(a)*L); c.stroke(); }
  const map=new THREE.CanvasTexture(cc); map.colorSpace=THREE.SRGBColorSpace; map.anisotropy=8; const nmap=new THREE.CanvasTexture(nc);
  const geo=new THREE.PlaneGeometry(4,4,120,120); const P=geo.attributes.position;
  for(let i=0;i<P.count;i++){ const x=P.getX(i), y=P.getY(i); P.setZ(i,-x*x*.09+.05*Math.sin(y*1.3)+(y>1.2? .12*Math.cos(x*2.4)*(y-1.2):0)); } geo.computeVertexNormals();
  const m=new THREE.Mesh(geo,new THREE.MeshPhysicalMaterial({map,normalMap:nmap,normalScale:new THREE.Vector2(.7,.7),roughness:.55,sheen:.5,sheenColor:new THREE.Color('#ff9a80'),sheenRoughness:.5}));
  const G=new THREE.Group(); G.add(m); G.userData.nmap=nmap;
  const NOK=[[420,560],[640,380],[300,300],[700,700],[520,820],[820,520]].map(([x,y])=>{ const px=x/N*4-2, py=2-y/N*4; return {tip:'leke',p:new THREE.Vector3(px,py,-px*px*.09+.05*Math.sin(py*1.3)+.02)}; });
  return {G,NOK,nmap};
}
