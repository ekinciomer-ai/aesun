// Kozmos Lab · Çizim Seti ortak çekirdek (testit3d paftası dili)
// Kullanım: const P = await pafta(meta, KARELER); sahneyi P.add/P.rod/... ile kur; P.bitir(etiketler, notlar)
import * as THREE from 'three';
import {RoomEnvironment} from './RoomEnvironment.js';
import {LineSegments2} from './LineSegments2.js';
import {LineSegmentsGeometry} from './LineSegmentsGeometry.js';
import {LineMaterial} from './LineMaterial.js';
export {THREE};

const LOGO = '<svg width="40" height="40" viewBox="0 0 40 40"><circle cx="20" cy="20" r="7" fill="#f08a1c"/><ellipse cx="20" cy="20" rx="17" ry="7" fill="none" stroke="currentColor" stroke-width="3" transform="rotate(-25 20 20)"/></svg>';

export function pafta(meta, KARELER){
  const Q = new URLSearchParams(location.search);
  const KARE = Q.get('kare') || Object.keys(KARELER)[0];
  // Dil: ?dil=en → ceviri/<sayfa>.en.json sözlüğü (TR metin → EN). Eksik metinler window.__EKSIK'e yazılır.
  const DIL = Q.get('dil') || 'tr', SAYFA = location.pathname.split('/').pop().replace('.html','');
  let SOZ = {};
  if (DIL !== 'tr'){ try { const x = new XMLHttpRequest(); x.open('GET', `ceviri/${SAYFA}.${DIL}.json?t=${Date.now()}`, false); x.send(); if (x.status===200) SOZ = JSON.parse(x.responseText); } catch(e){} }
  const ORTAK = {en:{'Çizim Seti / Büyük Sistemler / ':'Drawing Set / Big Systems / ','KESİT · ETİKET':'SECTION · LABELS','ÇİZİM NO':'DRAWING NO','ÖLÇEK':'SCALE','PAFTA':'SHEET','İZOMETRİK · AKIŞ':'ISOMETRIC · FLOW','KESİT · SICAKLIK':'SECTION · HEAT','KESİT · AKIŞ':'SECTION · FLOW','KESİT · ISI':'SECTION · HEAT','Ergitme':'Melting','Tüm hat':'Whole line','Tüm tesis':'Whole plant','Tüm saha':'Whole site'}};
  window.__EKSIK = window.__EKSIK || new Set();
  const T = s => { if (DIL==='tr' || s==null || s==='') return s; const v = SOZ[s] ?? (ORTAK[DIL]||{})[s]; if (v==null){ window.__EKSIK.add(s); return s; } return v; };
  window.__T = T; if (DIL!=='tr') document.documentElement.lang = DIL;
  const K0 = KARELER[KARE], K = {...K0};
  for (const f of ['h1','lede','figtxt','figshow','pt','pq','scale','sheet','figtag']) if (K[f]!=null) K[f]=T(K[f]);
  meta = {...meta, ad:T(meta.ad), kart:T(meta.kart), fazlar:meta.fazlar.map(([t,c])=>[T(t),c]), ticks:meta.ticks.map(T)};
  const DARK = !!K.dark;
  if (DARK) document.body.classList.add('dark');
  // ---- HTML iskeleti
  document.body.insertAdjacentHTML('afterbegin', `
<div class="zones"><span>1</span><span>2</span><span>3</span><span>4</span><span>5</span><span>6</span></div>
<div class="zonesL"><span>A</span><span>B</span><span>C</span><span>D</span><span>E</span><span>F</span><span>G</span><span>H</span></div>
<div class="hdr"><div class="logo">${LOGO}Kozmos<b>Lab</b></div><div class="crumb">${T('Çizim Seti / Büyük Sistemler / ')}<strong>${meta.ad}</strong></div></div>
<div class="fig"><span class="figtag">${K.figtag}</span><span class="figtxt">${K.figtxt}</span><span class="figshow">${K.figshow||T('KESİT · ETİKET')}</span></div>
<div class="head"><h1>${K.h1}</h1><p class="lede">${K.lede}</p></div>
<canvas id="c"></canvas><svg id="ov"></svg>
<div class="tb"><div><small>${T('ÇİZİM NO')}</small>${meta.no}</div><div><small>${T('ÖLÇEK')}</small>${K.scale}</div><div><small>${T('PAFTA')}</small>${K.sheet}</div></div>
<div class="card"><div class="ch"><i>A</i>${meta.kart}</div>
<div class="phase"><span class="n">${K.pn}</span><span class="t">${K.pt}</span><span class="q">${K.pq}</span></div>
<div class="bar">${meta.fazlar.map(([t,c],i)=>`<div class="${K.on.includes(i)?'on':''}" style="background:var(${c})">${t}</div>`).join('')}</div>
<div class="ticks">${meta.ticks.map(t=>`<span>${t}</span>`).join('')}</div></div>`);
  const st = document.createElement('style');
  st.textContent = '.bar div{font-size:16px;padding:9px 10px;text-align:center}';
  document.head.appendChild(st);
  const CSS = n => getComputedStyle(document.body).getPropertyValue(n).trim();

  // ---- render
  const W=1080, H=960, TOP=590;
  const R = new THREE.WebGLRenderer({canvas:document.getElementById('c'), antialias:true, alpha:true, preserveDrawingBuffer:true});
  R.setPixelRatio(2); R.setSize(W,H,false);
  R.outputColorSpace = THREE.SRGBColorSpace; R.toneMapping = THREE.ACESFilmicToneMapping;
  R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap;
  const S = new THREE.Scene();
  S.environment = new THREE.PMREMGenerator(R).fromScene(new RoomEnvironment(), .04).texture;
  let cam;
  if (K.ortho){ const h=K.ortho, w=h*W/H; cam = new THREE.OrthographicCamera(-w/2,w/2,h/2,-h/2,1,2000); }
  else cam = new THREE.PerspectiveCamera(K.fov||28, W/H, .5, 2000);
  cam.position.set(...K.cam); cam.lookAt(...K.look);
  S.add(new THREE.HemisphereLight(0xffffff, DARK?0x0c1626:0xdfe6ef, DARK?.5:.9));
  const sun = new THREE.DirectionalLight(0xffffff, DARK?1.4:2.0);
  const SR = meta.golge || 50;
  sun.position.set(SR*.6,SR*1.5,SR*.8); sun.castShadow=true; sun.shadow.mapSize.set(4096,4096); sun.shadow.radius=6;
  Object.assign(sun.shadow.camera,{left:-SR,right:SR,top:SR,bottom:-SR,near:1,far:SR*5}); S.add(sun);
  const ground = new THREE.Mesh(new THREE.PlaneGeometry(2000,2000), new THREE.ShadowMaterial({opacity:DARK?.35:.12}));
  ground.rotation.x=-Math.PI/2; ground.position.y = meta.zemin||0; ground.receiveShadow=true; S.add(ground);

  const INK = DARK?0xe8eef7:0x0f1b2d, HID = DARK?0x7dd3fc:0x5f6e85;
  const EW = K.ortho ? 1.6 : 2.2;
  function fat(geo, color, width, op, dashed=false, dash=[.6,.4]){
    const g = new LineSegmentsGeometry().fromEdgesGeometry(geo);
    const m = new LineMaterial({color, linewidth:width, transparent:true, opacity:op, dashed, dashSize:dash[0], gapSize:dash[1]});
    m.resolution.set(W,H); const l = new LineSegments2(g,m); if (dashed) l.computeLineDistances(); return l;
  }
  const edges = (m, op=.7, thr=30) => { m.add(fat(new THREE.EdgesGeometry(m.geometry,thr), INK, EW, op)); return m; };
  const M = {
    frame: new THREE.MeshStandardMaterial({color:0x3d4b61, metalness:.5, roughness:.5}),
    steel: new THREE.MeshStandardMaterial({color:0xd8dee8, metalness:.9, roughness:.25}),
    body:  new THREE.MeshStandardMaterial({color:DARK?0x2a3a52:0xe6ebf2, metalness:.3, roughness:.45}),
    concrete: new THREE.MeshStandardMaterial({color:DARK?0x334155:0xd9dee6, roughness:.85}),
    paint: new THREE.MeshStandardMaterial({color:0x2563eb, metalness:.3, roughness:.45}),
    motor: new THREE.MeshStandardMaterial({color:0x172a45, metalness:.4, roughness:.45}),
    dark:  new THREE.MeshStandardMaterial({color:0x1f2937, roughness:.7}),
    slab:  new THREE.MeshStandardMaterial({color:DARK?0x0c1626:0xf6f8fc, roughness:.9}),
    copper:new THREE.MeshStandardMaterial({color:0xb87333, metalness:.9, roughness:.35}),
    water: new THREE.MeshPhysicalMaterial({color:0x0ea5e9, transparent:true, opacity:.35, roughness:.1, depthWrite:false}),
    ghost: new THREE.MeshBasicMaterial({color:DARK?0x38bdf8:0xffffff, transparent:true, opacity:DARK?.05:.2, depthWrite:false, side:THREE.DoubleSide}),
    hot:   new THREE.MeshStandardMaterial({color:0xf08a1c, emissive:0xe2482d, emissiveIntensity:.45, roughness:.3}),
    accent:new THREE.MeshStandardMaterial({color:0xf08a1c, roughness:.4}),
  };
  const heat = c => new THREE.MeshStandardMaterial({color:c, emissive:c, emissiveIntensity:.3, metalness:.3, roughness:.4});
  const mat = (c, o={}) => new THREE.MeshStandardMaterial({color:c, roughness:.5, ...o});
  function add(geo, m, pos, {edge=.7, rot, thr=30, shadow=true, parent=S}={}){
    const o = new THREE.Mesh(geo, m); o.position.set(...pos); if (rot) o.rotation.set(...rot);
    o.castShadow=shadow; o.receiveShadow=true; if (edge) edges(o,edge,thr); parent.add(o); return o;
  }
  const box = (sx,sy,sz,m,pos,o) => add(new THREE.BoxGeometry(sx,sy,sz), m, pos, o);
  const cyl = (r1,r2,h,m,pos,o={}) => add(new THREE.CylinderGeometry(r1,r2,h,o.seg||40,1,!!o.open), m, pos, {thr:40,...o});
  function rod(a,b,r,m,{edge=.5, seg=24}={}){
    const A=new THREE.Vector3(...a), B=new THREE.Vector3(...b);
    const o = new THREE.Mesh(new THREE.CylinderGeometry(r,r,A.distanceTo(B),seg), m);
    o.position.copy(A).add(B).multiplyScalar(.5);
    o.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0), B.clone().sub(A).normalize());
    o.castShadow=true; if (edge) edges(o,edge,40); S.add(o); return o;
  }
  function pipe(points, r, m, seg=80){
    const crv = new THREE.CatmullRomCurve3(points.map(p=>new THREE.Vector3(...p)), false, 'catmullrom', .1);
    const o = new THREE.Mesh(new THREE.TubeGeometry(crv, seg, r, 14), m); o.castShadow=true; S.add(o); return o;
  }
  function ghost(geo, pos, rot, dash=[.6,.4]){
    const o = new THREE.Mesh(geo, M.ghost); o.position.set(...pos); if (rot) o.rotation.set(...rot); S.add(o);
    const l = fat(new THREE.EdgesGeometry(geo,30), HID, 1.8, .85, true, dash); l.position.set(...pos); if (rot) l.rotation.set(...rot); S.add(l);
    return o;
  }
  function lines(pts, color, width=3, op=1){
    const pos=[]; for (let i=1;i<pts.length;i++) pos.push(...pts[i-1], ...pts[i]);
    const g = new LineSegmentsGeometry(); g.setPositions(pos);
    const m = new LineMaterial({color, linewidth:width, transparent:true, opacity:op}); m.resolution.set(W,H);
    const l = new LineSegments2(g,m); S.add(l); return l;
  }
  const PHC = {ex:0x64748b, in:0x0ea5e9, pw:0xe2482d, co:0xd97706, bl:0x2563eb};
  function arrow(p, dir, c, s=1){
    const o = new THREE.Mesh(new THREE.ConeGeometry(.55*s,1.4*s,20), new THREE.MeshBasicMaterial({color:PHC[c]??c}));
    o.position.set(...p); o.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0), new THREE.Vector3(...dir).normalize()); S.add(o); return o;
  }
  function instances(geo, m, n, place){
    const im = new THREE.InstancedMesh(geo, m, n), o = new THREE.Object3D();
    let rnd = 7; const rr = ()=>((rnd=(rnd*16807)%2147483647)/2147483647);
    for (let i=0;i<n;i++){ place(o, rr, i); o.updateMatrix(); im.setMatrixAt(i,o.matrix); }
    im.castShadow = true; S.add(im); return im;
  }

  // ---- etiketler + notlar
  async function bitir(LBL, NOTES=[]){
    LBL = LBL.map(c=>({...c, t:T(c.t)})); NOTES = NOTES.map(n=>({...n, t:T(n.t)}));
    await document.fonts.ready;
    R.render(S, cam);
    const proj = v => { const p = new THREE.Vector3(...v).project(cam); return [(p.x+1)/2*W, TOP+(1-p.y)/2*H]; };
    const ov = document.getElementById('ov'), NS='http://www.w3.org/2000/svg';
    const el = (tag, at, txt) => { const e=document.createElementNS(NS,tag); for (const k in at) e.setAttribute(k,at[k]); if(txt) e.textContent=txt; ov.appendChild(e); return e; };
    const pts = LBL.map(c=>({...c, p:proj(c.a)})).sort((a,b)=>a.p[0]-b.p[0]);
    const half = Math.ceil(pts.length/2);
    const sides = {L:pts.slice(0,half), R:pts.slice(half)};
    const MINY=650, MAXY=1440, GAP=76;
    for (const k of ['L','R']){
      const arr = sides[k].sort((a,b)=>a.p[1]-b.p[1]); let y=MINY;
      for (const c of arr){ c.y=Math.max(y,Math.min(MAXY,c.p[1])); y=c.y+GAP; }
      for (let i=arr.length-1, lim=MAXY; i>=0; i--){ arr[i].y=Math.min(arr[i].y,lim); lim=arr[i].y-GAP; }
    }
    const leader=CSS('--leader'), lblbg=CSS('--label-bg'), surface=CSS('--surface'), ink=CSS('--ink');
    for (const k of ['L','R']) for (const c of sides[k]){
      const left=k==='L', circX=left?262:818, elbowX=left?circX+40:circX-40;
      el('polyline',{points:`${circX+(left?22:-22)},${c.y} ${elbowX},${c.y} ${c.p[0]},${c.p[1]}`, fill:'none', stroke:leader, 'stroke-width':2});
      el('circle',{cx:c.p[0],cy:c.p[1],r:4.5,fill:ink});
      el('circle',{cx:circX,cy:c.y,r:22,fill:surface,stroke:ink,'stroke-width':2.5});
      el('text',{x:circX,y:c.y+8,'text-anchor':'middle',class:'num'}, String(c.n));
      const lines=[]; for (const w of c.t.split(' ')){ const L=lines.length-1;
        if (L>=0 && (lines[L]+' '+w).length<=13) lines[L]+=' '+w; else lines.push(w); }
      lines.forEach((ln,j)=>{
        const t=el('text',{x:left?circX-36:circX+36, y:c.y+10+(j-(lines.length-1)/2)*34, 'text-anchor':left?'end':'start', class:'lbl'}, ln);
        const bb=t.getBBox(); c.b0=Math.min(c.b0??1e9,bb.x-8,circX-24); c.b1=Math.max(c.b1??-1e9,bb.x+bb.width+8,circX+24); ov.insertBefore(el('rect',{x:bb.x-8,y:bb.y-3,width:bb.width+16,height:bb.height+6,fill:lblbg}), t);
      });
    }
    for (const n of NOTES){ const p=proj(n.a); const t=el('text',{x:p[0]+(n.dx||0),y:p[1]+(n.dy||0),'text-anchor':'middle',class:'num',style:`fill:${CSS(n.c||'--blue')};font-size:20px`}, n.t);
      const bb=t.getBBox(); ov.insertBefore(el('rect',{x:bb.x-6,y:bb.y-2,width:bb.width+12,height:bb.height+4,fill:lblbg}), t); }
    const A=[]; for (const k of ['L','R']) for (const c of sides[k]) A.push({n:c.n,t:c.t,x:c.p[0],y:c.p[1],cx:k==='L'?262:818,cy:c.y,b0:c.b0,b1:c.b1});
    document.body.dataset.anchors=JSON.stringify(A);
    document.body.dataset.eksik=JSON.stringify([...window.__EKSIK]);
    document.body.dataset.ready='1';
  }
  return {lines, THREE, K, KARE, DARK, S, M, cam, add, box, cyl, rod, pipe, ghost, arrow, instances, heat, mat, fat, edges, bitir};
}
