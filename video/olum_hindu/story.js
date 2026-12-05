// Dinlere göre ölü defni — 2. bölüm Hinduizm (yumurta kafa, AÇIK TEMA). Ses: Chatterbox cb_charon, P01–P10.
// Setler: A x≈0 nehir kıyısı (ghat) + odun yığını (P01, P05, P06) ve kül çömleği (x≈7, P07)
//         B x≈200 giysi + ışık küresi + filiz (P02)   C x≈300 avlu: beyaz bez, sandal, kadife (P03); x≈306 fotoğraf+çelenk+13 çentik (P09)
//         D x≈400 sokak, bambu sedye (P04)   E x≈500 ağaç altı küçük mezar + ermiş türbesi (P01 sonu, P08)   F x≈600 menü taşları (P10)
// Kurallar: ölü bedeni hiç görünmez (yalnız beyaz bez); yazı yok; dil bağımsız simgeler.
import * as THREE from 'three';
import { painted, flat, rng, D, woodTex, stoneTex, tileTex } from '/engine/src/paint.js';
import { Toon, blinkAt, flap } from '/engine/src/toon.js';
import { CamPath } from '/engine/src/camera.js';
import { Smoke, glow } from '/engine/src/fx.js';
import { vistaMat } from '/engine/src/vista.js';

export const NAME = 'olum-hindu';
export const FPS = 30;
export let DUR = 52;
export const CUES = [];
export const LOOK = {
  rahip: { body: 'robe', cloth: '#e8892a', trim: '#c8402a', mustache: '#8a8078', hair: '#3a3030', height: 1.7 },
  ogul:  { cloth: '#f4f2ea', trim: '#d8d0c0', hair: '#2a2020', mustache: '#2a2020', body: 'robe', height: 1.72 },
  anne:  { hat: 'basortu', hatColor: '#c8303a', hatTrim: '#e8b84a', body: 'robe', cloth: '#c8303a', trim: '#e8b84a', height: 1.6 },
  komsu: { hat: 'basortu', hatColor: '#e8a83a', hatTrim: '#c8303a', body: 'robe', cloth: '#e8a83a', height: 1.58 },
  torun: { cloth: '#3a7ac8', hair: '#2a2020', height: 1.2, headW: 262, headH: 246 },
  adam1: { cloth: '#efe8d8', hair: '#2a2020', mustache: '#2a2020', height: 1.72 },
  adam2: { cloth: '#e6dcc6', hair: '#3a2a24', beard: '#3a2a24', height: 1.75 },
};
const EXTRA = [['adam1', 'c1'], ['adam2', 'c2']];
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
function pano(w, h, azDeg, el0, el1) { const [c, g] = cnv(w, h); return { c, g, w, h, X: r => w * (.5 + r / azDeg), Y: e => h * (1 - (e - el0) / (el1 - el0)), s: w / azDeg }; }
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

// ---------------------------------------------------------------- ortak parçalar
// gök + uzak kıyı: açık mavi, bulutlar, uzakta lavanta tapınak kuleleri (shikhara), yeşil kıyı
function ghatSky() {
  const Pn = pano(4096, 1800, 110, -14, 34), { g } = Pn;
  const sky = g.createLinearGradient(0, 0, 0, Pn.Y(0)); sky.addColorStop(0, D('#8cc6ec')); sky.addColorStop(.7, D('#d6ecf8')); sky.addColorStop(1, D('#fbf2e2'));
  g.fillStyle = sky; g.fillRect(0, 0, Pn.w, Pn.h);
  const R = rng(52); g.fillStyle = D('#ffffff', .92);
  for (let i = 0; i < 14; i++) { const x = R() * Pn.w, y = Pn.Y(12 + R() * 16); for (let k = 0; k < 5; k++) { g.beginPath(); g.ellipse(x + k * 52, y - (k % 2) * 18, 70, 30, 0, 0, 6.29); g.fill(); } }
  g.fillStyle = D('#c8b8d8'); g.strokeStyle = D('#9a8ab4'); g.lineWidth = 3;
  for (let i = 0; i < 9; i++) { const x = Pn.X(-50 + i * 12 + (R() - .5) * 4), y0 = Pn.Y(.9), w = 40 + R() * 30, h = 120 + R() * 110;
    g.beginPath(); g.rect(x - w * .7, y0 - h * .35, w * 1.4, h * .35); g.fill(); g.stroke();
    g.beginPath(); g.moveTo(x - w * .55, y0 - h * .35); g.quadraticCurveTo(x - w * .5, y0 - h * .9, x, y0 - h); g.quadraticCurveTo(x + w * .5, y0 - h * .9, x + w * .55, y0 - h * .35); g.closePath(); g.fill(); g.stroke();
    g.fillStyle = D('#e89a3a'); g.beginPath(); g.moveTo(x, y0 - h); g.lineTo(x, y0 - h - 30); g.lineTo(x + 22, y0 - h - 22); g.lineTo(x, y0 - h - 14); g.fill(); g.fillStyle = D('#c8b8d8'); }
  g.fillStyle = D('#9cc480'); g.beginPath(); g.moveTo(0, Pn.h); for (let x = 0; x <= Pn.w; x += 64) g.lineTo(x, Pn.Y(.6 + Math.sin(x * .004) * .25)); g.lineTo(Pn.w, Pn.h); g.closePath(); g.fill();
  g.fillStyle = D('#a8d0e0'); g.fillRect(0, Pn.Y(.2), Pn.w, Pn.h);
  const t = new THREE.CanvasTexture(Pn.c); t.colorSpace = THREE.SRGBColorSpace; return t;
}
function vista(g, yaw = Math.PI) { const far = new THREE.Mesh(new THREE.CylinderGeometry(70, 70, 80, 48, 1, true), vistaMat(dyn.sky ||= ghatSky(), { yaw, az: 110 * Math.PI / 180, el: [-14 * Math.PI / 180, 34 * Math.PI / 180], gain: 1.12 }));
  far.material.side = THREE.BackSide; g.add(far); return far; }
function dayLights(L, cx) {
  L.add(new THREE.HemisphereLight('#eaf4ff', '#e8d8b8', 2.1));
  const SUN = [-.35, -.78, -.52]; dyn.sun = V(...SUN).normalize();
  const s = sun('#fff0d8', 2.6, SUN, [cx, 0, -4], { ext: 16, far: 90 }); L.add(s); L.add(s.target);
  const fill = new THREE.DirectionalLight('#dfe8ff', .6); fill.position.set(cx - 4, 3, 6); fill.target.position.set(cx, 1, -2); L.add(fill); L.add(fill.target); }
