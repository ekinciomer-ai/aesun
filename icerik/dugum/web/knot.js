import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';

const W = 1080, H = 1920, FPS = 30;
const R = 0.16;                 // halat yarıçapı (dünya birimi)
const LIFT = R * 1.05;          // üst/alt geçiş yüksekliği

// ---------- kontrol noktaları (tasarım koordinatı: x sağa, y aşağı, z kat) ----------
const P = [
  [500,-520,0],[500,120,0],[500,270,0],
  [485,345,0],[425,405,0],[410,500,0],[465,575,0],[565,570,0],[625,490,0],
  [610,385,0],[565,335,1],[505,312,1],[440,300,0],[360,340,0],
  [290,480,0],[285,700,0],[365,880,0],[520,935,0],[665,865,0],[705,720,0],
  [665,640,0],[605,600,-1],[575,520,0],[555,420,0],[545,330,1],[550,240,0],
  [535,175,-1],[500,155,-1],[455,170,-1],[430,225,0],[445,285,1],[470,350,1],
  [490,440,0],[510,540,-1],[520,600,-1],[525,700,0]];
const TIGHT = [
  [520,-520],[520,120],[520,300],
  [520,362],[482,395],[476,430],[500,456],[550,457],[582,432],
  [578,396],[552,376],[515,372],[470,392],[420,480],
  [330,620],[305,770],[365,910],[520,960],[670,890],[705,750],
  [650,590],[590,500],[566,452],[560,415],[560,374],[563,320],
  [556,274],[520,260],[484,274],[478,320],[486,362],[492,410],
  [497,452],[502,492],[506,535],[509,610]];
const PT = P.map((p, i) => [TIGHT[i][0], TIGHT[i][1], p[2]]);

const toW = (x, y, z) => new THREE.Vector3((x - 520) / 100, -(y - 420) / 100, R + z * LIFT);

// ---------- yardımcı: Catmull-Rom örnekleme + yay uzunluğu ----------
function sampleCurve(cps, perSeg = 24) {
  const v = cps.map(p => toW(p[0], p[1], p[2]));
  const c = new THREE.CatmullRomCurve3(v, false, 'centripetal');
  const n = (cps.length - 1) * perSeg;
  const pts = c.getSpacedPoints(n);
  const zl = [];
  // z katını (renk için) kontrol noktalarından doğrusal tahmin
  for (let i = 0; i <= n; i++) {
    const p = pts[i];
    zl.push((p.z - R) / LIFT);
  }
  const s = [0];
  for (let i = 1; i < pts.length; i++) s.push(s[i - 1] + pts[i].distanceTo(pts[i - 1]));
  return { pts, zl, s };
}

// ---------- halat dokusu (lif) ----------
function fiberTexture() {
  const c = document.createElement('canvas'); c.width = 256; c.height = 64;
  const g = c.getContext('2d');
  g.fillStyle = '#808080'; g.fillRect(0, 0, 256, 64);
  for (let i = 0; i < 900; i++) {
    const x = Math.random() * 256, y = Math.random() * 64, l = 6 + Math.random() * 18;
    const v = 90 + Math.random() * 120 | 0;
    g.strokeStyle = `rgb(${v},${v},${v})`; g.lineWidth = 0.6 + Math.random();
    g.beginPath(); g.moveTo(x, y); g.lineTo(x + l, y + l * 0.35); g.stroke();
  }
  const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; return t;
}
const FIB = fiberTexture();

