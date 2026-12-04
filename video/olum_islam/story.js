// Dinlere göre ölü defni — 1. bölüm İslam (yumurta kafa, AÇIK TEMA: aydınlık gündüz). Ses: Charon, P01–P10.
// Setler (x ekseninde ayrı; kamera hangi setteyse o görünür):
//   A x≈0   kabristan yolu (servi, beyaz mezar taşları, açık mavi gök) — P01–P02 alay, P07–P08 kabir (z≈-16)
//   B x≈200 ev odası (aydınlık pencere, örtülü yatak) — P03 ilk iş, P09 komşu tencereyle gelir
//   C x≈300 yıkama yeri (çini duvar, perde, buhar) — P04 gusül; masa: kefen bezleri 3 / 5, zengin-fakir — P05
//   D x≈400 cami avlusu, musalla taşı, saf — P06 cenaze namazı (rükû/secde yok: çarpılı simgeler, 4 tekbir)
//   E x≈500 sıra mezar taşları "menü": İslam ✓, sıradaki (alev = Hinduizm) parlar — P10
// Kurallar: ölü bedeni hiç görünmez (yalnız örtü / kefen içinde, yüz yok); yazı/hat yok; dil bağımsız simgeler.
import * as THREE from 'three';
import { painted, flat, rng, D, woodTex, stoneTex, tileTex } from '/engine/src/paint.js';
import { Toon, blinkAt, flap } from '/engine/src/toon.js';
import { CamPath } from '/engine/src/camera.js';
import { Smoke, glow } from '/engine/src/fx.js';
import { vistaMat } from '/engine/src/vista.js';

export const NAME = 'olum-islam';
export const FPS = 30;
export let DUR = 52;
export const CUES = [];
export const LOOK = {
  imam:   { hat: 'sarik-big', beard: '#e8e2da', mustache: '#d4ccc2', body: 'robe', cloth: '#2c5a4c', trim: '#d9c48a', height: 1.74 },
  ogul:   { hat: 'kulah', hatColor: '#3a3a44', cloth: '#4a5a72', mustache: '#3a2a24', buttons: '#2a2a30', height: 1.72 },
  anne:   { hat: 'basortu', hatColor: '#7a6a96', hatTrim: '#efe9f6', body: 'robe', cloth: '#5a4e6e', height: 1.62 },
  komsu:  { hat: 'basortu', hatColor: '#4f6a5a', body: 'robe', cloth: '#8a5a3e', apron: true, height: 1.58 },
  torun:  { cloth: '#c8643a', hair: '#4a3020', height: 1.2, headW: 262, headH: 246 },
  gassal: { hat: 'kulah', hatColor: '#e8e4dc', beard: '#5a4a40', cloth: '#e8e4dc', apron: true, height: 1.68 },
  adam1:  { hat: 'kulah', hatColor: '#5a3a2a', cloth: '#6a6a5a', mustache: '#4a3020', pocket: true, height: 1.7 },
  adam2:  { cloth: '#3a4a3a', hair: '#2a2020', beard: '#3a2a24', height: 1.75 },
  zengin: { hat: 'sarik', cloth: '#7a2a3a', trim: '#e0b84a', sash: '#e0b84a', body: 'robe', mustache: '#3a2a24', height: 1.72 },
};
const EXTRA = [['adam1', 'c1'], ['adam2', 'c2'], ['ogul', 'c3'], ['gassal', 'c4']];

const V = (...a) => new THREE.Vector3(...a);
const lerp = (a, b, u) => a + (b - a) * u;
const S = x => x <= 0 ? 0 : x >= 1 ? 1 : x * x * (3 - 2 * x), ramp = (t, a, b) => S((t - a) / (b - a));
let C, PT = {}, cast = {}, sets = {}, fx = {}, dyn = {};
const P = (k, f = 0) => { const p = PT['P' + String(k).padStart(2, '0')]; return p.s + (p.e - p.s) * f; };
const PS = k => P(k, 0), PE = k => P(k, 1);

function cnv(w, h) { const c = document.createElement('canvas'); c.width = w; c.height = h; return [c, c.getContext('2d')]; }
function tx(c, rep = [1, 1]) { const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...rep); return t; }
const sh = (hex, k) => { const c = new THREE.Color(hex); c.multiplyScalar(k); return '#' + c.getHexString(); };
function dab(g, w, h, base, n, r, amt, seed, a0 = .25) { const R = rng(seed);
  for (let i = 0; i < n; i++) { g.fillStyle = sh(base, 1 + (R() - .5) * amt); g.globalAlpha = a0 + R() * .3; g.beginPath(); g.ellipse(R() * w, R() * h, r * (.4 + R()), r * (.25 + R() * .4), R() * 3.14, 0, 6.29); g.fill(); }
  g.globalAlpha = 1; }
function grassTex(rep) { const [c, g] = cnv(1024, 1024); g.fillStyle = '#9cc46a'; g.fillRect(0, 0, 1024, 1024); dab(g, 1024, 1024, '#9cc46a', 900, 26, .3, 3);
  const R = rng(4); g.globalAlpha = .4; g.strokeStyle = '#6a9a48'; g.lineWidth = 2; for (let i = 0; i < 800; i++) { const x = R() * 1024, y = R() * 1024; g.beginPath(); g.moveTo(x, y); g.lineTo(x + (R() - .5) * 6, y - 8 - R() * 8); g.stroke(); }
  g.globalAlpha = .8; for (let i = 0; i < 160; i++) { g.fillStyle = ['#ffffff', '#f6e27a', '#f2b8c8'][i % 3]; g.beginPath(); g.arc(R() * 1024, R() * 1024, 3, 0, 6.29); g.fill(); }
  g.globalAlpha = 1; return tx(c, rep); }
function pathTex(rep) { const [c, g] = cnv(512, 512); g.fillStyle = '#ead6ae'; g.fillRect(0, 0, 512, 512); dab(g, 512, 512, '#ead6ae', 500, 18, .2, 7);
  const R = rng(8); g.fillStyle = '#c8ae84'; for (let i = 0; i < 90; i++) { g.globalAlpha = .55; g.beginPath(); g.ellipse(R() * 512, R() * 512, 4 + R() * 6, 3 + R() * 4, R() * 3, 0, 6.29); g.fill(); }
  g.globalAlpha = 1; return tx(c, rep); }
function leafTex(base) { const [c, g] = cnv(512, 512); g.fillStyle = base; g.fillRect(0, 0, 512, 512); dab(g, 512, 512, base, 420, 22, .4, 13, .35);
  const R = rng(14); g.strokeStyle = sh(base, .7); g.lineWidth = 2.4; g.globalAlpha = .5; for (let i = 0; i < 120; i++) { const x = R() * 512, y = R() * 512; g.beginPath(); g.arc(x, y, 9 + R() * 8, Math.PI * .1, Math.PI * .9); g.stroke(); }
  g.globalAlpha = 1; return tx(c, [2, 3]); }
function soilTex(rep = [1, 1]) { const [c, g] = cnv(512, 512); g.fillStyle = '#a8784e'; g.fillRect(0, 0, 512, 512); dab(g, 512, 512, '#a8784e', 600, 16, .3, 17); return tx(c, rep); }
function plainTex(base, seed, rep = [1, 1]) { const [c, g] = cnv(512, 512); g.fillStyle = base; g.fillRect(0, 0, 512, 512); dab(g, 512, 512, base, 260, 30, .12, seed); return tx(c, rep); }
function clothTex() { const [c, g] = cnv(512, 512); g.fillStyle = '#23664a'; g.fillRect(0, 0, 512, 512); dab(g, 512, 512, '#23664a', 260, 24, .25, 41);
  g.strokeStyle = '#e2cc84'; g.lineWidth = 14; g.strokeRect(22, 22, 468, 468); g.lineWidth = 3; g.strokeRect(44, 44, 424, 424);
  g.globalAlpha = .2; g.strokeStyle = '#0e3a26'; g.lineWidth = 4; for (let y = 0; y < 512; y += 22) { g.beginPath(); g.moveTo(0, y); g.bezierCurveTo(170, y + 8, 340, y - 8, 512, y); g.stroke(); }
  g.globalAlpha = 1; return tx(c); }
