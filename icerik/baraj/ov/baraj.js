import * as THREE from 'three';
import { kur as haritaKur, ciz as haritaCiz } from './harita.js';

// ---------------- ayarlar ----------------
const Q = new URLSearchParams(location.search);
const SC = parseFloat(Q.get('s') || '1');               // 0.5 = önizleme (540x960)
const OV = Q.get('ov') === '1';
const W = Math.round(1080 * SC), H = Math.round(1920 * SC), FPS = OV ? 24 : 30;
document.getElementById('wrap').style.transform = `scale(${SC})`;
document.body.style.width = W + 'px'; document.body.style.height = H + 'px';

const DUR = window.DUR || [5.2, 6.2, 6.0, 6.0, 6.6, 5.0, 4.8, 5.0, 5.0, 6.2, 5.0];
const SEG = []; { let t = 0; for (const d of DUR) { SEG.push([t, t + d]); t += d; } }
const TOTAL_SEC = SEG[SEG.length - 1][1] + 1.2;
window.TOTAL = Math.round(TOTAL_SEC * FPS);

// ekran metinleri (seslendirmeyle aynı sırada; sayılar rakamla)
const CFG = window.CFG || {};
const HK = (CFG.harita && CFG.harita.K) || 0;   // harita (nehir hikâyesi) bölüm sayısı, açılıştan hemen sonra
const CAP = CFG.cap || [
  "Fırat'ı durdurmak için sıfırdan bir dağ inşa ettiler. Atatürk Barajı nasıl yapıldı?",
  "4 Kasım 1983. Şanlıurfa ile Adıyaman arasında, Fırat'ın aktığı derin bir vadi.",
  "İlk iş, nehri yolundan çekmek. Dağın içine dev tüneller açıldı ve Fırat bu tünellere çevrildi.",
  "Kuruyan yatakta temel kazıldı. Gövdenin tam ortasına, suyu geçirmeyen kil bir çekirdek kondu.",
  "Sonra kamyonlar hiç durmadı. 84,5 milyon m³ kaya ve toprak, katman katman serildi.",
  "9.000 kişi çalıştı. Gövde yükseldi, yükseldi. Tam 169 metre.",
  "Barajın dibine 8 dev türbin yerleştirildi. Her biri 640 ton.",
  "13 Ocak 1990. Tüneller kapandı ve vadi dolmaya başladı.",
  "Ortaya 817 km²lik, Türkiye'nin en büyük yapay gölü çıktı.",
  "Bugün 2.400 MW gücüyle, yılda yaklaşık 8,9 milyar kWh elektrik üretiyor.",
  "Sence bu baraj olmasaydı bölge bugün nasıl olurdu? Yorumlara yaz!"
];
const CHIP = CFG.chip || [null, null, ["DERİVASYON", "Fırat tünellere"], ["KİL ÇEKİRDEK", "su geçirmez"], ["84,5 MİLYON m³", "kaya + toprak dolgu"],
  ["169 m", "gövde yüksekliği"], ["8 × 640 TON", "türbin-jeneratör"], ["13.01.1990", "su tutma başladı"], ["817 km²", "baraj gölü"],
  ["2.400 MW", "kurulu güç"], null];

// ---------------- yardımcılar ----------------
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const sm = (a, b, x) => { const t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t); };
const ease = t => t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
const lerp = (a, b, t) => a + (b - a) * t;
function hash(x, z) { const s = Math.sin(x * 127.1 + z * 311.7) * 43758.5453; return s - Math.floor(s); }
function vnoise(x, z) {
  const xi = Math.floor(x), zi = Math.floor(z), xf = x - xi, zf = z - zi;
  const u = xf * xf * (3 - 2 * xf), v = zf * zf * (3 - 2 * zf);
  const a = hash(xi, zi), b = hash(xi + 1, zi), c = hash(xi, zi + 1), d = hash(xi + 1, zi + 1);
  return lerp(lerp(a, b, u), lerp(c, d, u), v);
}
function fbm(x, z, o = 5) { let s = 0, a = .5, f = 1; for (let i = 0; i < o; i++) { s += a * vnoise(x * f, z * f); f *= 2.03; a *= .5; } return s; }

// ---------------- sahne ----------------
const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(1); renderer.setSize(W, H);
renderer.localClippingEnabled = true;
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.05;
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
if (!OV) document.getElementById('wrap').prepend(renderer.domElement);
else { document.documentElement.style.background = 'transparent'; document.body.style.background = 'transparent'; }
renderer.domElement.style.width = '1080px'; renderer.domElement.style.height = '1920px';

const scene = new THREE.Scene();
const FOG = new THREE.Color('#cfd9e3');
scene.fog = new THREE.Fog(FOG, 420, 1500);
const camera = new THREE.PerspectiveCamera(55, 1080 / 1920, 0.5, 3000);

