// toon.js — flat egg-head characters drawn in Canvas 2D, shown as camera-facing cards in the 3D world.
// Design space: x from the centre line, y from 0 (above the head) to 1000 (the soles). The canvas is wider and
// taller than the figure (768 x 1184 design units) so tall hats and props held at arm's length never clip.
// Measured on the reference close-ups (STIL_KITABI §5):
//   head   wider than tall (h / w ≈ 0.93), NOT an ellipse: a slightly pointed crown, a fuller jaw that narrows to the chin,
//          a bulge on the side the face is turned to. Pure white, a soft lavender crescent (x0.89) at the far edge only
//   line   plum, ≈ 5 % of the head's width on average, about 3 times heavier underneath / away from the light than on top
//   eye    the lower HALF of a dark disc hanging from a straight lid line (the deadpan look), 0.28 head widths apart
//   face   slides toward where the character looks (3/4 turn); the eye on that side gets narrower
//   body   a pill narrower than the head, stick limbs as thick as the outline, mitten hands, 3.5 heads tall
// (analiz/karakter.md has the numbers and where each one comes from.)
import * as THREE from 'three';

export { shade, shaded, under, ink };
export const PLUM = '#2a1a2c';
const CW = 768, CH = 1184, TOP = 160, SOLE = 1000;   // TOP = head-room above design y = 0
const RES = 1.5;                                      // canvas pixels per design unit (close-ups stay crisp)
const OUT = 13;                                       // outline width of hats, beards, props
const THIN = 7.5, HEAVY = 10.5;                       // head / body outline: THIN all round, up to THIN + HEAVY on the heavy side
const LIMB = 13;                                      // arm / leg width
const D2R = Math.PI / 180;
const clamp = (x, a, b) => Math.max(a, Math.min(b, x));

export const LOOKS = {}; // filled by stories: name -> look

function shade(hex, k) { const c = new THREE.Color(hex); c.multiplyScalar(k); return '#' + c.getHexString(); }
function blurOn(g, px) { g.filter = `blur(${px * RES}px)`; }

// The head's contour: a superellipse whose crown (n < 2) is a little pointed and whose jaw (n > 2) is fuller,
// tapered toward the chin (egg) and bulging toward the side the face looks at (asym). v = the character's own variation.
function headPath(g, w, h, asym = 0, v = {}) {
  const a = w / 2, b = h / 2 * (v.r || 1), egg = v.egg ?? -.11, nT = v.nT ?? 1.75, nB = v.nB ?? 2.3, N = 72, P = [];
  for (let i = 0; i < N; i++) {
    const t = i / N * Math.PI * 2, c = Math.cos(t), sn = Math.sin(t), n = sn < 0 ? nT : nB;
    let X = Math.sign(c) * Math.abs(c) ** (2 / n); const Y = Math.sign(sn) * Math.abs(sn) ** (2 / n);
    X *= (1 + egg * Y) * (1 + asym * X * (.55 + .45 * Y));           // the bulge sits at cheek and jaw, not at the crown
    P.push([a * X, b * Y]);
  }
  g.beginPath();
  for (let i = 0; i <= N; i++) { const p = P[i % N], q = P[(i + 1) % N], m = [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2]; i ? g.quadraticCurveTo(p[0], p[1], m[0], m[1]) : g.moveTo(m[0], m[1]); }
  g.closePath();
}
// A thick-and-thin outline. The reference line is about three times heavier underneath and on the side away from the light
// than on top. under() lays a plum copy of the shape, pushed that way, BEHIND the fill; ink() then draws the thin line.
function under(g, path, lit, k = 1) {
  g.save(); g.translate(-lit * HEAVY * .55 * k, HEAVY * .83 * k);
  g.fillStyle = PLUM; g.strokeStyle = PLUM; g.lineWidth = THIN; g.lineJoin = 'round'; path(); g.fill(); g.stroke(); g.restore();
}
function ink(g, path) { g.strokeStyle = PLUM; g.lineWidth = THIN; g.lineJoin = 'round'; path(); g.stroke(); }
function variation(look) {                 // every character's head differs a little (seeded by its look)
  let hsh = 7; for (const ch of JSON.stringify(look)) hsh = (hsh * 31 + ch.charCodeAt(0)) % 9973;
  const r = k => ((hsh * (k + 3) * 7919) % 1000) / 1000 - .5;
  return { egg: -.11 + r(1) * .06, nT: 1.75 + r(2) * .24, nB: 2.3 + r(3) * .24, r: 1 + r(4) * .05 };
}

// Soft cel shading: fill the shape with the shade colour, then lay the lit colour over it as one big blurred
// ellipse pushed toward the light (lit: -1 = light from the left, 1 = from the right) and upward. What is left
// of the shade hugs the far edge and the underside, as on the reference heads.
function shaded(g, path, bounds, base, dark, { lit = -1, blur = 14, push = .1, lift = .07, grow = 1 } = {}) {
  path(); g.save(); g.clip();
  g.fillStyle = dark; g.fill();
  blurOn(g, blur); g.fillStyle = base;
  const b = bounds;
  g.beginPath(); g.ellipse(b.cx + lit * b.w * push, b.cy - b.h * lift, b.w * .5 * grow, b.h * .5 * grow, 0, 0, 6.29); g.fill();
  g.filter = 'none'; g.restore();
}
// Light from a lamp: a warm wash on the lit edge, inside the current path.
function rimLight(g, path, bounds, rim, lit) {
  if (!rim || !rim.a) return;
  path(); g.save(); g.clip();
  const b = bounds, x0 = b.cx + lit * b.w * .5, x1 = b.cx + lit * b.w * (.5 - (rim.w ?? .42));
  const gr = g.createLinearGradient(x0, 0, x1, 0); gr.addColorStop(0, rim.color); gr.addColorStop(1, 'rgba(0,0,0,0)');
  g.globalAlpha = rim.a; g.fillStyle = gr; g.fillRect(b.cx - b.w, b.cy - b.h, b.w * 2, b.h * 2);
  g.restore();
}

function limb(g, x0, y0, a1, a2, l1, l2, w, side) {
  // a1: upper angle from straight down (deg, + = away from body), a2: bend at the joint
  const s = side;
  const x1 = x0 + Math.sin(a1 * D2R) * l1 * s, y1 = y0 + Math.cos(a1 * D2R) * l1;
  const a = a1 + a2;
  const x2 = x1 + Math.sin(a * D2R) * l2 * s, y2 = y1 + Math.cos(a * D2R) * l2;
  g.strokeStyle = PLUM; g.lineWidth = w; g.lineCap = 'round'; g.lineJoin = 'round';
  g.beginPath(); g.moveTo(x0, y0); g.quadraticCurveTo(x1, y1, x2, y2); g.stroke();
  return [x2, y2, a * s];
}
function mitten(g, x, y, s) {            // a round hand with a thumb nub on the body side
  g.fillStyle = PLUM; g.beginPath(); g.arc(x, y, 17, 0, 6.29); g.fill();
  g.beginPath(); g.arc(x - s * 11, y - 13, 8.5, 0, 6.29); g.fill();
}

