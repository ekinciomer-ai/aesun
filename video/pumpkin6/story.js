// Pumpkin 6: Çatıya Kovalamaca — yumurta kafa stili. Birleşik filmin 3. perdesi (film parçaları 21–30 = iç P01–P10).
// Setler: SALON (x≈700) çıkış · KANAL (x≈500) kovalamaca · CADDE (x≈300) rögardan çıkış · ARKA SOKAK + BİNA + ÇATI (x≈900).
// Karakterler özgün: kırmızı ninjalar, siyah giysili usta, gri fare, Pamuk (kedi). Bilinen hiçbir karaktere benzemez.
// Rehber: icerik/rehber/ANIMASYON_KARAKTER_REHBERI.md (yön sürekliliği: kovalamaca ekranda soldan sağa).
import * as THREE from 'three';
import { painted, flat, rng, D } from '/engine/src/paint.js';
import { Toon, flap, blinkAt } from '/engine/src/toon.js';
import { CamPath, smoother } from '/engine/src/camera.js';
import { glow } from '/engine/src/fx.js';
import { vistaMat } from '/engine/src/vista.js';

export const NAME = 'pumpkin-cati';
export const FPS = 30;
export let DUR = 50;
export const CUES = [];
const PUMPKIN = { headW: 262, headH: 244, longHair: '#e2b13c', hairLen: 300, cloth: '#c4552a', pattern: 'hstripes', stripe: '#6a2a1c',
  skirt: '#4f7fb8', boots: '#9a5a2e', blush: '#f2a0a0', collar: false, bodyW: 170, drop: 120, height: 1.05, scarf: '#2f6ab0', scarfY: 150 };
const NINJA = (h, w, c = '#c8323a') => ({ headW: 250, headH: 236, hat: 'ninja', hatColor: c, bandColor: '#7a1a20', mask: c, cloth: c, sash: '#2a1a1a', collar: false, bodyW: w, height: h });
export const LOOK = {
  pumpkin: PUMPKIN,
  pamuk: { headW: 250, headH: 226, catEars: '#8c8c9a', tabby: '#8c8c9a', whiskers: true, nose: '#e88a9a', cloth: '#8c8c9a', pattern: 'hstripes', stripe: '#6c6c7a',
    tail: '#8c8c9a', tailSide: 1, scarf: '#e07a2a', scarfY: 40, collar: false, bodyW: 200, body: 'sit', drop: 60, height: .5 },
  // usta: siyah giysi ve başlık, gri kaşlar ve kısa gri sakal (yüzü açık, konuşur), kırmızı kuşak
  usta: { headW: 262, headH: 250, hat: 'ninja', hatColor: '#24222a', bandColor: '#c8323a', beard: '#b8b4ac', beardLen: .55, mustache: '#b8b4ac', cloth: '#24222a', sash: '#c8323a', body: 'robe', collar: false, bodyW: 200, height: 1.7 },
  sofor: { headW: 280, headH: 260, mustache: '#4a3020', hat: 'kasket', cloth: '#5a6a4a', collar: true, bodyW: 220, height: 1.72 },
};
// kırmızı ninjalar: 12 farklı boy ve gövde; her biri salonda birkaç kez kopyalanır (aynı çizim, farklı yer)
const NINJAS = [[1.62, 180], [1.8, 200], [1.55, 230], [1.9, 170], [1.7, 210], [1.5, 160], [1.84, 240], [1.66, 175], [1.74, 190], [1.58, 220], [1.95, 200], [1.68, 165]]
  .map(([h, w], i) => NINJA(h, w, i % 4 === 3 ? '#b02a32' : '#c8323a'));

const S = smoother;
const ramp = (t, a, b) => S((t - a) / (b - a));
const V = (...a) => new THREE.Vector3(...a);
let C, PT = {}, cast = {}, ninjas = [], clones = [], sets = {}, fx = {}, dyn = {}, EN = false;
const P = (k, f = 0) => { const p = PT['P' + String(k).padStart(2, '0')]; return p.s + (p.e - p.s) * f; };
const PS = k => P(k, 0), PE = k => P(k, 1);

// ---------------------------------------------------------------- boyalı dokular
function cnv(w, h) { const c = document.createElement('canvas'); c.width = w; c.height = h; return [c, c.getContext('2d')]; }
function tx(c, rep = [1, 1]) { const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...rep); return t; }
const sh = (hex, k) => { const c = new THREE.Color(hex); c.multiplyScalar(k); return '#' + c.getHexString(); };
function dab(g, w, h, base, n, r, amt, seed, a0 = .25) {
  const R = rng(seed);
  for (let i = 0; i < n; i++) { g.fillStyle = sh(base, 1 + (R() - .5) * amt); g.globalAlpha = a0 + R() * .3; g.beginPath(); g.ellipse(R() * w, R() * h, r * (.4 + R()), r * (.25 + R() * .4), R() * 3.14, 0, 6.29); g.fill(); }
  g.globalAlpha = 1;
}
// havalimanı zemini: büyük açık karo, cilalı (pencere ışığı şeritleri boyalı)
function tileTex() {
  const [c, g] = cnv(1024, 1024); g.fillStyle = '#e8e2d8'; g.fillRect(0, 0, 1024, 1024); dab(g, 1024, 1024, '#e8e2d8', 300, 40, .08, 3);
  g.strokeStyle = '#c8c0b4'; g.lineWidth = 3; for (let i = 0; i <= 1024; i += 128) { g.beginPath(); g.moveTo(i, 0); g.lineTo(i, 1024); g.moveTo(0, i); g.lineTo(1024, i); g.stroke(); }
  g.globalAlpha = .25; g.fillStyle = '#ffffff'; for (let i = 0; i < 6; i++) { g.beginPath(); g.ellipse(200 + i * 140, 512, 30, 500, 0, 0, 6.29); g.fill(); } g.globalAlpha = 1;
  return tx(c, [8, 8]);
}
// pencereden dış: apron, uçaklar (genel, yazısız), kule, açık gök
function apronTex() {
  const [c, g] = cnv(2048, 512);
  const sky = g.createLinearGradient(0, 0, 0, 360); sky.addColorStop(0, '#8ec4f0'); sky.addColorStop(1, '#e8f4fc'); g.fillStyle = sky; g.fillRect(0, 0, 2048, 360);
  g.fillStyle = '#b8b4ac'; g.fillRect(0, 360, 2048, 152); g.strokeStyle = '#f2e08a'; g.lineWidth = 4; g.beginPath(); g.moveTo(0, 430); g.lineTo(2048, 430); g.stroke();
  g.fillStyle = '#c8c4bc'; g.fillRect(1700, 180, 40, 180); g.fillStyle = '#9ac8e8'; g.fillRect(1680, 150, 80, 40);                   // kule
  for (const [x, y, s] of [[300, 380, 1.4], [900, 360, 1], [1350, 350, .7]]) {                                                       // uçak silüetleri: gövde, kanat, kuyruk
    g.save(); g.translate(x, y); g.scale(s, s); g.fillStyle = '#f6f6f8'; g.strokeStyle = '#5a6070'; g.lineWidth = 3;
    g.beginPath(); g.roundRect(-160, -26, 320, 52, 26); g.fill(); g.stroke(); g.beginPath(); g.moveTo(-40, 0); g.lineTo(60, 80); g.lineTo(100, 80); g.lineTo(40, 0); g.fill(); g.stroke();
    g.beginPath(); g.moveTo(120, -20); g.lineTo(150, -90); g.lineTo(175, -90); g.lineTo(165, -20); g.fill(); g.stroke();
    g.fillStyle = '#4a8ac8'; for (let k = -120; k < 100; k += 26) g.fillRect(k, -10, 12, 9); g.restore();
  }
  return tx(c);
}
// kalkış tablosu: uydurma şehirler, saatler; marka yok
function boardTex() {
  const [c, g] = cnv(1024, 512); g.fillStyle = '#1a2030'; g.fillRect(0, 0, 1024, 512);
  g.font = 'bold 44px sans-serif'; g.fillStyle = '#f2c84a'; g.fillText(EN ? 'DEPARTURES' : 'GİDİŞ', 30, 60);
  const rows = [['14:20', 'Mavikent', 'B12'], ['14:35', 'Tuzbahçe', 'A04'], ['14:50', 'Yelova', 'C07'], ['15:05', 'Narlıdere', 'B02'], ['15:20', 'Kumyaka', 'A11']];
  g.font = '36px monospace'; rows.forEach((r, i) => { g.fillStyle = i === 0 ? '#ff6a5a' : '#e8e8f0'; g.fillText(r[0] + '   ' + r[1].padEnd(10) + '  ' + r[2], 30, 130 + i * 72); });
  return tx(c);
}
// bina cephesi: pencere ızgarası, bir kısmı sıcak yanar, bir kısmı gök yansıtır
function facadeTex(base, seed) {
  const [c, g] = cnv(256, 512), R = rng(seed); g.fillStyle = base; g.fillRect(0, 0, 256, 512); dab(g, 256, 512, base, 60, 20, .15, seed);
  for (let y = 12; y < 512; y += 32) for (let x = 12; x < 256; x += 30) {
    const k = R(); g.fillStyle = k < .18 ? '#ffd88a' : k < .6 ? '#8aaccc' : '#4a5a74'; g.fillRect(x, y, 18, 20);
    g.fillStyle = 'rgba(255,255,255,.25)'; g.fillRect(x, y, 18, 4);
  }
  return tx(c);
}
// asfalt: şerit çizgileri, yaya geçidi
function roadTex() {
  const [c, g] = cnv(512, 1024); g.fillStyle = '#4a4a52'; g.fillRect(0, 0, 512, 1024); dab(g, 512, 1024, '#4a4a52', 400, 18, .2, 7);
  g.fillStyle = '#f2f2ec'; for (const x of [170, 340]) for (let y = 0; y < 1024; y += 120) g.fillRect(x - 5, y, 10, 60);
  g.fillStyle = '#f2d24a'; g.fillRect(8, 0, 8, 1024); g.fillRect(496, 0, 8, 1024);
  return tx(c, [1, 12]);
}
function sidewalkTex() { const [c, g] = cnv(256, 256); g.fillStyle = '#b8b0a4'; g.fillRect(0, 0, 256, 256); g.strokeStyle = '#968e84'; g.lineWidth = 3; for (let i = 0; i <= 256; i += 64) { g.beginPath(); g.moveTo(i, 0); g.lineTo(i, 256); g.moveTo(0, i); g.lineTo(256, i); g.stroke(); } return tx(c, [2, 40]); }
// uzak silüet: yüksek binalar, puslu
function skylineTex() {
  const [c, g] = cnv(4096, 1024), R = rng(91);
  const sky = g.createLinearGradient(0, 0, 0, 760); sky.addColorStop(0, D('#6a9ad8')); sky.addColorStop(.7, D('#f4caa0')); sky.addColorStop(1, D('#ffe0b8')); g.fillStyle = sky; g.fillRect(0, 0, 4096, 1024);
  for (const [k, col] of [[0, '#a8a0b8'], [1, '#8a84a0']]) for (let x = 0; x < 4096; x += 40 + R() * 80) { const w = 40 + R() * 110, h = (180 + R() * 420) * (k ? 1 : .7); g.fillStyle = D(col, .9); g.fillRect(x, 760 - h, w, h + 264); }
  return tx(c);
}
// pasaport kapağı: uydurma, lacivert, altın yaldız
function passportTex() {
  const [c, g] = cnv(256, 360); g.fillStyle = '#1e2a5a'; g.fillRect(0, 0, 256, 360); g.strokeStyle = '#d8b44a'; g.lineWidth = 4; g.strokeRect(14, 14, 228, 332);
  g.fillStyle = '#d8b44a'; g.font = 'bold 30px serif'; g.textAlign = 'center'; g.fillText(EN ? 'PASSPORT' : 'PASAPORT', 128, 300);
  g.beginPath(); g.arc(128, 150, 50, 0, 6.29); g.lineWidth = 5; g.stroke(); g.beginPath(); g.moveTo(128, 110); g.lineTo(140, 150); g.lineTo(128, 190); g.lineTo(116, 150); g.closePath(); g.fill();
  return tx(c);
}