// gökyüzü
const skyMat = new THREE.ShaderMaterial({
  side: THREE.BackSide, depthWrite: false, fog: false,
  uniforms: { top: { value: new THREE.Color('#4f86c6') }, mid: { value: new THREE.Color('#bcd3ea') }, bot: { value: new THREE.Color('#e9dcc4') } },
  vertexShader: 'varying vec3 vP; void main(){ vP = normalize(position); gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }',
  fragmentShader: 'uniform vec3 top,mid,bot; varying vec3 vP; void main(){ float h=vP.y; vec3 c = h>0.08 ? mix(mid,top,smoothstep(0.08,0.6,h)) : mix(bot,mid,smoothstep(-0.05,0.08,h)); gl_FragColor=vec4(c,1.); }'
});
const sky = new THREE.Mesh(new THREE.SphereGeometry(2500, 32, 16), skyMat); scene.add(sky);

const hemi = new THREE.HemisphereLight('#dbe8ff', '#8a6a44', 0.85); scene.add(hemi);
const sun = new THREE.DirectionalLight('#fff1d6', 2.6);
sun.position.set(160, 220, 120); sun.castShadow = true;
sun.shadow.mapSize.set(2048, 2048);
Object.assign(sun.shadow.camera, { left: -230, right: 230, top: 230, bottom: -230, near: 10, far: 900 });
sun.shadow.bias = -0.0008; scene.add(sun); scene.add(sun.target);

// ---------------- arazi ----------------
const VW = 10;              // vadi tabanı yarı genişliği
const riverX = z => z < -70 ? 26 * Math.sin((z + 70) / 95) : 0;
function height(x, z) {
  const d = Math.abs(x - riverX(z)), up = sm(-50, -170, z);
  let plateau = lerp(27, 19, up) + 12 * fbm(x * 0.010 + 3, z * 0.010 + 7) + 5 * fbm(x * .04, z * .04, 3);
  const side = fbm(x * 0.008 + 11, z * 0.02 + 5, 3);
  plateau -= sm(0.40, 0.60, side) * up * 16;                       // yan vadiler (göl kolları)
  const vw = lerp(VW, 30, up), ww = lerp(42, 95, up);
  const wall = sm(vw, vw + ww - 10 + 10 * fbm(z * .01, 1, 2), d);
  let y = lerp(-0.6, plateau, Math.pow(wall, lerp(.85, 1.3, up)));
  const step = 3.2, q = y / step, fq = q - Math.floor(q);
  y = lerp(y, (Math.floor(q) + sm(.25, .75, fq)) * step, .5 * wall);   // tabakalı kalker basamakları
  y += (fbm(x * .18, z * .18, 3) - .5) * 1.8 * wall;
  if (Math.abs(z) < 60) y = Math.max(y, lerp(y, 27 + 6 * fbm(x * .05, z * .05, 2), sm(44, 60, d) * sm(60, 30, Math.abs(z))));
  return y;
}
const TX = 640, TZ = 1100, NX = 320, NZ = 550;
const tg = new THREE.PlaneGeometry(TX, TZ, NX, NZ); tg.rotateX(-Math.PI / 2); tg.translate(0, 0, -250);
{
  const p = tg.attributes.position, col = new Float32Array(p.count * 3), c = new THREE.Color();
  const cLow = new THREE.Color('#6f8a45'), cSoil = new THREE.Color('#b8925e'), cRock = new THREE.Color('#9c7650'),
    cTop = new THREE.Color('#c8ae82'), cDark = new THREE.Color('#6e5236'), cGrass = new THREE.Color('#9c9a5c');
  for (let i = 0; i < p.count; i++) { const x = p.getX(i), z = p.getZ(i); p.setY(i, height(x, z)); }
  tg.computeVertexNormals();
  const nr = tg.attributes.normal;
  for (let i = 0; i < p.count; i++) {
    const x = p.getX(i), z = p.getZ(i), y = p.getY(i), ny = nr.getY(i);
    const n = fbm(x * .07, z * .07, 3), d = Math.abs(x - riverX(z));
    c.copy(cTop).lerp(cRock, sm(.97, .8, ny));                       // dik yüzler kaya
    c.lerp(cDark, sm(.85, .55, ny) * .6);
    c.offsetHSL(0, 0, (Math.sin(y * 2.1) * .035));                    // yatay tabakalar
    if (y < 3 && d < 22) c.lerp(cLow, sm(3, .2, y) * .9);             // nehir kenarı yeşil
    c.lerp(cDark, Math.max(0, (n - .5)) * .8);
    if (y > 20 && ny > .9) c.lerp(cGrass, Math.max(0, fbm(x * .03, z * .03, 2) - .45) * 1.4); // plato bozkır
    c.offsetHSL(0, 0, (hash(x * 3.1, z * 2.7) - .5) * .05);
    col[i * 3] = c.r; col[i * 3 + 1] = c.g; col[i * 3 + 2] = c.b;
  }
  tg.setAttribute('color', new THREE.BufferAttribute(col, 3));
}
const terrain = new THREE.Mesh(tg, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: .95, metalness: 0, flatShading: false }));
terrain.receiveShadow = true; terrain.castShadow = true; scene.add(terrain);

