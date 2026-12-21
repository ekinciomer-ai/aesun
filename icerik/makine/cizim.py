"""Hibrit çizim katmanı: 3D render karesini 13 farklı kodla-çizim stiline çevirir + yumurta adam + Fourier çemberleri. Tamamen kod."""
import numpy as np, cv2, math
W, H = 1080, 1920; R = np.random.default_rng(7)
def dok(olc, g=1., tohum=1):
    r = np.random.default_rng(tohum); o = np.zeros((H, W), np.float32); a = 1.
    for k in range(4):
        s = max(1, olc >> k); o += a * cv2.resize(r.random((H // s + 2, W // s + 2), np.float32), (W, H), interpolation=cv2.INTER_CUBIC); a *= .55
    o -= o.mean(); return o / np.abs(o).max() * g
KAGIT = [dok(6, 1, 11 + k) for k in range(3)]; LEKE = dok(260, 1, 5); INCE = [np.random.default_rng(50 + k).normal(0, 1, (H, W)).astype(np.float32) for k in range(3)]
Y, X = np.mgrid[0:H, 0:W].astype(np.float32)
def gri(im): return cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
def cizgi(im, kal=2., esik=.018, guc=26):
    """temiz kontur: 0..1 (1 = çizgi). Renk farkını da görür."""
    k = cv2.resize(im, (W // 2, H // 2), interpolation=cv2.INTER_AREA); L = cv2.cvtColor(k, cv2.COLOR_BGR2LAB).astype(np.float32) / 255; L[..., 1:] *= 1.3; L[..., 0] = np.sqrt(L[..., 0])
    a = cv2.GaussianBlur(L, (0, 0), kal * .55); gx = cv2.Sobel(a, cv2.CV_32F, 1, 0) / 8; gy = cv2.Sobel(a, cv2.CV_32F, 0, 1) / 8; m = np.sqrt((gx ** 2 + gy ** 2).sum(2))
    e = np.clip((m - esik) * guc, 0, 1); return cv2.resize(e, (W, H), interpolation=cv2.INTER_CUBIC).clip(0, 1)
def duz(im, n=2):
    k = cv2.resize(im, (W // 3, H // 3), interpolation=cv2.INTER_AREA)
    for _ in range(n): k = cv2.bilateralFilter(k, 9, 38, 7)
    return cv2.resize(k, (W, H), interpolation=cv2.INTER_CUBIC)
def cik(o): return np.clip(o * 255, 0, 255).astype(np.uint8)
def bgr(h): h = h.lstrip('#'); return np.array([int(h[i:i + 2], 16) for i in (4, 2, 0)], np.float32) / 255
def acik(im, us=.42): f = im.astype(np.float32) / 255; return np.power(f, us)
IZG = np.zeros((H, W), np.float32); IZG[:, ::54] = .10; IZG[::54] = .10; IZG[:, ::270] = .22; IZG[::270] = .22
def mavikopya(im, n):
    e = cizgi(im, 1.5, .010, 42); g = gri(im); z = (bgr('#18336B') * (1 - Y[..., None] / H) + bgr('#2A58A6') * (Y[..., None] / H)); z = z + (KAGIT[0] * .03)[..., None] + IZG[..., None]
    tar = ((X + Y) % 14 < 2).astype(np.float32) * np.clip(g - .33, 0, .4) * .9; m = np.clip(e * .95 + tar, 0, 1)[..., None]
    return cik(z * (1 - m) + np.array([1., .97, .92]) * m)
def suluboya(im, n):
    c = acik(duz(im, 3), .46); g = c.mean(2, keepdims=True); c = np.clip(g + (c - g) * 1.55, 0, 1); c = 1 - (1 - c) * (.86 + .30 * LEKE[..., None] + .10 * KAGIT[1][..., None])
    e = cv2.GaussianBlur(cizgi(im, 2.6, .012, 26), (0, 0), 1.6)[..., None]; c = c * (1 - .42 * e); d = np.minimum.reduce([X, W - X, Y, H - Y]) / 90 + LEKE * 1.6 - .25; m = np.clip(d, 0, 1)[..., None]
    p = bgr('#f6efe0') * (1 + KAGIT[n % 3][..., None] * .05); return cik(p * (1 - m) + p * c * 1.04 * m)
TUG = np.ones((H, W), np.float32) * .055; _r = (Y // 60).astype(int); TUG[(Y % 60 < 4) | (((X + (_r % 2) * 70) % 140) < 4)] = .02; TUG *= 1 + .5 * KAGIT[2]
def neon(im, n):
    e = cizgi(im, 1.6, .016, 34); k = cv2.GaussianBlur(cv2.dilate(im, np.ones((9, 9), np.uint8)), (0, 0), 7); h = cv2.cvtColor(k, cv2.COLOR_BGR2HSV); h[..., 1] = np.clip(h[..., 1].astype(int) * 2 + 70, 0, 255); h[..., 2] = 255
    c = cv2.cvtColor(h, cv2.COLOR_HSV2BGR).astype(np.float32) / 255; t = c * e[..., None]; q = cv2.resize(t, (W // 4, H // 4), interpolation=cv2.INTER_AREA); b = cv2.GaussianBlur(q, (0, 0), 3) * 1.1 + cv2.GaussianBlur(q, (0, 0), 14) * 1.5
    b = cv2.resize(b, (W, H)); ic = im.astype(np.float32) / 255; pr = np.clip(ic.min(2) * 2.4 - 1.3, 0, 1)[..., None]   # akış noktaları
    return cik(TUG[..., None] * (1 + 9 * b) + b * .8 + t + (e ** 3)[..., None] * .55 + pr * np.array([.7, .95, 1.]))
def hologram(im, n):
    e = cizgi(im, 1.5, .010, 40); f = im.astype(np.float32) / 255; hot = np.clip((f[..., 2] - f[..., 1] * 1.9 - .15) * 3, 0, 1); g = gri(im); s = .78 + .22 * ((Y + n * 3) % 6 < 3); b = cv2.GaussianBlur(cv2.resize(e, (W // 4, H // 4)), (0, 0), 5); b = cv2.resize(b, (W, H))
    c = np.zeros((H, W, 3), np.float32) + np.array([.09, .045, .015]); v = (e * .95 + b * .55 + g * .20) * s; c += v[..., None] * np.array([1., .86, .22]); c += IZG[..., None] * np.array([.5, .4, .1])
    return cik(c * (1 - hot[..., None]) + hot[..., None] * np.array([.10, .22, 1.]) * (.75 + .35 * np.sin(Y / 16 - n * .9))[..., None])
B4 = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]], np.float32) / 16 - .47
def piksel(im, n, b=6):
    k = cv2.resize(im, (W // b, H // b), interpolation=cv2.INTER_AREA).astype(np.float32) / 255; k = np.power(k, .62); g = k.mean(2, keepdims=True); k = np.clip(g + (k - g) * 1.5, 0, 1); h, w = k.shape[:2]
    d = np.tile(B4, (h // 4 + 1, w // 4 + 1))[:h, :w, None]; L = 5; k = np.round(np.clip(k + d / L, 0, 1) * L) / L; e = cv2.resize(cizgi(im, 2, .02, 26), (w, h), interpolation=cv2.INTER_AREA); k[e > .42] *= .25
    return cv2.resize(cik(k), (W, H), interpolation=cv2.INTER_NEAREST)
def tahta(im, n):
    e = cizgi(im, 1.7, .012, 34); t = np.clip(.62 + INCE[n % 3] * .33, 0, 1); z = bgr('#22352f') * (1 + LEKE * .35 + KAGIT[0] * .12)[..., None]; k = cv2.GaussianBlur(im, (0, 0), 6).astype(np.float32) / 255; h = k / (k.max(2, keepdims=True) + .02); re = np.clip(h * .55 + .5, 0, 1)
    ta = ((X - Y * .6) % 22 < 5) * np.clip(gri(im) - .28, 0, .5) * .55; m = np.clip(e * t + ta * t, 0, 1)[..., None]; return cik(z * (1 - m) + re * m)
def nokta(d, per, aci):   # yarım ton
    a = math.radians(aci); u = (X * math.cos(a) + Y * math.sin(a)) / per * 2 * math.pi; v = (-X * math.sin(a) + Y * math.cos(a)) / per * 2 * math.pi; s = (np.cos(u) + np.cos(v)) / 4 + .5
    return np.clip((d - (1 - s)) * per * .55 + .5, 0, 1)
def riso(im, n):
    f = acik(cv2.GaussianBlur(im, (0, 0), 1.5), .55); g = f.mean(2); sar = np.clip((f[..., 2] - f[..., 0]) * 1.9, 0, 1); mav = nokta(np.clip(1.02 - g * 1.15, 0, 1), 13, 25) * (.92 - .18 * (INCE[0] > 1.3)); e = cizgi(im, 2, .014, 30)
    kr = nokta(np.clip(sar + .06, 0, 1), 15, 70); kr = np.roll(kr, (5, -6), (0, 1)); p = bgr('#f4ecd8') * (1 + KAGIT[0] * .05)[..., None]
    o = p * (1 - (np.maximum(mav * .9, e)[..., None]) * (1 - bgr('#1f4fa3'))); return cik(o * (1 - kr[..., None] * .92 * (1 - bgr('#ff5a3c'))))
def basamak(im, L, us, doy, yum=5):
    f = acik(duz(im, 3), us); g = cv2.GaussianBlur(f.mean(2), (0, 0), yum); u = f / (f.mean(2, keepdims=True) + .02); u = 1 + (cv2.GaussianBlur(u, (0, 0), 2.) - 1) * doy
    s = np.floor(np.clip((g - .12) / .88, 0, .999) * L); return s, np.clip(((s + .9) / L)[..., None] * u, 0, 1)
def kagit(im, n):
    s, c = basamak(im, 5, .52, 1.35); s = cv2.medianBlur(s.astype(np.uint8), 13).astype(np.float32); e = cizgi(im, 2.2, .014, 34); b = cv2.GaussianBlur(e, (0, 0), 6); gol = np.clip(np.roll(b, (12, 9), (0, 1)) * 1.1 - e * .5, 0, 1) * .55; isk = np.clip(e - np.roll(e, (3, 3), (0, 1)), 0, 1) * .5
    return cik(c * (1.08 - gol + KAGIT[1] * .10)[..., None] + isk[..., None] * .35)
def roman(im, n, renk='#ffd23c'):
    s, f = basamak(im, 4, .5, 1.7); g = acik(im, .5).mean(2, keepdims=True); e = cizgi(im, 2.6, .012, 40); d = nokta(np.clip(.95 - g[..., 0] * 1.1, 0, 1), 17, 45)[..., None]
    o = f * (1 - d * .55); ay = np.arctan2(Y - 900, X - 540); r = np.hypot(X - 540, Y - 900); hz = (np.sin(ay * 46 + np.sin(ay * 13) * 3) > .72) & (r > 560 + 60 * np.sin(ay * 31)); o[hz] = o[hz] * .15 + .85
    return cik(o * (1 - np.clip(e * 1.2, 0, 1))[..., None])
def ukiyoe(im, n):
    s, f = basamak(im, 5, .46, .95, 9); f = f * bgr('#f6e9cc') * 1.12; f = np.roll(f, (3, 2), (0, 1)); ag = .5 + .5 * np.sin(X / 9 + LEKE * 26 + Y / 300); f *= (1 - .06 * ag)[..., None]
    b = np.clip(1 - Y / 520, 0, 1)[..., None] * .7; f = f * (1 - b) + bgr('#1f3f73') * b; e = np.clip(cizgi(im, 2.4, .012, 38) * 1.2, 0, 1)[..., None]; return cik(f * (1 - e) + bgr('#1b1b22') * e)
_p = np.random.default_rng(9).random((900, 2)) * [W, H]; _g = cv2.resize; _s = np.full((H // 4, W // 4), -1, np.int32); _d = np.full((H // 4, W // 4), 1e9, np.float32); _y, _x = np.mgrid[0:H // 4, 0:W // 4].astype(np.float32) * 4
for _k, (_a, _b) in enumerate(_p): _q = (_x - _a) ** 2 + (_y - _b) ** 2; _m = _q < _d; _d[_m] = _q[_m]; _s[_m] = _k
VS = cv2.resize(_s.astype(np.float32), (W, H), interpolation=cv2.INTER_NEAREST).astype(np.int32); VK = (cv2.morphologyEx(VS.astype(np.float32), cv2.MORPH_GRADIENT, np.ones((7, 7))) > 0)
def vitray(im, n):
    f = acik(im, .5); s = VS.ravel(); c = np.stack([np.bincount(s, f[..., j].ravel(), 900) for j in range(3)], 1) / np.maximum(1, np.bincount(s, minlength=900))[:, None]; g = c.mean(1, keepdims=True); c = np.clip(g + (c - g) * 2.4, 0, 1) ** 1.25 * 1.15
    o = c[VS] * (1 + LEKE * .5 + KAGIT[2] * .1)[..., None]; o[VK] = .04; e = cizgi(im, 3, .02, 30)[..., None]; return cik(o * (1 - e * .9))
def sessizfilm(im, n):
    g = np.power(gri(im), .62); r = np.random.default_rng(n); g = np.roll(g, int(r.integers(-3, 4)), 0); g = np.clip((g - .08) * 1.25, 0, 1) + INCE[n % 3] * .07; v = 1 - np.clip((np.hypot((X - 540) / 700, (Y - 960) / 1150) - .45) * 1.1, 0, .9)
    for _ in range(2): x = int(r.integers(0, W)); g[:, x:x + 2] += .35
    return cik((g * v * (.93 + .1 * r.random()))[..., None] * np.array([.70, .88, 1.]))
STIL = dict(mavikopya=mavikopya, suluboya=suluboya, neon=neon, hologram=hologram, piksel=piksel, tahta=tahta, riso=riso, kagit=kagit, roman=roman, ukiyoe=ukiyoe, vitray=vitray, sessizfilm=sessizfilm)
# ---- geçişler: q 0→1 A'dan B'ye ----
def gecis(A, B, q, tur, mer=(540, 960)):
    if q <= 0: return A
    if q >= 1: return B
    q = q * q * (3 - 2 * q)
    if tur == 'yan': d = (X + LEKE * 60) - q * (W + 160) + 80
    elif tur == 'capraz': d = (X * .7 + Y * .55 + LEKE * 90) - q * 2000 + 90
    elif tur == 'daire': d = np.hypot(X - mer[0], Y - mer[1]) + LEKE * 50 - q * 2050
    elif tur == 'piksel':
        b = np.floor(X / 90) * 1. + np.floor(Y / 90) * 13.; r = np.modf(np.abs(np.sin(b * 12.9898) * 43758.5453))[0]; d = (r - q) * 400
    else: d = (Y + LEKE * 40) - q * (H + 120) + 60
    m = np.clip(.5 - d / 4, 0, 1)[..., None].astype(np.float32); o = A * (1 - m) + B * m
    if tur != 'piksel': k = np.exp(-(d / 12) ** 2)[..., None] * .9; o = o * (1 - k) + np.array([215, 238, 255]) * k
    return o.clip(0, 255).astype(np.uint8)
# ---- Fourier: soru işaretini dönen çemberler çizer ----
def _soru():
    a = np.linspace(math.pi * 1.02, 2 * math.pi + math.pi * .42, 220); y1 = np.stack([150 * np.cos(a), -150 + 150 * np.sin(a)], 1); s = y1[-1]; t = np.linspace(0, 1, 90)[:, None]; p1, p2 = np.array([10, 60]), np.array([0, 150])
    yol = np.concatenate([y1, s * (1 - t) ** 2 + 2 * t * (1 - t) * p1 + t ** 2 * p2]); u = np.r_[0, np.cumsum(np.hypot(*np.diff(yol, axis=0).T))]; v = np.linspace(0, u[-1], 256); z = np.interp(v, u, yol[:, 0]) + 1j * np.interp(v, u, yol[:, 1]); z = np.r_[z, z[::-1]]
    c = np.fft.fft(z) / len(z); f = np.fft.fftfreq(len(z), 1 / len(z)); i = np.argsort(-np.abs(c))[:44]; return c[i], f[i]
FC, FF = _soru()
def fourier(c, q, mx, my, o=1.):
    """q 0..1: çizim ilerlemesi (cairo bağlamına)"""
    ts = np.linspace(0, .5 * q, max(2, int(260 * q))); z = (FC[None] * np.exp(2j * np.pi * FF[None] * ts[:, None])).sum(1); p = 0j; t = .5 * q; al = 1 - max(0, (q - .9) / .1)
    c.set_line_width(2.5)
    for a, f in zip(FC, FF):
        y = p + a * np.exp(2j * np.pi * f * t)
        if abs(a) > 1.2 and al > 0:
            if f != 0: c.new_sub_path(); c.set_source_rgba(.65, .8, 1, .38 * al); c.arc(mx + o * p.real, my + o * p.imag, abs(a) * o, 0, 7); c.stroke()
            c.set_source_rgba(1, 1, 1, .75 * al); c.move_to(mx + o * p.real, my + o * p.imag); c.line_to(mx + o * y.real, my + o * y.imag); c.stroke()
        p = y
    for w, r in ((74 * o, (1, .55, .05, .20)), (50 * o, (1, .70, .10, 1))):
        c.set_line_width(w); c.set_line_cap(1); c.set_line_join(1); c.set_source_rgba(*r); c.move_to(mx + o * z[0].real, my + o * z[0].imag); [c.line_to(mx + o * k.real, my + o * k.imag) for k in z[1:]]; c.stroke()
    if q >= 1: c.set_source_rgba(1, .70, .10, 1); c.arc(mx, my + 238 * o, 32 * o, 0, 7); c.fill()
# ---- yumurta adam: kolu iki eliyle iter ----
def yumurta(c, ex, ey, x, y, b, t, tebesir=False, zor=0.):
    """(ex,ey): kolun ucu, (x,y): ayak ortası, b: boy (px)"""
    s = b / 420; mur = (.95, .95, .9) if tebesir else (.07, .08, .11)
    def kont(dol, w=7):
        if not tebesir: c.set_source_rgba(*dol, 1); c.fill_preserve()
        c.set_source_rgba(*mur, 1); c.set_line_width(w * s if not tebesir else 6 * s); c.set_line_join(1); c.set_line_cap(1); c.stroke()
    cok = max(0., min(1., (ey - (y - 260 * s)) / (170 * s))); yon = 1 if ex >= x else -1; kal = y - (112 - 34 * cok) * s; eg = (10 + 34 * cok) * s * yon; om = (x + eg, kal - (120 - 14 * cok) * s)
    def uzuv(a, b_, kiv, w, dol):   # iki parçalı uzuv
        m = ((a[0] + b_[0]) / 2 + kiv * s, (a[1] + b_[1]) / 2 + abs(kiv) * .25 * s)
        for ww, cc in (((w + 9) * s, mur), (w * s, dol)) if not tebesir else ((6 * s, mur),):
            c.set_line_width(ww); c.set_line_cap(1); c.set_line_join(1); c.set_source_rgba(*cc, 1); c.move_to(*a); c.curve_to(*m, *m, *b_); c.stroke()
    LAC, TUR = (.14, .24, .42), (.96, .50, .10)
    for k in (-1, 1):
        uzuv((x + k * 17 * s, kal), (x + k * 34 * s, y - 10 * s), yon * (8 + 46 * cok), 25, LAC); c.save(); c.translate(x + k * 34 * s + yon * 12 * s, y - 8 * s); c.scale(30 * s, 14 * s); c.arc(0, 0, 1, 0, 7); c.restore(); kont((.10, .10, .13), 6)
    uzuv((om[0] - 18 * s * yon, om[1] + 16 * s), (ex - 26 * s * yon, ey - 4 * s), 20 * yon, 19, TUR)
    c.new_path(); c.move_to(x - 42 * s, kal + 10 * s); c.curve_to(x - 52 * s, kal - 60 * s, om[0] - 52 * s, om[1] + 20 * s, om[0] - 34 * s, om[1] - 4 * s); c.line_to(om[0] + 34 * s, om[1] - 4 * s); c.curve_to(om[0] + 52 * s, om[1] + 20 * s, x + 52 * s, kal - 60 * s, x + 42 * s, kal + 10 * s); c.close_path(); kont(TUR)
    c.set_source_rgba(*((1, .86, .2) if not tebesir else mur), 1); c.set_line_width(9 * s); c.move_to(om[0] - 20 * s, om[1] + 4 * s); c.line_to(x - 24 * s, kal); c.move_to(om[0] + 20 * s, om[1] + 4 * s); c.line_to(x + 24 * s, kal); c.stroke()
    bx, by = om[0] + 7 * s * yon, om[1] - 68 * s + 2.5 * s * math.sin(t * 5); c.save(); c.translate(bx, by); c.rotate(.05 * yon + .10 * cok * yon); c.save(); c.scale(56 * s, 72 * s); c.arc(0, 0, 1, 0, 7); c.restore(); kont((.985, .975, .95))
    goz = .12 if (t % 2.7) < .12 else 1
    for k in (-1, 1): c.save(); c.translate((14 * yon + k * 19) * s, -4 * s); c.scale(7.5 * s, 11 * s * goz * (1 - .35 * cok)); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgba(*mur, 1); c.fill()
    c.set_line_width(6 * s); c.set_source_rgba(*mur, 1)
    for k in (-1, 1): c.move_to((14 * yon + k * 30) * s, (-28 + 7 * cok) * s); c.line_to((14 * yon + k * 9) * s, (-24 + 13 * cok) * s); c.stroke()
    c.move_to((2 * yon) * s, 28 * s); c.curve_to(10 * yon * s, (36 - 16 * cok) * s, 22 * yon * s, (36 - 16 * cok) * s, 30 * yon * s, 28 * s); c.stroke()
    c.new_path(); c.arc(0, -30 * s, 58 * s, math.pi, 2 * math.pi); c.close_path(); kont((1, .80, .10)); c.rectangle(-68 * s if yon < 0 else -52 * s, -36 * s, 120 * s, 12 * s); kont((1, .80, .10), 6); c.restore()
    if cok > .45 and not tebesir:
        for k in range(3): c.set_source_rgba(.45, .78, 1, .9); c.save(); c.translate(bx - yon * (66 + 10 * k) * s, by - (46 - 26 * k) * s - 10 * s * math.sin(t * 9 + k)); c.scale(5 * s, 8 * s); c.arc(0, 0, 1, 0, 7); c.restore(); c.fill()
    uzuv((om[0] + 14 * s * yon, om[1] + 18 * s), (ex, ey), 26 * yon, 20, TUR)
    for q in (-26 * yon, 0): c.new_path(); c.arc(ex + q * s, ey - 2 * s, 15 * s, 0, 7); kont((.985, .975, .95), 6)