// ---------------------------------------------------------------- yapı taşları
function shadows(g) { g.traverse(o => { if (!o.isMesh) return; if (o.material.isMeshLambertMaterial) o.receiveShadow = true; if (!o.userData.noShadow && /Box|Cylinder|Sphere/.test(o.geometry.type)) o.castShadow = true; }); }
function sun(color, intensity, dir, target, { size = 2048, ext = 9, far = 120 } = {}) {
  const l = new THREE.DirectionalLight(color, intensity); l.position.copy(V(...target).addScaledVector(V(...dir).normalize(), -60)); l.target.position.set(...target);
  l.castShadow = true; l.shadow.mapSize.set(size, size); Object.assign(l.shadow.camera, { left: -ext, right: ext, top: ext, bottom: -ext, near: 1, far });
  l.shadow.bias = -.0006; l.shadow.normalBias = .03; l.shadow.radius = 3; return l;
}
const box = (g, w, h, d, mat, x, y, z) => { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat); m.position.set(x, y, z); g.add(m); return m; };
function rod(g, a, b, r, mat) { const A = V(...a), B = V(...b), m = new THREE.Mesh(new THREE.CylinderGeometry(r, r, A.distanceTo(B), 8), mat); m.position.copy(A).add(B).multiplyScalar(.5); m.quaternion.setFromUnitVectors(V(0, 1, 0), B.clone().sub(A).normalize()); g.add(m); return m; }
// araba: gövde + kabin + camlar + tekerler; taksi sarı, tepe lambası
function car(col, { taxi = false, glassOpen = false } = {}) {
  const c = new THREE.Group(), body = flat(col), dark = flat('#2a3040'), glass = new THREE.MeshLambertMaterial({ color: '#9ac0e0', transparent: true, opacity: glassOpen ? .18 : .7, depthWrite: !glassOpen });
  box(c, 1.8, .55, 4.2, body, 0, .55, 0); box(c, 1.82, .12, 4.24, flat(sh(col, .7)), 0, .3, 0);
  box(c, 1.62, .08, 2.1, body, 0, 1.36, -.15);                                                                         // tavan
  for (const sx of [-1, 1]) for (const z of [-1.15, .85]) box(c, .07, .5, .07, body, sx * .78, 1.08, z);              // direkler
  for (const sx of [-1, 1]) { const g = new THREE.Mesh(new THREE.PlaneGeometry(1.95, .48), glass); g.position.set(sx * .8, 1.08, -.15); g.rotation.y = sx * Math.PI / 2; g.userData.noShadow = true; if (glassOpen) g.layers.set(1); c.add(g); }
  for (const z of [-1.2, .9]) { const g = new THREE.Mesh(new THREE.PlaneGeometry(1.55, .48), glass); g.position.set(0, 1.08, z); g.userData.noShadow = true; if (glassOpen) g.layers.set(1); c.add(g); }
  for (const sx of [-1, 1]) for (const z of [-1.35, 1.35]) { const w = new THREE.Mesh(new THREE.CylinderGeometry(.34, .34, .24, 16), dark); w.rotation.z = Math.PI / 2; w.position.set(sx * .86, .34, z); c.add(w); }
  for (const sx of [-1, 1]) { box(c, .3, .12, .05, new THREE.MeshBasicMaterial({ color: '#fff4c8' }), sx * .6, .62, 2.11); box(c, .3, .1, .05, new THREE.MeshBasicMaterial({ color: '#c8303a' }), sx * .6, .66, -2.11); }
  if (taxi) {
    const [cv, g] = cnv(256, 64); g.fillStyle = '#f6f2e0'; g.fillRect(0, 0, 256, 64); g.fillStyle = '#1a1a1a'; g.font = 'bold 44px sans-serif'; g.textAlign = 'center'; g.fillText(EN ? 'TAXI' : 'TAKSİ', 128, 48);
    box(c, .7, .2, .3, painted(tx(cv)), 0, 1.5, -.1);
    box(c, 1.83, .1, 4.22, flat('#2a2a2a'), 0, .78, 0);                                                                // dama şerit
    box(c, 1.3, .35, .5, flat('#4a3a34'), 0, .75, -.75);                                                               // arka koltuk
    box(c, 1.3, .55, .15, flat('#4a3a34'), 0, .95, -1.02);
  }
  c.traverse(o => { if (o.isMesh && !o.userData.noShadow) o.castShadow = true; });
  return c;
}
// kedi taşıma kafesi: mavi kutu, ızgaralı kapı, sap
function carrier() {
  const k = new THREE.Group(), blue = flat('#3a7ac8'), W = .46, H = .34, Dp = .32;
  box(k, W, .03, Dp, blue, 0, .015, 0); box(k, W, .03, Dp, blue, 0, H, 0);
  for (const sx of [-1, 1]) box(k, .03, H, Dp, blue, sx * W / 2, H / 2, 0); box(k, W, H, .03, blue, 0, H / 2, -Dp / 2);
  const bars = flat('#d8dce6'); for (let i = -4; i <= 4; i++) rod(k, [i * .045, .03, Dp / 2], [i * .045, H, Dp / 2], .006, bars);
  rod(k, [-.1, H, 0], [-.1, H + .08, 0], .012, flat('#2a4a7a')); rod(k, [.1, H, 0], [.1, H + .08, 0], .012, flat('#2a4a7a')); rod(k, [-.1, H + .08, 0], [.1, H + .08, 0], .014, flat('#2a4a7a'));
  return k;
}
// sırt çantası: yeşil gövde, kapak (açılır), ön cep
function backpack() {
  const b = new THREE.Group(), grn = flat('#4a8a4a');
  box(b, .32, .38, .16, grn, 0, .19, 0); box(b, .22, .14, .04, flat('#3a7a3a'), 0, .12, .1);
  const flapG = new THREE.Group(); flapG.position.set(0, .38, -.08); b.add(flapG); box(flapG, .33, .03, .2, flat('#3a7a3a'), 0, 0, .1);
  b.userData.flap = flapG; return b;
}
// bavul: tekerlekli, çekme kollu, çıkartmalı
function suitcase() { const s = new THREE.Group(); box(s, .36, .52, .22, flat('#c8323a'), 0, .3, 0); box(s, .1, .08, .02, flat('#f2d24a'), .08, .4, .115); rod(s, [-.08, .56, 0], [-.08, .9, 0], .012, flat('#2a2a2a')); rod(s, [.08, .56, 0], [.08, .9, 0], .012, flat('#2a2a2a')); rod(s, [-.08, .9, 0], [.08, .9, 0], .016, flat('#2a2a2a')); for (const x of [-.13, .13]) { const w = new THREE.Mesh(new THREE.CylinderGeometry(.03, .03, .03, 10), flat('#1a1a1a')); w.rotation.z = Math.PI / 2; w.position.set(x, .03, -.08); s.add(w); } return s; }

