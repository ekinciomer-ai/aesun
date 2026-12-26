const { createCanvas, GlobalFonts } = require('@napi-rs/canvas');
const { spawn } = require('child_process');
const W = 1080, H = 1920, FPS = 30;
const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const lerp = (a, b, t) => a + (b - a) * t;
const ss = t => { t = cl(t); return t * t * (3 - 2 * t); };
const io = t => { t = cl(t); return t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; };
const out = t => 1 - Math.pow(1 - cl(t), 3);
const seg = (t, a, b) => cl((t - a) / (b - a));
const rng = s => () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
const hex = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
const mix = (a, b, t) => { a = hex(a); b = hex(b); return '#' + a.map((v, i) => Math.round(lerp(v, b[i], cl(t))).toString(16).padStart(2, '0')).join(''); };
const rr = (g, x, y, w, h, r) => { g.beginPath(); g.roundRect(x, y, w, h, r); };
function glow(g, x, y, r, col, a = 1) {
  const [R, G, B] = hex(col), q = g.createRadialGradient(x, y, 0, x, y, r);
  q.addColorStop(0, `rgba(${R},${G},${B},${a})`); q.addColorStop(.4, `rgba(${R},${G},${B},${a * .35})`); q.addColorStop(1, `rgba(${R},${G},${B},0)`);
  g.save(); g.globalCompositeOperation = 'lighter'; g.fillStyle = q; g.fillRect(x - r, y - r, 2 * r, 2 * r); g.restore();
}
// iki kemikli uzuv
function limb(g, a, b, l, bend, w, col) {
  let dx = b[0] - a[0], dy = b[1] - a[1], d = Math.hypot(dx, dy) || 1, h = Math.sqrt(Math.max(0, l * l / 4 - d * d / 4));
  const k = [(a[0] + b[0]) / 2 - dy / d * h * bend, (a[1] + b[1]) / 2 + dx / d * h * bend];
  g.strokeStyle = col; g.lineWidth = w; g.lineCap = g.lineJoin = 'round';
  g.beginPath(); g.moveTo(...a); g.quadraticCurveTo(k[0], k[1], b[0], b[1]);
  if (h > 4) { g.beginPath(); g.moveTo(...a); g.lineTo(...k); g.lineTo(...b); }
  g.stroke();
}
const grain = (() => { const c = createCanvas(540, 540), g = c.getContext('2d'), im = g.createImageData(540, 540), r = rng(9); for (let i = 0; i < im.data.length; i += 4) { const v = r() < .5 ? 0 : 255; im.data[i] = im.data[i + 1] = im.data[i + 2] = v; im.data[i + 3] = r() * 13; } g.putImageData(im, 0, 0); return c; })();
function post(g, f, vig = .45) {
  const o = (f * 137) % 500; for (let y = -o; y < H; y += 540) for (let x = -((f * 211) % 500); x < W; x += 540) g.drawImage(grain, x, y);
  const q = g.createRadialGradient(W / 2, H * .5, 600, W / 2, H * .5, 1250); q.addColorStop(0, 'rgba(10,4,20,0)'); q.addColorStop(1, `rgba(10,4,20,${vig})`); g.fillStyle = q; g.fillRect(0, 0, W, H);
}
async function main(frame, dur) {
  const [, , mode, a, b, o] = process.argv, c = createCanvas(W, H), g = c.getContext('2d');
  if (mode === 'sheet') {
    const ts = a.split(',').map(Number), cols = +(o || 6), w = 270, h = 480, s = createCanvas(cols * w, Math.ceil(ts.length / cols) * h), sg = s.getContext('2d');
    ts.forEach((t, i) => { g.reset ? g.reset() : 0; frame(g, t, Math.round(t * FPS)); sg.drawImage(c, i % cols * w, (i / cols | 0) * h, w, h); sg.fillStyle = '#fff'; sg.font = '20px Inter'; sg.fillText(t, i % cols * w + 6, (i / cols | 0) * h + 474); });
    require('fs').writeFileSync(b, s.toBuffer('image/jpeg', 88)); return;
  }
  const f0 = +a, f1 = Math.min(+b, Math.round(dur * FPS));
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', `${W}x${H}`, '-r', FPS, '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-threads', '1', o], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let f = f0; f < f1; f++) { g.reset(); frame(g, f / FPS, f); if (!ff.stdin.write(Buffer.from(c.data()))) await new Promise(r => ff.stdin.once('drain', r)); }
  ff.stdin.end(); await new Promise(r => ff.on('close', r));
}
module.exports = { W, H, FPS, cl, lerp, ss, io, out, seg, rng, hex, mix, rr, glow, limb, post, main, createCanvas, GlobalFonts };