function waterTex() { const [c, g] = cnv(512, 512); g.fillStyle = '#7ab8d0'; g.fillRect(0, 0, 512, 512); dab(g, 512, 512, '#7ab8d0', 300, 30, .15, 91);
  const R = rng(92); g.strokeStyle = '#d8f0f8'; g.lineWidth = 3; g.globalAlpha = .7; for (let i = 0; i < 70; i++) { const x = R() * 512, y = R() * 512; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + 14, y - 5, x + 28, y); g.stroke(); }
  g.globalAlpha = 1; return tx(c, [6, 10]); }
const MARI = ['#f39a1e', '#f6c23a', '#e8742a'];
function shroud() { const grp = new THREE.Group();
  const b = new THREE.Mesh(new THREE.CapsuleGeometry(.2, 1.4, 6, 14), flat('#f8f6f0')); b.rotation.z = Math.PI / 2; b.scale.set(1, 1, 1.15); grp.add(b);
  const mats = MARI.map(c => flat(c)); grp.userData.flowers = [];
  for (let k = 0; k < 11; k++) { const f = new THREE.Mesh(new THREE.SphereGeometry(.055, 10, 8), mats[k % 3]); f.position.set(-.75 + k * .15, .2 + Math.sin(k * 1.7) * .02, Math.sin(k * 2.3) * .08); grp.add(f); grp.userData.flowers.push(f); }
  return grp; }
function flames(scene, pos) { const grp = new THREE.Group(); grp.position.set(...pos); scene.add(grp); grp.userData.t = [];
  const cols = [['#f05a22', 1], ['#f7922a', .85], ['#f7922a', .8], ['#ffb83a', .65], ['#f05a22', .9], ['#ffb83a', .6], ['#f7922a', .75]];
  cols.forEach(([col, k], i) => { const m = icon((c, W, H) => flame(c, W, H, col), .9, 1.2, 256); m.material.depthWrite = false; m.material.alphaTest = .3; m.renderOrder = 6; m.layers.set(1);
    m.userData = { x: (i - 3) * .28, z: (i % 2 ? .18 : -.18), ph: i * 1.7, k }; grp.add(m); grp.userData.t.push(m); });
  grp.userData.glow = glow(scene, [pos[0], pos[1] + .6, pos[2]], '#ffb050', 3.2, 0);
  return grp; }
function setFire(F, t, lvl, cam) { F.visible = lvl > .01; F.userData.glow.material.opacity = Math.min(1, lvl) * .5;
  for (const m of F.userData.t) { const u = m.userData, fl = .85 + .15 * Math.sin(t * 11 + u.ph) + .08 * Math.sin(t * 23 + u.ph * 2), h = lvl * u.k * fl;
    m.scale.set(.6 + lvl * .4, Math.max(h, .001), 1); m.position.set(u.x, .55 * h, u.z); m.lookAt(cam.position.x, F.position.y + m.position.y, cam.position.z); } }
function logsPile(g, x, z) { const wood = painted(woodTex({ base: '#8a5a32' })), grp = new THREE.Group(); grp.position.set(x, 0, z); g.add(grp);
  for (let L = 0; L < 5; L++) { const along = L % 2 === 0; for (let k = 0; k < (along ? 5 : 9); k++) {
    const m = new THREE.Mesh(new THREE.CylinderGeometry(.07, .075, along ? 2.2 : 1.1, 7), wood);
    if (along) { m.rotation.z = Math.PI / 2; m.position.set(0, .08 + L * .13, -.44 + k * .22); } else { m.rotation.x = Math.PI / 2; m.position.set(-1.0 + k * .25, .08 + L * .13, 0); }
    grp.add(m); } }
  const top = new THREE.Group(); for (let k = 0; k < 7; k++) { const m = new THREE.Mesh(new THREE.CylinderGeometry(.06, .065, 1.1, 7), wood); m.rotation.x = Math.PI / 2; m.rotation.y = (k - 3) * .04; m.position.set(-.85 + k * .28, .95, 0); top.add(m); }
  grp.add(top); return grp; }
function diya() { const grp = new THREE.Group(); const leaf = new THREE.Mesh(new THREE.CylinderGeometry(.13, .09, .05, 10), flat('#4e8a3a')); grp.add(leaf);
  const f = new THREE.Mesh(new THREE.SphereGeometry(.03, 8, 6), new THREE.MeshBasicMaterial({ color: '#ffd25a', toneMapped: false })); f.position.y = .06; grp.add(f);
  for (let k = 0; k < 4; k++) { const p = new THREE.Mesh(new THREE.SphereGeometry(.03, 8, 6), flat(MARI[k % 3])); p.position.set(Math.cos(k * 1.6) * .07, .04, Math.sin(k * 1.6) * .07); grp.add(p); }
  return grp; }