// ---------- props held in a hand (drawn in design units around the hand point) ----------
const PROPS = {
  brush(g, x, y, s) { g.save(); g.translate(x, y); g.rotate(-.5 * s); g.fillStyle = '#9a6a3a'; g.strokeStyle = PLUM; g.lineWidth = 6;
    g.beginPath(); g.roundRect(-6, -70, 12, 90, 5); g.fill(); g.stroke(); g.fillStyle = '#f2e6c8'; g.beginPath(); g.roundRect(-14, -112, 28, 46, 8); g.fill(); g.stroke(); g.restore(); },
  trowel(g, x, y, s) { g.save(); g.translate(x, y); g.rotate(.9 * s); g.fillStyle = '#7a5a3a'; g.strokeStyle = PLUM; g.lineWidth = 6;
    g.beginPath(); g.roundRect(-6, -8, 12, 40, 5); g.fill(); g.stroke(); g.fillStyle = '#b8bcc8'; g.beginPath(); g.moveTo(-22, 30); g.lineTo(22, 30); g.lineTo(0, 86); g.closePath(); g.fill(); g.stroke(); g.restore(); },
  lantern(g, x, y) { g.save(); g.translate(x, y); g.strokeStyle = PLUM; g.lineWidth = 6;
    g.beginPath(); g.moveTo(0, 0); g.lineTo(0, 22); g.stroke();
    const gr = g.createRadialGradient(0, 70, 4, 0, 70, 46); gr.addColorStop(0, '#fff6c8'); gr.addColorStop(1, '#f2a43a');
    g.fillStyle = gr; g.beginPath(); g.roundRect(-30, 22, 60, 90, 14); g.fill(); g.stroke();
    g.fillStyle = '#5a3a28'; g.beginPath(); g.roundRect(-36, 14, 72, 14, 6); g.fill(); g.stroke(); g.beginPath(); g.roundRect(-36, 108, 72, 14, 6); g.fill(); g.stroke(); g.restore(); },
  scroll(g, x, y, s) { g.save(); g.translate(x, y); g.rotate(-.35 * s); g.fillStyle = '#f1e2bd'; g.strokeStyle = PLUM; g.lineWidth = 6;
    g.beginPath(); g.roundRect(-14, -60, 28, 120, 12); g.fill(); g.stroke(); g.fillStyle = '#b8323a'; g.fillRect(-14, -4, 28, 9); g.restore(); },
  pen(g, x, y, s) { g.save(); g.translate(x, y); g.rotate(-.7 * s); g.strokeStyle = PLUM; g.lineWidth = 5; g.fillStyle = '#c99a5a';
    g.beginPath(); g.moveTo(-5, -60); g.lineTo(5, -60); g.lineTo(3, 24); g.lineTo(0, 34); g.lineTo(-3, 24); g.closePath(); g.fill(); g.stroke(); g.restore(); },
  simit(g, x, y, s) { g.save(); g.translate(x, y - 34); g.strokeStyle = PLUM; g.lineWidth = 7;
    g.fillStyle = '#c9803a'; g.beginPath(); g.arc(0, 0, 46, 0, 6.29); g.arc(0, 0, 20, 0, 6.29, true); g.fill('evenodd'); g.stroke(); g.beginPath(); g.arc(0, 0, 20, 0, 6.29); g.stroke();
    g.fillStyle = '#f6e7c2'; for (let i = 0; i < 16; i++) { const a = i * 2.4, r = 27 + (i * 7) % 15; g.beginPath(); g.ellipse(Math.cos(a) * r, Math.sin(a) * r, 3.4, 2, a, 0, 6.29); g.fill(); }
    g.restore(); },
  simitYarim(g, x, y, s) { g.save(); g.translate(x, y - 30); g.rotate(s * .5); g.strokeStyle = PLUM; g.lineWidth = 7; g.lineJoin = 'round';
    g.fillStyle = '#c9803a'; g.beginPath(); g.arc(0, 0, 46, Math.PI, 0); g.lineTo(20, 0); g.arc(0, 0, 20, 0, Math.PI, true); g.closePath(); g.fill(); g.stroke();
    g.fillStyle = '#f6e7c2'; for (let i = 0; i < 9; i++) { const a = Math.PI + i * .34 + .15, r = 27 + (i * 7) % 15; g.beginPath(); g.ellipse(Math.cos(a) * r, Math.sin(a) * r, 3.4, 2, a, 0, 6.29); g.fill(); }
    g.fillStyle = '#f2d9a8'; for (const sx of [-1, 1]) { g.beginPath(); g.ellipse(sx * 33, 0, 13, 5, 0, 0, 6.29); g.fill(); }
    g.restore(); },
  spoon(g, x, y, s) { g.save(); g.translate(x, y); g.rotate(.2 * s); g.strokeStyle = PLUM; g.lineWidth = 6; g.fillStyle = '#a8763e';
    g.beginPath(); g.roundRect(-5, -10, 10, 80, 5); g.fill(); g.stroke(); g.beginPath(); g.ellipse(0, 84, 16, 22, 0, 0, 6.29); g.fill(); g.stroke(); g.restore(); },
};

// ---------- hats ----------
function hat(g, kind, w, h, look, lit) {
  g.strokeStyle = PLUM; g.lineWidth = OUT - 1; g.lineJoin = 'round'; g.lineCap = 'round';
  if (kind === 'sarik' || kind === 'sarik-big') {     // wrapped white turban around a red felt crown
    const big = kind === 'sarik-big', tw = w * (big ? 1.12 : .98), th = h * (big ? .66 : .46), y0 = -h * .4, cy = y0 - th * .42;
    g.fillStyle = '#c23a40'; g.beginPath(); g.ellipse(0, cy - th * .5, tw * .2, th * .26, 0, 0, 6.29); g.fill(); g.stroke();
    g.fillStyle = '#e25a56'; g.beginPath(); g.ellipse(lit * tw * .05, cy - th * .58, tw * .09, th * .09, 0, 0, 6.29); g.fill();
    const wrap = () => { g.beginPath(); g.ellipse(0, cy, tw / 2, th * .58, 0, 0, 6.29); };
    shaded(g, wrap, { cx: 0, cy, w: tw, h: th * 1.16 }, '#ffffff', look.hatShade || '#cfc8dc', { lit, blur: 16, push: .11, lift: .1 });
    g.save(); wrap(); g.clip();
    g.strokeStyle = '#6f6488'; g.lineWidth = 4.2;                             // the cloth is wound from both sides and crosses at the front (thin dark lines: drawn, not shaded)
    const n = big ? 4 : 3;
    for (let k = 0; k < n; k++) for (const s of [-1, 1]) {
      const yy = cy + th * (.52 - k * (big ? .27 : .34));
      g.beginPath(); g.moveTo(s * tw * .56, yy - th * .34); g.quadraticCurveTo(s * tw * .3, yy - th * .3, s * tw * .03 * (k % 2 ? 1 : -1), yy); g.stroke();
    }
    g.restore();
    g.strokeStyle = PLUM; g.lineWidth = OUT - 1; wrap(); g.stroke();
  } else if (kind === 'kulah') {                       // short felt cap of a builder
    const col = look.hatColor || '#8a5a3a';
    const cap = () => { g.beginPath(); g.moveTo(-w * .44, -h * .4); g.quadraticCurveTo(-w * .4, -h * .92, 0, -h * .94); g.quadraticCurveTo(w * .4, -h * .92, w * .44, -h * .4); g.closePath(); };
    shaded(g, cap, { cx: 0, cy: -h * .67, w: w * .88, h: h * .54 }, shade(col, 1.12), shade(col, .7), { lit, blur: 12, push: .14, lift: .12 });
    g.strokeStyle = PLUM; cap(); g.stroke();
    g.fillStyle = shade(col, .62); g.beginPath(); g.roundRect(-w * .48, -h * .47, w * .96, h * .11, 12); g.fill(); g.stroke();
    g.strokeStyle = shade(col, 1.35); g.lineWidth = 3; g.setLineDash([9, 9]); g.beginPath(); g.moveTo(-w * .42, -h * .415); g.lineTo(w * .42, -h * .415); g.stroke(); g.setLineDash([]);
  } else if (kind === 'kasket' || kind === 'kep') {     // kasket: düz yassı şapka ve kısa siper; kep: lacivert üniforma kepi, beyaz bant
    const col = look.hatColor || (kind === 'kep' ? '#24305a' : '#6a5a48'), y0 = -h * .36;
    const top = () => { g.beginPath(); g.moveTo(-w * .5, y0); g.bezierCurveTo(-w * .52, y0 - h * .34, w * .5, y0 - h * .4, w * .54, y0 - h * .02); g.closePath(); };
    shaded(g, top, { cx: 0, cy: y0 - h * .18, w: w * 1.05, h: h * .4 }, col, shade(col, .62), { lit, blur: 10, push: .1 }); g.strokeStyle = PLUM; top(); g.stroke();
    if (kind === 'kep') { g.fillStyle = '#f2f2f6'; g.beginPath(); g.roundRect(-w * .5, y0 - h * .07, w * 1.02, h * .08, 6); g.fill(); g.stroke(); g.fillStyle = '#e8c24a'; g.beginPath(); g.arc(0, y0 - h * .2, w * .05, 0, 6.29); g.fill(); g.stroke(); }
    g.fillStyle = shade(col, .5); g.beginPath(); g.ellipse(w * .3, y0 + h * .02, w * .32, h * .06, -.05, 0, 6.29); g.fill(); g.stroke();
  } else if (kind === 'gezgin') {                      // gezgin sapkasi: genis kenarli, bantli
    const col = look.hatColor || '#c49a5a', y0 = -h * .34;
    const br = () => { g.beginPath(); g.ellipse(0, y0, w * .78, h * .13, 0, 0, 6.29); };
    shaded(g, br, { cx: 0, cy: y0, w: w * 1.5, h: h * .26 }, col, shade(col, .6), { lit, blur: 10 }); g.strokeStyle = PLUM; br(); g.stroke();
    const tp = () => { g.beginPath(); g.moveTo(-w * .42, y0 - h * .02); g.bezierCurveTo(-w * .44, y0 - h * .6, -w * .12, y0 - h * .5, 0, y0 - h * .42); g.bezierCurveTo(w * .12, y0 - h * .5, w * .44, y0 - h * .6, w * .42, y0 - h * .02); g.quadraticCurveTo(0, y0 + h * .08, -w * .42, y0 - h * .02); g.closePath(); };
    shaded(g, tp, { cx: 0, cy: y0 - h * .25, w: w * .9, h: h * .6 }, col, shade(col, .6), { lit, blur: 12, push: .12 }); g.strokeStyle = PLUM; tp(); g.stroke();
    g.save(); tp(); g.clip(); g.strokeStyle = '#8a2a2a'; g.lineWidth = h * .1; g.beginPath(); g.moveTo(-w * .5, y0 - h * .09); g.quadraticCurveTo(0, y0 + h * .02, w * .5, y0 - h * .09); g.stroke(); g.restore();
  } else if (kind === 'cook') {                        // a toque: puffy top, straight band
    const o = -h * .1;
    const puff = () => { g.beginPath(); g.moveTo(-w * .3, o - h * .5); g.bezierCurveTo(-w * .62, o - h * .62, -w * .46, o - h * 1.12, -w * .12, o - h * .98);
      g.bezierCurveTo(-w * .04, o - h * 1.2, w * .22, o - h * 1.18, w * .2, o - h * .98); g.bezierCurveTo(w * .5, o - h * 1.1, w * .6, o - h * .62, w * .3, o - h * .5); g.closePath(); };
    shaded(g, puff, { cx: 0, cy: o - h * .82, w: w * .96, h: h * .62 }, '#ffffff', '#d2ccdc', { lit, blur: 12, push: .12, lift: .1 });
    g.strokeStyle = PLUM; puff(); g.stroke();
    g.fillStyle = '#f6f3ee'; g.beginPath(); g.roundRect(-w * .33, o - h * .56, w * .66, h * .24, 10); g.fill(); g.stroke();
    g.strokeStyle = '#8f86a6'; g.lineWidth = 3.6; for (const x of [-.16, 0, .16]) { g.beginPath(); g.moveTo(w * x, o - h * .52); g.lineTo(w * x, o - h * .36); g.stroke(); }
  }
}