// ---------------- su dokusu ----------------
function waterTex() {
  const cv = document.createElement('canvas'); cv.width = cv.height = 256; const g = cv.getContext('2d');
  g.fillStyle = '#2d7fa3'; g.fillRect(0, 0, 256, 256);
  for (let i = 0; i < 900; i++) { g.fillStyle = `rgba(255,255,255,${Math.random() * .12})`; g.fillRect(Math.random() * 256, Math.random() * 256, 6 + Math.random() * 16, 1.5); }
  const t = new THREE.CanvasTexture(cv); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.colorSpace = THREE.SRGBColorSpace; return t;
}
const wTex = waterTex();
const waterMat = (op = .92) => new THREE.MeshStandardMaterial({ map: wTex, color: '#7cc3e0', roughness: .12, metalness: .25, transparent: true, opacity: op });

// nehir şeridi (yukarı / orta / aşağı)
function riverStrip(z0, z1) {
  const n = Math.max(2, Math.round((z1 - z0) / 4)), pos = [], uv = [], idx = [];
  for (let i = 0; i <= n; i++) {
    const z = lerp(z0, z1, i / n), x = riverX(z);
    pos.push(x - VW - 2, 0.15, z, x + VW + 2, 0.15, z); uv.push(0, z / 20, 1, z / 20);
    if (i < n) { const a = i * 2; idx.push(a, a + 2, a + 1, a + 1, a + 2, a + 3); }
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx); g.computeVertexNormals(); return g;
}
const rMat = waterMat(.95); rMat.map = wTex.clone(); rMat.map.repeat.set(1, 1);
const rUp = new THREE.Mesh(riverStrip(-800, -48), rMat), rMid = new THREE.Mesh(riverStrip(-48, 48), rMat), rDn = new THREE.Mesh(riverStrip(48, 320), rMat);
scene.add(rUp, rMid, rDn);

// göl düzlemi
const lakeMat = waterMat(.95); lakeMat.map = wTex.clone(); lakeMat.map.repeat.set(30, 40);
const lake = new THREE.Mesh(new THREE.PlaneGeometry(640, 900).rotateX(-Math.PI / 2), lakeMat);
lake.receiveShadow = true; scene.add(lake);
const lakeClip = new THREE.Plane(new THREE.Vector3(0, 0, -1), 0); lakeMat.clippingPlanes = [lakeClip];

// ---------------- baraj gövdesi ----------------
const HD = 17;                  // 169 m → 17 birim
const CW = 1.6, SU = 2.2, SD = 1.9;   // kret genişliği, memba/mansap şevleri
const LEN = 150;
function prism(halfTop, su, sd, h, base = -2) {
  const s = new THREE.Shape();
  s.moveTo(-(halfTop + su * (h - base)), base); s.lineTo(halfTop + sd * (h - base), base);
  s.lineTo(halfTop, h); s.lineTo(-halfTop, h); s.closePath();
  const g = new THREE.ExtrudeGeometry(s, { depth: LEN, bevelEnabled: false, steps: 1 });
  g.translate(0, 0, -LEN / 2); g.rotateY(Math.PI / 2); // şekil x → dünya -z ; ekstrüzyon → dünya x
  return g;
}
function rockTex(base, dark, stripe) {
  const cv = document.createElement('canvas'); cv.width = cv.height = 512; const g = cv.getContext('2d');
  g.fillStyle = base; g.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 5000; i++) { const r = 1 + Math.random() * 5; g.fillStyle = Math.random() < .5 ? dark : 'rgba(255,255,255,.18)'; g.globalAlpha = .25 + Math.random() * .4; g.beginPath(); g.arc(Math.random() * 512, Math.random() * 512, r, 0, 7); g.fill(); }
  g.globalAlpha = 1;
  if (stripe) for (let y = 0; y < 512; y += 32) { g.fillStyle = 'rgba(0,0,0,.10)'; g.fillRect(0, y, 512, 3); }
  const t = new THREE.CanvasTexture(cv); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.colorSpace = THREE.SRGBColorSpace; t.repeat.set(.08, .08); return t;
}
const shellClip = new THREE.Plane(new THREE.Vector3(0, -1, 0), 0), coreClip = new THREE.Plane(new THREE.Vector3(0, -1, 0), 0);
const shellMat = new THREE.MeshStandardMaterial({ map: rockTex('#8d8a84', '#4c4a46', true), roughness: .95, clippingPlanes: [shellClip], clipShadows: true });
const coreMat = new THREE.MeshStandardMaterial({ map: rockTex('#6b4a2e', '#3a2515', false), roughness: 1, clippingPlanes: [coreClip], clipShadows: true });
const shell = new THREE.Mesh(prism(CW / 2, SU, SD, HD), shellMat); shell.castShadow = shell.receiveShadow = true; scene.add(shell);
const core = new THREE.Mesh(prism(0.5, 0.33, 0.33, HD + .05), coreMat); core.castShadow = true; scene.add(core);
// üst kapaklar (kesilen yüzeyi kapatır)
const capMatS = new THREE.MeshStandardMaterial({ map: rockTex('#9b958b', '#5d574f', false), roughness: 1 });
const capMatC = new THREE.MeshStandardMaterial({ color: '#5e3f24', roughness: 1 });
const capS = new THREE.Mesh(new THREE.BoxGeometry(LEN, .12, 1), capMatS); capS.receiveShadow = true; scene.add(capS);
const capC = new THREE.Mesh(new THREE.BoxGeometry(LEN, .14, 1), capMatC); scene.add(capC);
// yol / korkuluk (kret)
const crestRoad = new THREE.Mesh(new THREE.BoxGeometry(LEN, .25, CW * .9), new THREE.MeshStandardMaterial({ color: '#3a3a3c', roughness: .8 }));
crestRoad.position.y = HD + .12; scene.add(crestRoad);
function setDam(hs, hc) {
  shellClip.constant = hs; coreClip.constant = hc;
  shell.visible = hs > -1.9; core.visible = hc > -1.9;
  const wS = CW + (SU + SD) * (HD - hs);      // hs yüksekliğindeki genişlik
  capS.visible = hs > -1.9 && hs < HD - .02; capS.position.set(0, hs, ((SD - SU) * (HD - hs)) / 2); capS.scale.z = wS;
  const wC = 1 + .66 * (HD + .05 - hc);
  capC.visible = hc > -1.9 && hc > hs + .05 && hc < HD; capC.position.set(0, hc, 0); capC.scale.z = wC;
  crestRoad.visible = hs >= HD - .02;
}
// memba tarafı hangi z? şekilde -x = memba; rotateY(+90°) ile şekil x → dünya -z, yani memba = +z olur.
// Memba'yı -z (göl tarafı) yapmak için gövdeyi 180° çevir:
shell.rotation.y = core.rotation.y = Math.PI;
const UP_TOE = (h) => -(CW / 2 + SU * (HD - h));   // h kotunda memba yüzünün z'si

