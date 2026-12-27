// "Kapanmayan Hat" — yumurta kafa stili. Zaman PARÇAYA bağlı: P(k, f).
// Setler: mutfak (x=0, gündüz/gece), oda (x=200, gece/gündüz), bahce (x=300)
import * as THREE from 'three';
import { painted, flat, rng, woodTex, D } from '/engine/src/paint.js';
import { Toon, PLUM, flap, blinkAt } from '/engine/src/toon.js';
import { CamPath, smoother } from '/engine/src/camera.js';
import { vistaMat } from '/engine/src/vista.js';

export const NAME = 'kapanmayan-hat-y';
export const FPS = 30;
export let DUR = 70;
export const CUES = [];
export const LOOK = {
  baba: { headW: 268, headH: 250, shortHair: '#dedae2', mustache: '#d2cdd6', cloth: '#93a377', clothDark: '#626f4c', buttons: '#d9c79a', collar: true, bodyW: 206, height: 1.70 },
  ogul: { headW: 260, headH: 246, shortHair: '#6a4b42', cloth: '#6a9cc6', clothDark: '#45719a', collar: true, bodyW: 184, height: 1.76 },
  anne: { headW: 258, headH: 246, longHair: '#b07f64', hairLen: 90, blush: '#eda0a0', cloth: '#d97d92', clothDark: '#a45468', scarf: '#f0c36a', scarfY: 6, collar: false, bodyW: 180, height: 1.60 },
};
const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
const ramp = (t, a, b) => smoother(clamp((t - a) / Math.max(1e-4, b - a), 0, 1));
const V = (...a) => new THREE.Vector3(...a);
let C, PT = {}, cast = {}, sets = {}, dyn = {};
const P = (k, f = 0) => { const p = PT['P' + String(k).padStart(2, '0')]; return p.s + (p.e - p.s) * f; };
const PS = k => P(k, 0), PE = k => P(k, 1);