// ---------- Pumpkin / Limon eklentileri: uzun saç, yele, kulak, kuyruk, fular, bot ----------
// Uzun düz saç: başın arkasından bele kadar inen bir panel (gövdenin ARKASINDA çizilir).
function hairBack(g, cx, hy, hw, hh, waist, col, lit) {
  const shp = () => { g.beginPath(); g.moveTo(cx - hw * .5, hy - hh * .05);
    g.bezierCurveTo(cx - hw * .62, hy + hh * .6, cx - hw * .6, waist - 60, cx - hw * .5, waist);
    g.quadraticCurveTo(cx - hw * .25, waist + 22, cx, waist + 8); g.quadraticCurveTo(cx + hw * .25, waist + 22, cx + hw * .5, waist);
    g.bezierCurveTo(cx + hw * .6, waist - 60, cx + hw * .62, hy + hh * .6, cx + hw * .5, hy - hh * .05);
    g.bezierCurveTo(cx + hw * .5, hy - hh * .62, cx - hw * .5, hy - hh * .62, cx - hw * .5, hy - hh * .05); g.closePath(); };
  under(g, shp, lit, .7);
  shaded(g, shp, { cx, cy: (hy + waist) / 2, w: hw * 1.2, h: waist - hy + hh * .5 }, col, shade(col, .72), { lit, blur: 16, push: .16, lift: .05 });
  g.save(); shp(); g.clip(); g.strokeStyle = shade(col, .7); g.lineWidth = 3.4; g.lineCap = 'round';      // düz telli: ince dikey çizgiler
  for (let k = -5; k <= 5; k++) { const x = cx + k * hw * .1; g.beginPath(); g.moveTo(x, hy + hh * .2); g.quadraticCurveTo(x + k * 2, (hy + waist) / 2, x + k * 3, waist - 6); g.stroke(); }
  g.restore(); ink(g, shp);
}
// Başın üstündeki saç: ortadan ayrık, yüzü açık bırakan iki perde (başın içine kırpılır) + omuza inen yan tutamlar.
function hairFront(g, w, h, hp, col, lit, turn) {
  const ox = turn * w * .05, part = -h * .36;
  const cap = () => { g.beginPath(); g.moveTo(ox, part);
    g.quadraticCurveTo(ox - w * .3, part + h * .02, ox - w * .37, h * .18); g.lineTo(-w * .8, h * .18); g.lineTo(-w * .8, -h * .9); g.lineTo(w * .8, -h * .9); g.lineTo(w * .8, h * .18);
    g.lineTo(ox + w * .37, h * .18); g.quadraticCurveTo(ox + w * .3, part + h * .02, ox, part); g.closePath(); };
  g.save(); hp(); g.clip();
  shaded(g, cap, { cx: 0, cy: -h * .3, w: w * 1.1, h: h * .8 }, col, shade(col, .74), { lit, blur: 14, push: .12, lift: .12 });
  g.strokeStyle = shade(col, .68); g.lineWidth = 3.2; g.lineCap = 'round';
  for (const s of [-1, 1]) for (let k = 1; k <= 3; k++) { g.beginPath(); g.moveTo(ox + s * w * .03, part + 4); g.quadraticCurveTo(ox + s * w * (.12 + k * .08), part + h * .02, ox + s * w * (.2 + k * .09), h * .12); g.stroke(); }
  g.strokeStyle = PLUM; g.lineWidth = THIN; g.beginPath(); g.moveTo(ox - w * .37, h * .18); g.quadraticCurveTo(ox - w * .3, part + h * .02, ox, part); g.quadraticCurveTo(ox + w * .3, part + h * .02, ox + w * .37, h * .18); g.stroke();
  g.restore();
}
// Aslan yelesi: başın arkasında kıvırcık (fistolu) bir halka, iki yuvarlak kulak.
function mane(g, w, h, col, lit, ears) {
  const R = w * .74, n = 18;
  // kıvrım: her dilimin dışa taşan kontrol noktası
  const scallop = () => { g.beginPath(); let px, py;
    for (let i = 0; i <= n; i++) { const a = i / n * Math.PI * 2, x = Math.cos(a) * R, y = Math.sin(a) * R * .96 + h * .05;
      if (!i) g.moveTo(x, y); else { const am = (i - .5) / n * Math.PI * 2; g.quadraticCurveTo(Math.cos(am) * R * 1.22, Math.sin(am) * R * 1.16 + h * .05, x, y); } }
    g.closePath(); };
  if (ears) for (const s of [-1, 1]) {
    const ex = s * w * .5, ey = -h * .56, ear = () => { g.beginPath(); g.arc(ex, ey, w * .13, 0, 6.29); };
    under(g, ear, lit, .6); shaded(g, ear, { cx: ex, cy: ey, w: w * .26, h: w * .26 }, col, shade(col, .7), { lit, blur: 6 }); ink(g, ear);
    g.fillStyle = shade(col, .62); g.beginPath(); g.arc(ex, ey + 4, w * .065, 0, 6.29); g.fill();
  }
  under(g, scallop, lit, .9);
  shaded(g, scallop, { cx: 0, cy: h * .05, w: R * 2.3, h: R * 2.2 }, col, shade(col, .66), { lit, blur: 20, push: .12, lift: .1 });
  g.save(); scallop(); g.clip(); g.strokeStyle = shade(col, .62); g.lineWidth = 4; g.lineCap = 'round';
  for (let i = 0; i < n; i++) { const a = (i + .5) / n * Math.PI * 2; g.beginPath(); g.moveTo(Math.cos(a) * R * .62, Math.sin(a) * R * .6 + h * .05); g.quadraticCurveTo(Math.cos(a + .12) * R * .85, Math.sin(a + .12) * R * .82 + h * .05, Math.cos(a) * R * 1.02, Math.sin(a) * R * .98 + h * .05); g.stroke(); }
  g.restore(); g.strokeStyle = PLUM; g.lineWidth = OUT - 2; g.lineJoin = 'round'; scallop(); g.stroke();
}
// Püsküllü kuyruk: kalçadan dışarı kıvrılan çizgi + uçta kıvırcık püskül.
function tail(g, cx, y, s, col, wag) {
  const x0 = cx + s * 70, x1 = cx + s * 200, y1 = y - 40 + wag * 30, x2 = cx + s * 236, y2 = y - 150 + wag * 40;
  g.strokeStyle = PLUM; g.lineWidth = LIMB + 2; g.lineCap = 'round'; g.beginPath(); g.moveTo(x0, y); g.quadraticCurveTo(x1, y1 + 60, x2, y2); g.stroke();
  const dark = shade(col, .7);
  for (const [dx, dy, r] of [[0, -22, 26], [-20, -6, 20], [20, -4, 20], [-8, -44, 18], [14, -40, 18]]) {
    g.fillStyle = col; g.strokeStyle = PLUM; g.lineWidth = OUT - 4; g.beginPath(); g.arc(x2 + s * dx, y2 + dy, r, 0, 6.29); g.fill(); g.stroke();
    g.strokeStyle = dark; g.lineWidth = 3; g.beginPath(); g.arc(x2 + s * dx, y2 + dy, r * .5, .5, 3.6); g.stroke();
  }
}

