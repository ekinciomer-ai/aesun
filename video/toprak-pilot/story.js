// Toprak Uğruna — örnek bölüm (pilot). Yumurta kafa stili, 16:9, haber bülteni / magazin kurgusu.
// Setler: avlu (x=0) bayram sabahı köy avlusu + ahır cephesi + çeşme ; ahir (x=100) ahırın karanlık içi.
// Zamanlama parçaya bağlı: P(k, f) = k. parçanın f oranındaki an (voice/words.json).
import * as THREE from 'three';
import { painted, flat, rng, woodTex, D } from '/engine/src/paint.js';
import { Toon, PLUM, flap, blinkAt } from '/engine/src/toon.js';
import { CamPath, smoother } from '/engine/src/camera.js';
import { Smoke, beam, glow } from '/engine/src/fx.js';
import { vistaMat } from '/engine/src/vista.js';

export const NAME = 'toprak-pilot';
export const FPS = 30;
export let DUR = 70;
export const CUES = [];
export const LOOK = {
  baba:   { headW: 262, headH: 248, hat: 'kulah', hatColor: '#34302c', mustache: '#e4e0d8', cloth: '#3c3e46', clothDark: '#24262c', trim: '#5a5c64', buttons: '#8a8c90', collar: true, bodyW: 214, height: 1.72 },
  osman:  { headW: 260, headH: 246, mustache: '#2a1e16', cloth: '#3e6488', clothDark: '#27425e', buttons: '#22303e', collar: true, bodyW: 204, height: 1.76 },
  mahmut: { headW: 256, headH: 244, mustache: '#1a1410', cloth: '#6a2a24', clothDark: '#3e1612', collar: true, bodyW: 194, height: 1.70 },
  komsu:  { headW: 258, headH: 244, hat: 'kulah', hatColor: '#6d503a', mustache: '#4a3628', cloth: '#5c6e4a', pattern: 'stripes', collar: true, bodyW: 196, height: 1.66 },
  cocuk:  { headW: 250, headH: 240, blush: '#e69a9a', cloth: '#d0883a', clothDark: '#9a5a22', collar: true, bodyW: 180, height: 1.12 },
};

const S = smoother;
const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
const ramp = (t, a, b) => S(clamp((t - a) / Math.max(1e-4, b - a), 0, 1));
const V = (...a) => new THREE.Vector3(...a);
let C, PT = {}, cast = {}, sets = {}, fx = {}, dyn = {};
const P = (k, f = 0) => { const p = PT['P' + String(k).padStart(2, '0')] || { s: (k - 1) * 5, e: k * 5 }; return p.s + (p.e - p.s) * f; };
const PS = k => P(k, 0), PE = k => P(k, 1);

