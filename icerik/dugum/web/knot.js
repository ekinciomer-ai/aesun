import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';

const W = 1080, H = 1920, FPS = 30;
const R = 0.16;                 // halat yarıçapı (dünya birimi)
const LIFT = R * 1.05;          // üst/alt geçiş yüksekliği

// ---------- kontrol noktaları (tasarım koordinatı: x sağa, y aşağı, z kat) ----------
const KN = (await import('./knots/' + (new URLSearchParams(location.search).get('k') || 'izbarco') + '.js')).default;
const P = KN.P, TIGHT = KN.TIGHT;
const PT = KN.world ? TIGHT : P.map((p, i) => [TIGHT[i][0], TIGHT[i][1], p[2]]);

const toW = (x, y, z) => new THREE.Vector3((x - 520) / 100, -(y - 420) / 100, R + z * LIFT);

// ---------- yardımcı: Catmull-Rom örnekleme + yay uzunluğu ----------
function sampleCurve(cps, perSeg = 24) {
  if (KN.world) {
    const c = new THREE.CatmullRomCurve3(cps.map(p => new THREE.Vector3(p[0], p[1], p[2])), false, 'catmullrom', 0.5);
    const n = (cps.length - 1) * perSeg, pts = c.getPoints(n), zl = [];
    for (let i = 0; i <= n; i++) { const f = i / perSeg, a = Math.floor(f), b = Math.min(cps.length - 1, a + 1), u = f - a; zl.push(cps[a][3] * (1 - u) + cps[b][3] * u); }
    const s = [0];
    for (let i = 1; i < pts.length; i++) s.push(s[i - 1] + pts[i].distanceTo(pts[i - 1]));
    return { pts, zl, s };
  }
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
  return { g, end: P_[n - 1], endT: T[n - 1], start: P_[0], startT: T[0] };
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
const tape2 = tape.clone(); ropeG.add(tape2);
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
function pulley() {
  const g = new THREE.Group(), steel = new THREE.MeshStandardMaterial({ color: 0xb8bcc4, roughness: 0.3, metalness: 1.0 });
  const body = new THREE.MeshStandardMaterial({ color: 0x2f6fb3, roughness: 0.45, metalness: 0.3 });
  const wheel = new THREE.Mesh(new THREE.CylinderGeometry(0.75, 0.75, 0.36, 48), new THREE.MeshStandardMaterial({ color: 0x222428, roughness: 0.5, metalness: 0.6 }));
  wheel.rotation.z = Math.PI / 2; // eksen x boyunca, tekerlek yz düzleminde değil: halat x-z düzleminde iner
  wheel.rotation.set(0, 0, 0); wheel.rotation.x = Math.PI / 2; // eksen y (kameraya doğru)
  const s1 = new THREE.Mesh(new THREE.BoxGeometry(0.26, 0.07, 2.1), body); s1.position.set(0, 0.25, 0.45);
  const s2 = s1.clone(); s2.position.y = -0.25;
  const axle = new THREE.Mesh(new THREE.CylinderGeometry(0.12, 0.12, 0.7, 20), steel);
  const hook = new THREE.Mesh(new THREE.TorusGeometry(0.32, 0.08, 16, 40), steel); hook.position.z = 1.35; hook.rotation.y = Math.PI / 2;
  [wheel, s1, s2, axle, hook].forEach(o => { o.castShadow = o.receiveShadow = true; g.add(o); });
  return g;
}
function plate() {
  const g = new THREE.Group();
  const m = new THREE.MeshStandardMaterial({ map: WOOD, roughness: 0.75 });
  const b = new THREE.Mesh(new THREE.BoxGeometry(5.0, 3.0, 0.45), m);
  const hole = new THREE.Mesh(new THREE.CylinderGeometry(0.26, 0.26, 0.47, 32), new THREE.MeshStandardMaterial({ color: 0x120a05, roughness: 1 }));
  hole.rotation.x = Math.PI / 2;
  [b, hole].forEach(o => { o.castShadow = o.receiveShadow = true; g.add(o); });
  return g;
}
function fairlead() {
  const g = new THREE.Group(), steel = new THREE.MeshStandardMaterial({ color: 0xc9a227, roughness: 0.25, metalness: 1.0 });
  const r = new THREE.Mesh(new THREE.TorusGeometry(0.34, 0.09, 20, 48), steel);
  const base = new THREE.Mesh(new THREE.BoxGeometry(1.4, 0.3, 0.12), steel); base.position.set(0, 0.0, 0); base.rotation.x = 0;
  const post = new THREE.Mesh(new THREE.CylinderGeometry(0.07, 0.07, 1.0, 12), steel); post.position.x = -0.75; post.rotation.z = Math.PI / 2;
  const wall = new THREE.Mesh(new THREE.BoxGeometry(0.4, 3.5, 6), new THREE.MeshStandardMaterial({ color: 0xf2f2ee, roughness: 0.6 })); wall.position.x = -1.45;
  [r, post, wall].forEach(o => { o.castShadow = o.receiveShadow = true; g.add(o); });
  return g;
}
function woodPost(h) {
  const t = barkTexture();
  const m = new THREE.Mesh(new THREE.CylinderGeometry(0.42, 0.44, h, 40), new THREE.MeshStandardMaterial({ map: t, bumpMap: t, bumpScale: 3, roughness: 0.9 }));
  m.rotation.x = Math.PI / 2; m.position.z = h / 2; m.castShadow = m.receiveShadow = true; return m;
}
function stakeScene() {
  const g = new THREE.Group(); g.add(woodPost(3.4));
  const tent = new THREE.Mesh(new THREE.CylinderGeometry(1.6, 1.6, 4.5, 3, 1, false), new THREE.MeshStandardMaterial({ color: 0xe8792a, roughness: 0.8 }));
  tent.position.set(4.2, 5.0, 0.8); tent.castShadow = true; g.add(tent);
  return g;
}
function fenceScene() {
  const g = new THREE.Group(); g.add(woodPost(3.0));
  const wm = new THREE.MeshStandardMaterial({ map: WOOD, roughness: 0.8 });
  for (const [x] of [[-4], [4]]) { const p = woodPost(3.0); p.position.x = x; p.position.y = 1.5; g.add(p); }
  for (const z of [1.0, 2.4]) { const r = new THREE.Mesh(new THREE.BoxGeometry(9, 0.18, 0.32), wm); r.position.set(0, 1.9, z); r.castShadow = true; g.add(r); }
  return g;
}
function mooringScene() {
  const g = new THREE.Group(), m = new THREE.MeshStandardMaterial({ color: 0x3a3f46, roughness: 0.42, metalness: 0.6 });
  const post = new THREE.Mesh(new THREE.CylinderGeometry(0.42, 0.5, 2.9, 40), m); post.rotation.x = Math.PI / 2; post.position.z = 1.45;
  const cap = new THREE.Mesh(new THREE.CylinderGeometry(0.62, 0.5, 0.3, 40), m); cap.rotation.x = Math.PI / 2; cap.position.z = 3.0;
  [post, cap].forEach(o => { o.castShadow = o.receiveShadow = true; g.add(o); });
  const water = new THREE.Mesh(new THREE.PlaneGeometry(60, 30), new THREE.MeshStandardMaterial({ color: 0x2f6f8f, roughness: 0.15, metalness: 0.2 }));
  water.position.set(0, 18, -0.6); g.add(water);
  return g;
}
function bundle(kind) {
  const g = new THREE.Group(), Rb = 1.4, Lb = 5.2;
  if (kind === 'logs') {
    const bark = barkTexture(), end = new THREE.MeshStandardMaterial({ color: 0xc8a06a, roughness: 0.9 });
    const side = new THREE.MeshStandardMaterial({ map: bark, bumpMap: bark, bumpScale: 3, roughness: 0.95 });
    const r = 0.36;
    for (let a = 0; a < 3; a++) for (let i = -3; i <= 3; i++) {
      const y0 = -0.95 + a * 0.62, x0 = i * 0.68 * 0.62 + (a % 2) * 0.2; if (x0 * x0 + (y0) ** 2 > (Rb - r) ** 2) continue;
      const m = new THREE.Mesh(new THREE.CylinderGeometry(r, r, Lb - Math.random() * 0.6, 20), [side, end, end]);
      m.position.set(x0, 0, Rb + y0); m.castShadow = m.receiveShadow = true; g.add(m);
    }
    const core = new THREE.Mesh(new THREE.CylinderGeometry(Rb - 0.12, Rb - 0.12, Lb - 0.9, 32), side); core.position.z = Rb; core.receiveShadow = true; g.add(core);
  } else {
    const m = new THREE.Mesh(new THREE.CylinderGeometry(Rb, Rb, Lb, 48),
      new THREE.MeshStandardMaterial(kind === 'mat' ? { color: 0x2f6fb3, roughness: 0.85 } : { color: 0xf2efe6, roughness: 0.7 }));
    m.position.z = Rb; m.castShadow = m.receiveShadow = true; g.add(m);
    const sp = new THREE.Mesh(new THREE.TorusGeometry(Rb * 0.55, 0.04, 8, 48), new THREE.MeshStandardMaterial({ color: kind === 'mat' ? 0x1d4f86 : 0xcfcabc }));
    sp.rotation.x = Math.PI / 2; sp.position.set(0, Lb / 2 + 0.01, Rb); g.add(sp);
  }
  return g;
}
function box() {
  const c = document.createElement('canvas'); c.width = 512; c.height = 512; const x = c.getContext('2d');
  x.fillStyle = '#b98a55'; x.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 1400; i++) { x.fillStyle = `rgba(${90 + Math.random() * 60 | 0},${60 + Math.random() * 40 | 0},30,0.18)`; x.fillRect(Math.random() * 512, Math.random() * 512, 2 + Math.random() * 6, 1); }
  x.fillStyle = 'rgba(230,215,180,0.55)'; x.fillRect(226, 0, 60, 512);  // bant
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
  const m = new THREE.Mesh(new THREE.BoxGeometry(4.9, 5.4, 1.3), new THREE.MeshStandardMaterial({ map: t, roughness: 0.85 }));
  m.position.z = 0.65; m.castShadow = m.receiveShadow = true;
  const g = new THREE.Group(); g.add(m); return g;
}
function bohca() {
  const c = document.createElement('canvas'); c.width = 512; c.height = 512; const x = c.getContext('2d');
  x.fillStyle = '#8e1f2b'; x.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 16; i++) for (let j = 0; j < 16; j++) { x.fillStyle = (i + j) % 2 ? '#d9b35a' : '#f1e6cf'; x.beginPath(); x.arc(i * 32 + 16, j * 32 + 16, 6, 0, 7); x.fill(); }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
  const geo = new THREE.BoxGeometry(4.9, 5.4, 1.3, 12, 12, 4); const p = geo.attributes.position;
  for (let i = 0; i < p.count; i++) { const z = p.getZ(i); if (z > 0) { const f = 1 - 0.05 * ((p.getX(i) / 2.45) ** 2 + (p.getY(i) / 2.7) ** 2); p.setZ(i, z * f); } }
  geo.computeVertexNormals();
  const m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ map: t, roughness: 0.95 })); m.position.z = 0.65; m.castShadow = m.receiveShadow = true;
  const g = new THREE.Group(); g.add(m); return g;
}
function books() {
  const g = new THREE.Group(), cols = [0x2f5d8a, 0xb8432f, 0x3f7a4a, 0xd9a441, 0x5b3f78];
  for (let i = 0; i < 5; i++) {
    const w = 4.9 - Math.random() * 0.4, d = 5.4 - Math.random() * 0.5;
    const b = new THREE.Mesh(new THREE.BoxGeometry(w, d, 0.25), [new THREE.MeshStandardMaterial({ color: 0xf3eee0, roughness: 0.9 }), new THREE.MeshStandardMaterial({ color: cols[i], roughness: 0.6 })].map((m, j) => m)[1]);
    b.position.set((Math.random() - 0.5) * 0.15, (Math.random() - 0.5) * 0.15, 0.13 + i * 0.26); b.rotation.z = (Math.random() - 0.5) * 0.04;
    b.castShadow = b.receiveShadow = true; g.add(b);
  }
  return g;
}
function weave(base, line, n = 90) {
  const c = document.createElement('canvas'); c.width = 512; c.height = 512; const x = c.getContext('2d');
  x.fillStyle = base; x.fillRect(0, 0, 512, 512);
  const s = 512 / n;
  for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) {
    x.fillStyle = `rgba(${line},${0.18 + Math.random() * 0.25})`;
    if ((i + j) % 2) x.fillRect(i * s, j * s + 1, s - 1, s * 0.5); else x.fillRect(i * s + 1, j * s, s * 0.5, s - 1);
  }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(3, 2); return t;
}
function sackLike(kind) {
  const prof = [[0.0, 0], [1.55, 0.02], [1.75, 0.25], [1.7, 0.75], [1.25, 1.0], [0.6, 1.12], [0.44, 1.25], [0.42, 1.8], [0.44, 2.35],
                [0.62, 2.55], [0.78, 2.8], [0.7, 3.0], [0.4, 3.05]].map(p => new THREE.Vector2(p[0], p[1]));
  const geo = new THREE.LatheGeometry(prof, 64), pos = geo.attributes.position;
  for (let i = 0; i < pos.count; i++) {  // kırışıklık
    const x = pos.getX(i), y = pos.getY(i), z = pos.getZ(i), a = Math.atan2(z, x);
    const w = (y > 2.3 ? 0.09 * Math.sin(a * 14) : y < 1.15 ? 0.04 * Math.sin(a * 7 + y * 3) : 0.02 * Math.sin(a * 18));
    const r = Math.hypot(x, z); if (r > 0.01) { pos.setX(i, x * (1 + w / r * r)); pos.setZ(i, z * (1 + w / r * r)); }
  }
  geo.computeVertexNormals();
  const tex = kind === 'sack' ? weave('#a8835a', '70,48,25') : weave('#e8dfcc', '150,130,100', 140);
  const m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ map: tex, bumpMap: tex, bumpScale: 2, roughness: 0.95, side: THREE.DoubleSide }));
  m.rotation.x = Math.PI / 2; m.castShadow = m.receiveShadow = true;
  const g = new THREE.Group(); g.add(m);
  if (kind === 'clothbag') { g.scale.set(0.9, 0.9, 1); m.material.color = new THREE.Color(0xf2ece0); }
  return g;
}
function hose() {
  const g = new THREE.Group();
  const steel = new THREE.MeshStandardMaterial({ color: 0xb9bdc4, roughness: 0.3, metalness: 1 });
  const pipe = new THREE.Mesh(new THREE.CylinderGeometry(0.3, 0.3, 1.4, 32), steel); pipe.rotation.x = Math.PI / 2; pipe.position.z = 0.7;
  const tap = new THREE.Mesh(new THREE.BoxGeometry(0.9, 0.9, 0.5), steel); tap.position.z = 0.25;
  const hm = new THREE.MeshStandardMaterial({ color: 0x2f8f3a, roughness: 0.45 });
  const h = new THREE.Mesh(new THREE.CylinderGeometry(0.42, 0.42, 2.6, 40), hm); h.rotation.x = Math.PI / 2; h.position.z = 2.25;
  const curve = new THREE.CatmullRomCurve3([new THREE.Vector3(0, 0, 3.5), new THREE.Vector3(0, 0.4, 4.6), new THREE.Vector3(0, 2.5, 5.0), new THREE.Vector3(0, 6, 4.4)]);
  const h2 = new THREE.Mesh(new THREE.TubeGeometry(curve, 40, 0.42, 24), hm);
  [pipe, tap, h, h2].forEach(o => { o.castShadow = o.receiveShadow = true; g.add(o); });
  return g;
}
function treeScene() {
  const g = new THREE.Group(); const p = woodPost(7.5); p.scale.set(1.0, 1.0, 1); g.add(p);
  for (const [dx, dy, dz, r] of [[0, 0.3, 7.6, 2.4], [-1.4, 0.8, 7.0, 1.7], [1.5, 0.5, 6.9, 1.8]]) {
    const c = new THREE.Mesh(new THREE.SphereGeometry(r, 24, 16), new THREE.MeshStandardMaterial({ color: 0x3f7a35, roughness: 0.9 }));
    c.position.set(dx, dy, dz); c.castShadow = true; c.userData.yaprak = true; g.add(c);
  }
  // hamak: soldan gelen halatın ucunda kumaş
  const cloth = new THREE.Mesh(new THREE.CylinderGeometry(1.1, 1.1, 5.5, 32, 1, true, Math.PI * 0.15, Math.PI * 0.7),
    new THREE.MeshStandardMaterial({ color: 0xd9643a, roughness: 0.85, side: THREE.DoubleSide }));
  cloth.rotation.z = Math.PI / 2; cloth.position.set(-11.5, -0.95, 1.9); cloth.castShadow = true; g.add(cloth);
  return g;
}

