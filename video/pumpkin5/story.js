// Pumpkin 5: Ninja Turnuvası — yumurta kafa stili. 4. bölümün devamı.
// Senaryo: aesun icerik/senaryolar/pumpkin_5_ninja_turnuvasi_yumurta.md (P01–P12). Zamanlar parçaya bağlı: TR ve EN aynı dosya.
// Setler: TRAFİK (x≈300, 4. bölümle aynı cadde) · KANAL (x≈500, tuğla kemerli kanalizasyon) · SALON (x≈700, yer altı dövüş salonu).
// Karakterler özgün: kırmızı giysili ninjalar, siyah giysili usta, sıradan gri fare. Bilinen hiçbir karaktere benzemez.
// Rehber: icerik/rehber/ANIMASYON_KARAKTER_REHBERI.md.
import * as THREE from 'three';
import { painted, flat, rng, D } from '/engine/src/paint.js';
import { Toon, flap, blinkAt } from '/engine/src/toon.js';
import { CamPath, smoother } from '/engine/src/camera.js';
import { glow } from '/engine/src/fx.js';
import { vistaMat } from '/engine/src/vista.js';

export const NAME = 'pumpkin-ninja';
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

// ---------------------------------------------------------------- kamera
function cameraPath() {
  const k = [
    // KANCA: kızgın ninja çemberi, ortada Pumpkin ve boş kafes (yukarıdan dönerek iner)
    { t: 0, pos: [703.5, 3.2, 6], look: [700, 1, 0], fov: 54, creep: .25, drift: .12 },
    { t: P(1, .5), dur: .3, move: 'whip', pos: [700.4, 1.0, 1.6], look: [700, .8, 0], fov: 46, creep: .3 },
    // trafik: taksi kapısı aralanır, Pamuk süzülür
    { t: PS(2) + .05, dur: .3, move: 'whip', pos: [302.6, 1.2, 1.6], look: [300.6, .9, -.5], fov: 48, creep: .25 },
    { t: P(2, .62), dur: .45, pos: [302.9, .7, -.9], look: [301.2, .4, -.4], fov: 46, creep: .3 },
    // kovalamaca: arabaların arasından, alçak takip
    { t: PS(3) - .05, dur: .3, move: 'whip', pos: [302.6, 1.3, 1.6], look: [301.7, .45, -6], fov: 60, creep: .2, drift: .2 },
    // rögar: yukarıdan aralık kapak, sonra kanalda iniş
    { t: PS(4) + .05, dur: .3, move: 'whip', pos: [306.2, 2.6, -11.2], look: [304.3, .3, -14], fov: 52, creep: .25 },
    { t: P(4, .62), dur: .3, move: 'whip', pos: [499.2, 1.9, 6.5], look: [501.4, 1.8, 10], fov: 56, creep: .2 },
    // kanal boyunca yürüyüş, sonra kapı açılır: salon görünür
    { t: PS(5) + .05, dur: .5, pos: [500.3, 1.75, 2], look: [500, 1.5, -10], fov: 52, creep: .3 },
    { t: P(5, .62), dur: P(5, .62) - PS(5) - .6, pos: [500.1, 1.7, -18], look: [500, 2.0, -26], fov: 50, creep: .3 },
    { t: P(5, .8), dur: .32, move: 'whip', pos: [700, 2.6, 11], look: [700, 1.4, 0], fov: 58, creep: .25, drift: .1 },
    // fare minderde: alçak, yakın
    { t: PS(6) - .05, dur: .3, move: 'whip', pos: [700.4, .3, 2.1], look: [699.9, .12, .9], fov: 46, creep: .3 },
    // kaos: geniş ve yüksek, sonra dövüşçülerin arasından
    { t: PS(7) + .05, dur: .3, move: 'whip', pos: [704.5, 4.2, 6.5], look: [700, .6, -.5], fov: 56, creep: .2 },
    { t: P(7, .55), dur: .4, pos: [701.6, 1.3, 2.6], look: [699.8, 1, -1.5], fov: 50, creep: .3 },
    // usta kalkar: alçak açı, platform
    { t: PS(8) - .05, dur: .3, move: 'whip', pos: [700.3, 1.1, -5.4], look: [700, 2.2, -8.2], fov: 46, creep: .3 },
    // yüz ninja aynı anda döner: Pumpkin'in arkasından çembere
    { t: PS(9) - .05, dur: .3, move: 'whip', pos: [700.9, 1.15, 1.6], look: [695.5, 1.3, -1.2], fov: 62, creep: .2 },
    // Pumpkin küçük sesle: yakın
    { t: PS(10) - .05, dur: .3, move: 'whip', pos: [700.15, .85, 1.25], look: [700, .82, 0], fov: 40, creep: .3 },
    // son: geniş vinç, ortada küçük Pumpkin
    { t: PS(11) + .05, dur: .32, move: 'whip', pos: [702, 2.6, 7], look: [700, .8, 0], fov: 54, creep: .2 },
    { t: PS(12) - .1, dur: PS(12) - PS(11) - .5, pos: [705, 9, 10], look: [700, 0, -1], fov: 58, creep: .15 },
    // ustanın kucağında Pamuk, omzunda fare
    { t: PS(12) + .15, dur: .3, move: 'whip', pos: [700.25, 2.05, -6.1], look: [700, 1.9, -8.2], fov: 42, creep: .3 },
    { t: DUR, dur: DUR - PS(12) - .5, pos: [700.3, 2.0, -6.5], look: [700, 1.95, -8.2], fov: 38, creep: .3 },
  ];
  const cp = new CamPath(k, { fps: FPS });
  cp.kick(PS(7) + .1, .7); cp.kick(P(7, .4), .5); cp.kick(PS(8) + .3, .5);
  return cp;
}