// ---------------------------------------------------------------- dokular
function cnv(w, h) { const c = document.createElement('canvas'); c.width = w; c.height = h; return [c, c.getContext('2d')]; }
function tx(c, rep = [1, 1]) { const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...rep); return t; }
const sh = (hex, k) => { const c = new THREE.Color(hex); c.multiplyScalar(k); return '#' + c.getHexString(); };
function dab(g, w, h, base, n, r, amt, seed, a0 = .18) {
  const R = rng(seed);
  for (let i = 0; i < n; i++) { g.fillStyle = sh(base, 1 + (R() - .5) * amt); g.globalAlpha = a0 + R() * .2; g.beginPath(); g.ellipse(R() * w, R() * h, r * (.4 + R()), r * (.25 + R() * .4), R() * 3.14, 0, 6.29); g.fill(); }
  g.globalAlpha = 1;
}
function stoneTex(base = '#c2b8a8', seed = 21, rep = [2, 2]) {
  const [c, g] = cnv(512, 512); g.fillStyle = base; g.fillRect(0, 0, 512, 512); dab(g, 512, 512, base, 480, 24, .16, seed, .18);
  const R = rng(seed + 1); g.strokeStyle = sh(base, .68); g.lineWidth = 3;
  for (let y = 0; y < 512; y += 64) { const off = (y / 64) % 2 ? 48 : 0; g.beginPath(); g.moveTo(0, y); g.lineTo(512, y); g.stroke();
    for (let x = off; x < 512; x += 96) { g.beginPath(); g.moveTo(x + (R() - .5) * 6, y); g.lineTo(x + (R() - .5) * 6, y + 64); g.stroke(); } }
  return tx(c, rep);
}
function dirtTex(base = '#d2b88e', seed = 5, rep = [8, 8]) {
  const [c, g] = cnv(512, 512); g.fillStyle = base; g.fillRect(0, 0, 512, 512);
  dab(g, 512, 512, base, 520, 26, .2, seed, .25); dab(g, 512, 512, '#b8a07a', 160, 14, .2, seed + 3, .2); return tx(c, rep);
}
function hayTex(rep = [6, 6]) {
  const [c, g] = cnv(512, 512); g.fillStyle = '#c8a462'; g.fillRect(0, 0, 512, 512); const R = rng(9);
  for (let i = 0; i < 900; i++) { g.strokeStyle = sh('#c8a45a', .7 + R() * .5); g.globalAlpha = .5; g.lineWidth = 2; const x = R() * 512, y = R() * 512, a = R() * 3.14; g.beginPath(); g.moveTo(x, y); g.lineTo(x + Math.cos(a) * 26, y + Math.sin(a) * 26); g.stroke(); }
  g.globalAlpha = 1; return tx(c, rep);
}
function plankTex(base = '#6e4a30', rep = [3, 1]) { return woodTex({ base, rep, vertical: true }); }
function skyTex() {
  const w = 2048, h = 1024, [c, g] = cnv(w, h);
  const sky = g.createLinearGradient(0, 0, 0, h * .7);
  sky.addColorStop(0, D('#5c94d0')); sky.addColorStop(.55, D('#99c5e8')); sky.addColorStop(1, D('#d6e8f4'));
  g.fillStyle = sky; g.fillRect(0, 0, w, h);
  const R = rng(17);
  for (let i = 0; i < 10; i++) { g.fillStyle = D('#f2f8fc', .6); g.beginPath(); g.ellipse(R() * w, h * (.12 + R() * .25), 90 + R() * 160, 18 + R() * 16, 0, 0, 6.29); g.fill(); }
  for (const [y0, amp, col] of [[h * .64, 60, '#7e9ab4'], [h * .70, 44, '#8aa47c'], [h * .77, 26, '#b4a678']]) {
    g.fillStyle = D(col); g.beginPath(); g.moveTo(0, h); g.lineTo(0, y0);
    for (let x = 0; x <= w; x += 64) g.lineTo(x, y0 - Math.abs(Math.sin(x * .0035 + y0)) * amp - Math.cos(x * .008) * amp * .3);
    g.lineTo(w, h); g.closePath(); g.fill();
  }
  return tx(c);
}
function shadows(g) { g.traverse(o => { if (o.isMesh && !o.userData.noShadow) { o.castShadow = true; o.receiveShadow = true; } }); }
function sun(color, intensity, dir, target, { size = 2048, ext = 8, far = 45 } = {}) {
  const l = new THREE.DirectionalLight(color, intensity);
  l.position.copy(V(...target).addScaledVector(V(...dir).normalize(), -20)); l.target.position.set(...target);
  l.castShadow = true; l.shadow.mapSize.set(size, size);
  Object.assign(l.shadow.camera, { left: -ext, right: ext, top: ext, bottom: -ext, near: 1, far });
  l.shadow.bias = -.0006; l.shadow.normalBias = .03; l.shadow.radius = 3; return l;
}
function box(g, w, h, d, mat, x, y, z) { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat); m.position.set(x, y, z); g.add(m); return m; }

