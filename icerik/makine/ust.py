"""Üst katman: ASCII tarama geçişi, çizgili etiketler, göstergeler, kelime vurgulu altyazı.
python3 ust.py <ham.mp4> <nokta.json> <altyazi.json> <ses.wav> <cikti.mp4> [kare,kare -> png]
Konuya özel kısım: <konu>/kat.py (nokta.json'un yanında ya da KONU klasöründe)"""
import sys, json, math, subprocess, os, numpy as np, cv2, cairocffi as C
from PIL import Image, ImageDraw, ImageFont
HAM, NK, ALT, SES, CIK = sys.argv[1:6]; SEC = [int(x) for x in sys.argv[6].split(',')] if len(sys.argv) > 6 else None
J = json.load(open(NK)); K = J['K']; D = J['D']; FPS = J['fps']; ALTY = json.load(open(ALT)); W, H = 1080, 1920; T0 = np.concatenate([[0], np.cumsum(D)])
KLS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'font')
import cizim as Z
SARI = (1, .70, .10); BEY = (1, 1, 1); KIR = (1, .20, .10); YES = (.25, .88, .45); KOY = (.035, .05, .08)
# cairo + PIL: yazı PIL ile (ttf dosyası), çizgi cairo ile
_f = {}
def F(b, w=900):
    k = (b, w)
    if k not in _f: _f[k] = ImageFont.truetype(f'{KLS}/M{w}.ttf' if w != 'mono' else '/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf', b)
    return _f[k]
def cl(x, a=0., b=1.): return min(b, max(a, x))
def eo(a, b, x): t = cl((x - a) / (b - a)); return 1 - (1 - t) ** 4
class Kat:
    def __init__(s): s.im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); s.d = ImageDraw.Draw(s.im); s.bos = True
    def ciz(s, fn):
        sf = C.ImageSurface(C.FORMAT_ARGB32, W, H); c = C.Context(sf); fn(c); a = np.frombuffer(sf.get_data(), np.uint8).reshape(H, W, 4).copy()
        al = a[..., 3:4].astype(np.float32); m = al[..., 0] > 0; rgb = a[..., :3].astype(np.float32); rgb[m] = np.minimum(255, rgb[m] * 255 / al[m])
        o = np.dstack([rgb[..., 2], rgb[..., 1], rgb[..., 0], al[..., 0]]).astype(np.uint8); s.im.alpha_composite(Image.fromarray(o)); s.d = ImageDraw.Draw(s.im); s.bos = False
    def yazi(s, t, x, y, b, c=BEY, a=1., w=900, an='lm', st=0):
        if a <= .01: return
        q = tuple(int(v * 255) for v in c)
        if a >= .99: s.d.text((x, y), t, font=F(b, w), fill=q + (255,), anchor=an, stroke_width=st, stroke_fill=(6, 9, 15, 255))
        else:
            l = Image.new('RGBA', (W, H)); ImageDraw.Draw(l).text((x, y), t, font=F(b, w), fill=q + (int(255 * a),), anchor=an, stroke_width=st, stroke_fill=(6, 9, 15, int(255 * a))); s.im.alpha_composite(l); s.d = ImageDraw.Draw(s.im)
        s.bos = False
def rr(c, x, y, w, h, r):
    c.new_sub_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2); c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()
def etiket(L, nokta, x, y, bas, alt, a, renk=SARI, b=40, sag=None):
    """nokta: parçadaki yer; (x,y): kutunun sol üstü. a: 0..1 giriş"""
    if a <= 0: return
    w = max(F(b).getlength(bas), F(26, 700).getlength(alt) if alt else 0) + 48; h = b + 34 + (36 if alt else 0)
    x = min(max(28, x), W - 28 - w); sagda = nokta[0] < x + w / 2
    kx, ky = (x if nokta[0] < x else (x + w if nokta[0] > x + w else x + w / 2)), y + h / 2
    if x <= nokta[0] <= x + w: ky = y + h if nokta[1] > y else y
    g = eo(0, .5, a); q = eo(.35, 1, a)
    def fn(c):
        c.set_line_width(4); c.set_source_rgba(*renk, 1); c.move_to(*nokta); c.line_to(nokta[0] + (kx - nokta[0]) * g, nokta[1] + (ky - nokta[1]) * g); c.stroke()
        c.arc(*nokta, 11, 0, 7); c.fill(); c.set_source_rgba(1, 1, 1, 1); c.arc(*nokta, 4.5, 0, 7); c.fill()
        if q > 0:
            rr(c, x + w * (1 - q) / 2, y, w * q, h, 14); c.set_source_rgba(*KOY, .90); c.fill_preserve(); c.set_source_rgba(*renk, .95); c.set_line_width(3); c.stroke()
    L.ciz(fn)
    if q > .8:
        al = cl((q - .8) / .2); L.yazi(bas, x + 24, y + 16 + b / 2, b, a=al)
        if alt: L.yazi(alt, x + 24, y + b + 42, 26, renk, al, 700)