// ---------------------------------------------------------------- SETUP
export async function setup(ctx) {
  C = ctx;
  EN = ctx.words.some(w => /cat|tournament/i.test(w.word));
  for (const w of ctx.words) { const p = PT[w.part] ||= { s: w.start, e: w.end }; p.s = Math.min(p.s, w.start); p.e = Math.max(p.e, w.end); }
  DUR = Math.ceil((ctx.words[ctx.words.length - 1].end + 1.8) * FPS) / FPS;
  const { scene } = ctx; scene.background = new THREE.Color('#f2ece4');
  buildCity(scene); buildSewer(scene); buildDojo(scene);
  for (const n of Object.keys(LOOK)) cast[n] = new Toon(LOOK[n], scene);
  ninjas = NINJAS.map(l => new Toon(l, scene));
  // çember: iç halka ayakta (r 5,6), dış halka basamakta (r 8,4); 12 temel × 4 kopya
  dyn.ring = []; for (let i = 0; i < 48; i++) { const outer = i % 2, a = i / 48 * Math.PI * 2 + outer * .07, r = outer ? 8.4 : 5.6; if (Math.abs(Math.sin(a)) < .18 && Math.cos(a) > 0 && false) continue; if (Math.sin(a) < -.75 && !outer) continue; if (Math.sin(a) * r < -5 && Math.abs(Math.cos(a) * r) < 3.8) continue; dyn.ring.push({ a, r, y: outer ? .5 : 0, base: i % 12 }); }
  clones = dyn.ring.map(p => cloneOf(ninjas[p.base], scene));
  dyn.carrier = carrier(); scene.add(dyn.carrier); dyn.mouse = mouse(); dyn.mouse.scale.setScalar(1.7); scene.add(dyn.mouse);
  dyn.cam = cameraPath();
  const cue = (t, type, extra = {}) => CUES.push({ t: +t.toFixed(3), type, ...extra });
  cue(PS(2) - .05, 'whoosh'); cue(PS(5) - .05, 'whoosh'); cue(PS(7) - .05, 'whoosh');
  cue(0, 'hall', { dur: PS(2) }); cue(PS(2), 'traffic', { dur: PS(4) + .6 - PS(2) }); for (let k = PS(2) + .2; k < PS(4) + .4; k += .8 + ((k * 7) % .7)) cue(k, 'horn');
  cue(P(2, .55), 'door'); cue(P(2, .75), 'meow'); cue(PS(3), 'steps', { dur: PE(3) - PS(3) + .6 });
  cue(P(4, .2), 'clang'); cue(P(4, .55), 'rise', { dur: .4 }); cue(P(4, .7), 'splash');
  cue(P(4, .7), 'drips', { dur: P(5, .8) - P(4, .7) }); cue(P(5, .6), 'bigdoor'); cue(P(5, .8), 'hall', { dur: DUR - P(5, .8) });
  for (const f of [.82, .9, .97]) cue(P(5, f), 'hah');
  cue(PS(6) + .1, 'squeak'); cue(PS(7) + .1, 'meow'); cue(P(7, .2), 'crash'); cue(P(7, .35), 'gong'); cue(P(7, .5), 'crash'); cue(P(7, .6), 'grumble', { dur: 1.4 });
  cue(PE(7) + .1, 'silence', { dur: .8 }); cue(PS(8) - .2, 'boom'); cue(PS(9) + .05, 'whoosh2'); cue(P(9, .5), 'grumble', { dur: 1.2 });
  cue(PE(10) + .1, 'silence', { dur: .9 }); cue(PE(10) + .15, 'cricket', { dur: .9 }); cue(PS(12) + .1, 'squeak'); cue(P(12, .35), 'purr', { dur: 2 });
  for (let k = 0; k < 6; k++) cue(P(7, .55) + .1 + k * .2, 'thud'); cue(P(7, .6), 'boing'); cue(PS(8) - .3, 'slide'); cue(P(6, .3), 'tiptoe', { dur: PE(6) - P(6, .3) });
}

