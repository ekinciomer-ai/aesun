// Toprak Uğruna — tam film (yumurta kafa stili, 16:9, açık tema, haber bülteni / magazin kurgusu).
// Zamanlama satıra bağlı: voice/words.json içindeki her kelimenin part = 'L###' (plan.json satırı).
// plan.json: [{i, sahne, kar, metin}]  → sahne blokları, oyuncu kadrosu, otomatik kamera ve ekran katmanı buradan kurulur.
import * as THREE from 'three';
import { painted, flat, rng, woodTex, D } from '/engine/src/paint.js';
import { Toon, flap, blinkAt } from '/engine/src/toon.js';
import { CamPath, smoother } from '/engine/src/camera.js';
import { Smoke, beam } from '/engine/src/fx.js';
import { vistaMat } from '/engine/src/vista.js';

export const NAME = 'toprak-film';
export const FPS = 24;
export let DUR = 60;
export const CUES = [];
const SUB = [];

// ---------------------------------------------------------------- KADRO
const K = (o) => ({ headW: 258, headH: 244, collar: true, bodyW: 196, height: 1.72, ...o });
export const LOOK = {
  BABA:   K({ hat: 'kulah', hatColor: '#34302c', mustache: '#e4e0d8', cloth: '#3c3e46', clothDark: '#24262c', buttons: '#8a8c90', bodyW: 214 }),
  MURAT:  K({ mustache: '#2a1e16', cloth: '#3e6488', clothDark: '#27425e', buttons: '#22303e', height: 1.76 }),
  YUSUF:  K({ mustache: '#1a1410', cloth: '#6a2a24', clothDark: '#3e1612', bodyW: 194 }),
  ANNE:   K({ hat: 'yazma', hatColor: '#ece6d6', hatDots: '#8a4a5a', cloth: '#6e4a7a', clothDark: '#4a2e54', body: 'robe', height: 1.58, bodyW: 200, blush: '#e6a0a0' }),
  ELIF:   K({ hat: 'yazma', hatColor: '#d86a7a', cloth: '#3e8a78', clothDark: '#265a4c', body: 'robe', height: 1.6, bodyW: 190, blush: '#e6a0a0' }),
  COCUK:  K({ cloth: '#d0883a', clothDark: '#9a5a22', height: 1.1, bodyW: 176, blush: '#e69a9a' }),
  RUSTEM: K({ hat: 'kulah', hatColor: '#6a5440', mustache: '#cfcac0', cloth: '#7a6448', pattern: 'stripes', height: 1.66 }),
  HAKIM:  K({ mustache: '#5a5a5a', cloth: '#1e1e24', clothDark: '#111116', trim: '#b8202a', buttons: '#b8202a', bodyW: 210 }),
  SAVCI:  K({ cloth: '#1e1e24', clothDark: '#111116', trim: '#8a1a24', buttons: '#8a1a24' }),
  AVUKAT: K({ mustache: '#3a2a20', cloth: '#1e1e24', clothDark: '#111116', trim: '#2a3a8a', buttons: '#2a3a8a' }),
  CEVDET: K({ hat: 'kulah', hatColor: '#4a3c30', mustache: '#3a3a3a', cloth: '#5c4a38', clothDark: '#3a2e22', bodyW: 212, height: 1.75 }),
  TEKIN:  K({ mustache: '#14100c', cloth: '#2e2e34', clothDark: '#1a1a1e', bodyW: 200 }),
  BEKIR:  K({ hat: 'kulah', hatColor: '#5a6a4a', mustache: '#bdb8ae', cloth: '#64704e', clothDark: '#444e34', height: 1.68 }),
  SELIM:  K({ cloth: '#e8e4dc', clothDark: '#b8b2a6', buttons: '#7a7468', height: 1.74 }),
  NURAN:  K({ hat: 'yazma', hatColor: '#3a3a4a', cloth: '#4a4a6a', clothDark: '#2e2e44', body: 'robe', height: 1.6, bodyW: 200 }),
  NESRIN: K({ hat: 'yazma', hatColor: '#f2d27a', cloth: '#c86a5a', clothDark: '#8a4038', body: 'robe', height: 1.58, bodyW: 184, blush: '#eaa0a0' }),
  ARACI:  K({ hat: 'sarik', beard: '#ecebe6', beardLen: .7, cloth: '#8a7a5a', clothDark: '#5c5038', body: 'robe', height: 1.66 }),
  GULSUM: K({ hat: 'yazma', hatColor: '#f0c050', cloth: '#9a6a3a', clothDark: '#6a4422', body: 'robe', height: 1.56 }),
  BERBER: K({ mustache: '#2a2018', cloth: '#f4f4f2', clothDark: '#c8c8c4', apron: true, height: 1.68 }),
  RESIT:  K({ hat: 'kulah', hatColor: '#3e3e3e', mustache: '#d4d0c8', cloth: '#505860', height: 1.64 }),
  KADRI:  K({ hat: 'kulah', hatColor: '#5a4a3a', beard: '#c8c4bc', beardLen: .5, cloth: '#6a5a48', height: 1.66 }),
  MURAT_C: K({ cloth: '#3e6488', clothDark: '#27425e', height: 1.18, bodyW: 176, blush: '#e69a9a' }),
  YUSUF_C: K({ cloth: '#b84a3a', clothDark: '#7a2a20', height: 1.06, bodyW: 170, blush: '#e69a9a' }),
  KOMSU:  K({ hat: 'kulah', hatColor: '#6d503a', mustache: '#4a3628', cloth: '#5c6e4a', pattern: 'stripes', height: 1.66 }),
};
const AD = { BABA: ['DURMUŞ AĞA', 'Baba'], MURAT: ['OSMAN', 'Büyük oğul'], YUSUF: ['MAHMUT', 'Küçük oğul'], ANNE: ['EMİNE', 'Anne'], ELIF: ['ZEYNEP', 'Mahmut\'un eşi'],
  COCUK: ['KÜÇÜK ALİ', 'Mahmut\'un oğlu'], RUSTEM: ['ŞEVKET AMCA', 'Köylü'], HAKIM: ['HÂKİM', 'Ağır Ceza Mahkemesi'], SAVCI: ['SAVCI', 'Cumhuriyet Savcısı'], AVUKAT: ['AVUKAT', 'Sanık müdafii'],
  CEVDET: ['ABDULKERİM', 'Amca'], TEKIN: ['FEHİM', 'Abdulkerim\'in yanındaki'], BEKIR: ['HALİS', 'Cemil\'in babası'], SELIM: ['CEMİL', 'Yeğen'], NURAN: ['GÜLBAHAR', 'Cemil\'in annesi'],
  NESRIN: ['NESRİN', 'Cemil\'in nişanlısı'], ARACI: ['KÖY BÜYÜĞÜ', 'Arabulucu'], GULSUM: ['HATUN', 'Tanık'], BERBER: ['BERBER', 'Tanık'] };

// sahne → set, sabit kadro (konuşmasa da görünenler), ışık
const SAHNE = {
  fragman: { set: 'montaj' }, baslik: { set: 'koy', cast: [] }, koy: { set: 'koy', cast: [] },
  cocukluk: { set: 'dere', cast: ['MURAT_C', 'YUSUF_C'] }, ev_baba: { set: 'evbaba', cast: ['BABA', 'ANNE'] }, sehir: { set: 'sokak', cast: ['YUSUF', 'ELIF'] },
  tarla: { set: 'tarla', cast: ['BABA', 'MURAT'] }, dugun: { set: 'meydan', cast: ['BABA', 'YUSUF', 'ELIF', 'RUSTEM', 'KOMSU'] }, ev: { set: 'ev', cast: ['YUSUF', 'ELIF'] },
  sandik: { set: 'evbaba', cast: ['YUSUF'], prop: 'sandik' }, kahve: { set: 'kahve', cast: ['YUSUF', 'RUSTEM', 'KOMSU'] }, bayram_hazirlik: { set: 'avlu', cast: ['ANNE', 'MURAT', 'BABA'] },
  gece: { set: 'ev', cast: ['YUSUF', 'ELIF'], gece: true }, ahir: { set: 'ahir', cast: ['YUSUF'] }, bahce: { set: 'avlu', cast: ['BABA', 'MURAT', 'ANNE'] },
  siyah: { set: 'siyah', cast: [] }, kovalama: { set: 'avlu', cast: ['YUSUF', 'MURAT', 'ANNE', 'RUSTEM', 'KOMSU'] }, sonrasi: { set: 'evbaba', cast: ['ANNE', 'MURAT'], prop: 'kagit' },
  p2_baslik: { set: 'ova', cast: [] }, cenaze: { set: 'cami', cast: ['ARACI', 'BEKIR', 'CEVDET', 'KOMSU'] }, arazi: { set: 'ova', cast: ['CEVDET', 'BEKIR'] },
  ev2: { set: 'ev2', cast: ['NURAN', 'SELIM'] }, kepce: { set: 'kepce', cast: ['CEVDET', 'TEKIN'], gece: true }, kahve2: { set: 'meydan', cast: ['TEKIN', 'GULSUM', 'RESIT', 'KADRI'] },
  baris: { set: 'baris', cast: ['ARACI', 'BEKIR', 'CEVDET', 'SELIM'] }, gece2: { set: 'ev2', cast: ['CEVDET', 'TEKIN'], gece: true }, sokak: { set: 'sokak', cast: ['SELIM'] },
  berber: { set: 'berber', cast: ['SELIM', 'BERBER'] }, mahkeme: { set: 'mahkeme', cast: ['HAKIM', 'SAVCI', 'AVUKAT'] }, flash: { set: 'flash' }, karar: { set: 'mahkeme', cast: ['HAKIM'] },
  final: { set: 'koy', cast: [] }, soru: { set: 'mahkeme', cast: [] }, kapanis: { set: 'koy', cast: [] },
};
const SETX = { avlu: 0, ahir: 100, evbaba: 200, ev: 260, ev2: 320, koy: 400, dere: 460, tarla: 520, ova: 580, meydan: 640, kahve: 700, cami: 760, sokak: 820, berber: 880, mahkeme: 940, kepce: 1000, baris: 1060, siyah: 1120 };