// ---------------------------------------------------------------- TRAFİK (x = 300): yüksek binalı hayali şehir caddesi
function buildCity(scene) {
  const g = new THREE.Group(); g.position.x = 300; scene.add(g);
  const road = new THREE.Mesh(new THREE.PlaneGeometry(10.5, 240), painted(roadTex())); road.rotation.x = -Math.PI / 2; g.add(road);
  for (const sx of [-1, 1]) { const sw = new THREE.Mesh(new THREE.BoxGeometry(4, .15, 240), painted(sidewalkTex())); sw.position.set(sx * 7.25, .075, 0); g.add(sw); }
  const R = rng(17), cols = ['#c8b8a0', '#9aa4b8', '#b89a8a', '#d8d0c0', '#8a9aa0', '#c0a8b8'];
  for (const sx of [-1, 1]) for (let z = -110; z < 110;) {
    const w = 10 + R() * 8, d = 8 + R() * 10, h = 25 + R() * R() * 60, col = cols[Math.floor(R() * cols.length)];
    const tex = facadeTex(col, Math.floor(R() * 999)); tex.repeat.set(w / 8, h / 16);
    const b = box(g, w, h, d, painted(tex), sx * (9.3 + w / 2), h / 2, z + d / 2);
    box(g, 1.4, 1.2, 1.4, flat('#8a8a90'), b.position.x + (R() - .5) * w * .5, h + .6, b.position.z);              // çatıda su deposu / klima
    if (R() < .4) { const bb = new THREE.Mesh(new THREE.PlaneGeometry(5, 2.5), new THREE.MeshBasicMaterial({ color: ['#e8604a', '#4a9ae8', '#f2c84a'][Math.floor(R() * 3)] })); bb.position.set(sx * 9.25, 8 + R() * 6, z + d / 2); bb.rotation.y = -sx * Math.PI / 2; g.add(bb); }   // yazısız reklam panosu
    z += d + .5;
  }
  // trafik ışıkları, sokak lambaları
  for (const z of [-30, 10, 50]) for (const sx of [-1, 1]) { rod(g, [sx * 5.6, 0, z], [sx * 5.6, 4.2, z], .08, flat('#3a3a40')); box(g, .3, .8, .3, flat('#2a2a2a'), sx * 5.6, 4.6, z); const red = new THREE.Mesh(new THREE.SphereGeometry(.1, 10, 8), new THREE.MeshBasicMaterial({ color: '#ff3a2a' })); red.position.set(sx * 5.6, 4.85, z + .16); g.add(red); }
  // sıkışık trafik: üç şerit dolu, renkli arabalar ve iki otobüs
  dyn.cars = []; const carCols = ['#e8e8ec', '#3a3a44', '#c8323a', '#3a6ac8', '#8a8a90', '#4a8a4a', '#d8a03a', '#f2c42a'];
  for (const lane of [-3.4, 0, 3.4]) for (let z = -90; z < 90; z += 5.4 + R() * 1.5) {
    if (lane === 0 && z > -5 && z < 11) continue;
    if (lane === 3.4 && z > -18 && z < 7) continue;                       // bizim taksinin yeri
    const isBus = R() < .07, c = isBus ? null : car(carCols[Math.floor(R() * carCols.length)], { taxi: R() < .15 });
    if (isBus) { const b = new THREE.Group(); box(b, 2.4, 2.8, 10, flat('#e8a03a'), 0, 1.7, 0); box(b, 2.42, .6, 9.6, flat('#4a6a8a'), 0, 2.3, 0); b.position.set(300 + lane, 0, z + 2); scene.add(b); dyn.cars.push(b); z += 6; continue; }
    c.position.set(300 + lane, 0, z); c.rotation.y = (R() - .5) * .06; scene.add(c); dyn.cars.push(c);
  }
  dyn.taxi = car('#f2c42a', { taxi: true, glassOpen: true }); dyn.taxi.position.set(300, 0, 0); scene.add(dyn.taxi);
  // arka sağ kapı: menteşe önde, dışa açılır (Pamuk buradan kaçar)
  dyn.door = new THREE.Group(); dyn.door.position.set(300.9, 0, -.2); scene.add(dyn.door);
  const dp = new THREE.Mesh(new THREE.BoxGeometry(.06, .5, 1.1), flat('#f2c42a')); dp.position.set(0, .55, -.55); dyn.door.add(dp);
  const dg = new THREE.Mesh(new THREE.PlaneGeometry(1.0, .44), new THREE.MeshLambertMaterial({ color: '#9ac0e0', transparent: true, opacity: .18, depthWrite: false })); dg.position.set(.035, 1.06, -.55); dg.rotation.y = Math.PI / 2; dg.layers.set(1); dyn.door.add(dg);
  // rögar: kaldırım dibinde, kapak aralık (yarım ay karanlık)
  const hole = new THREE.Mesh(new THREE.CircleGeometry(.42, 24), new THREE.MeshBasicMaterial({ color: '#0a0a10' })); hole.rotation.x = -Math.PI / 2; hole.position.set(304.4, .012, -14); scene.add(hole);
  dyn.cover = new THREE.Mesh(new THREE.CylinderGeometry(.44, .44, .04, 24), flat('#4a4a50')); dyn.cover.position.set(304.75, .03, -13.7); scene.add(dyn.cover);
  const far = new THREE.Mesh(new THREE.CylinderGeometry(160, 160, 220, 48, 1, true), vistaMat(skylineTex(), { yaw: 0, az: Math.PI * 2, el: [-.2, .7], gain: 1.05 })); far.material.side = THREE.BackSide; far.position.set(300, 50, 0); g.add(far);
  const L = new THREE.Group(); L.add(new THREE.HemisphereLight('#d8e4f8', '#9a8a7a', 2.6));
  const cab = new THREE.PointLight('#ffe2b8', 3.2, 3.5, 1.4); cab.position.set(300, 1.25, -.2); L.add(cab);
  const SUN = [.4, -.78, -.48]; dyn.cSun = V(...SUN).normalize();                 // öğleden sonra: güneş caddeye çapraz, uzun gölgeler
  const s = sun('#ffd8a0', 3.2, SUN, [300, 0, 0], { ext: 26, size: 4096 }); L.add(s); L.add(s.target); scene.add(L);
  sets.city = { g, L }; shadows(g);
}