// ---------- yardımcılar
function cnv(w, h) { const c = document.createElement('canvas'); c.width = w; c.height = h; return [c, c.getContext('2d')]; }
function tx(c, rep = [1, 1]) { const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...rep); return t; }
const sh = (hex, k) => { const c = new THREE.Color(hex); c.multiplyScalar(k); return '#' + c.getHexString(); };
function dab(g, w, h, base, n, r, amt, seed, a0 = .18) { const R = rng(seed); for (let i = 0; i < n; i++) { g.fillStyle = sh(base, 1 + (R() - .5) * amt); g.globalAlpha = a0 + R() * .2; g.beginPath(); g.ellipse(R() * w, R() * h, r * (.4 + R()), r * (.25 + R() * .4), R() * 3.14, 0, 6.29); g.fill(); } g.globalAlpha = 1; }
function box(g, w, h, d, mat, x, y, z, ry = 0) { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat); m.position.set(x, y, z); m.rotation.y = ry; g.add(m); return m; }
function cyl(g, r0, r1, h, mat, x, y, z, n = 18) { const m = new THREE.Mesh(new THREE.CylinderGeometry(r0, r1, h, n), mat); m.position.set(x, y, z); g.add(m); return m; }
function ball(g, r, mat, x, y, z) { const m = new THREE.Mesh(new THREE.SphereGeometry(r, 18, 12), mat); m.position.set(x, y, z); g.add(m); return m; }
function basic(map, k = 1) { const m = new THREE.MeshBasicMaterial({ map }); m.color.setScalar(k); return m; }
function wallpaper(base, motif, seed, kind) {
  const [c, g] = cnv(1024, 1024); g.fillStyle = base; g.fillRect(0, 0, 1024, 1024); dab(g, 1024, 1024, base, 500, 40, .1, seed);
  if (kind === 'karo') { g.strokeStyle = sh(base, .72); g.lineWidth = 4; for (let k = 0; k <= 1024; k += 128) { g.beginPath(); g.moveTo(k, 0); g.lineTo(k, 1024); g.moveTo(0, k); g.lineTo(1024, k); g.stroke(); }
    for (let y = 0; y < 8; y++) for (let x = 0; x < 8; x++) if ((x + y) % 3 === 0) { g.fillStyle = motif; for (let q = 0; q < 4; q++) { const a = q * 1.571; g.beginPath(); g.ellipse(x * 128 + 64 + Math.cos(a) * 20, y * 128 + 64 + Math.sin(a) * 20, 19, 10, a, 0, 6.29); g.fill(); } }
  } else for (let y = 0; y < 8; y++) for (let x = 0; x < 8; x++) { const X = x * 128 + (y % 2) * 64 + 30, Y = y * 128 + 60; g.strokeStyle = sh(motif, .75); g.lineWidth = 4; g.beginPath(); g.moveTo(X, Y + 34); g.quadraticCurveTo(X + 8, Y + 14, X, Y); g.stroke();
    g.fillStyle = motif; for (let q = 0; q < 5; q++) { const a = q * 1.257; g.beginPath(); g.arc(X + Math.cos(a) * 11, Y + Math.sin(a) * 11, 8, 0, 6.29); g.fill(); } g.fillStyle = '#f0c36a'; g.beginPath(); g.arc(X, Y, 6, 0, 6.29); g.fill(); }
  return tx(c, [2, 1]);
}
function skyTex(night) {
  const [c, g] = cnv(512, 512), gr = g.createLinearGradient(0, 0, 0, 512);
  if (night) { gr.addColorStop(0, D('#141c44')); gr.addColorStop(1, D('#3a4a86')); } else { gr.addColorStop(0, D('#7fbbe6')); gr.addColorStop(1, D('#f3e3c0')); }
  g.fillStyle = gr; g.fillRect(0, 0, 512, 512);
  if (night) { const R = rng(5); g.fillStyle = D('#f4f0d8'); for (let i = 0; i < 26; i++) { g.beginPath(); g.arc(R() * 512, R() * 330, 1.5 + R() * 3, 0, 6.29); g.fill(); } g.beginPath(); g.arc(350, 130, 44, 0, 6.29); g.fill(); }
  g.fillStyle = D(night ? '#1c2648' : '#8aa878'); g.beginPath(); g.moveTo(0, 512); g.lineTo(0, 400); g.quadraticCurveTo(130, 330, 270, 395); g.quadraticCurveTo(400, 440, 512, 370); g.lineTo(512, 512); g.fill();
  return tx(c);
}
function phoneTex(name, on) {
  const [c, g] = cnv(512, 1024); g.fillStyle = D(on ? '#1d3f7a' : '#10131f'); g.fillRect(0, 0, 512, 1024);
  if (on) { const gr = g.createLinearGradient(0, 0, 0, 1024); gr.addColorStop(0, D('#3f7fd0')); gr.addColorStop(1, D('#16305f')); g.fillStyle = gr; g.fillRect(0, 0, 512, 1024);
    g.textAlign = 'center'; g.fillStyle = '#ffffff'; g.font = '900 88px "Arial Black", "DejaVu Sans", sans-serif'; const ls = name.split(' '); ls.forEach((l, i) => g.fillText(l, 256, 420 + i * 104, 470));
    g.font = '600 46px sans-serif'; g.fillStyle = '#d5e8ff'; g.fillText('arıyor...', 256, 440 + ls.length * 104);
    g.fillStyle = D('#f3e6cf'); g.beginPath(); g.arc(256, 200, 92, 0, 6.29); g.fill(); g.fillStyle = D('#8d6a58'); g.beginPath(); g.arc(256, 176, 34, 0, 6.29); g.fill(); g.beginPath(); g.ellipse(256, 256, 60, 34, 0, Math.PI, 0); g.fill();
    for (const [x, col] of [[136, '#3fae5c'], [376, '#d2414a']]) { g.fillStyle = D(col); g.beginPath(); g.arc(x, 860, 66, 0, 6.29); g.fill(); } }
  return tx(c);
}
function photoTex(toon) {                          // annenin çerçeveli fotoğrafı: aynı karakter, gülümserken
  toon.draw({ expr: 'tender', look: .15, armL: [14, 10], armR: [14, 10], lit: -1 });
  const [c, g] = cnv(512, 640); g.fillStyle = D('#e9c98f'); g.fillRect(0, 0, 512, 640); g.fillStyle = D('#f4dcae'); g.beginPath(); g.arc(256, 250, 220, 0, 6.29); g.fill();
  const S = toon.c.width / 768; g.drawImage(toon.c, 164 * S, 170 * S, 440 * S, 550 * S, 0, 0, 512, 640); return tx(c);
}
function blanketTex() { const [c, g] = cnv(512, 512), col = ['#c4566a', '#e8b65a', '#5f93a8', '#e9dcc2', '#7d9a62']; for (let y = 0; y < 4; y++) for (let x = 0; x < 4; x++) for (let r = 0; r < 4; r++) { g.fillStyle = col[(x * 2 + y * 3 + r) % 5]; const m = r * 15; g.fillRect(x * 128 + m, y * 128 + m, 128 - 2 * m, 128 - 2 * m); } g.strokeStyle = '#4a3040'; g.lineWidth = 4; for (let k = 0; k <= 512; k += 128) { g.beginPath(); g.moveTo(k, 0); g.lineTo(k, 512); g.moveTo(0, k); g.lineTo(512, k); g.stroke(); } return tx(c, [2, 2]); }
function cardTex(txt, col) { const [c, g] = cnv(384, 256); g.fillStyle = col; g.fillRect(0, 0, 384, 256); g.fillStyle = sh(col, .6); g.fillRect(0, 0, 384, 56); g.fillStyle = '#fff'; g.font = '900 58px "DejaVu Sans", sans-serif'; g.textAlign = 'center'; g.fillText(txt, 192, 165, 350); return tx(c); }
function shadows(g) { g.traverse(o => { if (o.isMesh && !o.userData.noShadow) { o.castShadow = o.receiveShadow = true; } }); }
function sun(color, k, dir, target, ext = 5) { const l = new THREE.DirectionalLight(color, k); l.position.copy(V(...target).addScaledVector(V(...dir).normalize(), -14)); l.target.position.set(...target); l.castShadow = true; l.shadow.mapSize.set(2048, 2048); Object.assign(l.shadow.camera, { left: -ext, right: ext, top: ext, bottom: -ext, near: 1, far: 34 }); l.shadow.bias = -.0006; l.shadow.normalBias = .03; l.shadow.radius = 4; return l; }
function rig(scene, hemi, s, extra = []) { const L = new THREE.Group(); L.add(new THREE.HemisphereLight(...hemi)); if (s) { L.add(s); L.add(s.target); } for (const e of extra) L.add(e); scene.add(L); return L; }
function pt(color, k, x, y, z, dist = 6) { const l = new THREE.PointLight(color, k, dist, 1.6); l.position.set(x, y, z); return l; }
function win(g, x, y, z, w, h) {                   // pencere: gökyüzü (gece/gündüz), beyaz çerçeve, perde
  const gl = new THREE.Mesh(new THREE.PlaneGeometry(w, h), basic(dyn.day)); gl.position.set(x, y, z); gl.userData.noShadow = true; g.add(gl);
  const fr = flat('#efe6d6'); for (const dx of [-w / 2, 0, w / 2]) box(g, .06, h + .06, .08, fr, x + dx, y, z + .02); for (const dy of [-h / 2, h / 2]) box(g, w + .12, .06, .1, fr, x, y + dy, z + .02);
  return gl;
}
const setSky = (m, night) => { m.material.map = night ? dyn.night : dyn.day; };
function phone(g, x, y, z) { const p = new THREE.Group(); p.position.set(x, y, z); g.add(p); box(p, .2, .4, .025, flat('#232a3c'), 0, .2, 0); const s = new THREE.Mesh(new THREE.PlaneGeometry(.175, .36), basic(dyn.scr.off)); s.position.set(0, .2, .0145); s.userData.noShadow = true; p.add(s); p.rotation.x = -.16; p.userData.s = s; return p; }

