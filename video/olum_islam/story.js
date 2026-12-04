// Dinlere göre ölü defni — 1. bölüm İslam (yumurta kafa stili). Deneme sahnesi: P01 + P02.
// P01 kanca: gün batımında kabristan yolu, omuzlarda yeşil örtülü tabut, önde imam. "Neden bu kadar acele?" → tabuta yakın.
// P02 "Bakın, İslam'da ölüm bir son değil, bir yolculuğun kapısı." → imam → kamera güneşe doğru yükselir.
// Kural: ölü bedeni hiç görünmez; tabut kapalı ve örtülü. Yazı/hat yok (kutsal metin taklidi yok).
import * as THREE from 'three';
import { painted, flat, rng, D } from '/engine/src/paint.js';
import { Toon, blinkAt } from '/engine/src/toon.js';
import { CamPath } from '/engine/src/camera.js';
import { Smoke } from '/engine/src/fx.js';
import { vistaMat } from '/engine/src/vista.js';

export const NAME = 'olum-islam';
export const FPS = 30;
export let DUR = 11;
export const CUES = [];
export const LOOK = {
  imam:   { hat: 'sarik-big', beard: '#e8e2da', mustache: '#d4ccc2', body: 'robe', cloth: '#2c5a4c', trim: '#d9c48a', height: 1.74 },
  ogul:   { hat: 'kulah', hatColor: '#3a3a44', cloth: '#4a5a72', mustache: '#3a2a24', buttons: '#2a2a30', height: 1.72 },
  anne:   { hat: 'basortu', hatColor: '#7a6a96', hatTrim: '#efe9f6', body: 'robe', cloth: '#5a4e6e', height: 1.62 },
  komsu:  { hat: 'basortu', hatColor: '#4f6a5a', body: 'robe', cloth: '#8a5a3e', apron: true, height: 1.58 },
  torun:  { cloth: '#c8643a', hair: '#4a3020', height: 1.2, headW: 262, headH: 246 },
  gassal: { hat: 'kulah', hatColor: '#e8e4dc', beard: '#5a4a40', cloth: '#e8e4dc', apron: true, height: 1.68 },
  adam1:  { hat: 'kulah', hatColor: '#5a3a2a', cloth: '#6a6a5a', mustache: '#4a3020', height: 1.7 },
  adam2:  { cloth: '#3a4a3a', hair: '#2a2020', beard: '#3a2a24', height: 1.75 },
};

const V = (...a) => new THREE.Vector3(...a);
let C, PT = {}, cast = {}, fx = {}, dyn = {};
const P = (k, f = 0) => { const p = PT['P' + String(k).padStart(2, '0')]; return p.s + (p.e - p.s) * f; };
const PS = k => P(k, 0), PE = k => P(k, 1);

function cnv(w, h) { const c = document.createElement('canvas'); c.width = w; c.height = h; return [c, c.getContext('2d')]; }
function tx(c, rep = [1, 1]) { const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...rep); return t; }
const sh = (hex, k) => { const c = new THREE.Color(hex); c.multiplyScalar(k); return '#' + c.getHexString(); };
function dab(g, w, h, base, n, r, amt, seed, a0 = .25) { const R = rng(seed);
  for (let i = 0; i < n; i++) { g.fillStyle = sh(base, 1 + (R() - .5) * amt); g.globalAlpha = a0 + R() * .3; g.beginPath(); g.ellipse(R() * w, R() * h, r * (.4 + R()), r * (.25 + R() * .4), R() * 3.14, 0, 6.29); g.fill(); }
  g.globalAlpha = 1; }
function grassTex(rep) { const [c, g] = cnv(1024, 1024); g.fillStyle = '#7a8a4a'; g.fillRect(0, 0, 1024, 1024); dab(g, 1024, 1024, '#7a8a4a', 900, 26, .35, 3);
  const R = rng(4); g.globalAlpha = .45; g.strokeStyle = '#4e6234'; g.lineWidth = 2; for (let i = 0; i < 800; i++) { const x = R() * 1024, y = R() * 1024; g.beginPath(); g.moveTo(x, y); g.lineTo(x + (R() - .5) * 6, y - 8 - R() * 8); g.stroke(); }
  g.globalAlpha = 1; return tx(c, rep); }
