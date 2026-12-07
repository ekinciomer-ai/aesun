// Pumpkin 3: Karlı Balon — yumurta kafa stili.
// Senaryo: aesun icerik/senaryolar/pumpkin_3_karli_balon_yumurta.md. Zamanlar PARÇAYA bağlı (P01–P11): aynı dosya TR ve EN seste çalışır.
// Setler: VADİ / şafak, yerdeki balon (x≈0) · GÖK / havadaki balon, aşağıda peribacaları (x≈200).
// Işık: şafak güneşi kameranın arkasından (sıcak), soğuk gök dolgusu. Kar bölümü: güneş zayıflar, dolgu beyazlaşır, sis artar.
import * as THREE from 'three';
import { painted, flat, rng, D } from '/engine/src/paint.js';
import { Toon, PLUM, flap, blinkAt } from '/engine/src/toon.js';
import { CamPath, smoother } from '/engine/src/camera.js';
import { Smoke, glow, addBlend } from '/engine/src/fx.js';
import { vistaMat } from '/engine/src/vista.js';

export const NAME = 'pumpkin-balon';
export const FPS = 30;
export let DUR = 40;
export const CUES = [];
export const LOOK = {
  pumpkin: { headW: 262, headH: 244, longHair: '#e2b13c', hairLen: 300, cloth: '#c4552a', pattern: 'hstripes', stripe: '#6a2a1c',
             skirt: '#4f7fb8', boots: '#9a5a2e', blush: '#f2a0a0', collar: false, bodyW: 170, drop: 120, height: 1.05,
             scarf: '#2f6ab0', scarfY: 150 },
  limon:   { headW: 276, headH: 254, mane: '#e0a03a', ears: true, nose: '#6a3a2a', cloth: '#e2b45a', collar: false,
             scarf: '#c8323a', scarfY: 150, tail: '#d08a2a', tailSide: -1, bodyW: 230, drop: 150, height: 1.45 },
};
// sepetin dibinde büzülmüş Limon: oturur gövde, baş ve omuzlar aşağıda (aynı yüz ve renkler)
const LIMON_SIT = { ...LOOK.limon, body: 'sit', drop: 230 };
const BASKET_H = .78, FLOOR = .06, STEP_H = .26;   // taban üstü; Pumpkin kasanın üstüne basar   // sepet duvarı: çocuğun göğüs hizası (Pumpkin 1,05 m)

const S = smoother;
const ramp = (t, a, b) => S((t - a) / (b - a));
const V = (...a) => new THREE.Vector3(...a);
let C, PT = {}, cast = {}, sets = {}, fx = {}, dyn = {};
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
// vadi zemini: tüf rengi toprak, kuru ot tutamları; karlı sürümde beyaz lekeler
function groundTex(rep, snow = 0) {
  const [c, g] = cnv(1024, 1024); g.fillStyle = '#d8b88a'; g.fillRect(0, 0, 1024, 1024); dab(g, 1024, 1024, '#d8b88a', 800, 30, .3, 3);
  const R = rng(5); g.strokeStyle = '#9a8a52'; g.lineWidth = 2; g.globalAlpha = .55;
  for (let i = 0; i < 500; i++) { const x = R() * 1024, y = R() * 1024; g.beginPath(); g.moveTo(x, y); g.lineTo(x + (R() - .5) * 8, y - 8 - R() * 10); g.stroke(); }
  g.globalAlpha = 1;
  for (let p = 0; p < 7; p++) {                                   // bağ parselleri: sıra sıra küçük asma tümsekleri
    const px = R() * 900, py = R() * 900, ang = R() * 3.14; g.save(); g.translate(px, py); g.rotate(ang);
    g.fillStyle = 'rgba(150,120,70,.25)'; g.fillRect(0, 0, 150, 110);
    for (let r = 0; r < 110; r += 14) for (let q = 4; q < 150; q += 10) { g.fillStyle = R() > .3 ? '#7a6a3a' : '#5a5a30'; g.beginPath(); g.arc(q, r + 6, 2.6, 0, 6.29); g.fill(); }
    g.restore();
  }
  g.strokeStyle = 'rgba(240,224,196,.7)'; g.lineWidth = 7; g.beginPath(); g.moveTo(0, 300 + R() * 300); for (let x = 0; x <= 1024; x += 64) g.lineTo(x, 400 + Math.sin(x * .01) * 120); g.stroke();   // patika
  if (snow) { g.fillStyle = '#f6f8fc'; for (let i = 0; i < 900 * snow; i++) { g.globalAlpha = .55 + R() * .4; g.beginPath(); g.ellipse(R() * 1024, R() * 1024, 18 + R() * 40, 10 + R() * 20, R() * 3, 0, 6.29); g.fill(); } g.globalAlpha = 1; }
  return tx(c, rep);
}
// peribacası: yatay tüf katmanları
function tuffTex(base = '#eed8b4') {
  const [c, g] = cnv(256, 512); g.fillStyle = base; g.fillRect(0, 0, 256, 512); dab(g, 256, 512, base, 140, 16, .22, 11);
  const R = rng(12); g.strokeStyle = sh(base, .78); g.lineCap = 'round';
  for (let y = 20; y < 512; y += 26 + R() * 30) { g.lineWidth = 2 + R() * 3; g.globalAlpha = .55; g.beginPath(); g.moveTo(0, y); for (let x = 0; x <= 256; x += 32) g.lineTo(x, y + Math.sin(x * .05 + y) * 4); g.stroke(); }
  g.globalAlpha = 1; return tx(c, [3, 1]);
}
// sepet: hasır örgü
function wickerTex() {
  // gerçek sepet örgüsü: dikey dikmeler + aralarından geçen ince yatay sazlar; ton düzensiz, gölgeli
  const [c, g] = cnv(512, 512), R = rng(77); g.fillStyle = '#7a5530'; g.fillRect(0, 0, 512, 512);
  const step = 10, post = 32;
  for (let y = 0; y < 512; y += step) {
    for (let x = 0; x < 512; x += post) {
      const over = ((y / step) + (x / post)) % 2 === 0, k = .82 + R() * .32;
      const grd = g.createLinearGradient(0, y, 0, y + step); grd.addColorStop(0, sh('#e0b878', k * 1.08)); grd.addColorStop(.5, sh('#cf9e5c', k)); grd.addColorStop(1, sh('#8a6234', k));
      g.fillStyle = grd; g.beginPath(); g.ellipse(x + post / 2, y + step / 2, post / 2 + (over ? 2 : -3), step / 2 - .5, 0, 0, 6.29); g.fill();
    }
  }
  for (let x = 0; x < 512; x += post) { g.fillStyle = 'rgba(60,38,18,.55)'; g.fillRect(x - 2, 0, 4, 512); }      // dikmeler sazın altında gölge
  g.globalAlpha = .18; for (let i = 0; i < 60; i++) { g.fillStyle = R() > .5 ? '#3a2412' : '#f0d09a'; g.fillRect(R() * 512, R() * 512, 2 + R() * 30, 1 + R() * 2); } g.globalAlpha = 1;
  return tx(c, [2.5, 1.6]);
}
// balon zarfı: renkli dilimler (12), ortada kuşak; düz renk + koyu mürdüm çizgi
function envelopeTex() {
  const [c, g] = cnv(1536, 1024), cols = ['#e2523a', '#f4b93a', '#3a7ac8', '#f4efe2'];
  for (let i = 0; i < 12; i++) { g.fillStyle = cols[i % 4]; g.fillRect(i * 128, 0, 128, 1024); }
  dab(g, 1536, 1024, '#ffffff', 120, 40, .1, 31, .05);
  g.fillStyle = '#7a2a6a'; g.fillRect(0, 610, 1536, 60);
  for (let i = 0; i < 24; i++) { g.fillStyle = '#f4d23a'; g.beginPath(); g.arc(32 + i * 64, 640, 14, 0, 6.29); g.fill(); }
  g.strokeStyle = 'rgba(40,20,50,.8)'; g.lineWidth = 6; for (let i = 0; i <= 12; i++) { g.beginPath(); g.moveTo(i * 128, 0); g.lineTo(i * 128, 1024); g.stroke(); }
  return tx(c);
}