function pano(w, h, azDeg, el0, el1) { const [c, g] = cnv(w, h); return { c, g, w, h, X: r => w * (.5 + r / azDeg), Y: e => h * (1 - (e - el0) / (el1 - el0)), s: w / azDeg }; }
// açık gündüz göğü: açık mavi, beyaz bulutlar, yeşil tepeler, uzakta açık lavanta cami silueti, servi sırası
function dayTex() {
  const Pn = pano(4096, 1800, 110, -14, 34), { g } = Pn;
  const sky = g.createLinearGradient(0, 0, 0, Pn.Y(0)); sky.addColorStop(0, D('#8cc6ec')); sky.addColorStop(.7, D('#cfe9f7')); sky.addColorStop(1, D('#f1f8fb'));
  g.fillStyle = sky; g.fillRect(0, 0, Pn.w, Pn.h);
  const R = rng(51); g.fillStyle = D('#ffffff', .92);
  for (let i = 0; i < 14; i++) { const x = R() * Pn.w, y = Pn.Y(12 + R() * 16); for (let k = 0; k < 5; k++) { g.beginPath(); g.ellipse(x + k * 52, y - (k % 2) * 18, 70, 30, 0, 0, 6.29); g.fill(); } }
  for (const [col, base, amp, seed] of [['#b8d4a0', 2.8, 2.4, 5], ['#9cc480', 1.4, 1.4, 6]]) {
    const r = rng(seed); g.fillStyle = D(col); g.beginPath(); g.moveTo(0, Pn.h);
    for (let x = 0; x <= Pn.w; x += 64) g.lineTo(x, Pn.Y(base + Math.sin(x * .002 + seed) * amp * .5 + r() * amp * .3)); g.lineTo(Pn.w, Pn.h); g.closePath(); g.fill(); }
  const col = D('#b4b4d6'), ink = D('#8a8ab4'); g.fillStyle = col; g.strokeStyle = ink; g.lineWidth = 3;
  const mx = Pn.X(-20), y0 = Pn.Y(1.8), r = 46;
  g.beginPath(); g.rect(mx - r * 1.6, y0 - r * 1.1, r * 3.2, r * 1.1); g.fill(); g.stroke(); g.beginPath(); g.arc(mx, y0 - r * 1.1, r, Math.PI, 0); g.fill(); g.stroke();
  for (const s of [-1, 1]) { const x = mx + s * r * 2.2, h = 170; g.beginPath(); g.rect(x - 6, y0 - h, 12, h); g.fill(); g.stroke(); g.beginPath(); g.moveTo(x - 7, y0 - h); g.lineTo(x, y0 - h - 30); g.lineTo(x + 7, y0 - h); g.closePath(); g.fill(); g.stroke(); }
  g.fillStyle = D('#86b070'); g.beginPath(); g.moveTo(0, Pn.h); for (let x = 0; x <= Pn.w; x += 64) g.lineTo(x, Pn.Y(.3 + Math.sin(x * .004) * .3)); g.lineTo(Pn.w, Pn.h); g.closePath(); g.fill();
  g.fillStyle = D('#4e7a54');
  for (let i = 0; i < 30; i++) { const x = R() * Pn.w, h = 70 + R() * 90, y = Pn.Y(.4); g.beginPath(); g.moveTo(x, y - h); g.quadraticCurveTo(x + 16, y - h * .4, x + 10, y); g.lineTo(x - 10, y); g.quadraticCurveTo(x - 16, y - h * .4, x, y - h); g.fill(); }
  const t = new THREE.CanvasTexture(Pn.c); t.colorSpace = THREE.SRGBColorSpace; return t;
}
function shadows(g) { g.traverse(o => { if (!o.isMesh) return; if (o.material.isMeshLambertMaterial) o.receiveShadow = true;
  if (/Box|Cylinder|Sphere|Cone|Capsule/.test(o.geometry.type) && !o.userData.noShadow) o.castShadow = true; }); }
function sun(color, intensity, dir, target, { size = 2048, ext = 9, far = 70 } = {}) {
  const l = new THREE.DirectionalLight(color, intensity); l.position.copy(V(...target).addScaledVector(V(...dir).normalize(), -30)); l.target.position.set(...target);
  l.castShadow = true; l.shadow.mapSize.set(size, size); Object.assign(l.shadow.camera, { left: -ext, right: ext, top: ext, bottom: -ext, near: 1, far });
  l.shadow.bias = -.0006; l.shadow.normalBias = .03; l.shadow.radius = 3; return l; }
// simge düzlemi: çizim fonksiyonu → saydam doku (yazı yok, yalnız simge / rakam)
function icon(draw, w, h, px = 512) { const [c, g] = cnv(px, Math.round(px * h / w)); draw(g, c.width, c.height);
  const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: tx(c), transparent: true, depthWrite: false, toneMapped: false })); m.renderOrder = 5; return m; }
const INK = '#2a1a2c';
function circleBg(g, W, H, col) { g.fillStyle = col; g.strokeStyle = INK; g.lineWidth = W * .04; g.beginPath(); g.arc(W / 2, H / 2, W * .44, 0, 6.29); g.fill(); g.stroke(); }
function slash(g, W, H) { g.strokeStyle = '#e04848'; g.lineWidth = W * .08; g.lineCap = 'round'; g.beginPath(); g.arc(W / 2, H / 2, W * .4, 0, 6.29); g.stroke(); g.beginPath(); g.moveTo(W * .22, H * .22); g.lineTo(W * .78, H * .78); g.stroke(); }
function stick(g, W, H, pose) { g.strokeStyle = INK; g.fillStyle = INK; g.lineWidth = W * .05; g.lineCap = 'round'; g.lineJoin = 'round';
  const L = (pts) => { g.beginPath(); pts.forEach(([x, y], i) => i ? g.lineTo(x * W, y * H) : g.moveTo(x * W, y * H)); g.stroke(); };
  if (pose === 'ruku') { g.beginPath(); g.arc(.33 * W, .4 * H, W * .06, 0, 6.29); g.fill(); L([[.38, .42], [.64, .42], [.64, .72]]); L([[.64, .42], [.66, .72]]); L([[.42, .43], [.44, .62]]); }
  else { g.beginPath(); g.arc(.28 * W, .66 * H, W * .06, 0, 6.29); g.fill(); L([[.33, .63], [.56, .5], [.72, .7]]); L([[.56, .5], [.62, .7]]); L([[.36, .66], [.42, .7]]); L([[.2, .72], [.82, .72]]); }
}
function kaaba(g, W, H) { g.fillStyle = '#1e1e24'; g.strokeStyle = INK; g.lineWidth = W * .03; g.fillRect(W * .2, H * .25, W * .6, H * .55); g.strokeRect(W * .2, H * .25, W * .6, H * .55);
  g.fillStyle = '#e0b84a'; g.fillRect(W * .2, H * .36, W * .6, H * .07); }
