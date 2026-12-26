"""Yeniden kullanılan parçalar: köy avlusu, Kemal (yüz ifadeleri), kol yakın planı, deri kesiti, hücreler."""
from motor import *
rng = np.random.default_rng(7)


@functools.lru_cache(4)
def avlu():
    a = np.zeros((H, W, 3), np.uint8)
    a[:] = boya(.95 - YY / 260 * .5, ramp("#4aa3d8", 6, .45))
    for cx, cy, r in ((60, 60, 20), (84, 52, 26), (112, 62, 18), (290, 96, 16), (312, 90, 22)):
        m = (XX - cx) ** 2 + ((YY - cy) * 1.25) ** 2 < r * r; a[m] = boya(.75 + (cy - YY) / 60, ramp("#dfeaf5", 5, .25))[m]
    # duvar (badana) + taş kaide
    n = gf(np.random.default_rng(1).normal(size=(H, W)), 5); n /= n.std()
    m = YY > 150; I = .62 + n * .05 - (XX - 100) / 1400; a[m] = boya(I, ramp("#e6d6b8", 6, .4))[m]
    # kiremit saçak
    for r in range(3):
        for k in range(-1, 16):
            x = k * 26 + (r % 2) * 13; y = 128 + r * 13
            s = sekil(spl([(2, 2), (24, 2), (25, 14), (13, 20), (1, 14)]), 8, ramp("#c8553a"), w=27, h=22, blur=1); koy(a, s, x, y)
    sh = (YY > 172) & (YY < 196); a[sh] = (a[sh] * .72).astype(np.uint8)
    # taş kaide
    r2 = np.random.default_rng(4)
    for r in range(7):
        x = -20 + (r % 2) * 14
        while x < W:
            w = int(r2.integers(34, 62)); y = 430 + r * 30
            c = mix(C("#9c9488"), C("#b8a184"), r2.random()); s = sekil(spl([(4, 3), (w - 5, 2), (w - 2, 14), (w - 4, 27), (5, 28), (1, 15)], 6), 7, ramp(c), w=w + 1, h=31, blur=1.2); koy(a, s, x, y); x += w - 1
    # mavi ahşap pencere + sardunya
    def dik(x, y, w, h, c, R=5): koy(a, sekil([(1, 1), (w - 2, 1), (w - 2, h - 2), (1, h - 2)], R, ramp(c), w=w, h=h, blur=1), x, y)
    dik(14, 226, 78, 104, "#2f6fa8"); a[236:320, 24:82] = boya(.35 - (YY[236:320, 24:82] - 236) / 400, ramp("#35506e", 5, .35))
    dik(50, 232, 7, 92, "#3f86c4", 3); dik(20, 274, 66, 7, "#3f86c4", 3); dik(6, 328, 94, 12, "#8d5a34")
    for px in (18, 58):
        dik(px, 306, 30, 24, "#c8653a", 9)
        for q in range(16):
            u, v = r2.uniform(-4, 34), r2.uniform(-16, 4); top(a, px + u, 306 + v, 4, C("#3f8a3a"))
        for q in range(9): top(a, px + r2.uniform(-2, 32), 306 + r2.uniform(-20, -2), 3.5, C("#e0344a"))
    # asma dalı
    im = Image.fromarray(a); d = ImageDraw.Draw(im); pts = spl([(360, 176), (300, 188), (250, 180), (200, 196), (150, 186)], 12, False); d.line(pts, fill=C("#5a3a22"), width=4); a[:] = np.asarray(im)
    for q in range(60):
        i = r2.integers(0, len(pts)); x, y = pts[i]; top(a, x + r2.uniform(-8, 8), y + r2.uniform(-8, 22), r2.uniform(5, 9), mix(C("#3c8a34"), C("#86b840"), r2.random()))
    for gx, gy in ((330, 214), (270, 206), (206, 218)):
        for r in range(5):
            for k in range(5 - r): top(a, gx + (k - (4 - r) / 2) * 6, gy + r * 6, 3.5, C("#6a3f9a"))
    return a


