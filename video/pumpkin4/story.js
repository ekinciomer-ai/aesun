// Pumpkin 4: Kayıp Pasaport — yumurta kafa stili.
// Senaryo: aesun icerik/senaryolar/pumpkin_4_kayip_pasaport_yumurta.md (P01–P12). Zamanlar parçaya bağlı: TR ve EN aynı dosya.
// Setler: HAVALİMANI (x≈0) · OTEL çekmecesi ara planı (x≈100) · ŞEHİR PLANI (x≈150) · TRAFİK, yüksek binalı hayali şehir (x≈300).
// Rehber: icerik/rehber/ANIMASYON_KARAKTER_REHBERI.md (temas, duygu adımları, ışık yönü, ses-olay eşleşmesi, kalabalık tepkisi).
import * as THREE from 'three';
import { painted, flat, rng, D } from '/engine/src/paint.js';
import { Toon, flap, blinkAt } from '/engine/src/toon.js';
import { CamPath, smoother } from '/engine/src/camera.js';
import { glow } from '/engine/src/fx.js';
import { vistaMat } from '/engine/src/vista.js';

export const NAME = 'pumpkin-pasaport';
export const FPS = 30;
export let DUR = 50;
export const CUES = [];
const PUMPKIN = { headW: 262, headH: 244, longHair: '#e2b13c', hairLen: 300, cloth: '#c4552a', pattern: 'hstripes', stripe: '#6a2a1c',
  skirt: '#4f7fb8', boots: '#9a5a2e', blush: '#f2a0a0', collar: false, bodyW: 170, drop: 120, height: 1.05, scarf: '#2f6ab0', scarfY: 150 };
export const LOOK = {
  pumpkin: PUMPKIN,
  // Pamuk: gri tekir kedi; kafa beyaz (stil kuralı), gri sivri kulak, alında tekir çizgileri, bıyık, beyaz çoraplar, turuncu tasma. Oturur.
  pamuk: { headW: 250, headH: 226, catEars: '#8c8c9a', tabby: '#8c8c9a', whiskers: true, nose: '#e88a9a', cloth: '#8c8c9a', pattern: 'hstripes', stripe: '#6c6c7a',
    tail: '#8c8c9a', tailSide: 1, scarf: '#e07a2a', scarfY: 40, collar: false, bodyW: 200, body: 'sit', drop: 60, height: .5 },
  gorevli: { headW: 250, headH: 240, longHair: '#3a2a2a', hairLen: 120, hat: 'kep', cloth: '#24305a', scarf: '#c8323a', scarfY: 10, buttons: '#e8c24a', bodyW: 180, height: 1.62 },
  adam: { headW: 300, headH: 270, hair: '#3a2a20', mustache: '#3a2a20', cloth: '#8a4a3a', bodyW: 250, pocket: true, height: 1.82 },
  sofor: { headW: 280, headH: 260, mustache: '#4a3020', hat: 'kasket', cloth: '#5a6a4a', collar: true, bodyW: 220, height: 1.72 },
};
// kalabalık: farklı boy, yaş, renk; hiçbiri gerçek kişi ya da marka değil
const CROWD = [
  { cloth: '#3a7a5a', longHair: '#6a3a2a', hairLen: 260, height: 1.66, bodyW: 170 },
  { cloth: '#7a5aa0', beard: '#d8d4cc', beardLen: .6, hair: '#d8d4cc', height: 1.6, bodyW: 190 },
  { cloth: '#c8a040', hat: 'kulah', hatColor: '#a03a2a', height: 1.74, bodyW: 200 },
  { cloth: '#3a5a9a', longHair: '#1a1416', hairLen: 200, height: 1.55, skirt: '#2a2a3a', bodyW: 160 },
  { cloth: '#9a3a4a', hair: '#2a2020', height: 1.9, bodyW: 170 },
  { cloth: '#e0e0e8', longHair: '#c88a3a', hairLen: 180, height: .95, drop: 120, bodyW: 150, blush: '#f2a0a0' },
  { cloth: '#5a8a8a', mustache: '#6a6a6a', hair: '#6a6a6a', height: 1.7, bodyW: 240 },
  { cloth: '#d86a3a', hat: 'kasket', hatColor: '#3a3a4a', height: 1.78, bodyW: 190 },
  { cloth: '#4a4a5a', longHair: '#8a5a3a', hairLen: 140, height: 1.64, bodyW: 170, scarf: '#e8c24a', scarfY: 10 },
  { cloth: '#6aa04a', height: 1.2, drop: 80, bodyW: 160, hair: '#3a2a20' },
];

const S = smoother;
const ramp = (t, a, b) => S((t - a) / (b - a));
const V = (...a) => new THREE.Vector3(...a);
let C, PT = {}, cast = {}, crowd = [], walkers = [], sets = {}, fx = {}, dyn = {}, EN = false;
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