function flame(g, W, H, col = '#f07a2a') { g.fillStyle = col; g.strokeStyle = INK; g.lineWidth = W * .03; g.beginPath(); g.moveTo(W * .5, H * .12);
  g.bezierCurveTo(W * .78, H * .38, W * .8, H * .62, W * .5, H * .86); g.bezierCurveTo(W * .2, H * .62, W * .24, H * .42, W * .4, H * .3); g.bezierCurveTo(W * .44, H * .44, W * .5, H * .4, W * .5, H * .12); g.closePath(); g.fill(); g.stroke();
  g.fillStyle = '#ffd25a'; g.beginPath(); g.ellipse(W * .5, H * .66, W * .1, H * .14, 0, 0, 6.29); g.fill(); }
// menü taşları için simgeler (genel biçimde, yazı yok)
const SYM = {
  hilal(g, W, H) { g.fillStyle = '#23664a'; g.beginPath(); g.arc(W * .47, H * .5, W * .26, 0, 6.29); g.fill(); g.globalCompositeOperation = 'destination-out'; g.beginPath(); g.arc(W * .57, H * .44, W * .22, 0, 6.29); g.fill(); g.globalCompositeOperation = 'source-over';
    g.beginPath(); for (let k = 0; k < 10; k++) { const a = -Math.PI / 2 + k * Math.PI / 5, r = k % 2 ? W * .04 : W * .095; g.lineTo(W * .7 + Math.cos(a) * r, H * .45 + Math.sin(a) * r); } g.closePath(); g.fill(); },
  alev(g, W, H) { flame(g, W, H); },
  hac(g, W, H) { g.fillStyle = '#4a4a8a'; g.fillRect(W * .44, H * .18, W * .12, H * .64); g.fillRect(W * .26, H * .34, W * .48, H * .12); },
  yildiz(g, W, H) { g.strokeStyle = '#3a5aa8'; g.lineWidth = W * .06; for (const r of [0, Math.PI]) { g.beginPath(); for (let k = 0; k < 3; k++) { const a = r - Math.PI / 2 + k * 2 * Math.PI / 3; g.lineTo(W / 2 + Math.cos(a) * W * .3, H / 2 + Math.sin(a) * W * .3); } g.closePath(); g.stroke(); } },
  teker(g, W, H) { g.strokeStyle = '#c8962a'; g.lineWidth = W * .05; g.beginPath(); g.arc(W / 2, H / 2, W * .28, 0, 6.29); g.stroke(); for (let k = 0; k < 8; k++) { const a = k * Math.PI / 4; g.beginPath(); g.moveTo(W / 2, H / 2); g.lineTo(W / 2 + Math.cos(a) * W * .28, H / 2 + Math.sin(a) * W * .28); g.stroke(); } },
  kase(g, W, H) { g.fillStyle = '#8a6a4a'; g.beginPath(); g.moveTo(W * .26, H * .56); g.lineTo(W * .74, H * .56); g.lineTo(W * .62, H * .78); g.lineTo(W * .38, H * .78); g.closePath(); g.fill(); g.save(); g.translate(W * .25, H * .05); g.scale(.5, .55); flame(g, W, H, '#f0a03a'); g.restore(); },
  balbal(g, W, H) { g.fillStyle = '#7a7a8a'; g.beginPath(); g.ellipse(W / 2, H * .3, W * .12, H * .12, 0, 0, 6.29); g.fill(); g.beginPath(); g.roundRect(W * .34, H * .42, W * .32, H * .42, 10); g.fill(); },
};

// ---------------------------------------------------------------- A: kabristan (x = 0)
function cypress(g, x, z, h, mat) { const m = new THREE.Mesh(new THREE.ConeGeometry(h * .11, h, 9, 4), mat); m.position.set(x, h / 2 + .2, z);
  const p = m.geometry.attributes.position, R = rng(Math.round(Math.abs(x * 31 + z * 17)) + 1);
  for (let i = 0; i < p.count; i++) { const y = p.getY(i); if (y > -h / 2 + .01 && y < h / 2 - .01) { p.setX(i, p.getX(i) * (1 + (R() - .5) * .25)); p.setZ(i, p.getZ(i) * (1 + (R() - .5) * .25)); } }
  m.geometry.computeVertexNormals(); g.add(m); const t = new THREE.Mesh(new THREE.CylinderGeometry(.06, .08, .4, 6), flat('#7a5a42')); t.position.set(x, .2, z); g.add(t); }
function gravestone(g, x, z, s, mat, turban, rot = 0) {
  const grp = new THREE.Group(); grp.position.set(x, 0, z); grp.rotation.y = rot; grp.rotation.z = (rng(Math.round(Math.abs(x * 97)) + 1)() - .5) * .12;
  const b = new THREE.Mesh(new THREE.BoxGeometry(.34 * s, .8 * s, .09 * s), mat); b.position.y = .4 * s; grp.add(b);
  if (turban) { const t = new THREE.Mesh(new THREE.SphereGeometry(.17 * s, 14, 10), mat); t.scale.y = .8; t.position.y = .86 * s; grp.add(t); }
  else { const c = new THREE.Mesh(new THREE.CylinderGeometry(.17 * s, .17 * s, .09 * s, 16), mat); c.rotation.x = Math.PI / 2; c.position.y = .8 * s; grp.add(c); }
  const f = new THREE.Mesh(new THREE.BoxGeometry(.42 * s, .1, 1.3 * s), mat); f.position.set(0, .05, .62 * s); grp.add(f); g.add(grp); }
function coffin() { const grp = new THREE.Group(), cl = painted(clothTex(), { emissive: '#1a3a2a', emissiveIntensity: .25 });
  grp.add(new THREE.Mesh(new THREE.BoxGeometry(.56, .34, 1.9), cl));
  const lid = new THREE.Mesh(new THREE.CylinderGeometry(.36, .36, 1.9, 3, 1), cl); lid.rotation.x = Math.PI / 2; lid.rotation.y = Math.PI; lid.scale.set(1, 1, .55); lid.position.y = .2; grp.add(lid);
  const wood = flat('#7a5236'); for (const s of [-1, 1]) { const r = new THREE.Mesh(new THREE.BoxGeometry(.05, .05, 2.6), wood); r.position.set(s * .32, -.17, 0); grp.add(r); }
  return grp; }
function vista(g, yaw = Math.PI) { const far = new THREE.Mesh(new THREE.CylinderGeometry(70, 70, 80, 48, 1, true), vistaMat(dyn.dayTex ||= dayTex(), { yaw, az: 110 * Math.PI / 180, el: [-14 * Math.PI / 180, 34 * Math.PI / 180], gain: 1.12 }));
  far.material.side = THREE.BackSide; g.add(far); return far; }
function dayLights(L, cx) {
  L.add(new THREE.HemisphereLight('#eaf4ff', '#cfe0b0', 2.1));
  const SUN = [-.35, -.78, -.52]; dyn.sun = V(...SUN).normalize();
  const s = sun('#fff2dc', 2.6, SUN, [cx, 0, -6], { ext: 22, far: 90 }); L.add(s); L.add(s.target);
  const fill = new THREE.DirectionalLight('#dfe8ff', .6); fill.position.set(cx - 4, 3, 6); fill.target.position.set(cx, 1, -2); L.add(fill); L.add(fill.target); }