// ---------------- batardolar ----------------
const cofMat = new THREE.MeshStandardMaterial({ map: rockTex('#97836a', '#57483a', false), roughness: 1 });
const cofUp = new THREE.Mesh(prism(.8, 1.6, 1.6, 3.2, -1), cofMat); cofUp.position.z = -50; cofUp.rotation.y = Math.PI; cofUp.scale.x = .5;
const cofDn = new THREE.Mesh(prism(.8, 1.6, 1.6, 2.4, -1), cofMat); cofDn.position.z = 50; cofDn.scale.x = .5;
scene.add(cofUp, cofDn); cofUp.castShadow = cofDn.castShadow = true;

// ---------------- derivasyon tünelleri (röntgen) ----------------
function flowTex(col) {
  const cv = document.createElement('canvas'); cv.width = 256; cv.height = 32; const g = cv.getContext('2d');
  const gr = g.createLinearGradient(0, 0, 256, 0); gr.addColorStop(0, col); gr.addColorStop(.5, '#ffffff'); gr.addColorStop(1, col);
  g.fillStyle = col; g.fillRect(0, 0, 256, 32); g.fillStyle = gr; g.globalAlpha = .7; g.fillRect(90, 0, 70, 32);
  const t = new THREE.CanvasTexture(cv); t.wrapS = t.wrapT = THREE.RepeatWrapping; return t;
}
const tunTex = flowTex('#1fb6ff');
const tunMat = new THREE.MeshBasicMaterial({ map: tunTex, transparent: true, opacity: 0, depthTest: false, fog: false });
const tunnels = new THREE.Group(); scene.add(tunnels); tunnels.renderOrder = 10;
for (let k = 0; k < 3; k++) {
  const o = k * 3.2;
  const c = new THREE.CatmullRomCurve3([
    new THREE.Vector3(-8, 1.2, -78), new THREE.Vector3(-40 - o, 1.2 + k * .3, -55), new THREE.Vector3(-58 - o, 1.5, -20),
    new THREE.Vector3(-58 - o, 1.5, 20), new THREE.Vector3(-40 - o, 1.2, 55), new THREE.Vector3(-8, 1.0, 78)]);
  const m = new THREE.Mesh(new THREE.TubeGeometry(c, 160, 1.15, 12, false), tunMat); m.renderOrder = 10; tunnels.add(m);
}
tunTex.repeat.set(8, 1);
// tünel ağızları (beton halka)
const portalMat = new THREE.MeshStandardMaterial({ color: '#b9b5ad', roughness: .8 });
for (const [x, z] of [[-8, -78], [-8, 78]]) { const p = new THREE.Mesh(new THREE.TorusGeometry(3.4, .7, 8, 24, Math.PI), portalMat); p.position.set(x - 3, 0.3, z); p.rotation.y = Math.PI / 2; scene.add(p); }