const S = smoother, clamp = (x, a, b) => Math.max(a, Math.min(b, x));
const ramp = (t, a, b) => S(clamp((t - a) / Math.max(1e-4, b - a), 0, 1));
const V = (...a) => new THREE.Vector3(...a);
let C, PLAN = [], LINES = [], BLOCKS = [], cast = {}, sets = {}, dyn = {}, fx = {};

// ---------------------------------------------------------------- dokular
function cnv(w, h) { const c = document.createElement('canvas'); c.width = w; c.height = h; return [c, c.getContext('2d')]; }
function tx(c, rep = [1, 1]) { const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...rep); return t; }
const sh = (hex, k) => { const c = new THREE.Color(hex); c.multiplyScalar(k); return '#' + c.getHexString(); };
function dab(g, w, h, base, n, r, amt, seed, a0 = .18) { const R = rng(seed); for (let i = 0; i < n; i++) { g.fillStyle = sh(base, 1 + (R() - .5) * amt); g.globalAlpha = a0 + R() * .2; g.beginPath(); g.ellipse(R() * w, R() * h, r * (.4 + R()), r * (.25 + R() * .4), R() * 3.14, 0, 6.29); g.fill(); } g.globalAlpha = 1; }
const TX = {};
function stoneTex(base, seed, rep = [2, 2]) {
  const k = base + seed + rep; if (TX[k]) return TX[k];
  const [c, g] = cnv(512, 512); g.fillStyle = base; g.fillRect(0, 0, 512, 512); dab(g, 512, 512, base, 480, 24, .16, seed, .18);
  const R = rng(seed + 1); g.strokeStyle = sh(base, .72); g.lineWidth = 3;
  for (let y = 0; y < 512; y += 64) { const off = (y / 64) % 2 ? 48 : 0; g.beginPath(); g.moveTo(0, y); g.lineTo(512, y); g.stroke();
    for (let x = off; x < 512; x += 96) { g.beginPath(); g.moveTo(x + (R() - .5) * 6, y); g.lineTo(x + (R() - .5) * 6, y + 64); g.stroke(); } }
  return TX[k] = tx(c, rep);
}
function plainTex(base, seed, rep = [4, 4], r = 26) { const k = 'p' + base + seed + rep; if (TX[k]) return TX[k]; const [c, g] = cnv(512, 512); g.fillStyle = base; g.fillRect(0, 0, 512, 512); dab(g, 512, 512, base, 520, r, .16, seed, .22); return TX[k] = tx(c, rep); }
function hayTex(rep = [6, 6]) { const [c, g] = cnv(512, 512); g.fillStyle = '#c8a462'; g.fillRect(0, 0, 512, 512); const R = rng(9);
  for (let i = 0; i < 900; i++) { g.strokeStyle = sh('#d8b46a', .7 + R() * .5); g.globalAlpha = .5; g.lineWidth = 2; const x = R() * 512, y = R() * 512, a = R() * 3.14; g.beginPath(); g.moveTo(x, y); g.lineTo(x + Math.cos(a) * 26, y + Math.sin(a) * 26); g.stroke(); } g.globalAlpha = 1; return tx(c, rep); }
function kilimTex() { const [c, g] = cnv(512, 256); g.fillStyle = '#a8343a'; g.fillRect(0, 0, 512, 256);
  for (let i = 0; i < 6; i++) { g.fillStyle = ['#e8c060', '#2a4a7a', '#f0e8d8'][i % 3]; for (let x = 20; x < 512; x += 80) { g.beginPath(); g.moveTo(x + 40, 40 + i * 30); g.lineTo(x + 60, 55 + i * 30); g.lineTo(x + 40, 70 + i * 30); g.lineTo(x + 20, 55 + i * 30); g.fill(); } }
  g.strokeStyle = '#f0e8d8'; g.lineWidth = 10; g.strokeRect(8, 8, 496, 240); return tx(c); }
function skyTex(kind = 'gun', seed = 17) {
  const w = 2048, h = 1024, [c, g] = cnv(w, h); const sky = g.createLinearGradient(0, 0, 0, h * .7);
  const P = kind === 'gece' ? ['#1c2a4a', '#3a4a6a', '#5a5a70'] : ['#5c94d0', '#99c5e8', '#d6e8f4'];
  sky.addColorStop(0, D(P[0])); sky.addColorStop(.55, D(P[1])); sky.addColorStop(1, D(P[2])); g.fillStyle = sky; g.fillRect(0, 0, w, h);
  const R = rng(seed);
  if (kind === 'gece') { for (let i = 0; i < 260; i++) { g.fillStyle = 'rgba(255,255,240,.8)'; g.fillRect(R() * w, R() * h * .5, 2, 2); } g.fillStyle = '#f4f0d8'; g.beginPath(); g.arc(w * .7, h * .18, 40, 0, 6.29); g.fill(); }
  else for (let i = 0; i < 10; i++) { g.fillStyle = D('#f2f8fc', .6); g.beginPath(); g.ellipse(R() * w, h * (.12 + R() * .25), 90 + R() * 160, 18 + R() * 16, 0, 0, 6.29); g.fill(); }
  const hills = kind === 'ova' ? [[h * .72, 18, '#9aaa8a'], [h * .76, 12, '#b4b88a']] : [[h * .64, 60, kind === 'gece' ? '#2a3448' : '#7e9ab4'], [h * .70, 44, kind === 'gece' ? '#30402e' : '#8aa47c'], [h * .77, 26, kind === 'gece' ? '#3a3a2a' : '#b4a678']];
  for (const [y0, amp, col] of hills) { g.fillStyle = D(col); g.beginPath(); g.moveTo(0, h); g.lineTo(0, y0); for (let x = 0; x <= w; x += 64) g.lineTo(x, y0 - Math.abs(Math.sin(x * .0035 + y0)) * amp - Math.cos(x * .008) * amp * .3); g.lineTo(w, h); g.closePath(); g.fill(); }
  return tx(c);
}
function bayrakTex() { const [c, g] = cnv(780, 480); g.fillStyle = '#e30a17'; g.fillRect(0, 0, 780, 480);
  const G = 480, cx = .5 * G; g.fillStyle = '#fff'; g.beginPath(); g.arc(cx, 240, .25 * G, 0, 6.29); g.fill(); g.fillStyle = '#e30a17'; g.beginPath(); g.arc(cx + .0625 * G, 240, .2 * G, 0, 6.29); g.fill();
  const sx = cx + .0625 * G + .2 * G + .0333 * G + .125 * G * .5, r = .125 * G; g.fillStyle = '#fff'; g.beginPath(); for (let i = 0; i < 10; i++) { const a = Math.PI + i * Math.PI / 5, rr = i % 2 ? r * .382 : r; g.lineTo(sx + Math.cos(a) * rr, 240 + Math.sin(a) * rr); } g.closePath(); g.fill(); return tx(c); }
function shadows(g) { g.traverse(o => { if (o.isMesh && !o.userData.noShadow) { o.castShadow = true; o.receiveShadow = true; } }); }
function sun(color, intensity, dir, target, ext = 9) {
  const l = new THREE.DirectionalLight(color, intensity); l.position.copy(V(...target).addScaledVector(V(...dir).normalize(), -20)); l.target.position.set(...target);
  l.castShadow = true; l.shadow.mapSize.set(1536, 1536); Object.assign(l.shadow.camera, { left: -ext, right: ext, top: ext, bottom: -ext, near: 1, far: 45 });
  l.shadow.bias = -.0006; l.shadow.normalBias = .03; l.shadow.radius = 3; return l;
}
function box(g, w, h, d, mat, x, y, z, ry = 0) { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat); m.position.set(x, y, z); m.rotation.y = ry; g.add(m); return m; }
function cyl(g, r1, r2, h, mat, x, y, z, seg = 16) { const m = new THREE.Mesh(new THREE.CylinderGeometry(r1, r2, h, seg), mat); m.position.set(x, y, z); g.add(m); return m; }
function sph(g, r, mat, x, y, z, s = [1, 1, 1]) { const m = new THREE.Mesh(new THREE.SphereGeometry(r, 16, 12), mat); m.position.set(x, y, z); m.scale.set(...s); g.add(m); return m; }
function glowMat(color) { return new THREE.MeshBasicMaterial({ color }); }
function tree(g, x, z, s = 1, col = '#6e8a4a') { box(g, .18, 1.4 * s, .18, flat('#5e4230'), x, .7 * s, z); sph(g, .9 * s, flat(col), x, 1.7 * s, z); }
function house(g, x, z, w = 2.6, h = 2.2, col = '#ece2d0', roof = '#a85434', ry = 0) {
  const grp = new THREE.Group(); grp.position.set(x, 0, z); grp.rotation.y = ry; g.add(grp);
  box(grp, w, h, 2, painted(stoneTex(col, 12, [2, 1])), 0, h / 2, 0); box(grp, w + .3, .22, 2.4, flat(roof), 0, h + .1, 0);
  box(grp, .7, 1.4, .06, painted(woodTex({ base: '#5c3a22' })), -w * .25, .7, 1.01); const wi = box(grp, .6, .5, .06, flat('#bfe0f6'), w * .22, 1.4, 1.01); wi.userData.noShadow = true; return grp;
}
function vista(g, kind, r = 45) { const far = new THREE.Mesh(new THREE.CylinderGeometry(r, r, 38, 40, 1, true), vistaMat(skyTex(kind), { yaw: Math.PI, az: Math.PI * 2, el: [-14 * Math.PI / 180, 34 * Math.PI / 180], gain: .95 })); far.material.side = THREE.BackSide; far.position.set(0, 5, 0); g.add(far); return far; }
function lights(name, g, x, { hemi = ['#e2f0fc', '#c8b89a', 2.4], sunc = '#fff3dc', si = 2.3, dir = [.38, -.72, -.58], inside = false } = {}) {
  const L = new THREE.Group(); L.add(new THREE.HemisphereLight(...hemi));
  const s = sun(sunc, si, dir, [x, 1, -1.2], inside ? 6 : 10); L.add(s); L.add(s.target);
  sets[name] = { g, L, x, sunDir: V(...dir).normalize(), hemi: L.children[0], sun: s }; C.scene.add(L); shadows(g);
}
function ground(g, tex) { const f = new THREE.Mesh(new THREE.PlaneGeometry(60, 60), painted(tex)); f.rotation.x = -Math.PI / 2; g.add(f); }
function room(g, wall, floor, { w = 9, h = 3.2, kilim = true, pencere = true } = {}) {
  ground(g, floor); box(g, w, h, .2, painted(stoneTex(wall, 41, [3, 1])), 0, h / 2, -2.6);
  box(g, .2, h, 7, painted(stoneTex(wall, 42, [2, 1])), -w / 2, h / 2, 0); box(g, .2, h, 7, painted(stoneTex(wall, 43, [2, 1])), w / 2, h / 2, 0);
  if (pencere) { box(g, 1.3, 1.0, .08, flat('#7a5236'), 2.2, 1.8, -2.48); const p = box(g, 1.1, .82, .05, glowMat('#cfe8ff'), 2.2, 1.8, -2.44); p.userData.noShadow = true; dyn.win ||= []; dyn.win.push(p); }
  if (kilim) { const k = new THREE.Mesh(new THREE.PlaneGeometry(3.2, 1.8), painted(kilimTex())); k.rotation.x = -Math.PI / 2; k.position.set(0, .012, -.9); g.add(k); }
}