// ---------- MUTFAK
function buildMutfak(scene) {
  const g = new THREE.Group(); scene.add(g);
  const fl = new THREE.Mesh(new THREE.PlaneGeometry(9, 9), painted(woodTex({ base: '#d9b78c', rep: [2, 2] }))); fl.rotation.x = -Math.PI / 2; g.add(fl);
  box(g, 9, 3.4, .1, painted(wallpaper('#f6eeda', '#9cc3cc', 3, 'karo')), 0, 1.7, -2.5);
  box(g, .1, 3.4, 6, painted(wallpaper('#f2e8d0', '#9cc3cc', 4, 'karo')), -2.6, 1.7, 0); box(g, .1, 3.4, 6, painted(wallpaper('#f2e8d0', '#9cc3cc', 5, 'karo')), 2.6, 1.7, 0);
  dyn.mw = win(g, -.75, 1.95, -2.43, 1.15, 1.1);
  for (const s of [-1, 1]) box(g, .26, 1.35, .05, flat('#e79a8c'), -.75 + s * .66, 1.92, -2.33);
  box(g, 1.75, .2, .07, flat('#e08c80'), -.75, 2.58, -2.32);
  const cab = painted(woodTex({ base: '#a9ccc2' })); box(g, 3.2, .86, .55, cab, .4, .43, -2.15); box(g, 3.3, .06, .62, flat('#efe3cd'), .4, .89, -2.13);
  box(g, 1.3, .7, .32, cab, 1.35, 2.15, -2.28); for (const x of [.98, 1.35, 1.72]) ball(g, .025, flat('#d9b25a'), x, 1.87, -2.1);
  cyl(g, .13, .16, .16, flat('#c24b44'), .95, 1.0, -2.05); cyl(g, .09, .11, .13, flat('#e6ddd0'), .95, 1.15, -2.05); ball(g, .025, flat('#2a2230'), .95, 1.235, -2.05);  // çaydanlık
  for (const [x, c] of [[-.1, '#e0a23c'], [.1, '#7d9a62'], [.3, '#c4566a']]) { cyl(g, .065, .065, .17, flat(c), x, 1.0, -2.1); cyl(g, .07, .07, .03, flat('#efe3cd'), x, 1.1, -2.1); }
  // masa
  const wd = painted(woodTex({ base: '#c48f60' })); box(g, 1.75, .07, .85, wd, 0, .8, -.35); for (const x of [-.78, .78]) for (const z of [-.68, 0]) box(g, .07, .78, .07, wd, x, .39, z);
  box(g, 1.1, .012, .87, flat('#f1e6cf'), 0, .842, -.35); box(g, .82, .34, .012, flat('#f1e6cf'), -.14, .67, .09);
  dyn.drawer = new THREE.Group(); dyn.drawer.position.set(.5, .68, .07); g.add(dyn.drawer); box(dyn.drawer, .42, .15, .05, wd, 0, 0, 0); ball(dyn.drawer, .025, flat('#d9b25a'), 0, 0, .04); box(dyn.drawer, .38, .1, .4, flat('#5e3a22'), 0, -.01, -.22);
  // iki çay bardağı: biri dolu ve buharlı, öteki de dolu ama kimse içmiyor
  dyn.tea = []; for (const x of [-.18, .22]) { const q = new THREE.Group(); q.position.set(x, .85, -.12); g.add(q); cyl(q, .075, .06, .012, flat('#f4efe4'), 0, .006, 0); cyl(q, .034, .026, .07, flat('#a33a1c'), 0, .05, 0); cyl(q, .038, .034, .03, flat('#d8e6ea'), 0, .1, 0); dyn.tea.push(q); }
  dyn.cards = [['KART', '#4f7fae'], ['DERGİ', '#c4566a'], ['KURS', '#7d9a62']].map(([n, c], i) => { const m = new THREE.Mesh(new THREE.BoxGeometry(.27, .19, .012), painted(cardTex(n, c))); m.position.set(-.32 + i * .32, .96, .02); g.add(m); return m; });
  // sarkan lamba
  box(g, .015, .9, .015, flat('#2a2230'), 0, 2.95, -.45); const lamp = new THREE.Mesh(new THREE.ConeGeometry(.24, .2, 24, 1, true), flat('#c24b44')); lamp.material.side = THREE.DoubleSide; lamp.position.set(0, 2.45, -.45); g.add(lamp);
  dyn.bulb = new THREE.Mesh(new THREE.SphereGeometry(.06, 14, 10), new THREE.MeshBasicMaterial({ color: new THREE.Color(2.2, 1.6, .8) })); dyn.bulb.position.set(0, 2.39, -.45); dyn.bulb.userData.noShadow = true; g.add(dyn.bulb);
  shadows(g);
  const d = [.45, -.62, -.62]; dyn.mSun = V(...d).normalize();
  sets.mutfak = { g, day: rig(scene, ['#fff0d8', '#b09a80', 1.75], sun('#ffe0ac', 2.3, d, [0, .9, -.6])), night: rig(scene, ['#7a8cd0', '#4a4870', 1.0], null, [pt('#ffd29a', 6.5, 0, 2.2, .1, 6)]) };
}
// ---------- ANNENİN ODASI
function buildOda(scene) {
  const g = new THREE.Group(); g.position.x = 200; scene.add(g);
  const fl = new THREE.Mesh(new THREE.PlaneGeometry(9, 9), painted(woodTex({ base: '#cfa67c', rep: [2, 2] }))); fl.rotation.x = -Math.PI / 2; g.add(fl);
  box(g, 9, 3.4, .1, painted(wallpaper('#f0e0dc', '#d99aa6', 7, 'cicek')), 0, 1.7, -1.6);
  dyn.ow = win(g, .95, 1.75, -1.53, .95, 1.15);
  const lace = new THREE.MeshBasicMaterial({ color: '#cfc8d8', transparent: true, opacity: .4 }); const l = new THREE.Mesh(new THREE.PlaneGeometry(.42, 1.35), lace); l.position.set(.6, 1.72, -1.42); l.userData.noShadow = true; g.add(l);
  // yatak: örgü battaniye
  box(g, 1.7, .42, 1.9, painted(woodTex({ base: '#7c4a30' })), 1.35, .21, -.55); box(g, 1.62, .16, 1.84, painted(blanketTex()), 1.35, .5, -.5); box(g, .7, .18, .4, flat('#f1e8dc'), 1.1, .65, -1.2);
  // komodin + dantel
  const wd = painted(woodTex({ base: '#bd8a62' })); box(g, 1.0, .72, .5, wd, -.12, .36, -1.18); box(g, 1.06, .05, .56, wd, -.12, .745, -1.17); box(g, .86, .2, .02, flat('#cf9d74'), -.12, .52, -.92); ball(g, .028, flat('#d9b25a'), -.12, .52, -.9);
  const dan = new THREE.Mesh(new THREE.CylinderGeometry(.36, .36, .008, 28), flat('#f4eee2')); dan.scale.z = .6; dan.position.set(-.1, .776, -1.12); g.add(dan);
  // fotoğraf
  const fr = new THREE.Group(); fr.position.set(-.36, .78, -1.22); fr.rotation.set(-.1, .2, 0); g.add(fr); box(fr, .42, .52, .03, flat('#e8c273'), 0, .26, 0); dyn.photo = new THREE.Mesh(new THREE.PlaneGeometry(.35, .45), basic(photoTex(cast.anne), .8)); dyn.photo.position.set(0, .26, .018); dyn.photo.userData.noShadow = true; fr.add(dyn.photo);
  dyn.ph = phone(g, .02, .78, -1.02); dyn.ph.rotation.y = -.1;
  dyn.gozluk = new THREE.Group(); dyn.gozluk.position.set(.27, .79, -1.0); g.add(dyn.gozluk); for (const s of [-1, 1]) { const r = new THREE.Mesh(new THREE.TorusGeometry(.045, .008, 8, 20), flat('#7a3340')); r.position.set(s * .055, .035, 0); r.rotation.x = -.5; dyn.gozluk.add(r); }
  dyn.dom = new THREE.Group(); dyn.dom.position.set(.27, .84, -.99); g.add(dyn.dom); ball(dyn.dom, .07, flat('#d8382c'), 0, 0, 0).scale.y = .85; for (let k = 0; k < 5; k++) { const q = box(dyn.dom, .055, .008, .018, flat('#4f8a3c'), Math.cos(k * 1.257) * .025, .06, Math.sin(k * 1.257) * .025, -k * 1.257); q.rotation.z = .2; }
  // kapı (solda, koridora açılır)
  box(g, .95, 2.2, .06, flat('#241d36'), -1.42, 1.1, -1.54); for (const s of [-1, 1]) box(g, .09, 2.28, .12, flat('#efe6d6'), -1.42 + s * .5, 1.14, -1.5); box(g, 1.1, .09, .12, flat('#efe6d6'), -1.42, 2.26, -1.5);
  shadows(g);
  dyn.glow = pt('#7db4ff', 2.4, 200.05, 1.12, -.7, 3);
  const n = [-.5, -.55, -.5], d = [-.45, -.6, -.62]; dyn.oSun = V(...d).normalize();
  sets.oda = { g, night: rig(scene, ['#6272c0', '#3a3058', .95], sun('#8fa6f0', .85, n, [200, .8, -1]), [dyn.glow]), day: rig(scene, ['#fff0dc', '#b09a90', 1.7], sun('#ffdca4', 2.3, d, [200, .8, -1])) };
}
// ---------- BAHÇE
function buildBahce(scene) {
  const g = new THREE.Group(); g.position.x = 300; scene.add(g);
  const [c, q] = cnv(512, 512); q.fillStyle = '#b7cf8c'; q.fillRect(0, 0, 512, 512); dab(q, 512, 512, '#b7cf8c', 700, 20, .3, 9, .3); const fl = new THREE.Mesh(new THREE.PlaneGeometry(40, 40), painted(tx(c, [9, 9]))); fl.rotation.x = -Math.PI / 2; g.add(fl);
  // ev
  const [c2, q2] = cnv(512, 512); q2.fillStyle = '#fbf3e0'; q2.fillRect(0, 0, 512, 512); dab(q2, 512, 512, '#fbf3e0', 300, 40, .1, 12); box(g, 5.2, 3.0, .3, painted(tx(c2)), .2, 1.5, -3.1);
  const roof = box(g, 5.8, .22, 1.4, flat('#c25a3c'), .2, 3.08, -2.8); roof.rotation.x = .3;
  dyn.bw = win(g, .15, 1.75, -2.92, 1.0, 1.05); const ic = new THREE.Mesh(new THREE.PlaneGeometry(1, 1.05), new THREE.MeshBasicMaterial({ color: '#8fa0b8' })); ic.position.set(.15, 1.75, -2.915); ic.userData.noShadow = true; g.add(ic);
  for (const s of [-1, 1]) box(g, .34, 1.15, .06, flat('#94bccb'), .15 + s * .72, 1.75, -2.9); box(g, 1.1, .16, .24, flat('#a5613c'), .15, 1.1, -2.8); for (let k = 0; k < 6; k++) ball(g, .09, flat(k % 2 ? '#e0566a' : '#6d9a4c'), -.25 + k * .16, 1.24 + (k % 2) * .05, -2.76);
  // domates sıraları
  const soil = flat('#b98a66'), leaf = flat('#7fb562'), leaf2 = flat('#9bc877'), red = flat('#f0523e'), stick = flat('#b98a5c'); const R = rng(77);
  for (const [z, xs] of [[-1.75, [-1.5, -.75, 0, .75, 1.5]], [.42, [-.98, .98]]]) { box(g, z < 0 ? 4.2 : .62, .12, .5, soil, z < 0 ? 0 : -.98, .06, z); if (z > 0) box(g, .62, .12, .5, soil, .98, .06, z);
    for (const x of xs) { const H = z < 0 ? 1.15 : .8; box(g, .035, H + .15, .035, stick, x, H / 2 + .1, z); for (let k = 0; k < 9; k++) { const y = .2 + k / 9 * H, a = k * 2.4; const b = ball(g, .13 + R() * .05, k % 2 ? leaf : leaf2, x + Math.cos(a) * .12, y, z + Math.sin(a) * .1); b.scale.y = .7; }
      for (let k = 0; k < 6; k++) ball(g, .062, red, x + (R() - .5) * .34, .26 + k / 6 * H * .85, z + .15 + R() * .05); } }
  const [c3, s3] = cnv(2048, 1024); const gr = s3.createLinearGradient(0, 0, 0, 680); gr.addColorStop(0, D('#6fb0e2')); gr.addColorStop(1, D('#e6ecdf')); s3.fillStyle = gr; s3.fillRect(0, 0, 2048, 1024); const R2 = rng(3); for (let i = 0; i < 14; i++) { s3.fillStyle = D('#ffffff', .6); s3.beginPath(); s3.ellipse(R2() * 2048, 150 + R2() * 300, 90 + R2() * 130, 24 + R2() * 16, 0, 0, 6.29); s3.fill(); }
  for (const [y0, a, col] of [[660, 60, '#9db6b8'], [720, 40, '#a3b878'], [790, 20, '#8fae62']]) { s3.fillStyle = D(col); s3.beginPath(); s3.moveTo(0, 1024); for (let x = 0; x <= 2048; x += 32) s3.lineTo(x, y0 - Math.sin(x * .0061 + y0) * a); s3.lineTo(2048, 1024); s3.fill(); }
  const far = new THREE.Mesh(new THREE.CylinderGeometry(40, 40, 34, 40, 1, true), vistaMat(tx(c3), { yaw: Math.PI, az: Math.PI * 2, el: [-14 * Math.PI / 180, 34 * Math.PI / 180], gain: .95 })); far.material.side = THREE.BackSide; far.position.y = 5; far.userData.noShadow = true; g.add(far);
  shadows(g); roof.castShadow = false; far.castShadow = far.receiveShadow = false;
  const d = [.42, -.68, -.6]; dyn.bSun = V(...d).normalize(); sets.bahce = { g, day: rig(scene, ['#cfe4f6', '#9aa070', 1.7], sun('#ffe2b0', 2.3, d, [300, 1, -1], 7)) };
}

