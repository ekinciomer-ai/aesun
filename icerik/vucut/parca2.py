"""2. parça kitaplığı: uzuv, pozlu Kemal, el/parmak, kafa kesiti, kemik, kas lifi, sinir, damar içi, kalp, akciğer, bacak."""
from parca import *
FC = functools.lru_cache


def boyar(a, fn):
    """a üstünde PIL ile çizim"""
    im = Image.fromarray(a); fn(ImageDraw.Draw(im)); a[:] = np.asarray(im)
def ust(a, s): m = s[..., 3] > 0; a[m] = s[m] if a.shape[2] == 4 else s[m][:, :3]
def bos(): return np.zeros((H, W, 4), np.uint8)


def hat(pts, rs, k=10):
    """orta çizgi + yarıçaplar -> kapalı kontur (uçları yuvarlak)"""
    c = np.array(spl(pts, k, False)); n = len(c); r = np.interp(np.arange(n), np.linspace(0, n - 1, len(rs)), rs); t = np.gradient(c, axis=0); t /= np.hypot(*t.T)[:, None] + 1e-6; nr = np.stack([-t[:, 1], t[:, 0]], 1)
    A = c + nr * r[:, None]; B = c - nr * r[:, None]; b0 = math.atan2(t[-1][1], t[-1][0]); b1 = math.atan2(-t[0][1], -t[0][0])
    u = [(c[-1][0] + r[-1] * math.cos(b0 + q), c[-1][1] + r[-1] * math.sin(b0 + q)) for q in np.linspace(1.4, -1.4, 9)]; v = [(c[0][0] + r[0] * math.cos(b1 + q), c[0][1] + r[0] * math.sin(b1 + q)) for q in np.linspace(1.4, -1.4, 9)]
    return [tuple(p) for p in A] + u + [tuple(p) for p in B[::-1]] + v
def uzuv(pts, rs, rmp=None, oyuk=(), **kw): return sekil(hat(pts, rs), max(rs), rmp or TEN, oyuk, **kw)
def tup(a, pts, r, renk, kon=True):
    """hızlı boru (PIL): dış koyu, orta renk, parlak çizgi"""
    p = spl(pts, 8, False) if len(pts) > 2 else pts
    def g(d):
        for w, c, o in ((2 * r + 3, mix(renk, INK, .7), 0), (2 * r, mix(renk, INK, .25), 0), (1.4 * r, renk, -.12 * r), (.5 * r, mix(renk, (255, 255, 255), .4), -.4 * r)): d.line([(x + o, y + o) for x, y in p], fill=c, width=max(1, int(w)), joint="curve")
    boyar(a, g)
def okk(d, x, y, an, l=30, c=(255, 226, 80), w=7):
    """dolgu ok: (x,y) merkez, an derece"""
    u = math.radians(an); X = lambda p, q: (x + p * math.cos(u) - q * math.sin(u), y + p * math.sin(u) + q * math.cos(u)); h = l / 2; d.polygon([X(-h, -w / 2), X(h - w * 1.6, -w / 2), X(h - w * 1.6, -w * 1.3), X(h, 0), X(h - w * 1.6, w * 1.3), X(h - w * 1.6, w / 2), X(-h, w / 2)], fill=c, outline=INK)
def yildiz(a, x, y, R, c=(255, 240, 130), n=11, w=4): boyar(a, lambda d: [d.line([x + R * .5 * math.cos(q), y + R * .5 * math.sin(q), x + R * math.cos(q), y + R * math.sin(q)], fill=c, width=w) for q in [i / n * 6.283 + .2 for i in range(n)]])
def yolu(pts, k=14): return spl(pts, k, False)
def yolda_(Y, u): i = min(1, max(0, u)) * (len(Y) - 1); j = int(i); q = Y[min(j + 1, len(Y) - 1)]; return lerp(Y[j][0], q[0], i - j), lerp(Y[j][1], q[1], i - j)
def nabiz(a, Y, u, c, r=7, n=5, ar=.035):
    """yol boyunca ilerleyen kuyruklu sinyal"""
    if 0 < u < 1:
        for j in range(n)[::-1]: q = yolda_(Y, u - j * ar); top(a, *q, max(2, r - j * 1.3), c)
def pencere(h, g, x, y, renk=(255, 255, 255)):
    """HUD içine küçük resim"""
    H_, W_ = g.shape[:2]; h[y - 3:y + H_ + 3, x - 3:x + W_ + 3] = INK; h[y - 1:y + H_ + 1, x - 1:x + W_ + 1] = renk; h[y:y + H_, x:x + W_] = g[..., :3]
def yuzkart(h, ifade, x=12, y=92, z=.56, bg=None):
    b = (avlu() if bg is None else bg).copy(); koy(b, kafa(ifade)); pencere(h, olcek(b[66:276, 90:270], z), x, y)


# ---------- pozlu Kemal ----------
POZ = {"asagi": None, "yukari": ([(292, 340), (322, 410), (318, 470), (300, 400), (292, 330)], [30, 27, 24, 22, 19]),
       "agiz": ([(290, 338), (322, 420), (312, 468), (262, 400), (222, 318)], [30, 27, 25, 21, 18]),
       "ileri": ([(290, 338), (320, 420), (316, 470), (280, 480), (236, 470)], [30, 27, 25, 22, 19]),
       "yana": ([(286, 336), (316, 380), (350, 420), (400, 430)], [30, 27, 24, 20]),
       "alin": ([(290, 338), (330, 400), (336, 440), (300, 330), (246, 206)], [30, 27, 24, 20, 18])}
@FC(24)
def beden_poz(sag="asagi", sol="asagi", ust_renk="#e9edf6", gomlek=False):
    a = bos(); t = TEN; ust(a, sekil(spl([(152, 236), (208, 236), (214, 300), (180, 330), (146, 300)]), 22, t)); ust(a, sekil(spl(GOVDE), 60, t, [(spl([(130, 318), (160, 324), (178, 334)], 6, False), 3, 3), (spl([(230, 318), (200, 324), (182, 334)], 6, False), 3, 3)]))
    s = sekil(spl(ATLET, 8), 60, ramp(ust_renk, 6, .42), [(spl([(110, 420), (150, 440), (200, 436)], 8, False), 4, 2), (spl([(250, 500), (210, 520), (170, 516)], 8, False), 4, 2), (spl([(100, 580), (150, 596), (190, 590)], 8, False), 4, 2)]); ust(a, s)
    kn = binary_dilation(lmask(spl([(134, 302), (144, 342), (180, 364), (216, 342), (226, 302)], 10, False), 2)); a[kn, :3] = mix(C(ust_renk), INK, .2)
    for p, ay in ((sol, 1), (sag, 0)):
        f = (lambda q: [(W - x, y) for x, y in q]) if ay else (lambda q: q)
        if POZ[p] is None: k = sekil(spl(f(KOL)), 30, t, [(spl(f([(274, 384), (292, 394), (306, 388)]), 8, False), 7, 2.2), (spl(f([(288, 410), (292, 440), (287, 470)]), 8, False), 7, 2.2), (spl(f([(284, 494), (298, 498), (310, 493)]), 8, False), 5, 1.8)])
        else: k = uzuv(f(POZ[p][0]), POZ[p][1])
        ic = pmask(spl(GOVDE)) & (YY < 352) & (k[..., :3] == INK).all(2) & (k[..., 3] > 0); k[ic, :3] = t[1]; ust(a, k)
        if POZ[p] is not None and p != "yana": x, y = f([POZ[p][0][-1]])[0]; ust(a, yumruk_el(x, y))
    return a