// ---------------------------------------------------------------- SET 1: BAYRAM SABAHI KÖY AVLUSU (x = 0)
function buildAvlu(scene) {
  const g = new THREE.Group(); scene.add(g);
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(40, 40), painted(dirtTex())); floor.rotation.x = -Math.PI / 2; g.add(floor);
  // sol: taş ev
  const stone = painted(stoneTex('#ece2d0', 12, [3, 2]));
  box(g, 4.6, 3.1, .5, stone, -2.9, 1.55, -3.1);
  box(g, 5.0, .26, 1.3, flat('#a85434'), -2.9, 3.2, -2.95);
  box(g, .95, 1.95, .1, painted(woodTex({ base: '#5c3a22' })), -3.4, .98, -2.82);
  const win = box(g, .8, .7, .08, flat('#bfe0f6'), -2.0, 1.8, -2.82); win.userData.noShadow = true;
  box(g, .92, .08, .14, flat('#5c3a22'), -2.0, 1.42, -2.8);
  // sağ: ahşap ahır cephesi (ön yüz z = -2.0)
  const plank = painted(plankTex('#9a6c44', [4, 1]));
  box(g, 3.6, 2.7, 2.4, plank, 2.7, 1.35, -3.2);
  box(g, 4.0, .24, 2.9, flat('#7c4a2e'), 2.7, 2.82, -3.2);
  const gap = box(g, 1.0, 1.95, .04, flat('#4a3626'), 2.05, .98, -1.99); gap.userData.noShadow = true;
  const hinge = new THREE.Group(); hinge.position.set(1.55, 0, -1.96); g.add(hinge);
  const door = new THREE.Mesh(new THREE.BoxGeometry(1.0, 1.95, .08), painted(plankTex('#5e3c24', [2, 1]))); door.position.set(.5, .98, 0); hinge.add(door);
  dyn.door = hinge;
  // çeşme
  const cs = new THREE.Group(); cs.position.set(-.95, 0, -2.2); g.add(cs);
  box(cs, .85, 1.05, .34, painted(stoneTex('#bfb6a6', 33, [1, 1])), 0, .52, 0);
  const pipe = new THREE.Mesh(new THREE.CylinderGeometry(.03, .03, .22, 8), flat('#8a8a8e')); pipe.rotation.x = Math.PI / 2; pipe.position.set(0, .78, .26); cs.add(pipe);
  box(cs, .9, .22, .5, painted(stoneTex('#aaa192', 34, [1, 1])), 0, .11, .38);
  const water = new THREE.Mesh(new THREE.CylinderGeometry(.018, .022, .56, 8), new THREE.MeshBasicMaterial({ color: '#bfe2ff', transparent: true, opacity: .75 }));
  water.position.set(0, .5, .36); water.userData.noShadow = true; cs.add(water); dyn.water = water;
  // alçak taş duvar + ağaçlar arka plan
  box(g, 14, .7, .35, stone, 0, .35, -5.6);
  for (const [x, z, s] of [[-5.2, -4.6, 1.2], [5.4, -4.9, 1.05], [.6, -6.4, 1.3]]) {
    box(g, .18, 1.4 * s, .18, flat('#5e4230'), x, .7 * s, z);
    const cr = new THREE.Mesh(new THREE.SphereGeometry(.9 * s, 14, 10), flat('#6e8a4a')); cr.position.set(x, 1.7 * s, z); g.add(cr);
  }
  // kurbanlık koç (kırmızı kurdeleli)
  const koc = new THREE.Group(); koc.position.set(.75, 0, -1.55); koc.rotation.y = -.5; g.add(koc);
  const yun = new THREE.Mesh(new THREE.SphereGeometry(.33, 16, 12), flat('#efe9dc')); yun.scale.set(1.35, .85, .85); yun.position.y = .5; koc.add(yun);
  const kafa = new THREE.Mesh(new THREE.SphereGeometry(.15, 12, 10), flat('#3a3434')); kafa.scale.set(1, 1, 1.3); kafa.position.set(.44, .64, 0); koc.add(kafa);
  for (const s of [-1, 1]) { const b = new THREE.Mesh(new THREE.TorusGeometry(.08, .03, 8, 12, 4.4), flat('#cbbd9a')); b.position.set(.42, .72, s * .11); b.rotation.y = Math.PI / 2; koc.add(b); }
  const kurdele = new THREE.Mesh(new THREE.TorusGeometry(.17, .03, 8, 20), flat('#c8242a')); kurdele.position.set(.33, .56, 0); kurdele.rotation.y = Math.PI / 2; koc.add(kurdele);
  for (const [x, z] of [[-.26, -.14], [-.26, .14], [.24, -.14], [.24, .14]]) { const l = new THREE.Mesh(new THREE.CylinderGeometry(.035, .035, .3, 6), flat('#3a3434')); l.position.set(x, .15, z); koc.add(l); }
  dyn.koc = koc;
  const far = new THREE.Mesh(new THREE.CylinderGeometry(45, 45, 38, 40, 1, true), vistaMat(skyTex(), { yaw: Math.PI, az: Math.PI * 2, el: [-14 * Math.PI / 180, 34 * Math.PI / 180], gain: .95 }));
  far.material.side = THREE.BackSide; far.position.set(0, 5, 0); g.add(far);
  const L = new THREE.Group();
  L.add(new THREE.HemisphereLight('#e2f0fc', '#c8b89a', 2.4));
  const dir = [.38, -.72, -.58]; dyn.aSun = V(...dir).normalize();
  const s = sun('#fff3dc', 2.35, dir, [0, 1, -1.5], { ext: 9 }); L.add(s); L.add(s.target);
  scene.add(L); sets.avlu = { g, L }; shadows(g);
  water.castShadow = false;
}

// ---------------------------------------------------------------- SET 2: AHIRIN KARANLIK İÇİ (x = 100)
function buildAhir(scene) {
  const g = new THREE.Group(); g.position.x = 100; scene.add(g);
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(14, 14), painted(hayTex())); floor.rotation.x = -Math.PI / 2; g.add(floor);
  const plank = painted(plankTex('#c49a6c', [5, 1]));
  box(g, 7, 3.2, .2, plank, 0, 1.6, -2.6);
  box(g, .2, 3.2, 6, plank, -3.2, 1.6, 0);
  box(g, .2, 3.2, 6, plank, 2.6, 1.6, 0);
  for (const x of [-2.2, -.6, 1.0]) box(g, .16, 3.2, .16, flat('#6a4a30'), x, 1.6, -2.4);
  box(g, 7, .16, .16, flat('#6a4a30'), 0, 2.7, -2.4);
  const pen = box(g, 1.1, .7, .05, new THREE.MeshBasicMaterial({ color: '#cfe8ff' }), .9, 2.0, -2.48); pen.userData.noShadow = true;
  // saman balyaları
  const hay = painted(hayTex([1, 1]));
  for (const [x, z, y] of [[-2.4, -1.9, .3], [-1.6, -2.0, .3], [-2.0, -1.95, .9], [1.9, -2.0, .3]]) box(g, .8, .6, .55, hay, x, y, z);
  // inek
  const inek = new THREE.Group(); inek.position.set(-1.3, 0, -1.4); inek.rotation.y = .35; g.add(inek);
  const gv = new THREE.Mesh(new THREE.BoxGeometry(1.25, .62, .55), flat('#4a3226')); gv.position.y = .78; inek.add(gv);
  const bs = new THREE.Mesh(new THREE.BoxGeometry(.36, .34, .32), flat('#4a3226')); bs.position.set(.78, .98, 0); inek.add(bs);
  for (const [x, z] of [[-.48, -.2], [-.48, .2], [.48, -.2], [.48, .2]]) { const l = new THREE.Mesh(new THREE.BoxGeometry(.12, .5, .12), flat('#3a261c')); l.position.set(x, .25, z); inek.add(l); }
  // kapı aralığından sızan bayram sabahı ışığı
  dyn.ray = beam(scene, [102.5, 2.3, -.2], [100.6, 0, .2], { r0: .08, r1: .65, color: '#fff2cc', strength: .45 });
  const crack = box(g, .05, 2.0, .9, new THREE.MeshBasicMaterial({ color: '#ffe2b0' }), 2.48, 1.0, -.2); crack.userData.noShadow = true;
  const L = new THREE.Group();
  L.add(new THREE.HemisphereLight('#fff4e6', '#c8a87e', 2.4));
  const sp = new THREE.SpotLight('#fff0d0', 34, 10, .7, .6, 1.2); sp.position.set(102.4, 2.2, -.2); sp.target.position.set(100.2, .4, -.6);
  sp.castShadow = true; sp.shadow.mapSize.set(1024, 1024); sp.shadow.bias = -.0008; L.add(sp); L.add(sp.target);
  dyn.hSun = V(-.7, -.6, -.2).normalize();
  scene.add(L); sets.ahir = { g, L }; shadows(g);
}