// ---------- face ----------
//   lid 0..1 how far the lid bar sits into the eye · lt lid tilt (rad, + = inner end down)
//   by brow height (× head h, from the face centre) · bt brow tilt (+ = inner end down) · bc how arched
const EXPR = {
  neutral:   { eye: 'lid', lid: .30, lt: 0,    by: -.27, bt: 0,    bc: .5,  mouth: 'flat' },
  smile:     { eye: 'lid', lid: .22, lt: -.03, by: -.29, bt: -.06, bc: .9,  mouth: 'smile' },
  smug:      { eye: 'lid', lid: .47, lt: -.03, by: -.26, bt: -.04, bc: .6,  mouth: 'smirk', browUp: 1 },
  focused:   { eye: 'lid', lid: .40, lt: .10,  by: -.21, bt: .17,  bc: .3,  mouth: 'flat' },
  angry:     { eye: 'lid', lid: .38, lt: .24,  by: -.18, bt: .38,  bc: .2,  mouth: 'frown' },
  proud:     { eye: 'lid', lid: .36, lt: -.05, by: -.3,  bt: -.1,  bc: .9,  mouth: 'smile' },
  surprised: { eye: 'round', r: .108, by: -.37, bt: -.06, bc: 1.3, mouth: 'o' },
  worried:   { eye: 'round', r: .09, by: -.33, bt: -.34, bc: .4,  mouth: 'wavy' },
  laugh:     { eye: 'arc',  by: -.3,  bt: -.12, bc: 1.0, mouth: 'grin' },
  grin:      { eye: 'oval', by: -.33, bt: -.08, bc: 1.0, mouth: 'grin' },
};
function face(g, w, h, f, L) {
  const E = EXPR[f.expr] || EXPR.neutral;
  const turn = clamp(f.look || 0, -1, 1), tv = clamp(f.lookY || 0, -1, 1);
  const fx = turn * w * .1, fy = tv * h * .045 + (L.hat ? h * .035 : 0);                              // the face slides on the head
  const gx = (f.gazeX ?? turn) * w * .014, gy = (f.gazeY ?? tv) * w * .012;  // and the pupils a little more
  const lw = w * .038, ey = fy - h * .045, bk = f.blink || 0, shut = bk > .75, half = bk > .25 && !shut;   // a blink: half, shut, shut, half
  g.lineCap = 'round'; g.lineJoin = 'round'; g.strokeStyle = PLUM; g.fillStyle = PLUM;
  for (const s of [-1, 1]) {
    const far = Math.max(0, s * turn), q = 1 - .2 * far;                     // the eye he turns toward is squeezed
    const x = fx + s * w * (.14 - .02 * far);                               // eyes 0.28 head widths apart
    // brow: a tapered brush stroke
    const up = E.browUp && s === (turn < 0 ? -1 : 1) ? 1 : 0;
    const by = fy + h * (E.by - .06 * up) + (f.brow || 0) * h * -.04, bl = w * .09 * q, bt = E.bt * (up ? -.5 : 1);
    const xi = x - s * bl, xo = x + s * bl, yi = by + bt * bl * 1.1, yo = by - bt * bl * .5;
    const cxm = (xi + xo) / 2, cym = (yi + yo) / 2 - w * .024 * (E.bc + up * .8);
    const Q = t => [(1 - t) * (1 - t) * xi + 2 * t * (1 - t) * cxm + t * t * xo, (1 - t) * (1 - t) * yi + 2 * t * (1 - t) * cym + t * t * yo];
    g.strokeStyle = PLUM; g.lineWidth = lw * .75; g.beginPath(); g.moveTo(xi, yi); g.quadraticCurveTo(cxm, cym, xo, yo); g.stroke();
    g.lineWidth = lw * 1.3; g.beginPath(); for (let k = 0; k <= 6; k++) { const p = Q(.12 + k * .11); k ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1]); } g.stroke();
    // eye
    if (shut || E.eye === 'lid') {
      const lid = clamp((E.lid == null ? .3 : E.lid) + (f.lid || 0) + (half ? .38 : 0), 0, .95);
      const rx = w * .066 * q, ry = w * (.125 - .1 * lid), hl = w * .086 * q;      // the lid line is wider than the disc
      g.save(); g.translate(x, ey - w * .03); g.rotate(-s * (E.lt || 0));
      if (shut) { g.lineWidth = lw; g.beginPath(); g.moveTo(-hl, w * .03); g.quadraticCurveTo(0, w * .055, hl, w * .03); g.stroke(); }
      else {
        g.save(); g.beginPath(); g.rect(-rx * 3, 0, rx * 6, ry * 3); g.clip();
        g.beginPath(); g.ellipse(gx * q * 1.4, gy * .5, rx, ry, 0, 0, 6.29); g.fill(); g.restore();   // the lower half of a disc
        g.lineWidth = lw; g.beginPath(); g.moveTo(-hl, 0); g.lineTo(hl, 0); g.stroke();
      }
      g.restore();
    } else if (E.eye === 'round') {                                           // wide open: two white discs that touch
      const r = w * E.r * (1 - .1 * far), xr = fx + s * r * .98 + turn * w * .01;
      g.fillStyle = '#ffffff'; g.lineWidth = lw * .8; g.beginPath(); g.arc(xr, ey, r, 0, 6.29); g.fill(); g.stroke();
      g.fillStyle = PLUM; g.beginPath(); g.arc(xr + gx * 1.8, ey + gy * 1.8 + w * .004, w * .03, 0, 6.29); g.fill();
    } else if (E.eye === 'arc') {                                             // squeezed shut by a laugh
      g.lineWidth = lw; g.beginPath(); g.moveTo(x - w * .062 * q, ey + w * .014); g.quadraticCurveTo(x, ey - w * .07, x + w * .062 * q, ey + w * .014); g.stroke();
    } else {                                                                  // tall open ovals
      g.beginPath(); g.ellipse(x + gx, ey + gy, w * .046 * q, w * .074, 0, 0, 6.29); g.fill();
    }
  }
  if (L.blush) { g.save(); g.globalAlpha = .5; g.fillStyle = L.blush; for (const s of [-1, 1]) { g.beginPath(); g.ellipse(fx + s * w * .25, fy + h * .1, w * .07, w * .042, 0, 0, 6.29); g.fill(); } g.restore(); }
  // mouth
  const mx = fx + turn * w * .03, my = fy + h * .2, m = clamp(f.mouth || 0, 0, 1), sg = turn < 0 ? -1 : 1;
  g.strokeStyle = PLUM; g.lineWidth = lw * .95;
  const kind = E.mouth;
  if (kind === 'grin') {
    const k = .55 + .45 * Math.max(m, f.expr === 'laugh' ? .5 : .3), mw = w * .135, mh = w * .13 * k;
    const shp = () => { g.beginPath(); g.moveTo(mx - mw, my - w * .03); g.lineTo(mx + mw, my - w * .03); g.quadraticCurveTo(mx + mw * .92, my + mh, mx, my + mh); g.quadraticCurveTo(mx - mw * .92, my + mh, mx - mw, my - w * .03); g.closePath(); };
    shp(); g.fillStyle = '#5a1f2e'; g.fill();
    g.save(); shp(); g.clip();
    g.fillStyle = '#e06a74'; g.beginPath(); g.ellipse(mx, my + mh * 1.05, mw * .6, mh * .5, 0, 0, 6.29); g.fill();
    g.fillStyle = '#ffffff'; g.fillRect(mx - mw, my - w * .04, mw * 2, w * .058);
    g.lineWidth = lw * .45; for (let i = -2; i <= 2; i++) { g.beginPath(); g.moveTo(mx + i * mw * .36, my - w * .04); g.lineTo(mx + i * mw * .36, my + w * .018); g.stroke(); }
    g.beginPath(); g.moveTo(mx - mw, my + w * .018); g.lineTo(mx + mw, my + w * .018); g.stroke();
    g.restore(); g.lineWidth = lw * .95; shp(); g.stroke();
  } else if (m > .08 || kind === 'o') {
    const k = kind === 'o' ? Math.max(.75, m) : m;
    g.fillStyle = '#5a1f2e';
    g.beginPath(); g.ellipse(mx, my + w * .012, w * (.04 + k * .022), w * (.016 + k * .05), 0, 0, 6.29); g.fill(); g.stroke();
    if (k > .45) { g.save(); g.clip(); g.fillStyle = '#e06a74'; g.beginPath(); g.ellipse(mx, my + w * (.03 + k * .05), w * .045, w * .034, 0, 0, 6.29); g.fill(); g.restore(); }
  } else {
    g.beginPath();
    if (kind === 'smile') { g.moveTo(mx - w * .075, my - w * .012); g.quadraticCurveTo(mx, my + w * .06, mx + w * .075, my - w * .012); }
    else if (kind === 'smirk') { g.moveTo(mx - sg * w * .035, my + w * .012); g.quadraticCurveTo(mx + sg * w * .04, my + w * .05, mx + sg * w * .088, my - w * .028);
      g.moveTo(mx + sg * w * .075, my - w * .046); g.lineTo(mx + sg * w * .104, my - w * .012); }
    else if (kind === 'frown') { g.moveTo(mx - w * .058, my + w * .022); g.quadraticCurveTo(mx, my - w * .036, mx + w * .058, my + w * .022); }
    else if (kind === 'wavy') { g.moveTo(mx - w * .062, my); g.quadraticCurveTo(mx - w * .03, my - w * .034, mx, my); g.quadraticCurveTo(mx + w * .03, my + w * .034, mx + w * .062, my); }
    else { g.moveTo(mx - sg * w * .052, my + w * .01); g.quadraticCurveTo(mx - sg * w * .01, my - w * .022, mx + sg * w * .052, my + w * .002); }
    g.stroke();
  }
  if (L.nose) {                                                               // aslan burnu: yuvarlak köşeli üçgen + ağza inen çizgi
    const nx = mx, ny = my - h * .1, nw = w * .07;
    g.fillStyle = L.nose; g.strokeStyle = PLUM; g.lineWidth = lw * .6; g.lineJoin = 'round';
    g.beginPath(); g.moveTo(nx - nw, ny - nw * .45); g.quadraticCurveTo(nx, ny - nw * .75, nx + nw, ny - nw * .45); g.quadraticCurveTo(nx + nw * .3, ny + nw * .55, nx, ny + nw * .6); g.quadraticCurveTo(nx - nw * .3, ny + nw * .55, nx - nw, ny - nw * .45); g.closePath(); g.fill(); g.stroke();
    g.lineWidth = lw * .55; g.beginPath(); g.moveTo(nx, ny + nw * .6); g.lineTo(nx, my - w * .02); g.stroke();
    g.fillStyle = PLUM; for (const s of [-1, 1]) for (const [dx, dy] of [[.13, .02], [.17, .05], [.14, .08]]) { g.beginPath(); g.arc(nx + s * w * dx, ny + h * dy, 3.2, 0, 6.29); g.fill(); }
  }
  if (L.mustache) {                                                           // two lobes that sweep out and curl up
    const col = L.mustache === true ? (L.hair || '#2e2026') : L.mustache, y = my - h * .085;
    g.fillStyle = col; g.strokeStyle = PLUM; g.lineWidth = lw * .5;
    for (const s of [-1, 1]) {
      g.beginPath(); g.moveTo(mx, y - w * .014);
      g.bezierCurveTo(mx + s * w * .06, y - w * .05, mx + s * w * .13, y - w * .02, mx + s * w * .158, y - w * .046);
      g.bezierCurveTo(mx + s * w * .15, y + w * .034, mx + s * w * .06, y + w * .042, mx, y + w * .016);
      g.closePath(); g.fill(); g.stroke();
    }
  }
}
function beard(g, w, h, L, lit) {                                             // hugs the jaw, comes to a soft point under the chin
  const col = L.beard, len = L.beardLen ?? .8;
  const shp = () => { g.beginPath(); g.moveTo(-w * .5, -h * .04);
    g.bezierCurveTo(-w * .52, h * .34, -w * .3, h * (len - .1), 0, h * len);
    g.bezierCurveTo(w * .3, h * (len - .1), w * .52, h * .34, w * .5, -h * .04);
    g.bezierCurveTo(w * .4, h * .2, w * .2, h * .31, 0, h * .31);
    g.bezierCurveTo(-w * .2, h * .31, -w * .4, h * .2, -w * .5, -h * .04); g.closePath(); };
  shaded(g, shp, { cx: 0, cy: h * .38, w: w * 1.04, h: h * .9 }, col, shade(col, .8), { lit, blur: 12, push: .12, lift: .06 });
  g.save(); shp(); g.clip(); g.strokeStyle = shade(col, .72); g.lineWidth = 4; g.lineCap = 'round';
  for (const [x, a] of [[-.24, .12], [-.08, .04], [.1, -.05], [.26, -.13]]) { g.beginPath(); g.moveTo(w * x, h * .4); g.quadraticCurveTo(w * (x + a * .5), h * .52, w * (x * .8), h * .64); g.stroke(); }
  g.restore();
  g.strokeStyle = PLUM; g.lineWidth = OUT - 2; g.lineJoin = 'round'; shp(); g.stroke();
}