function pathTex(rep) { const [c, g] = cnv(512, 512); g.fillStyle = '#c8a070'; g.fillRect(0, 0, 512, 512); dab(g, 512, 512, '#c8a070', 500, 18, .3, 7);
  const R = rng(8); g.fillStyle = '#9a7650'; for (let i = 0; i < 90; i++) { g.globalAlpha = .6; g.beginPath(); g.ellipse(R() * 512, R() * 512, 4 + R() * 6, 3 + R() * 4, R() * 3, 0, 6.29); g.fill(); }
  g.globalAlpha = 1; return tx(c, rep); }
function leafTex(base) { const [c, g] = cnv(512, 512); g.fillStyle = base; g.fillRect(0, 0, 512, 512); dab(g, 512, 512, base, 420, 22, .45, 13, .35);
  const R = rng(14); g.strokeStyle = sh(base, .66); g.lineWidth = 2.4; g.globalAlpha = .55; for (let i = 0; i < 120; i++) { const x = R() * 512, y = R() * 512; g.beginPath(); g.arc(x, y, 9 + R() * 8, Math.PI * .1, Math.PI * .9); g.stroke(); }
  g.globalAlpha = 1; return tx(c, [2, 3]); }
function stoneTex2() { const [c, g] = cnv(256, 512); g.fillStyle = '#d8cfbc'; g.fillRect(0, 0, 256, 512); dab(g, 256, 512, '#d8cfbc', 200, 16, .25, 31); return tx(c); }
// tabut örtüsü: koyu yeşil kumaş, açık kenar şeridi (yazı yok)
function clothTex() { const [c, g] = cnv(512, 512); g.fillStyle = '#1f5a3e'; g.fillRect(0, 0, 512, 512); dab(g, 512, 512, '#1f5a3e', 260, 24, .3, 41);
  g.strokeStyle = '#d8c27a'; g.lineWidth = 14; g.strokeRect(22, 22, 468, 468); g.lineWidth = 3; g.strokeRect(44, 44, 424, 424);
  g.globalAlpha = .25; g.strokeStyle = '#0e3a26'; g.lineWidth = 4; for (let y = 0; y < 512; y += 22) { g.beginPath(); g.moveTo(0, y); g.bezierCurveTo(170, y + 8, 340, y - 8, 512, y); g.stroke(); }
  g.globalAlpha = 1; return tx(c); }

