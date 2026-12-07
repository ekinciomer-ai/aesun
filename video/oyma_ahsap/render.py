# Oyma Ahşap Masal — "Tahta Vadi" deneme bölümü (tamamen kodla, ücretsiz)
# Format kuralları: icerik/rehber/OYMA_AHSAP_FORMATI.md
# Kullanım: python3 render.py [cikti.mp4] [--onizleme]
import math, os, random, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy.spatial import cKDTree

SS = 1.5                   # çizim ölçeği: 720x1280 tasarım koordinatı → 1080x1920 doğal çözünürlük
W, H = 1080, 1920
FPS = 24
DUR = 33.0
VAR = 3                    # oyma "kaynama" çeşidi (her tutulan karede değişir)
BASE = os.path.dirname(os.path.abspath(__file__))
FONT = '/usr/share/fonts/truetype/google-fonts/ofl/bitter/Bitter[wght].ttf'

# ---------------------------------------------------------------- dokular
def smooth_noise(rng, gw, gh):
    a = rng.random((gh, gw)).astype(np.float32)
    return np.array(Image.fromarray((a * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC), np.float32) / 255.0

def grain_map(seed):
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    n1 = smooth_noise(rng, 9, 16); n2 = smooth_noise(rng, 40, 70)
    v = (yy + 38 * n1 + 6 * n2 + 0.08 * xx) * 0.16
    rings = 0.5 + 0.5 * np.sin(v)
    rings = rings ** 3
    fib = smooth_noise(rng, 360, 40) * 0.5 + smooth_noise(rng, 180, 640) * 0.5
    return 0.92 + 0.09 * rings + 0.05 * (fib - 0.5)

def facet_map(seed, cell=40):
    """Bıçak izi: her hücre ayrı eğimli bir yüzey (oyma)."""
    rng = np.random.default_rng(seed)
    n = int(W * H / (cell * cell))
    pts = rng.random((n, 2)) * [W, H]
    yy, xx = np.mgrid[0:H, 0:W]
    _, idx = cKDTree(pts).query(np.c_[xx.ravel(), yy.ravel()])
    idx = idx.reshape(H, W)
    ang = rng.random(n) * 2 * math.pi
    nx, ny = np.cos(ang)[idx], np.sin(ang)[idx]
    dx, dy = xx - pts[idx, 0], yy - pts[idx, 1]
    off = (rng.random(n)[idx] - 0.5) * 0.04
    b = 1.0 + 0.05 * (dx * nx + dy * ny) / cell + off
    b = np.asarray(Image.fromarray(((b - 0.8) * 600).clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)), np.float32) / 600 + 0.8
    return np.clip(b, 0.9, 1.1)

MATS = {  # malzeme: (r,g,b) — milli park afişi paleti, boyalı/çıplak ahşap
    'cam':      (204, 156, 98),   # kuş gövdesi (çam)
    'cam_kol':  (166, 112, 62),
    'cam_acik': (228, 190, 140),
    'ceviz':    (120, 76, 44),    # baykuş
    'ceviz_ac': (170, 122, 76),
    'yuz':      (214, 176, 120),
    'koyu':     (48, 30, 18),
    'turuncu':  (214, 128, 46),
    'dal':      (104, 66, 38),
    'govde':    (88, 56, 32),
    'yesil':    (46, 92, 70),
    'yesil2':   (34, 72, 56),
    'dag':      (104, 90, 126),
    'tepe':     (70, 112, 92),
    'toprak':   (176, 116, 58),
    'gunes':    (246, 206, 104),
    'krem':     (238, 220, 186),
}
CARVE = []
def build_textures():
    global TEX
    for v in range(VAR):
        CARVE.append(grain_map(100 + v) * facet_map(200 + v))
    TEX = {}
    for k, c in MATS.items():
        TEX[k] = []
        for v in range(VAR):
            arr = np.clip(CARVE[v][..., None] * np.array(c, np.float32), 0, 255).astype(np.uint8)
            TEX[k].append(Image.fromarray(arr, 'RGB'))
    # gökyüzü: yatay boyalı tahta kalaslar (afiş bantları)
    TEX['gok'] = []
    bands = [(52, 92, 120), (74, 120, 138), (112, 150, 150), (168, 168, 140), (222, 170, 112), (240, 150, 96)]
    for v in range(VAR):
        g = grain_map(300 + v) * facet_map(400 + v, cell=60)
        arr = np.zeros((H, W, 3), np.float32)
        ph = H // len(bands) + 1
        for i, c in enumerate(bands):
            arr[i * ph:(i + 1) * ph] = c
        arr = arr * g[..., None]
        for i in range(1, len(bands)):
            arr[i * ph - 2:i * ph + 1] *= 0.55
        TEX['gok'].append(Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)))