@functools.lru_cache(4)
def karanlik():
    a = avlu().astype(float); g = a.mean(2, keepdims=True); a = (a * .25 + g * .75) * np.array([.17, .2, .36]) + np.array([8, 10, 26]); return a.astype(np.uint8)


KOL = [(262, 318), (284, 306), (312, 326), (326, 372), (328, 430), (322, 480), (326, 560), (330, 660), (272, 660), (274, 560), (270, 480), (264, 420), (258, 360)]
KOLS = [(W - x, y) for x, y in KOL]
GOVDE = [(150, 280), (210, 280), (240, 298), (276, 314), (280, 380), (268, 460), (264, 560), (268, 680), (92, 680), (96, 560), (92, 460), (80, 380), (84, 314), (120, 298)]
ATLET = [(118, 300), (134, 300), (144, 340), (180, 362), (216, 340), (226, 300), (242, 300), (250, 350), (266, 400), (266, 480), (264, 560), (270, 680), (90, 680), (96, 560), (94, 480), (94, 400), (110, 350)]
BAS = [(180, 96), (222, 108), (242, 150), (240, 204), (224, 246), (196, 270), (164, 270), (136, 246), (120, 204), (118, 150), (138, 108)]
SAC = [(112, 176), (106, 130), (120, 92), (150, 74), (190, 66), (226, 78), (250, 106), (254, 146), (247, 180), (240, 170), (236, 146), (214, 130), (186, 138), (160, 126), (140, 140), (124, 150), (120, 172)]


@functools.lru_cache(12)
def beden(rx=None):
    """gövde (kafasız) + kollar. rx: röntgen/hologram rampası"""
    t = ramp(rx) if rx else TEN; a = np.zeros((H, W, 4), np.uint8)
    def ust(s): m = s[..., 3] > 0; a[m] = s[m]
    ust(sekil(spl([(152, 236), (208, 236), (214, 300), (180, 330), (146, 300)]), 22, t))
    ust(sekil(spl(GOVDE), 60, t, [([(180, 330), (180, 420)], 5, 5), (spl([(130, 318), (160, 324), (178, 334)], 6, False), 3, 3), (spl([(230, 318), (200, 324), (182, 334)], 6, False), 3, 3)]))
    if not rx:
        s = sekil(spl(ATLET, 8), 60, ramp("#e9edf6", 6, .42), [(spl([(110, 420), (150, 440), (200, 436)], 8, False), 4, 2), (spl([(250, 500), (210, 520), (170, 516)], 8, False), 4, 2), (spl([(100, 580), (150, 596), (190, 590)], 8, False), 4, 2)]); ust(s)
        kn = binary_dilation(lmask(spl([(134, 302), (144, 342), (180, 364), (216, 342), (226, 302)], 10, False), 2)); a[kn, :3] = C("#c3cbe0")
    for K, y in ((KOLS, 1), (KOL, 0)):
        f = (lambda q: [(W - x, yy) for x, yy in q]) if y else (lambda q: q)
        k = sekil(spl(K), 30, t, [(spl(f([(274, 384), (292, 394), (306, 388)]), 8, False), 7, 2.2), (spl(f([(288, 410), (292, 440), (287, 470)]), 8, False), 7, 2.2), (spl(f([(284, 494), (298, 498), (310, 493)]), 8, False), 5, 1.8)])
        ic = pmask(spl(GOVDE)) & (YY < 352) & (k[..., :3] == INK).all(2) & (k[..., 3] > 0); k[ic, :3] = t[1]; ust(k)
    return a