function buildA(scene) {
  const g = new THREE.Group(); scene.add(g); const L = new THREE.Group(); scene.add(L);
  const grass = new THREE.Mesh(new THREE.PlaneGeometry(40, 60), painted(grassTex([8, 12]))); grass.rotation.x = -Math.PI / 2; grass.position.z = -10; g.add(grass);
  const path = new THREE.Mesh(new THREE.PlaneGeometry(2.2, 60), painted(pathTex([1, 20]))); path.rotation.x = -Math.PI / 2; path.position.set(0, .006, -10); g.add(path);
  const leaf = painted(leafTex('#3f7a52')), stone = painted(plainTex('#f2ede2', 31));
  for (let i = 0; i < 9; i++) { const z = 4 - i * 3.4; cypress(g, -2.4 - (i % 2) * .5, z, 5.5 + (i % 3) * .8, leaf); cypress(g, 2.5 + (i % 2) * .4, z - 1.5, 5 + ((i + 1) % 3) * .9, leaf); }
  const R = rng(77);
  for (let i = 0; i < 44; i++) { const side = i % 2 ? 1 : -1, x = side * (1.7 + R() * 5), z = 3 - R() * 28; gravestone(g, x, z, .8 + R() * .5, stone, R() < .4, (R() - .5) * .3); }
  vista(g); dyn.coffin = coffin(); g.add(dyn.coffin);
  // kabir (z = -16): çukur, lahit oyuğu, yanında toprak yığını; kıble oku + Kâbe simgesi; kefen (beden görünmez)
  const GZ = -16.2; dyn.GZ = GZ; const soil = painted(soilTex([2, 1]));
  for (const [w, d, x, z] of [[2.3, .12, 0, GZ - .55], [2.3, .12, 0, GZ + .55], [.12, 1.1, -1.1, GZ], [.12, 1.1, 1.1, GZ]]) { const m = new THREE.Mesh(new THREE.BoxGeometry(w, .12, d), soil); m.position.set(x, .04, z); g.add(m); }
  const pit = new THREE.Mesh(new THREE.PlaneGeometry(2.1, .98), flat('#5a3a26')); pit.rotation.x = -Math.PI / 2; pit.position.set(0, .03, GZ); g.add(pit);
  const niche = new THREE.Mesh(new THREE.PlaneGeometry(2.0, .22), flat('#3e2818')); niche.rotation.x = -Math.PI / 2; niche.position.set(0, .035, GZ - .36); g.add(niche);
  dyn.kefen = new THREE.Mesh(new THREE.CapsuleGeometry(.16, 1.3, 6, 12), flat('#f6f4ee')); dyn.kefen.rotation.z = Math.PI / 2; dyn.kefen.scale.set(1, 1, .8); dyn.kefen.position.set(0, .12, GZ - .32); g.add(dyn.kefen);
  dyn.heap = new THREE.Mesh(new THREE.SphereGeometry(1, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2), soil); dyn.heap.scale.set(1.0, .45, .45); dyn.heap.position.set(0, 0, GZ - 1.35); g.add(dyn.heap);
  dyn.mound = new THREE.Mesh(new THREE.SphereGeometry(1, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2), soil); dyn.mound.scale.set(1.1, .001, .5); dyn.mound.position.set(0, 0, GZ); g.add(dyn.mound);
  dyn.arrow = icon((c, W, H) => { c.fillStyle = '#3fae6a'; c.strokeStyle = INK; c.lineWidth = 10; c.beginPath(); c.moveTo(20, H * .35); c.lineTo(W * .7, H * .35); c.lineTo(W * .7, H * .1); c.lineTo(W - 16, H * .5); c.lineTo(W * .7, H * .9); c.lineTo(W * .7, H * .65); c.lineTo(20, H * .65); c.closePath(); c.fill(); c.stroke(); }, 1.6, .5);
  dyn.arrow.rotation.x = -Math.PI / 2; dyn.arrow.scale.set(.8, .8, .8); dyn.arrow.position.set(.05, .05, GZ + 1.05); g.add(dyn.arrow);
  dyn.kaaba = icon(kaaba, .7, .7); dyn.kaaba.position.set(1.15, .5, GZ + 1.05); g.add(dyn.kaaba);
  dyn.noFire = icon((c, W, H) => { circleBg(c, W, H, '#fff6e8'); c.save(); c.translate(W * .2, H * .18); c.scale(.6, .64); flame(c, W, H); c.restore(); slash(c, W, H); }, .9, .9); dyn.noFire.position.set(-.9, 1.6, GZ + .4); g.add(dyn.noFire);
  dayLights(L, 0); shadows(g); sets.A = { g, L };
}
// ---------------------------------------------------------------- B: ev odası (x = 200)
function buildB(scene) {
  const g = new THREE.Group(); g.position.x = 200; scene.add(g); const L = new THREE.Group(); scene.add(L);
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(9, 8), painted(woodTex({ base: '#d8a870', rep: [3, 3] }))); floor.rotation.x = -Math.PI / 2; g.add(floor);
  const wallM = painted(plainTex('#f6efe2', 61, [2, 1]));
  const back = new THREE.Mesh(new THREE.PlaneGeometry(9, 4), wallM); back.position.set(0, 2, -2.6); g.add(back);
  const side = new THREE.Mesh(new THREE.PlaneGeometry(8, 4), wallM); side.rotation.y = -Math.PI / 2; side.position.set(3.2, 2, 1.4); g.add(side);
  const sideL = new THREE.Mesh(new THREE.PlaneGeometry(8, 4), wallM); sideL.rotation.y = Math.PI / 2; sideL.position.set(-3.4, 2, 1.4); g.add(sideL);
  const win = icon((c, W, H) => { c.fillStyle = '#bfe2f6'; c.fillRect(0, 0, W, H); c.fillStyle = '#ffffff'; c.globalAlpha = .9; c.beginPath(); c.ellipse(W * .3, H * .3, 60, 24, 0, 0, 6.29); c.fill(); c.globalAlpha = 1;
    c.fillStyle = '#9cc480'; c.fillRect(0, H * .72, W, H * .28); c.strokeStyle = '#ffffff'; c.lineWidth = 22; c.strokeRect(11, 11, W - 22, H - 22); c.beginPath(); c.moveTo(W / 2, 0); c.lineTo(W / 2, H); c.moveTo(0, H / 2); c.lineTo(W, H / 2); c.stroke(); }, 1.5, 1.3);
  win.position.set(-1.2, 1.75, -2.58); g.add(win);
  for (const s of [-1, 1]) { const cur = new THREE.Mesh(new THREE.PlaneGeometry(.45, 1.7), flat('#e8c8a8')); cur.position.set(-1.2 + s * .95, 1.7, -2.55); g.add(cur); }
  // yatak: örtülü beden (yüz yok, yalnız beyaz örtü)
  const wood = painted(woodTex({ base: '#a8743e' }));
  const bed = new THREE.Mesh(new THREE.BoxGeometry(2.1, .42, 1.0), wood); bed.position.set(.6, .21, -1.6); g.add(bed);
  const head = new THREE.Mesh(new THREE.BoxGeometry(.1, .9, 1.0), wood); head.position.set(-.5, .45, -1.6); g.add(head);
  const mat = new THREE.Mesh(new THREE.BoxGeometry(2.0, .14, .94), flat('#eef0f4')); mat.position.set(.6, .49, -1.6); g.add(mat);
  const sheet = new THREE.Mesh(new THREE.CapsuleGeometry(.2, 1.45, 6, 14), flat('#ffffff')); sheet.rotation.z = Math.PI / 2; sheet.scale.set(1, 1, 1.25); sheet.position.set(.7, .62, -1.6); g.add(sheet);
  const pillow = new THREE.Mesh(new THREE.BoxGeometry(.35, .14, .6), flat('#ffffff')); pillow.position.set(-.25, .62, -1.6); g.add(pillow);
  const rug = new THREE.Mesh(new THREE.PlaneGeometry(2.4, 1.4), painted(plainTex('#c8504a', 71))); rug.rotation.x = -Math.PI / 2; rug.position.set(.4, .008, -.3); g.add(rug);
  const door = new THREE.Mesh(new THREE.BoxGeometry(.06, 2.1, 1.0), painted(woodTex({ base: '#8a5a32', vertical: true }))); door.position.set(3.15, 1.05, -.6); g.add(door);
  dyn.tencere = new THREE.Group(); const potM = flat('#c0c4cc'); dyn.tencere.add(new THREE.Mesh(new THREE.CylinderGeometry(.17, .15, .2, 20), potM));
  const lidP = new THREE.Mesh(new THREE.CylinderGeometry(.18, .18, .03, 20), potM); lidP.position.y = .12; dyn.tencere.add(lidP); const knob = new THREE.Mesh(new THREE.SphereGeometry(.03, 8, 6), flat('#3a3a40')); knob.position.y = .15; dyn.tencere.add(knob);
  for (const s of [-1, 1]) { const h = new THREE.Mesh(new THREE.TorusGeometry(.04, .012, 6, 10), potM); h.position.set(s * .19, .04, 0); h.rotation.y = Math.PI / 2; dyn.tencere.add(h); }
  scene.add(dyn.tencere);
  L.add(new THREE.HemisphereLight('#fff6ea', '#e0c8a8', 1.5));
  const s = sun('#fff0d8', 1.6, [.5, -.55, -.66], [200, 0, -1], { ext: 6 }); L.add(s); L.add(s.target);
  const wl = new THREE.PointLight('#fff4e0', 2, 5, 1.5); wl.position.set(198.8, 2, -1.8); L.add(wl);
  shadows(g); sets.B = { g, L };
}
// ---------------------------------------------------------------- C: yıkama yeri + kefen masası (x = 300)
function buildC(scene) {
  const g = new THREE.Group(); g.position.x = 300; scene.add(g); const L = new THREE.Group(); scene.add(L);
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(14, 8), painted(stoneTex({ base: '#e6e2da', rep: [4, 3] }))); floor.rotation.x = -Math.PI / 2; floor.position.x = 2; g.add(floor);
  const tile = new THREE.Mesh(new THREE.PlaneGeometry(14, 1.4), painted(tileTex({ a: '#8cc4e6', b: '#f6f2ea', ink: '#3a5a8a', rep: [14, 1.4] }))); tile.position.set(2, .7, -2.5); g.add(tile);
  const wall = new THREE.Mesh(new THREE.PlaneGeometry(14, 2.6), painted(plainTex('#f4f0e8', 81, [2, 1]))); wall.position.set(2, 2.7, -2.5); g.add(wall);
  const cg = new THREE.PlaneGeometry(2.4, 2.3, 24, 1); dyn.curtain = new THREE.Mesh(cg, new THREE.MeshLambertMaterial({ color: '#fbfaf6', side: THREE.DoubleSide })); dyn.curtain.position.set(0, 1.25, -1.2); g.add(dyn.curtain); dyn.curtainP = cg.attributes.position.array.slice();
  const rail = new THREE.Mesh(new THREE.CylinderGeometry(.025, .025, 2.6, 8), flat('#a8a8b0')); rail.rotation.z = Math.PI / 2; rail.position.set(0, 2.42, -1.2); g.add(rail);
  const tw = painted(woodTex({ base: '#c89a62' }));
  const top = new THREE.Mesh(new THREE.BoxGeometry(2.0, .08, .9), tw); top.position.set(2.6, .82, -.5); g.add(top);
  for (const [x, z] of [[1.7, -.85], [3.5, -.85], [1.7, -.15], [3.5, -.15]]) { const l = new THREE.Mesh(new THREE.BoxGeometry(.07, .8, .07), tw); l.position.set(x, .4, z); g.add(l); }
  dyn.cloths = [];
  for (const [cx, n] of [[2.15, 3], [3.05, 5]]) for (let k = 0; k < n; k++) { const m = new THREE.Mesh(new THREE.BoxGeometry(.6, .045, .42), flat(k % 2 ? '#f6f4ee' : '#ffffff')); m.position.set(cx, .89 + k * .05, -.5); m.userData = { base: .89 + k * .05, k, n }; g.add(m); dyn.cloths.push(m); }
  const num = d => (c, W, H) => { circleBg(c, W, H, '#ffffff'); c.fillStyle = INK; c.font = `bold ${W * .55}px sans-serif`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(d, W / 2, H * .54); };
  dyn.n3 = icon(num('3'), .34, .34); dyn.n3.position.set(302.15, 2.2, -.5); scene.add(dyn.n3);
  dyn.n5 = icon(num('5'), .34, .34); dyn.n5.position.set(303.05, 2.2, -.5); scene.add(dyn.n5);
  for (const x of [5.15, 6.05]) { const t2 = new THREE.Mesh(new THREE.BoxGeometry(.7, .6, .5), tw); t2.position.set(x, .3, -.2); g.add(t2); const cl = new THREE.Mesh(new THREE.BoxGeometry(.5, .12, .36), flat('#ffffff')); cl.position.set(x, .66, -.2); g.add(cl); }
  L.add(new THREE.HemisphereLight('#f4f8ff', '#e8e0d0', 2.1));
  const s = sun('#fff4e4', 2.0, [-.4, -.7, -.6], [302, 0, -1], { ext: 9 }); L.add(s); L.add(s.target);
  shadows(g); sets.C = { g, L };
}
// ---------------------------------------------------------------- D: cami avlusu, musalla taşı (x = 400)
function buildD(scene) {
  const g = new THREE.Group(); g.position.x = 400; scene.add(g); const L = new THREE.Group(); scene.add(L);
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(16, 12), painted(stoneTex({ base: '#efe6d6', rep: [6, 4] }))); floor.rotation.x = -Math.PI / 2; g.add(floor);
  const wall = icon((c, W, H) => { c.fillStyle = '#f4ead8'; c.fillRect(0, 0, W, H);
    for (let y = 0; y < H; y += 32) for (let x = (y / 32 % 2) * 40; x < W; x += 80) { c.strokeStyle = 'rgba(180,160,130,.45)'; c.lineWidth = 2; c.strokeRect(x, y, 80, 32); }
    for (const [ax, door] of [[W * .18, 0], [W * .5, 1], [W * .82, 0]]) { const aw = W * .11, ah = H * .62; c.fillStyle = door ? '#8a5a32' : '#bfe2f6'; c.strokeStyle = '#3a5a8a'; c.lineWidth = 10;
      c.beginPath(); c.moveTo(ax - aw, H); c.lineTo(ax - aw, H - ah); c.arc(ax, H - ah, aw, Math.PI, 0); c.lineTo(ax + aw, H); c.closePath(); c.fill(); c.stroke();
      c.strokeStyle = '#8cc4e6'; c.lineWidth = 18; c.beginPath(); c.arc(ax, H - ah, aw + 22, Math.PI, 0); c.stroke(); }
    c.fillStyle = '#8cc4e6'; c.fillRect(0, H * .04, W, H * .05); }, 12, 4.2, 1024);
  wall.material.depthWrite = true; wall.renderOrder = 0; wall.position.set(0, 2.1, -4.2); g.add(wall);
  const dome = new THREE.Mesh(new THREE.SphereGeometry(2.4, 32, 16, 0, Math.PI * 2, 0, Math.PI / 2), flat('#b8c8dc')); dome.position.set(0, 4.2, -6); g.add(dome);
  for (const s of [-1, 1]) { const mn = new THREE.Mesh(new THREE.CylinderGeometry(.22, .26, 8, 12), flat('#f4ead8')); mn.position.set(s * 5.2, 4, -5.5); g.add(mn);
    const cap = new THREE.Mesh(new THREE.ConeGeometry(.28, 1.2, 12), flat('#8a9ab8')); cap.position.set(s * 5.2, 8.6, -5.5); g.add(cap); }
  vista(g, Math.PI);
  const mus = new THREE.Mesh(new THREE.BoxGeometry(2.1, .78, .7), painted(plainTex('#d8d0c0', 93))); mus.position.set(0, .39, .5); g.add(mus);
  dyn.coffinD = coffin(); dyn.coffinD.rotation.y = Math.PI / 2; dyn.coffinD.position.set(400, .95, .5); scene.add(dyn.coffinD);
  dyn.noRuku = icon((c, W, H) => { circleBg(c, W, H, '#fff6e8'); stick(c, W, H, 'ruku'); slash(c, W, H); }, .62, .62); scene.add(dyn.noRuku);
  dyn.noSecde = icon((c, W, H) => { circleBg(c, W, H, '#fff6e8'); stick(c, W, H, 'secde'); slash(c, W, H); }, .62, .62); scene.add(dyn.noSecde);
  dyn.tekbir = []; for (let k = 0; k < 4; k++) { const m = icon((c, W, H) => { c.fillStyle = '#3fae6a'; c.strokeStyle = INK; c.lineWidth = W * .06; c.beginPath(); c.arc(W / 2, H / 2, W * .38, 0, 6.29); c.fill(); c.stroke(); }, .16, .16); scene.add(m); dyn.tekbir.push(m); }
  dayLights(L, 400); shadows(g); sets.D = { g, L };
}
// ---------------------------------------------------------------- E: menü taşları (x = 500)
function buildE(scene) {
  const g = new THREE.Group(); g.position.x = 500; scene.add(g); const L = new THREE.Group(); scene.add(L);
  const grass = new THREE.Mesh(new THREE.PlaneGeometry(30, 30), painted(grassTex([6, 6]))); grass.rotation.x = -Math.PI / 2; g.add(grass);
  const leaf = painted(leafTex('#3f7a52')); for (let i = 0; i < 7; i++) cypress(g, -4 + i * 1.35, -3.2 - (i % 2) * .6, 4.5 + (i % 3) * .7, leaf);
  vista(g); const stone = painted(plainTex('#f2ede2', 33)); const ledge = new THREE.Mesh(new THREE.BoxGeometry(3.6, .25, .5), painted(plainTex('#d8cfbc', 34))); ledge.position.set(0, .12, 0); g.add(ledge);
  dyn.menu = []; const keys = ['hilal', 'alev', 'hac', 'yildiz', 'teker', 'kase', 'balbal'];
  keys.forEach((k, i) => { const x = -1.5 + i * .5; const grp = new THREE.Group(); grp.position.set(x, .25, 0);
    const b = new THREE.Mesh(new THREE.BoxGeometry(.38, .62, .1), stone); b.position.y = .31; grp.add(b); const c2 = new THREE.Mesh(new THREE.CylinderGeometry(.19, .19, .1, 16), stone); c2.rotation.x = Math.PI / 2; c2.position.y = .62; grp.add(c2);
    const s2 = icon((c, W, H) => SYM[k](c, W, H), .3, .3); s2.position.set(0, .45, .056); grp.add(s2); g.add(grp); dyn.menu.push({ grp, k }); });
  dyn.check = icon((c, W, H) => { c.fillStyle = '#3fae6a'; c.strokeStyle = INK; c.lineWidth = W * .05; c.beginPath(); c.arc(W / 2, H / 2, W * .42, 0, 6.29); c.fill(); c.stroke();
    c.strokeStyle = '#ffffff'; c.lineWidth = W * .1; c.lineCap = 'round'; c.beginPath(); c.moveTo(W * .3, H * .52); c.lineTo(W * .45, H * .66); c.lineTo(W * .72, H * .36); c.stroke(); }, .22, .22); scene.add(dyn.check);
  dyn.halo = glow(scene, [499, .75, .1], '#ffc070', 1.1, 0);
  dayLights(L, 500); shadows(g); sets.E = { g, L };
}