# ---------------------------------------------------------------- çizim araçları
def shift(m, dx, dy):
    s = Image.new('L', m.size, 0); s.paste(m, (dx, dy)); return s

def sub(a, b):
    return Image.fromarray(np.clip(np.asarray(a, np.int16) - np.asarray(b, np.int16), 0, 255).astype(np.uint8))

def scale_alpha(m, f):
    return Image.fromarray((np.asarray(m, np.float32) * f).astype(np.uint8))

class Ctx:
    def __init__(self, img, v, seed):
        self.img, self.v, self.seed = img, v, seed
        self.cam = (360.0, 640.0); self.s = 1.0
    def to_screen(self, pts, par=1.0):
        cx, cy = self.cam; d = (cx - 360) * par, (cy - 640) * par
        sp = 1 + (self.s - 1) * par
        return [(((x - 360 - d[0]) * sp + 360) * SS, ((y - 640 - d[1]) * sp + 640) * SS) for x, y in pts]
    def jitter(self, pts, key, amt=0.7):
        r = random.Random(hash((key, self.seed)))   # çizgi kaynaması
        return [(x + r.uniform(-amt, amt), y + r.uniform(-amt, amt)) for x, y in pts]

def carved(ctx, pts, mat, par=1.0, key=0, bevel=None, outline=True, world=True, live=False):
    """live=True: karakter (kaynar, doku nesneye yapışık). False: sabit dekor (kaynamaz)."""
    sp = ctx.to_screen(pts, par) if world else pts
    v = ctx.v if live else 0
    if live: sp = ctx.jitter(sp, (key, mat, len(pts)))
    xs = [p[0] for p in sp]; ys = [p[1] for p in sp]
    x0, y0 = max(0, int(min(xs)) - 8), max(0, int(min(ys)) - 8)
    x1, y1 = min(W, int(max(xs)) + 9), min(H, int(max(ys)) + 9)
    if x1 - x0 < 2 or y1 - y0 < 2: return
    m = Image.new('L', (x1 - x0, y1 - y0), 0)
    ImageDraw.Draw(m).polygon([(x - x0, y - y0) for x, y in sp], fill=255)
    if live:   # doku karakterle birlikte hareket eder (kaymaz)
        ax, ay = int(x0 - sp[0][0]) + 500, int(y0 - sp[0][1]) + 500
        ax = max(0, min(W - (x1 - x0), ax)); ay = max(0, min(H - (y1 - y0), ay))
        tex = TEX[mat][v].crop((ax, ay, ax + x1 - x0, ay + y1 - y0))
    else:
        tex = TEX[mat][v].crop((x0, y0, x1, y1))
    ctx.img.paste(tex, (x0, y0), m)
    sc = 1 + (ctx.s - 1) * par
    k = int(round((bevel if bevel is not None else max(2, 3 * sc)) * SS))
    if k > 0:
        lit = sub(m, shift(m, -k, k)).filter(ImageFilter.GaussianBlur(1.5))
        sh = sub(m, shift(m, k, -k)).filter(ImageFilter.GaussianBlur(1.5))
        ctx.img.paste((255, 236, 196), (x0, y0), scale_alpha(lit, 0.38))
        ctx.img.paste((34, 18, 8), (x0, y0), scale_alpha(sh, 0.5))
    if outline:
        e = sub(m, m.filter(ImageFilter.MinFilter(5 if SS > 1 else 3)))
        ctx.img.paste((40, 24, 12), (x0, y0), scale_alpha(e, 0.85))

