// Nehir hikâyesi haritası (SVG). Ülke sınırları: Natural Earth (kamu malı), harita.json.
// window.harita(k, u, t) — k: harita bölümü (1..K), u: bölüm ilerlemesi 0..1
const NS = 'http://www.w3.org/2000/svg';
let LAT0 = 37, CS = Math.cos(LAT0 * Math.PI / 180);
const P = (lon, lat) => [(lon - 30) * CS * 100, -(lat - LAT0) * 100];
let NEHIR = {
  'Fırat': [[41.27, 39.93], [40.5, 39.72], [39.5, 39.72], [39.03, 39.55], [38.88, 39.15], [38.78, 38.86], [38.95, 38.6], [39.13, 38.23], [38.8, 37.85], [38.32, 37.48], [37.98, 37.03], [38.01, 36.82], [38.57, 35.87], [39.01, 35.95], [40.14, 35.34], [40.92, 34.45], [42.37, 34.14], [43.3, 33.42], [43.78, 33.35], [44.42, 32.48], [45.28, 31.31], [46.26, 31.05], [47.43, 31.0], [47.81, 30.51], [48.47, 29.97]],
  'Murat': [[43.6, 39.55], [42.6, 39.1], [41.5, 38.75], [40.6, 38.75], [39.95, 38.69], [39.3, 38.75], [38.88, 38.82]],
  'Karasu': [[41.27, 39.93], [40.5, 39.72], [39.5, 39.72], [39.03, 39.55], [38.88, 39.15], [38.8, 38.86]],
  'Dicle': [[39.4, 38.49], [39.85, 38.2], [40.24, 37.91], [40.66, 37.85], [41.41, 37.71], [41.85, 37.53], [42.19, 37.33], [42.38, 37.07], [43.13, 36.34], [43.68, 34.6], [43.87, 34.2], [44.37, 33.31], [45.83, 32.5], [47.15, 31.84], [47.43, 31.0]]
};
let SEHIR = { 'Erzurum': [41.27, 39.9], 'Elazığ': [39.22, 38.67], 'Malatya': [38.31, 38.35], 'Adıyaman': [38.28, 37.76], 'Şanlıurfa': [38.79, 37.16],
  'Diyarbakır': [40.23, 37.91], 'Mardin': [40.74, 37.31], 'Şırnak': [42.46, 37.52], 'Muş': [41.5, 38.75], 'Bağdat': [44.37, 33.31], 'Basra': [47.81, 30.51], 'Erzincan': [39.5, 39.75] };
let ULKE = { 'TÜRKİYE': [34.5, 39.3], 'SURİYE': [38.3, 35.1], 'IRAK': [43.3, 33.0], 'İRAN': [47.6, 35.5] };