// ---------------------------------------------------------------- HAVALİMANI (x = 0)
function buildAirport(scene) {
  const g = new THREE.Group(); scene.add(g);
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(60, 50), painted(tileTex())); floor.rotation.x = -Math.PI / 2; g.add(floor);
  const ceil = new THREE.Mesh(new THREE.PlaneGeometry(60, 50), flat('#f2f0ec', { side: THREE.DoubleSide })); ceil.rotation.x = Math.PI / 2; ceil.position.y = 13; g.add(ceil);
  for (let z = -22; z <= 22; z += 4) box(g, 60, .35, .5, flat('#dcd8d0'), 0, 12.6, z);                     // tavan kirişleri: derinlik çizgisi
  // sağ: uzun cam cephe, dışarıda apron ve uçaklar; gün ışığı buradan girer
  const out = new THREE.Mesh(new THREE.PlaneGeometry(50, 12), new THREE.MeshBasicMaterial({ map: apronTex() })); out.position.set(14, 6, 0); out.rotation.y = -Math.PI / 2; g.add(out);
  for (let z = -24; z <= 24; z += 3) box(g, .25, 13, .25, flat('#e8e8ec'), 13.6, 6.5, z);                    // cam doğramaları
  box(g, .3, .3, 50, flat('#e8e8ec'), 13.6, 6.5, 0);
  // sol: koyu duvar, gişeler
  box(g, .4, 13, 50, flat('#b8a898'), -12, 6.5, 0);
  for (let z = -20; z <= 20; z += 5) { const col = new THREE.Mesh(new THREE.CylinderGeometry(.45, .45, 13, 16), flat('#f4f2ee')); col.position.set(6, 6.5, z); g.add(col); const c2 = col.clone(); c2.position.x = -6; g.add(c2); }
  // gişe sırası: tezgâhlar z = -4 boyunca, arkalarında tabela ve ekran
  dyn.counterZ = -4;
  for (const x of [-3.2, 0, 3.2]) {
    box(g, 2.4, 1.05, .7, flat('#e8e4dc'), x, .525, -4); box(g, 2.44, .06, .76, flat('#5a6a8a'), x, 1.08, -4);
    box(g, .5, .32, .04, flat('#1a1a24'), x + .6, 1.3, -4.1); box(g, .46, .28, .01, new THREE.MeshBasicMaterial({ color: '#7ab0e0' }), x + .6, 1.3, -4.07);
    box(g, .5, .08, .5, flat('#4a4a54'), x - .7, 1.12, -4);                                                    // bagaj tartısı
  }
  box(g, 10, 1.6, .2, flat('#24305a'), 0, 3.6, -5.6);
  const [lc, lg] = cnv(1024, 160); lg.fillStyle = '#24305a'; lg.fillRect(0, 0, 1024, 160); lg.fillStyle = '#f2f2f6'; lg.font = 'bold 84px sans-serif'; lg.textAlign = 'center'; lg.fillText(EN ? 'CHECK-IN' : 'BİLET · BAGAJ', 512, 112);
  const sign = new THREE.Mesh(new THREE.PlaneGeometry(9.6, 1.5), new THREE.MeshBasicMaterial({ map: tx(lc) })); sign.position.set(0, 3.6, -5.48); g.add(sign);
  const board = new THREE.Mesh(new THREE.PlaneGeometry(4, 2), new THREE.MeshBasicMaterial({ map: boardTex() })); board.position.set(-8, 5, -3); board.rotation.y = Math.PI / 4; g.add(board);
  // sıra bariyerleri: direk + kırmızı kemer, zikzak
  const post = flat('#c8c8d0'), belt = flat('#c8323a');
  for (const x of [-.9, .9]) for (let z = -2.8; z <= 4.5; z += 1.5) { rod(g, [x, 0, z], [x, .95, z], .03, post); if (z + 1.5 <= 4.5) rod(g, [x, .88, z], [x, .88, z + 1.5], .02, belt); }
  // bekleme koltukları (mavi sıra), saksı
  for (let z = 6; z <= 16; z += 2.2) for (let x = 3; x <= 9; x += .6) { box(g, .5, .08, .5, flat('#3a6ac8'), x, .45, z); box(g, .5, .5, .08, flat('#3a6ac8'), x, .7, z - .25); }
  for (const [x, z] of [[-10, 8], [11, -3]]) { const p = new THREE.Mesh(new THREE.CylinderGeometry(.4, .3, .6, 12), flat('#c87a4a')); p.position.set(x, .3, z); g.add(p); const l = new THREE.Mesh(new THREE.SphereGeometry(.7, 10, 8), flat('#4a8a4a')); l.position.set(x, 1.2, z); g.add(l); }
  const L = new THREE.Group(); L.add(new THREE.HemisphereLight('#e8f0ff', '#c8b8a0', 2.1));
  const SUN = [-.6, -.55, -.3]; dyn.aSun = V(...SUN).normalize();                    // pencereden (sağdan) gelen gün ışığı
  const s = sun('#fff2d8', 3.0, SUN, [0, 0, 0], { ext: 10 }); L.add(s); L.add(s.target); scene.add(L);
  sets.airport = { g, L }; shadows(g);
}
// ---------------------------------------------------------------- OTEL ara planı (x = 100): komodin, açık çekmece, pasaport, lamba
function buildHotel(scene) {
  const g = new THREE.Group(); g.position.x = 100; scene.add(g);
  const [wc, wg] = cnv(256, 256); wg.fillStyle = '#e8d4b4'; wg.fillRect(0, 0, 256, 256); wg.strokeStyle = '#d4bc98'; wg.lineWidth = 3; for (let x = 0; x < 256; x += 32) { wg.beginPath(); wg.moveTo(x, 0); wg.lineTo(x, 256); wg.stroke(); }
  box(g, 6, 3, .1, painted(tx(wc, [6, 3])), 0, 1.5, -.6);
  const fl = new THREE.Mesh(new THREE.PlaneGeometry(6, 4), flat('#8a5a3a')); fl.rotation.x = -Math.PI / 2; g.add(fl);
  const wood = flat('#7a4a2a'), wood2 = flat('#9a6238');
  box(g, .55, .5, .45, wood, 0, .25, -.3); box(g, .58, .04, .48, wood2, 0, .52, -.3);
  const drawer = new THREE.Group(); drawer.position.set(0, .36, -.08); g.add(drawer);
  box(drawer, .48, .02, .4, wood2, 0, -.07, 0); box(drawer, .5, .16, .03, wood2, 0, 0, .2); for (const sx of [-1, 1]) box(drawer, .02, .14, .4, wood2, sx * .24, -.01, 0);
  box(drawer, .08, .025, .025, flat('#d8b44a'), 0, 0, .225);
  const pp = new THREE.Mesh(new THREE.BoxGeometry(.09, .012, .125), [flat('#1e2a5a'), flat('#1e2a5a'), painted(passportTex()), flat('#1e2a5a'), flat('#f2eee4'), flat('#1e2a5a')]); pp.position.set(.05, -.05, .02); pp.rotation.y = .3; drawer.add(pp);
  box(drawer, .06, .03, .1, flat('#c84a4a'), -.12, -.045, -.05);                                                // çekmecede başka eşya: küçük cüzdan
  dyn.drawer = drawer;
  const base = new THREE.Mesh(new THREE.CylinderGeometry(.05, .07, .3, 12), flat('#c8a060')); base.position.set(-.17, .7, -.4); g.add(base);
  const shade = new THREE.Mesh(new THREE.CylinderGeometry(.08, .14, .16, 16, 1, true), new THREE.MeshBasicMaterial({ color: '#ffe6b0', side: THREE.DoubleSide })); shade.position.set(-.17, .9, -.4); g.add(shade);
  box(g, 1.6, .4, 2, flat('#e8e4f0'), 1.3, .2, 0);                                                              // yatak kenarı
  const L = new THREE.Group(); L.add(new THREE.HemisphereLight('#ffe8c8', '#7a5a4a', 2.3));
  const lamp = new THREE.PointLight('#ffd090', 2.6, 4, 1.6); lamp.position.set(100 - .17, .9, -.4); lamp.castShadow = true; L.add(lamp);
  scene.add(L); sets.hotel = { g, L }; shadows(g);
}
// ---------------------------------------------------------------- ŞEHİR PLANI (x = 150): kodla çizilen hayali şehir haritası, rota çizilir
const ROUTE = [[.52, .1], [.52, .22], [.3, .22], [.3, .4], [.62, .4], [.62, .58], [.42, .58], [.42, .74], [.7, .74], [.7, .88]];
function buildMap(scene) {
  const g = new THREE.Group(); g.position.x = 150; scene.add(g);
  const [c, cg] = cnv(900, 1600); dyn.mapC = c; dyn.mapG = cg;
  const base = cnv(900, 1600); dyn.mapBase = base[0]; drawMapBase(base[1]);
  dyn.mapTex = tx(c); const m = new THREE.Mesh(new THREE.PlaneGeometry(9, 16), new THREE.MeshBasicMaterial({ map: dyn.mapTex })); m.rotation.x = -Math.PI / 2; g.add(m);
  const L = new THREE.Group(); L.add(new THREE.HemisphereLight('#ffffff', '#888888', 1)); scene.add(L); sets.map = { g, L };
}
function drawMapBase(g) {
  const W = 900, H = 1600, R = rng(5);
  g.fillStyle = '#f2ead8'; g.fillRect(0, 0, W, H);
  g.fillStyle = '#d8d2c4'; for (let y = 30; y < H; y += 110) for (let x = 20; x < W; x += 120) g.fillRect(x + R() * 6, y + R() * 6, 96, 86);   // yapı adaları
  g.fillStyle = '#a8d090'; g.beginPath(); g.roundRect(80, 820, 230, 200, 30); g.fill();                                                   // park
  g.strokeStyle = '#8ac0e8'; g.lineWidth = 46; g.beginPath(); g.moveTo(-20, 600); g.bezierCurveTo(300, 520, 600, 760, 940, 660); g.stroke();  // nehir
  g.strokeStyle = '#ffffff'; g.lineWidth = 10; for (let y = 140; y < H; y += 110) { g.beginPath(); g.moveTo(0, y); g.lineTo(W, y); g.stroke(); } for (let x = 128; x < W; x += 120) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, H); g.stroke(); }
  g.strokeStyle = '#f2d27a'; g.lineWidth = 18; g.beginPath(); g.moveTo(0, 360); g.lineTo(W, 360); g.moveTo(560, 0); g.lineTo(560, H); g.stroke();   // ana caddeler
  // havalimanı (üst): pist, uçak simgesi
  g.fillStyle = '#c8c8d0'; g.fillRect(300, 40, 520, 70); g.strokeStyle = '#ffffff'; g.setLineDash([24, 18]); g.lineWidth = 6; g.beginPath(); g.moveTo(310, 75); g.lineTo(810, 75); g.stroke(); g.setLineDash([]);
  const label = (x, y, txt, col) => { g.font = 'bold 40px sans-serif'; g.textAlign = 'center'; g.lineWidth = 8; g.strokeStyle = '#ffffff'; g.strokeText(txt, x, y); g.fillStyle = col; g.fillText(txt, x, y); };
  label(470, 170, EN ? 'AIRPORT' : 'HAVALİMANI', '#24305a');
  g.fillStyle = '#c8323a'; g.beginPath(); g.arc(630, 1410, 34, 0, 6.29); g.fill(); g.fillStyle = '#ffffff'; g.font = 'bold 40px sans-serif'; g.fillText('H', 630, 1424);
  label(630, 1490, EN ? 'HOTEL' : 'OTEL', '#c8323a');
}
function drawMap(u, jam, t) {
  const g = dyn.mapG, W = 900, H = 1600; g.drawImage(dyn.mapBase, 0, 0);
  const pts = ROUTE.map(([x, y]) => [x * W, y * H]); let L = 0; const seg = [];
  for (let i = 1; i < pts.length; i++) { const d = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); seg.push(d); L += d; }
  // rota: gidilen kısım kırmızı dolu, kalan kesik
  const at = u * L; let acc = 0, pos = pts[0];
  g.lineCap = 'round'; g.lineJoin = 'round';
  g.strokeStyle = 'rgba(200,50,58,.35)'; g.lineWidth = 14; g.setLineDash([22, 18]); g.beginPath(); pts.forEach((p, i) => i ? g.lineTo(...p) : g.moveTo(...p)); g.stroke(); g.setLineDash([]);
  g.strokeStyle = '#c8323a'; g.lineWidth = 16; g.beginPath(); g.moveTo(...pts[0]);
  for (let i = 1; i < pts.length; i++) { if (acc + seg[i - 1] >= at) { const f = (at - acc) / seg[i - 1]; pos = [pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * f, pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * f]; g.lineTo(...pos); break; } g.lineTo(...pts[i]); acc += seg[i - 1]; pos = pts[i]; }
  g.stroke();
  if (jam > 0) { const R = rng(3); for (let i = 0; i < 40; i++) { const k = R(); g.fillStyle = `rgba(220,40,40,${.5 * jam})`; g.beginPath(); g.arc(pos[0] + (R() - .5) * 260, pos[1] + 30 + R() * 200 * k, 8 + 4 * Math.sin(t * 6 + i), 0, 6.29); g.fill(); } }
  g.fillStyle = '#f2c42a'; g.strokeStyle = '#1a1a1a'; g.lineWidth = 5; g.beginPath(); g.roundRect(pos[0] - 22, pos[1] - 32, 44, 64, 10); g.fill(); g.stroke();   // taksi simgesi
  dyn.mapTex.needsUpdate = true;
}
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
    if (lane === 0 && z > -5 && z < 11) continue;                       // bizim taksinin yeri
    const isBus = R() < .07, c = isBus ? null : car(carCols[Math.floor(R() * carCols.length)], { taxi: R() < .15 });
    if (isBus) { const b = new THREE.Group(); box(b, 2.4, 2.8, 10, flat('#e8a03a'), 0, 1.7, 0); box(b, 2.42, .6, 9.6, flat('#4a6a8a'), 0, 2.3, 0); b.position.set(300 + lane, 0, z + 2); scene.add(b); dyn.cars.push(b); z += 6; continue; }
    c.position.set(300 + lane, 0, z); c.rotation.y = (R() - .5) * .06; scene.add(c); dyn.cars.push(c);
  }
  dyn.taxi = car('#f2c42a', { taxi: true, glassOpen: true }); dyn.taxi.position.set(300, 0, 0); scene.add(dyn.taxi);
  const far = new THREE.Mesh(new THREE.CylinderGeometry(160, 160, 220, 48, 1, true), vistaMat(skylineTex(), { yaw: 0, az: Math.PI * 2, el: [-.2, .7], gain: 1.05 })); far.material.side = THREE.BackSide; far.position.set(300, 50, 0); g.add(far);
  const L = new THREE.Group(); L.add(new THREE.HemisphereLight('#d8e4f8', '#9a8a7a', 2.6));
  const cab = new THREE.PointLight('#ffe2b8', 3.2, 3.5, 1.4); cab.position.set(300, 1.25, -.2); L.add(cab);
  const SUN = [.4, -.78, -.48]; dyn.cSun = V(...SUN).normalize();                 // öğleden sonra: güneş caddeye çapraz, uzun gölgeler
  const s = sun('#ffd8a0', 3.2, SUN, [300, 0, 0], { ext: 26, size: 4096 }); L.add(s); L.add(s.target); scene.add(L);
  sets.city = { g, L }; shadows(g);
}