// ---------------------------------------------------------------- panoramalar
function pano(w, h, azDeg, el0, el1) { const [c, g] = cnv(w, h); return { c, g, w, h, X: r => w * (.5 + r / azDeg), Y: e => h * (1 - (e - el0) / (el1 - el0)), s: w / azDeg }; }
function finish(Pn) { const t = new THREE.CanvasTexture(Pn.c); t.colorSpace = THREE.SRGBColorSpace; return t; }
// uzak peribacası sırası (silüet)
function chimneyRow(Pn, y0, col, ink, seed, n, sc = 1, caps = null) {
  const { g } = Pn, R = rng(seed);
  g.fillStyle = col; g.strokeStyle = ink; g.lineWidth = 3;
  g.beginPath(); g.moveTo(0, Pn.h); g.lineTo(0, y0); for (let x = 0; x <= Pn.w; x += 40) g.lineTo(x, y0 - (10 + R() * 26) * sc); g.lineTo(Pn.w, Pn.h); g.closePath(); g.fill();
  for (let i = 0; i < n; i++) {
    const x = R() * Pn.w, h = (60 + R() * 120) * sc, w = (14 + R() * 16) * sc;
    g.fillStyle = col; g.beginPath(); g.moveTo(x - w * 1.6, y0); g.quadraticCurveTo(x - w, y0 - h * .5, x - w * .6, y0 - h); g.lineTo(x + w * .6, y0 - h); g.quadraticCurveTo(x + w, y0 - h * .5, x + w * 1.6, y0); g.closePath(); g.fill(); g.stroke();
    g.fillStyle = caps || sh(col, .7); g.beginPath(); g.ellipse(x, y0 - h - w * .3, w * 1.1, w * .55, 0, Math.PI, 0); g.fill(); g.stroke();
  }
}
// şafak göğü: mor → şeftali, uzakta peribacaları ve başka balonlar (genel, yazısız)
function dawnTex() {
  const Pn = pano(4096, 1800, 360, -30, 60), { g } = Pn;
  const sky = g.createLinearGradient(0, 0, 0, Pn.Y(0)); sky.addColorStop(0, D('#6a7ac8')); sky.addColorStop(.55, D('#c8a0c8')); sky.addColorStop(.85, D('#f6c09a')); sky.addColorStop(1, D('#ffdcae'));
  g.fillStyle = sky; g.fillRect(0, 0, Pn.w, Pn.Y(0)); g.fillStyle = D('#d8b88a'); g.fillRect(0, Pn.Y(0), Pn.w, Pn.h);
  const R = rng(41);
  for (let i = 0; i < 14; i++) { g.fillStyle = D(i % 2 ? '#f6c8a8' : '#e8a8b8', .5); g.beginPath(); g.ellipse(R() * Pn.w, Pn.Y(8 + R() * 30), 160 + R() * 220, 14 + R() * 14, 0, 0, 6.29); g.fill(); }
  for (let i = 0; i < 16; i++) { // uzak balonlar
    const x = R() * Pn.w, y = Pn.Y(6 + R() * 30), r = 10 + R() * 14, col = ['#e2523a', '#f4b93a', '#3a7ac8', '#5aa868', '#c8508a'][i % 5];
    g.fillStyle = D(col, .85); g.strokeStyle = D('#4a3a6a', .7); g.lineWidth = 2; g.beginPath(); g.ellipse(x, y, r, r * 1.15, 0, 0, 6.29); g.fill(); g.stroke();
    g.fillStyle = D('#6a4a3a', .8); g.fillRect(x - r * .2, y + r * 1.3, r * .4, r * .35);
  }
  chimneyRow(Pn, Pn.Y(1.2), D('#c8a8a0'), D('#8a6a7a', .8), 43, 60, 1);
  chimneyRow(Pn, Pn.Y(0), D('#d8b494'), D('#8a6a5a', .8), 44, 40, 1.4);
  return finish(Pn);
}
// yüksekten bakış: ufuk göz hizasında, vadi ufkun ALTINDA ve puslu, uzakta küçük balonlar
function aerialDawnTex() {
  const Pn = pano(4096, 2400, 360, -60, 60), { g } = Pn, H0 = Pn.Y(0);
  const sky = g.createLinearGradient(0, 0, 0, H0); sky.addColorStop(0, D('#5a6ac0')); sky.addColorStop(.5, D('#b49ac8')); sky.addColorStop(.85, D('#f2bc9a')); sky.addColorStop(1, D('#ffe2ba'));
  g.fillStyle = sky; g.fillRect(0, 0, Pn.w, H0);
  const gr = g.createLinearGradient(0, H0, 0, Pn.h); gr.addColorStop(0, D('#f0d0b8')); gr.addColorStop(.12, D('#d8b090')); gr.addColorStop(1, D('#b88a60'));
  g.fillStyle = gr; g.fillRect(0, H0, Pn.w, Pn.h - H0);
  const R = rng(61);
  for (let i = 0; i < 900; i++) { const y = Pn.Y(-1 - R() * 14), k = (H0 - y) / (Pn.Y(-15) - H0); g.fillStyle = D(R() > .5 ? '#a87a58' : '#c89a74', .25 + .5 * -k); g.fillRect(R() * Pn.w, y, 2 + R() * 6, 1 + R() * 3); }  // uzak peribacası kümeleri: nokta kadar
  for (let i = 0; i < 10; i++) { g.fillStyle = D('#ffffff', .35); g.beginPath(); g.ellipse(R() * Pn.w, Pn.Y(.5 + R() * 1.5), 300 + R() * 400, 10 + R() * 8, 0, 0, 6.29); g.fill(); }   // ufuk pusu
  for (let i = 0; i < 10; i++) { const col = ['#e2523a', '#f4b93a', '#3a7ac8', '#5aa868', '#c8508a'][i % 5], x = R() * Pn.w, y = Pn.Y(-3 + R() * 9), r = 5 + R() * 7;
    g.fillStyle = D(col, .7); g.beginPath(); g.ellipse(x, y, r, r * 1.15, 0, 0, 6.29); g.fill(); g.fillStyle = D('#6a4a3a', .6); g.fillRect(x - r * .2, y + r * 1.3, r * .4, r * .3); }
  for (let i = 0; i < 12; i++) { g.fillStyle = D(i % 2 ? '#f6c8a8' : '#e8a8b8', .45); g.beginPath(); g.ellipse(R() * Pn.w, Pn.Y(5 + R() * 25), 200 + R() * 260, 14 + R() * 14, 0, 0, 6.29); g.fill(); }
  return finish(Pn);
}
// karlı beyaz gök: aşağıda soluk vadi
function whiteTex() {
  const Pn = pano(4096, 1800, 360, -60, 60), { g } = Pn;
  const H0 = Pn.Y(0), sky = g.createLinearGradient(0, 0, 0, H0); sky.addColorStop(0, D('#9aa8c4')); sky.addColorStop(.55, D('#d6deec')); sky.addColorStop(1, D('#f2f5fa'));
  g.fillStyle = sky; g.fillRect(0, 0, Pn.w, H0);
  const gr = g.createLinearGradient(0, H0, 0, Pn.h); gr.addColorStop(0, D('#eef1f6')); gr.addColorStop(.2, D('#dfe5ee')); gr.addColorStop(1, D('#c8d0dc')); g.fillStyle = gr; g.fillRect(0, H0, Pn.w, Pn.h - H0);
  const R = rng(51);
  for (let layer = 0; layer < 3; layer++) for (let i = 0; i < 26; i++) {           // üç bulut katmanı: alt yüz gri-mavi, üst yüz beyaz
    const x = R() * Pn.w, y = Pn.Y(4 + layer * 12 + R() * 8), w = 220 + R() * 380, h = 26 + R() * 30;
    g.fillStyle = D('#a8b4c8', .55); g.beginPath(); g.ellipse(x, y + h * .35, w, h * .7, 0, 0, 6.29); g.fill();
    g.fillStyle = D('#ffffff', .75); g.beginPath(); g.ellipse(x, y, w * .92, h * .8, 0, 0, 6.29); g.fill();
  }
  for (let i = 0; i < 5; i++) { const x = R() * Pn.w, y = Pn.Y(-2 + R() * 6), r = 6 + R() * 6; g.fillStyle = D(['#c06a5a', '#d8b46a', '#6a8ac0'][i % 3], .28); g.beginPath(); g.ellipse(x, y, r, r * 1.15, 0, 0, 6.29); g.fill(); }   // kar perdesinin ardında soluk balonlar
  for (let i = 0; i < 500; i++) { g.fillStyle = D('#b8c0cc', .2 + R() * .2); g.fillRect(R() * Pn.w, Pn.Y(-1 - R() * 12), 2 + R() * 5, 1 + R() * 2); }
  return finish(Pn);
}