// ---------- one character card ----------
export class Toon {
  // look: { headW, headH, body:'coat'|'robe'|'sit', bodyW, cloth, clothDark, trim, sash, pattern, apron, buttons, collar,
  //         hat, hatColor, beard, beardLen, mustache, hair, height }
  constructor(look, scene) {
    this.look = look;
    this.c = document.createElement('canvas'); this.c.width = CW * RES; this.c.height = CH * RES; this.g = this.c.getContext('2d');
    this.tex = new THREE.CanvasTexture(this.c); this.tex.colorSpace = THREE.SRGBColorSpace; this.tex.anisotropy = 8;
    const H = look.height || 1.72, px = H / (SOLE - 84);
    this.px = px;
    const geo = new THREE.PlaneGeometry(CW * px, CH * px); geo.translate(0, (CH / 2 - (CH - SOLE - TOP)) * px, 0);
    this.mat = new THREE.MeshBasicMaterial({ map: this.tex, transparent: true, depthWrite: true, alphaTest: .02, side: THREE.DoubleSide });
    this.mesh = new THREE.Mesh(geo, this.mat); this.mesh.layers.set(1);
    // a soft contact shadow under the feet (the real cast shadow comes from the caster below)
    // soft-edged (the outer third fades out), and castFrom() pushes it away from the light, as under the reference figures
    const sc = document.createElement('canvas'); sc.width = sc.height = 128; const sx = sc.getContext('2d');
    const gr = sx.createRadialGradient(64, 64, 0, 64, 64, 64); gr.addColorStop(0, 'rgba(34,20,44,1)'); gr.addColorStop(.62, 'rgba(34,20,44,1)'); gr.addColorStop(1, 'rgba(34,20,44,0)');
    sx.fillStyle = gr; sx.fillRect(0, 0, 128, 128);
    const sg = new THREE.PlaneGeometry(.72, .72); sg.rotateX(-Math.PI / 2);
    this.shadow = new THREE.Mesh(sg, new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(sc), transparent: true, opacity: .36, depthWrite: false }));
    this.shadow.layers.set(1); this.shadow.renderOrder = -1;
    // The caster: the same drawing on an invisible card in the WORLD layer. It writes no colour and no depth; it only
    // exists in the shadow pass, so the key light throws the character's real silhouette on floors and walls.
    this.caster = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ map: this.tex, alphaTest: .5, colorWrite: false, depthWrite: false, side: THREE.DoubleSide }));
    this.caster.castShadow = true; this.caster.userData.shadowOnly = true;
    (scene.userData.shadowOnly ||= []).push(this.caster);
    scene.add(this.mesh); scene.add(this.shadow); scene.add(this.caster);
    this.key = '';
  }
  // pitch (radians) leans the whole card toward the camera from the soles: someone bending over a desk
  place(x, y, z, cam, tint = [1, 1, 1], scale = 1, pitch = 0) {
    this.mesh.position.set(x, y, z); this.mesh.scale.setScalar(scale);
    this.mesh.rotation.order = 'YXZ'; this.mesh.rotation.x = pitch;
    this.mesh.rotation.y = Math.atan2(cam.position.x - x, cam.position.z - z);
    this.shadow.position.set(x, y + .012, z); this.shadow.scale.set(scale, 1, scale * .5); this.shadow.rotation.y = this.mesh.rotation.y;
    this.mat.color.setRGB(...tint);
    this.caster.position.copy(this.mesh.position); this.caster.scale.copy(this.mesh.scale); this.caster.rotation.copy(this.mesh.rotation);
  }
  // Turn the shadow caster to face the key light (a Vector3 position, or a direction with isDir). A card seen edge-on
  // by the light would throw a sliver; facing the light it throws the whole silhouette.
  castFrom(light, isDir = false) {
    const m = this.mesh.position, dx = isDir ? -light.x : light.x - m.x, dz = isDir ? -light.z : light.z - m.z;
    this.caster.rotation.set(0, Math.atan2(dx, dz), 0);
    const n = Math.hypot(dx, dz) || 1, sc = this.mesh.scale.x;               // the contact blob: an oval lying away from the light
    this.shadow.position.set(m.x - dx / n * .15 * sc, m.y + .012, m.z - dz / n * .15 * sc);
    this.shadow.rotation.y = Math.atan2(dx, dz); this.shadow.scale.set(sc * .82, 1, sc * 1.1);
  }
  hide() { this.mesh.visible = this.shadow.visible = this.caster.visible = false; }
  show() { this.mesh.visible = this.shadow.visible = this.caster.visible = true; }
  // world position of a design-space point (dx from the centre line, y from the top; soles at y = 1000)
  toWorld(dx, y, lift = .004) {
    const s = this.px * this.mesh.scale.x, ry = this.mesh.rotation.y, pt = this.mesh.rotation.x, m = this.mesh.position;
    const lx = dx * s, ly = (SOLE - y) * s, fwd = ly * Math.sin(pt) + lift;      // fwd = toward the camera
    return new THREE.Vector3(m.x + Math.cos(ry) * lx + Math.sin(ry) * fwd, m.y + ly * Math.cos(pt), m.z - Math.sin(ry) * lx + Math.cos(ry) * fwd);
  }
  shoulder(side) { return this.toWorld(side * (this.look.bodyW || 184) * .36, this.shY ?? 356); }
  hand(side, dx = 0, dy = 0) { const h = this.hands && this.hands[side < 0 ? 'L' : 'R']; return h ? this.toWorld(h[0] - CW / 2 + dx, h[1] + dy) : null; }
  // p: { mouth, blink, expr, look, lookY, gazeX, gazeY, lid, brow, lean, bob, tilt, armL:[a,b], armR:[a,b], propL, propR, flip,
  //      sweat, soot, laughMarks,
  //      lit (-1 / 1: the side the key light is on), shade (hex of the head's shade), rim: { color, a, w } (lamp light on the lit edge),
  //      noArmL, noArmR (leave that arm out: it is drawn in 3D by an Arm3D so the hand can touch a 3D object) }
  draw(p = {}) {
    const key = JSON.stringify(p, (k, v) => typeof v === 'number' ? Math.round(v * 40) / 40 : v);
    if (key === this.key) return; this.key = key;
    const g = this.g, L = this.look;
    g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, CW * RES, CH * RES); g.setTransform(RES, 0, 0, RES, 0, TOP * RES);
    const cx = CW / 2, lit = p.lit ?? -1;
    g.translate(cx, SOLE); if (p.flip) g.scale(-1, 1); g.rotate((p.lean || 0) * D2R); g.translate(-cx, -SOLE);
    const hw = L.headW || 276, hh = L.headH || 258;     // 3.5 heads tall
    const bob = (p.bob || 0) + (L.drop || 0);             // drop: gövde ve baş aşağı iner, bacak kısalır (çocuk / tıknaz)
    const sit = L.body === 'sit', robe = L.body === 'robe' || sit;
    const bodyTop = 306 + bob, bodyBot = sit ? 820 : robe ? 965 : 648 + (p.bob || 0) * .5 + (L.drop || 0);
    const bw = L.bodyW || 184;
    if (L.longHair) hairBack(g, cx, 200 + bob, hw, hh, bodyTop + (L.hairLen || 300), L.longHair, lit);
    if (L.tail) tail(g, cx, bodyBot - 40, L.tailSide || 1, L.tail, p.wag || 0);
    // legs
    if (!robe && L.boots) for (const s of [-1, 1]) {                         // bot: renkli, mürdüm çizgili
      g.strokeStyle = PLUM; g.lineWidth = LIMB; g.lineCap = 'round';
      const fx = cx + s * 38; g.beginPath(); g.moveTo(cx + s * 34, bodyBot - 20); g.lineTo(fx, SOLE - 40); g.stroke();
      const boot = () => { g.beginPath(); g.moveTo(fx - s * 18, SOLE - 72); g.lineTo(fx + s * 16, SOLE - 72); g.lineTo(fx + s * 18, SOLE - 30); g.quadraticCurveTo(fx + s * 48, SOLE - 30, fx + s * 46, SOLE - 4); g.lineTo(fx - s * 22, SOLE - 4); g.quadraticCurveTo(fx - s * 24, SOLE - 40, fx - s * 18, SOLE - 72); g.closePath(); };
      g.fillStyle = L.boots; boot(); g.fill(); g.strokeStyle = PLUM; g.lineWidth = 7; g.lineJoin = 'round'; boot(); g.stroke();
    } else if (!robe) for (const s of [-1, 1]) {
      g.strokeStyle = PLUM; g.lineWidth = LIMB; g.lineCap = 'round';
      const fx = cx + s * 40; g.beginPath(); g.moveTo(cx + s * 36, bodyBot - 20); g.lineTo(fx, SOLE - 14); g.stroke();
      g.fillStyle = PLUM; g.beginPath(); g.ellipse(fx + s * 13, SOLE - 12, 27, 13, 0, 0, 6.29); g.fill();
    } else if (!sit) for (const s of [-1, 1]) { g.fillStyle = PLUM; g.beginPath(); g.ellipse(cx + s * 50, SOLE - 12, 30, 14, 0, 0, 6.29); g.fill(); }
    // body: a pill (coat) or a bell (robe)
    const tw = bw * (robe ? .8 : .86), bwid = sit ? bw * 1.85 : robe ? bw * 1.3 : bw;
    const bodyPath = () => {
      g.beginPath();
      g.moveTo(cx - tw / 2, bodyTop + 26);
      g.quadraticCurveTo(cx - tw / 2, bodyTop - 8, cx, bodyTop - 8); g.quadraticCurveTo(cx + tw / 2, bodyTop - 8, cx + tw / 2, bodyTop + 26);
      g.bezierCurveTo(cx + bwid / 2, bodyTop + 130, cx + bwid / 2 + 4, bodyBot - 54, cx + bwid / 2 - 12, bodyBot - 10);
      g.quadraticCurveTo(cx, bodyBot + 14, cx - bwid / 2 + 12, bodyBot - 10);
      g.bezierCurveTo(cx - bwid / 2 - 4, bodyBot - 54, cx - bwid / 2, bodyTop + 130, cx - tw / 2, bodyTop + 26);
      g.closePath();
    };
    const bb = { cx, cy: (bodyTop + bodyBot) / 2, w: bwid * 1.02, h: bodyBot - bodyTop };
    const cloth = L.cloth || '#2f7a6a';
    under(g, bodyPath, lit, .8);
    shaded(g, bodyPath, bb, cloth, L.clothDark || shade(cloth, .62), { lit, blur: 18, push: .2, lift: .1 });   // the torso's gradient is strong: 1 -> 0.6
    g.save(); bodyPath(); g.clip();
    if (L.pattern === 'hstripes') { g.fillStyle = L.stripe || shade(cloth, .55); for (let y = bodyTop + 40; y < bodyBot; y += 46) g.fillRect(cx - bwid, y, bwid * 2, 11); }
    if (L.pattern === 'stripes') { g.strokeStyle = shade(cloth, .6); g.lineWidth = 6; g.globalAlpha = .55; for (let x = cx - 160; x < cx + 160; x += 24) { g.beginPath(); g.moveTo(x, bodyTop); g.lineTo(x, bodyBot); g.stroke(); } g.globalAlpha = 1; }
    if (L.trim) {
      g.fillStyle = L.trim; g.fillRect(cx - 10, bodyTop, 20, bodyBot - bodyTop);
      g.strokeStyle = shade(L.trim, .62); g.lineWidth = 3; g.beginPath(); g.moveTo(cx - 10, bodyTop); g.lineTo(cx - 10, bodyBot); g.moveTo(cx + 10, bodyTop); g.lineTo(cx + 10, bodyBot); g.stroke();
      g.fillStyle = L.trim; g.fillRect(cx - bwid, bodyBot - 46, bwid * 2, 14);                                  // hem band
    }
    if (L.sash) {
      const sy = bodyTop + (sit ? 150 : 176);
      g.fillStyle = L.sash; g.fillRect(cx - bwid, sy, bwid * 2, 36);
      g.strokeStyle = shade(L.sash, .6); g.lineWidth = 4; g.beginPath(); g.moveTo(cx - bwid, sy); g.lineTo(cx + bwid, sy); g.moveTo(cx - bwid, sy + 36); g.lineTo(cx + bwid, sy + 36); g.stroke();
      g.fillStyle = shade(L.sash, 1.18); g.beginPath(); g.ellipse(cx + 34, sy + 18, 17, 13, 0, 0, 6.29); g.fill(); g.stroke();       // the knot
    }
    if (L.collar !== false) {                                                 // a V collar under the chin
      g.strokeStyle = shade(cloth, .5); g.lineWidth = 5; g.lineJoin = 'round';
      g.beginPath(); g.moveTo(cx - tw * .34, bodyTop + 2); g.lineTo(cx, bodyTop + 64); g.lineTo(cx + tw * .34, bodyTop + 2); g.stroke();
    }
    if (L.apron) { g.fillStyle = '#f7f3ea'; g.strokeStyle = shade('#f7f3ea', .7); g.lineWidth = 4; g.beginPath(); g.roundRect(cx - bw * .34, bodyTop + 100, bw * .68, bodyBot - bodyTop - 112, 16); g.fill(); g.stroke();
      g.beginPath(); g.roundRect(cx - 26, bodyTop + 190, 52, 42, 8); g.stroke(); }
    if (L.buttons) { g.fillStyle = L.buttons; g.strokeStyle = shade(L.buttons, .55); g.lineWidth = 3; for (let y = bodyTop + 84; y < bodyBot - 50; y += 50) { g.beginPath(); g.arc(cx + 2, y, 8, 0, 6.29); g.fill(); g.stroke(); } }
    if (L.pocket) { g.strokeStyle = shade(cloth, .55); g.lineWidth = 4; g.beginPath(); g.roundRect(cx - bw * .32, bodyTop + 200, 44, 40, 6); g.stroke(); }
    if (p.soot) { g.fillStyle = '#2a2234'; g.globalAlpha = .35 * p.soot; for (let k = 0; k < 9; k++) { g.beginPath(); g.ellipse(cx - 70 + (k * 47) % 150, bodyTop + 80 + (k * 71) % 240, 24, 15, k, 0, 6.29); g.fill(); } g.globalAlpha = 1; }
    g.restore();
    rimLight(g, bodyPath, bb, p.rim, lit);
    ink(g, bodyPath);
    if (L.skirt) {                                                            // keçe etek: belden açılan çan
      const sy = bodyBot - 70, sb = bodyBot + 64, sw0 = bwid * .5, sw1 = bwid * .74;
      const sk = () => { g.beginPath(); g.moveTo(cx - sw0, sy); g.lineTo(cx + sw0, sy); g.quadraticCurveTo(cx + sw1 * .9, sy + 50, cx + sw1, sb); g.quadraticCurveTo(cx, sb + 18, cx - sw1, sb); g.quadraticCurveTo(cx - sw1 * .9, sy + 50, cx - sw0, sy); g.closePath(); };
      under(g, sk, lit, .6); shaded(g, sk, { cx, cy: (sy + sb) / 2, w: sw1 * 2, h: sb - sy }, L.skirt, shade(L.skirt, .66), { lit, blur: 14, push: .2 }); rimLight(g, sk, { cx, cy: (sy + sb) / 2, w: sw1 * 2, h: sb - sy }, p.rim, lit); ink(g, sk);
    }
    // arms (behind the head, over the body)
    const sh = bodyTop + 50;
    const aL = p.armL || [12, 8], aR = p.armR || [12, 8];
    const hL = p.noArmL ? null : limb(g, cx - bw * .36, sh, aL[0], aL[1], 120, 112, LIMB, -1);
    const hR = p.noArmR ? null : limb(g, cx + bw * .36, sh, aR[0], aR[1], 120, 112, LIMB, 1);
    for (const [h, prop, s] of [[hL, p.propL, -1], [hR, p.propR, 1]]) {
      if (!h) continue;
      if (prop && PROPS[prop]) PROPS[prop](g, h[0], h[1], s, p);
      mitten(g, h[0], h[1], s);
    }
    this.hands = { L: hL, R: hR }; this.shY = sh;
    // head
    if (p.kafa) { g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, CW * RES, CH * RES); g.restore(); }
    g.save(); g.translate(cx, 200 + bob); g.rotate((p.tilt || 0) * D2R);
    const asym = clamp(p.look || 0, -1, 1) * .08, hv = this.hv ||= variation(L);
    const hb = { cx: 0, cy: 0, w: hw, h: hh }, hp = () => headPath(g, hw, hh, asym, hv);
    if (L.arkaCiz) L.arkaCiz(g, hw, hh, p, { under, shaded, ink, shade, lit });
    if (L.mane) mane(g, hw, hh, L.mane, lit, L.ears);
    if (L.catEars) for (const s of [-1, 1]) {                               // kedi kulağı: sivri üçgen, içi pembe
      const ear = () => { g.beginPath(); g.moveTo(s * hw * .14, -hh * .4); g.quadraticCurveTo(s * hw * .36, -hh * .86, s * hw * .5, -hh * .82); g.quadraticCurveTo(s * hw * .56, -hh * .5, s * hw * .46, -hh * .24); g.closePath(); };
      under(g, ear, lit, .6); shaded(g, ear, { cx: s * hw * .38, cy: -hh * .55, w: hw * .4, h: hh * .6 }, L.catEars, shade(L.catEars, .7), { lit, blur: 6 }); ink(g, ear);
      g.fillStyle = L.earIn || '#f2b0b8'; g.beginPath(); g.moveTo(s * hw * .25, -hh * .44); g.quadraticCurveTo(s * hw * .38, -hh * .74, s * hw * .46, -hh * .7); g.quadraticCurveTo(s * hw * .48, -hh * .5, s * hw * .42, -hh * .34); g.closePath(); g.fill();
    }
    if (L.hat && L.hatBack) hat(g, L.hat, hw, hh, L, lit);
    under(g, hp, lit);
    shaded(g, hp, hb, L.yuz || '#ffffff', p.shade || L.shade || '#e6e1f4', { lit, blur: 15, push: .09, lift: .08, grow: 1.02 });   // white; a lavender crescent (x0.89) at the far edge only
    if (L.hair) {                                                             // what shows under the hat: a patch at the back of the head
      const sgn = (p.look || 0) < 0 ? 1 : -1;
      g.save(); hp(); g.clip(); g.fillStyle = L.hair; g.strokeStyle = PLUM; g.lineWidth = 8;
      g.beginPath(); g.ellipse(sgn * hw * .56, -hh * .16, hw * .25, hh * .46, sgn * .12, 0, 6.29); g.fill(); g.stroke(); g.restore();
    }
    rimLight(g, hp, hb, p.rim, lit);
    if (p.soot) { g.save(); hp(); g.clip(); g.fillStyle = '#3a3048'; g.globalAlpha = .4 * p.soot; g.beginPath(); g.ellipse(hw * .22, hh * .14, 30, 18, .4, 0, 6.29); g.ellipse(-hw * .3, -hh * .2, 22, 12, -.3, 0, 6.29); g.fill(); g.restore(); }
    ink(g, hp);
    if (L.longHair) hairFront(g, hw, hh, hp, L.longHair, lit, clamp(p.look || 0, -1, 1));
    if (L.beard) beard(g, hw, hh, L, lit);
    if (L.hat && !L.hatBack) hat(g, L.hat, hw, hh, L, lit);
    if (L.tabby) { g.save(); hp(); g.clip(); g.strokeStyle = L.tabby; g.lineWidth = 11; g.lineCap = 'round';   // tekir alın çizgileri
      for (const dx of [-.12, 0, .12]) { g.beginPath(); g.moveTo(dx * hw, -hh * .5); g.lineTo(dx * hw * .8, -hh * .3); g.stroke(); }
      for (const s of [-1, 1]) { g.beginPath(); g.moveTo(s * hw * .5, -hh * .02); g.lineTo(s * hw * .36, hh * .02); g.stroke(); } g.restore(); }
    if (L.onCiz) L.onCiz(g, hw, hh, p, { under, shaded, ink, shade, lit, hp });
    face(g, hw, hh, p, L);                                                     // after the hat: raised brows stay visible on its edge
    if (L.whiskers) { g.strokeStyle = PLUM; g.lineWidth = 3.5; g.lineCap = 'round';                  // bıyıklar
      for (const s of [-1, 1]) for (const k of [-1, 0, 1]) { g.beginPath(); g.moveTo(s * hw * .14, hh * .16 + k * 8); g.quadraticCurveTo(s * hw * .34, hh * .12 + k * 14, s * hw * .52, hh * .1 + k * 22); g.stroke(); } }
    if (p.sweat) { g.globalAlpha = Math.min(1, p.sweat); g.fillStyle = '#9fd4ff'; g.strokeStyle = PLUM; g.lineWidth = 5; g.beginPath(); g.moveTo(hw * .44, -hh * .3); g.quadraticCurveTo(hw * .58, -hh * .08, hw * .47, -hh * .04); g.quadraticCurveTo(hw * .35, -hh * .08, hw * .44, -hh * .3); g.fill(); g.stroke(); g.globalAlpha = 1; }
    if (p.laughMarks) { g.strokeStyle = PLUM; g.lineWidth = 6; g.lineCap = 'round'; g.globalAlpha = p.laughMarks; for (const s of [-1, 1]) for (let k = 0; k < 3; k++) { const a = (-40 + k * 25) * D2R; g.beginPath(); g.moveTo(s * (hw * .62 + 6), -hh * .1 + Math.sin(a) * 60); g.lineTo(s * (hw * .62 + 36), -hh * .1 + Math.sin(a) * 80); g.stroke(); } g.globalAlpha = 1; }
    g.restore();
    if (L.scarf && !p.kafa) {                                                            // fular: boyunda bant + sarkan uç
      const y0 = bodyTop + (L.scarfY ?? 6), sc = () => { g.beginPath(); g.roundRect(cx - tw * .62, y0 - 6, tw * 1.24, 40, 18); };
      g.fillStyle = L.scarf; sc(); g.fill(); g.strokeStyle = PLUM; g.lineWidth = 7; sc(); g.stroke();
      const tl = () => { g.beginPath(); g.moveTo(cx + 20, y0 + 26); g.lineTo(cx + 64, y0 + 26); g.lineTo(cx + 74, y0 + 120); g.lineTo(cx + 46, y0 + 108); g.lineTo(cx + 30, y0 + 124); g.closePath(); };
      g.fillStyle = shade(L.scarf, .85); tl(); g.fill(); g.stroke();
      g.fillStyle = '#ffffff'; g.globalAlpha = .7; for (const [dx, dy] of [[-40, 14], [0, 12], [40, 16], [52, 70]]) { g.beginPath(); g.arc(cx + dx, y0 + dy, 5, 0, 6.29); g.fill(); } g.globalAlpha = 1;
    }
    this.tex.needsUpdate = true;
  }
}