// ---------------------------------------------------------------- KAMERA (haber bülteni temposu: süzülme + ani zoom)
function cameraPath() {
  const A = (x, y, z) => [x, y, z], H = x => 100 + x;
  const k = [
    // P01 kanca: avlu geniş -> çeşmedeki baba
    { t: 0, pos: A(-.2, 1.7, 5.2), look: A(-.3, 1.0, -2), fov: 46, creep: .2, drift: .05 },
    { t: P(1, .30), dur: P(1, .28), pos: A(-.85, 1.25, .6), look: A(-.95, 1.05, -2.0), fov: 40, creep: .25 },
    // ahırın içi, Mahmut karanlıkta
    { t: P(1, .38), dur: .28, move: 'whip', pos: A(H(.9), 1.5, 3.2), look: A(H(.1), 1.15, -.9), fov: 44, creep: .3 },
    { t: P(1, .82), dur: P(1, .4), pos: A(H(.45), 1.45, 1.9), look: A(H(.2), 1.3, -.9), fov: 38, creep: .3 },
    // "babanın kendi oğlu" -> ani yüz zoom
    { t: P(1, .90), dur: .16, move: 'whip', pos: A(H(.32), 1.6, 1.05), look: A(H(.2), 1.5, -.9), fov: 32, creep: .5 },
    // P02 başlık kartı: avlu üstünden geniş
    { t: PS(2) + .05, dur: .3, move: 'whip', pos: A(0, 2.6, 6.5), look: A(0, 1.2, -2.5), fov: 44, creep: .15 },
    // P03 ahır
    { t: PS(3) + .1, dur: .3, move: 'whip', pos: A(H(1.4), 1.6, 3.6), look: A(H(0), 1.1, -1.2), fov: 46, creep: .22 },
    { t: P(3, .45), dur: P(3, .3), pos: A(H(.9), 1.5, 2.7), look: A(H(.1), 1.2, -1.0), fov: 42, creep: .25 },
    { t: PE(3), dur: P(3, .5), pos: A(H(.55), 1.45, 2.0), look: A(H(.2), 1.3, -.9), fov: 38, creep: .25 },
    // P04 Mahmut: "Gelin bakalım" yakın
    { t: PS(4) + .05, dur: .18, move: 'whip', pos: A(H(.3), 1.58, .9), look: A(H(.2), 1.5, -.9), fov: 34, creep: .45 },
    // P05 dışarıda bayram
    { t: PS(5) + .1, dur: .3, move: 'whip', pos: A(-.5, 1.6, 5.4), look: A(-.2, 1.0, -1.8), fov: 46, creep: .2 },
    // P06-P11 baba & Osman (çift çekim, karşılıklı yakınlar)
    { t: PS(6) + .1, dur: .3, move: 'whip', pos: A(-.1, 1.42, 3.4), look: A(-.1, 1.15, -1.4), fov: 40, creep: .22 },
    { t: PS(8) + .05, dur: .25, pos: A(.55, 1.5, 2.2), look: A(.3, 1.4, -1.4), fov: 36, creep: .3 },
    { t: PS(9) + .05, dur: .25, pos: A(-.65, 1.5, 2.2), look: A(-.45, 1.42, -1.4), fov: 36, creep: .3 },
    // "Mahmut gelmedi mi daha?" -> ahır kapısına ani zoom
    { t: P(9, .62), dur: .2, move: 'whip', pos: A(2.3, 1.45, 2.4), look: A(2.0, 1.0, -2.0), fov: 34, creep: .4 },
    { t: PS(10) + .05, dur: .22, move: 'whip', pos: A(.55, 1.5, 2.2), look: A(.3, 1.4, -1.4), fov: 36, creep: .3 },
    { t: PS(11) + .05, dur: .25, pos: A(-.6, 1.48, 2.0), look: A(-.45, 1.42, -1.4), fov: 34, creep: .32 },
    // P12 baba çeşmeye yürür, el yıkar
    { t: PS(12) + .15, dur: .5, pos: A(-.2, 1.5, 2.6), look: A(-.8, 1.0, -2.0), fov: 40, creep: .25 },
    { t: PE(12), dur: P(12, .6), pos: A(-.5, 1.25, .9), look: A(-.95, 1.0, -2.0), fov: 36, creep: .3 },
    // P13 ahırın kapısı açılıyor: kapıya ani zoom
    { t: P(13, .35), dur: .2, move: 'whip', pos: A(2.35, 1.35, 2.5), look: A(2.0, 1.0, -2.0), fov: 38, creep: .5 },
    { t: DUR, dur: Math.max(.5, DUR - P(13, .35) - .3), pos: A(2.2, 1.2, 1.3), look: A(2.05, 1.05, -2.0), fov: 32, creep: .4 },
  ];
  const cp = new CamPath(k, { fps: FPS });
  cp.kick(P(1, .90) + .1, .8); cp.kick(P(9, .62) + .1, .6); cp.kick(P(13, .35) + .12, 1.1);
  return cp;
}