// ---------------- santral binası + cebri borular + türbinler ----------------
const PH = new THREE.Group(); PH.position.set(4, 0, 44); scene.add(PH);
const phMat = new THREE.MeshStandardMaterial({ color: '#d7d2c8', roughness: .7, transparent: true, opacity: 1 });
const phBox = new THREE.Mesh(new THREE.BoxGeometry(34, 7, 11), phMat); phBox.position.y = 3.5; phBox.castShadow = phBox.receiveShadow = true; PH.add(phBox);
const roof = new THREE.Mesh(new THREE.BoxGeometry(35, .6, 12), new THREE.MeshStandardMaterial({ color: '#7d2f22', roughness: .6 })); roof.position.y = 7.3; PH.add(roof);
const turbines = [];
const turbMat = new THREE.MeshStandardMaterial({ color: '#f2c01a', emissive: '#7a5200', emissiveIntensity: .6, metalness: .6, roughness: .35, depthTest: false, transparent: true });
for (let i = 0; i < 8; i++) {
  const g = new THREE.Group(); g.position.set(-14.5 + i * 4.15, 2.2, 0);
  const hub = new THREE.Mesh(new THREE.CylinderGeometry(1.2, 1.2, 1.4, 20), turbMat); g.add(hub);
  for (let b = 0; b < 6; b++) { const bl = new THREE.Mesh(new THREE.BoxGeometry(1.9, .25, .5), turbMat); bl.rotation.y = b * Math.PI / 3; bl.position.y = -.6; g.add(bl); }
  const gen = new THREE.Mesh(new THREE.CylinderGeometry(1.5, 1.5, 1.6, 20), new THREE.MeshStandardMaterial({ color: '#2e6fd1', metalness: .5, roughness: .4, depthTest: false, transparent: true }));
  gen.position.y = 2; g.add(gen);
  g.traverse(o => o.renderOrder = 12);
  g.visible = false; PH.add(g); turbines.push(g);
}
const penTex = flowTex('#3fd0ff'); penTex.repeat.set(4, 1);
const penMat = new THREE.MeshBasicMaterial({ map: penTex, transparent: true, opacity: 0, depthTest: false, fog: false });
const pens = new THREE.Group(); scene.add(pens);
for (let i = 0; i < 8; i++) {
  const x = 4 - 14.5 + i * 4.15;
  const c = new THREE.CatmullRomCurve3([new THREE.Vector3(x, 9, -16), new THREE.Vector3(x, 7, -6), new THREE.Vector3(x, 3.2, 20), new THREE.Vector3(x, 2.2, 44)]);
  const m = new THREE.Mesh(new THREE.TubeGeometry(c, 60, .7, 10, false), penMat); m.renderOrder = 11; pens.add(m);
}
// santral çıkış suyu
const tail = new THREE.Mesh(new THREE.BoxGeometry(34, .2, 10), waterMat(.9)); tail.position.set(4, .2, 54); scene.add(tail);

// ---------------- dolusavak (sağ yamaç) ----------------
const spMat = new THREE.MeshStandardMaterial({ color: '#c9c5bd', roughness: .7 });
const spill = new THREE.Group(); scene.add(spill);
{
  const pts = []; for (let i = 0; i <= 20; i++) { const z = lerp(-14, 70, i / 20); pts.push(new THREE.Vector3(62, Math.max(height(62, z), 0) + 0.6, z)); }
  pts.forEach((p, i) => { if (i > 0) p.y = Math.min(p.y, pts[i - 1].y); });
  for (let i = 0; i < 20; i++) {
    const a = pts[i], b = pts[i + 1], len = a.distanceTo(b);
    const s = new THREE.Mesh(new THREE.BoxGeometry(14, .5, len + .2), spMat); s.position.copy(a).lerp(b, .5); s.lookAt(b); spill.add(s);
  }
}

// ---------------- kamyonlar ----------------
const truckG = new THREE.BoxGeometry(2.2, 1.1, 1.2), truckM = new THREE.MeshStandardMaterial({ color: '#f2b705', roughness: .6 });
const NT = 46, trucks = new THREE.InstancedMesh(truckG, truckM, NT); trucks.castShadow = true; scene.add(trucks);
const dummy = new THREE.Object3D();
const dustMat = new THREE.MeshBasicMaterial({ color: '#d9c4a0', transparent: true, opacity: .35, depthWrite: false });
const dust = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 8, 6), dustMat, NT); scene.add(dust);