function direkProp(r, h) {
  const t = barkTexture();
  const m = new THREE.Mesh(new THREE.CylinderGeometry(r, r * 1.04, h, 48), new THREE.MeshStandardMaterial({ map: t, bumpMap: t, bumpScale: 4, roughness: 0.92 }));
  m.rotation.x = Math.PI / 2; m.position.z = h / 2; m.castShadow = m.receiveShadow = true;
  const top = new THREE.Mesh(new THREE.CircleGeometry(r * 0.98, 48), new THREE.MeshStandardMaterial({ color: 0xc9a46a, roughness: 0.8 }));
  top.position.z = h + 0.001; const g = new THREE.Group(); g.add(m, top); return g;
}
function dalScene(kind) {
  const g = new THREE.Group(), t = barkTexture();
  const bark = new THREE.MeshStandardMaterial({ map: t, bumpMap: t, bumpScale: 4, roughness: 0.92 });
  const dal = new THREE.Mesh(new THREE.CylinderGeometry(1.08, 1.3, 30, 40), bark); dal.position.y = 9; g.add(dal);
  const gov = new THREE.Mesh(new THREE.CylinderGeometry(2.0, 2.4, 40, 40), bark); gov.position.set(0, 24, -8); gov.rotation.x = Math.PI / 2; g.add(gov);
  for (const [x, y, z, r] of [[4, 2, 4, 5], [-4, 3, 3.5, 4.2], [9, 1, 6, 5.5], [-9, 4, 2, 3.5]]) {
    const c = new THREE.Mesh(new THREE.SphereGeometry(r, 24, 16), new THREE.MeshStandardMaterial({ color: 0x3f7a35, roughness: 0.9 })); c.position.set(x, y + 3, z); g.add(c);
  }
  const wood = new THREE.MeshStandardMaterial({ map: WOOD, roughness: 0.7 });
  if (kind === 'salincak') {
    const k = new THREE.Mesh(new THREE.BoxGeometry(4.2, 1.6, 0.35), wood); k.position.set(-4.9, 0, -19.6); g.add(k);
  } else {
    const kova = new THREE.Mesh(new THREE.CylinderGeometry(1.0, 0.8, 1.8, 32, 1, true), new THREE.MeshStandardMaterial({ color: 0x8a939c, metalness: 0.8, roughness: 0.35, side: THREE.DoubleSide }));
    kova.rotation.x = Math.PI / 2; kova.position.set(-4.9, 0, -20.4); g.add(kova);
  }
  g.traverse(o => { if (o.isMesh) { o.castShadow = o.receiveShadow = true; } });
  return g;
}
const PROPS = { tree: treeScene(), sack: sackLike('sack'), clothbag: sackLike('clothbag'), hose: hose(), box: box(), bohca: bohca(), books: books(), logs: bundle('logs'), mat: bundle('mat'), sail: bundle('sail'), stake: stakeScene(), fence: fenceScene(), mooring: mooringScene(), bollard: bollard(), trunk: trunk(), ring: ring(), pulley: pulley(), plate: plate(), fairlead: fairlead(), dal: dalScene('salincak'), dalKutuk: dalScene('kova') };
if (KN.direk) { PROPS.direk = direkProp(KN.direk.r, KN.direk.h); scene.add(PROPS.direk); }
Object.values(PROPS).forEach(p => { p.visible = false; props.add(p); });