// ---------------------------------------------------------------- SETLER
function build(name, fn, opt) { const x = SETX[name]; const g = new THREE.Group(); g.position.x = x; C.scene.add(g); fn(g); lights(name, g, x, opt); }
const SETS = {
  avlu: g => { ground(g, plainTex('#d2b88e', 5, [8, 8])); const st = painted(stoneTex('#ece2d0', 12, [3, 2]));
    box(g, 4.6, 3.1, .5, st, -2.9, 1.55, -3.1); box(g, 5.0, .26, 1.3, flat('#a85434'), -2.9, 3.2, -2.95); box(g, .95, 1.95, .1, painted(woodTex({ base: '#5c3a22' })), -3.4, .98, -2.82);
    const wi = box(g, .8, .7, .08, flat('#bfe0f6'), -2.0, 1.8, -2.82); wi.userData.noShadow = true;
    const pl = painted(woodTex({ base: '#9a6c44', rep: [4, 1], vertical: true })); box(g, 3.6, 2.7, 2.4, pl, 2.7, 1.35, -3.2); box(g, 4.0, .24, 2.9, flat('#7c4a2e'), 2.7, 2.82, -3.2);
    box(g, 1.0, 1.95, .04, flat('#4a3626'), 2.05, .98, -1.99); const hinge = new THREE.Group(); hinge.position.set(1.55, 0, -1.96); g.add(hinge);
    const door = box(hinge, 1.0, 1.95, .08, painted(woodTex({ base: '#5e3c24', rep: [2, 1], vertical: true })), .5, .98, 0); dyn.door = hinge;
    const cs = new THREE.Group(); cs.position.set(-.95, 0, -2.2); g.add(cs); box(cs, .85, 1.05, .34, painted(stoneTex('#bfb6a6', 33, [1, 1])), 0, .52, 0);
    box(cs, .9, .22, .5, painted(stoneTex('#aaa192', 34, [1, 1])), 0, .11, .38); const w = cyl(cs, .018, .022, .56, new THREE.MeshBasicMaterial({ color: '#bfe2ff', transparent: true, opacity: .75 }), 0, .5, .36); w.userData.noShadow = true; dyn.water = w;
    box(g, 14, .7, .35, st, 0, .35, -5.6); tree(g, -5.2, -4.6, 1.2); tree(g, 5.4, -4.9, 1.05); tree(g, .6, -6.4, 1.3);
    const koc = new THREE.Group(); koc.position.set(.75, 0, -1.55); koc.rotation.y = -.5; g.add(koc); sph(koc, .33, flat('#efe9dc'), 0, .5, 0, [1.35, .85, .85]);
    sph(koc, .15, flat('#3a3434'), .44, .64, 0, [1, 1, 1.3]); const kd = new THREE.Mesh(new THREE.TorusGeometry(.17, .03, 8, 20), flat('#c8242a')); kd.position.set(.33, .56, 0); kd.rotation.y = Math.PI / 2; koc.add(kd);
    for (const [x, z] of [[-.26, -.14], [-.26, .14], [.24, -.14], [.24, .14]]) cyl(koc, .035, .035, .3, flat('#3a3434'), x, .15, z, 6); dyn.koc = koc; vista(g, 'gun'); },
  ahir: g => { ground(g, hayTex()); const pl = painted(woodTex({ base: '#c49a6c', rep: [5, 1], vertical: true }));
    box(g, 7, 3.2, .2, pl, 0, 1.6, -2.6); box(g, .2, 3.2, 6, pl, -3.2, 1.6, 0); box(g, .2, 3.2, 6, pl, 2.6, 1.6, 0);
    for (const x of [-2.2, -.6, 1.0]) box(g, .16, 3.2, .16, flat('#6a4a30'), x, 1.6, -2.4); box(g, 7, .16, .16, flat('#6a4a30'), 0, 2.7, -2.4);
    const p = box(g, 1.1, .7, .05, glowMat('#cfe8ff'), .9, 2.0, -2.48); p.userData.noShadow = true;
    const hay = painted(hayTex([1, 1])); for (const [x, z, y] of [[-2.4, -1.9, .3], [-1.6, -2.0, .3], [-2.0, -1.95, .9], [1.9, -2.0, .3]]) box(g, .8, .6, .55, hay, x, y, z);
    const inek = new THREE.Group(); inek.position.set(-1.3, 0, -1.4); inek.rotation.y = .35; g.add(inek); box(inek, 1.25, .62, .55, flat('#5a3a2a'), 0, .78, 0); box(inek, .36, .34, .32, flat('#5a3a2a'), .78, .98, 0);
    for (const [x, z] of [[-.48, -.2], [-.48, .2], [.48, -.2], [.48, .2]]) box(inek, .12, .5, .12, flat('#3a261c'), x, .25, z); dyn.inek = inek;
    dyn.ray = beam(C.scene, [102.5, 2.3, -.2], [100.6, 0, .2], { r0: .08, r1: .65, color: '#fff2cc', strength: .45 });
    const cr = box(g, .05, 2.0, .9, glowMat('#ffe2b0'), 2.48, 1.0, -.2); cr.userData.noShadow = true; },
  evbaba: g => { room(g, '#efe4d0', plainTex('#b08a64', 21, [6, 6])); box(g, 3.2, .42, .8, flat('#7a3a40'), -1.8, .21, -2.1); box(g, 3.2, .5, .2, flat('#8a4a50'), -1.8, .55, -2.45);
    const sd = new THREE.Group(); sd.position.set(2.6, 0, -1.9); g.add(sd); box(sd, 1.0, .6, .6, painted(woodTex({ base: '#6a4428' })), 0, .3, 0); dyn.sandikKapak = box(sd, 1.02, .08, .62, painted(woodTex({ base: '#5a3a22' })), 0, .64, 0);
    box(g, 1.2, .1, .8, flat('#f4f0e6'), -1.0, .6, -.2); },
  ev: g => { room(g, '#e4dccc', plainTex('#9a8466', 22, [6, 6]), { kilim: false }); box(g, 1.4, .08, .8, painted(woodTex({ base: '#8a6440' })), .2, .78, -1.6); for (const x of [-.4, .8]) box(g, .08, .78, .08, flat('#6a4a30'), x, .39, -1.6);
    const l = cyl(g, .07, .1, .3, glowMat('#ffd890'), .5, .97, -1.6, 10); l.userData.noShadow = true; dyn.lamba = l; box(g, .9, 1.7, .5, painted(woodTex({ base: '#7a5436' })), -3.0, .85, -2.2);
    box(g, .9, .04, .05, flat('#3a3a3a'), -1.6, 1.7, -2.47); dyn.civi = box(g, .95, .08, .06, flat('#555a62'), -1.6, 1.62, -2.44); },
  ev2: g => { room(g, '#e8e2d4', plainTex('#a89070', 23, [6, 6])); box(g, 3.0, .42, .8, flat('#3a5a7a'), 1.6, .21, -2.1); box(g, 3.0, .5, .2, flat('#4a6a8a'), 1.6, .55, -2.45); box(g, .9, .6, .5, flat('#8a8a8a'), -2.8, .3, -2.1); },
  koy: g => { ground(g, plainTex('#c4b086', 31, [10, 10])); for (const [x, z, c] of [[-6, -6, '#ece2d0'], [-2.5, -8, '#e8d8c0'], [1.5, -6.5, '#f0e6d4'], [5, -8, '#e4d6bc'], [8, -6, '#ece2d0']]) house(g, x, z, 2.6, 2.2, c);
    cyl(g, .25, .3, 5, flat('#f2efe8'), 3.4, 2.5, -10); const tip = new THREE.Mesh(new THREE.ConeGeometry(.32, .9, 12), flat('#7a8aa0')); tip.position.set(3.4, 5.4, -10); g.add(tip);
    for (const [x, z] of [[-8, -3], [9, -3.5], [-3, -12], [0, -3]]) tree(g, x, z, 1.1); vista(g, 'gun'); },
  dere: g => { ground(g, plainTex('#a8b070', 32, [8, 8])); const su = new THREE.Mesh(new THREE.PlaneGeometry(40, 2.4), new THREE.MeshLambertMaterial({ color: '#6aa8d0' })); su.rotation.x = -Math.PI / 2; su.position.set(0, .02, -1.6); g.add(su); dyn.dere = su;
    for (let i = 0; i < 14; i++) { const R = rng(70 + i); sph(g, .2 + R() * .25, flat('#9a948a'), -6 + i * .9, .06, -.2 - R() * .3, [1.2, .4, 1]); } tree(g, -4, -4.5, 1.3, '#5e8a3a'); tree(g, 3.5, -5, 1.1, '#6a9a44'); vista(g, 'gun'); },
  tarla: g => { ground(g, plainTex('#d8c070', 33, [10, 10], 18)); const R = rng(5);
    for (let r = 0; r < 9; r++) { const b = box(g, 16, .45, .32, flat(r % 2 ? '#e8c860' : '#dab450'), 0, .22, -1.9 - r * .7); b.userData.noShadow = true; }
    const kanal = new THREE.Mesh(new THREE.PlaneGeometry(30, .5), new THREE.MeshLambertMaterial({ color: '#6aa0c8' })); kanal.rotation.x = -Math.PI / 2; kanal.position.set(0, .03, -.6); g.add(kanal);
    const tr = new THREE.Group(); tr.position.set(-3.2, 0, -2.6); g.add(tr); box(tr, 1.4, .7, .9, flat('#c83a2a'), 0, .75, 0); box(tr, .6, .6, .8, flat('#c83a2a'), -.3, 1.3, 0); cyl(tr, .45, .45, .3, flat('#2a2a2a'), -.5, .45, .5).rotation.x = Math.PI / 2; cyl(tr, .45, .45, .3, flat('#2a2a2a'), -.5, .45, -.5).rotation.x = Math.PI / 2;
    cyl(tr, .28, .28, .25, flat('#2a2a2a'), .55, .28, .45).rotation.x = Math.PI / 2; cyl(tr, .28, .28, .25, flat('#2a2a2a'), .55, .28, -.45).rotation.x = Math.PI / 2; tree(g, 5, -6, 1.2); vista(g, 'gun'); },
  ova: g => { ground(g, plainTex('#b8b070', 34, [10, 10], 18)); const R = rng(8);
    for (let i = 0; i < 220; i++) sph(g, .09, flat('#faf8f2'), -8 + R() * 16, .45, -2.5 - R() * 7); for (let r = 0; r < 9; r++) { const b = box(g, 18, .35, .3, flat('#6a8a44'), 0, .17, -2.5 - r * .8); b.userData.noShadow = true; }
    for (const [x, c] of [[-2.6, '#3a6ab0'], [2.6, '#c83a2a']]) { const tr = new THREE.Group(); tr.position.set(x, 0, -1.9); tr.rotation.y = x < 0 ? Math.PI / 2 : -Math.PI / 2; g.add(tr); box(tr, 1.4, .7, .9, flat(c), 0, .75, 0); box(tr, .6, .6, .8, flat(c), -.3, 1.3, 0);
      for (const z of [-.5, .5]) cyl(tr, .45, .45, .3, flat('#2a2a2a'), -.5, .45, z).rotation.x = Math.PI / 2; for (const z of [-.45, .45]) cyl(tr, .28, .28, .25, flat('#2a2a2a'), .55, .28, z).rotation.x = Math.PI / 2; }
    dyn.tas = box(g, .3, .5, .25, painted(stoneTex('#bdb6a8', 7, [1, 1])), 0, .25, -1.2); vista(g, 'ova'); },
  meydan: g => { ground(g, plainTex('#cbb08a', 35, [8, 8])); house(g, -4.5, -5, 3, 2.4); house(g, 4.5, -5.5, 3, 2.4, '#f0e8d8', '#9a4a30');
    for (let i = 0; i < 18; i++) { const b = sph(g, .07, glowMat(['#ffd860', '#ff7a6a', '#7ad0ff'][i % 3]), -5 + i * .6, 2.6 + Math.sin(i * .8) * .15, -2.8); b.userData.noShadow = true; }
    for (const x of [-3, 3]) box(g, 1.6, .08, .7, flat('#f2ece0'), x, .75, -2.0); cyl(g, .3, .3, .45, flat('#c84a3a'), 0, 1.0, -3.2).rotation.z = Math.PI / 2; vista(g, 'gun'); },
  kahve: g => { room(g, '#e0d4bc', plainTex('#8a7458', 24, [6, 6]), { kilim: false }); for (const [x, z] of [[-2, -1.2], [1.8, -1.0], [0, -2.0]]) { box(g, 1.0, .06, 1.0, flat('#2a7a5a'), x, .72, z); cyl(g, .05, .05, .72, flat('#4a4a4a'), x, .36, z, 6);
      for (let k = 0; k < 6; k++) box(g, .08, .12, .03, flat('#f4efe0'), x - .3 + k * .1, .81, z + .3); }
    box(g, 1.6, 1.0, .6, flat('#7a5436'), -3.6, .5, -2.2); cyl(g, .18, .2, .3, flat('#d0d4d8'), -3.6, 1.15, -2.2); },
  cami: g => { ground(g, plainTex('#d8d0c0', 36, [8, 8])); box(g, 10, 3.6, .5, painted(stoneTex('#f0ece2', 51, [4, 2])), 0, 1.8, -4); box(g, 2, 2.6, .2, flat('#4a6a5a'), 0, 1.3, -3.7);
    cyl(g, .3, .35, 7, flat('#f4f2ec'), 4, 3.5, -5); const tip = new THREE.Mesh(new THREE.ConeGeometry(.38, 1.1, 12), flat('#6a7a90')); tip.position.set(4, 7.5, -5); g.add(tip);
    box(g, 2.0, .9, .7, painted(stoneTex('#bdb6a8', 52, [1, 1])), 0, .45, -2.0); dyn.tabut = box(g, 1.8, .4, .55, flat('#2a6a3a'), 0, 1.1, -2.0); tree(g, -5, -3, 1.3, '#4e7a3a'); vista(g, 'gun'); },
  sokak: g => { ground(g, plainTex('#9a9a98', 37, [10, 10], 16)); box(g, 30, .02, 3, flat('#6a6a6c'), 0, .01, -.5);
    for (const [x, c, h] of [[-6, '#e8d8c0', 4.2], [-2, '#d8c8b0', 3.4], [2.2, '#f0e4d0', 3.8], [6.2, '#e0ccb4', 4.4]]) { box(g, 3.6, h, 2, painted(stoneTex(c, 60 + x, [2, 2])), x, h / 2, -4.2); for (let y = 1.2; y < h - .5; y += 1.1) { const w = box(g, .6, .55, .05, flat('#bfe0f6'), x - .9, y, -3.18); w.userData.noShadow = true; box(g, .6, .55, .05, flat('#bfe0f6'), x + .9, y, -3.18).userData.noShadow = true; } }
    const vit = box(g, 2.2, 1.6, .05, glowMat('#fff0c8'), 2.2, .95, -3.15); vit.userData.noShadow = true; box(g, 2.4, .4, .1, flat('#c8202a'), 2.2, 2.0, -3.12);
    const direk = cyl(g, .07, .07, 1.4, flat('#ffffff'), 3.5, .9, -3.0, 8); dyn.direk = direk;
    dyn.araba1 = car(g, '#e8e4dc', -1.2, -.6); dyn.araba2 = car(g, '#2a2a30', 5.5, .4); vista(g, 'gun'); },
  berber: g => { room(g, '#e8f0f0', plainTex('#d8d8d4', 25, [6, 6]), { kilim: false, pencere: false }); const ayna = box(g, 2.4, 1.2, .05, new THREE.MeshLambertMaterial({ color: '#cfe0ec' }), 0, 1.6, -2.48); ayna.userData.noShadow = true; dyn.ayna = ayna;
    cyl(g, .32, .32, .1, flat('#8a1a24'), 0, .6, -1.5); cyl(g, .08, .12, .5, flat('#aaaaaa'), 0, .3, -1.5, 10); box(g, .7, .7, .12, flat('#8a1a24'), 0, .95, -1.85);
    box(g, 3, .1, .5, flat('#f4f4f2'), 0, 1.0, -2.35); const cam = box(g, .05, 2.2, 3, glowMat('#dff0ff'), 3.4, 1.4, -.5); cam.userData.noShadow = true; },
  mahkeme: g => { room(g, '#e8dcc4', plainTex('#9a7a58', 26, [6, 6]), { kilim: false, pencere: false }); box(g, 5.5, 1.1, 1.0, painted(woodTex({ base: '#7a4e2e' })), 0, .55, -1.3);
    box(g, 6, .6, 1.2, painted(woodTex({ base: '#6a4228' })), 0, .3, -1.4); const bay = box(g, 2.6, 1.6, .05, new THREE.MeshBasicMaterial({ map: bayrakTex() }), 0, 2.4, -2.46); bay.userData.noShadow = true; for (const x of [-3.2, 3.2]) box(g, 1.6, .8, .7, painted(woodTex({ base: '#8a5a36' })), x, .4, -.6);
    for (let i = 0; i < 4; i++) box(g, .5, .5, .5, flat('#4a3a2e'), -1.2 + i * .8, .25, 1.4); },
  kepce: g => { ground(g, plainTex('#5a5444', 38, [10, 10])); const k = new THREE.Group(); k.position.set(0, 0, -2.2); g.add(k); box(k, 2.2, 1.1, 1.3, flat('#2a2622'), 0, .9, 0); box(k, 1.0, 1.0, 1.1, flat('#2a2622'), -.5, 1.9, 0);
    box(k, 1.6, .18, .25, flat('#1e1a18'), 1.6, 1.6, 0).rotation.z = -.4; box(k, .6, .5, .9, flat('#1e1a18'), 2.4, .8, 0); dyn.kepce = k; vista(g, 'gece'); },
  baris: g => { room(g, '#f0e6d4', plainTex('#a88a62', 27, [6, 6])); box(g, 4.2, .08, 1.0, flat('#f4f0e6'), 0, .62, -.9); for (const x of [-1.6, 1.6]) box(g, .08, .6, .8, flat('#7a5436'), x, .3, -.9);
    for (let k = 0; k < 10; k++) { const c = cyl(g, .035, .03, .1, new THREE.MeshLambertMaterial({ color: '#c8401e', transparent: true, opacity: .85 }), -1.8 + k * .4, .71, -.9 + (k % 2 ? .25 : -.25), 8); c.userData.noShadow = true; }
    cyl(g, .12, .14, .26, flat('#d8d8dc'), 0, .79, -.9, 12); },
  siyah: g => { ground(g, plainTex('#202024', 39, [4, 4])); },
};
function car(g, col, x, z) { const c = new THREE.Group(); c.position.set(x, 0, z); g.add(c); box(c, 2.4, .55, 1.1, flat(col), 0, .55, 0); box(c, 1.3, .45, 1.0, flat(col), -.1, 1.05, 0);
  for (const s of [-1, 1]) { const w = box(c, .05, .32, .8, flat('#9ac0dc'), s * .64 - .1, 1.05, 0); w.userData.noShadow = true; } for (const [a, b] of [[-.8, .55], [-.8, -.55], [.8, .55], [.8, -.55]]) cyl(c, .26, .26, .18, flat('#1a1a1a'), a, .26, b).rotation.x = Math.PI / 2; return c; }