// ---------------------------------------------------------------- ekran üstü: geri sayım saati ve beyaz flaş (kameranın önünde)
function overlayPlane(scene, w, h) { const [c, g] = cnv(w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; const m = new THREE.Mesh(new THREE.PlaneGeometry(1, h / w), new THREE.MeshBasicMaterial({ map: t, transparent: true, depthTest: false, depthWrite: false })); m.renderOrder = 999; m.layers.set(1); scene.add(m); return { m, c, g, t }; }
function drawClock(o, secs) {
  const { g, c } = o, mm = String(Math.floor(secs / 60)).padStart(2, '0'), ss = String(Math.floor(secs % 60)).padStart(2, '0');
  g.clearRect(0, 0, c.width, c.height); g.font = 'bold 150px sans-serif'; g.textAlign = 'center'; g.lineJoin = 'round';
  g.lineWidth = 22; g.strokeStyle = '#1a1a1a'; g.strokeText(mm + ':' + ss, 256, 170); g.fillStyle = '#f6d23a'; g.fillText(mm + ':' + ss, 256, 170);
  g.font = 'bold 40px sans-serif'; g.lineWidth = 10; const lab = EN ? 'TO TAKEOFF' : 'KALKIŞA'; g.strokeText(lab, 256, 230); g.fillStyle = '#ffffff'; g.fillText(lab, 256, 230); o.t.needsUpdate = true;
}
function stick(o, cam, dist, x, y, scale) { const d = new THREE.Vector3(); cam.getWorldDirection(d); const up = V(0, 1, 0).applyQuaternion(cam.quaternion), right = V(1, 0, 0).applyQuaternion(cam.quaternion); const hh = Math.tan(cam.fov * Math.PI / 360) * dist; o.m.position.copy(cam.position).addScaledVector(d, dist).addScaledVector(right, x * hh * cam.aspect).addScaledVector(up, y * hh); o.m.quaternion.copy(cam.quaternion); o.m.scale.setScalar(scale * hh * 2); }

// ---------------------------------------------------------------- kamera
function cameraPath() {
  const k = [
    // KANCA: taksi trafikte — yan camdan Pumpkin cama yapışık, Pamuk kulakları geride; sonra yüksekten tıkalı cadde
    { t: 0, pos: [301.55, 1.12, -.25], look: [300.4, 1.05, -.5], fov: 46, creep: .3 },
    { t: P(1, .45), dur: .3, move: 'whip', pos: [304, 34, 26], look: [300, 0, -20], fov: 50, creep: .2 },
    // "Bakın,": kalabalık havalimanı, Pumpkin bavulu ve kafesiyle gelir
    { t: PS(2) + .1, dur: .32, move: 'whip', pos: [3.2, 1.6, 11.5], look: [0, 1.3, 5], fov: 50, creep: .25, drift: .1 },
    // sıra uzundu: sıranın yanından, derinlikte gişe
    { t: PS(3) + .05, dur: .3, move: 'whip', pos: [2.6, 1.45, 3.4], look: [0, 1.1, -2.5], fov: 48, creep: .25 },
    // görevli: tezgâhın arkasından değil, Pumpkin'in omzundan görevliye
    { t: PS(4) - .05, dur: .3, move: 'whip', pos: [-.35, 1.25, -2.4], look: [0, 1.35, -4.6], fov: 44, creep: .3 },
    // çanta araması: Pumpkin önden, arkasında sıradakiler
    { t: PS(5) - .05, dur: .3, move: 'whip', pos: [1.35, 1.05, -2.15], look: [-.1, .85, -3.0], fov: 52, creep: .3 },
    { t: P(5, .6), dur: .5, pos: [1.0, 1.0, -2.45], look: [-.05, .82, -3.05], fov: 48, creep: .35 },
    // homurdanan adam
    { t: PS(6) - .05, dur: .3, move: 'whip', pos: [.6, 1.6, -3.4], look: [0, 1.6, -1.9], fov: 46, creep: .3 },
    // donma: Pumpkin yakın, gözler kediye kayar
    { t: PS(7) - .05, dur: .28, move: 'whip', pos: [.75, .95, -2.55], look: [.05, .82, -3.1], fov: 40, creep: .2 },
    // otel çekmecesi ara planı (flaşla)
    { t: P(7, .42), dur: .2, pos: [100.05, .85, .55], look: [100, .3, -.1], fov: 40, creep: .35 },
    { t: PE(7) + .1, dur: .2, pos: [100.02, .72, .42], look: [100.03, .3, -.05], fov: 38, creep: .3 },
    // koşuyoruz: kapıya koşu, kalabalık başını çevirir
    { t: PS(8) - .05, dur: .3, move: 'whip', pos: [2.4, 1.2, -1.2], look: [0, .9, 2], fov: 52, creep: .2, drift: .15 },
    // şehir planı: yukarıdan, rota çizilir
    { t: PS(9) + .05, dur: .32, move: 'whip', pos: [150.4, 9, 6.4], look: [150, 0, -.5], fov: 52, creep: .2 },
    { t: P(9, .75), dur: P(9, .75) - PS(9) - .4, pos: [150.6, 6.5, 6.0], look: [150.4, 0, 2.2], fov: 50, creep: .2 },
    // şehir durdu: tıkalı cadde, yüksek binalar arasında alçak açı
    { t: PS(10) + .05, dur: .3, move: 'whip', pos: [302.5, 2.2, 22], look: [300, 3, -20], fov: 54, creep: .25 },
    { t: P(10, .7), dur: .5, pos: [300.6, 4.2, 9.5], look: [300, 1, -3], fov: 50, creep: .3 },
    // Pamuk'un bakışı: kafesin içi yakın
    { t: PS(11) - .05, dur: .3, move: 'whip', pos: [298.9, 1.12, -.72], look: [300.0, 1.04, -.72], fov: 44, creep: .3 },
    { t: P(11, .6), dur: .4, pos: [300.15, 1.18, 1.75], look: [300.2, 1.02, -.6], fov: 44, creep: .3 },
    // son: vinç yükselir, saat ekranda
    { t: PS(12) + .05, dur: .32, move: 'whip', pos: [303.5, 3, 9], look: [300, 1.5, 0], fov: 52, creep: .2 },
    { t: DUR, dur: DUR - PS(12) - .4, pos: [306, 40, 30], look: [300, 0, -10], fov: 56, creep: .15 },
  ];
  const cp = new CamPath(k, { fps: FPS });
  cp.kick(P(5, .82), .5); cp.kick(PS(6) + .05, .4);
  return cp;
}

// ---------------------------------------------------------------- SETUP
export async function setup(ctx) {
  C = ctx;
  EN = ctx.words.some(w => /passport|plane/i.test(w.word));
  for (const w of ctx.words) { const p = PT[w.part] ||= { s: w.start, e: w.end }; p.s = Math.min(p.s, w.start); p.e = Math.max(p.e, w.end); }
  DUR = Math.ceil((ctx.words[ctx.words.length - 1].end + 1.8) * FPS) / FPS;
  const { scene } = ctx; scene.background = new THREE.Color('#e8eef6');
  buildAirport(scene); buildHotel(scene); buildMap(scene); buildCity(scene);
  for (const n of Object.keys(LOOK)) cast[n] = new Toon(LOOK[n], scene);
  cast.pamukTaksi = new Toon(LOOK.pamuk, scene);
  crowd = CROWD.map(l => new Toon(l, scene));
  walkers = [0, 2, 4, 6, 8].map(i => new Toon({ ...CROWD[i], cloth: sh(CROWD[i].cloth, 1.1) }, scene));
  dyn.carrier = carrier(); scene.add(dyn.carrier); dyn.carrier2 = carrier(); scene.add(dyn.carrier2);
  dyn.bag = backpack(); scene.add(dyn.bag); dyn.suit = suitcase(); scene.add(dyn.suit);
  // çantadan fırlayan eşyalar: çorap, sandviç, oyuncak dinozor, tarak, harita
  dyn.items = [['#e86a9a', [.08, .04, .14]], ['#e8c88a', [.12, .05, .1]], ['#4aa84a', [.1, .08, .06]], ['#5a4a8a', [.14, .02, .04]], ['#f2f2e8', [.12, .01, .09]]].map(([c, s]) => { const m = new THREE.Mesh(new THREE.BoxGeometry(...s), flat(c)); m.castShadow = true; scene.add(m); return m; });
  dyn.clock = overlayPlane(scene, 512, 256); dyn.flash = overlayPlane(scene, 64, 64); dyn.flash.g.fillStyle = '#ffffff'; dyn.flash.g.fillRect(0, 0, 64, 64); dyn.flash.t.needsUpdate = true;
  dyn.cam = cameraPath();
  const cue = (t, type, extra = {}) => CUES.push({ t: +t.toFixed(3), type, ...extra });
  cue(PS(2) - .05, 'whoosh'); cue(PS(7) - .05, 'whoosh'); cue(PS(9) - .05, 'whoosh');            // müzik bölümleri: havalimanı, kırılma, kaçış
  cue(0, 'traffic', { dur: PS(2) }); cue(PS(10), 'traffic', { dur: DUR - PS(10) });
  for (const k of [.1, .55, 1.6, 2.4]) cue(k, 'horn'); for (let k = PS(10) + .1; k < DUR - .5; k += .7 + ((k * 13) % .9)) cue(k, 'horn');
  cue(P(10, .5), 'shout', { dur: .9 }); cue(P(12, .2), 'shout', { dur: .8 });
  cue(PS(2), 'hall', { dur: PS(9) - PS(2) }); cue(P(2, .1), 'wheels', { dur: PE(2) - P(2, .1) }); cue(P(2, .6), 'chime');
  cue(PS(5) + .1, 'zip'); for (const f of [.3, .5, .68, .82]) cue(P(5, f), 'pop');
  cue(PS(6) - .1, 'grumble', { dur: 1.4 }); cue(PS(7) + .05, 'silence', { dur: .9 }); cue(P(7, .38), 'flash'); cue(PE(7) + .3, 'flash');
  cue(P(7, .62), 'drawer'); cue(PS(8), 'rise', { dur: .3 }); cue(PS(8) + .2, 'steps', { dur: PE(8) - PS(8) + .4 });
  cue(PS(9) + .1, 'door'); cue(P(9, .85), 'tick', { dur: 1.4 }); cue(P(11, .5), 'meow'); cue(PS(12), 'tick', { dur: DUR - PS(12) - .3 });
}

// ---------------------------------------------------------------- KARE KARE
const vis = (s, on) => { sets[s].g.visible = on; sets[s].L.visible = on; };
function camSet(cam) { const x = cam.position.x; return x > 250 ? 'city' : x > 125 ? 'map' : x > 50 ? 'hotel' : 'airport'; }
const COOL = '#dfe6f4';
function walkP(t, ph = 0) { return { bob: -Math.abs(Math.sin(t * 9 + ph)) * 10, armL: [14 + Math.sin(t * 9 + ph) * 14, 8], armR: [14 - Math.sin(t * 9 + ph) * 14, 8] }; }

export function frame(t, ctx) {
  const { cam } = ctx, st = dyn.cam.apply(cam, t), here = camSet(cam);
  for (const s of Object.keys(sets)) vis(s, s === here);
  for (const c of [...Object.values(cast), ...crowd, ...walkers]) c.hide();
  for (const o of [dyn.carrier, dyn.carrier2, dyn.bag, dyn.suit, ...dyn.items]) o.visible = false;
  dyn.clock.m.visible = false; dyn.flash.m.visible = false;
  const env = ctx.env, talk = (a, b) => t >= a && t <= b ? flap(env, t) : 0, bl = (seed, ...sw) => blinkAt(t, seed, sw);
  const pk = cast.pumpkin, pm = cast.pamuk;
  const flashA = Math.max(1 - Math.abs(t - P(7, .4)) / .12, 1 - Math.abs(t - (PE(7) + .32)) / .12, 0);
  if (flashA > 0) { dyn.flash.m.visible = true; dyn.flash.m.material.opacity = Math.min(1, flashA * 1.4); stick(dyn.flash, cam, .5, 0, 0, 1.2); }

  if (here === 'airport') {
    C.scene.fog = new THREE.FogExp2('#eef2f8', .018);
    // arka planda yürüyen yolcular (sağdan sola, farklı derinliklerde)
    walkers.forEach((w, i) => { const sp = .9 + i * .12, z = 5 + i * 2.4, x = 9 - ((t * sp + i * 3.7) % 18); w.show(); w.place(x, 0, z, cam); w.draw({ ...walkP(t, i), look: -.6, expr: 'smile', blink: bl(20 + i), lit: 1, shade: COOL }); w.castFrom(dyn.aSun, true); });
    // sıra: Pumpkin en önde (P3'ten), arkasında adam ve kalabalık; P8'de Pumpkin koşarak çıkar
    const qZ = [-1.9, -1.15, -.4, .35, 1.1, 1.85, 2.6], arrived = t >= PS(3);
    crowd.slice(0, 7).forEach((c, i) => {
      const z = qZ[i] + (i === 0 ? .15 : 0), x = (i % 2 ? .18 : -.15); c.show(); c.place(x, 0, z, cam);
      const annoyed = t >= P(5, .55) && t < PS(8) + .6, notice = t >= P(5, .3) + i * .18;         // sıradakiler birer birer fark eder
      const watching = t >= PS(8) && t < PS(9);
      c.draw({ expr: watching ? 'surprised' : annoyed ? (i % 3 ? 'angry' : 'worried') : 'smile', look: watching ? .6 : notice ? -.1 : (i % 2 ? .4 : -.4), lookY: -.1, blink: bl(30 + i),
        armR: annoyed && i === 2 ? [150, 70] : annoyed && i === 4 ? [60, 120] : [14, 8], armL: [14, 8], lean: annoyed ? Math.sin(t * 2 + i) * 2 : 0, lit: 1, shade: COOL });
      c.castFrom(dyn.aSun, true);
    });
    // homurdanan adam: Pumpkin'in hemen arkasında
    const adam = cast.adam; adam.show(); adam.place(.25, 0, -2.25, cam);
    const angry = t >= PS(6) - .2 && t < PS(8);
    adam.draw({ expr: angry ? 'angry' : t >= P(5, .4) ? 'worried' : 'smile', mouth: talk(PS(6), PE(6)), brow: angry ? -1 : 0, look: -.2, lookY: .2, blink: bl(40),
      armL: angry ? [70, 130] : [14, 8], armR: angry ? [70, 130] : [14, 8], lean: angry ? -2 : 0, lit: 1, shade: COOL });
    adam.castFrom(dyn.aSun, true);
    // görevli: tezgâhın arkasında oturur gibi; başını kaldırır, kısa profesyonel gülümseme, el uzatır, bekler
    const gv = cast.gorevli; gv.show(); gv.place(0, 0, -4.6, cam);
    const asks = t >= PS(4) - .3;
    gv.draw({ expr: asks ? 'smile' : 'neutral', look: 0, lookY: asks ? .1 : .6, mouth: talk(PS(4), PE(4)), blink: bl(41), armR: asks ? [70, 20] : [20, 40], armL: [20, 40], lit: 1, shade: COOL });
    // Pumpkin
    let px, pz, pp = {};
    if (t < PS(3)) { const u = ramp(t, PS(2), PE(2) + .4); px = .9 - u * .9; pz = 8 - u * 5; pp = { ...walkP(t), expr: 'grin', look: -.2 }; }
    else if (t < PS(8)) {
      px = 0; pz = -3.1;
      const searching = t >= PS(5) && t < PS(7), frozen = t >= PS(7) && t < PS(8);
      const sp = searching ? 1 + 3 * ramp(t, PS(5), PE(5)) : 0;                              // arama hızlanır
      const stage = t < PS(5) ? 'conf' : t < P(5, .45) ? 'search' : t < PS(7) ? 'panic' : 'freeze';
      pp = { expr: stage === 'conf' ? 'smile' : stage === 'search' ? 'smile' : stage === 'panic' ? 'worried' : 'surprised',
        sweat: stage === 'panic' ? 1 : 0, look: frozen ? (t > P(7, .2) ? .9 : 0) : 0, gazeX: frozen && t > P(7, .2) ? 1 : 0, lookY: searching ? .7 : 0,
        armL: searching ? [70 + Math.sin(t * 6 * sp) * 25, 60] : [20, 20], armR: searching ? [70 - Math.sin(t * 6 * sp) * 25, 60] : [60, 40], blink: frozen ? 0 : bl(1),
        bob: stage === 'panic' ? Math.sin(t * 14) * 4 : 0 };
    } else { const u = ramp(t, PS(8), PE(8) + .3); px = 0 + u * 1.2; pz = -3.1 + u * 7; pp = { ...walkP(t * 1.6), expr: 'worried', look: .5, lean: 5 }; }
    pk.show(); pk.place(px, 0, pz, cam); pk.draw({ blink: bl(1), lit: 1, shade: COOL, rim: { color: '#fff2d8', a: .3 }, ...pp }); pk.castFrom(dyn.aSun, true);
    // kafes: P2 ve P8'de elde (sallanır), sırada yerde Pumpkin'in yanında
    const k = dyn.carrier; k.visible = true; const pm0 = pk.hand(1);
    if ((t < PS(3) || t >= PS(8)) && pm0) { k.position.set(pm0.x + .05, pm0.y - .42, pm0.z + .05); k.rotation.z = Math.sin(t * (t >= PS(8) ? 14 : 8)) * (t >= PS(8) ? .25 : .08); }
    else { k.position.set(px + .42, 0, pz + .05); k.rotation.z = 0; }
    pm.show(); pm.place(k.position.x, k.position.y + .02, k.position.z - .03, cam, [1, 1, 1], .8);
    const pamukJudge = t >= PS(7) && t < PS(8);
    pm.draw({ expr: pamukJudge ? 'smug' : t >= P(5, .5) && t < PS(7) ? 'neutral' : 'smile', blink: pamukJudge ? .5 : bl(50), look: pamukJudge ? -.8 : 0, lookY: -.2, wag: Math.sin(t * 3), lit: 1, shade: COOL });
    // bavul: P2'de çekilir, sonra yanında
    const s = dyn.suit; s.visible = true;
    if (t < PS(3)) { const h = pk.hand(-1); if (h) { s.position.set(h.x - .12, 0, h.z + .35); s.rotation.x = -.35; } } else if (t < PS(8)) { s.position.set(px - .45, 0, pz + .1); s.rotation.x = 0; }
    else { const h = pk.hand(-1); if (h) { s.position.set(h.x - .12, Math.abs(Math.sin(t * 15)) * .04, h.z - .35); s.rotation.x = .35; } }
    // sırt çantası: aramada Pumpkin'in önünde, kapak açık; eşyalar fırlar
    const b = dyn.bag;
    if (t >= PS(5) && t < PS(7) + .3) { const hl = pk.hand(-1), hr = pk.hand(1); if (hl && hr) { b.visible = true; b.position.set((hl.x + hr.x) / 2, Math.min(hl.y, hr.y) - .42, Math.max(hl.z, hr.z) + .1); b.rotation.set(-.25, 0, 0); b.scale.setScalar(.72); b.userData.flap.rotation.x = -1.9 * ramp(t, PS(5), PS(5) + .3); } }
    dyn.items.forEach((m, i) => { const t0 = P(5, [.3, .5, .68, .82, .9][i]); if (t < t0 || t >= PS(8)) return; const u = Math.min(t - t0, 1.2);
      m.visible = true; m.position.set(b.position.x + (i - 2) * .3 * u, Math.max(.02, b.position.y + .2 + 2.6 * u - 4.9 * u * u), b.position.z + .5 * u); m.rotation.set(u * 9 * (i % 2 ? 1 : -1), u * 5, 0); });
  } else if (here === 'hotel') {
    C.scene.fog = null;
    dyn.drawer.position.z = -.08 + .2 * ramp(t, P(7, .45), P(7, .75));   // çekmece açılır, pasaport görünür
  } else if (here === 'map') {
    C.scene.fog = null;
    drawMap(ramp(t, PS(9) + .2, PE(9) + .3) * .78, ramp(t, P(9, .7), PE(9) + .2), t);
    if (t > P(9, .78)) { dyn.clock.m.visible = true; drawClock(dyn.clock, 38 * 60 + 40 - (t - P(9, .78)) * 3); stick(dyn.clock, cam, 1, 0, .55, .5); }
  } else {
    C.scene.fog = new THREE.FogExp2('#f0dcc4', .008);
    // taksi: arka koltukta Pumpkin cama yaslanır, kafes yanında; önde şoför; trafik dururken arabalar milim ilerler
    const crawl = t >= PS(10) ? Math.sin(t * 1.2) * .02 : 0; dyn.taxi.position.z = crawl;
    const pkX = 300.42, pkZ = -.45;
    pk.show(); pk.place(pkX + (t < PS(2) ? .1 : 0), .62, pkZ, cam, [1, 1, 1], .65);
    const hook = t < PS(2), look11 = t >= PS(11) && t < PS(12);
    pk.draw({ expr: hook ? 'worried' : look11 ? (t > P(11, .55) ? 'grin' : 'worried') : t >= PS(12) ? 'worried' : 'worried', sweat: hook || t >= PS(12) ? 1 : 0, look: look11 ? -.7 : .8, lookY: 0,
      blink: bl(1), armR: hook ? [150, 20] : [30, 40], armL: [30, 40], lean: hook ? 6 : 0, lit: 1, shade: COOL, rim: { color: '#ffd8a0', a: .4 } });
    const k = dyn.carrier2; k.visible = true; k.position.set(299.92, .93, -.72); k.rotation.y = t >= PS(11) && t < P(11, .6) ? -Math.PI / 2 : t >= P(11, .6) && t < PS(12) ? 0 : Math.PI / 2;
    const pt = cast.pamukTaksi; pt.show(); pt.place(299.92, .95, -.74, cam, [1, 1, 1], .62);
    pt.draw({ expr: look11 ? 'smug' : 'neutral', blink: look11 ? .5 : hook ? 0 : bl(51), look: look11 ? .7 : 0, lookY: -.1, lit: 1, shade: COOL,
      lean: hook ? Math.sin(t * 30) * 1 : 0 });
    const sf = cast.sofor; sf.show(); sf.place(299.6, .45, .3, cam, [1, 1, 1], .5);
    const yell = t >= P(10, .45) && t < P(10, .45) + 1.1;
    sf.draw({ expr: yell ? 'angry' : 'neutral', mouth: yell ? .5 + .4 * Math.sin(t * 20) : 0, look: yell ? .9 : -.2, armR: yell ? [130, 40] : [40, 60], armL: [40, 60], blink: bl(60), lit: 1, shade: COOL });
    // diğer sürücüler camdan bağırır (kafa çıkarmış iki kalabalık kartı)
    [7, 9].forEach((ci, j) => { const c = crowd[ci], car0 = dyn.cars[4 + j * 6]; if (!car0) return; c.show(); c.place(car0.position.x + .95, .7, car0.position.z, cam, [1, 1, 1], .8); c.draw({ expr: 'angry', mouth: t >= PS(10) ? .4 + .4 * Math.sin(t * 17 + j) : 0, look: .5, armR: [150, 30], blink: bl(70 + j), lit: 1, shade: COOL }); });
    if (hook || t >= PS(12)) { dyn.clock.m.visible = true; const base = hook ? 40 * 60 - t * 3 : 38 * 60 - (t - PS(12)) * 4; drawClock(dyn.clock, base); stick(dyn.clock, cam, 1, 0, .6, .5); }
  }
  // ---- lens ve renk: otel ara planı sıcak ve sepya (hatıra), şehir sıcak öğleden sonra, havalimanı serin gündüz
  const subj = here === 'airport' ? V(0, 1, -3) : here === 'city' ? (cam.position.distanceTo(V(300, 1, -.5)) < 4 ? V(300.1, 1.05, -.6) : V(300, 1, -.5)) : here === 'hotel' ? V(100, .3, -.1) : V(150, 0, 0);
  const look = { focus: cam.position.distanceTo(subj), coc: 4, range: 5, sat: 1.15, lift: [.1, .1, .11], bloom: .7, vignette: .18 };
  look.tint = here === 'hotel' ? [1.05, 1.0, .9] : here === 'city' ? [1.04, 1.0, .95] : [.99, 1.0, 1.02];
  if (here === 'hotel') { look.vignette = .4; look.sat = .85; }
  look.blur = st.moving > .15 ? 16 : 0;
  return look;
}
