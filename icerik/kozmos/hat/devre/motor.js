// Kozmos Lab · Devre Atölyesi — ortak motor (How It's Wired görsel dilinden ölçülen değerler)
// Ortografik kamera (az 36°, yükseklik 43°), derinlik+normal kenar çizgisi (#141a2c),
// krem zemin + ızgara, sıcak ışık, akan çizgili kablolar, etiketler HTML katmanında.
import * as THREE from 'three';
import {RoomEnvironment} from './lib/RoomEnvironment.js';
export {THREE};

export const W = 1080, H = 1920;
export const RENK = {
  bg:'#f6eddd', card:'#f9f2e5', line:'#cec0ad', navy:'#18213d', ink:'#1d2438', teal:'#1aa3a1',
  live:'#e8842a', neutral:'#2f7fd8', earth:'#3aa845', wood:'#c98f55', woodDark:'#9c6a3c',
  metal:'#d4d8dd', ceramic:'#f4f3ef', red:'#e2352c', yellow:'#f6c21b'
};
export const E = {
  lin:e=>e, inOutCubic:e=>e<.5?4*e*e*e:1-(-2*e+2)**3/2, outCubic:e=>1-(1-e)**3,
  outBack:e=>1+2.70158*(e-1)**3+1.70158*(e-1)**2, inCubic:e=>e*e*e
};
export const seg = (t,a,b)=>Math.min(1,Math.max(0,(t-a)/(b-a)));
export const mat = (c,r=.5,m=0,x={})=>new THREE.MeshStandardMaterial({color:c,roughness:r,metalness:m,...x});

// ---------- kenar çizgisi geçişi
const EDGE_FRAG = `
uniform sampler2D tColor, tNormal, tDepth; uniform vec2 texel; uniform float thick, range, dTh, nTh;
uniform vec3 lineColor; varying vec2 vUv;
float dAt(vec2 uv){ return texture2D(tDepth, uv).r * range; }
vec3 nAt(vec2 uv){ return texture2D(tNormal, uv).rgb*2.-1.; }
float pairE(vec2 off, float d0, vec3 n0){
  float a=dAt(vUv+off), b=dAt(vUv-off);
  float de = smoothstep(dTh, dTh*2., abs(a+b-2.*d0)) ;
  de = max(de, smoothstep(dTh*4., dTh*8., max(abs(a-d0),abs(b-d0))));
  vec3 na=nAt(vUv+off), nb=nAt(vUv-off);
  float ne = smoothstep(nTh, nTh+.15, max(1.-dot(n0,na), 1.-dot(n0,nb)));
  return max(de, ne);
}
void main(){
  vec4 c = texture2D(tColor, vUv);
  float d0=dAt(vUv); vec3 n0=nAt(vUv);
  vec2 o = texel*thick; float e=0.;
  e=max(e,pairE(vec2(o.x,0.),d0,n0)); e=max(e,pairE(vec2(0.,o.y),d0,n0));
  e=max(e,pairE(o*.7071,d0,n0)); e=max(e,pairE(vec2(o.x,-o.y)*.7071,d0,n0));
  float e2=0.; vec2 o2=o*1.6;
  e2=max(e2,pairE(vec2(o2.x,0.),d0,n0)); e2=max(e2,pairE(vec2(0.,o2.y),d0,n0));
  e = max(e, e2*.45);
  // hafif vinyet (merkez açık, kenarlar sıcak)
  vec2 q=vUv-vec2(.5,.56); float v = 1.-dot(q*vec2(1.1,.8),q*vec2(1.1,.8))*.35;
  gl_FragColor = vec4(mix(c.rgb*v, lineColor, e*.92), 1.);
  #include <colorspace_fragment>
}`;