// ---------------------------------------------------------------- yapı taşları
function shadows(g) { g.traverse(o => { if (!o.isMesh) return; if (o.material.isMeshLambertMaterial) o.receiveShadow = true; if (/Box|Cylinder|Sphere|Lathe|Cone/.test(o.geometry.type) && !o.userData.noShadow) o.castShadow = true; }); }
function sun(color, intensity, dir, target, { size = 2048, ext = 9, far = 80 } = {}) {
  const l = new THREE.DirectionalLight(color, intensity); l.position.copy(V(...target).addScaledVector(V(...dir).normalize(), -40)); l.target.position.set(...target);
  l.castShadow = true; l.shadow.mapSize.set(size, size); Object.assign(l.shadow.camera, { left: -ext, right: ext, top: ext, bottom: -ext, near: 1, far });
  l.shadow.bias = -.0006; l.shadow.normalBias = .03; l.shadow.radius = 3; return l;
}
function rod(g, a, b, r, mat) {
  const A = V(...a), B = V(...b), m = new THREE.Mesh(new THREE.CylinderGeometry(r, r, A.distanceTo(B), 6), mat);
  m.position.copy(A).add(B).multiplyScalar(.5); m.quaternion.setFromUnitVectors(V(0, 1, 0), B.clone().sub(A).normalize()); m.userData.noShadow = true; g.add(m); return m;
}
// peribacası: tüf gövde + koyu bazalt şapka (+ kar şapkası)
const TUFF = {}, CAP = flat('#7a5a4a'), SNOWM = flat('#f6f8fc');
function chimney(g, x, z, h, r, seed, snowCaps) {
  const R = rng(seed), pts = [];
  for (let i = 0; i <= 12; i++) { const u = i / 12; pts.push(new THREE.Vector2(r * (1.7 - 1.1 * u + .12 * Math.sin(u * 9 + seed)) * (u > .92 ? .9 : 1), u * h)); }
  const m = TUFF[seed % 3] ||= painted(tuffTex(['#eed8b4', '#e6c8a4', '#f2dcc0'][seed % 3]));
  const body = new THREE.Mesh(new THREE.LatheGeometry(pts, 20), m); body.position.set(x, 0, z); g.add(body);
  const cap = new THREE.Mesh(new THREE.ConeGeometry(r * 1.05, r * .9, 18), CAP); cap.position.set(x, h + r * .3, z); cap.rotation.z = (R() - .5) * .2; g.add(cap);
  const snow = new THREE.Mesh(new THREE.SphereGeometry(r * .95, 18, 10, 0, 6.29, 0, Math.PI / 2), SNOWM); snow.position.set(x, h + r * .45, z); snow.scale.y = .55; snow.userData.noShadow = true; g.add(snow);
  snowCaps.push(snow);
  if (R() < .55) {                                                   // kayaya oyulmuş kapı ve pencereler (koyu kemerli oyuklar)
    const n = 1 + Math.floor(R() * 3);
    for (let k = 0; k < n; k++) {
      const yy = h * (.15 + R() * .55), a = R() * 6.28, rr = r * (1.7 - 1.1 * (yy / h)) * 1.002;
      const hole = new THREE.Mesh(new THREE.CircleGeometry(r * (k ? .12 : .18), 12), HOLE);
      hole.scale.y = k ? 1.2 : 1.7; hole.position.set(x + Math.cos(a) * rr, yy, z + Math.sin(a) * rr); hole.lookAt(x + Math.cos(a) * rr * 3, yy, z + Math.sin(a) * rr * 3); hole.userData.noShadow = true; g.add(hole);
    }
  }
}
const HOLE = new THREE.MeshBasicMaterial({ color: '#3a2420' });
function valley(g, n, spread, seed, snowCaps, { minD = 5, hmin = 4, hmax = 10 } = {}) {
  // kümeler: 1-4 peribacası birbirine yaslanır, boylar ve kalınlıklar farklı; aynı tip kopyalar dizilmez
  const R = rng(seed);
  for (let i = 0, k = 0; i < n; k++) {
    const a = R() * 6.28, d = minD + R() * spread, cx = Math.cos(a) * d, cz = Math.sin(a) * d, m = 1 + Math.floor(R() * R() * 4);
    for (let j = 0; j < m && i < n; j++, i++) {
      const big = j === 0, h = (hmin + R() * (hmax - hmin)) * (big ? 1 : .45 + R() * .4), r = (.5 + R() * .55) * (big ? 1.1 : .8);
      chimney(g, cx + (R() - .5) * 2.4 * (j ? 1 : 0), cz + (R() - .5) * 2.4 * (j ? 1 : 0), h, r, seed + i * 7 + k, snowCaps);
    }
  }
}
// balon: zarf, ipler, brülör, sepet. y = 0 sepetin tabanı
function balloon() {
  const b = new THREE.Group();
  const pr = [[.5, 0], [1.1, .5], [2.2, 1.6], [3.1, 3.0], [3.5, 4.5], [3.35, 5.8], [2.7, 6.8], [1.5, 7.45], [0, 7.65]].map(([r, y]) => new THREE.Vector2(r, y));
  const env = new THREE.Mesh(new THREE.LatheGeometry(new THREE.SplineCurve(pr).getPoints(40), 48), painted(envelopeTex(), { side: THREE.DoubleSide })); env.position.y = 3.1; b.add(env);
  const wick = painted(wickerTex()), rim = flat('#7a4a2a'), rope = flat('#5a4a40');
  const W = .66, H = BASKET_H;
  for (const [x, z, ry] of [[0, W, 0], [0, -W, 0], [W, 0, Math.PI / 2], [-W, 0, Math.PI / 2]]) { const w = new THREE.Mesh(new THREE.BoxGeometry(2 * W + .06, H, .06), wick); w.position.set(x, H / 2, z); w.rotation.y = ry; b.add(w); }
  const floor = new THREE.Mesh(new THREE.BoxGeometry(2 * W, .06, 2 * W), wick); floor.position.y = .03; b.add(floor);
  const snowRim = [];
  for (const [x, z, ry] of [[0, W, 0], [0, -W, 0], [W, 0, Math.PI / 2], [-W, 0, Math.PI / 2]]) {
    const r = new THREE.Mesh(new THREE.BoxGeometry(2 * W + .14, .09, .12), rim); r.position.set(x, H, z); r.rotation.y = ry; b.add(r);
    const sr = new THREE.Mesh(new THREE.BoxGeometry(2 * W + .1, .035, .1), SNOWM); sr.position.set(x, H + .06, z); sr.rotation.y = ry; sr.userData.noShadow = true; sr.visible = false; b.add(sr); snowRim.push(sr);
  }
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) { rod(b, [sx * W, H, sz * W], [sx * .2, 2.35, sz * .2], .018, rope); rod(b, [sx * .2, 2.45, sz * .2], [sx * .45, 3.12, sz * .45], .014, rope); }
  const burner = new THREE.Mesh(new THREE.CylinderGeometry(.2, .24, .3, 14), flat('#8a8a96')); burner.position.y = 2.42; b.add(burner);
  const fr = new THREE.Mesh(new THREE.BoxGeometry(.5, .04, .5), flat('#5a5a66')); fr.position.y = 2.3; b.add(fr);
  // alev: katkılı koni (çizilmez, ışık verir)
  const flame = new THREE.Mesh(new THREE.ConeGeometry(.16, .9, 14, 1, true), addBlend(new THREE.MeshBasicMaterial({ color: '#ffb040', transparent: true, opacity: .9 })));
  flame.position.y = 3.05; flame.layers.set(1); b.add(flame);
  const fl = new THREE.PointLight('#ffb060', 0, 6, 1.6); fl.position.y = 2.7; b.add(fl);
  // zarfın tepesinde kar örtüsü (kar yağarken görünür) + tepe valfi halkası + alt ağız koruyucu bandı
  const cap = new THREE.Mesh(new THREE.SphereGeometry(1.75, 32, 10, 0, 6.29, 0, .9), SNOWM); cap.position.y = 3.1 + 7.65 - 1.75 + .06; cap.scale.y = .5; cap.userData.noShadow = true; cap.visible = false; b.add(cap);
  const valve = new THREE.Mesh(new THREE.TorusGeometry(.55, .05, 6, 28), flat('#3a2a4a')); valve.rotation.x = Math.PI / 2; valve.position.y = 3.1 + 7.6; b.add(valve);
  const scoop = new THREE.Mesh(new THREE.CylinderGeometry(.62, .5, .5, 24, 1, true), flat('#2a2a3a', { side: THREE.DoubleSide })); scoop.position.y = 3.25; b.add(scoop);
  // zarfın içi: brülör yanınca turuncu parlar
  const inner = new THREE.PointLight('#ff9040', 0, 9, 1.4); inner.position.y = 5.5; b.add(inner);
  const step = new THREE.Mesh(new THREE.BoxGeometry(.42, STEP_H, .36), painted(wickerTex())); step.position.set(-.24, .06 + STEP_H / 2, .12); b.add(step);
  b.userData = { flame, fl, snowRim, cap, inner };
  return b;
}