def plastic(ctx, pts, color, par=1.0, hl=(0.35, 0.3)):
    """Plastik: pürüzsüz, kaynamaz, parlak — ahşap dünyaya yabancı."""
    sp = ctx.to_screen(pts, par)
    xs = [p[0] for p in sp]; ys = [p[1] for p in sp]
    x0, y0 = max(0, int(min(xs)) - 4), max(0, int(min(ys)) - 4)
    x1, y1 = min(W, int(max(xs)) + 5), min(H, int(max(ys)) + 5)
    if x1 - x0 < 2 or y1 - y0 < 2: return
    m = Image.new('L', (x1 - x0, y1 - y0), 0)
    ImageDraw.Draw(m).polygon([(x - x0, y - y0) for x, y in sp], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(0.8))
    w, h = m.size
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    bx, by = (min(xs) - x0), (min(ys) - y0); bw, bh = max(xs) - min(xs) + 1, max(ys) - min(ys) + 1
    u = (xx - bx) / bw; vv = (yy - by) / bh
    d = np.sqrt((u - hl[0]) ** 2 + (vv - hl[1]) ** 2)
    shade = np.clip(1.25 - d * 1.1, 0.45, 1.25)
    arr = np.clip(np.array(color, np.float32) * shade[..., None], 0, 255)
    spec = np.clip(1 - d / 0.11, 0, 1) ** 2
    arr = arr * (1 - spec[..., None]) + 255 * spec[..., None]
    ctx.img.paste(Image.fromarray(arr.astype(np.uint8)), (x0, y0), m)

def ell(cx, cy, rx, ry, n=16, a0=0.0):
    return [(cx + rx * math.cos(a0 + 2 * math.pi * i / n), cy + ry * math.sin(a0 + 2 * math.pi * i / n)) for i in range(n)]

def rot(pts, ang, px=0.0, py=0.0):
    c, s = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    return [(px + (x - px) * c - (y - py) * s, py + (x - px) * s + (y - py) * c) for x, y in pts]

def place(pts, x, y, sc, face=1, ang=0.0):
    p = [(px * face, py) for px, py in pts]
    p = rot(p, ang * face)
    return [(x + px * sc, y + py * sc) for px, py in p]

def lerp(a, b, t): return a + (b - a) * t
def clamp(t): return max(0.0, min(1.0, t))
def ease(t): t = clamp(t); return t * t * (3 - 2 * t)
def seg(t, a, b): return ease((t - a) / (b - a))