// ---------- KAMERA
function cameraPath() {
  const O = 200, B = 300, W = { dur: .32, move: 'whip' };
  return new CamPath([
    { t: 0, pos: [O + .02, 1.1, -.2], look: [O + .01, 1.0, -1.05], fov: 44, creep: .1, drift: .02 },
    { t: P(1, .62), dur: 1.0, pos: [O - .17, 1.14, .75], look: [O - .17, .98, -1.15], fov: 44, creep: .14, drift: .03 },
    { t: PS(2) + .1, ...W, pos: [.05, 1.5, 2.55], look: [0, 1.14, -.6], fov: 46, creep: .1 },
    { t: P(2, .8), dur: .8, pos: [.12, 1.42, 1.85], look: [.1, 1.12, -.6], fov: 45, creep: .1 },
    { t: PS(3) + .3, dur: .7, pos: [.0, 1.5, 2.9], look: [0, 1.2, -.7], fov: 48, creep: .1 },
    { t: PS(4) + .3, dur: .7, pos: [.04, 1.45, 2.65], look: [.04, 1.1, -.6], fov: 46, creep: .12 },
    { t: PS(5) + .1, ...W, pos: [O - .5, 1.35, 2.3], look: [O - .52, 1.14, -1.1], fov: 48, creep: .12 },
    { t: P(5, .72), dur: .7, pos: [O + .04, 1.06, -.38], look: [O + .02, .985, -1.03], fov: 42, creep: .1, drift: .02 },
    { t: P(6, .28), ...W, pos: [.35, 1.6, 3.1], look: [0, 1.25, -.7], fov: 46, creep: .12 },
    { t: PS(7) + .1, dur: 1.0, pos: [.12, 1.42, 1.55], look: [0, 1.26, -.8], fov: 46, creep: .1 },
    { t: P(7, .68), dur: .8, pos: [.18, 1.28, 1.1], look: [.02, 1.06, -.6], fov: 50, creep: .1 },
    { t: PS(8) + .1, dur: .7, pos: [0, 1.5, 2.9], look: [0, 1.2, -.7], fov: 48, creep: .1 },
    { t: PS(9) + .3, dur: .9, pos: [-.42, 1.42, 1.1], look: [-.47, 1.32, -.8], fov: 46, creep: .08 },
    { t: PS(10) + .1, dur: .7, pos: [.4, 1.42, 1.6], look: [.38, 1.24, -.8], fov: 46, creep: .1 },
    { t: PS(11) + .1, ...W, pos: [B + .02, 1.4, 3.35], look: [B, 1.12, -.6], fov: 46, creep: .1 },
    { t: P(11, .6), dur: .8, pos: [B - .06, 1.42, 2.9], look: [B - .08, 1.25, -.7], fov: 46, creep: .12 },
    { t: PS(12) - .05, ...W, pos: [O - .16, 1.12, .3], look: [O - .13, .98, -1.1], fov: 42, creep: .05, drift: .02 },
    { t: DUR, dur: Math.max(1, DUR - PS(12) - .3), pos: [O - .06, 1.22, 1.35], look: [O - .08, 1.0, -1.15], fov: 44, creep: .05 },
  ], { fps: FPS, drift: .025 });
}