// ---------- zaman çizelgesi ----------
const STEPS = KN.STEPS, USAGE = KN.USAGE;
const VW = Object.assign({ ty: -1.4, d: 16.5 }, KN.view || {}), VK = VW.d / 16.5;
const LOOSE = sampleCurve(P);
const sAt = i => LOOSE.s[Math.min(i * 24, LOOSE.s.length - 1)];
const TL = [];
const push = (n, f) => { for (let i = 0; i < n; i++) TL.push(f(i, n)); };
const ease = u => u * u * (3 - 2 * u);
const NS = STEPS.length, NU = USAGE.length;
const D = window.DUR || [2, ...STEPS.map(() => 3), 1.8, 2.5, ...USAGE.map(() => 3)];
const fr = sec => Math.max(2, Math.round(sec * FPS));
push(fr(D[0]), (i, n) => ({ k: 'title', u: i / n, smax: sAt(STEPS[0][0]) }));
STEPS.forEach((st, j) => {
  const n = fr(D[1 + j]), m = Math.round(n * 0.85);
  push(m, (i, mm) => ({ k: 'step', j, u: i / (mm - 1), smax: sAt(st[0]) + (sAt(st[1]) - sAt(st[0])) * ease(i / (mm - 1)) }));
  push(n - m, () => ({ k: 'step', j, u: 1, smax: sAt(st[1]) }));
});
push(fr(D[NS + 1]), (i, n) => ({ k: 'tight', u: ease(Math.min(1, i / (n * 0.8))) }));
push(fr(D[NS + 2]), (i, n) => ({ k: 'end', u: i / (n - 1) }));
USAGE.forEach((us, j) => push(fr(D[NS + 3 + j]), (i, n) => ({ k: 'usage', j, u: i / (n - 1) })));
window.TOTAL = TL.length;