// ---------------------------------------------------------------- VADİ (x = 0)
function buildValley(scene) {
  const g = new THREE.Group(); scene.add(g);
  const ground = new THREE.Mesh(new THREE.PlaneGeometry(160, 160), painted(groundTex([30, 30]))); ground.rotation.x = -Math.PI / 2; g.add(ground);
  dyn.caps0 = [];
  for (const [x, z, h, r] of [[-3.6, -3.2, 6.5, .9], [4.4, -4.6, 8, 1.0], [-6.8, 2.2, 5.5, .8], [7.2, 1.0, 6, .85], [1.8, -9.5, 9, 1.1], [-2.8, -11, 7, .9]]) chimney(g, x, z, h, r, Math.round(x * 7 + z * 3 + 50), dyn.caps0);
  valley(g, 40, 30, 70, dyn.caps0, { minD: 13 });
  for (const s of dyn.caps0) s.visible = false;
  dyn.b0 = balloon(); g.add(dyn.b0);
  const far = new THREE.Mesh(new THREE.CylinderGeometry(70, 70, 120, 48, 1, true), vistaMat(dawnTex(), { yaw: 0, az: Math.PI * 2, el: [-30 * Math.PI / 180, 60 * Math.PI / 180], gain: 1.05 }));
  far.material.side = THREE.BackSide; far.position.set(0, 10, 0); g.add(far);
  const L = new THREE.Group(); L.add(new THREE.HemisphereLight('#c0c8f4', '#b89a7a', 2.0));
  const SUN = [.5, -.42, -.75]; dyn.vSun = V(...SUN).normalize();
  const s = sun('#ffcc90', 3.4, SUN, [0, 0, 0], { ext: 14 }); L.add(s); L.add(s.target);
  scene.add(L); sets.valley = { g, L }; shadows(g);
}