const SETOPT = { ahir: { hemi: ['#fff4e6', '#c8a87e', 2.4], sunc: '#fff0d0', si: 1.6, dir: [-.7, -.6, -.2], inside: true }, evbaba: { inside: true, hemi: ['#fff6ea', '#c8b090', 2.5], si: 1.6 },
  ev: { inside: true, hemi: ['#fff6ea', '#c8b090', 2.5], si: 1.6 }, ev2: { inside: true, hemi: ['#f6f6f2', '#c0b090', 2.5], si: 1.6 }, kahve: { inside: true, hemi: ['#fff2e0', '#b8a080', 2.4], si: 1.6 },
  berber: { inside: true, hemi: ['#f4fbff', '#c8c8c0', 2.6], si: 1.4 }, mahkeme: { inside: true, hemi: ['#fff8ee', '#c8b090', 2.5], si: 1.5 }, baris: { inside: true, hemi: ['#fff6ea', '#c8b090', 2.5], si: 1.6 },
  kepce: { hemi: ['#4a5a8a', '#3a2a20', 1.1], sunc: '#ffb060', si: 1.2, dir: [.4, -.5, .6] }, siyah: { hemi: ['#303038', '#101012', .6], si: .2 } };

// ---------------------------------------------------------------- ZAMAN ÇİZELGESİ
const isTalk = k => k !== 'ANL';
const ALIAS = { MURAT_C: 'MURAT', YUSUF_C: 'YUSUF' }; const who2 = (b, k) => (b.sahne === 'cocukluk' && (k === 'MURAT' || k === 'YUSUF')) ? k + '_C' : k;
function slots(n, X) { const sp = n > 4 ? .82 : 1.05; return Array.from({ length: n }, (_, i) => X + (i - (n - 1) / 2) * sp); }
function planBlocks() {
  let cur = null;
  for (const l of LINES) {
    if (!cur || cur.sahne !== l.sahne) { cur = { sahne: l.sahne, s: l.s, e: l.e, lines: [] }; BLOCKS.push(cur); }
    cur.lines.push(l); cur.e = l.e; l.block = cur;
  }
  let dosya = 0;
  for (const [bi, b] of BLOCKS.entries()) {
    if (b.sahne === 'koy' && dosya === 0) dosya = 1; if (b.sahne === 'p2_baslik') dosya = 2; if (b.sahne === 'mahkeme' && dosya < 3) dosya = 3;
    b.dosya = dosya; b.next = BLOCKS[bi + 1];
    const def = SAHNE[b.sahne] || { set: 'koy' }; b.set = def.set; b.gece = !!def.gece; b.prop = def.prop;
    let cs = [...(def.cast || [])];
    if (b.sahne === 'cocukluk') cs = ['MURAT_C', 'YUSUF_C', 'ANNE'];
    for (const l of b.lines) if (isTalk(l.kar) && !cs.includes(l.kar) && !(b.sahne === 'cocukluk' && ['MURAT', 'YUSUF'].includes(l.kar))) cs.push(l.kar);
    if (b.sahne === 'mahkeme') { const ikinci = b.lines.some(l => /ikinci dosya|Abdulkerim/i.test(l.metin)); cs = ikinci ? ['SAVCI', 'HAKIM', 'AVUKAT', 'CEVDET', 'TEKIN', 'RESIT', 'KADRI'] : ['SAVCI', 'HAKIM', 'AVUKAT', 'YUSUF'];
      for (const l of b.lines) if (isTalk(l.kar) && !cs.includes(l.kar)) cs.push(l.kar); b.ikinci = ikinci; }
    if (b.sahne === 'karar') { const prev = BLOCKS[bi - 1]; b.ikinci = prev && prev.ikinci; cs = b.ikinci ? ['HAKIM', 'CEVDET', 'TEKIN', 'RESIT', 'KADRI', 'NURAN'] : ['HAKIM', 'YUSUF']; }
    if (b.sahne === 'kovalama') cs = ['YUSUF', 'MURAT', 'ANNE', 'RUSTEM', 'KOMSU'];
    b.cast = cs.filter((k, i) => cs.indexOf(k) === i && LOOK[k]);
    const X = SETX[b.set] ?? 400; const xs = slots(b.cast.length, X); b.pos = {};
    b.cast.forEach((k, i) => { b.pos[k] = [xs[i], b.set === 'mahkeme' ? (k === 'HAKIM' ? -2.3 : ['SAVCI', 'AVUKAT'].includes(k) ? -.9 : .9) : -1.35 - (i % 2) * .12]; });
    if (b.gece && b.pos.ELIF) b.pos.ELIF[0] += .7;
    if (b.set === 'mahkeme') { const order = b.cast.filter(k => !['HAKIM', 'SAVCI', 'AVUKAT'].includes(k)); const fx = slots(order.length, X + 1.9); order.forEach((k, i) => b.pos[k] = [fx[i], .9]);
      if (b.pos.HAKIM) b.pos.HAKIM = [X, -2.25]; if (b.pos.SAVCI) b.pos.SAVCI = [X - 3.2, -1.3]; if (b.pos.AVUKAT) b.pos.AVUKAT = [X + 3.2, -1.3]; }
  }
}
// flash satırları: anahtar kelimeye göre hangi set
function flashSet(m) {
  const R = [[/arife|lamba|tüfek ve fişek/i, 'ev'], [/ahır/i, 'ahir'], [/kahve/i, 'kahve'], [/çeşme|ateş/i, 'avlu'], [/barış masası|sıkışılan/i, 'baris'], [/berber/i, 'sokak'], [/önü kesilen|araç|araba/i, 'sokak'], [/telefon/i, 'koy']];
  for (const [r, s] of R) if (r.test(m)) return s; return 'koy';
}
const FRAG = [['koy'], ['tarla'], ['ev'], ['meydan'], ['kahve'], ['kahve'], ['evbaba'], ['avlu'], ['kepce'], ['kepce'], ['baris'], ['baris'], ['ev2'], ['berber'], ['sokak'], ['cami'], ['ev2'], ['mahkeme'], ['mahkeme'], ['koy']];
function shotFor(l, b, k) {
  // döndürür: {set, look:[x,y,z], pos:[x,y,z], fov, move, dur}
  let set = b.set;
  if (b.sahne === 'flash') set = flashSet(l.metin);
  if (b.sahne === 'fragman') set = (FRAG[k] || ['koy'])[0];
  const X = SETX[set] ?? 400;
  if (b.sahne === 'fragman') {
    const ref = BLOCKS.find(r => r.set === set && !['fragman', 'flash', 'cocukluk', 'karar', 'soru'].includes(r.sahne) && r.cast.length); l.fref = ref || null; const a = k % 3;
    if (isTalk(l.kar)) {
      let p = ref && ref.pos[l.kar]; l.fsolo = !p; if (!p) p = set === 'mahkeme' && l.kar === 'HAKIM' ? [X, -2.25] : [X, -1.35]; l.fpos = p;
      const hy = (LOOK[l.kar]?.height || 1.72) * .8;
      return { set, pos: [p[0] + (k % 2 ? .45 : -.45), hy + .12, p[1] + (l.kar === 'HAKIM' ? 3.0 : 2.7)], look: [p[0], hy - .08, p[1]], fov: 32, who: l.kar };
    }
    if (set === 'mahkeme') return { set, pos: [X - 1.4, 2.7, 5.4], look: [X, 1.5, -2.2], fov: 46 };
    return { set, pos: [X + (a - 1) * .8, 1.75, 4.6 - a * .4], look: [X, 1.1, -1.4], fov: 44 };
  }
  const wk = who2(b, l.kar); const who = isTalk(l.kar) && b.pos[wk] ? wk : null;
  if (['koy', 'final', 'kapanis', 'baslik', 'p2_baslik'].includes(b.sahne)) {
    const a = k % 3; return { set, pos: [X - 2 + a * 2, 2.4 + a * .3, 7.5 - a], look: [X + a - 1, 1.2, -5], fov: 46 };
  }
  if (b.sahne === 'siyah') return { set: 'siyah', pos: [SETX.siyah, 1.5, 4], look: [SETX.siyah, 1.2, -1], fov: 44 };
  if (b.sahne === 'soru') return { set: 'mahkeme', pos: [SETX.mahkeme - 1.4, 2.7, 5.4], look: [SETX.mahkeme, 1.5, -2.2], fov: 46 };
  if (who) {
    const [cx, cz] = b.pos[who]; const side = (k % 2 ? 1 : -1) * .5, hy = (LOOK[who].height || 1.72) * .8;
    return { set, pos: [cx + side, hy + .12, cz + (b.set === 'mahkeme' && who === 'HAKIM' ? 3.0 : 2.7)], look: [cx, hy - .08, cz], fov: 32, who };
  }
  // anlatıcı: geniş ya da kadronun ilkine orta plan
  const f = b.cast.find(c => b.pos[c]); const a = k % 3;
  if (set === 'mahkeme') return { set, pos: [X - 1.6 + a * .4, 2.9, 5.4], look: [X + .3, 1.4, -2.2], fov: 48 };
  if (f && a === 1) { const [cx, cz] = b.pos[f]; return { set, pos: [cx + .6, 1.6, cz + 3.0], look: [cx, 1.3, cz], fov: 36 }; }
  return { set, pos: [X + (a - 1) * .8, 1.75, 4.6 - a * .4], look: [X, 1.1, -1.4], fov: 44 };
}
function punchy(l) { return /!/.test(l.metin) && isTalk(l.kar) || /ateş|otuz üç|öldüreceğim|açılıyor|beraat|müebbet/i.test(l.metin); }
function cameraPath() {
  const keys = []; let prevSet = null, k = 0;
  for (const b of BLOCKS) {
    k = 0;
    for (const l of b.lines) {
      const sh = shotFor(l, b, k); l.shot = sh;
      const newSet = sh.set !== prevSet; const move = newSet ? 'whip' : (sh.who || k % 2 ? 'cut' : 'glide');
      keys.push({ t: Math.max(0, l.s - .08), dur: move === 'whip' ? .28 : move === 'cut' ? .02 : .6, move: move === 'cut' ? 'cut' : move, pos: sh.pos, look: sh.look, fov: sh.fov, creep: .25, drift: .05 });
      if (punchy(l) && (l.e - l.s) > 1.2) { const v = V(...sh.pos).lerp(V(...sh.look), .18);
        keys.push({ t: l.s + .25, dur: .14, move: 'whip', pos: [v.x, v.y, v.z], look: sh.look, fov: sh.fov * .9, creep: .4 }); l.punch = l.s + .25; }
      if ((l.e - l.s) > 5 && !sh.who) keys.push({ t: (l.s + l.e) / 2, dur: 1.2, pos: [sh.pos[0] + .5, sh.pos[1] - .1, sh.pos[2] - .7], look: sh.look, fov: sh.fov - 4, creep: .2 });
      prevSet = sh.set; k++;
    }
  }
  if (keys.length) keys.unshift({ ...keys[0], t: 0, move: 'cut', dur: .02 });
  keys.sort((a, b) => a.t - b.t);
  const cp = new CamPath(keys, { fps: FPS });
  for (const l of LINES) if (l.punch) cp.kick(l.punch + .12, .6);
  return cp;
}