// ---------- 3 damarlı burgulu halat geometrisi ----------
const C_MID = new THREE.Color('#e8631c'), C_UP = new THREE.Color('#ffc21f'), C_DN = new THREE.Color('#8c3a8c');
let TINT = 1.0;
function ropeGeometry(curve, smax) {
  const { pts, zl, s } = curve;
  let n = pts.length;
  for (let i = 0; i < pts.length; i++) if (s[i] > smax) { n = i + 1; break; }
  if (n < 3) return null;
  const P_ = pts.slice(0, n), S_ = s.slice(0, n), Z_ = zl.slice(0, n);
  if (S_[n - 1] > smax) { // ucu kırp
    const f = (smax - S_[n - 2]) / (S_[n - 1] - S_[n - 2]);
    P_[n - 1] = P_[n - 2].clone().lerp(P_[n - 1], f); S_[n - 1] = smax;
  }
  // paralel taşıma çerçevesi
  const T = [], N = [], B = [];
  for (let i = 0; i < n; i++) {
    const a = P_[Math.max(0, i - 1)], b = P_[Math.min(n - 1, i + 1)];
    T.push(b.clone().sub(a).normalize());
  }
  let n0 = new THREE.Vector3(0, 0, 1); n0.sub(T[0].clone().multiplyScalar(n0.dot(T[0]))).normalize();
  N.push(n0); B.push(T[0].clone().cross(n0));
  for (let i = 1; i < n; i++) {
    const nn = N[i - 1].clone().sub(T[i].clone().multiplyScalar(N[i - 1].dot(T[i]))).normalize();
    N.push(nn); B.push(T[i].clone().cross(nn));
  }
  const STR = 4, M = 10, rs0 = R * 0.6, off0 = R * 0.44, pitch = R * 7.0;
  const pos = [], nor = [], col = [], uv = [], idx = [];
  const tmp = new THREE.Vector3(), cc = new THREE.Color();
  for (let k = 0; k < STR; k++) {
    const base = pos.length / 3;
    for (let i = 0; i < n; i++) {
      const core = k === 3, rs = core ? R * 0.72 : rs0, off = core ? 0 : off0;
      const th = S_[i] / pitch * Math.PI * 2 + k * Math.PI * 2 / 3;
      const c = P_[i].clone().addScaledVector(N[i], Math.cos(th) * off).addScaledVector(B[i], Math.sin(th) * off);
      const z = Z_[i];
      cc.copy(C_MID);
      if (z > 0) cc.lerp(C_UP, Math.min(1, z) * TINT); else cc.lerp(C_DN, Math.min(1, -z) * TINT);
      const shade = k === 3 ? 0.55 : 0.92 + 0.08 * k / 2;
      // damar kendi ekseni etrafında hafif eğik: halka çerçevesi N,B döndürülmüş
      for (let j = 0; j <= M; j++) {
        const ph = j / M * Math.PI * 2;
        tmp.set(0, 0, 0).addScaledVector(N[i], Math.cos(ph + th)).addScaledVector(B[i], Math.sin(ph + th));
        // damarların birbirine bastığı yerde hafif yassılaşma
        const press = 1 - 0.18 * Math.max(0, -Math.cos(ph));
        pos.push(c.x + tmp.x * rs * press, c.y + tmp.y * rs * press, c.z + tmp.z * rs * press);
        nor.push(tmp.x, tmp.y, tmp.z);
        col.push(cc.r * shade, cc.g * shade, cc.b * shade);
        uv.push(S_[i] / (R * 2.2), j / M);
      }
    }
    for (let i = 0; i < n - 1; i++) for (let j = 0; j < M; j++) {
      const a = base + i * (M + 1) + j, b = a + M + 1;
      idx.push(a, b, a + 1, b, b + 1, a + 1);
    }
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3));
  g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3));
  g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
  g.setIndex(idx);
  return { g, end: P_[n - 1], endT: T[n - 1], start: P_[0] };
}

// ---------- sahne ----------
const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(1); renderer.setSize(W, H);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.05;
renderer.outputColorSpace = THREE.SRGBColorSpace;
document.getElementById('wrap').insertBefore(renderer.domElement, document.getElementById('wrap').firstChild);

const scene = new THREE.Scene();
{ const pm = new THREE.PMREMGenerator(renderer); scene.environment = pm.fromScene(new RoomEnvironment(), 0.04).texture; scene.environmentIntensity = 0.45; }
const camera = new THREE.PerspectiveCamera(34, W / H, 0.1, 200);

