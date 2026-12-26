"""İnsan Vücudu serisi piksel motoru: 360x640 gerçek piksel dünya, çıktı 1080x1920.
Şekil = kapalı eğri -> mesafe alanı -> yükseklik -> normal -> ışık -> renk rampası (Bayer dithering) + koyu kontur."""
import math, os, colorsys, functools
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import distance_transform_edt as edt, gaussian_filter as gf, binary_erosion, binary_dilation
W, H = 360, 640
D = os.path.dirname(os.path.abspath(__file__))
B4 = (np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) + .5) / 16
L = np.array([-.5, -.62, .6]); L /= np.linalg.norm(L)
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)
INK = (28, 18, 40)


def C(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def ease(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)
def eout(x): x = min(1, max(0, x)); return 1 - (1 - x) ** 3
def lerp(a, b, x): return a + (b - a) * x
def mix(a, b, x): return tuple(int(lerp(p, q, x)) for p, q in zip(a, b))
def pr(t, a, b): return min(1, max(0, (t - a) / (b - a)))


def ramp(base, n=6, spread=.5):
    if isinstance(base, str): base = C(base)
    h, l, s = colorsys.rgb_to_hls(*[v / 255 for v in base]); out = []
    for i in range(n):
        f = i / (n - 1) - .55; tg = .72 if f < 0 else .13
        dh = ((tg - h + .5) % 1) - .5
        c = colorsys.hls_to_rgb((h + dh * abs(f) * .3) % 1, min(.97, max(.05, l + f * spread)), min(1, max(0, s * (1 - abs(f) * .15) + (.06 if f < 0 else 0))))
        out.append(tuple(int(v * 255) for v in c))
    return out


TEN = [C(x) for x in ("#6b3226", "#9c5138", "#c47850", "#dd9a6c", "#eab487", "#f6cfa4")]
KEMIK = [C(x) for x in ("#7a5c4a", "#b09476", "#d8c29a", "#efe0bc", "#fbf3da", "#ffffff")]


def spl(pts, k=10, kapali=True):
    p = np.array(pts, float); n = len(p); o = []
    for i in range(n if kapali else n - 1):
        g = lambda j: p[(j) % n] if kapali else p[min(n - 1, max(0, j))]
        a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2)
        for u in np.arange(k) / k:
            o.append(.5 * ((2 * b) + (-a + c) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (-a + 3 * b - 3 * c + d) * u ** 3))
    if not kapali: o.append(p[-1])
    return [tuple(q) for q in o]


def pmask(pts, w=W, h=H):
    im = Image.new("L", (w * 3, h * 3), 0); ImageDraw.Draw(im).polygon([(x * 3, y * 3) for x, y in pts], fill=255)
    return np.asarray(im.resize((w, h), Image.BOX)) > 127


def lmask(pts, wd=1, w=W, h=H):
    im = Image.new("L", (w, h), 0); ImageDraw.Draw(im).line([tuple(p) for p in pts], fill=255, width=wd); return np.asarray(im) > 0