// ---------------------------------------------------------------- SETUP
export async function setup(ctx) {
  C = ctx;
  for (const w of ctx.words) { const p = PT[w.part] ||= { s: w.start, e: w.end }; p.s = Math.min(p.s, w.start); p.e = Math.max(p.e, w.end); }
  const lastEnd = ctx.words.length ? ctx.words[ctx.words.length - 1].end : 60;
  DUR = Math.ceil((lastEnd + 2.6) * FPS) / FPS;
  dyn.lines = [];   // konuşan satırlar (isim etiketi + ağız)
  for (const w of ctx.words) { const l = dyn.lines[dyn.lines.length - 1]; if (l && l.part === w.part && l.kar === w.kar) l.e = w.end; else dyn.lines.push({ part: w.part, kar: w.kar, s: w.start, e: w.end }); }
  const { scene } = ctx; scene.background = new THREE.Color('#9ac5e6');
  buildAvlu(scene); buildAhir(scene);
  for (const n of Object.keys(LOOK)) cast[n] = new Toon(LOOK[n], scene);
  const hash = (i, k) => { const x = Math.sin(i * 12.9898 + k * 78.233) * 43758.5453; return x - Math.floor(x); };
  fx.dust = new Smoke(scene, { color: '#ffd9a0', maxPoints: 120, H: ctx.H, near: .8 });
  fx.dust.wisps.push({ n: 80, size: .02, alpha: .5, speed: .08, on: () => dyn.here === 'ahir',
    path: (u, t, i) => [101.5 - hash(i, 1) * 1.6 + Math.sin(t * .4 + i) * .1, .2 + ((u + hash(i, 2)) % 1) * 2.0, -.6 + hash(i, 3) * .9] });
  dyn.cam = cameraPath();
  const cue = (t, type, extra = {}) => CUES.push({ t: +t.toFixed(3), type, ...extra });
  for (const t of [P(1, .38), PS(2), PS(3), PS(4), PS(5), PS(6), P(9, .62), PS(10), P(13, .35)]) cue(t - .04, 'whoosh');
  cue(P(1, .90), 'hit'); cue(PS(2) + .1, 'sting'); cue(P(3, .7), 'pop'); cue(P(9, .62), 'hit'); cue(P(13, .38), 'door'); cue(P(13, .55), 'boom');
}