// ahşap masa dokusu
function woodTexture() {
  const c = document.createElement('canvas'); c.width = 1024; c.height = 2048;
  const g = c.getContext('2d');
  const planks = 5, pw = c.width / planks;
  for (let p = 0; p < planks; p++) {
    const hue = 26 + Math.random() * 6, lig = 30 + Math.random() * 8;
    g.fillStyle = `hsl(${hue},45%,${lig}%)`; g.fillRect(p * pw, 0, pw, c.height);
    for (let l = 0; l < 90; l++) {
      const x0 = p * pw + Math.random() * pw, a = 2 + Math.random() * 6, f = 0.002 + Math.random() * 0.004, ph = Math.random() * 6;
      g.strokeStyle = `hsla(${hue - 4},50%,${lig - 10 + Math.random() * 18}%,${0.15 + Math.random() * 0.3})`;
      g.lineWidth = 0.6 + Math.random() * 2.2; g.beginPath();
      for (let y = 0; y <= c.height; y += 16) { const x = x0 + Math.sin(y * f + ph) * a; y ? g.lineTo(x, y) : g.moveTo(x, y); }
      g.stroke();
    }
    for (let k = 0; k < 2; k++) { // budak
      const kx = p * pw + pw * (0.2 + Math.random() * 0.6), ky = Math.random() * c.height;
      for (let r = 26; r > 2; r -= 3) { g.strokeStyle = `hsla(${hue - 6},50%,${lig - 14}%,0.35)`; g.lineWidth = 1.5; g.beginPath(); g.ellipse(kx, ky, r * 0.6, r * 1.6, 0, 0, 7); g.stroke(); }
    }
    g.fillStyle = 'rgba(0,0,0,0.55)'; g.fillRect(p * pw - 2, 0, 4, c.height);
  }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
}
function grassTexture() {
  const c = document.createElement('canvas'); c.width = 1024; c.height = 2048; const g = c.getContext('2d');
  g.fillStyle = '#4f7a2e'; g.fillRect(0, 0, 1024, 2048);
  for (let i = 0; i < 26000; i++) { const x = Math.random()*1024, y = Math.random()*2048, l = 6+Math.random()*14;
    g.strokeStyle = `hsla(${85+Math.random()*25},${40+Math.random()*25}%,${22+Math.random()*28}%,0.8)`; g.lineWidth = 1+Math.random()*1.5;
    g.beginPath(); g.moveTo(x, y); g.lineTo(x+Math.random()*4-2, y-l); g.stroke(); }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
}
const WOOD = woodTexture(), GRASS = grassTexture();
const SKY = (() => { const c = document.createElement('canvas'); c.width = 4; c.height = 512; const g = c.getContext('2d');
  const gr = g.createLinearGradient(0, 0, 0, 512); gr.addColorStop(0, '#5f8fc4'); gr.addColorStop(1, '#d9e6f0'); g.fillStyle = gr; g.fillRect(0, 0, 4, 512);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; })();
const table = new THREE.Mesh(new THREE.PlaneGeometry(16, 32),
  new THREE.MeshStandardMaterial({ map: WOOD, roughness: 0.72, metalness: 0 }));
table.receiveShadow = true; table.position.set(0, -2, 0); scene.add(table);
const ropeG = new THREE.Group(); scene.add(ropeG);
function tiled(t, r) { const c = t.clone(); c.wrapS = c.wrapT = THREE.RepeatWrapping; c.repeat.set(r, r / 2); c.needsUpdate = true; return c; }
const WOOD_T = tiled(WOOD, 6), GRASS_T = tiled(GRASS, 10);
const ground = new THREE.Mesh(new THREE.PlaneGeometry(90, 90), new THREE.MeshStandardMaterial({ map: WOOD_T, roughness: 0.75 }));
ground.receiveShadow = true; ground.visible = false; scene.add(ground);
const FOGC = new THREE.Color('#d9e6f0');