@FC(3)
def montlu(renk="#8a3a34", atki="#e8c04a"):
    """kalın mont + atkı: ten rengini gölgesini koruyarak kumaşa çevirir"""
    a = beden_poz("asagi", "asagi", renk).copy(); m = (a[..., 3] > 0) & (YY > 286) & ((a[..., :3] != INK).any(2)); g = a[..., :3].astype(float).mean(2); ic = pmask(spl(ATLET, 8)); g = np.where(ic, g * 1.0, g * .62 - 14); a[m, :3] = boya(np.clip((g - 20) / 150, 0, .98), ramp(renk))[m]
    im = Image.fromarray(a); d = ImageDraw.Draw(im); d.line([180, 330, 180, 640], fill=INK, width=5); d.line([180, 330, 180, 640], fill=C("#e8d8a0"), width=2); [d.line([(96, y), (178, y + 8)], fill=mix(C(renk), INK, .5), width=3) for y in range(390, 640, 54)]; [d.line([(182, y + 8), (264, y)], fill=mix(C(renk), INK, .5), width=3) for y in range(390, 640, 54)]; a = np.array(im)
    ust(a, uzuv([(128, 286), (180, 316), (232, 286)], [19, 22, 19], ramp(atki), [([(140 + i * 20, 280), (146 + i * 18, 336)], 3, 3) for i in range(5)])); ust(a, uzuv([(206, 306), (214, 370), (208, 430)], [15, 16, 15], ramp(atki), [([(192, 340 + i * 26), (230, 340 + i * 26)], 3, 3) for i in range(4)])); return a
@FC(24)
def yumruk_el(x, y, r=23):
    p = [(x - r, y - r * .7), (x, y - r), (x + r * .9, y - r * .8), (x + r, y + r * .2), (x + r * .7, y + r * .9), (x - r * .6, y + r * .9), (x - r * 1.05, y + r * .2)]
    return sekil(spl(p), r * .8, TEN, [([(x - r * .9, y - r * .5 + i * r * .42), (x + r * .1, y - r * .55 + i * r * .42)], 2, 3) for i in range(1, 4)])
def adam(a, ifade="sakin", sag="asagi", sol="asagi", dx=0, dy=0, el_ust=False, mont=None, **kw): koy(a, montlu(mont) if mont else beden_poz(sag, sol, **kw), 0, dy * .4); koy(a, kafa(ifade), dx, dy); (el_ust and POZ[sag]) and koy(a, uzuv_ust(sag), 0, dy * .4)
@FC(8)
def uzuv_ust(p):
    b = bos(); P, r = POZ[p]; ust(b, uzuv(P[-3:], r[-3:])); ust(b, yumruk_el(*P[-1])); return b


@FC(4)
def gece():
    a = avlu().astype(float); a = a * np.array([.30, .36, .62]) + np.array([4, 6, 22]); a = a.clip(0, 255).astype(np.uint8)
    boyar(a, lambda d: (d.ellipse([276, 26, 316, 66], fill=C("#fff3c4")), [d.point([(x * 47 + 13) % 360, (x * 31 + 7) % 118], fill=(255, 255, 255)) for x in range(40)])); return a
@FC(4)
def tarla():
    a = np.zeros((H, W, 3), np.uint8); a[:] = boya(.95 - YY / 300 * .5, ramp("#5ab0e0", 6, .45)); r = np.random.default_rng(3)
    for cx, h, c in ((60, 90, "#6a8fb0"), (200, 120, "#5f86a8"), (330, 80, "#6a8fb0")): m = YY > 230 - h * np.exp(-((XX - cx) / 90) ** 2); a[m] = boya(.6 - (YY - 150) / 400, ramp(c))[m]
    n = gf(r.normal(size=(H, W)), 4); n /= n.std(); m = YY > 226; a[m] = boya(np.clip(.55 + n * .08 + .1 * np.sin((XX + YY * .4) / 9), 0, 1), ramp("#d8b04a"))[m]
    m = YY > 420; a[m] = boya(np.clip(.5 + n * .12, 0, 1), ramp("#a8743c"))[m]
    for i in range(150): x, y = r.integers(0, W), r.integers(236, 430); h = r.integers(14, 34); boyar_n(a, x, y, h)
    return a