// ---------------------------------------------------------------- KANAL (x = 500): tuğla kemer, su kanalı, yan yürüme yolları, borular
function brickTex(base = '#f2eee6') {
  const [c, g] = cnv(512, 512), R = rng(33); g.fillStyle = '#c8c0b4'; g.fillRect(0, 0, 512, 512);
  for (let y = 0; y < 512; y += 32) for (let x = -64; x < 512; x += 64) { g.fillStyle = sh(base, .75 + R() * .4); g.fillRect(x + ((y / 32) % 2) * 32 + 3, y + 3, 58, 26); }
  g.globalAlpha = .12; for (let i = 0; i < 50; i++) { g.fillStyle = R() > .5 ? '#7aa8a0' : '#b8a890'; g.beginPath(); g.ellipse(R() * 512, 300 + R() * 212, 8 + R() * 30, 20 + R() * 60, 0, 0, 6.29); g.fill(); } g.globalAlpha = 1;   // nem lekeleri, alt kısım
  return tx(c, [6, 3]);
}
function waterTex() { const [c, g] = cnv(256, 512); g.fillStyle = '#6aa8a4'; g.fillRect(0, 0, 256, 512); g.strokeStyle = 'rgba(160,220,210,.35)'; g.lineWidth = 3; const R = rng(4); for (let i = 0; i < 60; i++) { const x = R() * 256, y = R() * 512; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + 10, y + 6, x + 22, y); g.stroke(); } return tx(c, [1, 8]); }
function buildSewer(scene) {
  const g = new THREE.Group(); g.position.x = 500; scene.add(g);
  const tun = new THREE.Mesh(new THREE.CylinderGeometry(3.2, 3.2, 44, 32, 1, true, 0, Math.PI), painted(brickTex(), { side: THREE.BackSide }));
  tun.rotation.z = Math.PI / 2; tun.rotation.y = Math.PI / 2; tun.position.set(0, 1.2, -6); g.add(tun);
  for (const sx of [-1, 1]) { const w = new THREE.Mesh(new THREE.BoxGeometry(1.6, 1.25, 44), painted(brickTex('#d8d0c4'))); w.position.set(sx * 2.4, .6, -6); g.add(w); }   // yan yürüme yolları
  dyn.water = waterTex(); const wat = new THREE.Mesh(new THREE.PlaneGeometry(3.2, 44), new THREE.MeshLambertMaterial({ map: dyn.water, color: '#7ab0a8' })); wat.rotation.x = -Math.PI / 2; wat.position.set(0, .2, -6); g.add(wat);
  for (const [sx, y, r] of [[-1, 2.6, .18], [-1, 2.15, .1], [1, 2.4, .14]]) { const p = new THREE.Mesh(new THREE.CylinderGeometry(r, r, 44, 12), flat(sx < 0 ? '#6a7a6a' : '#8a6a4a')); p.rotation.x = Math.PI / 2; p.position.set(sx * 2.7, y, -6); g.add(p); }
  for (let z = 12; z > -26; z -= 5) { box(g, .4, .4, .4, flat('#5a5a60'), -2.95, 2.7, z); }                          // boru kelepçeleri
  // duvar lambaları: sıcak, aralıklı; arada karanlık kalır
  const L = new THREE.Group(); L.add(new THREE.HemisphereLight('#f4fbfa', '#c8c0b0', 3.4));
  for (let z = 10; z > -24; z -= 7) { const l = new THREE.PointLight('#ffc070', 9, 11, 1.5); l.position.set(500 + 2.9, 2.6, z); L.add(l); const b = new THREE.Mesh(new THREE.SphereGeometry(.12, 10, 8), new THREE.MeshBasicMaterial({ color: '#ffe0a0' })); b.position.set(2.9, 2.6, z); g.add(b); }
  // rögar ağzı: tavandan iniş borusu ve merdiven (yukarıdan ışık sızar)
  
  for (let y = 1.4; y < 4; y += .3) rod(g, [1.25, y, 10.3], [1.95, y, 10.3], .025, flat('#8a8a90'));
  const shaft = new THREE.SpotLight('#ffffff', 14, 8, .5, .6); shaft.position.set(501.6, 6, 10); shaft.target.position.set(501.6, 1.2, 10); L.add(shaft); L.add(shaft.target);
  // kanalın sonu: büyük ahşap çift kapı; ardından sıcak ışık
  box(g, 6.4, 6, .3, painted(brickTex()), 0, 3, -26);
  dyn.doors = [-1, 1].map(sx => { const p = new THREE.Group(); p.position.set(sx * 1.2, 1.25, -25.8); g.add(p); box(p, 1.2, 2.6, .12, flat('#6a3a24'), -sx * .6, 1.3, 0); box(p, .1, .1, .14, flat('#d8b44a'), -sx * 1.05, 1.3, 0); return p; });
  const behind = new THREE.Mesh(new THREE.PlaneGeometry(2.4, 2.6), new THREE.MeshBasicMaterial({ color: '#ffd28a' })); behind.position.set(0, 2.55, -25.95); g.add(behind);
  scene.add(L); sets.sewer = { g, L }; shadows(g);
}
// ---------------------------------------------------------------- SALON (x = 700): yer altı dövüş salonu
function woodTex() { const [c, g] = cnv(512, 512), R = rng(8); g.fillStyle = '#d8b88a'; g.fillRect(0, 0, 512, 512); for (let x = 0; x < 512; x += 64) { g.fillStyle = sh('#d8b88a', .85 + R() * .3); g.fillRect(x + 2, 0, 60, 512); g.strokeStyle = 'rgba(60,30,10,.25)'; g.lineWidth = 2; for (let k = 0; k < 6; k++) { g.beginPath(); g.moveTo(x + 8 + k * 9, 0); g.bezierCurveTo(x + 14 + k * 9, 160, x + 2 + k * 9, 340, x + 10 + k * 9, 512); g.stroke(); } } return tx(c, [6, 6]); }
function caveTex() { const [c, g] = cnv(1024, 512); g.fillStyle = '#e8dcc8'; g.fillRect(0, 0, 1024, 512); dab(g, 1024, 512, '#e8dcc8', 500, 40, .12, 21); return tx(c, [4, 1]); }
function bannerTex(col) { const [c, g] = cnv(128, 384); g.fillStyle = col; g.fillRect(0, 0, 128, 384); g.strokeStyle = '#e8c24a'; g.lineWidth = 6; g.strokeRect(8, 8, 112, 368); g.beginPath(); g.arc(64, 150, 34, 0, 6.29); g.stroke(); g.beginPath(); g.moveTo(64, 116); g.lineTo(64, 184); g.stroke(); return tx(c); }
function matTex() { const [c, g] = cnv(1024, 1024); g.fillStyle = '#cdbf9e'; g.fillRect(0, 0, 1024, 1024); g.strokeStyle = '#b8a888'; g.lineWidth = 4; for (let i = 0; i <= 1024; i += 128) { g.beginPath(); g.moveTo(i, 0); g.lineTo(i, 1024); g.stroke(); } g.strokeStyle = '#c8323a'; g.lineWidth = 34; g.beginPath(); g.arc(512, 512, 470, 0, 6.29); g.stroke(); g.lineWidth = 10; g.beginPath(); g.arc(512, 512, 120, 0, 6.29); g.stroke(); return tx(c); }
function buildDojo(scene) {
  const g = new THREE.Group(); g.position.x = 700; scene.add(g);
  const fl = new THREE.Mesh(new THREE.PlaneGeometry(40, 40), painted(woodTex())); fl.rotation.x = -Math.PI / 2; g.add(fl);
  const mat = new THREE.Mesh(new THREE.CircleGeometry(5, 48), painted(matTex())); mat.rotation.x = -Math.PI / 2; mat.position.y = .02; g.add(mat);
  const wall = new THREE.Mesh(new THREE.CylinderGeometry(15, 15, 12, 40, 1, true), painted(caveTex(), { side: THREE.BackSide })); wall.position.y = 6; g.add(wall);
  const roof = new THREE.Mesh(new THREE.RingGeometry(3, 15, 40), flat('#efe6d6', { side: THREE.DoubleSide })); roof.rotation.x = Math.PI / 2; roof.position.y = 12; g.add(roof);
  // seyirci basamağı: arka halka yükseltilmiş
  const step = new THREE.Mesh(new THREE.RingGeometry(7.2, 10, 48), flat('#c8a878', { side: THREE.DoubleSide })); step.rotation.x = -Math.PI / 2; step.position.y = .5; g.add(step);
  const riser = new THREE.Mesh(new THREE.CylinderGeometry(7.2, 7.2, .5, 48, 1, true), flat('#b8946a', { side: THREE.DoubleSide })); riser.position.y = .25; g.add(riser);
  // ustanın platformu (arka), arkasında gong ve sancaklar
  box(g, 3, .9, 2, flat('#4a2a1a'), 0, .45, -8.2); box(g, 3.1, .06, 2.1, flat('#c8323a'), 0, .92, -8.2);
  dyn.gong = new THREE.Group(); dyn.gong.position.set(2.2, 0, -9); g.add(dyn.gong);
  rod(dyn.gong, [-.8, 0, 0], [-.8, 2.6, 0], .06, flat('#3a2418')); rod(dyn.gong, [.8, 0, 0], [.8, 2.6, 0], .06, flat('#3a2418')); rod(dyn.gong, [-.9, 2.6, 0], [.9, 2.6, 0], .07, flat('#3a2418'));
  const disc = new THREE.Mesh(new THREE.CylinderGeometry(.62, .62, .06, 32), flat('#c89a3a')); disc.rotation.x = Math.PI / 2; disc.position.set(0, 1.7, 0); dyn.gong.add(disc); dyn.gongDisc = disc;
  for (const x of [-4, -1.6, 1.6, 4]) { const b = new THREE.Mesh(new THREE.PlaneGeometry(1, 3), new THREE.MeshLambertMaterial({ map: bannerTex(x % 3 ? '#a8242c' : '#24222a'), side: THREE.DoubleSide })); b.position.set(x, 5, -13.6); g.add(b); }
  // antrenman kuklaları (tahta gövde + kollar), parşömen rafı
  dyn.dummies = [[-6, -3], [6, -3.5], [-5.5, 4]].map(([x, z]) => { const d = new THREE.Group(); d.position.set(x, .5, z); g.add(d); const b = new THREE.Mesh(new THREE.CylinderGeometry(.22, .25, 1.8, 12), flat('#8a5a32')); b.position.y = .9; d.add(b); for (const [y, r] of [[1.3, 0], [.9, 1.6], [1.1, 3.4]]) { const a = new THREE.Mesh(new THREE.CylinderGeometry(.05, .05, .7, 8), flat('#6a4224')); a.rotation.z = Math.PI / 2; a.rotation.y = r; a.position.y = y; d.add(a); } return d; });
  box(g, 1.6, 1.4, .4, flat('#5a3a22'), -3.8, 1.2, -8.6);
  dyn.scrolls = []; for (let i = 0; i < 6; i++) { const s = new THREE.Mesh(new THREE.CylinderGeometry(.05, .05, .5, 10), flat('#f2e6c8')); s.rotation.z = Math.PI / 2; s.position.set(-4.3 + (i % 3) * .5, 1.1 + Math.floor(i / 3) * .4, -8.4); s.userData.home = s.position.clone(); g.add(s); dyn.scrolls.push(s); }
  // kırmızı kâğıt fenerler (tavandan), meşaleler
  const L = new THREE.Group(); L.add(new THREE.HemisphereLight('#fff6e8', '#d8c0a0', 2.8));
  const sky = new THREE.Mesh(new THREE.CircleGeometry(3, 32), new THREE.MeshBasicMaterial({ color: '#eaf6ff' })); sky.rotation.x = Math.PI / 2; sky.position.set(700, 11.98, 0); scene.add(sky); L.add(sky);
  for (let i = 0; i < 14; i++) { const a = i / 14 * Math.PI * 2, r = 6 + (i % 2) * 2.5; const lan = new THREE.Mesh(new THREE.SphereGeometry(.32, 14, 10), new THREE.MeshBasicMaterial({ color: '#ff6a4a' })); lan.scale.y = 1.25; lan.position.set(Math.cos(a) * r, 4.2 + (i % 3) * .5, Math.sin(a) * r); g.add(lan); rod(g, [lan.position.x, lan.position.y + .4, lan.position.z], [lan.position.x, 12, lan.position.z], .01, flat('#2a2a2a')); }
  for (const [x, z] of [[-1.4, -7.3], [1.4, -7.3]]) { const t = new THREE.PointLight('#ff9a4a', 6, 8, 1.5); t.position.set(700 + x, 2.2, z); L.add(t); const f = new THREE.Mesh(new THREE.ConeGeometry(.12, .4, 10), new THREE.MeshBasicMaterial({ color: '#ffc060' })); f.position.set(x, 2.1, z); g.add(f); rod(g, [x, 0, z], [x, 1.9, z], .05, flat('#3a2418')); }
  // anahtar ışık: tavandaki açıklıktan minderin üstüne inen beyaz ışık (sahne ortadadır)
  const key = new THREE.SpotLight('#fff8ec', 22, 26, .75, .7, 1.1); key.position.set(700, 11, 2); key.target.position.set(700, 0, 0); key.castShadow = true; key.shadow.mapSize.set(2048, 2048); L.add(key); L.add(key.target);
  dyn.dKey = V(0, -1, -.15).normalize();
  scene.add(L); sets.dojo = { g, L }; shadows(g);
}
// fare: küçük gri gövde, pembe kulaklar, ince kuyruk (3D)
function mouse() { const m = new THREE.Group(); const b = new THREE.Mesh(new THREE.SphereGeometry(.07, 12, 10), flat('#9a9aa4')); b.scale.set(1, .8, 1.5); b.position.y = .06; m.add(b); const h = new THREE.Mesh(new THREE.SphereGeometry(.045, 10, 8), flat('#a4a4ae')); h.position.set(0, .08, .1); m.add(h); for (const sx of [-1, 1]) { const e = new THREE.Mesh(new THREE.SphereGeometry(.028, 8, 6), flat('#f2a0b0')); e.scale.z = .4; e.position.set(sx * .035, .13, .09); m.add(e); } const tl = rod(m, [0, .05, -.1], [0, .03, -.3], .006, flat('#e8a0a8')); m.traverse(o => { if (o.isMesh) o.castShadow = true; }); return m; }
// ninja kopyaları: temel kartın malzemesini paylaşan ek kartlar (aynı çizim, farklı yer)
function cloneOf(toon, scene) { const m = new THREE.Mesh(toon.mesh.geometry, toon.mat); m.layers.set(1); scene.add(m); return m; }
function placeClone(m, x, y, z, cam) { m.position.set(x, y, z); m.rotation.set(0, Math.atan2(cam.position.x - x, cam.position.z - z), 0); m.visible = true; }