// ---------- doğal ip (KN.dogal): ipin tamamı baştan var; serbest kısım elde sarkar, yerde sürüklenir ----------
const NAT = { seg: 0.085, g: 7.0, sub: 4, it: 16 };
const LTOT = LOOSE.s[LOOSE.s.length - 1];
const F0 = TL.findIndex(x => x.k === 'step');
let sim = null;
function laidAt(s) {
  const S = LOOSE.s; let lo = 0, hi = S.length - 1;
  if (s <= 0) return { p: LOOSE.pts[0].clone(), i: 0 };
  if (s >= S[hi]) return { p: LOOSE.pts[hi].clone(), i: hi };
  while (hi - lo > 1) { const m = (lo + hi) >> 1; if (S[m] < s) lo = m; else hi = m; }
  const u = (s - S[lo]) / Math.max(1e-6, S[hi] - S[lo]);
  return { p: LOOSE.pts[lo].clone().lerp(LOOSE.pts[hi], u), i: lo };
}
function handTarget(s) {
  const kal = LTOT - s, lift = Math.min(1, kal / 1.2);
  const a = laidAt(Math.min(LTOT, s + 1.1 * Math.min(1, kal / 1.1 + 0.001))).p;
  const L = KN.el || [0, -0.18, 0.42];
  return a.add(new THREE.Vector3(L[0] * lift, L[1] * lift, L[2] * lift));
}
function colliders(p, Ai, yakin) {
  if (p.z < R) { p.z = R; return true; }
  if (KN.direk) { const c = toW(KN.direk.at[0], KN.direk.at[1], 0), dx = p.x - c.x, dy = p.y - c.y, d = Math.hypot(dx, dy), m = KN.direk.r + R; if (d < m && p.z < KN.direk.h + R) { p.x = c.x + dx * m / d; p.y = c.y + dy * m / d; } }
  if (KN.post === 'tree') { const d = Math.hypot(p.x, p.y), m = 0.44 + R; if (d < m && p.z < 7.5) { p.x *= m / d; p.y *= m / d; } }
  if (!yakin) return false;
  const S = LOOSE.pts, lim = Math.max(0, Ai - 14);
  for (let m = Math.max(0, Ai - 260); m < lim; m += 3) {
    const q = S[m], dx = p.x - q.x, dy = p.y - q.y, dz = p.z - q.z, d2 = dx * dx + dy * dy + dz * dz, mn = 2 * R * 0.97;
    if (d2 < mn * mn && d2 > 1e-8) { const d = Math.sqrt(d2), k = (mn - d) / d; p.x += dx * k; p.y += dy * k; p.z += dz * k; }
  }
  return false;
}
function simStep(s, dt) {
  const A = laidAt(s), H = handTarget(s);
  const n = Math.floor((LTOT - s) / NAT.seg);
  while (sim.pos.length - 1 > n && sim.pos.length > 1) { sim.pos.pop(); sim.prev.pop(); }
  const N = sim.pos.length - 1;
  const k = N;
  const hp = 0, h = dt / NAT.sub, g = NAT.g * h * h, P_ = sim.pos, Q = sim.prev;
  for (let ss = 0; ss < NAT.sub; ss++) {
    for (let j = 0; j < N; j++) {
      const p = P_[j], q = Q[j], yer = p.z <= R * 1.02, dmp = yer ? 0.80 : 0.985;
      const vx = (p.x - q.x) * dmp, vy = (p.y - q.y) * dmp, vz = (p.z - q.z) * 0.985;
      q.copy(p); p.x += vx; p.y += vy; p.z += vz - g;
    }
    const ua = ss / NAT.sub;
    for (let it = 0; it < NAT.it; it++) {
      P_[N].copy(A.p); if (hp >= 0 && hp < N) P_[hp].copy(H);
      for (let j = 0; j < N; j++) {
        const a = P_[j], b = P_[j + 1], dx = b.x - a.x, dy = b.y - a.y, dz = b.z - a.z, d = Math.sqrt(dx * dx + dy * dy + dz * dz) || 1e-6;
        const df = (d - NAT.seg) / d;
        const wa = (j === hp) ? 0 : 1, wb = (j + 1 === N || j + 1 === hp) ? 0 : 1, w = wa + wb;
        if (!w) continue;
        a.x += dx * df * wa / w; a.y += dy * df * wa / w; a.z += dz * df * wa / w;
        b.x -= dx * df * wb / w; b.y -= dy * df * wb / w; b.z -= dz * df * wb / w;
      }
      if (it % 4 === 3) for (let j = 0; j < N; j++) if (j !== hp) colliders(P_[j], A.i, N - j < 26 || j < 26);
    }
  }
  P_[N].copy(A.p); if (hp >= 0 && hp < N) P_[hp].copy(H);
  sim.hand = hp >= 0 ? H.clone() : null;
}
function simInit(s) {
  const n = Math.floor((LTOT - s) / NAT.seg), A = laidAt(s), H = handTarget(s), pos = [], prev = [];
  const L = n * NAT.seg, dz1 = A.p.z - R, dz2 = H.z - R, yer = Math.max(0, L - dz1 - dz2);
  const dir = H.clone().sub(A.p).setZ(0); if (dir.length() < 1e-3) dir.set(-1, 0, 0); dir.normalize();
  const yan = new THREE.Vector3(...(KN.yerYon || [0, -1, 0])).normalize();
  for (let j = 0; j <= n; j++) {
    const r = (n - j) * NAT.seg; let v;   // r: bağlanma noktasından uzaklık
    if (r < dz1) v = A.p.clone().setZ(A.p.z - r);
    else if (r < dz1 + yer) { const t = (r - dz1) / Math.max(1e-6, yer); v = A.p.clone().setZ(R).addScaledVector(yan, Math.sin(t * Math.PI) * yer * 0.35).addScaledVector(dir, t * A.p.distanceTo(H)); }
    else v = H.clone().setZ(Math.min(H.z, R + (r - dz1 - yer)));
    pos.push(v); prev.push(v.clone());
  }
  sim = { pos, prev, f: -1 };
  for (let i = 0; i < 150; i++) simStep(s, 1 / FPS);
}
function naturalCurve(f, s) {
  if (!sim || sim.f > f || sim.f < f - 1) {
    simInit(TL[F0].smax); sim.f = F0;
    for (let ff = F0 + 1; ff <= f; ff++) { simStep(TL[ff].smax ?? LTOT, 1 / FPS); sim.f = ff; }
  } else if (sim.f === f - 1) { simStep(s, 1 / FPS); sim.f = f; }
  const A = laidAt(s), pts = LOOSE.pts.slice(0, A.i + 1), zl = LOOSE.zl.slice(0, A.i + 1);
  pts.push(A.p.clone()); zl.push(LOOSE.zl[A.i]);
  for (let j = sim.pos.length - 2; j >= 0; j--) { pts.push(sim.pos[j].clone()); zl.push(0); }
  const sa = [0]; for (let i = 1; i < pts.length; i++) sa.push(sa[i - 1] + pts[i].distanceTo(pts[i - 1]));
  // çok kısa aralıkları ayıkla (tüp kırışmasın)
  const P2 = [pts[0]], Z2 = [zl[0]], S2 = [0];
  for (let i = 1; i < pts.length; i++) if (pts[i].distanceTo(P2[P2.length - 1]) > 0.02 || i === pts.length - 1) { P2.push(pts[i]); Z2.push(zl[i]); S2.push(S2[S2.length - 1] + pts[i].distanceTo(P2[P2.length - 2])); }
  window._sim = { n: sim.pos.length, hand: sim.hand, ilk: sim.pos[0], son: sim.pos[sim.pos.length-1], A: A.p, s, LTOT };
  return { pts: P2, zl: Z2, s: S2 };
}