// ---------------------------------------------------------------- GÖK (x = 200): balon havada, vadi 45 m aşağıda
function buildSky(scene) {
  const g = new THREE.Group(); g.position.x = 200; scene.add(g);
  dyn.b1 = balloon(); g.add(dyn.b1);
  const below = new THREE.Group(); below.position.y = -45; g.add(below);
  dyn.gSnow = painted(groundTex([40, 40], 1)); dyn.gDry = painted(groundTex([40, 40]));
  dyn.floor1 = new THREE.Mesh(new THREE.PlaneGeometry(400, 400), dyn.gDry); dyn.floor1.rotation.x = -Math.PI / 2; below.add(dyn.floor1);
  dyn.caps1 = []; valley(below, 140, 90, 90, dyn.caps1, { minD: 4, hmin: 5, hmax: 13 });
  const mk = (tex, el0, el1) => { const m = new THREE.Mesh(new THREE.CylinderGeometry(150, 150, 400, 48, 1, true), vistaMat(tex, { yaw: 0, az: Math.PI * 2, el: [el0 * Math.PI / 180, el1 * Math.PI / 180], gain: 1.05 })); m.material.side = THREE.BackSide; g.add(m); return m; };
  dyn.skyDawn = mk(aerialDawnTex(), -60, 60); dyn.skyWhite = mk(whiteTex(), -60, 60);
  const L = new THREE.Group(); dyn.hemi1 = new THREE.HemisphereLight('#c0c8f4', '#b89a7a', 2.0); L.add(dyn.hemi1);
  const SUN = [.5, -.42, -.75]; dyn.sSun = V(...SUN).normalize();
  dyn.sun1 = sun('#ffcc90', 3.4, SUN, [200, 0, 0], { ext: 6 }); L.add(dyn.sun1); L.add(dyn.sun1.target);
  scene.add(L); sets.sky = { g, L }; shadows(g);
}