// ---------------------------------------------------------------- A: ghat (x = 0) + kül bölümü (x ≈ 7)
const PC = [0, 0, -2.2], WY = -.85;
function buildA(scene) {
  const g = new THREE.Group(); scene.add(g); const L = new THREE.Group(); scene.add(L);
  const stone = painted(stoneTex({ base: '#e8d8bc', rep: [6, 4] }));
  const deck = new THREE.Mesh(new THREE.BoxGeometry(26, .4, 9), stone); deck.position.set(3, -.2, -.1); g.add(deck);
  for (let k = 0; k < 3; k++) { const st = new THREE.Mesh(new THREE.BoxGeometry(26, .3, .55), stone); st.position.set(3, -.45 - k * .28 + .05, -4.85 - k * .55); g.add(st); }
  dyn.water = new THREE.Mesh(new THREE.PlaneGeometry(160, 70), painted(waterTex(), { emissive: '#3a7090', emissiveIntensity: .15 })); dyn.water.rotation.x = -Math.PI / 2; dyn.water.position.set(3, WY, -40); g.add(dyn.water);
  const R = rng(5); for (let i = 0; i < 6; i++) { const um = new THREE.Group(); const pole = new THREE.Mesh(new THREE.CylinderGeometry(.03, .03, 2.4, 6), flat('#7a5a42')); pole.position.y = 1.2; um.add(pole);
    const top = new THREE.Mesh(new THREE.ConeGeometry(1.0, .45, 10), flat(['#e8742a', '#f6c23a', '#c8303a'][i % 3])); top.position.y = 2.45; um.add(top); um.position.set(i < 3 ? -3.6 - i * 2.6 : 12.5 + (i - 3) * 2.6, 0, -3.2 - R() * .6); g.add(um); }
  vista(g); dyn.pyre = logsPile(g, PC[0], PC[2]);
  dyn.shroudA = shroud(); dyn.shroudA.position.set(PC[0], .82, PC[2]); g.add(dyn.shroudA);
  dyn.fire = flames(scene, [PC[0], .7, PC[2]]);
  // kül bölümü: çömlek, yaprak kandiller
  dyn.urn = new THREE.Group(); const um = flat('#b8643a');
  const body = new THREE.Mesh(new THREE.SphereGeometry(.16, 16, 12), um); body.scale.y = .9; dyn.urn.add(body);
  const neck = new THREE.Mesh(new THREE.CylinderGeometry(.08, .1, .1, 12), um); neck.position.y = .17; dyn.urn.add(neck);
  const cloth = new THREE.Mesh(new THREE.SphereGeometry(.1, 10, 6, 0, 6.29, 0, 1.4), flat('#e8402a')); cloth.position.y = .2; dyn.urn.add(cloth); scene.add(dyn.urn);
  dyn.diyas = []; for (let k = 0; k < 7; k++) { const d = diya(); scene.add(d); dyn.diyas.push(d); }
  dayLights(L, 3); shadows(g); sets.A = { g, L };
}
// ---------------------------------------------------------------- B: giysi → ışık → filiz (x = 200)
function buildB(scene) {
  const g = new THREE.Group(); g.position.x = 200; scene.add(g); const L = new THREE.Group(); scene.add(L);
  const grass = new THREE.Mesh(new THREE.PlaneGeometry(30, 30), painted(grassTex([6, 6]))); grass.rotation.x = -Math.PI / 2; g.add(grass);
  const leaf = painted(leafTex('#3f7a52')); for (let i = 0; i < 6; i++) cypress(g, -5 + i * 2, -5 - (i % 2), 4 + (i % 3) * .8, leaf);
  vista(g);
  const wood = painted(woodTex({ base: '#a8743e' }));
  for (const s of [-1, 1]) { const p = new THREE.Mesh(new THREE.CylinderGeometry(.04, .05, 1.9, 8), wood); p.position.set(-1.2 + s * .55, .95, -.6); g.add(p); }
  const bar = new THREE.Mesh(new THREE.CylinderGeometry(.03, .03, 1.3, 8), wood); bar.rotation.z = Math.PI / 2; bar.position.set(-1.2, 1.88, -.6); g.add(bar);
  dyn.garment = icon((c, W, H) => { c.fillStyle = '#f4f2ea'; c.strokeStyle = INK; c.lineWidth = W * .025; c.lineJoin = 'round';
    c.beginPath(); c.moveTo(W * .36, H * .06); c.lineTo(W * .64, H * .06); c.lineTo(W * .95, H * .26); c.lineTo(W * .84, H * .42); c.lineTo(W * .7, H * .34); c.lineTo(W * .72, H * .96); c.lineTo(W * .28, H * .96); c.lineTo(W * .3, H * .34); c.lineTo(W * .16, H * .42); c.lineTo(W * .05, H * .26); c.closePath(); c.fill(); c.stroke();
    c.fillStyle = '#e8b84a'; c.fillRect(W * .29, H * .88, W * .43, H * .05); c.beginPath(); c.arc(W * .5, H * .06, W * .08, 0, Math.PI); c.stroke(); }, .9, 1.15);
  dyn.garment.position.set(198.8, 1.25, -.55); scene.add(dyn.garment);
  dyn.orb = glow(scene, [198.8, 1.3, -.4], '#ffe2a0', 1.1, 0);
  dyn.orbCore = new THREE.Mesh(new THREE.SphereGeometry(.16, 16, 12), new THREE.MeshBasicMaterial({ color: '#ffd25a', toneMapped: false })); scene.add(dyn.orbCore);
  const pot = new THREE.Mesh(new THREE.CylinderGeometry(.22, .16, .3, 16), flat('#c8743a')); pot.position.set(1.6, .15, -.4); g.add(pot);
  const soil = new THREE.Mesh(new THREE.CylinderGeometry(.2, .2, .02, 16), flat('#6a4a2a')); soil.position.set(1.6, .3, -.4); g.add(soil);
  dyn.sprout = new THREE.Group(); const stem = new THREE.Mesh(new THREE.CylinderGeometry(.015, .02, .5, 6), flat('#4e9a3a')); stem.position.y = .25; dyn.sprout.add(stem);
  for (const s of [-1, 1]) { const lf = new THREE.Mesh(new THREE.SphereGeometry(.12, 10, 8), flat('#6ab84a')); lf.scale.set(1, .35, .6); lf.position.set(s * .1, .48, 0); lf.rotation.z = s * .5; dyn.sprout.add(lf); }
  dyn.sprout.position.set(201.6, .3, -.4); scene.add(dyn.sprout);
  dayLights(L, 200); shadows(g); sets.B = { g, L };
}
// ---------------------------------------------------------------- C: avlu (x = 300) + yas köşesi (x ≈ 306)
function buildC(scene) {
  const g = new THREE.Group(); g.position.x = 300; scene.add(g); const L = new THREE.Group(); scene.add(L);
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(16, 8), painted(stoneTex({ base: '#efe4d0', rep: [5, 3] }))); floor.rotation.x = -Math.PI / 2; floor.position.x = 3; g.add(floor);
  const wall = new THREE.Mesh(new THREE.PlaneGeometry(16, 4), painted(plainTex('#f6e6c8', 61, [3, 1]))); wall.position.set(3, 2, -2.6); g.add(wall);
  const band = new THREE.Mesh(new THREE.PlaneGeometry(16, .25), flat('#4a9ab8')); band.position.set(3, 3.3, -2.58); g.add(band);
  const door = new THREE.Mesh(new THREE.BoxGeometry(1.1, 2.1, .06), painted(woodTex({ base: '#3a7a8a', vertical: true }))); door.position.set(-2.4, 1.05, -2.55); g.add(door);
  // tulsi saksısı
  const tp = new THREE.Mesh(new THREE.BoxGeometry(.5, .6, .5), flat('#e8c8a0')); tp.position.set(-1.2, .3, -1.9); g.add(tp);
  const bush = new THREE.Mesh(new THREE.SphereGeometry(.32, 12, 10), painted(leafTex('#4e8a3a'))); bush.position.set(-1.2, .82, -1.9); g.add(bush);
  const wood = painted(woodTex({ base: '#b8844e' }));
  const plat = new THREE.Mesh(new THREE.BoxGeometry(2.0, .25, .8), wood); plat.position.set(.4, .125, -1.1); g.add(plat);
  dyn.shroudC = shroud(); dyn.shroudC.position.set(300.4, .45, -1.1); scene.add(dyn.shroudC);
  const bowl = new THREE.Mesh(new THREE.CylinderGeometry(.12, .08, .08, 14), flat('#c8a24a')); bowl.position.set(1.6, .29, -.8); g.add(bowl);
  const paste = new THREE.Mesh(new THREE.CylinderGeometry(.1, .1, .02, 14), flat('#f2c890')); paste.position.set(1.6, .33, -.8); g.add(paste);
  dyn.petalsC = []; for (let k = 0; k < 16; k++) { const m = new THREE.Mesh(new THREE.SphereGeometry(.045, 8, 6), flat(MARI[k % 3])); scene.add(m); dyn.petalsC.push(m); }
  // yas köşesi: çerçeve (sade yumurta kafa silüeti), kadife çelengi, 13 çentik, kandil
  dyn.photo = icon((c, W, H) => { c.fillStyle = '#8a5a32'; c.fillRect(0, 0, W, H); c.fillStyle = '#dcecf4'; c.fillRect(W * .1, H * .08, W * .8, H * .84);
    c.fillStyle = '#ffffff'; c.strokeStyle = INK; c.lineWidth = W * .025; c.beginPath(); c.ellipse(W * .5, H * .42, W * .2, H * .17, 0, 0, 6.29); c.fill(); c.stroke();
    c.fillStyle = '#f4f2ea'; c.beginPath(); c.roundRect(W * .26, H * .6, W * .48, H * .32, 30); c.fill(); c.stroke(); }, .7, .85);
  dyn.photo.material.depthWrite = true; dyn.photo.position.set(306, 1.75, -2.55); scene.add(dyn.photo);
  dyn.garland = []; for (let k = 0; k < 26; k++) { const a = Math.PI * (k / 25), m = new THREE.Mesh(new THREE.SphereGeometry(.045, 8, 6), flat(MARI[k % 3]));
    m.position.set(306 + Math.cos(a) * .42, 1.75 - Math.sin(a) * .62 + .25, -2.5); scene.add(m); dyn.garland.push(m); }
  dyn.ticks = []; for (let k = 0; k < 13; k++) { const m = new THREE.Mesh(new THREE.BoxGeometry(.025, .2, .01), flat(k % 5 === 4 ? '#c8303a' : '#5a3a2a'));
    const grp = Math.floor(k / 5), i = k % 5; if (i === 4) { m.rotation.z = 1.1; m.position.set(307.05 + grp * .4 + .06, 1.0, -2.56); } else m.position.set(306.95 + grp * .4 + i * .045, 1.0, -2.56);
    scene.add(m); dyn.ticks.push(m); }
  const shelf = new THREE.Mesh(new THREE.BoxGeometry(1.1, .06, .3), wood); shelf.position.set(6, 1.05, -2.45); g.add(shelf);
  dyn.lamp = diya(); dyn.lamp.position.set(306.3, 1.1, -2.4); scene.add(dyn.lamp); dyn.lampGlow = glow(scene, [306.3, 1.22, -2.35], '#ffc060', .5, .6);
  L.add(new THREE.HemisphereLight('#fff6ea', '#e8d0a8', 1.9));
  const s = sun('#fff0d8', 2.2, [-.4, -.72, -.56], [302.5, 0, -1], { ext: 9 }); L.add(s); L.add(s.target); dyn.sunC = V(-.4, -.72, -.56).normalize();
  shadows(g); sets.C = { g, L };
}
// ---------------------------------------------------------------- D: sokak (x = 400)
function buildD(scene) {
  const g = new THREE.Group(); g.position.x = 400; scene.add(g); const L = new THREE.Group(); scene.add(L);
  const road = new THREE.Mesh(new THREE.PlaneGeometry(50, 12), painted(pathTex([10, 3]))); road.rotation.x = -Math.PI / 2; road.position.x = 8; g.add(road);
  const fac = icon((c, W, H) => { const cols = ['#f2c6a0', '#a8d0e0', '#f6e2a0', '#e8b0b8', '#c8e0b0', '#f0d8c0'];
    for (let i = 0; i < 12; i++) { const x0 = i * W / 12, w = W / 12; c.fillStyle = cols[i % 6]; c.fillRect(x0, H * (.08 + (i % 3) * .05), w, H); c.strokeStyle = '#8a6a5a'; c.lineWidth = 4; c.strokeRect(x0, H * (.08 + (i % 3) * .05), w, H);
      c.fillStyle = '#4a6a8a'; for (const fy of [.35, .62]) { c.beginPath(); c.roundRect(x0 + w * .22, H * fy, w * .22, H * .14, 6); c.fill(); c.beginPath(); c.roundRect(x0 + w * .56, H * fy, w * .22, H * .14, 6); c.fill(); }
      c.fillStyle = '#7a4a2a'; c.fillRect(x0 + w * .38, H * .82, w * .24, H * .18); } }, 40, 6, 2048);
  fac.material.depthWrite = true; fac.renderOrder = 0; fac.position.set(8, 3, -3.6); g.add(fac);
  const wood = painted(woodTex({ base: '#c8a060' }));
  dyn.bier = new THREE.Group(); for (const s of [-1, 1]) { const p = new THREE.Mesh(new THREE.CylinderGeometry(.035, .035, 3.0, 8), wood); p.rotation.z = Math.PI / 2; p.position.set(0, 0, s * .3); dyn.bier.add(p); }
  for (let k = 0; k < 6; k++) { const r = new THREE.Mesh(new THREE.CylinderGeometry(.025, .025, .62, 6), wood); r.rotation.x = Math.PI / 2; r.position.set(-.75 + k * .3, .02, 0); dyn.bier.add(r); }
  const sh2 = shroud(); sh2.position.y = .2; dyn.bier.add(sh2); scene.add(dyn.bier);
  dayLights(L, 404); shadows(g); sets.D = { g, L };
}
// ---------------------------------------------------------------- E: ağaç altı mezar + ermiş türbesi (x = 500)
function buildE(scene) {
  const g = new THREE.Group(); g.position.x = 500; scene.add(g); const L = new THREE.Group(); scene.add(L);
  const grass = new THREE.Mesh(new THREE.PlaneGeometry(30, 30), painted(grassTex([6, 6]))); grass.rotation.x = -Math.PI / 2; g.add(grass);
  vista(g); const leaf = painted(leafTex('#4a8a4a'));
  const trunk = new THREE.Mesh(new THREE.CylinderGeometry(.28, .42, 3.2, 10), painted(woodTex({ base: '#7a5a3a', vertical: true }))); trunk.position.set(-1.6, 1.6, -1.8); g.add(trunk);
  for (const [x, y, z, r] of [[-1.6, 3.6, -1.8, 1.6], [-.4, 3.3, -1.6, 1.2], [-2.8, 3.2, -1.9, 1.2], [-1.4, 4.4, -2.2, 1.1]]) { const c = new THREE.Mesh(new THREE.SphereGeometry(r, 16, 12), leaf); c.scale.y = .7; c.position.set(x, y, z); g.add(c); }
  for (let k = 0; k < 5; k++) { const r = new THREE.Mesh(new THREE.CylinderGeometry(.02, .02, 2.2, 5), flat('#7a5a3a')); r.position.set(-.6 + k * .35, 2.1, -1.2 - k * .1); g.add(r); }
  const soil = painted(soilTex([1, 1]));
  dyn.grave = new THREE.Mesh(new THREE.SphereGeometry(1, 20, 10, 0, 6.29, 0, Math.PI / 2), soil); dyn.grave.scale.set(.55, .22, .32); dyn.grave.position.set(-.2, 0, -.4); g.add(dyn.grave);
  for (let k = 0; k < 14; k++) { const f = new THREE.Mesh(new THREE.SphereGeometry(.045, 8, 6), flat(MARI[k % 3])); const a = k * 2.39; f.position.set(-.2 + Math.cos(a) * .3, .2 - Math.abs(Math.sin(a)) * .05, -.4 + Math.sin(a) * .16); g.add(f); }
  // ermiş türbesi (samadhi): kare taban + beyaz kubbe + safran bayrak
  const wb = flat('#f4efe4'), sx = 1.7;
  const base = new THREE.Mesh(new THREE.BoxGeometry(1.0, .6, 1.0), wb); base.position.set(sx, .3, -1.5); g.add(base);
  const dome = new THREE.Mesh(new THREE.SphereGeometry(.45, 18, 10, 0, 6.29, 0, Math.PI / 2), wb); dome.position.set(sx, .6, -1.5); g.add(dome);
  const tip = new THREE.Mesh(new THREE.ConeGeometry(.06, .25, 8), flat('#d8a83a')); tip.position.set(sx, 1.18, -1.5); g.add(tip);
  const pole = new THREE.Mesh(new THREE.CylinderGeometry(.02, .02, 1.4, 6), flat('#7a5a42')); pole.position.set(sx + .65, .7, -1.2); g.add(pole);
  dyn.flag = new THREE.Mesh(new THREE.PlaneGeometry(.45, .3, 8, 1), new THREE.MeshLambertMaterial({ color: '#f08a2a', side: THREE.DoubleSide })); dyn.flag.position.set(sx + .88, 1.25, -1.2); g.add(dyn.flag); dyn.flagP = dyn.flag.geometry.attributes.position.array.slice();
  dyn.noFireE = icon((c, W, H) => { circleBg(c, W, H, '#fff6e8'); c.save(); c.translate(W * .2, H * .18); c.scale(.6, .64); flame(c, W, H); c.restore(); slash(c, W, H); }, .8, .8); scene.add(dyn.noFireE);
  dayLights(L, 500); shadows(g); sets.E = { g, L };
}
// ---------------------------------------------------------------- F: menü taşları (x = 600)
function buildF(scene) {
  const g = new THREE.Group(); g.position.x = 600; scene.add(g); const L = new THREE.Group(); scene.add(L);
  const grass = new THREE.Mesh(new THREE.PlaneGeometry(30, 30), painted(grassTex([6, 6]))); grass.rotation.x = -Math.PI / 2; g.add(grass);
  const leaf = painted(leafTex('#3f7a52')); for (let i = 0; i < 7; i++) cypress(g, -4 + i * 1.35, -3.2 - (i % 2) * .6, 4.5 + (i % 3) * .7, leaf);
  vista(g); const stone = painted(plainTex('#f2ede2', 33)); const ledge = new THREE.Mesh(new THREE.BoxGeometry(3.6, .25, .5), painted(plainTex('#d8cfbc', 34))); ledge.position.set(0, .12, 0); g.add(ledge);
  dyn.menu = []; const keys = ['hilal', 'alev', 'hac', 'yildiz', 'teker', 'kase', 'balbal'];
  keys.forEach((k, i) => { const x = -1.5 + i * .5; const grp = new THREE.Group(); grp.position.set(x, .25, 0);
    const b = new THREE.Mesh(new THREE.BoxGeometry(.38, .62, .1), stone); b.position.y = .31; grp.add(b); const c2 = new THREE.Mesh(new THREE.CylinderGeometry(.19, .19, .1, 16), stone); c2.rotation.x = Math.PI / 2; c2.position.y = .62; grp.add(c2);
    const s2 = icon((c, W, H) => SYM[k](c, W, H), .3, .3); s2.position.set(0, .45, .056); grp.add(s2); g.add(grp); dyn.menu.push({ grp, k }); });
  const chk = () => icon((c, W, H) => { c.fillStyle = '#3fae6a'; c.strokeStyle = INK; c.lineWidth = W * .05; c.beginPath(); c.arc(W / 2, H / 2, W * .42, 0, 6.29); c.fill(); c.stroke();
    c.strokeStyle = '#ffffff'; c.lineWidth = W * .1; c.lineCap = 'round'; c.beginPath(); c.moveTo(W * .3, H * .52); c.lineTo(W * .45, H * .66); c.lineTo(W * .72, H * .36); c.stroke(); }, .22, .22);
  dyn.checks = [chk(), chk()]; dyn.checks.forEach(m => scene.add(m));
  dyn.halo = glow(scene, [600.5, .75, .1], '#ffc070', 1.1, 0);
  dayLights(L, 600); shadows(g); sets.F = { g, L };
}