def th(h, w): return np.tile(B4, (h // 4 + 1, w // 4 + 1))[:h, :w]


def boya(I, rmp):
    h, w = I.shape; v = np.clip(I, 0, .999) * (len(rmp) - 1); lo = np.floor(v).astype(int)
    return np.array(rmp, np.uint8)[np.clip(lo + (th(h, w) < (v - lo)), 0, len(rmp) - 1)]


def isik(hh, amb=.22):
    gy, gx = np.gradient(hh); n = np.sqrt(gx * gx + gy * gy + 1)
    return amb + (1 - amb) * np.clip((-gx * L[0] - gy * L[1] + L[2]) / n, 0, 1)


def sekil(pts, R, rmp, oyuk=(), kon=INK, w=W, h=H, amb=.2, blur=2., ek=None, mask=None):
    """inflate edilmiş gövde. oyuk: (nokta listesi, genişlik, derinlik; eksi derinlik = kabarık). RGBA (h,w,4) döner."""
    m = pmask(pts, w, h) if mask is None else mask
    d = np.minimum(edt(np.pad(m, 40, mode='edge'))[40:-40, 40:-40], R)
    hh = gf(R * np.sqrt(np.clip(1 - (1 - d / R) ** 2, 0, 1)), blur)
    for o, g, dr in oyuk: hh = hh - dr * np.exp(-(edt(~lmask(o, 1, w, h)) / g) ** 2)
    I = isik(hh, amb)
    if ek is not None: I = I + ek
    out = np.zeros((h, w, 4), np.uint8); out[..., :3] = boya(I, rmp); out[..., 3] = m * 255
    if kon is not None:
        e = binary_dilation(m, iterations=1) & ~binary_erosion(m, iterations=1, border_value=1); out[e, :3] = kon; out[e, 3] = 255
    return out


@functools.lru_cache(4000)
def kure(r, renk, kon=True):
    n = int(r * 2 + 3); y, x = np.mgrid[0:n, 0:n] - (n - 1) / 2; d2 = (x * x + y * y) / r / r; m = d2 <= 1
    nz = np.sqrt(np.clip(1 - d2, 0, 1)); I = .2 + .8 * np.clip(x / r * L[0] + y / r * L[1] + nz * L[2], 0, 1)
    rm = ramp(renk); o = np.zeros((n, n, 4), np.uint8); o[..., :3] = boya(I, rm); o[..., 3] = m * 255
    if kon: o[m & ~binary_erosion(m), :3] = mix(rm[0], INK, .4)
    return o


def koy(a, s, x=0, y=0, al=1.):
    """RGBA s'i a (h,w,3) üstüne koyar; al<1 ise dithering ile saydam"""
    x, y = int(round(x)), int(round(y)); h, w = s.shape[:2]; HH, WW = a.shape[:2]
    x0, y0, x1, y1 = max(0, x), max(0, y), min(WW, x + w), min(HH, y + h)
    if x0 >= x1 or y0 >= y1: return
    q = s[y0 - y:y1 - y, x0 - x:x1 - x]; m = q[..., 3] > 127
    if al < 1: m = m & (np.tile(B4, (HH // 4 + 1, WW // 4 + 1))[y0:y1, x0:x1] < al)
    a[y0:y1, x0:x1][m] = q[..., :3][m]


def top(a, x, y, r, renk, al=1.): s = kure(round(r * 2) / 2, tuple(renk)); koy(a, s, x - s.shape[1] / 2, y - s.shape[0] / 2, al)


def katman(a, m, renk, al):
    """m bölgesine renk; al dizi (0..1) dithering"""
    s = m & (th(*m.shape) < al); a[s] = renk


def yumusak(a, al, renk):
    """8 kademeli yarı saydam boya (leke, kızarıklık)"""
    q = np.floor(np.clip(al, 0, 1) * 8 + th(*al.shape)) / 8; a[:] = (a * (1 - q[..., None]) + np.array(renk) * q[..., None]).astype(np.uint8)


def don(s, der): return np.asarray(Image.fromarray(s).rotate(der, Image.NEAREST, expand=True))
def olcek(s, k):
    if isinstance(k, tuple): kx, ky = k
    else: kx = ky = k
    return np.asarray(Image.fromarray(s).resize((max(1, int(s.shape[1] * kx)), max(1, int(s.shape[0] * ky))), Image.NEAREST))


@functools.lru_cache(8)
def fnt(s): return ImageFont.truetype(D + "/font/vt323-400.ttf", s)


def yaz(a, x, y, s, renk=(255, 255, 255), sz=32, orta=False, kon=INK, k=2):
    f = fnt(sz); w = int(f.getlength(s))
    if orta: x -= w // 2
    im = Image.new("L", (w + 12, sz + 12), 0); d = ImageDraw.Draw(im); d.fontmode = "1"; d.text((6, 4), s, 255, f)
    m = np.asarray(im) > 127; o = np.zeros(m.shape + (4,), np.uint8)
    if kon: g = binary_dilation(m, np.ones((3, 3)), iterations=k); o[g] = (*kon, 255)
    o[m] = (*renk, 255); koy(a, o, x - 6, y - 4)


def kutu(a, x, y, w, h, ic=(38, 26, 66), kn=(16, 10, 30), par=(74, 56, 116)):
    d_ = Image.fromarray(a[max(0, y):y + h, max(0, x):x + w]); d = ImageDraw.Draw(d_)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 6, fill=ic, outline=kn, width=2); d.line([6, 2, w - 7, 2], fill=par)
    a[max(0, y):y + h, max(0, x):x + w] = np.asarray(d_)


def etiket(a, s, x, y, hx, hy, p, renk=(255, 255, 255)):
    """daktilo etiket: (x,y) kutu merkezi, (hx,hy) hedef; p 0..1"""
    if p <= 0: return
    w = int(fnt(32).getlength(s)) + 20; h = 32; x0 = int(min(W - w - 6, max(6, x - w / 2))); y0 = int(y - h / 2)
    uz = eout(p * 3); ex, ey = lerp(hx, x if x0 < hx < x0 + w and False else min(x0 + w - 8, max(x0 + 8, hx)), uz), lerp(hy, y, uz)
    im = Image.fromarray(a); d = ImageDraw.Draw(im); d.line([hx, hy, ex, ey], fill=INK, width=4); d.line([hx, hy, ex, ey], fill=(255, 255, 255), width=2)
    d.rectangle([hx - 3, hy - 3, hx + 3, hy + 3], fill=(255, 255, 255), outline=INK); a[:] = np.asarray(im)
    if p > .25: kutu(a, x0, y0, w, h); yaz(a, x0 + 10, y0 - 1, s[:int(len(s) * pr(p, .25, .9) + .5)], renk, kon=None)


def sayac(a, s, t):
    """sol üst süre rozeti (saat kadranı + yazı)"""
    w = int(fnt(32).getlength(s)) + 46; kutu(a, 16, 50, w, 34); im = Image.fromarray(a[50:84, 16:50]); d = ImageDraw.Draw(im)
    d.ellipse([8, 7, 27, 26], fill=(255, 255, 255), outline=INK); g = t * 5; d.line([17, 16, 17 + 7 * math.sin(g), 16 - 7 * math.cos(g)], fill=(220, 40, 60), width=2); a[50:84, 16:50] = np.asarray(im)
    yaz(a, 50, 50, s, (255, 226, 110), kon=None)


def balon(a, x, y, s, renk):
    w = int(fnt(48).getlength(s)) + 24; h = 48; x = int(min(W - w - 4, x)); im = Image.fromarray(a); d = ImageDraw.Draw(im)
    d.polygon([(x + 14, y + h - 4), (x + 38, y + h - 4), (x + 4, y + h + 20)], fill=(255, 255, 255), outline=INK)
    d.rounded_rectangle([x, y, x + w, y + h], 10, fill=(255, 255, 255), outline=INK, width=2); d.rectangle([x + 16, y + h - 5, x + 35, y + h - 2], fill=(255, 255, 255)); a[:] = np.asarray(im)
    yaz(a, x + 12, y - 1, s, renk, 48, kon=None)


def altyazi(a, kel, vur, y=520):
    """kel: ekrandaki kelimeler; vur: vurgulu indis"""
    f = fnt(32); sat, w = [[]], 0
    for i, k in enumerate(kel):
        q = f.getlength(k + " ")
        if w + q > 330: sat.append([]); w = 0
        sat[-1].append((i, k)); w += q
    for r, st in enumerate(sat):
        gw = int(f.getlength(" ".join(k for _, k in st))) + 22; kutu(a, (W - gw) // 2, y + r * 30 - 1, gw, 34, (20, 14, 40), (20, 14, 40), (20, 14, 40))
        x = (W - f.getlength(" ".join(k for _, k in st))) / 2
        for i, k in st: yaz(a, x, y + r * 30, k, (255, 214, 64) if i == vur else (255, 255, 255)); x += f.getlength(k + " ")


def kamera(a, cx, cy, z, dx=0, dy=0):
    """(cx,cy) merkezli z yakınlaştırma -> 1080x1920"""
    w, h = W / z, H / z; x = min(W - w, max(0, cx - w / 2 + dx)); y = min(H - h, max(0, cy - h / 2 + dy))
    ix = (x + (np.arange(1080) + .5) * w / 1080).astype(int).clip(0, W - 1); iy = (y + (np.arange(1920) + .5) * h / 1920).astype(int).clip(0, H - 1)
    return a[iy[:, None], ix[None]]