scene.add(new THREE.HemisphereLight(0xfff4e0, 0x3a2614, 0.75));
const sun = new THREE.DirectionalLight(0xfff1dc, 2.6);
sun.position.set(-5, 6, 12); sun.castShadow = true;
sun.shadow.mapSize.set(2048, 2048); sun.shadow.radius = 6; sun.shadow.bias = -0.0004;
Object.assign(sun.shadow.camera, { left: -9, right: 9, top: 9, bottom: -9, near: 1, far: 40 });
sun.target.position.set(0, -2, 0); scene.add(sun); scene.add(sun.target);
const fill = new THREE.DirectionalLight(0xc8dcff, 0.5); fill.position.set(6, -4, 6); scene.add(fill);

const ropeMat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.82, metalness: 0, bumpMap: FIB, bumpScale: 2.5 });
const rope = new THREE.Mesh(new THREE.BufferGeometry(), ropeMat);
rope.castShadow = true; rope.receiveShadow = true; ropeG.add(rope);
// uç bandı (whipping)
const tape = new THREE.Mesh(new THREE.CylinderGeometry(R * 1.03, R * 1.03, R * 1.6, 24),
  new THREE.MeshStandardMaterial({ color: 0x1f4fbf, roughness: 0.45 }));
tape.castShadow = true; ropeG.add(tape);
const capM = new THREE.Mesh(new THREE.SphereGeometry(R * 0.98, 20, 12),
  new THREE.MeshStandardMaterial({ color: 0xd9581a, roughness: 0.9 }));
ropeG.add(capM);

// ---------- kullanım sahnesi nesneleri ----------
const props = new THREE.Group(); scene.add(props);
function bollard() {
  const g = new THREE.Group(), m = new THREE.MeshStandardMaterial({ color: 0x4a5058, roughness: 0.45, metalness: 0.55 });
  const post = new THREE.Mesh(new THREE.CylinderGeometry(0.55, 0.62, 1.6, 40), m);
  const cap = new THREE.Mesh(new THREE.CylinderGeometry(0.8, 0.7, 0.3, 40), m);
  const base = new THREE.Mesh(new THREE.CylinderGeometry(0.95, 1.0, 0.18, 40), m);
  post.position.y = 0.8; cap.position.y = 1.65; base.position.y = 0.09;
  [post, cap, base].forEach(o => { o.castShadow = o.receiveShadow = true; g.add(o); });
  g.rotation.x = Math.PI / 2; return g;
}
function barkTexture() {
  const c = document.createElement('canvas'); c.width = 512; c.height = 1024; const x = c.getContext('2d');
  x.fillStyle = '#6b4a30'; x.fillRect(0, 0, 512, 1024);
  for (let i = 0; i < 500; i++) { const xx = Math.random()*512; x.strokeStyle = `rgba(${30+Math.random()*50|0},${20+Math.random()*30|0},10,${0.4+Math.random()*0.5})`;
    x.lineWidth = 2+Math.random()*7; x.beginPath(); x.moveTo(xx, Math.random()*1024); x.lineTo(xx+Math.random()*10-5, Math.random()*1024); x.stroke(); }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(2, 1); return t;
}
function trunk() {
  const t = barkTexture();
  const m = new THREE.Mesh(new THREE.CylinderGeometry(0.9, 1.15, 7, 48), new THREE.MeshStandardMaterial({ map: t, bumpMap: t, bumpScale: 6, roughness: 0.95 }));
  m.castShadow = m.receiveShadow = true; m.rotation.x = Math.PI / 2; m.position.z = 3.5; return m;
}
function ring() {
  const g = new THREE.Group(), steel = new THREE.MeshStandardMaterial({ color: 0xb8bcc4, roughness: 0.28, metalness: 1.0 });
  const eye = new THREE.Mesh(new THREE.TorusGeometry(0.5, 0.11, 24, 64), steel); eye.rotation.y = Math.PI / 2;
  const shank = new THREE.Mesh(new THREE.CylinderGeometry(0.1, 0.1, 1.6, 20), steel); shank.rotation.x = Math.PI / 2; shank.position.z = -1.3;
  const cm = new THREE.MeshStandardMaterial({ map: WOOD, roughness: 0.8 });
  const crate = new THREE.Mesh(new THREE.BoxGeometry(2.6, 2.0, 1.8), cm); crate.position.z = -3.0;
  const hookPlate = new THREE.Mesh(new THREE.BoxGeometry(0.8, 0.8, 0.12), steel); hookPlate.position.z = -2.06;
  [eye, shank, crate, hookPlate].forEach(o => { o.castShadow = o.receiveShadow = true; g.add(o); });
  return g;
}
const PROPS = [bollard(), trunk(), ring()];
const LOOPC = toW(505, 720, 0); LOOPC.z = 0;
PROPS.forEach(p => { p.position.x = LOOPC.x; p.position.y = LOOPC.y; p.visible = false; props.add(p); });
// kaldırma sahnesi: halat dikey düzlemde, ilmeğin alt ucu halkadan geçer
const BOT = toW(520, 960, 0); BOT.z = 0;