let svg, gW, view, rivers = {}, labels = {}, pin, ova, ok, ovaT, ready = false;
function el(t, a, p) { const e = document.createElementNS(NS, t); for (const k in a) e.setAttribute(k, a[k]); (p || svg).appendChild(e); return e; }
function pathOf(g) {
  const ring = r => 'M' + r.map(c => P(c[0], c[1]).map(v => v.toFixed(1)).join(',')).join('L') + 'Z';
  if (g.type === 'Polygon') return g.coordinates.map(ring).join('');
  return g.coordinates.map(p => p.map(ring).join('')).join('');
}
export async function kur(host) {
  svg = el('svg', { width: 1080, height: 1920, viewBox: '0 0 100 100', preserveAspectRatio: 'xMidYMid slice' }, host);
  svg.style.cssText = 'position:absolute;inset:0;background:#163449';
  const defs = el('defs', {});
  const f = el('filter', { id: 'glow', x: '-50%', y: '-50%', width: '200%', height: '200%' }, defs);
  el('feGaussianBlur', { stdDeviation: 4, result: 'b' }, f); const m = el('feMerge', {}, f); el('feMergeNode', { in: 'b' }, m); el('feMergeNode', { in: 'SourceGraphic' }, m);
  const H = (window.CFG && window.CFG.harita) || {};
  if (H.lat0 !== undefined) { LAT0 = H.lat0; CS = Math.cos(LAT0 * Math.PI / 180); }
  if (H.nehir) NEHIR = H.nehir; if (H.sehir) SEHIR = H.sehir; if (H.ulke) ULKE = H.ulke;
  const VURGU = H.vurgu || ['Turkey'];
  const data = await (await fetch(H.vurgu ? 'harita_dunya.json' : 'harita.json')).json();
  gW = el('g', {});
  for (const c of data) el('path', { d: pathOf(c.g), fill: VURGU.includes(c.n) ? '#d9c79f' : '#8f887b', stroke: '#ffffff', 'stroke-opacity': .55, 'stroke-width': 1.2, 'vector-effect': 'non-scaling-stroke' }, gW);
  ova = el('ellipse', { cx: P(39.03, 36.87)[0], cy: P(39.03, 36.87)[1], rx: 30, ry: 22, fill: '#e07a2e', 'fill-opacity': 0, stroke: '#ffb070', 'stroke-dasharray': '6 5', 'stroke-width': 2, 'vector-effect': 'non-scaling-stroke' });
  for (const [n, pts] of Object.entries(NEHIR)) {
    const d = 'M' + pts.map(c => P(c[0], c[1]).map(v => v.toFixed(1)).join(',')).join('L');
    const e = el('path', { d, fill: 'none', stroke: '#35c2ff', 'stroke-width': 5, 'stroke-linecap': 'round', 'stroke-linejoin': 'round', filter: 'url(#glow)' });
    const L = e.getTotalLength(); e.style.strokeDasharray = L; e.style.strokeDashoffset = L; rivers[n] = { e, L };
  }
  ok = el('path', { d: '', fill: 'none', stroke: '#7dff7a', 'stroke-width': 5, opacity: 0 });
  pin = el('g', { opacity: 0 });
  el('circle', { r: 9, fill: '#ff3b30', stroke: '#fff', 'stroke-width': 3, 'vector-effect': 'non-scaling-stroke' }, pin);
  for (const [n, c] of Object.entries(SEHIR)) {
    const g = el('g', { opacity: 0 }); const [x, y] = P(c[0], c[1]);
    el('circle', { cx: x, cy: y, r: 3.2, fill: '#fff', stroke: '#222', 'stroke-width': 1, 'vector-effect': 'non-scaling-stroke' }, g);
    const tx = el('text', { x: x + 6, y: y - 6, 'font-family': 'M', 'font-weight': 800, fill: '#fff', stroke: '#000', 'stroke-width': 3, 'paint-order': 'stroke' }, g); tx.textContent = n;
    labels[n] = { g, tx };
  }
  for (const [n, c] of Object.entries(ULKE)) {
    const [x, y] = P(c[0], c[1]); const tx = el('text', { x, y, 'text-anchor': 'middle', 'font-family': 'M', 'font-weight': 900, fill: '#ffffff', 'fill-opacity': .55, 'letter-spacing': 4 });
    tx.textContent = n; labels['_' + n] = { g: tx, tx, ulke: true };
  }
  ovaT = el('text', { 'text-anchor': 'middle', 'font-family': 'M', 'font-weight': 900, fill: '#ffd2a8', stroke: '#000', 'stroke-width': 3, 'paint-order': 'stroke', opacity: 0 });
  ready = true;
}
const lerp = (a, b, t) => a + (b - a) * t, cl = x => Math.max(0, Math.min(1, x));
const sm = (a, b, x) => { const t = cl((x - a) / (b - a)); return t * t * (3 - 2 * t); };
export function ciz(cfg, k, u) {
  if (!ready) return;
  const S = cfg.sahneler[k - 1];
  const vA = S.gorus, vB = S.gorus2 || S.gorus, e = sm(0, 1, u);
  const lon = lerp(vA[0], vB[0], e), lat = lerp(vA[1], vB[1], e), gen = lerp(vA[2], vB[2], e);
  const [cx, cy] = P(lon, lat); const w = gen * CS * 100, h = w * 16 / 9;
  svg.setAttribute('viewBox', `${cx - w / 2} ${cy - h / 2 + h * .06} ${w} ${h}`);
  const px = w / 1080;                                         // 1 ekran pikseli
  for (const [n, r] of Object.entries(rivers)) {
    let p = 0;
    if ((S.tam || []).includes(n)) p = 1;
    if ((S.ciz || []).includes(n)) p = sm(.08, .85, u);
    r.e.style.strokeDashoffset = r.L * (1 - p); r.e.style.opacity = p > 0 ? 1 : 0; r.e.setAttribute('stroke-width', 7 * px);
  }
  for (const [n, l] of Object.entries(labels)) {
    if (l.ulke) { l.tx.setAttribute('font-size', 46 * px); l.g.setAttribute('opacity', gen > 6 ? .9 : 0); continue; }
    const on = (S.sehir || []).includes(n); l.tx.setAttribute('font-size', 34 * px);
    l.g.setAttribute('opacity', on ? sm(.1, .3, u) : 0);
    l.g.querySelector('circle').setAttribute('r', 6 * px);
  }
  // kurak ova
  const ov = S.ova ? sm(.15, .4, u) : 0; ova.setAttribute('fill-opacity', ov * .45); ova.setAttribute('stroke-opacity', ov);
  if (S.ovaYesil) { const g = sm(.55, .9, u); ova.setAttribute('fill', g > .5 ? '#3fbf4f' : '#e07a2e'); ova.setAttribute('fill-opacity', .45); ova.setAttribute('stroke-opacity', 1); }
  const [ox, oy] = P(39.03, 36.87); ovaT.setAttribute('x', ox); ovaT.setAttribute('y', oy + 40 * px); ovaT.setAttribute('font-size', 32 * px);
  ovaT.textContent = S.ovaYesil && sm(.55, .9, u) > .5 ? 'HARRAN OVASI · SULANIYOR' : 'HARRAN OVASI · KURAK'; ovaT.setAttribute('opacity', ov || (S.ovaYesil ? 1 : 0));
  // sulama oku (barajdan ovaya)
  if (S.ok && cfg.baraj) { const a = P(...cfg.baraj), b = P(39.0, 36.95); ok.setAttribute('d', `M${a[0]},${a[1]}Q${(a[0] + b[0]) / 2 + 20},${(a[1] + b[1]) / 2},${b[0]},${b[1]}`); ok.setAttribute('opacity', sm(.35, .55, u)); ok.setAttribute('stroke-width', 6 * px); ok.setAttribute('stroke-dasharray', `${14 * px} ${10 * px}`); ok.setAttribute('stroke-dashoffset', -u * 400 * px); }
  else ok.setAttribute('opacity', 0);
  // baraj iğnesi
  if (S.pin && cfg.baraj) {
    const [x, y] = P(...cfg.baraj); const s = sm(.2, .4, u), pulse = 1 + .25 * Math.sin(u * 30);
    pin.setAttribute('transform', `translate(${x},${y}) scale(${px * s * pulse})`); pin.setAttribute('opacity', s);
  } else pin.setAttribute('opacity', 0);
}