// ---------------------------------------------------------------- kamera
function cameraPath() {
  const W = (t, pos, look, fov = 44, creep = .24) => ({ t, dur: .3, move: 'whip', pos, look, fov, creep });
  const H = (t, dur, pos, look, fov = 44, creep = .24, drift) => ({ t, dur, pos, look, fov, creep, drift });
  const bx = t => 396.5 + (t - PS(4)) * .75;
  const k = [
    // P01 ghat: yanan odun yığını, sonra E: yakılmayan küçük mezar
    { t: 0, pos: [1.4, 2.3, 4.4], look: [.3, 1.0, -2.2], fov: 46, creep: .2, drift: .03 },
    H(P(1, .5), P(1, .5) - .1, [1.6, 2.0, 2.8], [0, 1.1, -2.3], 44, .24),
    W(P(1, .58) + .1, [500.4, 1.4, 2.6], [499.9, .4, -.4], 44, .26),
    H(PE(1) + .2, PE(1) - P(1, .58) - .3, [500.2, 1.2, 1.9], [499.85, .45, -.4], 42, .26),
    // P02 giysi → ışık → filiz
    W(PS(2) + .1, [199.6, 1.7, 5.2], [199.4, 1.15, -.5], 46, .24),
    H(P(2, .55), P(2, .55) - PS(2) - .4, [199.8, 1.6, 4.8], [199.7, 1.1, -.5], 46, .22),
    H(PE(2) + .2, PE(2) - P(2, .55), [201.1, 1.2, 3.0], [201.4, .6, -.4], 44, .24),
    // P03 avlu
    W(PS(3) + .1, [300.6, 2.3, 5.4], [300.5, .8, -1.0], 48, .24),
    H(PE(3), PE(3) - PS(3) - .5, [300.5, 2.0, 4.6], [300.5, .75, -1.0], 46, .24),
    // P04 sokak: sedye yana yürür
    W(PS(4) + .1, [bx(PS(4)) + .4, 1.9, 5.4], [bx(PS(4)), 1.3, -.2], 46, .2),
    H(PE(4) + .1, PE(4) - PS(4) - .5, [bx(PE(4)) + .3, 1.8, 5.0], [bx(PE(4)), 1.3, -.2], 46, .18),
    // P05 oğul odunların çevresinde döner, meşaleyi uzatır
    W(PS(5) + .1, [.6, 2.4, 4.2], [0, .9, -2.2], 46, .22),
    H(P(5, .6), P(5, .6) - PS(5) - .4, [.3, 2.2, 3.6], [0, .9, -2.2], 46, .22),
    H(PE(5) + .2, PE(5) - P(5, .6), [-1.0, 1.6, 1.4], [-.3, 1.0, -1.6], 42, .26),
    // P06 ateş büyür, ışık yükselir
    W(PS(6) + .1, [1.2, 1.4, 3.8], [0, 1.4, -2.2], 46, .22),
    H(PE(6) + .2, PE(6) - PS(6) - .4, [.9, 1.3, 4.4], [0, 2.6, -2.4], 50, .18),
    // P07 kül çömleği nehre, yaprak kandiller
    W(PS(7) + .1, [8.9, 1.9, -.4], [7.0, -.5, -6.0], 46, .24),
    H(PE(7) + .2, PE(7) - PS(7) - .4, [8.7, 1.6, -1.2], [7.3, -.6, -7.4], 44, .22),
    // P08 ağaç altı: küçük mezar + ermiş türbesi
    W(PS(8) + .1, [500.6, 1.7, 3.8], [500.3, .7, -.9], 46, .22),
    H(P(8, .55), P(8, .55) - PS(8) - .4, [500.5, 1.6, 3.4], [500.4, .7, -1.0], 46, .22),
    H(PE(8) + .2, PE(8) - P(8, .55), [501.5, 1.6, 3.7], [501.8, .85, -1.0], 44, .24),
    // P09 yas köşesi
    W(PS(9) + .1, [306.4, 1.6, 3.4], [306.4, 1.4, -2.4], 44, .24),
    H(PE(9) + .2, PE(9) - PS(9) - .4, [306.5, 1.55, 2.6], [306.5, 1.45, -2.4], 42, .24),
    // P10 menü taşları
    W(PS(10) + .1, [599.5, 1.2, 6.2], [599.5, .6, 0], 44, .22),
    H(P(10, .5), P(10, .5) - PS(10) - .3, [599.7, 1.1, 5.4], [599.7, .6, 0], 44, .24),
    { t: DUR, dur: DUR - P(10, .5) - .2, pos: [600.5, .8, 1.25], look: [600.5, .65, 0], fov: 40, creep: .2 },
  ];
  const cp = new CamPath(k, { fps: FPS }); cp.kick(P(5, .72), .5); return cp;
}