// ---------- zaman çizelgesi ----------
const STEPS = [
  [2, 12, '1. Halatta küçük bir ilmek yap'],
  [12, 20, '2. Ucu sarkıt, büyük ilmeği oluştur'],
  [20, 25, '3. Ucu küçük ilmeğe alttan sok'],
  [25, 29, '4. Ana halatın arkasından dolaştır'],
  [29, 35, '5. Aynı delikten geri indir'],
];
const USAGE = [
  [0, 'Tekneyi iskele babasına bağlamak'],
  [1, 'Ağaca, direğe sabitlemek'],
  [2, 'Halkaya, kancaya yük bağlamak'],
];
const LOOSE = sampleCurve(P);
const sAt = i => LOOSE.s[Math.min(i * 24, LOOSE.s.length - 1)];
const TL = [];
const push = (n, f) => { for (let i = 0; i < n; i++) TL.push(f(i, n)); };
const ease = u => u * u * (3 - 2 * u);
const D = window.DUR || [2, 3, 3, 3, 3, 3, 1.8, 2.5, 3, 3, 3];
const fr = sec => Math.max(2, Math.round(sec * FPS));
push(fr(D[0]), (i, n) => ({ k: 'title', u: i / n, smax: sAt(2) }));
STEPS.forEach((st, j) => {
  const n = fr(D[1 + j]), m = Math.round(n * 0.85);
  push(m, (i, mm) => ({ k: 'step', j, u: i / (mm - 1), smax: sAt(st[0]) + (sAt(st[1]) - sAt(st[0])) * ease(i / (mm - 1)) }));
  push(n - m, () => ({ k: 'step', j, u: 1, smax: sAt(st[1]) }));
});
push(fr(D[6]), (i, n) => ({ k: 'tight', u: ease(Math.min(1, i / (n * 0.8))) }));
push(fr(D[7]), (i, n) => ({ k: 'end', u: i / (n - 1) }));
USAGE.forEach((us, j) => push(fr(D[8 + j]), (i, n) => ({ k: 'usage', j, u: i / (n - 1) })));
window.TOTAL = TL.length;

function lerpCP(a, b, u) { return a.map((p, i) => [p[0] + (b[i][0] - p[0]) * u, p[1] + (b[i][1] - p[1]) * u, p[2]]); }
const $ = id => document.getElementById(id);
function setText(t, sub, cap, ok, dots, legend) {
  $('title').textContent = t; $('sub').textContent = sub;
  $('cap').innerHTML = cap ? `<span class="${ok ? 'ok' : ''}">${cap}</span>` : '';
  $('dots').innerHTML = dots ? Array.from({ length: dots[1] }, (_, i) => `<b class="${i <= dots[0] ? 'on' : ''}"></b>`).join('') : '';
  $('legend').style.display = legend ? 'block' : 'none';
}
function setRope(curve, smax) {
  const r = ropeGeometry(curve, smax);
  if (!r) return;
  rope.geometry.dispose(); rope.geometry = r.g;
  tape.position.copy(r.end).addScaledVector(r.endT, -R * 0.8);
  tape.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), r.endT);
  capM.position.copy(r.end);
}
function cam(px, py, pz, tx, ty, tz) { camera.up.set(0, 1, 0); camera.position.set(px, py, pz); camera.lookAt(tx, ty, tz); }