def boyar_n(a, x, y, h): a[y - h:y, x] = C("#8f6a1c"); top(a, x, y - h, 3.5, C("#f0cf62"))
@FC(4)
def hamam():
    a = np.zeros((H, W, 3), np.uint8); a[:] = boya(.55 + .1 * np.sin(XX / 60) - YY / 1600, ramp("#c9c4bd"))
    for y in range(180, 640, 46):
        for x in range(-30 + (y // 46 % 2) * 34, W, 68): boyar(a, lambda d: (d.rectangle([x, y, x + 66, y + 44], outline=C("#9a948c")), d.line([x + 1, y + 1, x + 65, y + 1], fill=C("#efebe4"))))
    m = (YY < 175) & (((XX - 180) / 210) ** 2 + ((YY - 180) / 170) ** 2 < 1); a[m] = boya(.7 - np.hypot(XX - 140, YY - 40) / 330, ramp("#b9b0a4"))[m]
    for r_ in range(3):
        for k in range(-3, 4): x, y = 180 + k * (30 + r_ * 6), 150 - r_ * 42 + abs(k) * (4 + 3 * r_); (abs(k) <= 3 - r_ * .6) and top(a, x, y, 8 - r_, C("#fff3b8"))
    ust(a, sekil([(-10, 470), (370, 470), (370, 700), (-10, 700)], 14, ramp("#e2ddd4"))); ust(a, sekil(spl([(20, 420), (100, 420), (94, 474), (26, 474)]), 20, ramp("#eae5dc"))); boyar(a, lambda d: d.ellipse([24, 414, 96, 430], fill=C("#7ac0e0"), outline=INK))
    ust(a, sekil([(52, 330), (70, 330), (70, 356), (84, 356), (84, 366), (46, 366), (46, 356), (52, 356)], 6, ramp("#d8a030"))); return a


# ---------- el (avuç, parmaklar yukarı) ----------
@FC(40)
def el_avuc(kiv=0., rx=None, ten=None):
    """kiv 0 açık .. 1 yumruk (parmaklar avuca kapanır)"""
    a = bos(); t = ramp(rx) if rx else TEN; P = [((116, 330), (96, 190), 17), ((156, 316), (150, 150), 19), ((198, 316), (206, 146), 19), ((238, 330), (258, 180), 17)]
    ust(a, uzuv([(182, 700), (180, 560), (178, 480)], [62, 56, 60], t))
    def parmaklar():
        for (x0, y0), (x1, y1), r in P:
            if kiv < .55: q = kiv / .55; xe, ye = lerp(x1, x0, q * .6), lerp(y1, y0 - 34, q); s = uzuv([(x0, y0 + 30), (lerp(x0, xe, .5), lerp(y0, ye, .5)), (xe, ye)], [r + 1, r, r - 2 + 4 * q], t, [([(lerp(x0, xe, g) - r, lerp(y0, ye, g)), (lerp(x0, xe, g) + r, lerp(y0, ye, g))], 2.5, 2.5) for g in (.3, .66)])
            else: q = (kiv - .55) / .45; s = uzuv([(x0, y0 - 30), (x0 + 2, y0 - 10), (x0 + 3, y0 + 26 + 40 * q)], [r + 2, r + 3, r], t)
            ust(a, s)
    if kiv < .55: parmaklar()
    ust(a, sekil(spl([(92, 330), (130, 306), (180, 300), (230, 306), (262, 334), (268, 410), (244, 500), (180, 530), (120, 506), (94, 430)]), 60, t, [] if rx else [(spl([(110, 390), (170, 372), (250, 372)], 8, False), 4, 4), (spl([(108, 410), (170, 420), (224, 470)], 8, False), 4, 4), (spl([(150, 330), (138, 420), (170, 510)], 8, False), 5, 4)]))
    if kiv >= .55: parmaklar()
    q = kiv; ust(a, uzuv([(106, 470), (lerp(56, 92, q), lerp(400, 420, q)), (lerp(34, 168, q), lerp(330, 400, q))], [30, 21, 17], t)); return a


@FC(8)
def parmak(burus=0):
    """dev parmak, yatay: soldan girer, ucu sağda, tırnak üstte"""
    a = bos(); oy = [([(100, 262), (104, 300), (100, 340)], 4, 4), ([(110, 266), (115, 300), (110, 336)], 4, 3)]
    if burus: oy += [(spl([(210 + i * 17, 352 + (i % 2) * 8), (222 + i * 15, 380), (216 + i * 17, 412)], 6, False), 4, 9 * burus) for i in range(6)]
    ust(a, sekil(spl([(-60, 250), (100, 246), (220, 240), (300, 262), (330, 318), (322, 372), (280, 412), (200, 420), (90, 414), (-60, 420)]), 88, TEN, oy))
    ust(a, sekil(spl([(226, 246), (290, 256), (322, 290), (318, 306), (280, 292), (228, 282), (214, 264)]), 14, ramp("#f0b8a8", 6, .35))); return a


# ---------- kafa kesiti (sağa bakar) ----------
KB = [(170, 88), (225, 98), (268, 130), (286, 170), (290, 205), (285, 230), (300, 256), (324, 284), (314, 299), (293, 303), (299, 318), (301, 330), (292, 337), (299, 350), (290, 363), (294, 383), (278, 402), (240, 410), (214, 424), (206, 470), (210, 560), (214, 700), (84, 700), (90, 560), (84, 470), (66, 400), (44, 320), (40, 240), (58, 160), (108, 106)]
KOV = [(165, 108), (222, 118), (258, 148), (270, 190), (262, 222), (230, 236), (190, 246), (158, 262), (116, 276), (80, 254), (63, 210), (72, 160), (110, 122)]
@FC(4)
def kafa_kesit(agiz=0):
    a = (karanlik() * .8).astype(np.uint8); ust(a, sekil(spl(KB), 26, TEN)); ic = binary_erosion(pmask(spl(KB)), iterations=11); a[ic] = boya(.62 + .08 * np.sin(XX / 5 + YY / 7), ramp("#d8706a"))[ic]
    m = pmask(spl(KOV)); g = binary_dilation(m, iterations=10); d = edt(g & ~m); I = .55 + .4 * np.clip(d / 5, 0, 1) - (YY - 100) / 700; a[g & ~m] = boya(I, KEMIK)[g & ~m]; e = g & ~binary_erosion(g, iterations=2); a[e] = C("#7a5c4a"); a[m] = boya(.45 - (YY - 100) / 600, ramp("#3f8ad8"))[m]
    # omurga + omurilik
    for y in range(292, 640, 30): ust(a, sekil(spl([(104, y), (124, y - 2), (126, y + 22), (102, y + 22)]), 9, KEMIK)); ust(a, sekil(spl([(160, y), (188, y - 2), (188, y + 22), (160, y + 22)]), 9, KEMIK))
    tup(a, [(142, 268), (143, 320), (143, 480), (144, 660)], 9, C("#f0d890"))
    # burun boşluğu
    ust(a, sekil(spl([(283, 248), (298, 270), (307, 291), (286, 295), (244, 297), (208, 300), (198, 282), (212, 258), (246, 246)]), 16, ramp("#a8364a")))
    for i in range(3): ust(a, uzuv([(218, 266 + i * 11), (246, 262 + i * 11), (276, 272 + i * 8)], [4, 5, 3], ramp("#f08a90"), blur=1))
    # yutak, soluk borusu, yemek borusu
    tup(a, [(204, 288), (200, 330), (204, 380), (212, 430), (214, 660)], 9, C("#7a2438")); tup(a, [(196, 380), (196, 440), (196, 660)], 4, C("#c85a64"))
    # damak kemiği, ağız, dil, dişler
    ay = 14 * agiz; ust(a, sekil(spl([(288, 308), (284, 338 + ay), (276, 348 + ay), (214, 356), (208, 330), (226, 310)]), 14, ramp("#5a1526"))); ust(a, uzuv([(286, 304), (256, 300), (226, 304), (206, 322)], [5, 5, 5, 3], KEMIK, blur=1))
    ust(a, sekil(spl([(278, 340 + ay), (266, 326 + ay * .8), (238, 322 + ay * .3), (214, 336), (208, 366), (236, 384 + ay * .5), (270, 372 + ay)]), 22, ramp("#ea7a88")))
    for y, h in ((306, 14), (336 + ay, 14)): ust(a, sekil(spl([(281, y), (290, y), (289, y + h), (283, y + h)]), 4, KEMIK, blur=.8))
    ust(a, sekil(spl([(276, 372 + ay), (290, 370 + ay), (288, 392 + ay * .6), (272, 394 + ay * .6)]), 9, KEMIK)); return a
@FC(8)
def beyin_kesit(parla=0):
    m = binary_erosion(pmask(spl(KOV)), iterations=7); b = pmask(spl([(84, 232), (120, 228), (134, 248), (120, 268), (92, 262), (76, 246)])); m = m & ~binary_dilation(b, iterations=2); r = [([(238, 130), (226, 160), (236, 190)],), ([(208, 118), (196, 146), (210, 170), (200, 196)],), ([(176, 112), (164, 140), (178, 162), (166, 190)],), ([(142, 114), (134, 140), (146, 166), (134, 190)],), ([(108, 128), (108, 156), (118, 180), (104, 204)],), ([(80, 160), (90, 184), (78, 208)],), ([(110, 214), (160, 206), (214, 214), (254, 206)],), ([(150, 236), (186, 226), (226, 226)],)]
    a = sekil(None, 24, ramp("#ff9a5a" if parla else "#ef8fb0"), [(spl(q[0], 6, False), 2.6, 5) for q in r], mask=m, blur=1.5); ust(a, sekil(None, 14, ramp("#d8709a"), [([(82, 236 + i * 8), (126, 234 + i * 8)], 1.6, 3) for i in range(4)], mask=b, blur=1)); ust(a, uzuv([(166, 236), (152, 256), (144, 276)], [13, 11, 9], ramp("#f0c890"))); return a


# ---------- uzun kemik kesiti ----------
KY = 330   # kemik ekseni
def kemik_yatay(a, kayma=0., aralik=7., dolgu=0., sert=0., kalin=0., x0=180):
    """yatay kırık kemik. dolgu 0..1 yumuşak köprü, sert 0..1 kalsiyum, kalin 0..1 fazla kemik"""
    u = np.abs(XX - x0)
    if dolgu > 0:
        R = 34 + 26 * kalin * np.exp(-(u / 62) ** 2) + 2 * np.sin(XX / 7); m = (np.abs(YY - KY) < R) & (u < 20 + 66 * max(kalin, dolgu * .4)) & (u < 96 * dolgu); I = .35 + .55 * np.sqrt(np.clip(1 - ((YY - KY + 8) / (R + 1)) ** 2, 0, 1)); a[m] = boya(I, ramp("#7ac8c0"))[m]
        n = np.sin(XX * 1.3) * np.sin(YY * 1.1); k = m & (th(H, W) + n * .15 < sert); a[k] = boya(I, KEMIK)[k]; e = m & ~binary_erosion(m, iterations=2); a[e] = INK
    for s in (-1, 1): koy(a, _kemik_yari(s), s * aralik * .5, kayma * s * .5)
@FC(4)
def _kemik_yari(s):
    x0 = 180; zz = [(x0 + 3 * s, KY - 34), (x0 - 7 * s, KY - 22), (x0 + 6 * s, KY - 11), (x0 - 5 * s, KY + 2), (x0 + 7 * s, KY + 13), (x0 - 4 * s, KY + 24), (x0 + 4 * s, KY + 34)]; e = -60 if s < 0 else 420
    b = sekil([(e, KY - 34)] + zz + [(e, KY + 34)] if s > 0 else [(e, KY - 34)] + zz + [(e, KY + 34)], 30, KEMIK); m = (np.abs(YY - KY) < 19) & (b[..., 3] > 0) & (np.abs(XX - x0) > 9)
    r = np.random.default_rng(2); n = gf(r.normal(size=(H, W)), 1.6); n /= n.std(); b[m, :3] = boya(np.clip(.5 + n * .16 + .2 * np.sin(XX / 6), 0, 1), ramp("#d8545a"))[m]; e2 = m & ~binary_erosion(m); b[e2, :3] = C("#8a5a40"); return b
@FC(2)
def kemik_zemin():
    """kolun içi: üstte deri/kas, ortada kemik yuvası, altta kas"""
    a = np.zeros((H, W, 3), np.uint8); w = 5 * np.sin(XX / 40 + np.sin(YY / 23)); a[:] = boya(np.clip(.42 + .3 * np.sin((YY + w) / 15 * 6.283) + .08 * np.sin(XX / 3), 0, 1), ramp("#b03c44"))
    m = np.abs(YY - KY) < 78 + 4 * np.sin(XX / 30); a[m] = boya(.45 + .06 * np.sin(XX / 9 + YY / 5), ramp("#7a2434"))[m]; e = m & ~binary_erosion(m, iterations=3); a[e] = C("#e88a88")
    for y, c in ((236, "#e0404a"), (424, "#4a7be0")): tup(a, [(-10, y), (90, y + 6), (200, y - 5), (370, y + 3)], 8, C(c))
    return a
@FC(30)
def usta(kare=0, renk="#58b0e8", alet="mala"):
    """usta hücre: baretli, elinde alet"""
    s = np.zeros((56, 64, 4), np.uint8); koy4(s, supurucu(kare % 4, 0, renk), 4, 8); im = Image.fromarray(s); d = ImageDraw.Draw(im); y = 26 + (kare % 2) * 5
    d.line([44, 38, 54, y + 6], fill=INK, width=5); d.line([44, 38, 54, y + 6], fill=C(renk), width=3)
    if alet == "mala": d.polygon([(48, y + 6), (62, y), (62, y + 8)], fill=C("#dfe6ee"), outline=INK)
    else: d.rectangle([50, y - 8, 53, y + 8], fill=C("#a86a30"), outline=INK); d.rectangle([45, y - 12, 60, y - 6], fill=C("#9aa4b4"), outline=INK)
    return np.asarray(im)
def koy4(a, s, x, y): h, w = s.shape[:2]; q = a[y:y + h, x:x + w]; m = s[..., 3] > 0; q[m] = s[m]
def hucre(a, s, x, y, ters=False): koy(a, s[:, ::-1] if ters else s, x - s.shape[1] / 2, y - s.shape[0] / 2)


# ---------- kas lifi ----------
def kas_lif(a, kis=0., t=0., y0=170, y1=470, n=5, tit=0.):
    """kayan iplikler: kis 0 gevşek .. 1 kasılı"""
    a[:] = boya(.35 + .05 * np.sin(YY / 9), ramp("#6a1e2c")); sh = (y1 - y0) / n; L_ = lerp(196, 128, kis)
    def g(d):
        for r in range(n):
            y = y0 + sh * (r + .5); ox = 180 + tit * math.sin(t * 60 + r)
            for k in range(-2, 3):
                z0 = ox + (k - .5) * L_; z1 = z0 + L_; c = (z0 + z1) / 2
                for j in range(4):
                    yy = y + (j - 1.5) * sh * .22; f = 74
                    for x0, x1 in ((z0, z0 + f), (z1 - f, z1)): d.line([x0, yy, x1, yy], fill=INK, width=6); d.line([x0, yy, x1, yy], fill=C("#f2b8c0"), width=4); [d.point([x, yy - 1], fill=(255, 255, 255)) for x in range(int(x0), int(x1), 5)]
                for j in range(3):
                    yy = y + (j - 1) * sh * .22; d.line([c - 42, yy, c + 42, yy], fill=INK, width=9); d.line([c - 42, yy, c + 42, yy], fill=C("#d8303c"), width=6); d.line([c - 40, yy - 1, c + 40, yy - 1], fill=C("#ff7a78"), width=1)
                    for q in range(-36, 40, 12):
                        if abs(q) > 6: w = 3 * math.sin(t * 14 + q) * (kis > .02); s_ = 1 if q > 0 else -1; d.line([c + q, yy, c + q + s_ * 4 + w, yy - 6], fill=C("#ff9a5a"), width=2); d.line([c + q, yy, c + q + s_ * 4 + w, yy + 6], fill=C("#ff9a5a"), width=2)
                d.line([z0, y - sh * .44, z0, y + sh * .44], fill=INK, width=9); d.line([z0, y - sh * .44, z0, y + sh * .44], fill=C("#8a7ae6"), width=5)
            d.line([0, y + sh / 2, W, y + sh / 2], fill=C("#30101c"), width=5)
    boyar(a, g)


# ---------- sinir kablosu ----------
def sinir(a, Y, kilif=True, r=10, renk="#e8c860"):
    """Y yolu boyunca sinir; kilif = boğumlu kaplama"""
    tup(a, Y[::6] + [Y[-1]], r * .45 if kilif else r * .5, C(renk))
    if kilif:
        n = len(Y); k = max(1, n // 26)
        for i in range(0, n - 3, 26): p = Y[i + 3:i + 24]; len(p) > 3 and tup(a, p[::4] + [p[-1]], r, C("#d8dcf0"))


# ---------- damar içi ----------
@FC(14)
def damar_zemin(ac=1.):
    a = np.zeros((H, W, 3), np.uint8); a[:] = boya(.5 + .1 * np.sin(XX / 7 + 2 * np.sin(YY / 11)), ramp("#c8606a")); R = 118 * ac; m = np.abs(YY - 320) < R; q = np.abs(YY - 320) / R; a[m] = boya(.52 - .35 * q ** 2, ramp("#8a1a2c"))[m]
    for s in (-1, 1):
        for i in range(12): ust(a, sekil(spl([(i * 34 - 16, 320 + s * (R + 2)), (i * 34 + 2, 320 + s * (R - 5)), (i * 34 + 18, 320 + s * (R + 2)), (i * 34 + 2, 320 + s * (R + 12))]), 8, ramp("#f0909a"), blur=1)); top(a, i * 34 + 1, 320 + s * (R + 4), 4, C("#8a4a9a"))
        y = 320 + s * (R + 26); boyar(a, lambda d: d.line(spl([(-10, y), (90, y + 4), (190, y - 4), (370, y + 2)], 8, False), fill=C("#8a2c3c"), width=6))
    return a
@FC(40)
def alyuvar(acı=0, r=17):
    n = 2 * r + 4; h = max(.35, abs(math.cos(acı * .4))); y, x = np.mgrid[0:n, 0:n] - (n - 1) / 2; q = np.hypot(x, y / h) / r; m = q <= 1; I = .62 - (x + y / h) / r * .16 - .42 * np.exp(-(q / .45) ** 2) + .1 * (q > .7); o = np.zeros((n, n, 4), np.uint8); o[..., :3] = boya(I, ramp("#e03040")); o[..., 3] = m * 255; o[m & ~binary_erosion(m), :3] = C("#5a0a18"); return o
def akis(a, t, hiz=90, n=16, R=100, seed=2, x1=W, cy=320, r=17):
    g = np.random.default_rng(seed)
    for i in range(n): y = cy + g.uniform(-1, 1) * (R - r); v = hiz * (1.15 - ((y - cy) / R) ** 2 * .6); x = (g.uniform(0, 440) + v * t) % 440 - 40; x < x1 and hucre(a, alyuvar(int(t * 6 + i * 3) % 16, r), x, y)
@FC(20)
def pulcuk(kare=0, yap=0):
    """kan pulcuğu (trombosit)"""
    n = 30; k = 9; p = [(15 + (9 + (4 if yap and i % 2 else 0) + 1.2 * math.sin(i * 2 + kare)) * math.cos(i / k * 6.283), 15 + (8 + (4 if yap and i % 2 else 0)) * math.sin(i / k * 6.283)) for i in range(k)]; s = sekil(spl(p, 5), 8, ramp("#f0c060"), w=n, h=n, blur=1); im = Image.fromarray(s); d = ImageDraw.Draw(im)
    for x in (12, 18): d.rectangle([x - 1, 12, x, 15], fill=INK)
    d.line([12, 19, 18, 19], fill=INK); return np.asarray(im)


# ---------- kalp, akciğer ----------
@FC(12)
def kalp(k=0, renk="#d8303c", z=1.):
    """kabaca anatomik kalp, k 0..3 atım karesi; 200x220"""
    q = 1 - .05 * k; n, m = 200, 220; f = lambda p: [(100 + (x - 100) * q, 120 + (y - 120) * q) for x, y in p]; a = np.zeros((m, n, 4), np.uint8); kw = dict(w=n, h=m)
    def u(s): i = s[..., 3] > 0; a[i] = s[i]
    u(sekil(hat(f([(66, 90), (62, 40), (66, 4)]), [15, 14, 13]), 14, ramp("#4a7be0"), **kw)); u(sekil(hat(f([(112, 96), (104, 40), (130, 14), (164, 24), (172, 60)]), [18, 17, 17, 15, 13]), 17, ramp("#e8545a"), **kw)); u(sekil(hat(f([(120, 90), (92, 54), (60, 58)]), [15, 14, 12]), 14, ramp("#5a86e4"), **kw))
    u(sekil(spl(f([(54, 82), (90, 74), (130, 70), (164, 88), (178, 126), (160, 172), (118, 212), (92, 200), (52, 160), (36, 120)])), 50, ramp(renk), [(spl(f([(120, 78), (110, 130), (120, 200)]), 8, False), 4, 6)], **kw)); im = Image.fromarray(a); d = ImageDraw.Draw(im)
    for c, w in ((C("#7a1020"), 6), (C("#ffb03a"), 3)): [d.line(spl(f(p), 6, False), fill=c, width=w) for p in ([(122, 78), (112, 120), (120, 160), (114, 200)], [(114, 124), (144, 140), (156, 160)], [(116, 150), (90, 160), (70, 150)])]
    return np.asarray(im)
KDAMAR = [(122, 78), (112, 120), (120, 160), (114, 200)]
@FC(16)
def akciger(dol=5, renk="#f09aa6"):
    """iki akciğer + soluk borusu; dol 0..10; 300x300 ortalı"""
    a = bos(); q = 1 + (dol - 5) * .022; cx, cy = 180, 330
    ust(a, uzuv([(180, 180), (180, 262)], [11, 11], ramp("#e8dcd0"), [([(168, y), (192, y)], 2, 3) for y in range(186, 262, 9)]))
    for s in (-1, 1):
        ust(a, uzuv([(180, 258), (180 + s * 24, 284), (180 + s * 46, 306)], [9, 8, 7], ramp("#e8dcd0"))); f = lambda p: [(cx + s * (x * q), cy + (y * q)) for x, y in p]
        ust(a, sekil(spl(f([(18, -40), (34, -88), (62, -100), (92, -60), (108, 10), (110, 80), (84, 98), (44, 84), (22, 60), (26, 10)])), 34, ramp(renk), [(spl(f([(34, -10), (70, 6), (104, 0)]), 8, False), 3, 5)])); boyar(a, lambda d: [d.line(spl(f(p), 6, False), fill=C("#c85a70"), width=3) for p in ([(30, -20), (56, -40), (70, -70)], [(30, -16), (66, -8), (92, -20)], [(32, -10), (60, 30), (84, 40)], [(34, 0), (50, 50), (62, 76)])])
    return a


# ---------- bacak (yandan, ayak sağda) ----------
@FC(12)
def bacak(ayak=0, sis=0, renk=None):
    """diz üstte (170,120) bilek (176,470); ayak: burun açısı (0 düz, + yukarı); sis: ek şişlik px"""
    a = bos(); t = ramp(renk) if renk else TEN; u = math.radians(-ayak * 6); cx, cy = 178, 488; R = lambda p: [(cx + (x - cx) * math.cos(u) - (y - cy) * math.sin(u), cy + (x - cx) * math.sin(u) + (y - cy) * math.cos(u)) for x, y in p]
    ust(a, sekil(spl(R([(146, 470), (150, 520), (140, 548), (152, 562), (220, 562), (290, 564), (312, 552), (300, 534), (250, 512), (212, 478)])), 26, t, [(spl(R([(284, 540), (292, 556)]), 4, False), 2, 3)]))
    ust(a, sekil(spl([(120, -30), (230, -30), (228, 80), (222, 130), (212, 200), (206 + sis * .4, 300), (206 + sis * .6, 400), (206 + sis * .5, 486), (178, 506), (148 - sis * .4, 480), (142 - sis * .5, 400), (118 - sis * .6, 300), (104 - sis * .3, 220), (116, 150), (124, 90)]), 50, t, [] if renk else [(spl([(150, 150), (140, 230), (148, 330)], 8, False), 9, 5)])); return a


# ---------- yandan el (sola uzanır) ----------
@FC(12)
def el_yan(bukum=0.):
    """parmak uçları (60,300) civarı, kol sağa çıkar; bukum 0 düz .. 1 kapalı"""
    a = bos(); ust(a, uzuv([(420, 330), (300, 326), (220, 316)], [46, 40, 36])); ust(a, sekil(spl([(236, 282), (180, 270), (142, 278), (132, 312), (140, 344), (190, 354), (238, 348)]), 34, TEN))
    for i, (y, l, r) in enumerate(((284, 84, 11), (300, 92, 11.5), (317, 86, 11), (333, 68, 9.5))):
        x0 = 146; q = bukum; ust(a, uzuv([(x0 + 16, y), (x0 - l * .5 * (1 - q * .3), y - 3 + 6 * q), (x0 - l * (1 - q * .7), y + 2 + 24 * q)], [r + 1, r, r - 2.5], TEN, [([(x0 - l * .45, y - r), (x0 - l * .45, y + r)], 2, 2.5)]))
    ust(a, uzuv([(206, 300), (170, 262), (132, 252)], [16, 13, 10])); return a
@FC(2)
def soba():
    a = bos(); d_ = ramp("#3c4048"); ust(a, sekil([(76, -10), (116, -10), (116, 214), (76, 214)], 18, d_)); [ust(a, sekil([(72, y), (120, y), (120, y + 9), (72, y + 9)], 5, d_)) for y in (60, 150)]
    ust(a, sekil(spl([(-30, 206), (140, 206), (158, 220), (160, 420), (150, 520), (-30, 520)], 6), 30, d_)); ust(a, sekil([(-30, 212), (170, 212), (170, 228), (-30, 228)], 7, ramp("#565c68"))); ust(a, sekil([(10, 330), (112, 330), (112, 430), (10, 430)], 8, ramp("#4a505c")))
    for i in range(3): boyar(a, lambda d: d.rounded_rectangle([22, 346 + i * 26, 100, 358 + i * 26], 5, fill=(*C("#ff8a2a"), 255), outline=(*INK, 255), width=2))
    ust(a, sekil([(16, 520), (34, 520), (30, 580), (18, 580)], 6, d_)); ust(a, sekil([(120, 520), (138, 520), (136, 580), (124, 580)], 6, d_)); return a


# ---------- ortak nesneler ----------
@FC(12)
def mikrop(kare=0, renk="#7ac83a"):
    n = 34; p = [(17 + (13 if i % 2 else 8.5) * math.cos(i / 18 * 6.283 + kare * .05), 17 + (13 if i % 2 else 8.5) * math.sin(i / 18 * 6.283 + kare * .05)) for i in range(18)]; im = Image.fromarray(sekil(p, 9, ramp(renk), w=n, h=n, blur=1)); d = ImageDraw.Draw(im)
    for x in (13, 21): d.rectangle([x - 2, 14, x + 1, 17], fill=(255, 255, 255, 255)); d.rectangle([x - 1, 15, x, 17], fill=INK)
    d.line([13, 13, 17, 14], fill=INK); d.line([17, 14, 21, 13], fill=INK); d.line([14, 22, 20, 22], fill=INK, width=2); return np.asarray(im)
def simsek(a, p0, p1, t, c=(255, 240, 90), n=9, g=16, w=3):
    r = np.random.default_rng(abs(int(t * 18))); q = [(lerp(p0[0], p1[0], i / n) + (r.uniform(-g, g) if 0 < i < n else 0), lerp(p0[1], p1[1], i / n) + (r.uniform(-g, g) if 0 < i < n else 0)) for i in range(n + 1)]; boyar(a, lambda d: (d.line(q, fill=INK, width=w + 4), d.line(q, fill=c, width=w), d.line(q, fill=(255, 255, 255), width=1)))
def carpi(a, x, y, r=26, c="#ff3a4a", w=9): boyar(a, lambda d: [(d.line([x - r, y - r * s, x + r, y + r * s], fill=INK, width=w + 5), d.line([x - r, y - r * s, x + r, y + r * s], fill=C(c), width=w)) for s in (-1, 1)])
def cubuk(h, x, y, w, p, ad, c):
    """yazı katmanına dolum göstergesi"""
    kutu(h, x, y, w, 46); yaz(h, x + 8, y + 1, ad, kon=None); boyar(h, lambda d: (d.rectangle([x + 8, y + 32, x + w - 8, y + 40], fill=C("#120a22")), d.rectangle([x + 8, y + 32, x + 8 + (w - 16) * min(1, max(0, p)), y + 40], fill=C(c))))
@FC(8)
def dondurma(isirik=0):
    """külahta Maraş dondurması 110x190; isirik 0..3"""
    w, h = 110, 190; a = np.zeros((h, w, 4), np.uint8)
    def u(s): m = s[..., 3] > 0; a[m] = s[m]
    u(sekil([(30, 92), (80, 92), (56, 186)], 20, ramp("#d8964a"), [([(34 + i * 12, 94), (52 + i * 5, 150)], 1.5, 3) for i in range(4)] + [([(78 - i * 12, 94), (58 - i * 4, 150)], 1.5, 3) for i in range(4)], w=w, h=h)); u(sekil(spl([(26, 86), (84, 86), (86, 98), (55, 102), (24, 98)]), 8, ramp("#e8ac60"), w=w, h=h))
    u(sekil(spl([(24, 88), (18, 56), (32, 22), (56, 10), (80, 22), (92, 56), (86, 88), (56, 94)]), 34, ramp("#fff2dc", 6, .3), [(spl([(28, 60), (54, 70), (84, 54)], 8, False), 4, 4), (spl([(34, 36), (56, 44), (78, 32)], 8, False), 4, 4)], w=w, h=h))
    r = np.random.default_rng(3); im = Image.fromarray(a); d = ImageDraw.Draw(im); [d.rectangle([x, y, x + 3, y + 1], fill=C("#6aa83a")) for x, y in zip(r.integers(30, 78, 16), r.integers(18, 62, 16))]; a = np.array(im)
    y, x = np.mgrid[0:h, 0:w]
    for i in range(isirik): cx, cy = [(28, 14), (52, 8), (80, 18)][i]; m = np.hypot(x - cx, y - cy) < 20; k = m & (a[..., 3] > 0) & (np.hypot(x - cx, y - cy) > 17); a[k, :3] = C("#c8a890"); a[np.hypot(x - cx, y - cy) < 17.5, 3] = 0
    return a
@FC(2)
def mutfak():
    """çinili Türk mutfağı"""
    a = np.zeros((H, W, 3), np.uint8); n = gf(np.random.default_rng(4).normal(size=(H, W)), 4); n /= n.std(); a[:] = boya(.62 + n * .05, ramp("#e8d2a0", 6, .4))
    def g(d):
        for y in range(9):
            for x in range(9): X, Y = x * 44 - 14, 250 + y * 44; d.rectangle([X, Y, X + 42, Y + 42], fill=C("#e8f0f4"), outline=C("#8aa0b4")); c = C("#2a6ab0") if (x + y) % 2 else C("#1a9aa0"); d.polygon([(X + 21, Y + 5), (X + 37, Y + 21), (X + 21, Y + 37), (X + 5, Y + 21)], fill=c); d.polygon([(X + 21, Y + 13), (X + 29, Y + 21), (X + 21, Y + 29), (X + 13, Y + 21)], fill=C("#d8403a")); [d.rectangle([X + i, Y + j, X + i + 5, Y + j + 5], fill=c) for i, j in ((1, 1), (36, 1), (1, 36), (36, 36))]
        d.rectangle([-1, 150, 361, 160], fill=C("#8a5a30"), outline=INK); [(d.ellipse([20 + i * 60, 104, 60 + i * 60, 150], fill=C(c), outline=INK, width=2), d.rectangle([28 + i * 60, 96, 52 + i * 60, 108], fill=C("#c8a060"), outline=INK, width=2)) for i, c in enumerate(("#c23a3a", "#e0a030", "#6a9a3a", "#b0582a", "#c23a3a", "#e8c860"))]
    boyar(a, g); return a
def cizgi(a, Y, c, w=4, k=3): boyar(a, lambda d: (d.line(Y, fill=INK, width=w + k), d.line(Y, fill=c, width=w)))
@FC(6)
def yilan(agiz=0, k=0):
    """engerek, başı sağda; 240x150"""
    w, h = 240, 150; a = np.zeros((h, w, 4), np.uint8); Y = spl([(8, 128), (40, 104), (76, 124), (112, 100 + 4 * k), (140, 122), (166, 92), (160, 58), (184, 44)], 10, False); rs = [3 + 13 * math.sin(min(1, i / (len(Y) - 1) * 1.25) * 1.6) for i in range(len(Y))]
    def u(s): m = s[..., 3] > 0; a[m] = s[m]
    u(sekil(hat(Y, rs, 2), 15, ramp("#a89868"), w=w, h=h)); im = Image.fromarray(a); d = ImageDraw.Draw(im)
    for i in range(6, len(Y) - 6, 7): x, y = Y[i]; z = 7 if i % 2 else -7; d.polygon([(x - 7, y - 3), (x, y - 9), (x + 7, y - 3), (x, y + 4)], fill=C("#4a3418"))
    a = np.array(im); u(sekil(spl([(168, 40), (184, 22), (210, 22), (232, 36), (226, 46), (196, 58), (176, 58)]), 14, ramp("#b8a870"), w=w, h=h))
    if agiz: u(sekil(spl([(184, 52), (214, 50), (228, 66), (216, 74), (190, 66)]), 10, ramp("#d87a80"), w=w, h=h))
    im = Image.fromarray(a); d = ImageDraw.Draw(im); d.ellipse([202, 28, 212, 38], fill=C("#ffd24a"), outline=INK); d.line([207, 29, 207, 37], fill=INK, width=2)
    if agiz: [d.polygon([(x, 44), (x + 6, 43), (x + 4, 60)], fill=(255, 255, 245), outline=INK) for x in (206, 218)]
    else: d.line([(230, 40), (240, 38)], fill=C("#d8203a"), width=2)
    return np.asarray(im)
@FC(8)
def sivri(k=0, dolu=0):
    """sivrisinek, başı solda; 170x130"""
    w, h = 170, 130; im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im)
    for i, (x, dx) in enumerate(((58, -26), (66, -4), (74, 22), (70, 46))): d.line([(x, 66), (x + dx * .7, 40 if i % 2 else 48), (x + dx * 1.3, 122)], fill=INK, width=3)
    for s in ((-1, 1)[k % 2],): d.polygon([(66, 50), (120, 14 + s * 9), (142, 26 + s * 9), (84, 56)], fill=(200, 226, 250, 210), outline=(*C("#4a5a7a"), 255))
    a = np.array(im); u = lambda s: a.__setitem__(s[..., 3] > 0, s[s[..., 3] > 0])
    u(sekil(hat([(76, 60), (108, 76), (146, 92)], [8, 10 + 6 * dolu, 5]), 13, ramp("#c8283a" if dolu else "#7a6a5a"), [([(96 + i * 14, 62), (90 + i * 14, 92)], 2, 4) for i in range(4)], w=w, h=h)); u(sekil(spl([(50, 58), (62, 44), (80, 48), (84, 62), (68, 72)]), 14, ramp("#5a5048"), w=w, h=h)); u(sekil(spl([(36, 62), (42, 52), (54, 54), (54, 68), (42, 72)]), 9, ramp("#6a5c50"), w=w, h=h)); im = Image.fromarray(a); d = ImageDraw.Draw(im); d.ellipse([36, 54, 46, 64], fill=C("#ff5a4a"), outline=INK); d.line([(38, 70), (22, 112)], fill=INK, width=4); d.line([(38, 70), (22, 112)], fill=C("#c8a080"), width=2); d.line([(36, 58), (18, 48), (10, 52)], fill=INK, width=2); return np.asarray(im)
def damlalar(a, t, n, f, c="#8ad8ff", r=4):
    """f(i,u)->(x,y)"""
    for i in range(n): u = (t + i / n) % 1; x, y = f(i, u); top(a, x, y, r, C(c))
def kartlar(f, t, L, bg):
    """L: (zaman, yazı, çiz(a,x,y), carpi?)"""
    f.a[:] = (bg * .55).astype(np.uint8); n = len(L)
    for i, (t0, ad, ciz, x_) in enumerate(L):
        q = eout((t - t0) / .4)
        if q <= 0: continue
        y = 112 + i * 134; x = lerp(400, 30, q); boyar(f.a, lambda e: e.rounded_rectangle([x, y, x + 300, y + 120], 10, fill=C("#26204a"), outline=(255, 255, 255), width=3)); ciz(f.a, x + 62, y + 60); q > .6 and x_ and carpi(f.a, x + 62, y + 60, 30); q > .9 and yaz(f.h, 212, y + 40, ad, (255, 255, 255), 40, True)
# ---------- 22-40 ortak ----------
def goz_buyuk(a, kapak=0., bebek=26, kizar=0., dx=0, dy=0, yas=0.):
    """önden büyük göz; kapak 0 açık..1 kapalı"""
    a[:] = boya(.6 - (XX - 180 + YY - 320) / 1000, TEN); P = spl([(24, 330), (90, 258), (180, 232), (270, 256), (338, 336), (270, 392), (180, 410), (90, 392)]); m = pmask(P); a[m] = boya(.88 - np.hypot(XX - 180, YY - 320) / 700, ramp("#e8ecf4"))[m]
    if kizar: r = np.random.default_rng(3); q = a.copy(); boyar(q, lambda e: [e.line(spl([(x0, y0), ((x0 * 2 + 180) / 3 + r.uniform(-14, 14), (y0 * 2 + 320) / 3 + r.uniform(-12, 12)), ((x0 + 180) / 2 + r.uniform(-8, 8), (y0 + 320) / 2)], 5, False), fill=C("#e0303a"), width=2) for x0, y0 in [(40 + r.uniform(0, 40), 300 + r.uniform(0, 60)) for _ in range(int(9 * kizar))] + [(320 - r.uniform(0, 40), 300 + r.uniform(0, 60)) for _ in range(int(9 * kizar))]]); a[m] = q[m]; yumusak(a, m * .22 * kizar, C("#ff3a3a"))
    X, Y = 180 + dx, 322 + dy; h = np.hypot(XX - X, YY - Y); ir = (h < 74) & m; a[ir] = boya(.5 + .2 * np.sin(np.arctan2(YY - Y, XX - X) * 22) - (YY - Y) / 260 + (h < 44) * .12, ramp("#9a5a2c"))[ir]; a[(np.abs(h - 74) < 2.2) & m] = INK; a[(h < bebek) & m] = (12, 8, 20); top(a, X - 26, Y - 28, 11, (255, 255, 255)); top(a, X + 22, Y + 24, 5, (255, 255, 255))
    if yas: y = 408 - 34 * yas + 3 * np.sin(XX / 13); yumusak(a, (m & (YY > y)) * .6, C("#8ad0ff"))
    if kapak > .02: ust_ = 226 + (np.array([np.where(m[:, x])[0].max() if m[:, x].any() else 330 for x in range(W)]) - 226) * kapak; k = m & (YY < ust_[None] + 2); a[k] = boya(.62 - (YY - 240) / 700, TEN)[k]; e = m & (np.abs(YY - ust_[None]) < 3); a[e] = INK
    e = m & ~binary_erosion(m, iterations=3); a[e] = INK; L_ = 26
    def kir(d):
        for i in range(15): x, y = P[int(len(P) * (.02 + .48 * i / 15))]; yk = lerp(y, 396 - abs(x - 180) * .16, kapak); s = (x - 180) / 150; d.line([(x, yk), (x + s * 22, yk - L_ * (1 - 2 * kapak) + 4 * abs(s))], fill=INK, width=5)
    boyar(a, kir); ust(a, sekil(spl([(30, 196), (100, 146), (190, 132), (290, 150), (344, 200), (280, 178), (190, 162), (100, 178)]), 18, ramp("#3a2418"), [([(50 + i * 22, 150), (62 + i * 22, 184)], 2, 3) for i in range(13)]))
@FC(3)
def su_alti():
    a = boya(.86 - YY / 760 + .03 * np.sin(XX / 20 + YY / 31), ramp("#2a86c8")); [yumusak(a, np.clip(1 - np.abs(XX - x - (YY * .35)) / 22, 0, 1) * np.clip(1 - YY / 520, 0, 1) * .3, (255, 255, 255)) for x in (10, 100, 170, 270)]; q = YY > 566 + 9 * np.sin(XX / 31); a[q] = boya(.7 + .05 * np.sin(XX / 5) * np.sin(YY / 4), ramp("#d8b878"))[q]; [ust(a, uzuv([(x, 590), (x + 8, 540), (x - 6, 490), (x + 6, 450)], [8, 9, 7, 3], ramp("#3a9a5a"))) for x in (34, 322, 344)]; return a
def balik(a, x, y, c="#ffb03a", s=1): ust(a, sekil([(x - s * 16, y), (x - s * 34, y - 13), (x - s * 34, y + 13)], 6, ramp(c))); ust(a, sekil(spl([(x - s * 20, y), (x, y - 14), (x + s * 24, y), (x, y + 14)]), 12, ramp(c))); top(a, x + s * 13, y - 3, 2.5, (20, 20, 30))
@FC(3)
def deniz():
    a = boya(.86 - YY / 1400, ramp("#8ad0f0")); boyar(a, lambda d: (d.ellipse([266, 60, 322, 116], fill=C("#fff2a0")), d.polygon([(-5, 260), (50, 206), (110, 240), (190, 190), (270, 236), (365, 200), (365, 270), (-5, 270)], fill=C("#6a9a8a"), outline=INK))); q = YY > 262; a[q] = boya(.62 + .1 * np.sin(XX / 21 + YY / 9) * np.sin(YY / 7) - (YY - 262) / 900, ramp("#2a90cc"))[q]; return a
def baloncuk(a, t, x, y, n=8, c="#d8f4ff"): damlalar(a, t * .6, n, lambda i, u: (x + (i % 5 - 2) * 9 + 8 * math.sin(u * 9 + i), y - 260 * u), c, 4)
@FC(2)
def mide_s(renk="#e88a7a"): return sekil(spl([(70, 0), (92, 0), (94, 34), (136, 30), (166, 60), (164, 112), (124, 150), (70, 154), (34, 136), (6, 140), (4, 116), (36, 108), (70, 110), (92, 88), (78, 56)]), 40, ramp(renk), [(spl([(110, 50), (134, 84), (112, 124)], 5, False), 5, 4)], w=176, h=164)
def tabela(a, x, y, t=0): ust(a, sekil([(x - 62, y - 30), (x + 62, y - 30), (x + 62, y + 30), (x - 62, y + 30)], 10, ramp("#f4f4f8"))); boyar(a, lambda e: (e.ellipse([x - 54, y - 18, x - 18, y + 18], fill=C("#d81e2e")), e.ellipse([x - 45, y - 15, x - 15, y + 15], fill=C("#f4f4f8")))); yaz(a, x + 20, y - 14, "ACİL", C("#d81e2e"), 32, True, kon=None)
def karart(a, m, p, c="#5a5058"): yumusak(a, m * p, C(c))
@FC(24)
def tam_boy(ifade="sakin", w=0., kisa="#2a62b0", ust_renk="#e9edf6"):
    """boydan Kemal, ~250x400; w -1..1 bacak çırpma"""
    a = bos(); K_ = .52
    for s in (-1, 1): z = 12 * w * s; ust(a, uzuv([(180 + s * 24, 330), (180 + s * 30 + z, 410), (180 + s * 26 - z, 490)], [22, 17, 12])); ust(a, uzuv([(180 + s * 26 - z, 492), (180 + s * 34 - z, 506)], [11, 9])); ust(a, uzuv([(180 + s * 22, 316), (180 + s * 28 + z * .6, 384)], [27, 25], ramp(kisa)))
    b = bos(); koy4(b, beden_poz(ust_renk=ust_renk), 0, 0); koy4(b, kafa(ifade), 0, 0); [koy4(b, yumruk_el(180 + s * 121, 588, 30), 0, 0) for s in (-1, 1)]; q = (YY > 612) | ((YY > 560) & (np.abs(XX - 180) > 88) & (YY > 600)); b[q] = 0; c = olcek(b, K_); h, w_ = c.shape[:2]; y0, x0 = 20, 180 - w_ // 2; r = a[y0:y0 + h, x0:x0 + w_]; m = c[..., 3] > 0; r[m] = c[m]; return a[30:530, 50:310]