// vinçler
const craneM = new THREE.MeshStandardMaterial({ color: '#e8a10e', roughness: .5 });
const cranes = new THREE.Group(); scene.add(cranes);
for (const [x, z, r] of [[2, 36, .6], [24, 37, -.9]]) {
  const c = new THREE.Group(); c.position.set(x, Math.max(0, height(x, z)), z);
  const mast = new THREE.Mesh(new THREE.BoxGeometry(.7, 16, .7), craneM); mast.position.y = 8; c.add(mast);
  const jib = new THREE.Mesh(new THREE.BoxGeometry(16, .5, .5), craneM); jib.position.set(4, 16, 0); jib.rotation.y = 0; c.add(jib);
  const cab = new THREE.Mesh(new THREE.BoxGeometry(1.2, 1, 1.2), new THREE.MeshStandardMaterial({ color: '#333' })); cab.position.y = 15.4; c.add(cab);
  c.userData.r = r; c.userData.jib = jib; cranes.add(c);
}

// ---------------- iletim hatları ----------------
const lines = new THREE.Group(); scene.add(lines);
const towerM = new THREE.MeshStandardMaterial({ color: '#8a9097', metalness: .6, roughness: .4 });
const towerPos = []; for (let i = 0; i < 7; i++) { const z = 70 + i * 34, x = 30 + i * 9; towerPos.push(new THREE.Vector3(x, height(x, z), z)); }
for (const p of towerPos) {
  const t = new THREE.Group(); t.position.copy(p);
  const leg = new THREE.Mesh(new THREE.CylinderGeometry(.35, 1.6, 12, 4), towerM); leg.position.y = 6; t.add(leg);
  const arm = new THREE.Mesh(new THREE.BoxGeometry(7, .35, .35), towerM); arm.position.y = 11; t.add(arm);
  lines.add(t);
}
const powTex = flowTex('#ff9d1a'); powTex.repeat.set(10, 1);
const powMat = new THREE.MeshBasicMaterial({ map: powTex, transparent: true, opacity: 0, fog: false });
for (const dx of [-3, 3]) {
  const pts = [new THREE.Vector3(4 + dx * .6, 7.5, 44), ...towerPos.map(p => new THREE.Vector3(p.x + dx, p.y + 11, p.z))];
  lines.add(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 200, .28, 6, false), powMat));
}

// ---------------- durum (zaman çizelgesi) ----------------
// her an için: baraj yüksekliği, çekirdek, su seviyesi, görünürlükler
function state(t) {
  const s = SEG.findIndex(([a, b]) => t < b); const i = s < 0 ? SEG.length - 1 : s;
  const oi = i === 0 ? 0 : (i <= HK ? -1 : i - HK);
  const [a, b] = SEG[i], u = clamp((t - a) / (b - a));
  const st = { i, u, hs: -2, hc: -2, lake: -1, midRiver: 1, cof: 0, tun: 0, pen: 0, ph: 0, turb: 0, roofOff: 0, trucks: 0, cranes: 0, pow: 0, spill: 0, year: 1983, bar: 0, tunClosed: 0 };
  const FIN = () => Object.assign(st, { hs: HD, hc: HD + .05, lake: 15.6, midRiver: 0, cof: 0, ph: 1, spill: 1, year: 2026 });
  st.oi = oi; st.map = oi < 0;
  switch (oi) {
    case -1: FIN(); break;
    case 0: FIN(); break;
    case 1: st.year = 1983; break;
    case 2: st.cof = sm(.05, .4, u); st.tun = sm(.15, .45, u); st.midRiver = 1 - sm(.55, .85, u); st.year = 1984; break;
    case 3: Object.assign(st, { cof: 1, tun: 1, midRiver: 0, hc: lerp(-2, 4.5, sm(.25, 1, u)), hs: lerp(-2, 1.2, sm(.4, 1, u)), year: 1985 }); break;
    case 4: Object.assign(st, { cof: 1, tun: .45, midRiver: 0, hs: lerp(1.2, 9, ease(u)), hc: lerp(4.5, 10, ease(u)), trucks: 1, year: Math.round(lerp(1985, 1987, u)) }); break;
    case 5: Object.assign(st, { cof: 1, tun: 0, midRiver: 0, hs: lerp(9, HD, ease(sm(0, .85, u))), hc: lerp(10, HD + .05, ease(sm(0, .8, u))), trucks: 1 - sm(.8, 1, u), cranes: sm(.3, 1, u), ph: sm(.4, 1, u), year: Math.round(lerp(1987, 1989, u)) }); break;
    case 6: Object.assign(st, { cof: 1, tun: 0, midRiver: 0, hs: HD, hc: HD + .05, cranes: 1, ph: 1, turb: 1, pen: 1, roofOff: 1, year: 1989 }); break;
    case 7: Object.assign(st, { cof: 1 - sm(.6, 1, u), tun: 1 - sm(.15, .4, u), tunClosed: sm(.1, .3, u), midRiver: 0, hs: HD, hc: HD + .05, ph: 1, lake: lerp(.2, 7, sm(.3, 1, u)), year: 1990 }); break;
    case 8: Object.assign(st, { hs: HD, hc: HD + .05, midRiver: 0, ph: 1, spill: 1, lake: lerp(7, 15.6, ease(u)), year: Math.round(lerp(1990, 1992, u)) }); break;
    case 9: FIN(); st.pow = sm(.05, .35, u); break;
    default: FIN(); st.pow = 1;
  }
  st.bar = clamp((st.hs + 2) / (HD + 2));
  if (i >= 1 && i <= 8) st.spill = Math.max(st.spill, i >= 6 ? 1 : 0);
  return st;
}