// A stick arm in 3D, for a hand that must touch something in the world (a pen on paper, a lamp, a door).
// The card draws no arm on that side (noArmL / noArmR); this tube runs from the card's shoulder to any 3D point.
// Same plum, same width as the drawn arms, on layer 1 (no world ink), so it reads as part of the 2D character.
export class Arm3D {
  constructor(scene, toon) {
    this.toon = toon; const px = toon.px;
    this.mat = new THREE.MeshBasicMaterial({ color: PLUM });
    this.tube = new THREE.Mesh(new THREE.BufferGeometry(), this.mat); this.tube.layers.set(1); this.tube.frustumCulled = false;
    this.dot = new THREE.Mesh(new THREE.SphereGeometry(17 * px, 20, 14), this.mat); this.dot.layers.set(1);
    this.r = LIMB / 2 * px; scene.add(this.tube); scene.add(this.dot); this.hide();
  }
  // side -1 / 1, hand: Vector3 (world), sag: how far the elbow hangs out (m), tint like the card
  set(side, hand, { sag = .06, tint = [1, 1, 1] } = {}) {
    const a = this.toon.shoulder(side), mid = a.clone().lerp(hand, .5);
    mid.y -= sag; mid.x += side * sag * .8 * Math.cos(this.toon.mesh.rotation.y);
    this.tube.geometry.dispose();
    this.tube.geometry = new THREE.TubeGeometry(new THREE.QuadraticBezierCurve3(a, mid, hand), 14, this.r, 6, false);
    this.dot.position.copy(hand); this.mat.color.set(PLUM).multiply(new THREE.Color().setRGB(...tint));
    this.tube.visible = this.dot.visible = true;
  }
  hide() { this.tube.visible = this.dot.visible = false; }
}

// a talking-mouth value from an amplitude envelope (0..1 per frame) with the 2-3 frame flap of the style
export function flap(env, t, fps = 30) {
  const i = Math.floor(t * fps);
  const a = env[i] || 0;
  if (a < .08) return 0;
  const phase = (i % 3) / 2;                          // open-open-close rhythm on top of the loudness
  return Math.min(1, a * 1.25) * (phase < .9 ? 1 : .25);
}
// Blinks, measured on the reference: one every 0.9-2.4 s, four frames long (half, shut, shut, half), and one across
// every change of expression (swaps = the times of those changes). Returns 0, 0.5 (half) or 1 (shut).
export function blinkAt(t, seed = 1, swaps = [], fps = 30) {
  const shape = f => f < 0 || f > 3 ? 0 : (f === 0 || f === 3 ? .5 : 1);
  let v = 0;
  for (const ts of swaps) v = Math.max(v, shape(Math.round((t - ts) * fps) + 2));
  let s = seed * 7.31, start = .5 + (seed % 3) * .35;
  while (start < t + .2) { v = Math.max(v, shape(Math.floor((t - start) * fps + 1e-6))); s = (s * 9301 + 49297) % 233280; start += .9 + (s / 233280) * 1.5; }
  return v;
}