// ---------------------------------------------------------------- SETUP
export async function setup(ctx) {
  C = ctx;
  PLAN = await (await fetch('/stories/toprak-film/plan.json')).json();
  const by = {}; for (const w of ctx.words) { const p = by[w.part] ||= { s: w.start, e: w.end }; p.s = Math.min(p.s, w.start); p.e = Math.max(p.e, w.end); }
  LINES = PLAN.map(p => ({ ...p, ...(by['L' + String(p.i).padStart(3, '0')] || { s: 0, e: 0 }) })).filter(l => l.e > 0);
  DUR = Math.ceil((LINES[LINES.length - 1].e + 3) * FPS) / FPS;
  ctx.scene.background = new THREE.Color('#9ac5e6');
  for (const [n, f] of Object.entries(SETS)) build(n, f, SETOPT[n]);
  for (const n of Object.keys(LOOK)) cast[n] = new Toon(LOOK[n], ctx.scene);
  planBlocks(); dyn.cam = cameraPath();
  const hash = (i, k) => { const x = Math.sin(i * 12.9898 + k * 78.233) * 43758.5453; return x - Math.floor(x); };
  fx.ates = new Smoke(ctx.scene, { color: '#ffb048', maxPoints: 200, H: ctx.H, additive: true, near: .8 });
  fx.ates.wisps.push({ n: 140, size: .09, alpha: .8, speed: .6, on: () => dyn.here === 'kepce', path: (u, t, i) => [SETX.kepce + (hash(i, 1) - .5) * 2.6, .5 + u * 3.2, -2.2 + (hash(i, 3) - .5) * 1.2] });
  fx.toz = new Smoke(ctx.scene, { color: '#fff0c8', maxPoints: 80, H: ctx.H, near: .8 });
  fx.toz.wisps.push({ n: 60, size: .02, alpha: .5, speed: .08, on: () => dyn.here === 'ahir', path: (u, t, i) => [101.5 - hash(i, 1) * 1.6, .2 + ((u + hash(i, 2)) % 1) * 2.0, -.6 + hash(i, 3) * .9] });
  { let cur = null; for (const w of ctx.words) {
      if (!cur || cur.part !== w.part || cur.w.length >= 8 || (cur.w.length >= 3 && /[.!?]$/.test(cur.w[cur.w.length - 1].word))) { cur = { part: w.part, w: [] }; SUB.push(cur); }
      cur.w.push(w); }
    for (let i = 0; i < SUB.length; i++) { const c = SUB[i]; c.s = c.w[0].start; c.e = c.w[c.w.length - 1].end + .25; const n = SUB[i + 1]; if (n && n.w[0].start < c.e) c.e = n.w[0].start; } }
  const cue = (t, type) => CUES.push({ t: +t.toFixed(3), type });
  let ps = null; for (const l of LINES) { if (l.shot.set !== ps) cue(l.s - .1, 'whoosh'); ps = l.shot.set; if (l.punch) cue(l.punch, 'hit'); }
  for (const b of BLOCKS) { if (['baslik', 'p2_baslik', 'karar'].includes(b.sahne)) cue(b.s, 'sting'); if (b.sahne === 'flash') cue(b.s, 'rewind'); if (b.sahne === 'siyah') cue(b.s, 'boom'); }
  for (const l of LINES) if (/kapısı açılıyor/.test(l.metin)) cue(l.s + .6, 'door');
  dyn.dosyaAt = t => (BLOCKS.find(b => t >= b.s - .5 && t < (b.next ? b.next.s - .5 : 1e9)) || BLOCKS[0]);
}