window.setFrame = function (f) {
  const F = TL[Math.min(f, TL.length - 1)];
  $('fade').style.opacity = 0;
  PROPS.forEach(p => p.visible = false);
  TINT = 1.0; table.visible = true; ground.visible = false; scene.fog = null; table.material.map = WOOD; ropeG.rotation.set(0, 0, 0); ropeG.position.set(0, 0, 0);
  scene.background = F.k === 'usage' && USAGE[F.j][0] === 2 ? SKY : null;
  if (F.k === 'title') {
    TINT = 0.0;
    setRope(sampleCurve(PT), 1e9);
    const t = f / FPS;
    cam(Math.sin(t * 0.35) * 2.2, -6.5 + t * 0.25, 11.5 - t * 0.35, 0.1, -1.2, 0);
    setText('İZBARÇO DÜĞÜMÜ', 'Kaymayan sabit ilmek', '', false, null, false);
    renderer.render(scene, camera); return true;
  }
  if (F.k === 'step') {
    setRope(LOOSE, F.smax);
    const t = f / FPS;
    cam(0.3 + Math.sin(t * 0.25) * 0.6, -2.0 - 7.5, 16.5, 0.1, -1.4, 0);
    if (F.k === 'title') setText('İZBARÇO DÜĞÜMÜ', 'Kaymayan sabit ilmek', '', false, null, false);
    else setText('İZBARÇO DÜĞÜMÜ', '', STEPS[F.j][2], false, [F.j, 5], true);
  } else if (F.k === 'tight' || F.k === 'end') {
    const u = F.k === 'tight' ? F.u : 1;
    setRope(sampleCurve(lerpCP(P, PT, u)), 1e9);
    const z = F.k === 'end' ? ease(Math.min(1, F.u / 0.5)) : 0;
    const t = f / FPS;
    cam(0.3 + Math.sin(t * 0.25) * 0.6 - z * 0.3, -9.5 + z * 3.6, 16.5 - z * 5.0, 0.1, -1.4 + z * 0.6, 0);
    if (F.k === 'tight') setText('İZBARÇO DÜĞÜMÜ', '', 'Uçlardan çekip sıkıştır', false, null, true);
    else setText('İZBARÇO DÜĞÜMÜ', '', 'Bitmiş hali: kaymayan ilmek', true, null, true);
  } else if (F.k === 'usage') {
    TINT = 0.0;
    setRope(sampleCurve(PT), 1e9);
    const j = USAGE[F.j][0], pr = PROPS[j]; pr.visible = true;
    setText('NEREDE KULLANILIR?', 'İzbarço düğümü', USAGE[F.j][1], false, [F.j, 3], false);
    if (j < 2) {
      table.visible = false; ground.visible = true; ground.material.map = j === 0 ? WOOD_T : GRASS_T; ground.material.needsUpdate = true;
      scene.background = SKY; scene.fog = new THREE.Fog(FOGC, 16, 42);
      ropeG.rotation.set(0, 0, 0); ropeG.position.set(0, 0, 0.75);
      const a = -0.45 + F.u * 0.6;
      camera.up.set(0, 0, 1); camera.position.set(Math.sin(a) * 8.0, 10.5, 6.6); camera.lookAt(-0.1, -1.8, 0.7);
    } else {
      table.visible = false;
      ropeG.rotation.set(Math.PI / 2, 0, 0);              // y -> z (dikey)
      ropeG.position.set(0, 0, 0);
      // ilmek alt ucu dünya konumu: (BOT.x, 0, BOT.y) ; halkayı oraya koy
      pr.position.set(BOT.x, 0, BOT.y - R * 0.2); pr.rotation.set(0, 0, 0);
      const a = -0.5 + F.u * 0.6;
      camera.up.set(0, 0, 1); camera.position.set(Math.sin(a) * 24, -Math.cos(a) * 24, -2.6); camera.lookAt(0, 0, -3.7);
    }
    if (F.u < 0.12) $('fade').style.opacity = 1 - F.u / 0.12;
  }
  renderer.render(scene, camera);
  return true;
};
window.READY = true;