function pano(w, h, azDeg, el0, el1) { const [c, g] = cnv(w, h); return { c, g, w, h, X: r => w * (.5 + r / azDeg), Y: e => h * (1 - (e - el0) / (el1 - el0)), s: w / azDeg }; }
// gün batımı: turuncu-pembe gök, ufukta güneş, mor tepeler, uzakta kubbe + iki minare (genel siluet), servi sırası
function sunsetTex() {
  const Pn = pano(4096, 1800, 100, -14, 30), { g } = Pn;
  const sky = g.createLinearGradient(0, 0, 0, Pn.Y(0)); sky.addColorStop(0, D('#4e4e9e')); sky.addColorStop(.45, D('#b8628e')); sky.addColorStop(.8, D('#ee9456')); sky.addColorStop(1, D('#ffd08a'));
  g.fillStyle = sky; g.fillRect(0, 0, Pn.w, Pn.h);
  const R = rng(41);
  for (let i = 0; i < 9; i++) { g.fillStyle = D(i % 2 ? '#f6a878' : '#e07a8a', .5); const y = Pn.Y(8 + R() * 16), x = R() * Pn.w; g.beginPath(); g.ellipse(x, y, 180 + R() * 260, 14 + R() * 14, 0, 0, 6.29); g.fill(); }
  const sx = Pn.X(0), sy = Pn.Y(4.5), sr = Pn.s * 3.6;
  const gr = g.createRadialGradient(sx, sy, 0, sx, sy, sr * 3.2); gr.addColorStop(0, 'rgba(255,240,200,1)'); gr.addColorStop(.33, 'rgba(255,220,150,.9)'); gr.addColorStop(1, 'rgba(255,190,120,0)');
  g.fillStyle = gr; g.beginPath(); g.arc(sx, sy, sr * 3.2, 0, 6.29); g.fill(); g.fillStyle = '#fff6e0'; g.beginPath(); g.arc(sx, sy, sr, 0, 6.29); g.fill();
  for (const [col, base, amp, seed] of [['#8a5a8a', 2.6, 2.2, 5], ['#5a3e6e', 1.2, 1.4, 6]]) {
    const r = rng(seed); g.fillStyle = D(col); g.beginPath(); g.moveTo(0, Pn.h);
    for (let x = 0; x <= Pn.w; x += 64) g.lineTo(x, Pn.Y(base + Math.sin(x * .002 + seed) * amp * .5 + r() * amp * .3)); g.lineTo(Pn.w, Pn.h); g.closePath(); g.fill(); }
  const ink = D('#2a1e46'), col = D('#3e2e5e'); g.fillStyle = col; g.strokeStyle = ink; g.lineWidth = 3;
  const mx = Pn.X(-22), y0 = Pn.Y(1.6), r = 46;
  g.beginPath(); g.rect(mx - r * 1.6, y0 - r * 1.1, r * 3.2, r * 1.1); g.fill(); g.stroke();
  g.beginPath(); g.arc(mx, y0 - r * 1.1, r, Math.PI, 0); g.fill(); g.stroke();
  for (const s of [-1, 1]) { const x = mx + s * r * 2.2, h = 170; g.beginPath(); g.rect(x - 6, y0 - h, 12, h); g.fill(); g.stroke(); g.beginPath(); g.moveTo(x - 7, y0 - h); g.lineTo(x, y0 - h - 30); g.lineTo(x + 7, y0 - h); g.closePath(); g.fill(); g.stroke(); g.fillRect(x - 10, y0 - h * .7, 20, 6); }
  g.fillStyle = D('#3a2a4a'); g.beginPath(); g.moveTo(0, Pn.h); for (let x = 0; x <= Pn.w; x += 64) g.lineTo(x, Pn.Y(.3 + Math.sin(x * .004) * .3)); g.lineTo(Pn.w, Pn.h); g.closePath(); g.fill();
  for (let i = 0; i < 26; i++) { const x = R() * Pn.w; if (Math.abs(x - sx) < 160) continue; const h = 70 + R() * 90, y = Pn.Y(.4); g.beginPath(); g.moveTo(x, y - h); g.quadraticCurveTo(x + 16, y - h * .4, x + 10, y); g.lineTo(x - 10, y); g.quadraticCurveTo(x - 16, y - h * .4, x, y - h); g.fill(); }
  const t = new THREE.CanvasTexture(Pn.c); t.colorSpace = THREE.SRGBColorSpace; return t;
}
function shadows(g) { g.traverse(o => { if (!o.isMesh) return; if (o.material.isMeshLambertMaterial) o.receiveShadow = true;
  if (/Box|Cylinder|Sphere|Cone/.test(o.geometry.type) && !o.userData.noShadow) o.castShadow = true; }); }
function sun(color, intensity, dir, target, { size = 2048, ext = 9, far = 70 } = {}) {
  const l = new THREE.DirectionalLight(color, intensity); l.position.copy(V(...target).addScaledVector(V(...dir).normalize(), -30)); l.target.position.set(...target);
  l.castShadow = true; l.shadow.mapSize.set(size, size); Object.assign(l.shadow.camera, { left: -ext, right: ext, top: ext, bottom: -ext, near: 1, far });
  l.shadow.bias = -.0006; l.shadow.normalBias = .03; l.shadow.radius = 3; return l; }

