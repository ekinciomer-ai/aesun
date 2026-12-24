import fs from 'fs'; import http from 'http'; import path from 'path'; import { spawn } from 'child_process';
const R = '/home/claude/p7/site';
const pp = (await import(R + '/engine/node_modules/puppeteer-core/lib/esm/puppeteer/puppeteer-core.js')).default;
const mt = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.jpg': 'image/jpeg' };
const sv = http.createServer((q, s) => { const f = path.join(R, decodeURIComponent(q.url.split('?')[0])); if (!f.startsWith(R) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { s.writeHead(404); return s.end(); } s.writeHead(200, { 'content-type': mt[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(s); }).listen(0, '127.0.0.1');
await new Promise(r => sv.once('listening', r));
const b = await pp.launch({ executablePath: '/usr/bin/google-chrome', headless: 'new', protocolTimeout: 0, args: ['--no-sandbox'] }); const p = await b.newPage();
p.on('pageerror', e => console.log('HATA', e.message)); p.on('console', m => m.type() === 'error' && console.log('K', m.text()));
await p.goto(`http://127.0.0.1:${sv.address().port}/d2/film.html`); await p.waitForFunction(() => window.__ready, { timeout: 60000 });
const M = await p.evaluate(() => window.__meta); fs.writeFileSync('/home/claude/p7/meta2.json', JSON.stringify(M, null, 1));
const al = async (t, q = .95) => Buffer.from((await p.evaluate(async (t, q) => { await window.render(t); return document.getElementById('out').toDataURL('image/jpeg', q); }, t, q)).split(',')[1], 'base64');
const [m, a, c, o] = process.argv.slice(2);if(m==='adlar'){for(const x of M.LS)console.log(x.id,x.s.toFixed(2),(x.e-x.s).toFixed(2),x.pl||x.dun||'-');}
if (m === 'kare') { let i = 0; fs.mkdirSync('/home/claude/p7/kare2', { recursive: true }); for (const t of a.split(',')) fs.writeFileSync(`/home/claude/p7/kare2/${String(i++).padStart(2, '0')}.jpg`, await al(+t)); }
else if (m === 'video') {
  const n0 = +a, n1 = Math.min(+c, Math.round(M.DUR * 24));
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', '24', '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '12', '-pix_fmt', 'yuv420p', o], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let i = n0; i < n1; i++) if (!ff.stdin.write(await al(i / 24))) await new Promise(r => ff.stdin.once('drain', r));
  ff.stdin.end(); await new Promise(r => ff.on('close', r));
}
await b.close(); sv.close();