export async function setup(ctx) {
  C = ctx; for (const w of ctx.words) { const p = PT[w.part] ||= { s: w.start, e: w.end }; p.s = Math.min(p.s, w.start); p.e = Math.max(p.e, w.end); }
  DUR = Math.ceil((ctx.words[ctx.words.length - 1].end + 2.6) * FPS) / FPS;
  const { scene } = ctx; scene.background = new THREE.Color('#2a2844');
  dyn.day = skyTex(false); dyn.night = skyTex(true); dyn.scr = { off: phoneTex('', false), baba: phoneTex('Evimin Direği', true), ogul: phoneTex('Oğlum', true) };
  for (const n of Object.keys(LOOK)) cast[n] = new Toon(LOOK[n], scene);
  buildMutfak(scene); buildOda(scene); buildBahce(scene); dyn.cam = cameraPath();
  const cue = (t, type, x = {}) => CUES.push({ t: +t.toFixed(3), type, ...x });
  cue(.05, 'ring'); cue(P(1, .7), 'ring'); cue(P(2, .35), 'card'); cue(P(2, .48), 'card'); cue(P(2, .6), 'card'); cue(P(4, .8), 'drawer'); cue(P(5, .3), 'ring'); cue(P(5, .8), 'ring'); cue(PE(9) + .1, 'silence'); cue(P(11, .42), 'ring', { far: 1 }); cue(PS(12), 'ring'); cue(PE(12) + .5, 'ring');
}
const ringing = t => t < PS(2) || (t > P(5, .2) && t < P(6, .3)) || t > PS(12) - .3;