// ---------------------------------------------------------------- kamera
const ABOVE = 0; // gökte sepet tabanı
function cameraPath() {
  const k = [
    // KANCA: karlı gök → gözü kapalı Limon → yelede kar → aşağıda kar şapkalı peribacaları
    { t: 0, pos: [205.5, 1.0, 10.5], look: [200, 3.6, 0], fov: 56, creep: .25, drift: .08 },
    { t: P(1, .3), dur: .3, move: 'whip', pos: [200.3, 1.25, 1.75], look: [200.28, 1.05, 0], fov: 42, creep: .3 },
    { t: P(1, .58), dur: .5, pos: [200.32, 1.25, 1.2], look: [200.3, 1.2, 0], fov: 40, creep: .32 },
    { t: P(1, .82), dur: .3, move: 'whip', pos: [201.15, 1.7, .35], look: [214, -32, -22], fov: 58, creep: .22 },
    // "Bakın,": şafak, yerdeki balon, ikisi yürüyerek gelir
    { t: PS(2) + .15, dur: .32, move: 'whip', pos: [-2.6, 1.3, 7.4], look: [.2, 2.4, 0], fov: 56, creep: .2 },
    { t: PE(2), dur: PE(2) - PS(2) - .2, pos: [-1.0, 1.3, 5.0], look: [.15, 1.35, .6], fov: 54, creep: .22 },
    // ateş gürler (brülör yakın) → sepet kenarından aşağı: yer küçülür
    // ateş gürler: dışarıdan ikili, alev üstte; Limon irkilir
    { t: PS(3) + .1, dur: .3, move: 'whip', pos: [.3, 1.3, 2.35], look: [.05, 1.55, 0], fov: 54, creep: .28 },
    // sepet kenarının arkasından aşağı: kenar ön planda, vadi küçülür
    { t: P(3, .52), dur: .45, move: 'whip', pos: [.2, 1.32, .28], look: [3.0, -2.6, 6.2], fov: 60, creep: .15 },
    // Limon sepetin dibinde
    { t: PS(4) + .12, dur: .3, move: 'whip', pos: [200.18, 1.38, 1.05], look: [200.3, .62, -.05], fov: 46, creep: .3 },
    // Pumpkin ona bakar: sepetin dışından ikili
    { t: PS(5) + .1, dur: .5, pos: [199.25, 1.6, 1.75], look: [200.05, .72, 0], fov: 50, creep: .26 },
    // gök beyazlar, kar: geri ve yukarı
    { t: PS(6) + .2, dur: 1.0, pos: [203.6, 2.4, 8.2], look: [200, 3.0, 0], fov: 54, creep: .22 },
    // soğuk şeker: Limon yakın, yukarı bakar
    { t: PS(7) - .05, dur: .3, move: 'whip', pos: [200.34, 1.32, 1.3], look: [200.3, 1.28, 0], fov: 42, creep: .32 },
    // gözlerini açtı: aşağıda kar şapkalı peribacaları
    { t: P(8, .3), dur: .35, move: 'whip', pos: [201.15, 1.7, .35], look: [214, -32, -22], fov: 60, creep: .2 },
    // "Bir daha binelim mi?" / "Önce bir inelim."
    { t: PS(9) - .1, dur: .3, move: 'whip', pos: [200.05, 1.3, 2.15], look: [200.05, 1.1, 0], fov: 46, creep: .28 },
    { t: PS(10) + .05, dur: .5, pos: [199.8, 1.3, 1.75], look: [199.85, 1.15, 0], fov: 44, creep: .3 },
    { t: PE(10) + .4, dur: .45, pos: [200.05, 1.3, 2.25], look: [200.05, 1.1, 0], fov: 48, creep: .25 },
    // son: balon karın içinde uzaklaşır
    { t: PS(11) + .05, dur: .32, move: 'whip', pos: [204, 1.2, 12], look: [200, 3.4, 0], fov: 50, creep: .15 },
    { t: DUR, dur: DUR - PS(11) - .4, pos: [205, 1.6, 15], look: [200.5, 4.2, -2], fov: 52, creep: .12 },
  ];
  const cp = new CamPath(k, { fps: FPS });
  cp.kick(PS(3) + .1, .8);
  return cp;
}

// ---------------------------------------------------------------- SETUP
export async function setup(ctx) {
  C = ctx;
  for (const w of ctx.words) { const p = PT[w.part] ||= { s: w.start, e: w.end }; p.s = Math.min(p.s, w.start); p.e = Math.max(p.e, w.end); }
  DUR = Math.ceil((ctx.words[ctx.words.length - 1].end + 1.8) * FPS) / FPS;
  const { scene } = ctx;
  scene.background = new THREE.Color('#e8c8c0');
  buildValley(scene); buildSky(scene);
  for (const n of Object.keys(LOOK)) cast[n] = new Toon(LOOK[n], scene);
  cast.limonSit = new Toon(LIMON_SIT, scene);
  // soğukta ağız buharı: konuşan ya da nefes alan karakterin ağzından yükselip dağılan beyaz bulutçuk
  fx.breath = new Smoke(scene, { color: '#ffffff', maxPoints: 260, H: ctx.H, near: .3 });
  for (const who of ['pumpkin', 'limon']) fx.breath.wisps.push({ n: 50, size: .045, alpha: .32, speed: .45, on: t => snowy(t) > .5 && !!dyn.mouth?.[who], fade: t => snowy(t),
    path: (u, t, i) => { const m = dyn.mouth[who], ph = (u * 1.4 + i * .13) % 1; return [m.x + ph * .12 + Math.sin(i) * .03, m.y + ph * .22, m.z + .05 + ph * .08]; } });
  // yeledeki kar taneleri: küçük beyaz kartlar
  dyn.flakes = []; const fm = new THREE.MeshBasicMaterial({ color: '#ffffff' });
  for (let i = 0; i < 9; i++) { const m = new THREE.Mesh(new THREE.CircleGeometry(.018 + (i % 3) * .006, 10), fm); m.layers.set(1); m.visible = false; scene.add(m); dyn.flakes.push(m); }
  // kar: kameranın çevresinde düşen yumuşak noktalar (iki katman: yakın iri, uzak ince)
  fx.snow = new Smoke(scene, { color: '#ffffff', maxPoints: 2600, H: ctx.H, near: .6 });
  const hash = (i, k) => { const x = Math.sin(i * 12.9898 + k * 78.233) * 43758.5453; return x - Math.floor(x); };
  const flakes = (n, size, rad, speed) => fx.snow.wisps.push({ n, size, alpha: .95, speed, on: t => snowy(t) > 0, fade: t => snowy(t),
    path: (u, t, i) => { const c = dyn.camPos || V(200, 1, 3), a = hash(i, 1) * 6.28, d = .7 + hash(i, 2) * rad;
      return [c.x + Math.cos(a) * d + Math.sin(t * .7 + i) * .15, c.y + 3 - u * 6 + hash(i, 3) * .4, c.z - .5 - Math.abs(Math.sin(a)) * d + Math.cos(t * .5 + i * 2) * .12]; } });
  flakes(900, .03, 4, .12); flakes(1200, .06, 14, .07);
  // brülörün ışıltısı
  fx.burnGlow = glow(scene, [0, 3.0, 0], '#ffb050', 1.6, 0);
  dyn.cam = cameraPath();
  const cue = (t, type, extra = {}) => CUES.push({ t: +t.toFixed(3), type, ...extra });
  // ilk üç whoosh bölümleri belirler (şafak, gök, son)
  cue(PS(2) - .05, 'whoosh'); cue(PS(4) - .05, 'whoosh'); cue(PS(11) - .2, 'whoosh');
  cue(P(1, .3) - .15, 'rise', { dur: .3 }); cue(P(1, .82) - .15, 'rise', { dur: .3 }); cue(PS(7) - .2, 'rise', { dur: .3 }); cue(P(8, .3) - .15, 'rise', { dur: .3 }); cue(PS(9) - .2, 'rise', { dur: .3 });
  cue(PS(2), 'birds', { dur: PE(2) - PS(2) + .4 });
  cue(.3, 'burner', { dur: 1.3 }); cue(PS(3) + .05, 'boom'); cue(PS(3) + .05, 'burner', { dur: 1.3 }); cue(PS(5) - .2, 'burner', { dur: .8 });
  cue(PS(4), 'tremble', { dur: PE(4) - PS(4) });
  cue(0, 'wind', { dur: PS(2) }); cue(PS(4), 'wind', { dur: DUR - PS(4) });
  cue(PS(6), 'shimmer'); cue(P(7, .6), 'snap'); cue(P(8, .3), 'shimmer');
  cue(PE(10) + .12, 'laugh', { dur: .9 }); cue(PE(11) - .2, 'shimmer');
  cue(P(3, .3), 'creak'); cue(P(3, .7), 'creak');
  for (let k = PS(4) + .4; k < DUR - 1; k += 2.6 + ((k * 7) % 1.3)) cue(k, 'creak');
  cue(PS(6), 'hush', { dur: P(8, .5) - PS(6) });
}