// ---------------- kamera ----------------
const V = (x, y, z) => new THREE.Vector3(x, y, z);
const CAM = [
  [V(40, 72, 195), V(0, 8, -60), V(18, 48, 122), V(0, 8, -30)],
  [V(0, 125, 265), V(0, 0, -40), V(15, 55, 140), V(0, 2, 0)],
  [V(-70, 125, 175), V(-30, 0, 0), V(-95, 95, 80), V(-30, 0, -10)],
  [V(26, 30, 96), V(0, 4, 0), V(-20, 32, 86), V(0, 5, 0)],
  [V(32, 38, 82), V(0, 7, 0), V(-26, 40, 72), V(0, 9, 0)],
  [V(0, 72, 172), V(0, 9, 0), V(34, 60, 120), V(0, 13, 0)],
  [V(22, 30, 112), V(4, 3, 44), V(-10, 38, 100), V(4, 3, 44)],
  [V(0, 72, -205), V(0, 6, -40), V(26, 60, -130), V(0, 9, -10)],
  [V(0, 320, 40), V(0, 0, -280), V(120, 210, 140), V(0, 0, -180)],
  [V(50, 40, 172), V(4, 7, 60), V(30, 92, 300), V(10, 10, 80)],
  [V(60, 86, 232), V(0, 10, -90), V(40, 76, 192), V(0, 10, -90)],
];
function setCam(st, t) {
  const c = CAM[Math.max(0, st.oi)], k = ease(st.u);
  camera.position.copy(c[0]).lerp(c[2], k);
  const tg = c[1].clone().lerp(c[3], k);
  camera.position.y += Math.sin(t * .7) * .4;
  camera.lookAt(tg);
}

// ---------------- metin ----------------
const $ = id => document.getElementById(id);
function setText(st, t) {
  const i = st.i, [a, b] = SEG[i]; const oi = st.oi;
  // altyazı: kelime kelime
  const words = CAP[i].split(' '), n = words.length;
  const p = clamp((t - a - .15) / Math.max(.5, (b - a) - .5));
  const k = Math.floor(p * n);
  const lo = Math.floor(k / 7) * 7, chunk = words.slice(lo, lo + 7);
  $('cap').firstChild.innerHTML = chunk.map((w, j) => (lo + j === Math.min(k, n - 1)) ? `<b>${w}</b>` : w).join(' ');
  $('title').innerHTML = i === 0 ? (CFG.ad || 'ATATÜRK BARAJI') + (CFG.yer ? `<div style="font-size:38px;font-weight:800;margin-top:8px">📍 ${CFG.yer}</div>` : '') : (oi === 1 && CFG.yer ? `<div style="font-size:38px;font-weight:800">📍 ${CFG.yer}</div>` : '');
  $('title').style.opacity = i === 0 ? 1 : (oi === 1 ? sm(SEG[i][0], SEG[i][0] + .4, t) : 0);
  const showYear = oi >= 1 && oi <= 8 && !(CFG.yil && CFG.yil.length > i && CFG.yil[i] === null && oi >= 2);
  if (CFG.yil && CFG.yil[i]) { const y = CFG.yil[i]; st.year = Math.round(lerp(y[0], y[1], st.u)); }
  $('year').textContent = showYear ? st.year : '';
  $('bar').style.opacity = showYear && oi >= 3 ? 1 : 0;
  $('bar').firstChild.style.width = (st.bar * 100).toFixed(1) + '%';
  $('barl').textContent = showYear && oi >= 3 ? `GÖVDE ${Math.round(clamp((st.hs + 2) / (HD + 2)) * (CFG.yukseklik || 169))} m` : '';
  const ch = CHIP[i], u = st.u;
  if (ch && u > .12) {
    const o = sm(.12, .25, u) * (1 - sm(.9, 1, u));
    let big = ch[0];
    if (oi === 5) big = Math.round(clamp((st.hs + 2) / (HD + 2)) * (CFG.yukseklik || 169)) + ' m';
    if (oi === 9 && !CFG.chip) big = Math.round(2400 * sm(.15, .7, u)).toLocaleString('tr-TR') + ' MW';
    $('chip').innerHTML = `<span style="transform:scale(${.85 + .15 * o})">${big}<small>${ch[1]}</small></span>`;
    $('chip').style.opacity = o;
  } else $('chip').style.opacity = 0;
  $('xray').textContent = (oi === 2 || oi === 6) ? '◉ KESİT GÖRÜNÜM' : (oi === 3 ? '◉ GÖVDE KESİTİ' : '');
  $('fade').style.opacity = sm(TOTAL_SEC - .9, TOTAL_SEC, t);   // başta karartma yok (Shorts ilk karesi parlak olmalı)
  // sahne geçişlerinde kısa beyaz flaş
  let f = 0; for (let j = 1; j < SEG.length; j++) f = Math.max(f, 1 - clamp(Math.abs(t - SEG[j][0]) / .12));
  $('flash').style.opacity = f * .35;
}