def goz(d, x, y, tip, bx=0, by=0):
    if tip == "siki":
        s = 1 if x < 180 else -1; d.line([(x - 13 * s, y - 9), (x + 11 * s, y), (x - 13 * s, y + 9)], fill=INK, width=4)
    elif tip == "kapali": d.arc([x - 13, y - 10, x + 13, y + 8], 20, 160, fill=INK, width=4)
    else:
        rx, ry = (14, 17) if tip == "saskin" else (13, 12); d.ellipse([x - rx, y - ry, x + rx, y + ry], fill=(255, 255, 255), outline=INK, width=2)
        r = 4 if tip == "saskin" else 7; d.ellipse([x + bx - r, y + by - r, x + bx + r, y + by + r], fill=C("#4a2a18")); d.ellipse([x + bx - r + 1, y + by - r, x + bx - r + 4, y + by - r + 3], fill=(255, 255, 255))
        if tip == "yari": d.pieslice([x - rx, y - ry, x + rx, y + ry], 175, 365, fill=C("#c47850"), outline=INK, width=2); d.line([x - rx, y, x + rx, y], fill=INK, width=3)


@functools.lru_cache(40)
def kafa(ifade="sakin", rx=None):
    """ifadeler: sakin, saskin, sik (dişini sıkar), bagir, endise, rahat"""
    a = np.zeros((H, W, 4), np.uint8)
    def ust(s): m = s[..., 3] > 0; a[m] = s[m]
    t = ramp(rx) if rx else TEN
    for x in (114, 246): ust(sekil(spl([(x - 9, 176), (x + 9, 176), (x + 11, 196), (x, 216), (x - 11, 196)]), 9, t))
    ust(sekil(spl(BAS), 46, t, [] if rx else [(spl([(176, 176), (170, 206), (180, 214), (192, 206)], 6, False), 4, -5)]))
    if rx: return a
    # sakal gölgesi
    y = YY; al = np.clip((y - 214) / 40, 0, .75) * (a[..., 3] > 0) * (((XX - 180) / 60) ** 2 + ((YY - 200) / 66) ** 2 < 1); b = a[..., :3].copy(); yumusak(b, al * .55, C("#5a3b33")); a[..., :3] = b
    if ifade in ("bagir", "sik"):
        b = a[..., :3].copy(); yumusak(b, (a[..., 3] > 0) * np.clip(.55 - np.hypot(XX - 180, (YY - 190) * .9) / 190, 0, .4), C("#e03c34")); a[..., :3] = b
    ust(sekil(spl(SAC), 26, ramp("#3a2418", 6, .3), [(spl([(150, 80), (140, 104), (132, 140)], 6, False), 3, 4), (spl([(190, 72), (186, 100), (188, 132)], 6, False), 3, 4), (spl([(226, 82), (226, 108), (234, 140)], 6, False), 3, 4)]))
    im = Image.fromarray(a); d = ImageDraw.Draw(im)
    tip = dict(sakin="acik", saskin="saskin", sik="siki", bagir="siki", endise="acik", rahat="kapali", bak="acik", baygin="kapali", uykulu="yari")[ifade]
    for x in (152, 208): goz(d, x, 182, tip, *((4, 5) if ifade in ("endise", "bak") else (0, 0)))
    kas = dict(sakin=(0, 0), saskin=(-9, -3), sik=(5, 9), bagir=(4, 9), endise=(-3, -9), rahat=(-3, -2), bak=(-1, -2), baygin=(0, -3), uykulu=(1, -4))[ifade]
    for s in (-1, 1):
        x0, x1 = 180 + s * 12, 180 + s * 46; d.line([(x0, 160 + kas[1]), ((x0 + x1) / 2, 154 + kas[0]), (x1, 160 + kas[0] - kas[1] * .6)], fill=C("#2a180f"), width=7, joint="curve")
    # ağız
    if ifade == "bagir":
        d.rounded_rectangle([154, 228, 206, 262], 16, fill=C("#5a1020"), outline=INK, width=2); d.rectangle([164, 230, 196, 236], fill=(255, 255, 255)); d.ellipse([166, 248, 194, 262], fill=C("#e0607a"))
    elif ifade == "sik":
        d.rounded_rectangle([152, 230, 208, 250], 8, fill=(255, 255, 255), outline=INK, width=2); d.line([154, 240, 206, 240], fill=INK)
        for x in range(161, 206, 9): d.line([x, 232, x, 248], fill=INK)
    elif ifade == "saskin": d.ellipse([169, 232, 191, 256], fill=C("#5a1020"), outline=INK, width=2)
    elif ifade == "endise": d.line(spl([(160, 246), (170, 240), (180, 246), (190, 240), (200, 246)], 6, False), fill=INK, width=3)
    elif ifade == "baygin": d.ellipse([172, 238, 188, 248], fill=C("#5a1020"), outline=INK, width=2)
    elif ifade == "uykulu": d.line([(166, 242), (194, 242)], fill=INK, width=3)
    elif ifade == "rahat": d.chord([156, 222, 204, 256], 10, 170, fill=(255, 255, 255), outline=INK, width=2)
    else: d.arc([160, 226, 200, 248], 25, 155, fill=INK, width=3)
    # bıyık
    a = np.asarray(im).copy(); s = sekil(spl([(180, 220), (196, 216), (214, 228), (218, 236), (198, 233), (180, 230), (162, 233), (142, 236), (146, 228), (164, 216)]), 8, ramp("#3a2418", 6, .3), blur=1); m = s[..., 3] > 0; a[m] = s[m]
    return a