// ---------------------------------------------------------------- ARKA SOKAK + BİNA + ÇATI (x = 900)
// Ana bina 5 katlı, mahallenin en yükseği (15 m); ön cephede demir yangın merdiveni (kat sahanlıkları y=3,6,9,12).
// Merdiven kolları zikzak: çift kol x −2,6 → +2,6, tek kol +2,6 → −2,6. Beşinci kol çatıya (parapet boşluğu x≈2,6) çıkar.
const BX = 900, FZ = 1.0, SZ = 1.85;                                     // ön cephe z, merdiven kolu z
function bldTex(base, floors, cols, seed) {
  const [c, g] = cnv(512, 768), R = rng(seed); g.fillStyle = sh(base, .8); g.fillRect(0, 0, 512, 768);
  for (let y = 0; y < 768; y += 12) for (let x = -24; x < 512; x += 24) { g.fillStyle = sh(base, .85 + R() * .3); g.fillRect(x + ((y / 12) % 2) * 12 + 1, y + 1, 22, 10); }
  const fh = 768 / floors;
  for (let f = 0; f < floors; f++) for (let k = 0; k < cols; k++) {
    const x = (k + .5) * 512 / cols - 34, y = f * fh + fh * .22;
    g.fillStyle = '#e8e0d0'; g.fillRect(x - 6, y - 6, 80, fh * .58 + 12);                  // pervaz
    g.fillStyle = R() < .25 ? '#ffd890' : '#8ab0d0'; g.fillRect(x, y, 68, fh * .58);
    g.fillStyle = 'rgba(255,255,255,.35)'; g.fillRect(x, y, 68, 8); g.fillStyle = '#e8e0d0'; g.fillRect(x + 31, y, 6, fh * .58);
  }
  return tx(c);
}
function roofTex() { const [c, g] = cnv(512, 512); g.fillStyle = '#d6d0c6'; g.fillRect(0, 0, 512, 512); dab(g, 512, 512, '#d6d0c6', 400, 14, .12, 44); return tx(c, [3, 3]); }
function alleyTex() { const [c, g] = cnv(512, 512); g.fillStyle = '#9a969a'; g.fillRect(0, 0, 512, 512); dab(g, 512, 512, '#9a969a', 500, 20, .18, 45); g.strokeStyle = '#7a767a'; g.lineWidth = 3; for (let i = 0; i <= 512; i += 128) { g.beginPath(); g.moveTo(i, 0); g.lineTo(i, 512); g.stroke(); } return tx(c, [6, 8]); }
const STAIR = i => i % 2 ? [2.6, -2.6] : [-2.6, 2.6];                     // i. kolun x başı ve sonu
function climb(u) {                                                       // u: 0..5 (kol sayısı) → dünya konumu (ayak)
  u = Math.max(0, Math.min(5, u)); const i = Math.min(4, Math.floor(u)), f = u - i, [a, b] = STAIR(i);
  return [BX + a + (b - a) * f, 3 * i + 3 * f, SZ];
}
function buildRoofSet(scene) {
  const g = new THREE.Group(); g.position.x = BX; scene.add(g);
  const gr = new THREE.Mesh(new THREE.PlaneGeometry(80, 80), painted(alleyTex())); gr.rotation.x = -Math.PI / 2; g.add(gr);
  // ana bina (sıcak tuğla) ve yanları (daha alçak): çatıdan bakınca hepsinin üstü görünür
  const main = box(g, 10, 15, 8, painted(bldTex('#c8826a', 5, 4, 51)), 0, 7.5, -3);
  box(g, 10.2, .25, 8.2, flat('#e8e0d0'), 0, 15, -3);                                                       // korniş
  const rf = new THREE.Mesh(new THREE.PlaneGeometry(9.6, 7.6), painted(roofTex())); rf.rotation.x = -Math.PI / 2; rf.position.set(0, 15.13, -3); g.add(rf);
  const par = flat('#e0d6c4');
  box(g, 10, .55, .25, par, 0, 15.4, -6.9); box(g, .25, .55, 8, par, -4.9, 15.4, -3); box(g, .25, .55, 8, par, 4.9, 15.4, -3);
  box(g, 7.3, .55, .25, par, -1.35, 15.4, .9); box(g, 1.6, .55, .25, par, 4.1, 15.4, .9);                   // ön parapet; x 2,0–3,3 arası boşluk
  // çatı eşyaları: su deposu, merdiven kulübesi (kapılı), havalandırma, anten, ip üstünde çamaşır
  const tank = new THREE.Mesh(new THREE.CylinderGeometry(1, 1, 1.8, 20), flat('#a8b0b8')); tank.position.set(-3, 17.2, -5); g.add(tank);
  for (const [x, z] of [[-3.6, -5.6], [-2.4, -5.6], [-3.6, -4.4], [-2.4, -4.4]]) rod(g, [x, 15.1, z], [x, 16.3, z], .05, flat('#5a5a62'));
  box(g, 2.2, 2.6, 2.2, flat('#d8ccb8'), 2.8, 16.4, -5.4); dyn.hutDoor = box(g, .9, 1.9, .06, flat('#6a4a34'), 2.8, 16.1, -4.27);
  box(g, 1.2, .8, 1, flat('#9aa0a8'), -.6, 15.5, -2.2); rod(g, [-4, 15.1, -6.4], [-4, 19.5, -6.4], .04, flat('#6a6a72')); rod(g, [-4.5, 18.8, -6.4], [-3.5, 18.8, -6.4], .03, flat('#6a6a72'));
  // yangın merdiveni: sahanlıklar, korkuluk, zikzak kollar
  const iron = flat('#3a3a44');
  for (const y of [3, 6, 9, 12]) {
    box(g, 6.6, .08, 1.5, iron, 0, y - .04, FZ + .75);
    rod(g, [-3.3, y + 1, FZ + 1.5], [3.3, y + 1, FZ + 1.5], .025, iron); rod(g, [-3.3, y + 1, FZ], [-3.3, y + 1, FZ + 1.5], .025, iron); rod(g, [3.3, y + 1, FZ], [3.3, y + 1, FZ + 1.5], .025, iron);
    for (let x = -3.3; x <= 3.31; x += .55) rod(g, [x, y, FZ + 1.5], [x, y + 1, FZ + 1.5], .012, iron);
    for (const sx of [-1, 1]) rod(g, [sx * 3.3, y - .05, FZ + 1.5], [sx * 3.3, y - 1.4, FZ + .02], .03, iron);                    // dirsek
  }
  for (let i = 0; i < 5; i++) {
    const [a, b] = STAIR(i), y0 = 3 * i, A = V(a, y0, SZ), B = V(b, y0 + 3, SZ), L = A.distanceTo(B);
    const s = new THREE.Mesh(new THREE.BoxGeometry(L, .06, .7), iron); s.position.copy(A).add(B).multiplyScalar(.5); s.rotation.z = Math.atan2(3, b - a); g.add(s);
    for (let k = 1; k < 12; k++) { const p = A.clone().lerp(B, k / 12); box(g, .1, .05, .7, iron, p.x, p.y + .04, SZ); }
    rod(g, [a, y0 + .9, SZ + .36], [b, y0 + 3.9, SZ + .36], .02, iron);
  }
  // karşı bina, yan binalar (daha alçak), çamaşır ipi (komik: bir ninja takılı kalır)
  const opp = box(g, 18, 12, 8, painted(bldTex('#b8a48a', 4, 6, 52)), 0, 6, 14);
  box(g, 7.2, 10, 8, painted(bldTex('#a8b4b8', 3, 3, 53)), -8.8, 5, -3); box(g, 7.2, 11.5, 8, painted(bldTex('#c8b490', 4, 3, 54)), 8.8, 5.75, -3);
  rod(g, [-4.6, 7.6, FZ], [-4.6, 7.6, 10], .012, flat('#f2f2f2'));
  [['#e86a5a', 3], ['#5a9ae8', 4.4], ['#f2d24a', 6.2], ['#ffffff', 7.6]].forEach(([c, z]) => { const cl = new THREE.Mesh(new THREE.PlaneGeometry(.7, .9), new THREE.MeshLambertMaterial({ color: c, side: THREE.DoubleSide })); cl.position.set(-4.6, 7.15, z); cl.rotation.y = Math.PI / 2; g.add(cl); });
  // çöp konteyneri, kasalar, kedi kabı: sokak dolu görünsün
  box(g, 2, 1.3, 1.2, flat('#3a7a4a'), 5.5, .65, 4.2); box(g, .6, .5, .6, flat('#b8945a'), 4, .25, 5); box(g, .6, .5, .6, flat('#a8844a'), 4.2, .75, 5.1);
  // uzak ve orta mahalle: çatıdan aşağı bakınca alçak binalar, onların ardında puslu silüet
  const R = rng(61), cols = ['#c8b8a0', '#9aa4b8', '#b89a8a', '#d8d0c0', '#a0a8a0', '#c0a8b8'];
  for (let k = 0; k < 46; k++) {
    const a = R() * Math.PI * 2, r = 22 + R() * 40, w = 6 + R() * 8, d = 6 + R() * 8, h = 5 + R() * 9, x = Math.cos(a) * r, z = Math.sin(a) * r - 6;
    if (z > 6 && Math.abs(x) < 14) continue;
    const t = facadeTex(cols[Math.floor(R() * cols.length)], Math.floor(R() * 999)); t.repeat.set(w / 8, h / 16); box(g, w, h, d, painted(t), x, h / 2, z);
  }
  const far = new THREE.Mesh(new THREE.CylinderGeometry(170, 170, 900, 48, 1, true), vistaMat(skylineTex(), { yaw: 1.3, az: Math.PI * 2, el: [-.15, .75], gain: 1.05 })); far.material.side = THREE.BackSide; far.position.set(0, 40, 0); g.add(far);
  const L = new THREE.Group(); L.add(new THREE.HemisphereLight('#e4eefc', '#b8a890', 2.5));
  const SUN = [-.3, -.75, -.6]; dyn.rSun = V(...SUN).normalize();
  const s = sun('#ffe2b4', 3.4, SUN, [BX, 7, -1], { ext: 22, size: 4096, far: 160 }); L.add(s); L.add(s.target); scene.add(L);
  sets.roof = { g, L }; shadows(g);
}
// yolcu uçağı: beyaz gövde, mavi şerit, kanatlar, kuyruk; yazı ve logo yok. Arkasında beyaz iz.
function airliner(scene) {
  const p = new THREE.Group(), w = flat('#f6f6f8'), b = flat('#3a6ab8');
  const f = new THREE.Mesh(new THREE.CylinderGeometry(2.2, 2.2, 34, 20), w); f.rotation.z = Math.PI / 2; p.add(f);
  const n = new THREE.Mesh(new THREE.SphereGeometry(2.2, 20, 14), w); n.scale.x = 1.8; n.position.x = -17; p.add(n);
  const tc = new THREE.Mesh(new THREE.ConeGeometry(2.2, 7, 20), w); tc.rotation.z = -Math.PI / 2; tc.position.x = 20.5; p.add(tc);
  box(p, 34.2, .5, .3, b, 0, -.3, 2.2); box(p, 34.2, .5, .3, b, 0, -.3, -2.2);
  box(p, 8, .35, 40, w, 1.5, -.6, 0); box(p, 4, .25, 14, w, 20, .6, 0); box(p, 5, 7, .35, b, 20.5, 3.8, 0);
  for (const z of [-7, 7]) { const e = new THREE.Mesh(new THREE.CylinderGeometry(1, 1, 4, 14), flat('#c8ccd4')); e.rotation.z = Math.PI / 2; e.position.set(-1, -1.8, z); p.add(e); }
  p.traverse(o => { if (o.isMesh && o.material.emissive) { o.material = o.material.clone(); o.material.emissive.set(o.material.color).multiplyScalar(.45); } }); scene.add(p); dyn.plane = p;
  dyn.trail = new THREE.Mesh(new THREE.BoxGeometry(1, 1.4, 1.4), new THREE.MeshBasicMaterial({ color: '#ffffff', transparent: true, opacity: .75, depthWrite: false })); scene.add(dyn.trail);
}
const PL0 = V(BX + 300, 78, -70), PL1 = V(BX - 320, 78, -20);           // uçağın yolu: sağdan sola, çatının üstünden geçer