function cypress(g, x, z, h, mat) { const m = new THREE.Mesh(new THREE.ConeGeometry(h * .11, h, 9, 4), mat); m.position.set(x, h / 2 + .2, z);
  const p = m.geometry.attributes.position, R = rng(Math.round(Math.abs(x * 31 + z * 17)) + 1);
  for (let i = 0; i < p.count; i++) { const y = p.getY(i); if (y > -h / 2 + .01 && y < h / 2 - .01) { p.setX(i, p.getX(i) * (1 + (R() - .5) * .25)); p.setZ(i, p.getZ(i) * (1 + (R() - .5) * .25)); } }
  m.geometry.computeVertexNormals(); g.add(m);
  const t = new THREE.Mesh(new THREE.CylinderGeometry(.06, .08, .4, 6), flat('#5a3e32')); t.position.set(x, .2, z); g.add(t); }
// mezar taşı: dik taş; bazılarının tepesinde sarık biçimi (Osmanlı mezar taşı geleneği), önünde taş çerçeve
function gravestone(g, x, z, s, mat, turban, rot = 0) {
  const grp = new THREE.Group(); grp.position.set(x, 0, z); grp.rotation.y = rot; grp.rotation.z = (rng(Math.round(Math.abs(x * 97)) + 1)() - .5) * .12;
  const b = new THREE.Mesh(new THREE.BoxGeometry(.34 * s, .8 * s, .09 * s), mat); b.position.y = .4 * s; grp.add(b);
  if (turban) { const t = new THREE.Mesh(new THREE.SphereGeometry(.17 * s, 14, 10), mat); t.scale.y = .8; t.position.y = .86 * s; grp.add(t); }
  else { const c = new THREE.Mesh(new THREE.CylinderGeometry(.17 * s, .17 * s, .09 * s, 16), mat); c.rotation.x = Math.PI / 2; c.position.y = .8 * s; grp.add(c); }
  const f = new THREE.Mesh(new THREE.BoxGeometry(.42 * s, .1, 1.3 * s), mat); f.position.set(0, .05, .62 * s); grp.add(f);
  g.add(grp); }
// tabut: kutu + üçgen kapak, yeşil örtü; taşıma sırıkları
function coffin() { const grp = new THREE.Group(), cl = painted(clothTex(), { emissive: '#2a4a36', emissiveIntensity: .55 });
  const body = new THREE.Mesh(new THREE.BoxGeometry(.56, .34, 1.9), cl); grp.add(body);
  const lid = new THREE.Mesh(new THREE.CylinderGeometry(.36, .36, 1.9, 3, 1), cl); lid.rotation.x = Math.PI / 2; lid.rotation.y = Math.PI; lid.scale.set(1, 1, .55); lid.position.y = .2; grp.add(lid);
  const wood = flat('#6a4630'); for (const s of [-1, 1]) { const r = new THREE.Mesh(new THREE.BoxGeometry(.05, .05, 2.6), wood); r.position.set(s * .32, -.17, 0); grp.add(r); }
  return grp; }