// ---------------------------------------------------------------- kamera
const SPEED = .42, Z0 = -4.6, zP = t => Z0 + t * SPEED;
function cameraPath() {
  const z = zP, G = dyn.GZ;
  const k = [
    { t: 0, pos: [1.6, 2.9, z(0) + 7.4], look: [0, 1.2, z(0) - .4], fov: 44, creep: .22, drift: .03 },
    { t: P(1, .5), dur: P(1, .5) - .1, pos: [1.3, 2.7, z(P(1, .5)) + 5.6], look: [0, 1.25, z(P(1, .5)) - .2], fov: 44, creep: .24 },
    { t: P(1, .62) + .05, dur: .3, move: 'whip', pos: [2.4, 2.6, z(P(1, .62)) + 1.7], look: [0, 1.55, z(P(1, .62)) - .1], fov: 42, creep: .3 },
    { t: PE(1) + .2, dur: PE(1) - P(1, .62), pos: [2.1, 2.5, z(PE(1)) + 1.4], look: [0, 1.55, z(PE(1)) - .1], fov: 40, creep: .28 },
    { t: PS(2) + .15, dur: .3, move: 'whip', pos: [.5, 1.3, z(PS(2)) + 5.0], look: [0, 1.4, z(PS(2)) + 2.6], fov: 42, creep: .26 },
    { t: P(2, .55), dur: P(2, .55) - PS(2) - .3, pos: [.4, 1.5, z(P(2, .55)) + 5.6], look: [0, 1.5, z(P(2, .55)) + 2.3], fov: 44, creep: .2 },
    { t: PE(2) + .3, dur: PE(2) - P(2, .55) + .2, pos: [0, 2.9, z(PE(2)) + 7.8], look: [0, 3.4, -40], fov: 50, creep: .14 },
    { t: PS(3) + .1, dur: .3, move: 'whip', pos: [199.7, 1.6, 3.6], look: [199.9, 1.0, -1.3], fov: 48, creep: .26 },
    { t: P(3, .55), dur: P(3, .55) - PS(3) - .4, pos: [199.9, 1.45, 2.4], look: [199.9, 1.0, -1.3], fov: 44, creep: .27 },
    { t: PE(3) + .1, dur: PE(3) - P(3, .62), pos: [199.2, 1.4, 1.6], look: [199.2, 1.4, -1.0], fov: 44, creep: .26 },
    { t: PS(4) + .1, dur: .3, move: 'whip', pos: [300.3, 1.5, 4.0], look: [300.35, 1.25, -1.2], fov: 46, creep: .24 },
    { t: PE(4), dur: PE(4) - PS(4) - .5, pos: [300.4, 1.4, 3.2], look: [300.35, 1.25, -1.2], fov: 44, creep: .22 },
    { t: PS(5) + .1, dur: .3, move: 'whip', pos: [302.6, 1.95, 3.4], look: [302.6, 1.1, -.6], fov: 44, creep: .26 },
    { t: P(5, .55), dur: P(5, .55) - PS(5) - .4, pos: [302.6, 1.85, 2.9], look: [302.6, 1.15, -.6], fov: 42, creep: .28 },
    { t: P(5, .62) + .1, dur: .3, move: 'whip', pos: [305.6, 1.4, 3.0], look: [305.6, 1.0, -.4], fov: 46, creep: .25 },
    { t: PE(5) + .2, dur: PE(5) - P(5, .62), pos: [305.6, 1.3, 2.4], look: [305.6, 1.0, -.4], fov: 44, creep: .24 },
    { t: PS(6) + .1, dur: .3, move: 'whip', pos: [400.8, 2.5, 5.6], look: [400, 1.0, -1.6], fov: 48, creep: .22 },
    { t: PE(6) + .1, dur: PE(6) - PS(6) - .5, pos: [400.4, 2.3, 4.6], look: [400, 1.05, -1.6], fov: 46, creep: .2 },
    { t: PS(7) + .1, dur: .3, move: 'whip', pos: [.5, 3.6, G + 4.6], look: [.35, .45, G], fov: 48, creep: .24 },
    { t: PE(7), dur: PE(7) - PS(7) - .4, pos: [.3, 3.3, G + 4.1], look: [.35, .45, G], fov: 48, creep: .24 },
    { t: P(8, .35), dur: 1.0, pos: [.8, 2.2, G + 3.2], look: [0, .7, G], fov: 46, creep: .22 },
    { t: PE(8) + .1, dur: PE(8) - P(8, .35), pos: [1.0, 2.0, G + 3.6], look: [0, .5, G], fov: 46, creep: .2 },
    { t: PS(9) + .1, dur: .3, move: 'whip', pos: [200.6, 1.45, 2.4], look: [202.2, 1.15, -.6], fov: 46, creep: .25 },
    { t: PE(9) + .1, dur: PE(9) - PS(9) - .4, pos: [200.9, 1.4, 2.0], look: [202.2, 1.15, -.6], fov: 44, creep: .25 },
    { t: PS(10) + .1, dur: .3, move: 'whip', pos: [500, 1.0, 3.4], look: [500, .6, 0], fov: 44, creep: .22 },
    { t: P(10, .5), dur: P(10, .5) - PS(10) - .3, pos: [499.8, .95, 2.8], look: [499.6, .6, 0], fov: 42, creep: .24 },
    { t: DUR, dur: DUR - P(10, .5) - .2, pos: [499.05, .8, 1.25], look: [499.0, .65, 0], fov: 40, creep: .2 },
  ];
  const cp = new CamPath(k, { fps: FPS });
  cp.kick(PS(8) + .02, .6);
  return cp;
}