function lerpCP(a, b, u) { return a.map((p, i) => KN.world ? [p[0] + (b[i][0] - p[0]) * u, p[1] + (b[i][1] - p[1]) * u, p[2] + (b[i][2] - p[2]) * u, p[3]] : [p[0] + (b[i][0] - p[0]) * u, p[1] + (b[i][1] - p[1]) * u, p[2]]); }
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
  const t0 = r.g.attributes.position; tape2.visible = !!KN.twoEnds;
  if (KN.twoEnds) { tape2.position.copy(r.start).addScaledVector(r.startT, R * 0.8); tape2.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), r.startT); }
}
function cam(px, py, pz, tx, ty, tz) { camera.up.set(0, 1, 0); camera.position.set(px, py, pz); camera.lookAt(tx, ty, tz); }

window.setFrame = function (f) {
  const F = TL[Math.min(f, TL.length - 1)];
  $('fade').style.opacity = 0;
  Object.values(PROPS).forEach(p => p.visible = false);
  TINT = 1.0; table.visible = true; ground.visible = false; scene.fog = null; table.material.map = WOOD; ropeG.rotation.set(0, 0, 0); ropeG.position.set(0, 0, 0);
  scene.background = F.k === 'usage' && USAGE[F.j][2].v ? SKY : null;
  if (KN.post) return postFrame(F, f);
  if (KN.direk && F.k !== 'usage') { const Dp = toW(KN.direk.at[0], KN.direk.at[1], 0); PROPS.direk.visible = true; PROPS.direk.position.set(Dp.x, Dp.y, 0); }
  if (F.k === 'title') {
    TINT = 0.0;
    setRope(sampleCurve(PT), 1e9);
    const t = f / FPS;
    cam((VW.tx || 0.1) + Math.sin(t * 0.35) * 2.2 * VK, VW.ty + 0.2 + (-5.3 + t * 0.25) * VK, (11.5 - t * 0.35) * VK, VW.tx || 0.1, VW.ty + 0.2, 0);
    setText(KN.title, KN.sub, '', false, null, false);
    renderer.render(scene, camera); return true;
  }
  if (F.k === 'step') {
    if (KN.dogal) setRope(naturalCurve(f, F.smax), 1e9); else setRope(LOOSE, F.smax);
    const t = f / FPS;
    cam(0.3 + Math.sin(t * 0.25) * 0.6 * VK, VW.ty - 0.49 * VW.d, VW.d, 0.1, VW.ty, 0);
    if (F.k === 'title') setText(KN.title, KN.sub, '', false, null, false);
    else setText(KN.title, '', STEPS[F.j][2], false, [F.j, NS], true);
  } else if (F.k === 'tight' || F.k === 'end') {
    const u = F.k === 'tight' ? F.u : 1;
    setRope(sampleCurve(lerpCP(P, PT, u)), 1e9);
    const z = F.k === 'end' ? ease(Math.min(1, F.u / 0.5)) : 0;
    const t = f / FPS;
    { const dd = VW.d * (1 - 0.3 * z), tt = VW.ty + 0.6 * z * VK; cam(0.3 + Math.sin(t * 0.25) * 0.6 * VK - z * 0.3 * VK, tt - 0.49 * dd, dd, 0.1, tt, 0); }
    if (F.k === 'tight') setText(KN.title, '', KN.tightCap, false, null, true);
    else setText(KN.title, '', KN.endCap, true, null, true);
  } else if (F.k === 'usage') {
    TINT = 0.0;
    setRope(sampleCurve(PT), 1e9);
    const U = USAGE[F.j][2], pr = PROPS[USAGE[F.j][0]]; pr.visible = true;
    setText('NEREDE KULLANILIR?', KN.usageSub, USAGE[F.j][1], false, [F.j, NU], false);
    const A = toW(U.at[0], U.at[1], 0);
    if (!U.v) {
      table.visible = false; ground.visible = true; ground.material.map = U.g === 'grass' ? GRASS_T : WOOD_T; ground.material.needsUpdate = true;
      scene.background = SKY; scene.fog = new THREE.Fog(FOGC, 16, 42);
      ropeG.rotation.set(0, 0, 0); ropeG.position.set(0, 0, 0.75);
      pr.position.set(A.x, A.y, 0); pr.rotation.set(Math.PI / 2 * (USAGE[F.j][0] === 'bollard' ? 1 : 0), 0, 0);
      if (USAGE[F.j][0] === 'trunk') { pr.rotation.set(Math.PI / 2, 0, 0); pr.position.z = 3.5; }
      const a = -0.45 + F.u * 0.6;
      if (U.rel) { camera.up.set(0, 0, 1); camera.position.set(A.x + 5 + Math.sin(a) * 4.0, A.y - 24, 13); camera.lookAt(A.x - 1.2, A.y - 8.5, 0.5); }
      else { camera.up.set(0, 0, 1); camera.position.set(Math.sin(a) * 8.0, 10.5, 6.6); camera.lookAt(-0.1, -1.8, 0.7); }
    } else {
      table.visible = false;
      ropeG.rotation.set(Math.PI / 2, 0, 0);              // y -> z (dikey)
      ropeG.position.set(0, 0, 0);
      pr.position.set(A.x + (U.dx || 0), 0, A.y + (U.dz || 0)); pr.rotation.set(0, 0, 0);
      const a = (U.a0 ?? -0.5) + F.u * 0.6, d = U.d || 24, tz = U.tz ?? -3.7;
      camera.up.set(0, 0, 1); camera.position.set(Math.sin(a) * d, -Math.cos(a) * d, tz + 1.1); camera.lookAt(0, 0, tz);
    }
    if (F.u < 0.12) $('fade').style.opacity = 1 - F.u / 0.12;
  }
  renderer.render(scene, camera);
  return true;
};
// Adıma özel kamera (KN.camSteps[j], KN.camEnd): adım başında yumuşak geçiş
function camFor(F) {
  const B = KN.cam || { d: 8.6, h: 3.5, tz: 1.65 }, S = KN.camSteps || [];
  const at = j => (j >= 0 && S[j]) || B;
  const mix = (a, b, u) => { const e = ease(Math.min(1, Math.max(0, u))); const o = {}; for (const k of ['d', 'h', 'tz', 'tx']) o[k] = (a[k] || 0) + ((b[k] || 0) - (a[k] || 0)) * e; return o; };
  if (F.k === 'step') return mix(at(F.j - 1), at(F.j), (F.u || 0) / 0.3);
  if (F.k === 'tight' || F.k === 'end') return KN.camEnd ? mix(at(NS - 1), KN.camEnd, F.k === 'end' ? 1 : F.u / 0.5) : B;
  return B;
}
function postFrame(F, f) {
  table.visible = false; ground.visible = true; scene.background = SKY; scene.fog = new THREE.Fog(FOGC, 18, 45);
  const t = f / FPS;
  let pr = PROPS[KN.post];
  if (F.k === 'usage') {
    pr = PROPS[USAGE[F.j][0]]; TINT = 0.0;
    ground.material.map = ['mooring', 'sail', 'box', 'bohca', 'books', 'sack', 'clothbag'].includes(USAGE[F.j][0]) ? WOOD_T : GRASS_T;
    setRope(sampleCurve(PT), 1e9);
    const a = -0.7 + F.u * 0.8;
    { const C = KN.cam || { d: 7.8, h: 3.6, tz: 1.6 }; const TX = C.tx || 0; camera.up.set(0, 0, 1); camera.position.set(TX + Math.sin(a) * C.d, -Math.cos(a) * C.d, C.h); camera.lookAt(TX, 0, C.tz); }
    setText('NEREDE KULLANILIR?', KN.usageSub, USAGE[F.j][1], false, [F.j, NU], false);
    if (F.u < 0.12) $('fade').style.opacity = 1 - F.u / 0.12;
  } else {
    ground.material.map = ['box', 'sack'].includes(KN.post) ? WOOD_T : GRASS_T;
    let zoom = 0;
    if (F.k === 'title') { TINT = 0.0; setRope(sampleCurve(PT), 1e9); setText(KN.title, KN.sub, '', false, null, false); }
    else if (F.k === 'step') { if (KN.dogal) setRope(naturalCurve(f, F.smax), 1e9); else setRope(LOOSE, F.smax); setText(KN.title, '', STEPS[F.j][2], false, [F.j, NS], true); }
    else { const u = F.k === 'tight' ? F.u : 1; setRope(sampleCurve(lerpCP(P, PT, u)), 1e9);
      zoom = F.k === 'end' ? ease(Math.min(1, F.u / 0.5)) : 0;
      setText(KN.title, '', F.k === 'tight' ? KN.tightCap : KN.endCap, F.k === 'end', null, true); }
    const C = camFor(F);
    { const pr0 = PROPS[KN.post]; if (pr0) pr0.traverse(o => { if (o.userData.yaprak) o.visible = C.h < 6; }); }
    const d = C.d - zoom * C.d * 0.28, a = F.k === 'title' ? -0.5 + t * 0.12 : Math.sin(t * 0.25) * 0.12;
    const TX = C.tx || 0; camera.up.set(0, 0, 1); camera.position.set(TX + Math.sin(a) * d, -Math.cos(a) * d, C.h - zoom * 0.6); camera.lookAt(TX, 0, C.tz);
  }
  ground.material.needsUpdate = true; pr.visible = true;
  renderer.render(scene, camera); return true;
}
window.READY = true;