function buildSet(scene) {
  const g = new THREE.Group(); scene.add(g);
  const grass = new THREE.Mesh(new THREE.PlaneGeometry(40, 60), painted(grassTex([8, 12]))); grass.rotation.x = -Math.PI / 2; grass.position.z = -10; g.add(grass);
  const path = new THREE.Mesh(new THREE.PlaneGeometry(2.2, 60), painted(pathTex([1, 20]))); path.rotation.x = -Math.PI / 2; path.position.set(0, .006, -10); g.add(path);
  const leaf = painted(leafTex('#2f5a3e')), stone = painted(stoneTex2());
  for (let i = 0; i < 9; i++) { const z = 4 - i * 3.4; cypress(g, -2.4 - (i % 2) * .5, z, 5.5 + (i % 3) * .8, leaf); cypress(g, 2.5 + (i % 2) * .4, z - 1.5, 5 + ((i + 1) % 3) * .9, leaf); }
  const R = rng(77);
  for (let i = 0; i < 40; i++) { const side = i % 2 ? 1 : -1, x = side * (1.7 + R() * 5), z = 3 - R() * 26; gravestone(g, x, z, .8 + R() * .5, stone, R() < .4, (R() - .5) * .3); }
  const far = new THREE.Mesh(new THREE.CylinderGeometry(70, 70, 80, 48, 1, true), vistaMat(sunsetTex(), { yaw: Math.PI, az: 100 * Math.PI / 180, el: [-14 * Math.PI / 180, 30 * Math.PI / 180], gain: 1.3 }));
  far.material.side = THREE.BackSide; g.add(far);
  dyn.coffin = coffin(); g.add(dyn.coffin);
  scene.add(new THREE.HemisphereLight('#9a8ae0', '#5a4a5a', 1.7));
  const SUN = [0, -.3, 1]; dyn.sun = V(...SUN).normalize();
  const s = sun('#ffa860', 3.0, SUN, [0, 0, -2], { ext: 12 }); scene.add(s); scene.add(s.target);
  const fill = new THREE.DirectionalLight('#b8a8ff', .85); fill.position.set(3, 4, 10); fill.target.position.set(0, 1, -2); scene.add(fill); scene.add(fill.target);
  shadows(g);
}

// alay: ağır yürüyüş (0,42 m/sn); zP(t) = tabutun orta noktası
const SPEED = .42, Z0 = -4.6;
const zP = t => Z0 + t * SPEED;

function cameraPath() {
  const z = zP;
  const k = [
    { t: 0, pos: [1.6, 2.9, z(0) + 7.4], look: [0, 1.2, z(0) - .4], fov: 44, creep: .22, drift: .03 },
    { t: P(1, .5), dur: P(1, .5) - .1, pos: [1.3, 2.7, z(P(1, .5)) + 5.6], look: [0, 1.25, z(P(1, .5)) - .2], fov: 44, creep: .24 },
    { t: P(1, .62) + .05, dur: .3, move: 'whip', pos: [2.4, 2.6, z(P(1, .62)) + 1.7], look: [0, 1.55, z(P(1, .62)) - .1], fov: 42, creep: .3 },
    { t: PE(1) + .2, dur: PE(1) - P(1, .62), pos: [2.1, 2.5, z(PE(1)) + 1.4], look: [0, 1.55, z(PE(1)) - .1], fov: 40, creep: .28 },
    { t: PS(2) + .15, dur: .3, move: 'whip', pos: [.5, 1.3, z(PS(2)) + 5.0], look: [0, 1.4, z(PS(2)) + 2.6], fov: 42, creep: .26 },
    { t: P(2, .55), dur: P(2, .55) - PS(2) - .3, pos: [.4, 1.5, z(P(2, .55)) + 5.6], look: [0, 1.5, z(P(2, .55)) + 2.3], fov: 44, creep: .2 },
    { t: DUR, dur: DUR - P(2, .55) - .1, pos: [0, 2.9, z(DUR) + 7.8], look: [0, 3.0, -40], fov: 50, creep: .14 },
  ];
  return new CamPath(k, { fps: FPS });
}