def panel(c, x, y, w, h, a=1, renk=None):
    rr(c, x, y, w, h, 22); c.set_source_rgba(*KOY, .88 * a); c.fill_preserve(); c.set_source_rgba(*(renk or (.45, .55, .7)), .8 * a); c.set_line_width(3); c.stroke()
def bas(u, s, a, sure=.55): return cl((s - a) / sure)
# ---- ASCII ----
CW, CH = 15, 24; GL = " .:-=+*ot7L5%X8#M@"; ff = ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf', 24); AT = []
for g in GL:
    i = Image.new('L', (CW, CH)); ImageDraw.Draw(i).text((CW / 2, CH / 2 + 1), g, font=ff, fill=255, anchor='mm'); AT.append(np.array(i))
AT = np.array(AT)
def ascii_(im, t):
    k = cv2.resize(im, (W // CW, H // CH), interpolation=cv2.INTER_AREA); g = cv2.cvtColor(k, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
    bl = cv2.GaussianBlur(cv2.cvtColor(cv2.resize(im, (W // CW * 3, H // CH * 3), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY), (3, 3), 0).astype(np.float32) / 255
    ed = np.hypot(cv2.Sobel(bl, cv2.CV_32F, 1, 0), cv2.Sobel(bl, cv2.CV_32F, 0, 1)); ed = cv2.resize(ed, (W // CW, H // CH), interpolation=cv2.INTER_AREA)
    ed = np.where(ed > .10, np.clip(ed * 1.9, 0, .85), 0); g = np.clip(np.clip((g - .13) / .62, 0, 1) ** .8 + ed, 0, 1)
    rn = np.random.default_rng(int(t * 12)).random(g.shape); ix = np.clip((g * (len(GL) - 1) + (rn < .03) * 2).astype(int), 0, len(GL) - 1)
    m = AT[ix].transpose(0, 2, 1, 3).reshape(H // CH * CH, W // CW * CW)
    hs = cv2.cvtColor(k, cv2.COLOR_BGR2HSV).astype(np.float32); hs[..., 1] = np.minimum(255, hs[..., 1] * 1.35); hs[..., 2] = np.minimum(255, np.maximum(hs[..., 2] * 1.25, 60) + 150 * ed); k = cv2.cvtColor(hs.astype(np.uint8), cv2.COLOR_HSV2BGR)
    kb = cv2.resize(k, (W // CW * CW, H // CH * CH), interpolation=cv2.INTER_NEAREST); o = np.zeros_like(im); mm = cv2.cvtColor(m, cv2.COLOR_GRAY2BGR)
    r = cv2.multiply(kb, mm, scale=1 / 255.); r = cv2.add(r, cv2.multiply(kb, np.full_like(kb, 28), scale=1 / 255.)); o[:r.shape[0], :r.shape[1]] = r; return o
def tara(im, q, t, ters=False):
    """q 0..1: tarama çizgisi yukarıdan iner; altında/üstünde ASCII. ters=False: ASCII'ye dönüşür, True: ASCII'den gerçeğe"""
    y = int(cl(q) * (H + 60)) - 30; A = ascii_(im, t); o = im.copy(); y_ = max(0, min(H, y))
    if ters: o[y_:] = A[y_:]
    else: o[:y_] = A[:y_]
    if 0 < q < 1:
        for d, g in ((26, .25), (12, .5), (4, 1.)):
            a, b = max(0, y - d), min(H, y + d)
            if b > a: o[a:b] = cv2.addWeighted(o[a:b], 1, np.full_like(o[a:b], (60, 190, 255)), g, 0)
    return o
_son = {}
def stil(ad, im, f):
    """çizim stilleri 12 kare/sn işler (elle çizilmiş hissi): tek karelerde önceki çizim tutulur"""
    if ad in ('hologram', 'neon'): return Z.STIL[ad](im, f)
    if f % 2 and _son.get('a') == (ad, f - 1): return _son['c']
    c = Z.STIL[ad](im, f // 2); _son.update(a=(ad, f), c=c); return c
def ara(im, ad, f, s, g0, g1, tur, c0=None, c1=None, tur2=None, mer=(540, 960)):
    """g0-g1: stile giriş, c0-c1: 3B'ye dönüş"""
    if s <= g0 or (c1 is not None and s >= c1): return im
    B = stil(ad, im, f)
    if s < g1: return Z.gecis(im, B, (s - g0) / (g1 - g0), tur, mer)
    if c0 is not None and s > c0: return Z.gecis(B, im, (s - c0) / (c1 - c0), tur2 or tur, mer)
    return B
MONTAJ = ['riso', 'ukiyoe', 'vitray', 'neon', 'piksel', 'mavikopya', 'kagit', 'roman', 'tahta', 'suluboya', 'sessizfilm', 'hologram']; MS = 4 / 24
def montaj(im, f, s, d):
    """kapanış: 12 stil art arda + sonda ASCII taraması"""
    n = int(s / MS)
    if n < len(MONTAJ): return stil(MONTAJ[n], im, f)
    return tara(im, (s - d + .55) / .5, f / FPS) if s > d - .55 else im
def kapanis(L, s):
    q = cl((s - 1.55) / 1.9)
    if q > 0: L.ciz(lambda c: Z.fourier(c, q * q * (3 - 2 * q), 540, 310, .86))
def patlama(L, yazi, x, y, z, b0=130):
    """çizgi roman patlaması; z: başlangıçtan beri saniye"""
    if not .0 < z < 1.0: return
    b = eo(0, .18, z) * (1 + .04 * math.sin(z * 50))
    def pat(c):
        for o, col in ((1.10, (.05, .05, .07)), (1., (1, .82, .12)), (.80, (1, .30, .12))):
            for j in range(28):
                r_ = (300 if j % 2 else 205 + 30 * math.sin(j * 5)) * b * o; w_ = j * math.pi / 14; (c.move_to if j == 0 else c.line_to)(x + r_ * 1.1 * math.cos(w_), y + r_ * .8 * math.sin(w_))
            c.close_path(); c.set_source_rgba(*col, 1); c.fill()
    L.ciz(pat); L.yazi(yazi, x, y, max(10, int(b0 * b)), BEY, 1, 900, 'mm', 10)
def tr(x, n=1): return f'{x:.{n}f}'.replace('.', ',')
KON = os.path.dirname(os.path.abspath(NK)) if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(NK)), 'kat.py')) else os.environ['KONU']
exec(compile(open(os.path.join(KON, 'kat.py')).read(), 'kat.py', 'exec'))   # hibrit(im, f, k) ve katman(L, f, k)
def altyazi(L, t):
    g = next((g for g in ALTY if g['a'] <= t < g['b']), None)
    if not g: return
    b = 66; bo = 18; sat = [[]]; x = 0
    for w in g['w']:
        l = F(b).getlength(w['t'])
        if x + l > 940 and sat[-1]: sat.append([]); x = 0
        sat[-1].append((w, l)); x += l + bo
    y = 1548 - (len(sat) - 1) * 41; m = .92 + .08 * eo(0, .12, t - g['a'])
    for s in sat:
        top = sum(l for _, l in s) + bo * (len(s) - 1); x = (W - top) / 2
        for w, l in s:
            if w['a'] <= t < w['b']:
                L.d.rounded_rectangle((x - 12, y - 41, x + l + 12, y + 43), 14, fill=(255, 179, 26, 255)); L.yazi(w['t'], x, y, b, (.03, .05, .08))
            else: L.yazi(w['t'], x, y, b, BEY, st=6)
            x += l + bo
        y += 86
def isle(im, f):
    k = K[min(f, len(K) - 1)]; im = hibrit(im, f, k); L = Kat(); katman(L, f, k); altyazi(L, f / FPS)
    o = np.asarray(L.im); a = o[..., 3]; ys = np.where(a.any(1))[0]
    if len(ys):
        y0, y1 = ys[0], ys[-1] + 1; A = a[y0:y1, :, None].astype(np.uint16); v = o[y0:y1, :, 2::-1].astype(np.uint16); im = im.copy()
        im[y0:y1] = ((v * A + im[y0:y1].astype(np.uint16) * (255 - A) + 127) // 255).astype(np.uint8)
    return im
if __name__ == '__main__':
    if SEC:
        for f in SEC:
            r = subprocess.run(['ffmpeg', '-loglevel', 'error', '-ss', f'{(f + .3) / FPS:.4f}', '-i', HAM, '-frames:v', '1', '-vf', f'scale={W}:{H}:flags=lanczos', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True).stdout
            cv2.imwrite(f'{CIK}_{f:05d}.png', isle(np.frombuffer(r, np.uint8).reshape(H, W, 3), f))
        sys.exit()
    A, B = int(os.environ.get('A', 0)), int(os.environ.get('B', len(K)))
    g = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-ss', f'{A / FPS:.5f}', '-i', HAM, '-vf', f'scale={W}:{H}:flags=lanczos', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE, bufsize=W * H * 3)
    y = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'fast', '-crf', '15', '-pix_fmt', 'yuv420p', CIK], stdin=subprocess.PIPE)
    for f in range(A, B):
        r = g.stdout.read(W * H * 3)
        if len(r) < W * H * 3: print('NOT: kare bitti', f); break
        y.stdin.write(isle(np.frombuffer(r, np.uint8).reshape(H, W, 3), f).tobytes())
    y.stdin.close(); y.wait(); g.kill()