# ---------------------------------------------------------------- karakterler
def bird(ctx, x, y, sc, face=1, head=0.0, eye=1.0, wing=0.0, ang=0.0, shard=False, key=1, beak_open=0.0):
    """Çıta: oyma çam ağacından küçük kuş. Parçalar katı döner (tahta bükülmez)."""
    P = lambda pts: place(pts, x, y, sc, face, ang)
    carved(ctx, P([(-28, -6), (-60, -24), (-62, -8), (-30, 8)]), 'cam_kol', key=key + 1)        # kuyruk
    for lx in (-4, 9):                                                                          # bacaklar
        carved(ctx, P([(lx - 2, 18), (lx + 2, 18), (lx + 2, 40), (lx + 8, 42), (lx - 6, 42), (lx - 2, 40)]), 'turuncu', key=key + 2 + lx, bevel=1, live=True)
    carved(ctx, P(ell(0, 0, 34, 26, 14)), 'cam', key=key + 3)                                   # gövde
    carved(ctx, P(ell(8, 8, 21, 13, 10)), 'cam_acik', key=key + 4, bevel=1)                     # göğüs
    hp = lambda pts: P(rot(pts, head, 16, -12))
    carved(ctx, hp(ell(26, -24, 19, 19, 12)), 'cam', key=key + 5)                               # baş
    bo = beak_open * 8
    carved(ctx, hp([(42, -30), (60, -24 + bo * 0.2), (42, -20)]), 'turuncu', key=key + 6, bevel=1, live=True)
    if bo > 0:
        carved(ctx, hp([(42, -20), (56, -16 + bo), (42, -16)]), 'turuncu', key=key + 7, bevel=1, live=True)
    if shard:
        plastic(ctx, hp([(52, -26), (66, -34), (62, -18)]), (215, 30, 40))
    if eye < 0.3:   # kapalı göz: oyulmuş çizgi
        carved(ctx, hp([(26, -30), (38, -30), (37, -27), (27, -27)]), 'koyu', key=key + 8, bevel=0, outline=False, live=True)
    else:
        carved(ctx, hp(ell(32, -30, 8 * eye, 8 * eye, 10)), 'krem', key=key + 9, bevel=1, live=True)
        carved(ctx, hp(ell(33, -30, 4.5 * min(eye, 1.3), 4.5 * min(eye, 1.3), 8)), 'koyu', key=key + 10, bevel=0, live=True)
    wingp = [(px - 2, py - 4) for px, py in rot([(0, 0), (-40, -6), (-44, 6), (-4, 13)], wing)]
    carved(ctx, P(wingp), 'cam_kol', key=key + 11, live=True)

def owl(ctx, x, y, sc, head=0.0, eye=1.0, brow=0.0, wl=0.0, wr=0.0, key=50, blink=False):
    """Dede Baykuş: oyma cevizden. Kanatlar tahta kalas, kafa tek parça döner."""
    P = lambda pts: [(x + px * sc, y + py * sc) for px, py in pts]
    for s, wa in ((-1, wl), (1, wr)):                                                        # kanatlar (arkada)
        wing = [(0, 0), (14 * s, 8), (12 * s, 92), (-2 * s, 74)]
        carved(ctx, P([(px + 50 * s, py - 24) for px, py in rot(wing, wa * s)]), 'ceviz', key=key + (1 if s < 0 else 2), live=True)
    for fx in (-18, 14):
        carved(ctx, P([(fx, 74), (fx + 8, 74), (fx + 10, 88), (fx - 2, 88)]), 'turuncu', key=key + 3 + fx, bevel=1, live=True)
    carved(ctx, P(ell(0, 0, 58, 82, 18)), 'ceviz', key=key + 5, live=True)
    carved(ctx, P(ell(0, 22, 38, 54, 14)), 'ceviz_ac', key=key + 6, live=True)
    for i, (cx, cy) in enumerate([(-14, 6), (14, 6), (0, 26), (-18, 40), (18, 40), (0, 58)]):  # oyma tüy çentikleri
        carved(ctx, P([(cx - 8, cy), (cx, cy + 7), (cx + 8, cy), (cx, cy + 3)]), 'ceviz', key=key + 7 + i, bevel=1, outline=False, live=True)
    hp = lambda pts: P(rot(pts, head, 0, -20))
    for s in (-1, 1):
        carved(ctx, hp([(36 * s, -64), (58 * s, -98), (20 * s, -74)]), 'ceviz', key=key + 14 + s)  # kulak tüyleri
    for s in (-1, 1):
        carved(ctx, hp(ell(22 * s, -40, 24, 24, 14)), 'yuz', key=key + 17 + s, live=True)
        if blink:
            carved(ctx, hp([(22 * s - 12, -40), (22 * s + 12, -40), (22 * s + 11, -36), (22 * s - 11, -36)]), 'koyu', key=key + 20 + s, bevel=0, outline=False, live=True)
        else:
            r = 9 * eye
            carved(ctx, hp(ell(22 * s, -40, r, r, 10)), 'koyu', key=key + 20 + s, bevel=0, live=True)
        b = [(-14, 0), (14, 0), (14, 6), (-14, 6)]
        carved(ctx, hp([(px + 22 * s, py - 70) for px, py in rot(b, brow * -s)]), 'ceviz', key=key + 23 + s, bevel=1, live=True)
    carved(ctx, hp([(-8, -30), (8, -30), (0, -14)]), 'turuncu', key=key + 26, bevel=1, live=True)