// ---------------------------------------------------------------- kamera
function cameraPath() {
  const k = [
    // P01 SALON: fare platformdan atlar, kapıya koşar; alçak yan takip (−x tarafı, hareket ekranda soldan sağa)
    { t: 0, pos: [701.8, 2.6, 4.2], look: [700, .3, -3], fov: 58, creep: .2 },
    { t: P(1, .96), dur: P(1, .96) - .35, pos: [702.8, 4.6, 8.8], look: [700.2, .3, 4], fov: 58, creep: .15, drift: .12 },
    // P02 usta: alçak açı, emir; sonra geniş: kırmızı dalga kalkar
    { t: PS(2) - .05, dur: .3, move: 'whip', pos: [700.3, 1.1, -5.4], look: [700, 2.25, -8.2], fov: 46, creep: .3 },
    { t: P(2, .9), dur: .3, move: 'whip', pos: [704.2, 3.4, 9.5], look: [700, 1, 2], fov: 58, creep: .2 },
    // P03 KANAL: koşanların önünde geri geri giden alçak kamera; arkada kırmızı dalga
    { t: PS(3) + .05, dur: .3, move: 'whip', pos: [500.35, 1.75, -8.6], look: [501.5, 1.45, -13], fov: 58, creep: .15 },
    { t: PE(3) + .2, dur: PE(3) - PS(3) + .1, pos: [500.35, 1.8, 6.2], look: [501.5, 1.45, 1.6], fov: 58, creep: .15 },
    // P04 merdiven: aşağıdan boşluğa; sonra caddede tepeden rögar
    { t: PS(4) + .05, dur: .3, move: 'whip', pos: [500.6, 1.5, 7.2], look: [501.6, 2.9, 10.2], fov: 60, creep: .25 },
    { t: P(4, .45), dur: .32, move: 'whip', pos: [306.2, 3.8, -10.8], look: [304.0, .2, -14.6], fov: 58, creep: .2 },
    { t: PE(4) + .3, dur: PE(4) + .3 - P(4, .45) - .3, pos: [308.4, 2.6, -12.4], look: [305.6, .6, -18], fov: 56, creep: .15 },
    // P05 ARKA SOKAK: geniş kuruluş, bina ve yangın merdiveni (hafif aşağıdan)
    { t: PS(5) + .05, dur: .32, move: 'whip', pos: [904.2, 1.6, 9.5], look: [899.4, 3.2, 1.2], fov: 64, creep: .2 },
    // P06 vinç: Pumpkin'le birlikte yükselir (yan zikzak)
    { t: PS(6), dur: .5, pos: [903.4, 2.4, 9.3], look: [899.8, 1.6, 1.6], fov: 60, creep: .1 },
    { t: P(6, .2), dur: P(6, .2) - PS(6) - .05, pos: [903.4, 4.4, 9.3], look: [900, 3.4, 1.6], fov: 60, creep: .1 },
    { t: P(6, .45), dur: P(6, .45) - P(6, .2) - .05, pos: [903.2, 7.4, 9.3], look: [900, 6.3, 1.6], fov: 60, creep: .1 },
    { t: P(6, .95), dur: P(6, .95) - P(6, .45) - .05, pos: [903.6, 16.2, 7.6], look: [901.6, 15.0, 1.0], fov: 56, creep: .1 },
    // P07 ÇATI: Pumpkin'in arkasından; kenarda fare
    { t: PS(7) + .05, dur: .3, move: 'whip', pos: [899.6, 16.9, -4.6], look: [903.6, 15.6, .4], fov: 54, creep: .25 },
    // P08 baş dönmesi: kamera geri çekilirken daralır (vertigo); aşağıda sokak uzar
    { t: PS(8) + .05, dur: .3, move: 'whip', pos: [900.9, 16.3, -1.3], look: [904.3, 15.3, .9], fov: 62, creep: 0 },
    { t: PE(8) + .3, dur: PE(8) + .3 - PS(8) - .1, pos: [897.7, 17.2, -3.3], look: [904.3, 15.3, .9], fov: 28, creep: 0 },
    // P09 alçak açı, gökyüzü: uçak geçer, herkes aynı anda yukarı bakar
    { t: PS(9) + .05, dur: .3, move: 'whip', pos: [900.2, 15.4, .4], look: [902.6, 19.5, -7], fov: 64, creep: .15 },
    // P10 vinç: geniş, yükselir; çatı küçülür, uçak uzaklaşır
    { t: PS(10) + .05, dur: .32, move: 'whip', pos: [906.2, 18.6, 5.4], look: [902, 15.4, -2.4], fov: 54, creep: .1 },
    { t: DUR, dur: DUR - PS(10) - .4, pos: [911, 29, 15], look: [900, 19, -8], fov: 50, creep: .1 },
  ];
  const cp = new CamPath(k, { fps: FPS });
  cp.kick(P(2, .3), .5); cp.kick(P(4, .5), .4);
  return cp;
}

// ---------------------------------------------------------------- SETUP
let dyn2 = {};
export async function setup(ctx) {
  C = ctx;
  EN = ctx.words.some(w => /mouse|roof|plane/i.test(w.word));
  for (const w of ctx.words) { const p = PT[w.part] ||= { s: w.start, e: w.end }; p.s = Math.min(p.s, w.start); p.e = Math.max(p.e, w.end); }
  DUR = Math.ceil((ctx.words[ctx.words.length - 1].end + 2.4) * FPS) / FPS;
  const { scene } = ctx; scene.background = new THREE.Color('#eaf0f6');
  buildCity(scene); buildSewer(scene); buildDojo(scene); buildRoofSet(scene); airliner(scene);
  for (const n of Object.keys(LOOK)) cast[n] = new Toon(LOOK[n], scene);
  ninjas = NINJAS.map(l => new Toon(l, scene));
  dyn.ring = []; for (let i = 0; i < 48; i++) { const outer = i % 2, a = i / 48 * Math.PI * 2 + outer * .07, r = outer ? 8.4 : 5.6; if (Math.sin(a) < -.75 && !outer) continue; if (Math.sin(a) * r < -5 && Math.abs(Math.cos(a) * r) < 3.8) continue; dyn.ring.push({ a, r, y: outer ? .5 : 0, base: i % 12 }); }
  clones = dyn.ring.map(p => cloneOf(ninjas[p.base], scene));
  dyn.carrier = carrier(); scene.add(dyn.carrier); dyn.mouse = mouse(); dyn.mouse.scale.setScalar(1.7); scene.add(dyn.mouse);
  dyn.cam = cameraPath();
  const cue = (t, type, extra = {}) => CUES.push({ t: +t.toFixed(3), type, ...extra });
  cue(PS(3) - .05, 'whoosh'); cue(PS(5) - .05, 'whoosh'); cue(PS(9) - .05, 'whoosh');
  cue(0, 'hall', { dur: PS(3) }); cue(.15, 'squeak'); cue(P(1, .3), 'meow'); cue(P(1, .45), 'steps', { dur: PE(1) - P(1, .45) + .3 });
  cue(PS(2) - .1, 'boom'); cue(P(2, .85), 'hah'); cue(P(2, .95), 'hah'); cue(P(2, .9), 'stampede', { dur: PS(3) + 1 - P(2, .9) });
  cue(PS(3), 'drips', { dur: P(4, .45) - PS(3) }); cue(PS(3), 'steps', { dur: PE(3) - PS(3) + .3 }); cue(PS(3), 'stampede', { dur: PE(3) - PS(3) + .3 });
  cue(P(3, .45), 'splash'); cue(P(3, .7), 'splash');
  cue(PS(4) + .1, 'clank', { dur: P(4, .4) - PS(4) }); cue(P(4, .48), 'clang'); cue(P(4, .45), 'traffic', { dur: PS(5) - P(4, .45) + .2 });
  for (const f of [.55, .65, .78, .86, .92, .98]) cue(P(4, f), 'pop'); cue(P(4, .7), 'horn'); cue(P(4, .9), 'horn');
  cue(PS(5), 'clank', { dur: PE(6) - PS(5) + .2 }); cue(P(6, .62), 'boing'); cue(P(6, .62), 'meow');
  cue(PS(7), 'wind', { dur: DUR - PS(7) }); cue(PS(8), 'silence', { dur: PE(8) - PS(8) + .4 }); cue(P(8, .1), 'tiptoe', { dur: PE(8) - P(8, .1) });
  cue(PS(9) - .6, 'plane', { dur: DUR - PS(9) + .6, peak: P(9, .55) - PS(9) + .6 }); cue(P(9, .4), 'whoosh2'); cue(P(10, .2), 'hah');
  cue(PE(10) + .3, 'squeak'); cue(PE(10) + .6, 'purr', { dur: 1.6 });
}