// ---------------------------------------------------------------- KARE KARE
const vis = (s, on) => { sets[s].g.visible = on; sets[s].L.visible = on; };
const WARM = '#f2cc92', COOL = '#cfd6ec';
export function frame(t, ctx) {
  const { cam } = ctx, st = dyn.cam.apply(cam, t);
  const here = cam.position.x > 50 ? 'ahir' : 'avlu'; dyn.here = here;
  vis('avlu', here === 'avlu'); vis('ahir', here === 'ahir');
  for (const c of Object.values(cast)) c.hide();
  const env = ctx.env;
  const talking = kar => dyn.lines.some(l => l.kar === kar && t >= l.s && t <= l.e + .05);
  const mouth = kar => talking(kar) ? flap(env, t) : 0;
  const bl = (seed, ...sw) => blinkAt(t, seed, sw);
  const tint = here === 'ahir' ? [.96, .95, .94] : [.98, .98, .98];
  const { baba, osman, mahmut, komsu, cocuk } = cast;
  dyn.koc.visible = t < PS(6);
  // çeşme suyu: baba elini yıkarken (kanca ve P12-P13)
  const washing = t < P(1, .38) || t >= P(12, .45);
  dyn.water.visible = washing; dyn.water.scale.y = 1 + Math.sin(t * 30) * .04;
  // ahır kapısı P13'te açılır
  const op = ramp(t, P(13, .38), P(13, .62));
  dyn.door.rotation.y = -op * 1.55 + (op > .98 ? Math.sin(t * 9) * .02 : 0);

  if (here === 'avlu') {
    if (t < PS(2)) {          // kanca: baba çeşmede
      baba.show(); baba.place(-.62, 0, -1.72, cam, tint);
      baba.draw({ expr: 'smile', look: -.7, blink: bl(1), armL: [70, 40], armR: [65, 38], lit: 1, shade: COOL, rim: { color: WARM, a: .25 } });
      baba.castFrom(dyn.aSun, true);
    } else if (t < PS(6)) {   // başlık + bayram sesleri: komşu ve çocuk el öpmeye
      const u = ramp(t, PS(5), PE(5));
      komsu.show(); komsu.place(-1.6 + u * .5, 0, -1.2, cam, tint);
      komsu.draw({ expr: 'smile', look: .5, blink: bl(7), bob: -Math.abs(Math.sin(t * 7)) * 8, armL: [24 + Math.sin(t * 7) * 12, 12], armR: [24 - Math.sin(t * 7) * 12, 12], lit: 1, shade: COOL, rim: { color: WARM, a: .2 } });
      komsu.castFrom(dyn.aSun, true);
      cocuk.show(); cocuk.place(-1.0 + u * .7, 0, -1.0, cam, tint);
      cocuk.draw({ expr: 'grin', look: .4, blink: bl(8), bob: -Math.abs(Math.sin(t * 10)) * 14, armL: [120, 30], armR: [30, 14], lit: 1, shade: COOL, rim: { color: WARM, a: .2 } });
      cocuk.castFrom(dyn.aSun, true);
      baba.show(); baba.place(.15, 0, -1.55, cam, tint);
      baba.draw({ expr: 'proud', look: -.5, blink: bl(1), armL: [30, 18], armR: [26, 16], lit: 1, shade: COOL, rim: { color: WARM, a: .2 } });
      baba.castFrom(dyn.aSun, true);
    } else {                  // P06-P13 baba & Osman
      const walk = ramp(t, PS(12), P(12, .45));
      const bx = .0 - walk * .62, bz = -1.45 - walk * .27;
      const askMahmut = t >= P(9, .5) && t < PS(10);
      baba.show(); baba.place(bx, 0, bz, cam, tint);
      baba.draw({
        expr: t >= P(13, .4) ? 'surprised' : askMahmut ? 'worried' : t >= PS(11) && t < PE(11) ? 'proud' : 'smile',
        look: walk > 0 && walk < 1 ? -.8 : t >= P(13, .4) ? .9 : .65, mouth: mouth('BABA'), blink: bl(1, P(9, .5), P(13, .4)),
        bob: walk > 0 && walk < 1 ? -Math.abs(Math.sin(t * 8)) * 9 : 0,
        armL: washing && t >= P(12, .45) ? [78, 48] : [26, 16], armR: washing && t >= P(12, .45) ? [72, 44] : talking('BABA') ? [55 + Math.sin(t * 5) * 10, 30] : [24, 16],
        lit: 1, shade: COOL, rim: { color: WARM, a: .22 } });
      baba.castFrom(dyn.aSun, true);
      osman.show(); osman.place(.62, 0, -1.4, cam, tint);
      osman.draw({ expr: t >= P(13, .4) ? 'surprised' : 'smile', look: t >= P(13, .4) ? .8 : -.7, mouth: mouth('MURAT'), blink: bl(2, P(13, .4)),
        armL: [26, 16], armR: talking('MURAT') ? [50 + Math.sin(t * 5) * 10, 28] : [24, 16], lit: 1, shade: COOL, rim: { color: WARM, a: .22 } });
      osman.castFrom(dyn.aSun, true);
      if (op > .3) {   // kapı aralığında Mahmut'un karanlık silüeti
        mahmut.show(); mahmut.place(2.05, 0, -2.35, cam, [.55, .52, .55]);
        mahmut.draw({ expr: 'angry', look: -.6, blink: 0, propR: 'tufek', armR: [62, 58], armL: [70, 62], lit: -1, shade: '#3a3440' });
      }
    }
  } else {
    // ahırın içi: Mahmut, tüfekle
    mahmut.show(); mahmut.place(100.2, 0, -.9, cam, tint);
    const sp = talking('YUSUF');
    mahmut.draw({ expr: sp ? 'smug' : 'angry', look: .85, mouth: mouth('YUSUF'), blink: bl(3), lean: -4,
      propR: 'tufek', armR: [62, 58], armL: [70, 62], lit: 1, shade: COOL, rim: { color: WARM, a: .3 } });
    mahmut.castFrom(dyn.hSun, true);
    dyn.ray.material.uniforms.uT.value = t;
  }
  fx.dust.update(t);

  const focusOn = (p, coc, range) => ({ focus: cam.position.distanceTo(p), coc, range });
  let look;
  if (here === 'avlu') {
    look = { ...focusOn(V(0, 1.2, -1.5), 3.2, 4.5), sat: 1.12, lift: [.09, .095, .1], bloom: .16, vignette: .08, tint: [.98, .98, .98] };
    C.scene.fog = new THREE.FogExp2('#d4e4f0', .01);
  } else {
    look = { ...focusOn(V(100.2, 1.3, -.9), 3.2, 3.5), sat: 1.1, lift: [.09, .09, .095], bloom: .18, vignette: .1, tint: [.98, .97, .96] };
    C.scene.fog = new THREE.FogExp2('#e6d8c4', .018);
  }
  // başlık kartı sırasında arka plan bulanık
  if (t >= PS(2) && t < PE(2) + .3) { look.coc = 10; look.range = .5; }
  // flaşlar (ani zoomlar)
  for (const ft of [P(1, .90), P(9, .62), P(13, .35)]) { const d = t - ft; if (d > 0 && d < .25) look.flash = Math.max(look.flash || 0, (1 - d / .25) * .5); }
  // son: kapı açılınca donan kare, renk çekilir
  const fr = ramp(t, P(13, .7), P(13, .9)); if (fr > 0) { look.sat = 1.1 - fr * .7; look.vignette = .1 + fr * .2; }
  look.blur = st.moving > .15 ? 14 : 0;
  return look;
}