export async function setup(ctx) {
  C = ctx;
  for (const w of ctx.words) { const p = PT[w.part] ||= { s: w.start, e: w.end }; p.s = Math.min(p.s, w.start); p.e = Math.max(p.e, w.end); }
  DUR = Math.ceil((ctx.words[ctx.words.length - 1].end + 1.4) * FPS) / FPS;
  const { scene } = ctx; scene.background = new THREE.Color('#d88a6a');
  buildSet(scene);
  for (const n of Object.keys(LOOK)) cast[n] = new Toon(LOOK[n], scene);
  fx.motes = new Smoke(scene, { color: '#fff0d0', maxPoints: 300, H: ctx.H, additive: true, near: 2.2 });
  const hash = (i, k) => { const x = Math.sin(i * 12.9898 + k * 78.233) * 43758.5453; return x - Math.floor(x); };
  fx.motes.wisps.push({ n: 160, size: .009, alpha: .5, speed: .04, on: () => true,
    path: (u, t, i) => [(hash(i, 1) - .5) * 6 + Math.sin(t * .5 + i) * .06, .4 + hash(i, 2) * 2.6 + (u - .5) * .3, zP(t) + 1 - hash(i, 3) * 5] });
  dyn.cam = cameraPath();
  const cue = (t, type, extra = {}) => CUES.push({ t: +t.toFixed(3), type, ...extra });
  cue(P(1, .62) - .1, 'whoosh'); cue(PS(2) + .05, 'whoosh'); cue(PS(2) + .2, 'whoosh');
  cue(0, 'birds', { dur: DUR }); cue(0, 'steps', { dur: DUR }); cue(P(2, .6), 'shimmer'); cue(P(2, .55), 'evening', { dur: DUR - P(2, .55) });
}

const WARM = '#ffb070', SHADE = '#cfc4ec';
export function frame(t, ctx) {
  const { cam } = ctx, st = dyn.cam.apply(cam, t);
  for (const c of Object.values(cast)) c.hide();
  const tint = [1, .98, .97], zc = zP(t), step = t * 2.6;
  const bl = (seed, ...sw) => blinkAt(t, seed, sw);
  const walker = (n, x, z, ph, extra = {}) => { const c = cast[n]; c.show(); c.place(x, 0, z, cam, tint);
    c.draw({ expr: 'neutral', look: 0, lookY: -.15, blink: bl(Math.round(x * 7 + 20)), bob: -Math.abs(Math.sin(step + ph)) * 7, lean: Math.sin(step + ph) * .8,
      lit: 1, shade: SHADE, rim: { color: WARM, a: .5 }, ...extra }); c.castFrom(dyn.sun, true); };
  walker('imam', 0, zc + 2.6, 0, { expr: t >= PS(2) ? 'focused' : 'neutral', lookY: t >= P(2, .5) ? -.6 : -.1, gazeY: t >= P(2, .5) ? -1 : 0, armL: [18, 30], armR: [18, 30] });
  const up = [165, 10], dn = [14, 8];
  walker('ogul', -.56, zc + .62, .4, { armR: up, armL: dn, expr: 'worried', lookY: -.1 });
  walker('gassal', .56, zc + .62, 1.9, { armL: up, armR: dn });
  walker('adam1', -.56, zc - .62, 2.6, { armR: up, armL: dn });
  walker('adam2', .56, zc - .62, 1.2, { armL: up, armR: dn });
  dyn.coffin.position.set(0, 1.5 + Math.sin(step * 2) * .012, zc); dyn.coffin.rotation.z = Math.sin(step) * .015;
  const st2 = (n, x, z, extra = {}) => { const c = cast[n]; c.show(); c.place(x, 0, z, cam, tint);
    c.draw({ expr: 'worried', look: x < 0 ? .5 : -.5, lookY: 0, blink: bl(Math.round(x * 11 + 40)), lit: 1, shade: SHADE, rim: { color: WARM, a: .5 }, armL: [16, 10], armR: [16, 10], ...extra }); c.castFrom(dyn.sun, true); };
  st2('anne', -1.55, -1.4, { armR: [40, 60] }); st2('torun', -1.1, -1.1, { expr: 'neutral' }); st2('komsu', -2.0, -2.2);
  fx.motes.update(t);
  const focus = t < P(1, .62) ? cam.position.distanceTo(V(0, 1.2, zc + .5)) : t < PS(2) ? cam.position.distanceTo(V(0, 1.6, zc)) : cam.position.distanceTo(V(0, 1.35, zc + 2.6));
  const look = { focus, coc: t >= P(2, .55) ? 2 : 4, range: 4, sat: 1.16, lift: [.11, .09, .15], bloom: .95, vignette: .24, tint: [1.04, .98, .96] };
  look.blur = st.moving > .15 ? 16 : 0;
  return look;
}