// ---------------------------------------------------------------- KARE KARE
const vis = (s, on) => { sets[s].g.visible = on; sets[s].L.visible = on; };
function camSet(cam) { const x = cam.position.x; return x > 600 ? 'dojo' : x > 400 ? 'sewer' : 'city'; }
const COOL = '#dfe6f4', WARM = '#ffd8a0';
function walkP(t, ph = 0, sp = 9) { return { bob: -Math.abs(Math.sin(t * sp + ph)) * 12, armL: [14 + Math.sin(t * sp + ph) * 22, 8], armR: [14 - Math.sin(t * sp + ph) * 22, 8] }; }

export function frame(t, ctx) {
  const { cam } = ctx, st = dyn.cam.apply(cam, t), here = camSet(cam);
  for (const s of Object.keys(sets)) vis(s, s === here);
  for (const c of [...Object.values(cast), ...ninjas]) c.hide(); for (const m of clones) m.visible = false;
  dyn.carrier.visible = false; dyn.mouse.visible = false;
  const env = ctx.env, talk = (a, b) => t >= a && t <= b ? flap(env, t) : 0, bl = (seed, ...sw) => blinkAt(t, seed, sw);
  const pk = cast.pumpkin, pm = cast.pamuk;
  let look = { focus: 4, coc: 4, range: 5, sat: 1.15, lift: [.1, .1, .11], bloom: .8, vignette: .2, tint: [1.02, 1, .98] };

  if (here === 'city') {
    C.scene.fog = new THREE.FogExp2('#f0dcc4', .008);
    // kapı: P2'de açılır; Pamuk kapıdan süzülür (P2 sonu), P3'te arabaların arasından koşar; Pumpkin peşinden
    const open = ramp(t, P(2, .5), P(2, .65)); dyn.door.rotation.y = open * 1.1;
    const sf = cast.sofor; sf.show(); sf.place(299.6, .45, .3, cam, [1, 1, 1], .5); sf.draw({ expr: 'neutral', look: -.3, blink: bl(60), lit: 1, shade: COOL });
    // Pamuk: kapıdan inip kaçar (kafes kucakta değil: kapak açık, kedi kafesten çıktı)
    const out = ramp(t, P(2, .66), P(2, .95)), run = ramp(t, PS(3) - .2, P(4, .45));
    let cx = 300.4 + out * .9 + run * 3.1, cz = -.6 - run * 13.3, cy = .62 * (1 - out);
    pm.show(); pm.place(cx, cy, cz, cam, [1, 1, 1], .75);
    pm.draw({ expr: run > 0 ? 'focused' : out > 0 ? 'smug' : 'neutral', blink: bl(51), look: .6, bob: run > 0 && run < 1 ? -Math.abs(Math.sin(t * 16)) * 20 : 0, lean: run > 0 ? 12 : 0, lit: 1, shade: COOL, rim: { color: WARM, a: .4 } });
    pm.castFrom(dyn.cSun, true);
    // Pumpkin: arka koltuktan çıkar, kovalar; rögara kayar
    const pOut = ramp(t, PE(2), PS(3) + .3), pRun = ramp(t, PS(3) + .2, P(4, .55));
    const px = 300.42 + pOut * 1.2 + pRun * 2.8, pz = -.45 - pRun * 13.2, py = .62 * (1 - pOut);
    pk.show(); pk.place(px, py, pz, cam, [1, 1, 1], t < PE(2) ? .65 : 1);
    pk.draw({ ...(pRun > 0 && pRun < 1 ? walkP(t, 0, 13) : {}), expr: t < P(2, .7) ? 'worried' : 'surprised', mouth: talk(PS(3), PE(3)), sweat: 1, look: .5, lean: pRun > 0 ? 8 : 0, lit: 1, shade: COOL, rim: { color: WARM, a: .4 } });
    pk.castFrom(dyn.cSun, true);
    dyn.cover.position.x = 304.75 + ramp(t, P(4, .15), P(4, .25)) * .1;
    look.focus = cam.position.distanceTo(V(px, .8, pz)); look.tint = [1.04, 1, .95];
  } else if (here === 'sewer') {
    C.scene.fog = new THREE.FogExp2('#e4ecea', .018);
    dyn.water.offset.y = -t * .2;
    // iniş: merdivenden kayar; sonra yürüme yolunda Pamuk önde, Pumpkin arkada; kapı açılır
    const land = ramp(t, P(4, .62), P(4, .9)), walk = ramp(t, PS(5), P(5, .62));
    const px = 501.6 - land * .1, py = 1.25 + (1 - land) * 2.2, pz = 10 - land * .3 - walk * 27.5;
    pk.show(); pk.place(px, py, pz, cam); pk.draw({ ...(walk > 0 && walk < 1 ? walkP(t, 0, 8) : {}), expr: walk > .85 ? 'surprised' : 'worried', look: -.2, lookY: walk > .85 ? -.3 : 0, blink: bl(1), lit: 1, shade: '#c8d8d8', rim: { color: '#ffc070', a: .5 } });
    pk.castFrom(V(0, -1, .2), true);
    pm.show(); pm.place(501.7, 1.25, pz - 1.4 - walk * .6, cam, [1, 1, 1], .75); pm.draw({ expr: 'focused', blink: bl(52), bob: walk > 0 && walk < 1 ? -Math.abs(Math.sin(t * 14)) * 16 : 0, lit: 1, shade: '#c8d8d8' });
    const op = ramp(t, P(5, .55), P(5, .75)); dyn.doors[0].rotation.y = -op * 1.4; dyn.doors[1].rotation.y = op * 1.4;
    look = { ...look, focus: cam.position.distanceTo(V(px, py + .6, pz)), tint: [1.0, 1.01, 1.0], vignette: .14, bloom: .8, lift: [.12, .12, .12] };
  } else {
    C.scene.fog = new THREE.FogExp2('#f2e8da', .02);
    // olay zamanları
    const chaos = t >= PS(7) && t < PE(7) + .2, turned = t >= PS(9), angryAll = t < PS(2) || t >= P(7, .5);
    // ninja çemberi: kancada ve P9'dan sonra hepsi Pumpkin'e bakar; P5–P7 dövüşü izlerler; kaosta zıplar, eğilir
    ninjas.forEach((n, i) => {
      n.show(); n.place(9999, 0, 0, cam);                                       // temel kart çizim için; görünür yerleri kopyalar
      n.draw({ expr: angryAll || turned ? 'angry' : chaos ? 'surprised' : 'focused', brow: angryAll || turned ? -1 : 0, look: turned ? 0 : Math.sin(i) * .5, lookY: turned ? .1 : -.1,
        armL: chaos ? [150, 40] : i % 3 ? [70, 110] : [20, 20], armR: chaos ? [150, 40] : i % 3 ? [70, 110] : [20, 20], bob: chaos ? -Math.abs(Math.sin(t * 11 + i)) * 26 : 0, blink: bl(80 + i), lit: 1, shade: '#ece6f2', rim: { color: '#ffb070', a: .5 } });
    });
    dyn.ring.forEach((p, j) => { const m = clones[j]; placeClone(m, 700 + Math.cos(p.a) * p.r, p.y + (chaos ? Math.abs(Math.sin(t * 9 + j)) * .15 : 0), Math.sin(p.a) * p.r, cam);
      if (p.r < 7 && Math.cos(p.a) > -.2) {                                    // komik: iç halkanın bir yarısı domino gibi sırayla devrilir
        const t0 = P(7, .55) + (p.a / (Math.PI * 2)) * 1.2, fall = ramp(t, t0, t0 + .25) * (1 - ramp(t, PS(8) - .25, PS(8) - .05));
        m.rotation.order = 'YXZ'; m.rotation.x = -fall * 1.45; }
    });
    // ortadaki iki dövüşçü (P5 sonu–P7): karşılıklı, kollar hamlede; P7'de fare ve kedi aralarından geçince zıplayıp düşerler
    if (t < PS(8)) [0, 1].forEach(k => { const f = ninjas[k === 0 ? 3 : 6], s = k ? 1 : -1, hop = chaos ? Math.max(0, Math.sin((t - PS(7)) * 6)) * .5 : 0;
      const m = clones[clones.length - 1 - k]; const knot = ramp(t, P(7, .45), P(7, .6)) * (1 - ramp(t, PS(8) - .25, PS(8))); placeClone(m, 700 + s * (.9 - knot * .55), hop, -.3, cam); m.rotation.order = 'YXZ'; m.rotation.x = -knot * 1.4; m.rotation.z = s * knot * .5; });
    // usta: platformda oturur gibi; P8'de kalkar, konuşur; P12'de kucağında Pamuk
    const us = cast.usta; us.show(); const up = ramp(t, PS(8) - .3, PS(8) + .3); us.place(700, .92 - (1 - up) * .35, -8.2, cam);
    us.draw({ expr: t >= P(12, .3) ? 'smile' : t >= PS(12) ? 'angry' : t >= PS(8) ? 'angry' : angryAll ? 'focused' : 'neutral', brow: t >= PS(8) && t < PS(12) ? -1 : 0, mouth: talk(PS(8), PE(8)), look: 0, lookY: .2,
      armL: t >= PS(12) ? [80, 120] : t >= PS(8) ? [120, 30] : [40, 80], armR: t >= PS(12) ? [80, 120] : [40, 80], blink: bl(90), lit: 1, shade: '#ece6f2', rim: { color: '#ffb070', a: .5 } });
    us.castFrom(dyn.dKey, true);
    // fare: P6'da minderin bir ucundan öbürüne; P7'de dövüşçülerin arasından zikzak; P12'de ustanın omzunda
    const mo = dyn.mouse; mo.visible = true;
    if (t < PS(6)) mo.visible = false;
    else if (t < PS(7)) { const u = ramp(t, PS(6), PE(6) + .3); mo.position.set(699 + u * 1.5, .02, .9); mo.rotation.y = Math.PI / 2; }   // kameranın önünden parmak ucunda geçer
    else if (t < PS(12)) { const u = ramp(t, PS(7), PE(7)); const x = 700.5 + Math.sin(u * 7) * 3, z = .9 - u * 8.5; mo.position.set(x, .02, z); mo.rotation.y = Math.PI + Math.cos(u * 7) * .9; if (u >= 1) mo.position.set(700.5, .94, -7.6); }
    else { mo.position.set(700.32, 2.05, -8.05); mo.rotation.y = .4; }
    // Pamuk: P5 sonunda kapıdan girer; P7'de fareyi kovalar (farenin ardında); P8–P11 yok (kaçtı); P12 ustanın kucağında
    if (t < PS(7)) { pm.show(); pm.place(700.6, 0, 9, cam, [1, 1, 1], .75); pm.draw({ expr: t >= PS(6) ? 'focused' : 'neutral', look: -.6, blink: bl(53), lit: 1, shade: '#ece6f2' }); }
    else if (t < PE(7) + .3) { const u = Math.max(0, ramp(t, PS(7), PE(7) + .3) - .08), x = 700.5 + Math.sin(u * 7) * 3, z = .9 - u * 8.5 + 1.2; pm.show(); pm.place(x, 0, z, cam, [1, 1, 1], .75); pm.draw({ expr: 'focused', look: .8, bob: -Math.abs(Math.sin(t * 18)) * 22, lean: 14, blink: bl(53), lit: 1, shade: '#ece6f2' }); }
    else if (t >= PS(12)) { pm.show(); pm.place(700.05, 1.45, -7.95, cam, [1, 1, 1], .7); pm.draw({ expr: 'smug', blink: .5, look: .3, lit: 1, shade: '#ece6f2' }); }
    // gong P7'de sallanıp devrilir; parşömenler uçar; bir kukla döner
    const g0 = ramp(t, P(7, .3), P(7, .55)); dyn.gong.rotation.z = -g0 * 1.2; dyn.gongDisc.rotation.y = Math.sin(t * 20) * .3 * (t > P(7, .3) && t < P(7, .7) ? 1 : 0);
    dyn.scrolls.forEach((s, i) => { const u = Math.min(Math.max(t - P(7, .45) - i * .05, 0), 1.2); s.position.copy(s.userData.home).add(V((i - 2.5) * .5 * u, Math.max(-s.userData.home.y + .05, 2.4 * u - 4.9 * u * u), 1.2 * u)); s.rotation.x = u * 8; });
    dyn.dummies[0].rotation.y = ramp(t, P(7, .5), P(7, .9)) * 6;
    // Pumpkin: P5 sonu kapıda; P7'de kediyi kovalarken ortaya gelir; P8'den sonra ortada, elinde boş kafes; kancada da ortada
    let px = 700.4, pz = 9.3, pp = { expr: 'surprised', look: 0 };
    if (t < PS(2)) { px = 700; pz = 0; pp = { expr: 'worried', sweat: 1, look: .3, armR: [40, 30] }; }
    else if (t < PS(7)) { pp = { expr: t >= PS(6) ? 'worried' : 'surprised', look: -.2, lookY: t >= PS(6) ? .4 : 0 }; }
    else if (t < PS(8)) { const u = ramp(t, P(7, .3), PE(7)); px = 700.4 - u * .4; pz = 9.3 - u * 9.3; pp = { ...walkP(t, 0, 12), expr: 'worried', sweat: 1, look: -.4 }; }
    else { px = 700; pz = 0; const small = t >= PS(10) && t < PS(11); pp = { expr: t >= PS(9) ? 'worried' : 'surprised', sweat: t >= PS(9) ? 1 : 0, mouth: talk(PS(10), PE(10)), look: small ? .2 : t >= PS(9) ? Math.sin(t * 3) * .6 : 0, lookY: t >= PS(8) && t < PS(9) ? -.4 : 0, armR: [40, 30], tilt: small ? -6 : 0 }; }
    pk.show(); pk.place(px, 0, pz, cam); pk.draw({ blink: bl(1), lit: 1, shade: '#ece6f2', rim: { color: '#fff0d8', a: .45 }, ...pp }); pk.castFrom(dyn.dKey, true);
    // boş kafes: Pumpkin'in elinde (kapısı açık)
    const h = pk.hand(1); if (h && (t < PS(2) || t >= PS(8))) { dyn.carrier.visible = true; dyn.carrier.position.set(h.x + .05, h.y - .42, h.z + .05); dyn.carrier.rotation.set(0, -.3, Math.sin(t * 2) * .05); }
    look = { ...look, focus: cam.position.distanceTo(V(px, .8, pz)), tint: [1.02, 1.0, .98], vignette: .12, bloom: .7, sat: 1.15, lift: [.12, .12, .12] };
  }
  look.blur = st.moving > .15 ? 16 : 0;
  return look;
}