export function frame(t, ctx) {
  const { cam, env } = ctx, st = dyn.cam.apply(cam, t), x = cam.position.x, here = x > 250 ? 'bahce' : x > 100 ? 'oda' : 'mutfak';
  const night = here === 'oda' ? t < PS(12) - 1 : here === 'mutfak' ? t > PS(5) && t < PS(8) - .1 : false;
  for (const [n, s] of Object.entries(sets)) { s.g.visible = n === here; if (s.day) s.day.visible = n === here && !night; if (s.night) s.night.visible = n === here && night; }
  for (const c of Object.values(cast)) c.hide();
  const talk = (a, b) => t >= a && t <= b ? flap(env, t) : 0, bl = (s, ...w) => blinkAt(t, s, w);
  const { baba, ogul } = cast, br = Math.sin(t * 1.7) * 2;
  const DAY = { shade: '#d9d2e6', rim: { color: '#ffd79a', a: .25 } }, tint = night ? (here === 'oda' ? [.5, .55, .8] : [.86, .74, .72]) : [.93, .93, .93];

  if (here === 'oda') {
    setSky(dyn.ow, night); const on = ringing(t), pulse = on ? .5 + .5 * Math.sin(t * 9) : 0, buzz = on && (t * 1.1 % 1) < .6 ? 1 : 0;
    dyn.ph.userData.s.material.map = on ? (night ? dyn.scr.baba : dyn.scr.ogul) : dyn.scr.off; dyn.ph.userData.s.material.color.setScalar(on ? (night ? 1.02 : .85) + pulse * .12 : 1);
    dyn.ph.rotation.z = buzz * Math.sin(t * 70) * .018; dyn.ph.position.x = .02 + buzz * Math.sin(t * 83) * .003;
    dyn.glow.intensity = on ? 1.8 + pulse * 1.4 : 0; dyn.photo.material.color.set(night ? '#b4b8e0' : '#f0ebe6'); dyn.dom.visible = !night; dyn.gozluk.visible = night;
    if (night && t > PS(5) - .2) { ogul.show(); ogul.place(199.05, 0, -.95, cam, tint); ogul.draw({ expr: t > P(5, .3) ? 'surprised' : 'sad', look: .75, lookY: .3, blink: bl(2, P(5, .3)), armL: [14, 10], armR: [14 + br, 22], bob: br, lit: 1, shade: '#a9a6d8', rim: { color: '#8fbcff', a: .6 } }); }
  } else if (here === 'mutfak') {
    setSky(dyn.mw, night); dyn.bulb.visible = night; for (const q of dyn.tea) q.visible = t > PS(5);
    dyn.cards.forEach((m, i) => { const a = P(2, .33 + i * .12), k = ramp(t, a, a + .35); m.visible = t < PS(3) && t > PS(2) - .4; m.rotation.x = -k * 1.5; m.position.y = .955 - k * .1; m.rotation.y = 0; });
    const dr = ramp(t, P(4, .5), P(4, .68)) * (1 - ramp(t, P(4, .88), PE(4) + .1)); dyn.drawer.position.z = .07 + dr * .24;
    const lt = night ? { shade: '#b98f86', rim: { color: '#ffb35c', a: .4 } } : DAY;
    if (night) {
      const two = t > P(7, .66); baba.show(); baba.place(0, 0, -.98, cam, tint);
      baba.draw({ expr: two ? 'sad' : t > P(7, .02) && t < P(7, .36) ? 'tender' : 'sad', look: two ? .3 : -.2, lookY: two ? .9 : .25, mouth: talk(PS(7), PE(7)), blink: bl(4, P(7, .36), P(7, .66)), armR: [72, 125], propR: 'telefon', armL: [20, -10], tilt: 5, bob: br, lit: 1, ...lt });
    } else {
      const p2 = t < PS(3), p4 = t >= PS(4) && t < PS(5), p9 = t >= PS(8), p10 = t >= PS(10) - .2;
      baba.show(); baba.place(p2 ? 0 : -.4, 0, -.98, cam, tint);
      const bill = p4 && t > P(4, .42) && t < P(4, .82);
      baba.draw({ expr: p10 ? 'tender' : t > P(9, .3) && p9 ? 'sad' : p4 ? 'neutral' : p9 ? 'neutral' : 'sad', look: p2 ? .1 : p4 && bill ? .3 : p9 && t > PS(9) ? .15 : .55, lookY: p2 || bill ? .7 : p9 && t > P(9, .35) ? -.4 : 0, lid: .1, mouth: talk(PS(4), P(4, .28)) + talk(P(8, .62), P(8, .85)) + talk(PS(9), PE(9)), blink: bl(1, PS(3), PS(4), P(9, .3), PE(9) + .3),
        armR: bill ? [66, 20] : p9 ? [30, 40] : [22, 14], propR: bill ? 'fatura' : undefined, armL: [18, 12], bob: br, lit: -1, ...lt });
      baba.castFrom(dyn.mSun, true);
      if (!p2) { ogul.show(); ogul.place(.42, 0, -.95, cam, tint); const has = t < P(4, .42) || p10;
        ogul.draw({ expr: p10 ? 'tender' : p9 ? (t > PS(9) ? 'sad' : 'neutral') : p4 && t > P(4, .5) ? 'sad' : 'neutral', look: p10 ? -.1 : -.6, lookY: p10 ? .7 : 0, mouth: talk(P(3, .36), PE(3)) + talk(P(8, .28), P(8, .58)), blink: bl(3, PS(4), PS(9), PS(10)), armL: has ? [52, 62] : [16, 12], propL: has ? 'fatura' : undefined, armR: p10 ? [40, 90] : [16, 12], propR: p10 ? 'telefon' : undefined, bob: -br, lit: -1, ...lt });
        ogul.castFrom(dyn.mSun, true); }
    }
  } else {
    dyn.bw.visible = false; const hear = t > P(11, .5), smile = t > P(11, .8);
    ogul.show(); ogul.place(300.42, 0, -.55, cam, tint); ogul.draw({ expr: 'tender', mouth: talk(PS(11), P(11, .62)), look: smile ? -.55 : -.1, blink: bl(3, P(11, .5)), armR: [72, 125], propR: 'telefon', armL: [16, 12], bob: -br, lit: -1, ...DAY }); ogul.castFrom(dyn.bSun, true);
    baba.show(); baba.place(299.55, 0, -.6, cam, tint); baba.draw({ expr: smile ? 'tender' : hear ? 'surprised' : 'neutral', look: hear ? .5 : -.2, lookY: hear ? -.6 : .8, blink: bl(1, P(11, .5), P(11, .8)), armL: [30, 20], armR: hear ? [18, 12] : [42, 34], bob: hear ? 0 : 6 + br, lit: -1, ...DAY }); baba.castFrom(dyn.bSun, true);
  }
  const f = here === 'oda' ? V(200, 1, -1.05) : here === 'mutfak' ? V(0, 1.2, -.7) : V(300, 1.2, -.6);
  const look = { focus: cam.position.distanceTo(f), coc: 3.5, range: here === 'oda' ? 1.6 : 3.2, sat: night ? .98 : .96, lift: night ? [.05, .05, .1] : [.05, .05, .06], bloom: night ? .5 : .16, vignette: night ? .24 : .12, tint: [.97, .97, .98] };
  C.scene.fog = here === 'bahce' ? new THREE.FogExp2('#cfdfe8', .01) : null;
  look.captions = false; look.blur = st.moving > .15 ? 16 : 0; return look;
}