@functools.lru_cache(2)
def sopa():
    w, h = 420, 26; s = sekil([(2, 13), (4, 7), (10, 3), (120, 3), (408, 6), (415, 9), (417, 13), (415, 17), (408, 20), (120, 23), (10, 23), (4, 19)], 11, ramp("#a8693a"), w=w, h=h, blur=1.2,
        ek=.10 * np.sin(np.mgrid[0:h, 0:w][0] * 1.7 + np.sin(np.mgrid[0:h, 0:w][1] / 19) * 2)); return s


@functools.lru_cache(2)
def kol_yakin():
    """üst kol yakın plan (tam ekran), arkada avlu"""
    bg = np.asarray(Image.fromarray(avlu()).crop((180, 180, 360, 500)).resize((W, H), Image.NEAREST)).copy(); bg = (bg * .8).astype(np.uint8)
    K = [(40, -40), (190, -40), (262, 20), (306, 130), (316, 260), (300, 380), (286, 480), (300, 700), (60, 700), (50, 480), (30, 330), (24, 150)]
    s = sekil(spl(K), 130, TEN, [(spl([(80, 150), (130, 206), (180, 214), (240, 170)], 10, False), 26, 13), (spl([(116, 250), (134, 340), (120, 430)], 10, False), 24, 11), (spl([(236, 230), (250, 320), (236, 420)], 10, False), 22, 9)], blur=5, amb=.26)
    for x, y in ((96, 120), (230, 90), (88, 400), (206, 470), (176, 146)): s[y:y + 3, x:x + 3, :3] = C("#8a4a34")
    koy(bg, s); return bg, s[..., 3] > 0


EK = (math.cos(math.radians(-17)), math.sin(math.radians(-17)))
def iz(a, m, cy, w, gen, kuv, renk, solgun=1., cx=170, l=150):
    """iki çizgili iz: w yarı aralık, gen çizgi kalınlığı"""
    h = a.shape[0]; X, Y = XX[:h] - cx, YY[:h] - cy; u = X * EK[0] + Y * EK[1]; v = -X * EK[1] + Y * EK[0]
    uc = np.clip((l - np.abs(u)) / 26, 0, 1) * m
    if solgun > 0: yumusak(a, np.clip((w + 2 - np.abs(v)) / 5, 0, 1) * uc * .8 * solgun, C("#fbe0c6"))
    yumusak(a, np.exp(-((np.abs(v) - w) / (gen * 2.6)) ** 2) * uc * .55 * kuv, renk); yumusak(a, np.clip(1.25 - np.abs(np.abs(v) - w) / gen, 0, 1) * uc * .95 * kuv, renk)