// ---------------------------------------------------------------- HABER BÜLTENİ KATMANI (2D)
const AD = { BABA: ['DURMUŞ AĞA', 'Baba'], MURAT: ['OSMAN', 'Büyük oğul'], YUSUF: ['MAHMUT', 'Küçük oğul'] };
const RED = '#d0202a', INK = '#141018';
function rr(g, x, y, w, h, r, fill) { g.fillStyle = fill; g.beginPath(); g.roundRect(x, y, w, h, r); g.fill(); }
function font(g, px, w = 900) { g.font = `${w} ${px}px "Montserrat", "Segoe UI Black", "Arial Black", sans-serif`; }
export function overlay(g, t, ctx) {
  const { W, H } = ctx, u = H / 1080;
  g.save(); g.textBaseline = 'middle';
  // CANLANDIRMA etiketi (her zaman)
  font(g, 22 * u, 800); const cw = g.measureText('● CANLANDIRMA').width + 28 * u;
  rr(g, W - cw - 34 * u, 30 * u, cw, 40 * u, 6 * u, 'rgba(20,16,24,.72)');
  g.fillStyle = '#ff4a4a'; g.fillText('●', W - cw - 20 * u, 51 * u); g.fillStyle = '#fff'; g.fillText('CANLANDIRMA', W - cw - 2 * u, 51 * u);

  // kanca sonu: "SANIK: KENDİ OĞLU" alt bant
  const a1 = ramp(t, P(1, .9), P(1, .93)) * (1 - ramp(t, PE(1) + .3, PE(1) + .5));
  if (a1 > 0) {
    const x = 90 * u - (1 - a1) * 600 * u, y = H * .62;
    font(g, 40 * u); g.textAlign = 'left'; const w1 = g.measureText('ŞÜPHELİ').width + 44 * u, w2 = g.measureText('KENDİ OĞLU').width + 48 * u;
    rr(g, x, y, w1, 74 * u, 4 * u, RED); g.fillStyle = '#fff'; g.fillText('ŞÜPHELİ', x + 22 * u, y + 38 * u);
    rr(g, x + w1, y, w2, 74 * u, 4 * u, '#fff'); g.fillStyle = INK; g.fillText('KENDİ OĞLU', x + w1 + 24 * u, y + 38 * u);
  }

  // P02 başlık kartı
  if (t >= PS(2) - .1 && t < PE(2) + .5) {
    const ai = ramp(t, PS(2) - .1, PS(2) + .25), ao = 1 - ramp(t, PE(2) + .1, PE(2) + .5), a = ai * ao;
    g.globalAlpha = a * .55; g.fillStyle = '#0c0a12'; g.fillRect(0, 0, W, H); g.globalAlpha = 1;
    const bw = W * .62 * ai, cx = W / 2, cy = H * .45;
    rr(g, cx - W * .31, cy - 92 * u, bw, 110 * u, 6 * u, RED);
    g.globalAlpha = a; font(g, 86 * u); g.textAlign = 'left'; g.fillStyle = '#fff';
    g.fillText('DOSYA 1', cx - W * .31 + 36 * u, cy - 36 * u);
    rr(g, cx - W * .31, cy + 26 * u, W * .62 * ramp(t, PS(2) + .1, PS(2) + .45), 84 * u, 6 * u, '#fff');
    font(g, 58 * u); g.fillStyle = INK; g.fillText('BAYRAM SABAHI', cx - W * .31 + 36 * u, cy + 70 * u);
    font(g, 26 * u, 700); g.fillStyle = '#f0e6d8'; g.fillText('Gerçek Yargıtay kararından canlandırma  •  İsimler değiştirildi', cx - W * .31, cy + 160 * u);
    g.globalAlpha = 1;
  }

  // P03 "Karar diyor ki": belge kartı + fosforlu kalem
  const ab = ramp(t, P(3, .66), P(3, .72)) * (1 - ramp(t, PE(3) + .1, PE(3) + .35));
  if (ab > 0) {
    const w = 640 * u, h = 250 * u, x = W - w - 80 * u + (1 - ab) * 700 * u, y = H * .2;
    g.save(); g.translate(x + w / 2, y + h / 2); g.rotate(-.025); g.translate(-w / 2, -h / 2);
    g.shadowColor = 'rgba(0,0,0,.45)'; g.shadowBlur = 30 * u; rr(g, 0, 0, w, h, 4 * u, '#f6f0e2'); g.shadowColor = 'transparent';
    font(g, 22 * u, 800); g.textAlign = 'left'; g.fillStyle = RED; g.fillText('YARGITAY KARARINDAN', 32 * u, 40 * u);
    g.fillStyle = '#c9bfa8'; g.fillRect(32 * u, 62 * u, w - 64 * u, 2 * u);
    const hl = ramp(t, P(3, .74), P(3, .92));
    g.fillStyle = 'rgba(255,214,0,.75)'; g.fillRect(28 * u, 96 * u, (w - 56 * u) * hl, 46 * u);
    font(g, 34 * u, 800); g.fillStyle = INK; g.fillText('"uzun süre gizleniyor,', 36 * u, 120 * u);
    g.fillStyle = 'rgba(255,214,0,.75)'; g.fillRect(28 * u, 150 * u, (w - 240 * u) * clamp(hl * 2 - 1, 0, 1), 46 * u);
    g.fillStyle = INK; g.fillText('pusu kuruyor"', 36 * u, 174 * u);
    font(g, 20 * u, 700); g.fillStyle = '#6a6070'; g.fillText('Tespit: olay yeri, ahır', 36 * u, 222 * u);
    g.restore();
  }

  // konuşan karakter isim etiketi (ilk satırında)
  const seen = new Set();
  for (const l of dyn.lines) {
    if (!AD[l.kar] || seen.has(l.kar)) continue; seen.add(l.kar);
    const a = ramp(t, l.s, l.s + .2) * (1 - ramp(t, l.s + 2.6, l.s + 2.9));
    if (a <= 0) continue;
    const [ad, rol] = AD[l.kar], x = 80 * u - (1 - a) * 400 * u, y = H * .66;
    font(g, 38 * u); g.textAlign = 'left'; const w1 = g.measureText(ad).width + 44 * u;
    rr(g, x, y, 12 * u, 92 * u, 2 * u, RED); rr(g, x + 12 * u, y, w1, 54 * u, 2 * u, '#fff');
    g.fillStyle = INK; g.fillText(ad, x + 32 * u, y + 28 * u);
    font(g, 24 * u, 700); const w2 = g.measureText(rol).width + 44 * u;
    rr(g, x + 12 * u, y + 54 * u, w2, 38 * u, 2 * u, 'rgba(20,16,24,.85)'); g.fillStyle = '#fff'; g.fillText(rol, x + 32 * u, y + 74 * u);
  }

  // alt kayan bant + saat (P03'ten sonra)
  const at = ramp(t, PS(3), PS(3) + .4) * (1 - ramp(t, P(13, .7), P(13, .8)));
  if (at > 0) {
    const bh = 54 * u, y = H - bh - (1 - at) * bh;
    g.fillStyle = 'rgba(14,10,18,.88)'; g.fillRect(0, y, W, bh);
    const msg = 'GERÇEK YARGITAY KARARINDAN CANLANDIRMA   ●   BİR KURBAN BAYRAMI SABAHI, BİR KÖY AVLUSU   ●   İSİMLER VE YERLER DEĞİŞTİRİLDİ   ●   ';
    font(g, 26 * u, 800); g.textAlign = 'left'; g.fillStyle = '#fff';
    const mw = g.measureText(msg).width, off = (t * 120 * u) % mw;
    g.save(); g.beginPath(); g.rect(330 * u, y, W, bh); g.clip();
    for (let x = 330 * u - off; x < W; x += mw) g.fillText(msg, x, y + bh / 2);
    g.restore();
    g.fillStyle = RED; g.fillRect(0, y, 200 * u, bh); g.fillStyle = '#fff'; font(g, 28 * u); g.fillText('DOSYA 1', 30 * u, y + bh / 2);
    // bayram sabahı saati: 06:38'den akar
    const mins = 6 * 60 + 38 + Math.floor((t - PS(3)) / 6), hh = String(Math.floor(mins / 60)).padStart(2, '0'), mm = String(mins % 60).padStart(2, '0');
    g.fillStyle = '#fff'; g.fillRect(200 * u, y, 130 * u, bh); g.fillStyle = INK; font(g, 28 * u); g.fillText(`${hh}:${mm}`, 222 * u, y + bh / 2);
  }

  // son: donan kare + "DEVAM EDİYOR"
  const ae = ramp(t, P(13, .75), P(13, .9));
  if (ae > 0) {
    g.globalAlpha = ae; font(g, 64 * u); g.textAlign = 'center';
    const tw = g.measureText('▶  DEVAM EDİYOR').width + 80 * u;
    rr(g, W / 2 - tw / 2, H * .44, tw, 104 * u, 6 * u, RED); g.fillStyle = '#fff'; g.fillText('▶  DEVAM EDİYOR', W / 2, H * .44 + 54 * u);
    g.globalAlpha = 1;
  }
  g.restore();
}