// ---------------- kare ----------------
function setFrame(fr) {
  const t = fr / FPS, st = state(Math.min(t, SEG[SEG.length - 1][1] - 1e-3));
  setDam(st.hs, st.hc);
  // nehir & göl
  rMid.visible = st.midRiver > .02; rMid.material.opacity = .95;
  rMid.scale.y = 1; rMid.position.y = st.midRiver > .02 ? 0 : -5;
  const L = st.lake;
  lake.visible = L > 0.25; lake.position.set(0, L, -450 + 0);
  lakeClip.normal.set(0, 0, -1); lakeClip.constant = UP_TOE(Math.max(L, -2)) + .3;   // z <= memba yüzü
  rMat.map.offset.y = -t * .35; lakeMat.map.offset.set(t * .004, t * .006);
  // batardolar
  cofUp.visible = cofDn.visible = st.cof > .01; cofUp.scale.y = cofDn.scale.y = Math.max(.01, st.cof);
  // tüneller
  tunMat.opacity = st.tun * .85; tunnels.visible = st.tun > .01; tunTex.offset.x = -t * 1.4;
  tunMat.color.set(st.tunClosed > .5 ? '#ff5a3c' : '#ffffff');
  // santral
  PH.visible = st.ph > .01; PH.scale.y = Math.max(.01, st.ph);
  roof.visible = st.roofOff < .5; phMat.opacity = st.roofOff ? .28 : 1; phMat.depthWrite = !st.roofOff;
  turbines.forEach((g, i) => { g.visible = st.turb > .5 && st.u > i * .07; g.rotation.y = t * 3 + i; });
  penMat.opacity = st.pen * .85; pens.visible = st.pen > .01; penTex.offset.x = -t * 1.2;
  tail.visible = st.ph > .9;
  spill.visible = st.spill > .5;
  cranes.visible = st.cranes > .02; cranes.children.forEach(c => { c.scale.y = Math.max(.01, st.cranes); c.rotation.y = c.userData.r + Math.sin(t * .4) * .5; });
  // kamyonlar
  trucks.visible = dust.visible = st.trucks > .02;
  if (trucks.visible) {
    const hs = Math.max(st.hs, -1.5), wS = CW + (SU + SD) * (HD - hs);
    for (let k = 0; k < NT; k++) {
      const lane = (k % 4) / 3 - .5, dir = k % 2 ? 1 : -1;
      let x = ((hash(k, 3) * 120 + dir * t * 9) % 120 + 120) % 120 - 60;
      const z = ((SD - SU) * (HD - hs)) / 2 + lane * wS * .7;
      dummy.position.set(x, hs + .6, z); dummy.rotation.set(0, dir > 0 ? 0 : Math.PI, 0); dummy.scale.setScalar(st.trucks); dummy.updateMatrix(); trucks.setMatrixAt(k, dummy.matrix);
      dummy.position.x -= dir * 1.8; dummy.position.y += .2; dummy.scale.setScalar(st.trucks * (.6 + .5 * hash(k, Math.floor(t * 6)))); dummy.updateMatrix(); dust.setMatrixAt(k, dummy.matrix);
    }
    trucks.instanceMatrix.needsUpdate = dust.instanceMatrix.needsUpdate = true;
  }
  // iletim
  lines.visible = st.pow > .01; powMat.opacity = st.pow; powTex.offset.x = -t * 2;
  // ışık: son sahnede altın saat
  const gold = st.oi >= 9 ? sm(0, 1, st.oi === 9 ? st.u : 1) : 0;
  sun.color.set('#fff1d6').lerp(new THREE.Color('#ffb36b'), gold * .8);
  sun.position.set(lerp(160, 260, gold), lerp(220, 110, gold), lerp(120, -60, gold));
  if (HK) {
    const hm = $('harita');
    if (st.map) { const [a0, b0] = SEG[st.i]; hm.style.opacity = st.i === 1 ? sm(a0, a0 + .3, t) : (st.i === HK ? 1 - sm(b0 - .3, b0, t) : 1); haritaCiz(CFG.harita, st.i, st.u); }
    else hm.style.opacity = 0;
  }
  setCam(st, t); setText(st, t);
  if (!OV) renderer.render(scene, camera);
}
if (HK) await haritaKur(document.getElementById('harita'));
window.setFrame = setFrame;
setFrame(0);
window.READY = true;