export async function setup(ctx) {
  C = ctx;
  for (const w of ctx.words) { const p = PT[w.part] ||= { s: w.start, e: w.end }; p.s = Math.min(p.s, w.start); p.e = Math.max(p.e, w.end); }
  DUR = Math.ceil((ctx.words[ctx.words.length - 1].end + 1.3) * FPS) / FPS;
  const { scene } = ctx; scene.background = new THREE.Color('#cfe9f7');
  buildA(scene); buildB(scene); buildC(scene); buildD(scene); buildE(scene);
  for (const n of Object.keys(LOOK)) cast[n] = new Toon(LOOK[n], scene);
  for (const [l, n] of EXTRA) cast[n] = new Toon(LOOK[l], scene);
  fx.steam = new Smoke(scene, { color: '#ffffff', maxPoints: 500, H: ctx.H });
  fx.steam.wisps.push({ n: 70, size: .45, alpha: .22, speed: .1, on: t => t >= PS(4) - .2 && t < PS(5),
    path: (u, t, i) => [300 + Math.sin(i * 1.7) * .7 + Math.sin(u * 5 + t) * .15, .6 + u * 2.4, -1.6 + Math.cos(i * 2.3) * .2] });
  fx.dust = new Smoke(scene, { color: '#c8a070', maxPoints: 300, H: ctx.H });
  fx.dust.wisps.push({ n: 60, size: .05, alpha: .7, speed: .8, on: t => t >= P(8, .35) && t < PE(8) + .3,
    path: (u, t, i) => [(Math.sin(i * 3.1) * .8), .9 - u * .85, dyn.GZ - 1.2 + u * 1.1 + Math.sin(i) * .1] });
  dyn.cam = cameraPath();
  const cue = (t, type, extra = {}) => CUES.push({ t: +t.toFixed(3), type, ...extra });
  for (const k of [3, 4, 5, 6, 7, 9, 10]) cue(PS(k) + .05, 'whoosh');
  cue(P(1, .62) - .1, 'whoosh'); cue(PS(2) + .05, 'whoosh'); cue(P(5, .62), 'whoosh');
}