export async function setup(ctx) {
  C = ctx;
  for (const w of ctx.words) { const p = PT[w.part] ||= { s: w.start, e: w.end }; p.s = Math.min(p.s, w.start); p.e = Math.max(p.e, w.end); }
  DUR = Math.ceil((ctx.words[ctx.words.length - 1].end + 1.3) * FPS) / FPS;
  const { scene } = ctx; scene.background = new THREE.Color('#cfe9f7');
  buildA(scene); buildB(scene); buildC(scene); buildD(scene); buildE(scene); buildF(scene);
  for (const n of Object.keys(LOOK)) cast[n] = new Toon(LOOK[n], scene);
  for (const [l, n] of EXTRA) cast[n] = new Toon(LOOK[l], scene);
  fx.smoke = new Smoke(scene, { color: '#c8c0c8', maxPoints: 900, H: ctx.H });
  fx.smoke.wisps.push({ n: 90, size: .55, alpha: .28, speed: .14, on: t => fireLvl(t) > .2,
    path: (u, t, i) => [PC[0] + Math.sin(i * 1.7) * .6 + Math.sin(u * 4 + t * .7) * .3 + u * 1.2, 1.2 + u * 6, PC[2] + Math.cos(i * 2.3) * .3 - u * .8] });
  fx.petals = new Smoke(scene, { color: '#f39a1e', maxPoints: 300, H: ctx.H });
  fx.petals.wisps.push({ n: 70, size: .05, alpha: .9, speed: .35, on: t => t >= PS(4) && t < PE(4) + .3,
    path: (u, t, i) => [396 + ((i * 1.37) % 1) * 10 + (t - PS(4)) * .4 + Math.sin(u * 6 + i) * .1, 2.6 - u * 2.6, Math.sin(i * 2.9) * 1.2] });
  dyn.cam = cameraPath();
  const cue = (t, type, extra = {}) => CUES.push({ t: +t.toFixed(3), type, ...extra });
  for (const k of [2, 3, 4, 5, 6, 7, 8, 9, 10]) cue(PS(k) + .05, 'whoosh');
  cue(P(1, .58), 'whoosh');
}
function fireLvl(t) {
  if (t < PS(2)) return 1;
  if (t < PS(5)) return 0;
  if (t < PS(6)) return ramp(t, P(5, .72), PE(5) + .2);
  if (t < PS(8)) return 1 + .45 * ramp(t, PS(6), P(6, .5));
  return 0;
}