def pine(ctx, x, yb, h, par, key, mat='yesil'):
    carved(ctx, [(x - 0.05 * h, yb), (x + 0.05 * h, yb), (x + 0.04 * h, yb - 0.3 * h), (x - 0.04 * h, yb - 0.3 * h)], 'govde', par, key)
    for i in range(3):
        b = yb - 0.18 * h - i * 0.25 * h; w = 0.32 * h * (1 - i * 0.22)
        carved(ctx, [(x - w, b), (x + w, b), (x, b - 0.42 * h)], mat, par, key + i + 1)

def background(ctx, warm=0.0):
    ctx.img.paste(TEX['gok'][ctx.v], (0, 0))
    sx, sy = ctx.to_screen([(530, 470 + warm * 120)], 0.08)[0]
    for r, m in ((88, 'gunes'), (62, 'krem'), (40, 'gunes')):
        carved(ctx, ell(sx, sy, r * SS * (1 + (ctx.s - 1) * 0.08), r * SS * (1 + (ctx.s - 1) * 0.08), 24), m, world=False, key=900 + r)
    carved(ctx, [(-400, 900), (-100, 560), (90, 700), (260, 520), (430, 690), (600, 540), (1100, 760), (1100, 1600), (-400, 1600)], 'dag', 0.25, 1)
    carved(ctx, [(-400, 960), (120, 780), (420, 900), (800, 780), (1100, 860), (1100, 1600), (-400, 1600)], 'tepe', 0.5, 2)
    for i, px in enumerate((40, 110, 300, 360, 620)):
        pine(ctx, px, 900 + (i % 2) * 20, 150 + 30 * (i % 3), 0.5, 10 + i * 5, 'yesil2')
    carved(ctx, [(-400, 1080), (200, 1000), (600, 1060), (1100, 1000), (1100, 1800), (-400, 1800)], 'toprak', 0.8, 3)
    pine(ctx, 140, 1110, 940, 1.0, 40)                       # büyük çam (balonun patlayacağı yer)
    carved(ctx, [(147, 205), (153, 205), (150, 150)], 'yesil', 1.0, 49, bevel=1)   # tepedeki iğne
    carved(ctx, [(650, -600), (780, -600), (790, 1400), (640, 1400)], 'govde', 1.0, 60)  # sağdaki ağaç gövdesi
    carved(ctx, [(380, 822), (660, 812), (660, 846), (390, 840)], 'dal', 1.0, 61)          # dal
    carved(ctx, ell(470, 832, 9, 6, 8), 'govde', 1.0, 62, bevel=1)                         # budak

def balloon(ctx, x, y, alpha_string=True, sx=1.0):
    pts = ctx.to_screen([(x, y + 56), (x - 4, y + 160)])
    d = ImageDraw.Draw(ctx.img)
    if alpha_string:
        d.line([pts[0], pts[1]], fill=(230, 230, 236), width=max(2, int(2 * ctx.s * SS)))
    plastic(ctx, [(x - 6, y + 62), (x + 6, y + 62), (x, y + 52)], (190, 20, 30))
    plastic(ctx, ell(x, y, 46 * sx, 56 / sx, 32), (222, 28, 40))

# ---------------------------------------------------------------- zaman çizelgesi
def hold_for(t):
    if 19.4 <= t < 24.0: return 1      # hızlı hareket: birlerde
    if t >= 27.0: return 3             # duygusal, yavaş: üçlerde
    return 2                           # varsayılan: ikilerde (stop-motion)