// ---------------------------------------------------------------- KARE KARE
const vis = (s, on) => { sets[s].g.visible = on; sets[s].L.visible = on; };
function camSet(cam) { const x = cam.position.x; return x > 800 ? 'roof' : x > 600 ? 'dojo' : x > 400 ? 'sewer' : 'city'; }
const COOL = '#dfe6f4', WARM = '#ffd8a0';
function walkP(t, ph = 0, sp = 9) { return { bob: -Math.abs(Math.sin(t * sp + ph)) * 12, armL: [14 + Math.sin(t * sp + ph) * 22, 8], armR: [14 - Math.sin(t * sp + ph) * 22, 8] }; }
const runP = (t, ph = 0) => ({ ...walkP(t, ph, 14), lean: 10 });
// parça parça doğrusal anahtarlar: [[t, değer], ...] → yumuşatılmış ara değer
function keys(t, K) { if (t <= K[0][0]) return K[0][1]; for (let i = 1; i < K.length; i++) if (t <= K[i][0]) return K[i - 1][1] + (K[i][1] - K[i - 1][1]) * S((t - K[i - 1][0]) / (K[i][0] - K[i - 1][0])); return K[K.length - 1][1]; }

export function frame(t, ctx) {
  const { cam } = ctx, st = dyn.cam.apply(cam, t), here = camSet(cam);
  for (const s of Object.keys(sets)) vis(s, s === here);
  for (const c of [...Object.values(cast), ...ninjas]) c.hide(); for (const m of clones) { m.visible = false; m.rotation.set(0, 0, 0); }
  C.scene.background.set(here === 'roof' ? D('#6a9ad8') : '#eaf0f6');
  dyn.carrier.visible = false; dyn.mouse.visible = false; dyn.plane.visible = dyn.trail.visible = here === 'roof';
  const env = ctx.env, talk = (a, b) => t >= a && t <= b ? flap(env, t) : 0, bl = (seed, ...sw) => blinkAt(t, seed, sw);
  const pk = cast.pumpkin, pm = cast.pamuk, mo = dyn.mouse;
  let look = { focus: 4, coc: 4, range: 5, sat: 1.15, lift: [.1, .1, .11], bloom: .8, vignette: .16, tint: [1.02, 1, .98] };
  const drawNinjas = (p) => ninjas.forEach((n, i) => { n.show(); n.place(9999, 0, 0, cam); n.draw({ blink: bl(80 + i), lit: 1, shade: '#ece6f2', rim: { color: '#ffb070', a: .45 }, ...p(i) }); });
  let pkx = 0, pky = 0, pkz = 0, sun = dyn.rSun;

  if (here === 'dojo') {
    C.scene.fog = new THREE.FogExp2('#f2e8da', .02); sun = dyn.dKey;
    const charge = ramp(t, P(2, .85), PS(3));
    drawNinjas(i => ({ expr: 'angry', brow: -1, look: t < PS(2) ? Math.sin(t * 2 + i) * .4 : .5, lookY: .1, ...(charge > 0 ? runP(t, i) : {}), armL: t >= P(2, .8) ? [150, 30] : [20, 20], armR: t >= P(2, .8) ? [150, 30] : [20, 20] }));
    dyn.ring.forEach((p, j) => { const m = clones[j], x = 700 + Math.cos(p.a) * p.r * (1 - charge * .3), z = Math.sin(p.a) * p.r * (1 - charge * .3) + charge * 5; placeClone(m, x, p.y * (1 - charge) + (t > P(2, .8) && t < P(2, .95) ? .35 : 0), z, cam); });
    const us = cast.usta; us.show(); us.place(700, .92, -8.2, cam);
    us.draw({ expr: 'angry', brow: -1, mouth: talk(PS(2), PE(2)), lookY: .2, armL: t >= PS(2) ? [40, 80] : [40, 80], armR: t >= PS(2) - .1 ? [100, 160] : [40, 80], blink: bl(90), lit: 1, shade: '#ece6f2', rim: { color: '#ffb070', a: .5 } });
    us.castFrom(dyn.dKey, true);
    // fare: platformdan atlar (yay), kapıya (z +10) koşar
    const mu = ramp(t, .15, P(1, .8)); mo.visible = true; mo.position.set(700.5 - mu * .2, mu < .08 ? .94 * (1 - mu / .08) + Math.sin(mu / .08 * Math.PI) * .3 : .02, -7.6 + mu * 17.6); mo.rotation.y = 0;
    // Pamuk: platformun arkasından fırlar, farenin peşinde
    const cu = ramp(t, P(1, .2), PE(1) + .2); pm.show(); pm.place(701.3 - cu * .4, 0, -8.6 + cu * 17.6, cam, [1, 1, 1], .75);
    pm.draw({ expr: 'focused', look: .4, bob: cu > 0 && cu < 1 ? -Math.abs(Math.sin(t * 18)) * 22 : 0, lean: cu > 0 ? 14 : 0, blink: bl(53), lit: 1, shade: '#ece6f2' }); pm.castFrom(dyn.dKey, true);
    // Pumpkin: ortadan kalkar, kafesle peşlerinden
    const pu = ramp(t, P(1, .5), PS(3)); pkx = 700 + pu * .6; pkz = pu * 9.5;
    pk.show(); pk.place(pkx, 0, pkz, cam);
    pk.draw({ ...(pu > 0 && pu < 1 ? runP(t) : {}), expr: t < P(1, .5) ? 'surprised' : 'worried', sweat: 1, mouth: talk(P(1, .5), PE(1)), look: .3, blink: bl(1), lit: 1, shade: '#ece6f2', rim: { color: '#fff0d8', a: .45 } });
    pk.castFrom(dyn.dKey, true);
    look = { ...look, focus: cam.position.distanceTo(V(700.4, .5, mo.position.z)), vignette: .12, bloom: .7, lift: [.12, .12, .12] };
  } else if (here === 'sewer') {
    C.scene.fog = new THREE.FogExp2('#e4ecea', .02); sun = V(0, -1, .2);
    dyn.water.offset.y = -t * .2;
    // koşu: yürüme yolu (x 501,7, y 1,25) boyunca kapıdan (z −24) merdivene (z 10); fare önde, Pamuk, Pumpkin, sonra kırmızı dalga
    const ru = ramp(t, PS(3) - .2, PE(3) + .3), zP = -12.6 + ru * 14.2;
    const climbM = ramp(t, PS(4) + .1, P(4, .4)), climbC = ramp(t, PS(4) + .3, P(4, .45));
    const zm = Math.min(10.1, zP + 3.4 + ramp(t, PE(3), PS(4)) * 5), zc = Math.min(9.9, zP + 1.6 + ramp(t, PE(3), PS(4)) * 6);
    mo.visible = true; mo.position.set(501.6, 1.25 + climbM * 3.3, zm); mo.rotation.set(climbM > 0 ? -1.4 : 0, 0, 0);
    pm.show(); pm.place(501.75, 1.25 + climbC * 2.6, zc, cam, [1, 1, 1], .75); pm.draw({ expr: 'focused', look: 0, lookY: climbC > 0 ? .6 : 0, bob: -Math.abs(Math.sin(t * 18)) * 20, lean: 14, blink: bl(53), lit: 1, shade: '#c8d8d8' });
    pkx = 501.7; pky = 1.25; pkz = Math.min(zP, 9.6);
    pk.show(); pk.place(pkx, pky, pkz, cam); pk.draw({ ...runP(t), expr: 'worried', sweat: 1, look: -.1, blink: bl(1), lit: 1, shade: '#c8d8d8', rim: { color: '#ffc070', a: .5 } });
    pk.castFrom(sun, true);
    drawNinjas(i => ({ ...runP(t, i * .7), expr: 'angry', brow: -1, armL: [150, 30], armR: [120, 40], look: (i % 3 - 1) * .3 }));
    // kırmızı dalga: yürüme yolunda sıra sıra, bir kısmı suda; ikisi kayıp suya düşer (komik)
    clones.slice(0, 30).forEach((m, j) => {
      const row = Math.floor(j / 3), col = j % 3, x = col === 0 ? 501.75 : col === 1 ? 500.35 : 499.0, y = col === 0 ? 1.25 : col === 1 ? .02 : 1.25;
      const z = zP - 2.6 - row * 1.25 - (j % 2) * .3; if (z < -25) return; placeClone(m, x + Math.sin(j) * .2, y, z, cam);
      if (j === 4 || j === 10) { const f = ramp(t, P(3, j === 4 ? .4 : .65), P(3, j === 4 ? .52 : .77)); m.position.y -= f * .55; m.position.x = 500.4; m.rotation.order = 'YXZ'; m.rotation.z = f * 1.2; }
    });
    look = { ...look, focus: cam.position.distanceTo(V(pkx, 1.8, pkz)), tint: [1.0, 1.01, 1.0], vignette: .14, lift: [.12, .12, .12] };
  } else if (here === 'city') {
    C.scene.fog = new THREE.FogExp2('#f0dcc4', .008); sun = dyn.cSun;
    // rögar: kapak fırlar; fare, Pamuk, Pumpkin çıkar; ardından ninjalar tek tek (palyaço arabası gibi) fırlar
    const pop = ramp(t, P(4, .47), P(4, .55)); dyn.cover.position.set(304.75 + pop * .5, .03 + Math.sin(pop * Math.PI) * .5, -13.7 + pop * .3); dyn.cover.rotation.z = pop * 2.5;
    const H = [304.4, -14], away = (t0, sp) => Math.max(0, t - t0) * sp;
    const mT = P(4, .55), cT = P(4, .64), pT = P(4, .74);
    if (t >= mT) { mo.visible = true; const d = away(mT, 5); mo.position.set(H[0] + Math.min(d, 1.9), .03 + Math.max(0, .4 - d * .8), H[1] - Math.max(0, d - 1.9)); mo.rotation.y = d < 1.9 ? Math.PI / 2 : Math.PI; }
    if (t >= cT) { const d = away(cT, 4.6); pm.show(); pm.place(H[0] + Math.min(d, 1.9), Math.max(-.5 + d * 2, 0) > 0 ? 0 : -.5 + d * 2, H[1] - Math.max(0, d - 1.9), cam, [1, 1, 1], .75); pm.draw({ expr: 'focused', bob: -Math.abs(Math.sin(t * 18)) * 20, lean: 14, look: .5, blink: bl(53), lit: 1, shade: COOL, rim: { color: WARM, a: .4 } }); pm.castFrom(sun, true); }
    if (t >= pT) { const d = away(pT, 3.4), rise = Math.min(1, d * 2.2); pkx = H[0] + Math.min(Math.max(0, d - .3), 1.9); pky = -1 + rise; pkz = H[1] - Math.max(0, d - 2.2);
      pk.show(); pk.place(pkx, pky, pkz, cam); pk.draw({ ...(rise >= 1 ? runP(t) : { armL: [150, 20], armR: [150, 20] }), expr: 'surprised', sweat: 1, look: .4, blink: bl(1), lit: 1, shade: COOL, rim: { color: WARM, a: .4 } }); pk.castFrom(sun, true); }
    drawNinjas(i => ({ ...runP(t, i), expr: 'angry', brow: -1, armL: [150, 30], armR: [150, 30] }));
    for (let j = 0; j < 9; j++) { const t0 = P(4, .82) + j * .2; if (t < t0) continue; const d = away(t0, 4), m = clones[j]; placeClone(m, H[0] + Math.min(d, 1.9), Math.min(0, -1.7 + d * 4.5) + (d < .5 ? Math.sin(d / .5 * Math.PI) * .3 : 0), H[1] - Math.max(0, d - 1.9), cam); }
    look = { ...look, focus: cam.position.distanceTo(V(H[0], .3, H[1])), tint: [1.04, 1, .95] };
  } else {
    C.scene.fog = new THREE.FogExp2('#e8eef6', .0035); sun = dyn.rSun;
    // tırmanış hızları: Pumpkin anlatıyla eş zamanlı (bir kat, iki kat, beş kat)
    const uP = keys(t, [[PS(5), -1.2], [P(5, .9), .15], [P(6, .2), 1], [P(6, .45), 2], [P(6, .95), 5]]);
    const uC = keys(t, [[PS(5) - .2, -.8], [P(5, .7), .6], [P(6, .1), 1.5], [P(6, .4), 2.7], [P(6, .8), 5]]);
    const uM = keys(t, [[PS(5) - .3, -.4], [P(5, .6), 1], [P(6, .1), 2.2], [P(6, .35), 3.5], [P(6, .65), 5]]);
    const onRoof = (u, t0, sp, tx, tz) => { const d = Math.max(0, t - t0) * sp, x0 = BX + 2.6, z0 = .3, L = Math.hypot(tx - x0, tz - z0), f = Math.min(1, d / L); return [x0 + (tx - x0) * f, 15.13, z0 + (tz - z0) * f, f < 1]; };
    const tRoof = u => { const K = u === 'P' ? P(6, .95) : u === 'C' ? P(6, .8) : P(6, .65); return K; };
    const at = (u, which, tx, tz, sp) => u < 0 ? [BX - 2.6 + u * 4, 0, SZ, true] : u < 5 ? [...climb(u), true] : onRoof(u, tRoof(which), sp, tx, tz);
    // fare: çatıda ön kenarın köşesine koşar, parapetin üstünde durur; P10'da Pamuk'un başına zıplar
    let [mx, my, mz] = at(uM, 'M', BX + 4.25, .8, 4);
    if (uM >= 5 && t >= tRoof('M') + .5) { const s = ramp(t, tRoof('M') + .4, tRoof('M') + .8); my = 15.13 + s * .55 + Math.sin(s * Math.PI) * .3; }
    // Pamuk: kenara sinsice yaklaşır (P8), P9'da yukarı bakar
    let [cx, cy, cz] = at(uC, 'C', BX + 3.6, .1, 2.6);
    const creep = ramp(t, PS(8), PE(8) + .3); if (uC >= 5) { cx = BX + 3.0 + creep * .75; cz = -.6 + creep * .9; }
    // Pumpkin: kenardan çıkar, içeri yürür; P8'de elini uzatır
    let [px, py, pz] = at(uP, 'P', BX + 1.8, -2.4, 2.2); pkx = px; pky = py; pkz = pz;
    const mHead = t >= P(10, .5);
    mo.visible = true; if (mHead) { const h = ramp(t, P(10, .5), P(10, .8)); mo.position.set(cx + (mx - cx) * (1 - h), my + (cy + .62 - my) * h + Math.sin(h * Math.PI) * .4, cz + (mz - cz) * (1 - h)); } else mo.position.set(mx, my, mz);
    mo.rotation.set(0, uM < 5 ? (Math.floor(Math.max(0, uM)) % 2 ? -Math.PI / 2 : Math.PI / 2) : Math.PI, 0);
    const up = t >= P(9, .15), point = t >= PS(10);
    pm.show(); pm.place(cx, cy, cz, cam, [1, 1, 1], .75);
    pm.draw({ expr: mHead ? 'smug' : up ? 'surprised' : t >= PS(8) ? 'focused' : 'focused', look: .3, lookY: up ? .9 : 0, bob: uC < 5 && uC > -.8 ? -Math.abs(Math.sin(t * 16)) * 16 : 0, lean: creep > 0 && creep < 1 ? 18 : uC < 5 ? 12 : 0, blink: bl(53), lit: 1, shade: COOL, rim: { color: WARM, a: .4 } }); pm.castFrom(sun, true);
    pk.show(); pk.place(px, py, pz, cam);
    pk.draw({ ...(uP < 5 ? walkP(t, 0, 12) : {}), expr: point ? 'surprised' : t >= PS(8) ? 'worried' : 'surprised', sweat: t < PS(9) ? 1 : 0, mouth: talk(PS(7), PE(7)) + talk(PS(8), PE(8)) + talk(PS(10), PE(10)) + talk(PS(5), PE(6)),
      look: up ? .2 : .5, lookY: up ? .9 : 0, armR: point ? [165, 20] : t >= PS(8) && t < PS(9) ? [95, 10] : undefined, blink: bl(1), lit: 1, shade: COOL, rim: { color: WARM, a: .4 } });
    pk.castFrom(sun, true);
    // ninjalar: merdivende Pumpkin'in arkasından; biri çamaşır ipine baş aşağı takılır; P9'da kulübe kapısından çatıya dökülür, P10'da yere yığılır
    const tired = t >= P(10, .3);
    drawNinjas(i => tired ? { expr: 'worried', look: .3, lookY: .2, armL: [10, 10], armR: [10, 10], bob: 30 } : t >= P(9, .1) ? { expr: 'surprised', lookY: .9, look: 0, armL: [20, 20], armR: [20, 20] } : { ...walkP(t, i, 12), expr: 'angry', brow: -1, armL: [130, 30], armR: [130, 30] });
    for (let j = 0; j < 10; j++) { const u = uP - 1.1 - j * .55; if (u < -1.2 || t >= PS(7)) break; const [x, y, z] = u < 0 ? [BX - 2.6 + u * 4, 0, SZ + (j % 2) * .5] : climb(u); placeClone(clones[j], x, y, z, cam); }
    if (t >= P(6, .5) && t < PS(7)) { const m = clones[20]; placeClone(m, BX - 4.6, 7.55, 5.2, cam); m.rotation.order = 'YXZ'; m.rotation.z = Math.PI + Math.sin(t * 5) * .15; }
    dyn.hutDoor.rotation.y = 0; dyn.hutDoor.position.x = 2.8 - ramp(t, P(9, .3), P(9, .45)) * .9;
    if (t >= P(9, .35)) for (let j = 0; j < 8; j++) { const d = Math.max(0, t - P(9, .35) - j * .12), f = Math.min(1, d * 1.4), x = BX + 2.8 + ((j % 4) - 1.5) * .9 * f, z = -4.0 + f * (1.2 + Math.floor(j / 4) * .9); if (d <= 0) continue; placeClone(clones[30 + j], x, 15.13, z, cam); if (tired) { clones[30 + j].rotation.order = 'YXZ'; clones[30 + j].rotation.x = -ramp(t, P(10, .3) + j * .05, P(10, .5) + j * .05) * .35; } }
    // uçak: P9 başında sağdan girer, çatının üstünden geçip sola uzaklaşır; arkasında iz
    const dt = t - P(9, .55), pu = (dt + 12) / 30, pp = V(BX + 20 - dt * 28, 52, -60 + dt * 2); dyn.plane.position.copy(pp); dyn.plane.rotation.set(0, Math.atan2(PL1.z - PL0.z, -(PL1.x - PL0.x)) * -1, 0);
    dyn.plane.visible = pu > -.05; const tl = Math.max(.01, Math.min(pu, 1) * 160); dyn.trail.scale.set(tl, 1, 1); dyn.trail.position.copy(pp).add(PL0.clone().sub(PL1).normalize().multiplyScalar(26 + tl / 2)); dyn.trail.rotation.copy(dyn.plane.rotation); dyn.trail.visible = pu > 0;
    look = { ...look, focus: cam.position.distanceTo(V(px, py + .6, pz)), tint: [1.02, 1, .98], vignette: .12, bloom: .75, lift: [.11, .11, .12] };
    if (t >= PS(8) && t < PS(9)) look = { ...look, vignette: .26 };
  }
  // kafes: Pumpkin'in elinde (koşarken de)
  const h = pk.mesh.visible ? pk.hand(-1) : null; if (h && !(here === 'roof' && t >= PS(7))) { dyn.carrier.visible = true; dyn.carrier.position.set(h.x - .05, h.y - .42, h.z + .05); dyn.carrier.rotation.set(0, .3, Math.sin(t * 9) * .08); }
  look.blur = st.moving > .15 ? 16 : 0;
  return look;
}