export function kur({cy=760, zoom=8, az=36, el=43, target=[0,0,0]}={}){
  const canvas = document.getElementById('c');
  const R = new THREE.WebGLRenderer({canvas, antialias:false, preserveDrawingBuffer:true});
  R.setPixelRatio(1); R.setSize(W,H,false);
  R.outputColorSpace = THREE.SRGBColorSpace;
  R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap;
  const scene = new THREE.Scene();
  scene.background = new THREE.Color(RENK.bg);
  const pm = new THREE.PMREMGenerator(R);
  scene.environment = pm.fromScene(new RoomEnvironment(), .04).texture;
  scene.environmentIntensity = .4;
  // ışıklar (site değerleri)
  scene.add(new THREE.HemisphereLight('#fffaf3','#c2ae90',.5));
  const key = new THREE.DirectionalLight('#fff6ea',1.2); key.position.set(-55,100,62); scene.add(key);
  const sh = new THREE.DirectionalLight('#ffffff',.05); sh.position.set(70,104,-34); sh.target.position.set(30,0,0);
  sh.castShadow = true; sh.shadow.mapSize.set(2048,2048);
  Object.assign(sh.shadow.camera,{left:-120,right:120,top:120,bottom:-120,near:20,far:300});
  sh.shadow.radius = 8; sh.shadow.bias = -4e-4; scene.add(sh, sh.target);
  // zemin: gölge tutucu + ızgara
  const gnd = new THREE.Mesh(new THREE.PlaneGeometry(900,900), new THREE.ShadowMaterial({color:'#7a5532',opacity:.32,depthWrite:false}));
  gnd.rotation.x=-Math.PI/2; gnd.position.y=0.02; gnd.receiveShadow=true; gnd.layers.set(2); gnd.renderOrder=-1; scene.add(gnd);
  const grid = new THREE.Mesh(new THREE.PlaneGeometry(900,900), new THREE.ShaderMaterial({
    transparent:true, depthWrite:false,
    vertexShader:`varying vec2 p; void main(){ p=position.xy; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
    fragmentShader:`varying vec2 p; float ln(float x,float s,float w){ float f=abs(fract(x/s+.5)-.5)*s; return 1.-smoothstep(w*.5,w*.5+fwidth(x)*1.2,f);}
      void main(){ float a=max(ln(p.x,5.,.12),ln(p.y,5.,.12))*.35; a=max(a,max(ln(p.x,25.,.25),ln(p.y,25.,.25))*.7);
      a*= 1.-smoothstep(60.,170.,length(p)); gl_FragColor=vec4(vec3(.80,.72,.61),a*.55);
 #include <colorspace_fragment>
}`
  }));
  grid.rotation.x=-Math.PI/2; grid.position.y=0; grid.layers.set(2); grid.renderOrder=-2; scene.add(grid);

  const cam = new THREE.OrthographicCamera(-1,1,1,-1,1,900);
  cam.layers.enableAll();
  const view = {az:az*Math.PI/180, el:el*Math.PI/180, zoom, cy, target:new THREE.Vector3(...target)};
  function placeCam(){
    const z=view.zoom, t=view.target;
    cam.left=-W/2/z; cam.right=W/2/z; cam.top=view.cy/z; cam.bottom=-(H-view.cy)/z; cam.updateProjectionMatrix();
    cam.position.set(t.x+Math.sin(view.az)*Math.cos(view.el)*320, t.y+Math.sin(view.el)*320, t.z+Math.cos(view.az)*Math.cos(view.el)*320);
    cam.lookAt(t); cam.updateMatrixWorld();
  }
  // geçiş hedefleri
  const rtC = new THREE.WebGLRenderTarget(W,H,{samples:4, type:THREE.HalfFloatType});
  const rtN = new THREE.WebGLRenderTarget(W,H); rtN.depthTexture = new THREE.DepthTexture(W,H);
  const nMat = new THREE.MeshNormalMaterial();
  const quad = new THREE.Mesh(new THREE.PlaneGeometry(2,2), new THREE.ShaderMaterial({
    uniforms:{tColor:{value:rtC.texture}, tNormal:{value:rtN.texture}, tDepth:{value:rtN.depthTexture},
      texel:{value:new THREE.Vector2(1/W,1/H)}, thick:{value:1.7}, range:{value:899}, dTh:{value:.35}, nTh:{value:.22},
      lineColor:{value:new THREE.Color('#141a2c')}},
    vertexShader:`varying vec2 vUv; void main(){ vUv=uv; gl_Position=vec4(position.xy,0.,1.);}`,
    fragmentShader:EDGE_FRAG, depthTest:false, depthWrite:false}));
  const qScene = new THREE.Scene(); qScene.add(quad); const qCam = new THREE.OrthographicCamera(-1,1,1,-1,0,1);

  function render(){
    placeCam();
    // renk geçişi (tüm katmanlar)
    cam.layers.enableAll(); R.setRenderTarget(rtC); R.render(scene,cam);
    // normal+derinlik: yalnız katman 0 (gövde) — akış, parıltı, zemin hariç
    const bg = scene.background; scene.background=null; scene.overrideMaterial=nMat;
    cam.layers.set(0); R.setRenderTarget(rtN); R.setClearColor(0x8080ff,1); R.clear(); R.render(scene,cam);
    scene.overrideMaterial=null; scene.background=bg; cam.layers.enableAll();
    R.setRenderTarget(null); R.render(qScene,qCam);
  }
  function ekran(v){ const p=v.clone().project(cam); return [(p.x+1)/2*W, (1-p.y)/2*H]; }
  return {R, scene, cam, view, render, ekran, gnd};
}

// ---------- yardımcı geometri
export function yuvarlakKutu(w,h,d,r,m){
  const s=new THREE.Shape(), x=w/2-r, z=d/2-r;
  s.moveTo(-x,-d/2); s.lineTo(x,-d/2); s.quadraticCurveTo(w/2,-d/2,w/2,-z); s.lineTo(w/2,z);
  s.quadraticCurveTo(w/2,d/2,x,d/2); s.lineTo(-x,d/2); s.quadraticCurveTo(-w/2,d/2,-w/2,z); s.lineTo(-w/2,-z);
  s.quadraticCurveTo(-w/2,-d/2,-x,-d/2);
  const b=Math.min(.8,h*.25);
  const g=new THREE.ExtrudeGeometry(s,{depth:h-2*b, bevelEnabled:true, bevelSize:b, bevelThickness:b, bevelSegments:2, curveSegments:6});
  g.rotateX(-Math.PI/2); g.translate(0,b,0); // taban y=0
  const me=new THREE.Mesh(g,m); me.castShadow=true; me.receiveShadow=true; return me;
}
export function tahta(w,d,h=3){ return yuvarlakKutu(w,h,d,2.2, mat(RENK.wood,.62)); }
export function golgeli(o){ o.traverse(m=>{ if(m.isMesh && m.layers.isEnabled(0)){ m.castShadow=true; m.receiveShadow=true; }}); return o; }

// köşeleri yuvarlatılmış kablo yolu
export function kabloYolu(pts, r=2.2){
  const P=pts.map(p=>new THREE.Vector3(...p)), out=[P[0]];
  for(let i=1;i<P.length-1;i++){
    const a=P[i-1].clone().sub(P[i]), b=P[i+1].clone().sub(P[i]);
    const s=Math.min(r,a.length()/2.2), c=Math.min(r,b.length()/2.2);
    a.normalize(); b.normalize();
    out.push(P[i].clone().addScaledVector(a,s), P[i].clone().addScaledVector(a,s*.28).addScaledVector(b,c*.28), P[i].clone().addScaledVector(b,c));
  }
  out.push(P[P.length-1]);
  const curve = new THREE.CurvePath();
  for(let i=0;i<out.length-1;i++) curve.add(new THREE.LineCurve3(out[i],out[i+1]));
  return curve;
}

const FLOW_V=`varying vec2 vUv; void main(){ vUv=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`;
const FLOW_F=`varying vec2 vUv; uniform float uLen,uOff,uA,uGap; uniform vec3 uCol;
void main(){ float s=vUv.x*uLen; float p=fract((s-uOff)/uGap);
 float d=smoothstep(0.,.1,p)*(1.-smoothstep(.42,.52,p)); if(d*uA<.02) discard;
 gl_FragColor=vec4(uCol, d*uA);
 #include <colorspace_fragment>
}`;

// kablo: gövde + akış şeridi; ciz(0..1) ile çizilerek gelir
export function kablo(scene, pts, renk, {r=.85, koseR=2.4, karisim=.78, aralik=3.4}={}){
  const curve = kabloYolu(pts, koseR);
  const len = curve.getLength(); const seg = Math.max(16, Math.ceil(len/.5));
  const geo = new THREE.TubeGeometry(curve, seg, r, 10, false);
  const m = new THREE.Mesh(geo, mat(renk,.42)); m.castShadow=true; m.receiveShadow=true; scene.add(m);
  const fgeo = new THREE.TubeGeometry(curve, seg, r*.42, 6, false); fgeo.translate(0,r*.72,0);
  const core = new THREE.Color(renk).lerp(new THREE.Color('#fff6d6'),karisim);
  const fm = new THREE.ShaderMaterial({vertexShader:FLOW_V, fragmentShader:FLOW_F, transparent:true, depthWrite:false,
    uniforms:{uLen:{value:len}, uOff:{value:0}, uA:{value:0}, uCol:{value:core}, uGap:{value:aralik}}});
  const f = new THREE.Mesh(fgeo, fm); f.layers.set(1); f.renderOrder=3; f.frustumCulled=false; scene.add(f);
  const N = geo.index.count, NF=fgeo.index.count;
  return { mesh:m, flow:f, len,
    ciz(p){ m.visible=p>0.001; geo.setDrawRange(0, Math.floor(N*p/6)*6); fgeo.setDrawRange(0, Math.floor(NF*p/6)*6); },
    akis(off, a){ fm.uniforms.uOff.value=off; fm.uniforms.uA.value=a; f.visible=a>0.01; } };
}

// parıltı lekesi (lamba halesi)
let _glowTex;
export function parilti(scene, renk='#ffd75a', size=30){
  if(!_glowTex){ const c=document.createElement('canvas'); c.width=c.height=256; const g=c.getContext('2d');
    const gr=g.createRadialGradient(128,128,0,128,128,128); gr.addColorStop(0,'rgba(255,240,190,1)'); gr.addColorStop(.25,'rgba(255,215,90,.75)');
    gr.addColorStop(.6,'rgba(255,200,80,.22)'); gr.addColorStop(1,'rgba(255,200,80,0)'); g.fillStyle=gr; g.fillRect(0,0,256,256);
    _glowTex=new THREE.CanvasTexture(c); _glowTex.colorSpace=THREE.SRGBColorSpace; }
  const s=new THREE.Sprite(new THREE.SpriteMaterial({map:_glowTex, transparent:true, depthWrite:false, depthTest:false, color:renk}));
  s.scale.set(size,size,1); s.layers.set(1); s.renderOrder=5; scene.add(s); return s;
}

// akış ofsetini sürekli tut: hız fonksiyonunun 0..t integrali
export function integral(hiz, t, dt=1/60){ let s=0; for(let x=0;x<t;x+=dt) s+=hiz(x)*Math.min(dt,t-x); return s; }

// ---------- HTML katmanı: etiketler
export function etiketKatmani(){
  const ov=document.getElementById('ov'), svg=document.getElementById('leaders');
  const tags={};
  return {
    tag(id, metin, cls=''){ const d=document.createElement('div'); d.className='tag '+cls; d.innerHTML=metin; ov.appendChild(d);
      const l=document.createElementNS('http://www.w3.org/2000/svg','path'); l.setAttribute('class','leader'); svg.appendChild(l);
      const dot=document.createElementNS('http://www.w3.org/2000/svg','circle'); dot.setAttribute('r','5'); dot.setAttribute('class','ldot'); svg.appendChild(dot);
      tags[id]={d,l,dot}; return tags[id]; },
    // p: 3B nokta ekran koordinatı, ofset: etiketin nokta karşısındaki yeri
    yer(id, p, [dx,dy], a=1, metin){
      const T=tags[id]; if(metin!==undefined && T.d.innerHTML!==metin) T.d.innerHTML=metin;
      const x=p[0]+dx, y=p[1]+dy;
      T.d.style.left=x+'px'; T.d.style.top=y+'px';
      const s=.6+.4*E.outBack(Math.min(1,a)); T.d.style.opacity=Math.min(1,a*1.4); T.d.style.transform=`translate(-50%,-50%) scale(${a<=0?0:s})`;
      T.l.setAttribute('d',`M${p[0]} ${p[1]} L${x} ${y}`); T.l.style.opacity=a; T.dot.setAttribute('cx',p[0]); T.dot.setAttribute('cy',p[1]); T.dot.style.opacity=a;
    }
  };
}

// ---------- kelimeye senkron alt yazı (altyazi_<konu>.json: [{w,t,e,s}])
export async function altyazi(konu){
  const A = await fetch(`altyazi_${konu}.json`).then(r=>r.ok?r.json():null).catch(()=>null);
  const el = document.createElement('div'); el.className='sub'; document.body.appendChild(el);
  if(!A) return ()=>{};
  // önce cümle parçaları (noktalama, bölüm, uzun es), sonra ≤4 kelime / ≤24 harf dengeli satırlar
  const parcalar=[]; let p=[];
  A.forEach((w,i)=>{ const prev=A[i-1];
    if(p.length && (w.s!==prev.s || w.t-prev.e>.55 || /[.?!:,]$/.test(prev.w))){ parcalar.push(p); p=[]; }
    p.push(w); });
  if(p.length) parcalar.push(p);
  const C=[];
  for(const q of parcalar){
    const uz=q.map(w=>w.w).join(' ').length; const n=Math.max(Math.ceil(q.length/4), Math.ceil(uz/24));
    const k=Math.ceil(q.length/n);
    for(let i=0;i<q.length;i+=k){ const g=q.slice(i,i+k); C.push({w:g.map(x=>x.w), t:g.map(x=>x.t), e:g[g.length-1].e}); }
  }
  let last='';
  return (tr)=>{
    let k=-1; for(let i=0;i<C.length;i++){ if(tr>=C[i].t[0]-.12) k=i; }
    let html='', op=0;
    if(k>=0){ const c=C[k], nx=C[k+1]; const bitis=Math.min(c.e+.7, nx?nx.t[0]-.12:1e9);
      if(tr<bitis){ op=1;
        html=c.w.map((w,i)=>{ const st = tr>=c.t[i] ? (i===c.w.length-1||tr<c.t[i+1]?'on':'done') : 'todo'; return `<span class="${st}">${w}</span>`; }).join(' '); } }
    const key=html; if(key!==last){ el.innerHTML=html; last=key; }
    el.style.opacity=op;
  };
}