def text(ctx, s, y, size, a=1.0, col=(246, 232, 200)):
    if a <= 0: return
    f = ImageFont.truetype(FONT, int(size * SS)); y = y * SS
    try: f.set_variation_by_axes([800])
    except Exception: pass
    layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    tw = d.textlength(s, font=f)
    d.text(((W - tw) / 2, y), s, font=f, fill=col + (255,), stroke_width=max(4, int(size * SS) // 12), stroke_fill=(46, 26, 12, 255))
    if a < 1:
        layer.putalpha(scale_alpha(layer.getchannel('A'), a))
    ctx.img.paste(layer, (0, 0), layer)

BIRD_HOME = (470, 792); OWL_HOME = (560, 755)

def balloon_pos(t):
    if t < 5: return (lerp(-90, 230, ease(t / 4.6)), 470 + 18 * math.sin(t * 1.7))
    if t < 13: return (230 + 4 * math.sin(t), 470 + 10 * math.sin(t * 1.7))
    k = seg(t, 13, 19.5)
    return (lerp(230, 165, k) + 6 * math.sin(t * 2), lerp(470, 128, k))

def bezier(p0, p1, p2, k):
    return ((1 - k) ** 2 * p0[0] + 2 * (1 - k) * k * p1[0] + k * k * p2[0],
            (1 - k) ** 2 * p0[1] + 2 * (1 - k) * k * p1[1] + k * k * p2[1])

def frame(t, v, seed):
    img = Image.new('RGB', (W, H)); ctx = Ctx(img, v, seed)
    warm = seg(t, 26.5, 33)
    # ---- kamera
    if t < 5:   ctx.cam, ctx.s = (360, 640), 1.0
    elif t < 11: ctx.cam, ctx.s = (lerp(520, 505, seg(t, 5, 11)), 765), lerp(2.2, 2.35, seg(t, 5, 11))
    elif t < 18: k = seg(t, 11, 18); ctx.cam, ctx.s = (lerp(330, 220, k), lerp(640, 360, k)), lerp(1.25, 1.4, k)
    elif t < 19.6: ctx.cam, ctx.s = (205, 300), 1.45
    elif t < 22.5: k = seg(t, 19.6, 22.3); ctx.cam, ctx.s = (lerp(205, 330, k), lerp(300, 640, k)), 1.3
    elif t < 27: k = seg(t, 22.5, 26.6); ctx.cam, ctx.s = (lerp(330, 515, k), lerp(640, 770, k)), lerp(1.3, 1.8, k)
    else: ctx.cam, ctx.s = (515, 770), lerp(2.3, 2.5, seg(t, 27, 33))
    background(ctx, warm)

    # ---- baykuş
    ox, oy = OWL_HOME; ohead = 0.0; obrow = 0.0; wl = wr = 0.0; oeye = 1.0; oblink = False
    if 8.6 < t < 11:  # endişe: kaşlar, yavaş baş sallama
        obrow = 14 * seg(t, 8.6, 9.2); ohead = 9 * math.sin((t - 9.2) * 5) * clamp((t - 9.2) * 3) * (1 - seg(t, 10.4, 11))
    if 22.4 <= t < 26.6:  # dalış ve yakalama
        if t < 23.8:
            k = seg(t, 22.4, 23.8); ox, oy = bezier(OWL_HOME, (520, 560), (300, 780), k)
        else:
            k = seg(t, 23.8, 26.4); ox, oy = bezier((300, 780), (430, 600), OWL_HOME, k)
        flap = 40 * math.sin(t * 16)
        wl = wr = -95 + flap; obrow = 10; oeye = 1.15
    if t >= 27:
        obrow = -6; wl = -62 * seg(t, 27.3, 28.4); oblink = 30.8 < t < 31.6 or t > 32.3
    if 26.4 < t < 27.0: oy += 6 * math.sin((t - 26.4) * 20) * (1 - seg(t, 26.4, 27))  # iniş sarsıntısı

    # ---- kuş
    bx, by = BIRD_HOME; bface = 1; bhead = 0; beye = 1.0; bwing = 0; bang = 0; bshard = False; bbeak = 0
    if t < 6.2:  # gagalama / zıplama
        hop = abs(math.sin(t * 3.3)) ; by -= 10 * hop * (t > 5); bhead = 18 * max(0, math.sin(t * 6.6))
    elif t < 8.0:  # fark etme → işleme
        bface = -1; bhead = -6
        beye = 1.0 if t < 6.9 else lerp(1.0, 1.6, seg(t, 6.9, 7.6))
    elif t < 11:  # tepki: kanat çırpma, heves
        bface = -1; beye = 1.5; bwing = -40 + 35 * math.sin(t * 14); by -= 14 * abs(math.sin(t * 6))
        bbeak = 1 if t < 9 else 0
    elif t < 13:  # uçuş
        k = seg(t, 11, 13); bp = balloon_pos(t)
        bx, by = bezier(BIRD_HOME, (380, 560), (bp[0] - 4, bp[1] + 134), k)
        bface = -1; bwing = -70 + 60 * math.sin(t * 22); beye = 1.4; bang = -8
    elif t < 19.5:  # balonla yükseliş: sevinç → endişe
        bp = balloon_pos(t); bx, by = bp[0] - 4, bp[1] + 134
        bface = -1; bwing = -30 + 25 * math.sin(t * 9)
        if t < 16.6: beye = 1.3; bbeak = 1 if t < 14.2 else 0; bhead = -10
        else:
            bhead = lerp(0, 35, seg(t, 16.6, 17.2)); beye = lerp(1.3, 1.7, seg(t, 16.9, 17.5)); bwing = -10
    elif t < 23.8:  # düşüş
        k = clamp((t - 19.6) / 4.2)
        bx = lerp(161, 300, k); by = lerp(262, 690, k ** 1.6); bang = (t - 19.6) * 420
        beye = 1.7; bwing = -80 + 40 * math.sin(t * 30)
    elif t < 26.6:  # baykuşun üstünde
        bx, by = ox - 4, oy - 90; bface = -1; beye = 1.2; bwing = -20; bang = 0
    elif t < 27.0:  # iner
        k = seg(t, 26.6, 26.95); bx, by = lerp(ox - 4, BIRD_HOME[0], k), lerp(oy - 90, BIRD_HOME[1], k) - 20 * math.sin(k * math.pi)
        bface = 1
    else:  # son: titreme, parçaya bakış, bırakma, sokulma
        bface = 1; bshard = t < 30.0; bx += 1.6 * math.sin(t * 40) * (1 - seg(t, 28.0, 29.0))
        if t > 29.2: bhead = lerp(0, 32, seg(t, 29.2, 29.7)) * (1 - seg(t, 30.3, 30.8))
        bbeak = 1 if 29.9 < t < 30.3 else 0
        if t > 30.6: bang = 12 * seg(t, 30.6, 31.3); bx += 10 * seg(t, 30.6, 31.3); beye = 1.0 - 0.9 * seg(t, 31.3, 31.6)
    ctx_s = 0.62

    # ---- balon / patlama / parça
    bp = balloon_pos(t)
    if t < 19.5:
        if t < 13: balloon(ctx, *bp)
        else:
            stretch = 1 + 0.04 * math.sin(t * 10)
            balloon(ctx, *bp, sx=stretch)
    elif t < 20.6:  # pat: pürüzsüz plastik kırıklar
        k = (t - 19.5)
        r = random.Random(7)
        for i in range(12):
            a = r.uniform(0, 2 * math.pi); sp = r.uniform(140, 320)
            cx = 165 + math.cos(a) * sp * k; cy = 128 + math.sin(a) * sp * k + 300 * k * k
            plastic(ctx, rot([(cx - 9, cy - 5), (cx + 10, cy - 2), (cx, cy + 9)], i * 40 + k * 600, cx, cy), (222, 28, 40))
        if k < 0.25:
            sp_ = ctx.to_screen([(165, 128)])[0]; R = (40 + 400 * k) * ctx.s * SS
            ImageDraw.Draw(img).ellipse([sp_[0] - R, sp_[1] - R, sp_[0] + R, sp_[1] + R], outline=(255, 248, 230), width=int(12 * (1 - k * 4)) + 1)
    if 30.0 <= t < 31.2:  # bırakılan parça düşer
        k = t - 30.0
        cx, cy = BIRD_HOME[0] + 40, BIRD_HOME[1] - 18 + 420 * k * k
        plastic(ctx, rot([(cx - 7, cy - 6), (cx + 7, cy - 8), (cx + 3, cy + 8)], k * 500, cx, cy), (215, 30, 40))

    # ---- çizim sırası
    if t < 27:
        owl(ctx, ox, oy, 0.75, ohead, oeye, obrow, wl, wr, blink=oblink)
        bird(ctx, bx, by, ctx_s, bface, bhead, beye, bwing, bang, bshard, beak_open=bbeak)
    else:   # son: baykuş önde, kanadı kuşu sarar
        bird(ctx, bx, by, ctx_s, bface, bhead, beye, bwing, bang, bshard, beak_open=bbeak)
        owl(ctx, ox, oy, 0.75, ohead, oeye, obrow, wl, 0, blink=oblink)

    # ---- yazılar
    if t < 5:
        text(ctx, 'Bu vadide her şey tahtadan…', 150, 50, clamp(t * 2) * (1 - seg(t, 2.6, 2.9)))
        text(ctx, '…biri hariç.', 150, 58, seg(t, 2.8, 3.2) * (1 - seg(t, 4.6, 5.0)), col=(255, 214, 200))
    if t > 31.0:
        text(ctx, 'Her parlayan', 170, 54, seg(t, 31.0, 31.5))
        text(ctx, 'senin değildir.', 235, 54, seg(t, 31.4, 31.9))
        text(ctx, 'TAHTA VADİ', 1120, 40, seg(t, 32.0, 32.5), col=(232, 196, 140))

    # ---- ışık: değişken kare hızlı ışık titremesi + gün batımı + vinyet
    arr = np.asarray(img, np.float32)
    flick = 1 + random.Random(seed * 13 + 1).uniform(-0.005, 0.005)
    tint = np.array([1 + 0.10 * warm, 1 - 0.02 * warm, 1 - 0.14 * warm], np.float32)
    arr = arr * flick * tint * VIG[..., None]
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))