# ---------------- deri kesiti ----------------
YS = dict(ust=250, epi=257, derm=290, yag=384, kas=436, kem=592)
@functools.lru_cache(4)
def kesit_ham():
    a = np.zeros((H, W, 3), np.uint8); r = np.random.default_rng(3); g = lambda s: gf(r.normal(size=(H, W)), s)
    a[:] = boya(np.clip(.62 + g(6) * 1.4 - (YY - 290) / 500, 0, 1), ramp("#f0a0a2", 6, .35))
    # kolajen lifleri
    im = Image.fromarray(a); d = ImageDraw.Draw(im)
    for i in range(46):
        x, y = r.uniform(-20, W), r.uniform(300, 380); d.line(spl([(x, y), (x + 14, y - 4), (x + 30, y + 3), (x + 44, y - 2)], 5, False), fill=C("#f7bcb6") if i % 2 else C("#dc8290"), width=1)
    # damar ağı: alt atardamar/toplardamar ve kılcal ilmekler
    def boru(p, w, c):
        for k, (dw, q) in enumerate(((w + 2, mix(c, INK, .65)), (w, c), (max(1, w - 3), mix(c, (255, 255, 255), .28)))): d.line([(x - (k == 2), y - (k == 2)) for x, y in p], fill=q, width=int(dw), joint="curve")
    boru([(x, 374 + 2 * math.sin(x / 21)) for x in range(-5, W + 6, 4)], 7, C("#4a7be0")); boru([(x, 360 + 2 * math.sin(x / 17 + 1)) for x in range(-5, W + 6, 4)], 7, C("#e0404a"))
    for i in range(10):
        x = 14 + i * 37; t = 300 + (i % 3) * 4; boru(spl([(x - 8, 358), (x - 7, 326), (x - 5, t + 4), (x, t)], 6, False), 4, C("#e0404a")); boru(spl([(x, t), (x + 5, t + 4), (x + 7, 326), (x + 8, 372)], 6, False), 4, C("#4a7be0"))
    for i in range(10):
        x = 32 + i * 37; boru(spl([(x + 4, 384), (x - 2, 350), (x + 2, 320), (x, 300)], 6, False), 2, C("#f2c84a")); d.ellipse([x - 3, 296, x + 3, 302], fill=C("#ffe9a0"), outline=C("#7a5a1a"))
    a[:] = np.asarray(im)
    for y in range(3):   # üst deri hücreleri
        for k in range(38): top(a, k * 10 - 4 + (y % 2) * 5, 283 - y * 10, 5.5, mix(C("#d8619a"), C("#f2a0b8"), y / 2.2))
    m = (YY >= 250) & (YY < 259); a[m] = boya(.8 - (YY - 250) / 12 + ((XX.astype(int) // 1 % 13) == 0) * -.4, ramp("#eec08a", 6, .4))[m]; a[250:252] = C("#5a2c2a")
    for y in range(5):   # yağ
        for k in range(20): top(a, k * 21 - 8 + (y % 2) * 10 + r.uniform(-2, 2), 432 - y * 11, r.choice([10, 11, 12]), C("#f3c13c"))
    m = YY >= 436; w = 5 * np.sin(XX / 34 + np.sin(YY / 23) * 1.4); I = .5 + .36 * np.sin((YY + w) / 13 * 2 * np.pi) + .08 * np.sin(XX / 3 + YY / 13 * 6.28); a[m] = boya(I, ramp("#d84a4e", 6, .42))[m]; a[434:437] = C("#7a1f30")
    b = sekil(spl([(-60, 660), (-40, 606), (60, 592), (180, 596), (300, 590), (400, 606), (420, 660)]), 26, KEMIK); koy(a, b)
    for i in range(110):
        x, y = r.integers(0, W), r.integers(612, 640); a[y:y + 2, x:x + 3] = C("#b09476")
    return a


def cukur(x, der, xs=180, r=34):
    """sopa çukuru: ortada basık, kenarlarda kabarık (px, aşağı +)"""
    u = np.abs(x - xs) / r; return der * (np.clip(1.15 - u ** 2 * .62, 0, 1) - .42 * np.exp(-((u - 1.75) / .42) ** 2))


class Kesit:
    """der: çukur derinliği px, sis: şişlik px, dalga: hafif yüzey dalgası"""
    def __init__(s, der=0., sis=0., t=0.):
        x = np.arange(W); s.dis = cukur(x, der) - sis * np.exp(-((x - 180) / 105.) ** 2) + 2.2 * np.sin(x / 47 + .7) + .8 * np.sin(x / 19 + t)
    def ile(s, x, y):
        """dinlenme konumu -> ekrandaki y"""
        k = np.clip((470 - y) / (470 - 250.), 0, 1) ** .8; return y + s.dis[int(min(W - 1, max(0, x)))] * k
    def ciz(s, ofs=0, bg=None):
        a = (karanlik() if bg is None else bg).copy(); ham = kesit_ham(); y0 = np.arange(250, H, dtype=float); k = np.clip((470 - y0) / 220., 0, 1) ** .8; ys = np.arange(H)
        for x in range(W):
            f = np.interp(ys, y0 + s.dis[x] * k, y0, left=-1); m = f >= 0; a[ys[m], x] = ham[np.rint(f[m]).astype(int).clip(0, H - 1), x]
        return a if not ofs else np.roll(a, ofs, 0)


def kan_yer(n=130, seed=5):
    """iki kenarda biriken kan hücrelerinin dinlenme konumları (x,y,taraf,başlangıç x)"""
    r = np.random.default_rng(seed); o = []
    for i in range(n):
        s = -1 if i % 2 else 1; g = abs(r.normal()) ; o.append((180 + s * (58 + r.normal() * 11), 296 + abs(r.uniform(0, 1)) * 70, s, 180 + r.uniform(-44, 44), r.uniform(0, 1), r.choice([4.5, 5, 5.5])))
    return sorted(o, key=lambda q: q[1])


@functools.lru_cache(60)
def supurucu(kare=0, agiz=0, renk="#8a7ae6"):
    """temizlikçi hücre (makrofaj): baretli, ağzı açılır"""
    n = 46; p = [(23 + (16 + 2.5 * math.sin(i * 2.1 + kare * 1.6)) * math.cos(i / 10 * 6.283), 27 + (14 + 2.5 * math.cos(i * 1.7 + kare * 1.6)) * math.sin(i / 10 * 6.283)) for i in range(10)]
    s = sekil(spl(p, 6), 14, ramp(renk), w=n, h=n, blur=1.5); im = Image.fromarray(s); d = ImageDraw.Draw(im)
    for x in (17, 29): d.ellipse([x - 4, 19, x + 4, 28], fill=(255, 255, 255), outline=INK); d.ellipse([x - 1, 22, x + 2, 26], fill=INK)
    if agiz: d.ellipse([17, 30, 29, 39], fill=C("#401040"), outline=INK)
    else: d.arc([17, 27, 29, 36], 20, 160, fill=INK, width=2)
    d.chord([10, 5, 36, 26], 180, 360, fill=C("#ffc928"), outline=INK); d.rectangle([7, 14, 39, 17], fill=C("#e0a010"), outline=INK); d.rectangle([21, 6, 25, 13], fill=(255, 240, 170)); return np.asarray(im)


@functools.lru_cache(60)
def alarmci(kare=0):
    """alarm hücresi (mast): tanecikli, tepesinde siren"""
    n = 42; s = sekil(spl([(21 + (15 + (i % 2) * 2) * math.cos(i / 12 * 6.283), 25 + (13 + (i % 2) * 2) * math.sin(i / 12 * 6.283)) for i in range(12)], 5), 13, ramp("#f08a3c"), w=n, h=n, blur=1.2); im = Image.fromarray(s); d = ImageDraw.Draw(im)
    for x, y in ((11, 29), (17, 34), (25, 35), (31, 29), (30, 20), (12, 21)): d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=C("#ffe27a"), outline=C("#9a4a10"))
    for x in (17, 26): d.ellipse([x - 3, 20, x + 3, 28], fill=(255, 255, 255), outline=INK); d.rectangle([x - 1, 23, x + 1, 25], fill=INK)
    d.chord([15, 3, 27, 17], 180, 360, fill=(255, 60, 60) if kare % 2 else C("#9a1830"), outline=INK); d.rectangle([13, 10, 29, 12], fill=INK)
    if kare % 2: d.line([8, 3, 12, 6], fill=(255, 120, 100), width=2); d.line([34, 3, 30, 6], fill=(255, 120, 100), width=2)
    return np.asarray(im)


@functools.lru_cache(2)
def sopa_kesik(r=39):
    """sopanın uçtan görünüşü: yaş halkaları"""
    n = 2 * r + 4; y, x = np.mgrid[0:n, 0:n] - (n - 1) / 2; d = np.hypot(x * 1.02, y) + 1.5 * np.sin(np.arctan2(y, x) * 5); m = np.hypot(x, y) <= r
    I = .72 - (x + y) / r * .12 + .13 * np.sin(d * 1.05); I = np.where(np.hypot(x, y) > r - 5, .3 - (x + y) / r * .1, I)
    o = np.zeros((n, n, 4), np.uint8); o[..., :3] = boya(I, ramp("#c08a50")); o[..., 3] = m * 255; o[m & ~binary_erosion(m, iterations=2), :3] = INK; return o


@functools.lru_cache(8)
def beyin(parla=0):
    s = sekil(spl([(20, 44), (8, 30), (12, 12), (32, 4), (54, 4), (74, 12), (80, 30), (68, 44), (52, 50), (44, 46), (36, 50)]), 18, ramp("#ff9a5a" if parla else "#ef8fb0"), [(spl(p, 6, False), 2.2, 4) for p in ([(44, 5), (45, 24), (44, 44)], [(14, 26), (24, 18), (34, 26), (30, 36)], [(22, 10), (32, 12), (38, 20)], [(74, 26), (64, 18), (54, 26), (58, 36)], [(66, 10), (56, 12), (50, 20)], [(18, 38), (26, 42)], [(70, 38), (62, 42)])], w=88, h=54, blur=1.2)
    return s


@functools.lru_cache(4)
def tren():
    im = Image.new("RGBA", (74, 34), 0); d = ImageDraw.Draw(im); k = C("#23283a")
    d.rectangle([4, 6, 26, 24], fill=C("#c22f34"), outline=INK); d.rectangle([2, 3, 28, 7], fill=k, outline=INK); d.rectangle([9, 10, 20, 17], fill=C("#ffe27a"), outline=INK)
    d.rounded_rectangle([26, 11, 60, 24], 4, fill=k, outline=INK); d.line([28, 13, 58, 13], fill=C("#5a6688")); d.rectangle([48, 3, 54, 11], fill=k, outline=INK); d.rectangle([46, 1, 56, 4], fill=C("#c22f34"), outline=INK); d.rectangle([36, 7, 42, 11], fill=C("#e0a010"), outline=INK); d.polygon([(60, 24), (60, 16), (69, 26), (60, 26)], fill=C("#c22f34"), outline=INK)
    for x in (10, 23, 37, 51): d.ellipse([x - 5, 21, x + 5, 31], fill=C("#d8342f"), outline=INK, width=2); d.point([x, 26], fill=(255, 255, 255))
    return np.asarray(im)