// ---------------------------------------------------------------- KARE KARE
const vis = (s, on) => { sets[s].g.visible = on; sets[s].L.visible = on; };
function camSet(cam) { const x = cam.position.x; return x > 550 ? 'F' : x > 450 ? 'E' : x > 350 ? 'D' : x > 250 ? 'C' : x > 150 ? 'B' : 'A'; }
const WARM = '#fff0d0', SHADE = '#dcd8ee';
export function frame(t, ctx) {
  const { cam } = ctx, st = dyn.cam.apply(cam, t), here = camSet(cam);
  for (const s of ['A', 'B', 'C', 'D', 'E', 'F']) vis(s, s === here);
  for (const c of Object.values(cast)) c.hide();
  for (const o of [dyn.fire, dyn.urn, ...dyn.diyas, dyn.garment, dyn.orbCore, dyn.sprout, dyn.shroudC, ...dyn.petalsC, dyn.photo, ...dyn.garland, ...dyn.ticks, dyn.lamp, dyn.bier, dyn.noFireE, ...dyn.checks]) o.visible = false;
  for (const gl of [dyn.halo, dyn.orb, dyn.lampGlow, dyn.fire.userData.glow]) gl.material.opacity = 0;
  const tint = [1, 1, 1], env = ctx.env, talk = (a, b) => t >= a && t <= b ? flap(env, t) : 0;
  const bl = (seed) => blinkAt(t, seed, []);
  const put = (n, x, z, p = {}, y = 0) => { const c = cast[n]; c.show(); c.place(x, y, z, cam, tint);
    c.draw({ expr: 'neutral', look: 0, lookY: 0, blink: bl(Math.abs(Math.round(x * 7 + z * 13)) % 97 + 1), lit: 1, shade: SHADE, rim: { color: WARM, a: .2 }, armL: [14, 8], armR: [14, 8], ...p });
    c.castFrom(dyn.sun, true); return c; };
  if (here === 'A') {
    const lvl = fireLvl(t); setFire(dyn.fire, t, lvl, cam);
    dyn.water.material.map.offset.set(t * .01, -t * .015);
    if (cam.position.x < 4) {
      if (t < PS(2)) {
        // ---- P01: yanan yığın; rahip ve aile uzaktan bakar
        put('rahip', -1.9, -.9, { expr: 'focused', look: .5, lookY: .1, armL: [30, 50], armR: [30, 50] });
        put('ogul', 1.7, -.6, { expr: 'worried', look: -.6, lookY: .1 });
        put('anne', 2.4, .1, { expr: 'worried', look: -.6, armL: [40, 70], armR: [40, 70] });
      } else if (t < PS(6)) {
        // ---- P05: oğul meşaleyle yığının çevresinde döner, sonra ateşi yakar
        const u = ramp(t, PS(5) + .1, P(5, .6)), th = Math.PI / 2 + u * Math.PI * 2 * .875, light = t >= P(5, .6);
        const ox = PC[0] + Math.cos(th) * 1.55, oz = PC[2] + Math.sin(th) * 1.05, vx = -Math.sin(th);
        const walking = u > 0 && u < 1, ph = t * 7;
        const o = put('ogul', light ? -1.25 : ox, light ? -1.3 : oz, { expr: 'focused', look: light ? .6 : 0, propR: 'torch', armR: light ? [75, 15] : [100, 40],
          walk: walking ? ph : null, walkDir: walking && Math.abs(vx) > .35 ? Math.sign(vx) : 0, bob: walking ? -Math.abs(Math.cos(ph)) * 7 : 0 });
        const h = o.hand(1); if (h) { dyn.fire.userData.glow; }
        put('rahip', 1.7, -1.0, { expr: 'focused', look: -.5, armL: [60, 40], armR: [60, 40], mouth: 0 });
        put('anne', 2.4, .2, { expr: 'worried', look: -.6, armL: [40, 70], armR: [40, 70] });
        put('adam1', -2.3, .2, { look: .5 }); put('torun', 2.0, .6, { look: -.6, expr: 'worried' });
      } else {
        // ---- P06: rahip sunu yapar (kollar öne), ışık küresi duman içinde yükselir
        const off = ramp(t, PS(6), P(6, .4));
        put('rahip', 1.35, -1.25, { expr: 'focused', look: -.6, lid: .3, armL: [60 + off * 40, 30], armR: [60 + off * 40, 30] });
        put('ogul', -1.3, -1.2, { expr: 'worried', look: .6, lid: .2, armL: [40, 60], armR: [40, 60] });
        put('anne', 2.3, .1, { expr: 'worried', look: -.6, armL: [40, 70], armR: [40, 70] });
        const r = ramp(t, P(6, .45), PE(6) + .3); dyn.orbCore.visible = r > 0; dyn.orb.material.opacity = r > 0 ? .85 : 0;
        const op = [PC[0] + Math.sin(t * 1.5) * .15, 1.6 + r * 3.2, PC[2]]; dyn.orbCore.position.set(...op); dyn.orb.position.set(...op);
      }
    } else {
      // ---- P07: oğul basamakta çömleği suya bırakır, kandiller akar
      const rel = ramp(t, PS(7) + .3, P(7, .45)), drift = ramp(t, P(7, .45), PE(7) + 1);
      put('ogul', 6.75, -5.15, { expr: 'worried', look: .3, lookY: .5, gazeY: 1, lean: 8 * (1 - drift), armL: [60 - rel * 30, 40], armR: [60 - rel * 30, 40] }, -.45);
      put('rahip', 6.1, -4.2, { expr: 'neutral', look: .5, lookY: .4, gazeY: .6, lid: .2 }, -.2);
      dyn.urn.visible = true; dyn.urn.position.set(7.1 + drift * .5, lerp(.25, WY + .06, rel) + Math.sin(t * 2) * .01 * rel, lerp(-5.45, -6.3, rel) - drift * 2.4); dyn.urn.rotation.z = Math.sin(t * 1.6) * .06 * rel;
      dyn.diyas.forEach((d, k) => { d.visible = true; const a = (t - PS(7)) * .12 + k * .11; d.position.set(5.8 + k * .45 + Math.sin(t + k) * .05, WY + .03, -6.4 - k * .5 - a * 2); d.rotation.y = t * .3 + k; });
    }
  } else if (here === 'B') {
    // ---- P02: beden bir elbise; ruh (ışık) çıkar ve yeni bedene (filiz) geçer
    dyn.garment.visible = true; dyn.garment.lookAt(cam.position.x, dyn.garment.position.y, cam.position.z);
    const out = ramp(t, P(2, .2), P(2, .4)), go = ramp(t, P(2, .55), P(2, .85)), grow = ramp(t, P(2, .8), PE(2) + .2);
    const ox = lerp(198.8, 201.6, go), oy = 1.25 + out * .4 + Math.sin(go * Math.PI) * .5 - go * .5 + Math.sin(t * 3) * .03;
    dyn.orbCore.visible = out > 0 && go < .98; dyn.orbCore.position.set(ox, oy, -.3); dyn.orb.position.set(ox, oy, -.3); dyn.orb.material.opacity = dyn.orbCore.visible ? .9 : 0;
    dyn.garment.material.opacity = 1 - out * .45; dyn.garment.material.transparent = true;
    dyn.sprout.visible = true; dyn.sprout.scale.set(.3 + grow * .7, .05 + grow * .95, .3 + grow * .7);
    put('rahip', 200.35, -.9, { expr: 'smile', look: t < P(2, .55) ? -.6 : .6, armL: [70, 40], armR: t < P(2, .5) ? [100, 60] : [80, 40], mouth: 0 });
  } else if (here === 'C') {
    if (t < PS(9) - .3) {
      // ---- P03: yıkanır, sandal ve çiçek, beyaz bez
      dyn.shroudC.visible = true; const fl = dyn.shroudC.userData.flowers;
      fl.forEach((f, k) => { const a = P(3, .45) + k * .06; f.visible = t >= a; f.scale.setScalar(.3 + .7 * ramp(t, a, a + .12)); });
      dyn.petalsC.forEach((m, k) => { const a = P(3, .4) + k * .07, u = ramp(t, a, a + .8); m.visible = u > 0 && u < 1; m.position.set(300.1 + ((k * .37) % 1) * .8, 1.6 - u * 1.1, -1.1 + Math.sin(k) * .2); });
      const sprinkle = t >= P(3, .35) && t < P(3, .8);
      put('anne', 299.4, -.55, { expr: 'worried', look: .6, lookY: .3, gazeY: .6, armR: sprinkle ? [80 + Math.sin(t * 8) * 15, 30] : [40, 70], armL: [40, 70] });
      put('ogul', 301.55, -.5, { expr: 'worried', look: -.6, lookY: .3, gazeY: .6, propL: t < P(3, .45) ? null : 'plate', armL: [70, 30] });
      put('komsu', 302.4, -1.4, { look: -.6, expr: 'worried' }); put('torun', 299.0, .15, { look: .5 });
    } else {
      // ---- P09: 13 gün yas: fotoğraf + çelenk + çentikler
      dyn.photo.visible = dyn.lamp.visible = true; dyn.lampGlow.material.opacity = .55 + .1 * Math.sin(t * 9);
      dyn.garland.forEach((m, k) => { const a = P(9, .55) + k * .025; m.visible = t >= a; });
      dyn.ticks.forEach((m, k) => { const a = PS(9) + .2 + k * (P(9, .45) - PS(9)) / 13; m.visible = t >= a; });
      put('anne', 305.45, -1.2, { expr: 'worried', look: .5, lookY: .4, gazeY: .6, armL: [60, 60], armR: [60, 60] });
      put('torun', 305.0, -.6, { expr: 'worried', look: .5, lookY: .4 });
      put('komsu', 307.3, -1.0, { expr: 'neutral', look: -.6, propR: 'plate', armR: [70, 30] });
    }
  } else if (here === 'D') {
    // ---- P04: dört erkek bambu sedyeyi omuzlarında taşır, yana yürür
    const bx = 396.5 + (t - PS(4)) * .75, ph = t * 5.6;
    dyn.bier.visible = true; dyn.bier.position.set(bx, 1.3 + Math.sin(ph * 2) * .015, 0); dyn.bier.rotation.x = Math.sin(ph) * .01;
    const w = (n, x, z, o, arm) => put(n, x, z, { walk: ph + o, walkDir: 1, bob: -Math.abs(Math.cos(ph + o)) * 7, look: .7, expr: 'worried', armL: arm, armR: arm });
    const up = [160, 15];
    w('c1', bx + 1.25, .5, 0, up); w('adam1', bx - 1.25, .5, 1.6, up); w('c2', bx + 1.25, -.5, 2.4, up); w('adam2', bx - 1.25, -.5, .8, up);
    put('ogul', bx + 2.4, .2, { walk: ph + 1.1, walkDir: 1, bob: -Math.abs(Math.cos(ph + 1.1)) * 7, look: .7, expr: 'worried', armL: [40, 60], armR: [40, 60] });
    put('rahip', bx - 2.5, .3, { walk: ph + .3, walkDir: 1, bob: -Math.abs(Math.cos(ph + .3)) * 6, look: .7, expr: 'focused', armR: [70, 40] });
  } else if (here === 'E') {
    const p = dyn.flag.geometry.attributes.position, a = dyn.flagP; for (let i = 0; i < p.count; i++) p.setZ(i, a[i * 3 + 2] + Math.sin(a[i * 3] * 9 - t * 5) * .04 * (a[i * 3] + .22)); p.needsUpdate = true;
    const pop = t < PS(2) ? ramp(t, P(1, .62), P(1, .75)) : ramp(t, P(8, .1), P(8, .2)) * (1 - ramp(t, P(8, .5), P(8, .6)));
    dyn.noFireE.visible = pop > .01; dyn.noFireE.scale.setScalar(.2 + pop * .8); dyn.noFireE.position.set(499.8, 1.25, -.4); dyn.noFireE.lookAt(cam.position);
    if (t >= PS(2)) {
      put('rahip', 502.15, -.25, { expr: 'neutral', look: -.6, lookY: .3, armR: [70, 40], armL: t > P(8, .55) ? [100, 50] : [14, 8] });
      put('anne', 498.7, .1, { expr: 'worried', look: .5, lookY: .4, gazeY: .6 });
    }
  } else {
    // ---- P10: hilal ✓, alev ✓, teker (Budizm) parlar
    [598.5, 599].forEach((x, i) => { const c = ramp(t, PS(10) + .2 + i * .25, PS(10) + .5 + i * .25), m = dyn.checks[i]; m.visible = c > 0; m.position.set(x, 1.12, .2); m.scale.setScalar(.2 + c * .8); m.lookAt(cam.position); });
    const g2 = ramp(t, P(10, .3), P(10, .6)); dyn.halo.material.opacity = g2 * (.7 + .3 * Math.sin(t * 6));
    dyn.menu.forEach(({ grp }, i) => { grp.scale.setScalar(i === 4 ? 1 + g2 * .12 : 1); grp.position.y = .25 + (i === 4 ? g2 * .05 : 0); });
  }
  for (const s of [fx.smoke, fx.petals]) s.update(t);
  const subj = { A: cam.position.x < 4 ? V(0, 1, PC[2]) : V(7.2, -.5, -6.4), B: V(200, 1.2, -.4), C: t < PS(9) ? V(300.4, .6, -1.1) : V(306.4, 1.4, -2.4),
    D: V(396.5 + (t - PS(4)) * .75, 1.3, 0), E: V(500.3, .6, -.8), F: V(600, .6, 0) }[here];
  const look = { focus: cam.position.distanceTo(subj), coc: 3, range: 4, sat: 1.08, lift: [.05, .05, .06], bloom: .45, vignette: .1, tint: [1, 1, 1] };
  look.blur = st.moving > .15 ? 16 : 0;
  return look;
}