def main():
    global VIG
    out = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else os.path.join(BASE, 'tahta_vadi.mp4')
    preview = '--onizleme' in sys.argv
    build_textures()
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    VIG = np.clip(1.08 - 0.42 * (((xx - W / 2) / W) ** 2 + ((yy - H / 2) / H) ** 2) * 2.2, 0.6, 1.08)
    if preview:
        for ts in [1.5, 3.5, 7.5, 9.5, 12, 15, 17.5, 19.55, 21, 23.5, 25, 28, 30.1, 32.5]:
            frame(ts, int(ts * 7) % VAR, int(ts * 100)).save(os.path.join(BASE, f'onizleme_{ts:05.2f}.png'))
        return
    silent = out + '.sessiz.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', silent], stdin=subprocess.PIPE)
    n = int(DUR * FPS); last_key = None; buf = None; f = 0; held = 0
    while f < n:
        t = f / FPS; h = hold_for(t)
        img = frame(t, (held // 2) % VAR, held // 2)
        b = img.tobytes()
        for _ in range(h):
            if f >= n: break
            p.stdin.write(b); f += 1
        held += 1
        if held % 40 == 0: print(f'{f}/{n}', flush=True)
    p.stdin.close(); p.wait()
    import ses
    wav = out + '.wav'; ses.build(wav, DUR)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', silent, '-i', wav, '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', out], check=True)
    os.remove(silent); os.remove(wav)
    print('bitti', out)

if __name__ == '__main__':
    main()