// ---------------------------------------------------------------- KARE KARE
const vis = (s, on) => { sets[s].g.visible = on; sets[s].L.visible = on; };
function camSet(cam) { const x = cam.position.x; return x > 450 ? 'E' : x > 350 ? 'D' : x > 250 ? 'C' : x > 150 ? 'B' : 'A'; }
const WARM = '#fff0d0', SHADE = '#dcd8ee';
export function frame(t, ctx) {
  const { cam } = ctx, st = dyn.cam.apply(cam, t), here = camSet(cam);
  for (const s of ['A', 'B', 'C', 'D', 'E']) vis(s, s === here);
  for (const c of Object.values(cast)) c.hide();
  for (const o of [dyn.noFire, dyn.arrow, dyn.kaaba, dyn.kefen, dyn.tencere, dyn.coffinD, dyn.noRuku, dyn.noSecde, dyn.n3, dyn.n5, dyn.check, ...dyn.tekbir]) o.visible = false;
  dyn.halo.material.opacity = 0;
  const tint = [1, 1, 1], env = ctx.env, talk = (a, b) => t >= a && t <= b ? flap(env, t) : 0;
  const bl = (seed, ...sw) => blinkAt(t, seed, sw);
  const put = (n, x, z, p = {}, y = 0) => { const c = cast[n]; c.show(); c.place(x, y, z, cam, tint);
    c.draw({ expr: 'neutral', look: 0, lookY: 0, blink: bl(Math.abs(Math.round(x * 7 + z * 13)) % 97 + 1), lit: 1, shade: SHADE, rim: { color: WARM, a: .2 }, armL: [14, 8], armR: [14, 8], ...p });
    c.castFrom(dyn.sun, true); return c; };
  if (here === 'A' && t < PS(7) - .5) {
    // ---- P01–P02 alay
    const zc = zP(t), step = t * 2.6;
    const walk = (n, x, z, ph, p = {}) => put(n, x, z, { walk: step + ph, walkDir: 0, bob: -Math.abs(Math.cos(step + ph)) * 8, lean: Math.sin(step + ph) * 1.2, lookY: -.1, ...p });
    walk('imam', 0, zc + 2.6, 0, { expr: t >= PS(2) ? 'focused' : 'neutral', lookY: t >= P(2, .5) ? -.6 : -.1, gazeY: t >= P(2, .5) ? -1 : 0, armL: [18, 30], armR: [18, 30] });
    const up = [165, 10], dn = [14, 8];
    walk('ogul', -.56, zc + .62, .4, { armR: up, armL: dn, expr: 'worried' });
    walk('gassal', .56, zc + .62, 1.9, { armL: up, armR: dn });
    walk('adam1', -.56, zc - .62, 2.6, { armR: up, armL: dn });
    walk('adam2', .56, zc - .62, 1.2, { armL: up, armR: dn });
    dyn.coffin.visible = true; dyn.coffin.position.set(0, 1.5 + Math.sin(step * 2) * .012, zc); dyn.coffin.rotation.z = Math.sin(step) * .015;
    put('anne', -1.55, -1.4, { expr: 'worried', look: .5, armR: [40, 60] }); put('torun', -1.1, -1.1, { look: .5 }); put('komsu', -2.0, -2.2, { expr: 'worried', look: .5 });
  } else if (here === 'A') {
    // ---- P07–P08 kabir
    dyn.coffin.visible = false; const G = dyn.GZ;
    dyn.kefen.visible = t < P(8, .4);
    const fill = ramp(t, P(8, .35), PE(8) - .2); dyn.mound.scale.y = .001 + fill * .32; dyn.heap.scale.y = .45 * (1 - fill * .7) + .001;
    dyn.arrow.visible = dyn.kaaba.visible = t < PS(8) + .3; dyn.kaaba.lookAt(cam.position);
    const pop = ramp(t, PS(8) - .05, PS(8) + .25) * (1 - ramp(t, P(8, .38), P(8, .5)));
    dyn.noFire.visible = pop > .01; dyn.noFire.scale.setScalar(.2 + pop * .8); dyn.noFire.lookAt(cam.position);
    const p8 = t >= P(8, .35);
    put('imam', -.6, G - 1.0, { expr: p8 ? 'neutral' : 'focused', look: .3, lookY: .5, gazeY: 1, lid: p8 ? .3 : 0, armL: p8 ? [150, 100] : [18, 30], armR: p8 ? [150, 100] : [18, 30] });
    put('ogul', .55, G - 1.05, { expr: 'worried', look: -.3, lookY: .5, gazeY: 1, armR: p8 ? [60 + Math.sin(t * 6) * 25, 40] : [14, 8] });
    put('adam2', 1.45, G - .95, { look: -.5, lookY: .4, armL: p8 ? [60 + Math.sin(t * 6 + 1) * 25, 40] : [14, 8] });
  } else if (here === 'B') {
    if (t < PS(9) - .3) {
      // ---- P03: oğul yatağın başında, sonra telefonla haber verir
      const call = t >= P(3, .62);
      put('ogul', 199.25, -1.0, { expr: call ? 'worried' : 'neutral', look: call ? .3 : .6, lookY: call ? 0 : .5, gazeY: call ? 0 : 1, lean: call ? 0 : 6,
        armR: call ? [160, 125] : [70, 20], armL: [14, 8], mouth: call ? talk(P(3, .62), PE(3)) * .5 : 0 });
      put('anne', 198.45, -1.0, { expr: 'worried', look: .6, lookY: .2, armL: [40, 70], armR: [40, 70] });
      put('torun', 198.85, -.55, { expr: 'worried', look: .5, lookY: .3 });
    } else {
      // ---- P09: komşu kapıda, tencere; anne karşılar
      const arrive = ramp(t, PS(9) - .2, PS(9) + .6), give = ramp(t, P(9, .55), P(9, .8));
      const kx = 202.7 - arrive * .55 - give * .25;
      const k = put('komsu', kx, -.45, { expr: 'smile', look: -.7, armL: [55 - give * 10, 50], armR: [55 - give * 10, 50], walk: arrive < 1 ? t * 7 : null, walkDir: -1, bob: arrive < 1 ? -Math.abs(Math.cos(t * 7)) * 7 : 0 });
      put('anne', 201.25, -.35, { expr: give > .5 ? 'smile' : 'neutral', look: .7, armL: [60 + give * 30, 30], armR: [60 + give * 30, 30] });
      put('torun', 200.7, .05, { expr: 'smile', look: .6 });
      const hl = k.hand(-1), hr = k.hand(1);
      if (hl && hr) { dyn.tencere.visible = true; dyn.tencere.position.copy(hl).add(hr).multiplyScalar(.5); dyn.tencere.position.z += .06; }
    }
  } else if (here === 'C') {
    if (t < P(5, .6)) {
      const p = dyn.curtain.geometry.attributes.position, a = dyn.curtainP;
      for (let i = 0; i < p.count; i++) p.setZ(i, a[i * 3 + 2] + Math.sin(a[i * 3] * 4 + t * 1.6) * .05);
      p.needsUpdate = true; dyn.curtain.geometry.computeVertexNormals();
      put('gassal', 300.95, -.35, { expr: 'focused', look: -.6, lookY: .1, armL: [30, 40], armR: [14, 8] });
      const lit3 = ramp(t, P(5, .2), P(5, .3)), lit5 = ramp(t, P(5, .33), P(5, .43));
      dyn.n3.visible = lit3 > 0; dyn.n3.scale.setScalar(.2 + lit3 * .8); dyn.n3.lookAt(cam.position);
      dyn.n5.visible = lit5 > 0; dyn.n5.scale.setScalar(.2 + lit5 * .8); dyn.n5.lookAt(cam.position);
      for (const m of dyn.cloths) { const u = m.userData, a0 = (u.n === 3 ? P(5, .18) : P(5, .31)) + u.k * .08, on = ramp(t, a0, a0 + .15); m.position.y = u.base + (1 - on) * .25; m.visible = on > 0; }
      if (t >= PS(5) - .4) { put('ogul', 302.15, -1.25, { look: .1, lookY: .4 }); put('anne', 303.1, -1.25, { look: -.1, lookY: .4 }); }
    } else {
      put('zengin', 305.15, -.75, { look: .3, lookY: .4, gazeY: .6 });
      put('adam1', 306.05, -.75, { look: -.3, lookY: .4, gazeY: .6 });
    }
  } else if (here === 'D') {
    // ---- P06 cenaze namazı: ayakta, tabut önde; imam; iki saf; 4 tekbir (eller kulak hizasına)
    dyn.coffinD.visible = true;
    const tk = [P(6, .62), P(6, .72), P(6, .82), P(6, .92)];
    const raise = tk.reduce((m, a) => Math.max(m, ramp(t, a, a + .12) * (1 - ramp(t, a + .35, a + .5))), 0);
    const arms = [lerp(40, 165, raise), lerp(70, 120, raise)];
    put('imam', 400.15, -.55, { expr: 'focused', lookY: .15, armL: arms, armR: arms, lid: .3 });
    const rows = [[-1.6, ['c1', 'ogul', 'gassal', 'c2']], [-2.9, ['adam1', 'c3', 'c4', 'adam2']]];
    rows.forEach(([z, ns], r) => ns.forEach((n, i) => put(n, 398.75 + i * .85 + r * .2, z, { lid: .3, lookY: .15, armL: arms, armR: arms })));
    const ic = ramp(t, P(6, .3), P(6, .38)), ic2 = ramp(t, P(6, .43), P(6, .51)), off = 1 - ramp(t, P(6, .6), P(6, .66));
    dyn.noRuku.visible = ic * off > 0; dyn.noRuku.position.set(399.3, 2.35, .3); dyn.noRuku.scale.setScalar(.2 + ic * .8); dyn.noRuku.lookAt(cam.position);
    dyn.noSecde.visible = ic2 * off > 0; dyn.noSecde.position.set(400.7, 2.35, .3); dyn.noSecde.scale.setScalar(.2 + ic2 * .8); dyn.noSecde.lookAt(cam.position);
    tk.forEach((a, k) => { const m = dyn.tekbir[k]; m.visible = t >= a; m.position.set(399.55 + k * .3, 2.45, .3); m.scale.setScalar(.3 + .7 * ramp(t, a, a + .12)); m.lookAt(cam.position); });
  } else {
    // ---- P10 menü taşları: İslam ✓, alev (Hinduizm) parlar
    const c = ramp(t, PS(10) + .2, PS(10) + .5); dyn.check.visible = c > 0; dyn.check.position.set(498.5, 1.12, .2); dyn.check.scale.setScalar(.2 + c * .8); dyn.check.lookAt(cam.position);
    const glowOn = ramp(t, P(10, .3), P(10, .6)); dyn.halo.material.opacity = glowOn * (.7 + .3 * Math.sin(t * 6));
    dyn.menu.forEach(({ grp }, i) => { grp.scale.setScalar(i === 1 ? 1 + glowOn * .12 : 1); grp.position.y = .25 + (i === 1 ? glowOn * .05 : 0); });
  }
  for (const s of [fx.steam, fx.dust]) s.update(t);
  const subj = here === 'A' ? (t < PS(7) - .5 ? V(0, 1.4, zP(t) + 1) : V(0, .5, dyn.GZ)) : here === 'B' ? V(t < PS(9) ? 199.6 : 201.8, 1.1, -.8)
    : here === 'C' ? V(t < PS(5) ? 300.5 : t < P(5, .6) ? 302.6 : 305.6, 1, -.6) : here === 'D' ? V(400, 1.2, -.6) : V(499, .6, 0);
  const look = { focus: cam.position.distanceTo(subj), coc: 3, range: 4, sat: 1.08, lift: [.05, .05, .06], bloom: .45, vignette: .1, tint: [1, 1, 1] };
  look.blur = st.moving > .15 ? 16 : 0;
  return look;
}