// ---------------------------------------------------------------- KARE
const WARM = '#f2cc92', COOL = '#cfd6ec';
function lineAt(t) { let L = null; for (const l of LINES) { if (l.s - .1 <= t) L = l; else break; } return L || LINES[0]; }
function exprFor(k, l, speaking) {
  const m = l.metin; if (!speaking) return { YUSUF: 'focused', CEVDET: 'smug', TEKIN: 'focused', NURAN: 'worried', ANNE: 'worried', HAKIM: 'focused' }[k] || 'neutral';
  if (/!/.test(m)) return ['YUSUF', 'CEVDET', 'TEKIN', 'BABA', 'SAVCI'].includes(k) ? 'angry' : ['NURAN', 'ANNE', 'MURAT', 'SELIM', 'NESRIN'].includes(k) ? 'surprised' : 'grin';
  if (/\?/.test(m)) return 'worried'; if (/şükür|maşallah|aferin|hayırlı|bitti/i.test(m)) return 'smile'; return k === 'YUSUF' ? 'angry' : 'neutral';
}
export function frame(t, ctx) {
  const { cam } = ctx, st = dyn.cam.apply(cam, t), l = lineAt(t), b = l.block;
  let here = l.shot.set; dyn.here = here;
  for (const [n, s] of Object.entries(sets)) { const on = n === here; s.g.visible = on; s.L.visible = on; }
  for (const c of Object.values(cast)) c.hide();
  const gece = b.gece && here === b.set;
  const S = sets[here]; S.hemi.intensity = gece ? 1.8 : (SETOPT[here]?.hemi?.[2] ?? 2.4); S.sun.intensity = gece ? .8 : (SETOPT[here]?.si ?? 2.3);
  if (dyn.win) for (const w of dyn.win) w.material.color.set(gece ? '#2a3a6a' : '#cfe8ff');
  dyn.lamba && (dyn.lamba.visible = gece);
  // sahne nesneleri
  dyn.koc.visible = ['bayram_hazirlik', 'fragman'].includes(b.sahne); if (b.sahne === 'bayram_hazirlik') { const u = (t * .7) % 1; dyn.koc.position.x = .75 + Math.sin(t * 2.2) * (/koç ipini|Tutun/.test(l.metin) ? 2.2 : .05); }
  dyn.water.visible = b.sahne === 'bahce'; dyn.water.scale.y = 1 + Math.sin(t * 30) * .04;
  const acik = b.sahne === 'bahce' && /kapısı açılıyor/.test(l.metin) ? ramp(t, l.s + .5, l.s + 1.3) : b.sahne === 'siyah' || b.sahne === 'kovalama' ? 1 : 0; dyn.door.rotation.y = -acik * 1.5;
  dyn.sandikKapak.rotation.x = b.prop ? -1.0 : 0; dyn.sandikKapak.position.z = b.prop ? -.25 : 0;
  dyn.civi.visible = !(b.sahne === 'gece' && /yatağın|yanı boş/.test(l.metin));
  if (here === 'kepce') { dyn.kepce.position.y = Math.sin(t * 20) * .005; }
  if (here === 'sokak') { const drive = ['sokak'].includes(b.sahne); dyn.araba1.position.x = -1.2 + (drive ? ((t * 1.2) % 6) - 1 : 0); dyn.araba2.position.x = 5.5 - (drive && /önünü kesiyor|takip/.test(l.metin) ? ramp(t, l.s, l.e) * 5 : 0); dyn.direk.rotation.y = t * 3; }
  fx.ates.update(t); fx.toz.update(t); if (dyn.ray) { dyn.ray.material.uniforms.uT.value = t; dyn.ray.visible = here === 'ahir'; }
  // oyuncular
  const showCast = b.sahne !== 'flash' && b.sahne !== 'fragman' && here === b.set;
  const talk = k => (ALIAS[k] || k) === l.kar && t <= l.e + .05;
  const tint = gece ? [.82, .82, .9] : [.98, .97, .96];
  let roster = showCast ? b.cast.map(k => [k, b.pos[k]]) : [];
  if (b.sahne === 'fragman') { const r = l.fref; roster = r ? r.cast.filter(k => !/_C$/.test(k)).map(k => [k, r.pos[k]]) : []; if (l.fsolo) roster.push([l.kar, l.fpos]); }
  const posOf = k => (roster.find(x => x[0] === k) || [])[1];
  for (const [k, p] of roster) {
    if (!p) continue; const c = cast[k]; c.show(); c.place(p[0], 0, p[1], cam, tint);
    const sp = talk(k), wk = who2(b, l.kar), spk = isTalk(l.kar) && posOf(wk) ? posOf(wk)[0] : null;
    const look = spk !== null && !sp ? clamp((spk - p[0]) * 1.2, -.9, .9) : 0;
    let prop = null, arm = [24, 16], armL = [24, 16];
    if (k === 'YUSUF' && ['gece', 'ahir'].includes(b.sahne) && /tüfe|bekli|Gelin|Sus/.test(l.metin + (b.sahne === 'ahir' ? 'bekli' : ''))) { prop = 'tufek'; arm = [62, 58]; armL = [70, 62]; }
    if (k === 'YUSUF' && b.sahne === 'kovalama' && b.lines.indexOf(l) < 4) { prop = 'tufek'; arm = [62, 58]; armL = [70, 62]; }
    if (sp && !prop) arm = [50 + Math.sin(t * 5) * 12, 30];
    const run = b.sahne === 'kovalama' && ['YUSUF', 'MURAT'].includes(k) && /kaçıyor|koşuyor/.test(l.metin);
    c.draw({ expr: exprFor(ALIAS[k] || k, l, sp), look, mouth: sp ? flap(ctx.env, t) : 0, blink: blinkAt(t, k.length * 7 + 3, [l.s]), armR: arm, armL, propR: prop,
      bob: run ? -Math.abs(Math.sin(t * 12)) * 16 : 0, lit: 1, shade: COOL, rim: { color: WARM, a: .22 } });
    c.castFrom(S.sunDir, true);
  }
  // görünüm
  const foc = l.shot.look; const look = { focus: cam.position.distanceTo(V(...foc)), coc: 3.2, range: 4.2, sat: 1.12, lift: [.08, .085, .09], bloom: .16, vignette: .09, tint: [.98, .98, .98] };
  C.scene.fog = new THREE.FogExp2(gece ? '#2a3046' : '#dde8f0', gece ? .016 : .01);
  if (gece) { look.lift = [.1, .095, .13]; look.vignette = .2; look.bloom = .26; }
  if (b.sahne === 'flash') { look.sat = .25; look.tint = [1.02, .96, .86]; look.vignette = .3; }
  if (b.sahne === 'siyah') { look.sat = .2; look.lift = [0, 0, 0]; look.vignette = .6; }
  if (['baslik', 'p2_baslik', 'karar', 'soru', 'final', 'kapanis'].includes(b.sahne)) { look.coc = 9; look.range = .5; }
  if (l.punch) { const d = t - l.punch; if (d > 0 && d < .22) look.flash = (1 - d / .22) * .45; }
  look.blur = st.moving > .15 ? 8 : 0; look.captions = false;
  dyn.t = t; dyn.l = l; dyn.b = b;
  return look;
}