// ---------------------------------------------------------------- KARE KARE
// kar yoğunluğu 0..1: kancada ve P6'dan sonra
function snowy(t) { return t < PS(2) ? 1 : t < PS(6) ? 0 : ramp(t, PS(6), PS(6) + 1.6); }
const vis = (s, on) => { sets[s].g.visible = on; sets[s].L.visible = on; };
function camSet(cam) { return cam.position.x > 100 ? 'sky' : 'valley'; }
const WARM = '#ffc67a', COOL = '#dfe6f4';

export function frame(t, ctx) {
  const { cam } = ctx, cp = dyn.cam;
  const st = cp.apply(cam, t);
  // kalkış: P3'te balon (ve kamera) yükselir
  const lift = here0(t) ? 16 * ramp(t, P(3, .15), PE(3) + .5) ** 1.4 : 0;
  if (camSet(cam) === 'valley') cam.position.y += lift;
  const here = camSet(cam);
  dyn.camPos = cam.position;
  for (const s of ['valley', 'sky']) vis(s, s === here);
  for (const c of Object.values(cast)) c.hide();
  const env = ctx.env, talk = (a, b) => t >= a && t <= b ? flap(env, t) : 0;
  const bl = (seed, ...sw) => blinkAt(t, seed, sw);
  const sn = snowy(t), pk = cast.pumpkin, ln = cast.limon;
  for (const f of dyn.flakes) f.visible = false;
  // brülör: P3'te uzun ateş, P5 başında kısa
  const burn = (t >= .3 && t < 1.6) || (t >= PS(3) && t < PS(3) + 1.3) || (t >= PS(5) - .2 && t < PS(5) + .6) ? .75 + .25 * Math.sin(t * 47) : 0;
  for (const b of [dyn.b0, dyn.b1]) { b.userData.flame.visible = burn > 0; const big = t < 1.6 ? 1.7 : 1; b.userData.flame.scale.set(big, (.7 + burn * .6) * big * 1.2, big); b.userData.fl.intensity = burn * 9; }

  const innerOn = burn * 6;
  for (const b of [dyn.b0, dyn.b1]) { b.userData.inner.intensity = innerOn; for (const r of b.userData.snowRim) r.visible = sn > .45; b.userData.cap.visible = sn > .35; b.userData.cap.scale.set(1, .5 * Math.min(1, sn), 1); }
  dyn.mouth = {};
  const cold = sn > .5;
  ln.look.blush = cold ? '#f0a0a0' : undefined;                       // soğukta yanak kızarır
  const shiver = cold && t < P(8, .4) ? Math.sin(t * 55) * .9 : 0;   // titreme
  const fr = (toon, drop) => toon.toWorld(0, 262 + drop, .06);       // ağız hizası (buhar için)

  if (here === 'valley') {
    dyn.b0.position.y = lift;
    fx.burnGlow.position.set(0, 3.0 + lift, 0); fx.burnGlow.material.opacity = burn * .9;
    if (t < PS(3)) {
      // ikisi balona yürür
      const u = ramp(t, PS(2), PE(2) + .2), walking = u > 0 && u < 1;
      pk.show(); pk.place(-.75 + (1 - u) * -.4, 0, .95 + (1 - u) * 2.4, cam);
      pk.draw({ expr: 'smile', look: .4, lookY: -.5, blink: bl(1), bob: walking ? -Math.abs(Math.sin(t * 9)) * 10 : 0, armL: walking ? [14 + Math.sin(t * 9) * 12, 8] : [20, 20], armR: walking ? [14 - Math.sin(t * 9) * 12, 8] : [60, 40],
        lit: 1, shade: COOL, rim: { color: WARM, a: .4 } });
      pk.castFrom(dyn.vSun, true);
      ln.show(); ln.place(.4 + (1 - u) * .1, 0, 1.3 + (1 - u) * 2.6, cam);
      ln.draw({ expr: u > .7 ? 'worried' : 'smile', look: -.4, lookY: -.6, blink: bl(2), bob: walking ? -Math.abs(Math.sin(t * 9 + 1)) * 12 : 0, wag: Math.sin(t * 4),
        armL: [20, 20], armR: [20, 20], lit: 1, shade: COOL, rim: { color: WARM, a: .4 } });
      ln.castFrom(dyn.vSun, true);
    } else {
      // sepetin içinde, balonla yükselir: Pumpkin kasanın üstünde, Limon tabanda; ikisi de bir şeye basıyor
      const jolt = t - PS(3), jump = jolt > 0 && jolt < .45 ? -Math.sin(jolt / .45 * Math.PI) * 46 : 0;   // brülör gürleyince irkilme
      pk.show(); pk.place(-.24, FLOOR + STEP_H + lift, .12, cam);
      pk.draw({ expr: jolt < .5 ? 'surprised' : 'grin', look: .35, lookY: -.3, blink: bl(3), armR: [150, 30], armL: [40, 30], bob: jump * .4, lit: 1, shade: COOL, rim: { color: '#ffb060', a: .55 } });
      ln.show(); ln.place(.3, FLOOR + lift, -.05, cam);
      ln.draw({ expr: jolt < .9 ? 'surprised' : 'worried', look: -.3, lookY: .4, sweat: 1, blink: jolt < .9 ? 0 : bl(4), bob: jump, armL: jolt < .9 ? [160, 40] : [60, 80], armR: jolt < .9 ? [160, 40] : [60, 80],
        lit: 1, shade: COOL, rim: { color: '#ffb060', a: .55 }, lean: Math.sin(t * 40) * (jolt < .9 ? .3 : .8) });
    }
    C.scene.fog = new THREE.FogExp2('#f0c8b0', .012);
  } else {
    const away = t >= PS(11) ? ramp(t, PS(11), DUR + 2) : 0;
    dyn.b1.position.set(-away * 3.5, away * 3, -away * 9);
    const bx = 200 - away * 3.5, by = away * 3, bz = -away * 9;
    fx.burnGlow.position.set(bx, 3.0 + by, bz); fx.burnGlow.material.opacity = Math.min(1, burn * (t < 1.6 ? 1.3 : .9)); fx.burnGlow.scale.setScalar(t < 1.6 ? 2.2 : 1);
    // gök ve ışık: şafak → beyaz
    dyn.skyDawn.visible = sn < .5; dyn.skyWhite.visible = sn >= .5;
    dyn.sun1.intensity = 3.4 * (1 - sn * .65); dyn.hemi1.intensity = 2.0 + sn * .9;
    dyn.hemi1.color.set(sn > .5 ? '#e6ecf8' : '#c0c8f4');
    for (const c of dyn.caps1) c.visible = sn > .3;
    dyn.floor1.material = sn > .3 ? dyn.gSnow : dyn.gDry;
    // Limon: P4–P6 sepetin dibinde OTURUR (büzülmüş kart); kancada ve P7'den sonra tabanda ayakta
    const crouch = t >= PS(4) && t < PS(7) - .2;
    // göz açılışı adımlı: kapalı → aralık (kaçamak bakış) → açık ve şaşkın → gülümseme
    const eyesShut = t < PS(2) || (t >= PS(6) && t < PS(8) + .05), peek = t >= PS(8) + .05 && t < PS(8) + .65;
    const lookUp = t >= PS(7) - .2 && t < P(8, .3);
    const L = crouch ? cast.limonSit : ln, Ldrop = crouch ? 230 : 150;
    const lExpr = eyesShut ? (lookUp ? 'surprised' : 'worried') : peek ? 'worried' : t >= PE(10) + .1 ? 'laugh' : t >= PS(9) ? 'grin' : t < P(8, .55) ? 'surprised' : 'smile';
    L.show();
    if (crouch) L.place(bx + .3, by + FLOOR - (1000 - 820) / 1000 * 1.45, bz - .05, cam);
    else L.place(bx + .3, by + FLOOR, bz - .05, cam);
    L.draw({ expr: lExpr, blink: eyesShut ? 1 : peek ? .5 : bl(5, P(8, .2), PS(9)), look: crouch ? -.5 : -.3, lookY: lookUp ? -.9 : crouch ? -.2 : -.1, gazeY: lookUp ? -1 : 0,
      sweat: crouch ? 1 : 0, mouth: Math.max(talk(PS(4), PE(4)), talk(PS(7), PE(7)), talk(PS(9), PE(9)), t >= PE(10) + .1 ? .7 : 0), laughMarks: t >= PE(10) + .1 ? .9 : 0,
      lean: (crouch ? Math.sin(t * 40) * .6 : 0) + shiver, wag: Math.sin(t * 4), bob: t >= PE(10) + .1 ? -Math.abs(Math.sin(t * 13 + 1)) * 10 : 0, cold: cold ? 1 : 0,
      armL: lookUp ? [150, 30] : crouch ? [120, 70] : cold && t < P(8, .4) ? [70, 110] : [20, 20], armR: crouch ? [120, 70] : cold && t < P(8, .4) ? [70, 110] : [20, 20],
      lit: 1, shade: sn > .5 ? '#d8dcec' : COOL, rim: { color: sn > .5 ? '#ffffff' : WARM, a: .35 } });
    L.castFrom(dyn.sSun, true);
    pk.show(); pk.place(bx - .24, by + FLOOR + STEP_H, bz + .12, cam);
    pk.draw({ expr: t >= PE(10) + .1 ? 'laugh' : t >= PS(10) ? 'grin' : t >= PS(5) && t < PS(6) ? 'worried' : t >= PS(6) && t < PS(7) ? 'surprised' : 'smile',
      look: .55, lookY: t >= PS(4) && t < PS(6) ? .7 : -.1, blink: bl(6, PS(6), PS(10)), mouth: Math.max(talk(PS(10), PE(10)), t >= PE(10) + .1 ? .7 : 0), laughMarks: t >= PE(10) + .1 ? .9 : 0,
      bob: t >= PE(10) + .1 ? -Math.abs(Math.sin(t * 13)) * 10 : 0, lean: shiver * .5, armL: [24, 24], armR: t >= PS(6) && t < PS(7) ? [130, 30] : t >= PS(4) && t < PS(6) ? [80, 60] : [40, 40],
      lit: 1, shade: sn > .5 ? '#d8dcec' : COOL, rim: { color: sn > .5 ? '#ffffff' : WARM, a: .35 } });
    pk.castFrom(dyn.sSun, true);
    if (cold) { dyn.mouth.pumpkin = fr(pk, 120); dyn.mouth.limon = fr(L, Ldrop); }
    // yelede kar: kancada ve P6'dan sonra (yele hangi kartta ise ona)
    if (sn > .2) {
      const n = Math.round(dyn.flakes.length * Math.min(1, sn));
      for (let i = 0; i < n; i++) { const f = dyn.flakes[i], a = i * 2.39; f.position.copy(L.toWorld(Math.cos(a) * 120 * (.5 + (i % 3) * .25), 60 + Ldrop + Math.sin(a) * 70, .03)); f.lookAt(cam.position); f.visible = true; }
    }
    C.scene.fog = new THREE.FogExp2(sn > .5 ? '#eef2f8' : '#f0d0c0', .006 + sn * .012);
  }
  fx.breath.update(t);
  fx.snow.update(t);
  // ---- lens ve renk
  const subj = here === 'valley' ? V(0, 1 + lift, .5) : V(200.1, 1.1, 0);
  const look = { focus: cam.position.distanceTo(subj), coc: 4, range: 5, sat: here === 'valley' ? 1.2 : 1.15 - sn * .05, lift: sn > .5 ? [.11, .115, .14] : [.1, .09, .12], bloom: .8, vignette: .18 };
  look.tint = sn > .5 ? [.98, 1.0, 1.04] : [1.03, 1.0, .97];
  look.blur = st.moving > .15 ? 16 : 0;
  return look;
}
// vadi setinde miyiz (zamana göre)
function here0(t) { return t >= PS(2) && t < PS(4); }