// ---------------------------------------------------------------- HABER BÜLTENİ KATMANI
const RED = '#d0202a', INK = '#141018';
function rr(g, x, y, w, h, r, fill) { g.fillStyle = fill; g.beginPath(); g.roundRect(x, y, w, h, r); g.fill(); }
function font(g, px, w = 900) { g.font = `${w} ${px}px "Montserrat", "Segoe UI Black", "Arial Black", sans-serif`; }
function wrap(g, text, maxW) { const ws = text.split(' '), out = []; let cur = ''; for (const w of ws) { const n = cur ? cur + ' ' + w : w; if (g.measureText(n).width > maxW && cur) { out.push(cur); cur = w; } else cur = n; } if (cur) out.push(cur); return out; }
const seenName = new Set();
export function overlay(g, t, ctx) {
  const { W, H } = ctx, u = H / 1080, l = dyn.l, b = dyn.b; if (!l) return;
  g.save(); g.textBaseline = 'middle'; g.textAlign = 'left';
  // CANLANDIRMA
  if (!['karar', 'soru'].includes(b.sahne)) { font(g, 22 * u, 800); const cw = g.measureText('● CANLANDIRMA').width + 28 * u; rr(g, W - cw - 34 * u, 30 * u, cw, 40 * u, 6 * u, 'rgba(20,16,24,.72)');
    g.fillStyle = '#ff4a4a'; g.fillText('●', W - cw - 20 * u, 51 * u); g.fillStyle = '#fff'; g.fillText('CANLANDIRMA', W - cw - 2 * u, 51 * u); }
  // başlık kartları
  const card = (ust, alt, a, sub) => { g.globalAlpha = a * .55; g.fillStyle = '#0c0a12'; g.fillRect(0, 0, W, H); g.globalAlpha = a; const x = W * .19, y = H * .4;
    rr(g, x, y - 92 * u, W * .62 * a, 110 * u, 6 * u, RED); font(g, 86 * u); g.fillStyle = '#fff'; g.fillText(ust, x + 36 * u, y - 36 * u);
    rr(g, x, y + 26 * u, W * .62 * a, 84 * u, 6 * u, '#fff'); font(g, 56 * u); g.fillStyle = INK; g.fillText(alt, x + 36 * u, y + 70 * u);
    if (sub) { font(g, 26 * u, 700); g.fillStyle = '#f0e6d8'; g.fillText(sub, x, y + 160 * u); } g.globalAlpha = 1; };
  const bA = ramp(t, b.s - .2, b.s + .3) * (1 - ramp(t, b.e + .1, b.e + .5));
  if (b.sahne === 'fragman' && t < LINES[0].e + .5) card('TOPRAK UĞRUNA', 'İKİ DOSYA · TEK SEBEP', ramp(t, 0, .4) * (1 - ramp(t, LINES[0].e, LINES[0].e + .4)), 'Gerçek Yargıtay kararlarından');
  if (b.sahne === 'baslik') card('TOPRAK UĞRUNA', 'GERÇEK DOSYALAR', bA, 'İsimler ve yerler değiştirildi · Kararlar gerçek');
  if (b.sahne === 'koy' && t < b.lines[0].e) card('DOSYA 1', 'BAYRAM SABAHI', ramp(t, b.s - .2, b.s + .3) * (1 - ramp(t, b.lines[0].e - .4, b.lines[0].e)));
  if (b.sahne === 'p2_baslik') card('DOSYA 2', 'SAHTE BARIŞ', bA);
  if (b.sahne === 'final') card('İKİ DOSYA', 'YAN YANA', ramp(t, b.s - .2, b.s + .3) * (1 - ramp(t, b.lines[0].e - .3, b.lines[0].e)));
  // GERİ SAR
  if (b.sahne === 'flash') { const a = 1; g.fillStyle = 'rgba(255,255,255,.06)'; for (let y = (t * 300) % 8; y < H; y += 8 * u) g.fillRect(0, y, W, 2 * u);
    font(g, 54 * u); g.fillStyle = '#fff'; g.fillText('◀◀ GERİ SAR', 60 * u, 110 * u); font(g, 30 * u, 700); const ts = new Date((LINES.indexOf(l) * 7919 % 86400) * 1000).toISOString().substr(11, 8); g.fillText(ts, 64 * u, 160 * u); }
  // karar kartı
  if (b.sahne === 'karar' && ['HAKIM', 'ANL'].includes(l.kar)) { const a = ramp(t, l.s, l.s + .3); g.globalAlpha = a; const w = W * .7, x = (W - w) / 2, y = H * .16;
    g.fillStyle = 'rgba(12,10,18,.78)'; g.fillRect(0, 0, W, H); rr(g, x, y, w, H * .52, 10 * u, '#f6f0e2');
    font(g, 28 * u, 800); g.fillStyle = RED; g.fillText(l.kar === 'HAKIM' ? 'MAHKEME KARARI' : /Yargıtay/.test(l.metin) ? 'YARGITAY' : /İstinaf/i.test(l.metin) ? 'İSTİNAF' : 'GEREKÇE', x + 40 * u, y + 50 * u);
    g.fillStyle = '#c9bfa8'; g.fillRect(x + 40 * u, y + 80 * u, w - 80 * u, 3 * u);
    font(g, 40 * u, 800); g.fillStyle = INK; const ls = wrap(g, l.metin, w - 80 * u); ls.forEach((s, i) => g.fillText(s, x + 40 * u, y + 140 * u + i * 56 * u));
    const stamp = /beraat/i.test(l.metin) ? 'BERAAT' : /müebbet/i.test(l.metin) ? 'MÜEBBET' : /onay|onam/i.test(l.metin) ? 'ONANDI' : /on beş yıl|on üç yıl/i.test(l.metin) ? 'HAPİS' : null;
    if (stamp) { g.save(); g.translate(x + w - 220 * u, y + H * .52 - 90 * u); g.rotate(-.18); const sc = 1 + (1 - ramp(t, l.s + .5, l.s + .75)) * .8; g.scale(sc, sc); g.globalAlpha = a * ramp(t, l.s + .5, l.s + .6);
      g.strokeStyle = RED; g.lineWidth = 8 * u; g.strokeRect(-170 * u, -50 * u, 340 * u, 100 * u); font(g, 54 * u); g.fillStyle = RED; g.textAlign = 'center'; g.fillText(stamp, 0, 2 * u); g.restore(); }
    g.globalAlpha = 1; }
  // nesne kartları (ilgi çeken nesneler)
  const obj = (title, lines, hl) => { const a = ramp(t, l.s + .2, l.s + .5); const w = 620 * u, x = W - w - 70 * u + (1 - a) * 700 * u, y = H * .18;
    g.save(); g.translate(x + w / 2, y + 120 * u); g.rotate(-.02); g.translate(-w / 2, -120 * u); g.shadowColor = 'rgba(0,0,0,.4)'; g.shadowBlur = 26 * u; rr(g, 0, 0, w, 60 * u + lines.length * 52 * u, 4 * u, '#f6f0e2'); g.shadowColor = 'transparent';
    font(g, 22 * u, 800); g.fillStyle = RED; g.fillText(title, 30 * u, 34 * u);
    lines.forEach((s, i) => { if (i === hl) { g.fillStyle = 'rgba(255,214,0,.75)'; g.fillRect(24 * u, 62 * u + i * 52 * u, (w - 48 * u) * ramp(t, l.s + .8, l.s + 1.6), 44 * u); } font(g, 30 * u, 800); g.fillStyle = INK; g.fillText(s, 30 * u, 84 * u + i * 52 * u); }); g.restore(); };
  if (b.sahne === 'sandik' && /Osman/.test(l.metin) && l.kar === 'ANL') obj('SANDIKTAKİ KÂĞIT', ['OSMAN ...', '█████ ████ ████', '██████ ███'], 0);
  if (b.sahne === 'sonrasi' && l.kar === 'ANNE' && /kuzey tarla/.test(l.metin)) obj('SANDIKTAKİ KÂĞIT', ['Kuzey tarla Osman\'a,', 'dere kenarı Mahmut\'a kalsın.', 'Kardeşler birbirine küsmesin.'], 1);
  if (b.sahne === 'baris' && /Dört yüz bin/.test(l.metin)) obj('BARIŞ ŞARTI', ['400.000 TL', 'Kavgalı araziler satılacak'], 0);
  if (b.sahne === 'berber' && /otuz üç|bir dakika/i.test(l.metin)) { const blk = b.lines.find(x => /bir dakika/i.test(x.metin)) || l; const ks = [[blk.s, 0]]; const SAY = { bir: 1, beş: 5, on: 10, yirmi: 20 };
    for (const w of C.words) if (w.part === 'L' + String(blk.i).padStart(3, '0')) { const v = SAY[w.word.replace(/[^\p{L}]/gu, '').toLocaleLowerCase('tr')]; if (v) ks.push([w.start, v]); }
    const o = b.lines.find(x => /^Tam otuz üç/i.test(x.metin)); if (o) ks.push([o.s + .2, 33]);
    let m = ks[ks.length - 1][1]; for (let i = 0; i < ks.length - 1; i++) if (t < ks[i + 1][0]) { const d = Math.max(.2, Math.min(.9, ks[i + 1][0] - ks[i][0])); m = ks[i][1] + (ks[i + 1][1] - ks[i][1]) * clamp((t - (ks[i + 1][0] - d)) / d, 0, 1); break; }
    m = Math.min(m, 33);
    const mm = String(Math.floor(m)).padStart(2, '0'), ss = String(Math.floor((m % 1) * 60)).padStart(2, '0'); rr(g, W / 2 - 220 * u, 120 * u, 440 * u, 130 * u, 10 * u, 'rgba(14,10,18,.85)'); font(g, 92 * u); g.fillStyle = '#ff5a4a'; g.textAlign = 'center'; g.fillText(`${mm}:${ss}`, W / 2, 188 * u); g.textAlign = 'left'; }
  // isim etiketi (dosyada ilk konuşmada)
  if (AD[l.kar] && !['karar'].includes(b.sahne)) { const key = b.dosya + l.kar; if (!seenName.has(key) && t >= l.s) { if (t > l.s + 3) seenName.add(key); }
    const first = LINES.find(x => x.kar === l.kar && x.block.dosya === b.dosya); if (first === l) { const a = ramp(t, l.s, l.s + .2) * (1 - ramp(t, l.s + 2.6, l.s + 2.9));
      if (a > 0) { const [ad, rol] = AD[l.kar], x = 80 * u - (1 - a) * 400 * u, y = H * .62; font(g, 38 * u); const w1 = g.measureText(ad).width + 44 * u;
        rr(g, x, y, 12 * u, 92 * u, 2 * u, RED); rr(g, x + 12 * u, y, w1, 54 * u, 2 * u, '#fff'); g.fillStyle = INK; g.fillText(ad, x + 32 * u, y + 28 * u);
        font(g, 24 * u, 700); const w2 = g.measureText(rol).width + 44 * u; rr(g, x + 12 * u, y + 54 * u, w2, 38 * u, 2 * u, 'rgba(20,16,24,.85)'); g.fillStyle = '#fff'; g.fillText(rol, x + 32 * u, y + 74 * u); } } }
  // alt kayan bant
  if (b.dosya > 0 && !['karar', 'soru', 'kapanis', 'final'].includes(b.sahne)) {
    const bh = 54 * u, y = H - bh; g.fillStyle = 'rgba(14,10,18,.88)'; g.fillRect(0, y, W, bh);
    const msg = b.dosya === 1 ? 'DOSYA 1 · BAYRAM SABAHI   ●   GERÇEK YARGITAY KARARINDAN CANLANDIRMA   ●   İSİMLER VE YERLER DEĞİŞTİRİLDİ   ●   KARARLAR VİDEONUN SONUNDA   ●   '
      : b.dosya === 2 ? 'DOSYA 2 · SAHTE BARIŞ   ●   DÖRT YÜZ BİN LİRALIK ANLAŞMA   ●   GERÇEK YARGITAY KARARINDAN CANLANDIRMA   ●   KARARLAR VİDEONUN SONUNDA   ●   '
      : 'AĞIR CEZA MAHKEMESİ   ●   İKİ DOSYA, İKİ KARAR   ●   SİZ OLSANIZ NE KARAR VERİRDİNİZ?   ●   ';
    font(g, 26 * u, 800); g.fillStyle = '#fff'; const mw = g.measureText(msg).width, off = (t * 120 * u) % mw;
    g.save(); g.beginPath(); g.rect(230 * u, y, W, bh); g.clip(); for (let x = 230 * u - off; x < W; x += mw) g.fillText(msg, x, y + bh / 2); g.restore();
    g.fillStyle = RED; g.fillRect(0, y, 230 * u, bh); g.fillStyle = '#fff'; font(g, 28 * u); g.fillText(b.dosya === 3 ? 'MAHKEME' : `DOSYA ${b.dosya}`, 26 * u, y + bh / 2);
  }
  // soru kartları
  if (b.sahne === 'soru' && /soru:/i.test(l.metin)) { const n = /Birinci/.test(l.metin) ? '1' : '2'; const a = ramp(t, l.s, l.s + .3); g.globalAlpha = a; g.fillStyle = 'rgba(12,10,18,.7)'; g.fillRect(0, 0, W, H);
    rr(g, W * .12, H * .25, 160 * u, 160 * u, 80 * u, RED); font(g, 110 * u); g.fillStyle = '#fff'; g.textAlign = 'center'; g.fillText(n, W * .12 + 80 * u, H * .25 + 84 * u); g.textAlign = 'left';
    font(g, 46 * u, 800); g.fillStyle = '#fff'; wrap(g, l.metin.replace(/^(Birinci|İkinci) soru: /, ''), W * .6).forEach((s, i) => g.fillText(s, W * .12 + 200 * u, H * .3 + i * 62 * u)); g.globalAlpha = 1; }
  if (b.sahne === 'kapanis' && l === b.lines[b.lines.length - 1]) { const a = ramp(t, l.s, l.s + .5); g.globalAlpha = a; g.fillStyle = 'rgba(12,10,18,.75)'; g.fillRect(0, 0, W, H);
    font(g, 72 * u); g.fillStyle = '#fff'; g.textAlign = 'center'; g.fillText('Toprak bekler.', W / 2, H * .42); g.fillStyle = '#ff6a5a'; g.fillText('Giden insan geri gelmez.', W / 2, H * .54); g.textAlign = 'left'; g.globalAlpha = 1; }
  // altyazı: cümle parçası + konuşulan kelime sarı (yatay uzun video)
  { const c = SUB.find(x => t >= x.s - .05 && t < x.e);
    if (c && !['karar', 'soru'].includes(b.sahne)) { const fs = 40 * u; font(g, fs, 800); const sp = g.measureText(' ').width;
      const ws = c.w.map(w => ({ w, tx: w.word.replace(/"/g, ''), wd: 0 })); ws.forEach(x => x.wd = g.measureText(x.tx).width);
      const tot = ws.reduce((a, x) => a + x.wd, 0) + sp * (ws.length - 1), y = H * .855; let x = (W - tot) / 2;
      const a = ramp(t, c.s - .05, c.s + .08); g.globalAlpha = a; rr(g, x - 22 * u, y - fs * .82, tot + 44 * u, fs * 1.64, 10 * u, 'rgba(12,10,18,.72)');
      let cur = -1; ws.forEach((x, j) => { if (t >= x.w.start - .03) cur = j; }); const hot = cur >= 0 && t < ws[cur].w.end + .25 ? cur : -1;
      for (const [j, it] of ws.entries()) { g.fillStyle = j === hot ? '#ffd23f' : j <= cur ? '#ffffff' : 'rgba(255,255,255,.55)'; g.fillText(it.tx, x, y); x += it.wd + sp; }
      g.globalAlpha = 1; } }
  g.restore();
}
