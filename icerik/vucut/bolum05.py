from sahne import *
from bolum01 import holo
B = Bolum(5, bas={1: 1.3})


@FC(2)
def oda():
    a = np.zeros((H, W, 3), np.uint8); n = gf(np.random.default_rng(1).normal(size=(H, W)), 5); n /= n.std(); a[:] = boya(.6 + n * .05 - XX / 1500, ramp("#b8c8a0", 6, .4)); m = YY > 540; a[m] = boya(.5 + .12 * np.sin(XX / 5) + n * .04, ramp("#8a5a34"))[m]
    boyar(a, lambda d: (d.rectangle([220, 70, 320, 180], fill=C("#8a5a30"), outline=INK, width=2), d.rectangle([228, 78, 312, 172], fill=C("#2a4a7a")), d.line([270, 78, 270, 172], fill=C("#8a5a30"), width=5), d.line([228, 124, 312, 124], fill=C("#8a5a30"), width=5), [d.ellipse([232 + i * 9, 84 + (i * 37) % 80, 235 + i * 9, 87 + (i * 37) % 80], fill=(255, 255, 255)) for i in range(9)]))
    for i in range(12): boyar(a, lambda d: d.polygon([(-10 + i * 34, 600), (7 + i * 34, 580), (24 + i * 34, 600), (7 + i * 34, 620)], fill=[C("#c23a3a"), C("#e0b040"), C("#2f5f9a")][i % 3], outline=INK))
    return a
def soba_sahne(a, t, x=0., kizar=0., bukum=0., ay=0.):
    """x: elin sobadan uzaklığı"""
    a[:] = oda(); koy(a, soba()); yumusak(a, np.clip(1 - np.hypot((XX - 60) / 170, (YY - 370) / 190), 0, 1) * (.28 + .05 * math.sin(t * 9)), C("#ff8a2a"))
    for i in range(5): boyar(a, lambda d: d.line([(150 + i * 5 + 5 * math.sin(v * 7 + t * 6 + i), 205 - v * 60 - i * 8) for v in np.arange(0, 1, .1)], fill=C("#ffd8a0"), width=2)) if i % 2 == int(t * 4) % 2 else None
    b = el_yan(round(bukum, 1)).copy()
    if kizar: c = b[..., :3].copy(); yumusak(c, np.clip(1 - np.hypot((XX - 72) / 40, (YY - 306) / 46), 0, 1) * kizar * (b[..., 3] > 0) * .8, C("#ff2a2a")); b[..., :3] = c
    koy(a, b, 104 + x, -20 + ay)


@B
def s1(f, t, d, k):
    g = .75; q = t - g; x = lerp(230, 0, ease(t / g)) if q < 0 else 0 if q < .12 else 210 * eout((q - .12) / .25); soba_sahne(f.a, t, x, min(1, max(0, q * 4)), .5 * (q > .15)); q > 0 and q < .3 and yildiz(f.a, 172, 286, 22 + q * 130)
    if q > .5:
        w = ease((q - .5) / .3); b = f.a.copy(); adam(b, "bagir" if q < 1.8 else "saskin", "ileri", "asagi"); f.a[:, int(lerp(360, 0, w)):] = b[:, :360 - int(lerp(360, 0, w))]
    f.cam = (lerp(200, 180, ease(q)), lerp(300, 290, ease(q)), 1.25 - .15 * ease(q) + .02 * t, *sars(q, 10)); 0 < q < .6 and yaz(f.h, 200, 180, "CIZZ!", (255, 226, 80), 64, True, k=3); q > .6 and q < 1.8 and balon(f.h, 214, 92, "OFF!", C("#d8203a")); f.flas = 0 <= q < .034
    g2 = k("Ama"); t > g2 and f.et("BEYİN: HABERSİZ", 180, 440, 180, 130, ac(t, k("beyni") - .4), SARI)


@B
def s2(f, t, d, k):
    K = Kesit(0, 0, t); a = f.a; a[:] = K.ciz(bg=boya(np.clip(.9 - (250 - YY) / 400, 0, 1), ramp("#e86a2a"))); g = k("elektrik") - .2; yumusak(a, (YY > 250) * np.clip(1 - (YY - 250) / 70, 0, 1) * .6 * ease(t), C("#ff3a1a"))
    for i in range(10):
        x = 32 + i * 37; top(a, x, 299, 6 + 2.5 * abs(math.sin(t * 9 + i)) * (t > .8), C("#fff04a") if t > .8 else C("#ffe9a0")); Y = yolu([(x, 300), (x + 2, 320), (x - 2, 350), (x + 4, 390), (180 + (x - 180) * .4, 470), (180, 640)]); boyar(a, lambda e: e.line(Y, fill=C("#e8c860"), width=3)); t > g and nabiz(a, Y, ((t - g) * .9 + i * .07) % 1.15, C("#fff04a"), 5)
    f.kam(t, d, (180, 270, 1.6), (180, 340, 1.05), .8); f.saat("0,01 SN", t); f.et("SICAKLIK ALICISI", 180, 150, 180, 298, ac(t, .6, g), SARI); f.et("ELEKTRİK SİNYALİ", 180, 150, 182, 420, ac(t, g), SARI)


OM = yolu([(300, 640), (302, 520), (294, 400), (274, 318), (232, 298), (196, 292), (184, 292)], 16)
@B
def s3(f, t, d, k):
    a = f.a; a[:] = holo(); boyar(a, lambda e: (e.line(OM, fill=C("#16306a"), width=8), e.line(OM, fill=C("#e8c860"), width=4))); koy(a, beyin(0), 136, 118); g = k("omuriliğe"); nabiz(a, OM, pr(t, .2, g + .5) if t < g + .5 else 0, C("#fff04a"), 9, 6)
    if t > g + .45: R = 16 + 3 * math.sin(t * 12); boyar(a, lambda e: e.ellipse([180 - R, 292 - R, 180 + R, 292 + R], outline=C("#fff04a"), width=3))
    if t > k("Beynin"): boyar(a, lambda e: (e.line([160, 222, 200, 262], fill=C("#ff4a5a"), width=7), e.line([200, 222, 160, 262], fill=C("#ff4a5a"), width=7)))
    f.kam(t, d, (230, 420, 1.25), (185, 280, 1.5)); f.saat("0,02 SN", t); f.et("OMURİLİK", 180, 440, 180, 296, ac(t, g), SARI); f.et("BEYNE UĞRAMAZ", 180, 440, 180, 240, ac(t, k("Beynin")), PEM)


@FC(2)
def omurilik_kesit():
    a = (karanlik() * .7).astype(np.uint8); ust(a, sekil(spl([(180, 150), (280, 170), (336, 260), (330, 370), (250, 440), (180, 452), (110, 440), (30, 370), (24, 260), (80, 170)]), 40, ramp("#f0dca8")))
    ust(a, sekil(spl([(180, 270), (222, 240), (262, 196), (284, 206), (268, 262), (240, 300), (272, 350), (262, 402), (222, 392), (196, 336), (180, 330), (164, 336), (138, 392), (98, 402), (88, 350), (120, 300), (92, 262), (76, 206), (98, 196), (138, 240)]), 16, ramp("#d88a9a"))); top(a, 180, 300, 5, C("#4a6ac0")); return a
def noron(a, x, y, r, c, t, yan=0):
    boyar(a, lambda d: [d.line([(x, y), (x + r * 1.5 * math.cos(q) + 2 * math.sin(t * 5 + i), y + r * 1.5 * math.sin(q)), (x + r * 2.1 * math.cos(q + .25), y + r * 2.1 * math.sin(q + .25))], fill=mix(c, INK, .3), width=5) for i, q in enumerate(np.arange(7) / 7 * 6.283)]); top(a, x, y, r + (2 * math.sin(t * 20) if yan else 0), (255, 240, 90) if yan else c); boyar(a, lambda d: (d.ellipse([x - 7, y - 5, x - 2, y + 1], fill=INK), d.ellipse([x + 2, y - 5, x + 7, y + 1], fill=INK), d.arc([x - 6, y, x + 6, y + 9], 20, 160, fill=INK, width=2)))
G1 = yolu([(380, 150), (330, 170), (280, 206), (238, 262)]); G2 = yolu([(236, 268), (236, 320), (246, 372)]); G3 = yolu([(246, 376), (300, 430), (380, 470)])
@B
def s4(f, t, d, k):
    a = f.a; a[:] = omurilik_kesit(); c = k("Çek") - .1; [tup(a, G[::6] + [G[-1]], 4, C(r)) for G, r in ((G1, "#e8c860"), (G2, "#8ad0ff"), (G3, "#ff7a6a"))]; noron(a, 238, 266, 17, C("#6ab0ff"), t, .5 < t); noron(a, 246, 374, 17, C("#ff8a7a"), t, t > c)
    nabiz(a, G1, pr(t, 0, .5), C("#fff04a"), 8); nabiz(a, G2, pr(t, c - .5, c), C("#fff04a"), 8); nabiz(a, G3, ((t - c) * 1.3) % 1.1 if t > c else 0, C("#ff5a4a"), 9)
    f.cam = (225, 310, 1.35 + .25 * ease(t / d), *sars(t - c, 9)); f.saat("0,03 SN", t); f.et("ARA HÜCRE", 130, 150, 236, 262, ac(t, .5, c), MAV); f.buyuk("ÇEK!", pr(t, c, c + .12), y=120)


@FC(12)
def kol_kas(b):
    """b 0..1: dirsek bükülür; pazı kısalır. omuz solda"""
    a = bos(); d_ = (250, 400); u = math.radians(-100 * b); el = (d_[0] + 150 * math.cos(u), d_[1] + 150 * math.sin(u)); o = (40, 330)
    ust(a, uzuv([o, (150, 372), d_], [50, 46, 38], ramp("#3a6ad0"))); ust(a, uzuv([d_, el], [38, 26], ramp("#3a6ad0"))); ust(a, uzuv([o, (150, 366), d_], [13, 9, 14], KEMIK)); ust(a, uzuv([d_, el], [13, 8], KEMIK)); on = (d_[0] + 34 * math.cos(u), d_[1] + 34 * math.sin(u) - 8)
    ust(a, uzuv([(60, 316), (150 - 8 * b, 338 - 14 * b), on], [6, 19 + 11 * b, 4], ramp("#e0404a"), [([(110, 326), (190, 356)], 3, 3)])); ust(a, uzuv([(60, 356), (150, 400), (d_[0] + 6, d_[1] + 18)], [6, 18 - 6 * b, 4], ramp("#d8707a"), [([(110, 380), (190, 406)], 3, 3)])); ust(a, yumruk_el(el[0] + 14 * math.cos(u), el[1] + 14 * math.sin(u), 26)); return a
@B
def s5(f, t, d, k):
    a = f.a; a[:] = (karanlik() * .7).astype(np.uint8); g = k("kasılır") - .3; q = ease((t - g) / .8); s = kol_kas(round(q * 11) / 11); koy(a, s); Y = yolu([(-10, 250), (60, 260), (120, 300), (146, 330)]); tup(a, Y[::6] + [Y[-1]], 3, C("#ff7a6a")); nabiz(a, Y, (t * 1.1) % 1.1, C("#ff5a4a"), 8)
    f.kam(t, d, (180, 340, 1.0), (190, 340, 1.2)); f.saat("0,1 SN", t); f.et("KASILIR", 110, 170, 142, 326, ac(t, k("kasılır") - .2), PEM); f.et("GEVŞER", 150, 480, 150, 402, ac(t, k("gevşer") - .2), MAV)


@B
def s6(f, t, d, k):
    q = eout((t - .5) / .35); soba_sahne(f.a, t, 104 * q, 0 if t < .3 else .8, .5 * q); g = k("El"); f.kam(t, d, (200, 300, 1.05), (240, 290, 1.35), .5); f.saat("0,2 SN", t)
    for i in range(4): boyar(f.a, lambda e: e.line([190 + 20 * i, 250 + i * 16, 190 + 20 * i + 60 * (1 - q), 250 + i * 16], fill=(255, 255, 255), width=3)) if q < 1 and t > .5 else None
    f.et("EL KURTULDU", 180, 450, 270, 296, ac(t, g), YESL)


BE = yolu([(180, 292), (180, 240), (180, 190), (180, 160)])
@B
def s7(f, t, d, k):
    a = f.a; a[:] = holo(); g = k("ulaşır") - .1; nabiz(a, BE, pr(t, .3, g), C("#ff4a4a"), 9, 6); koy(a, beyin(int(t > g and int(t * 6) % 2 == 0)), 136, 118)
    if t > g: q = (t - g) % .6; R = 40 + q * 100; boyar(a, lambda e: e.ellipse([180 - R, 144 - R, 180 + R, 144 + R], outline=C("#ff5a5a"), width=3))
    yuzkart(f.h, "saskin" if t < k("Acıyı") else "bagir"); f.kam(t, d, (180, 260, 1.2), (180, 190, 1.5), sars_=sars(t - g, 6)); f.saat("0,5 SN", t); f.et("BEYİN", 270, 110, 196, 136, ac(t, .5, g), PEM); f.et("ŞİMDİ ACIR", 180, 440, 180, 160, ac(t, k("Acıyı")), PEM)


@B
def s8(f, t, d, k):
    a = f.a; a[:] = oda(); ust(a, sekil([(150, 80), (230, 80), (238, 96), (238, 150), (214, 150), (214, 112), (150, 112)], 12, ramp("#c8d0dc"))); g = k("Buz")
    for i in range(26): u = (t * 2.2 + i / 26) % 1; x = 226 + 6 * math.sin(i * 7); y = lerp(150, 300, u); boyar(a, lambda e: e.line([x, y, x, y + 22], fill=C("#8adcff") if i % 2 else C("#d8f4ff"), width=5))
    b = el_yan(0.).copy(); koy(a, b, 130, 20)
    for i in range(16): u = (t * 1.6 + i / 16) % 1; an = -2.6 + i / 16 * 2.1; top(a, 226 + math.cos(an) * u * 60, 304 + math.sin(an) * u * 34 + 60 * u * u, 3, C("#aee8ff"))
    f.kam(t, d, (210, 260, 1.15), (210, 290, 1.4)); f.et("SERİN, AKAN SU", 180, 440, 226, 270, ac(t, k("serin"), g), MAV)
    if t > g:
        for i, (w, m) in enumerate((("Buz", "BUZ"), ("diş", "DİŞ MACUNU"), ("yoğurt", "YOĞURT"))):
            if t > k(w): y = 366 + i * 44; w_ = int(fnt(32).getlength(m)); kutu(f.h, 180 - w_ // 2 - 34, y, w_ + 56, 36); boyar(f.h, lambda e: (e.line([180 - w_ // 2 - 24, y + 10, 180 - w_ // 2 - 8, y + 26], fill=C("#ff4a5a"), width=5), e.line([180 - w_ // 2 - 8, y + 10, 180 - w_ // 2 - 24, y + 26], fill=C("#ff4a5a"), width=5))); yaz(f.h, 180 - w_ // 2 + 4, y + 1, m, kon=None)


@B
def s9(f, t, d, k):
    a = f.a; a[:] = oda(); b = el_avuc(0.).copy(); c = b[..., :3].copy(); yumusak(c, np.clip(1.2 - np.hypot((XX - 180) / 70, (YY - 400) / 60), 0, 1) * .75 * (b[..., 3] > 0), C("#ff3a3a")); b[..., :3] = c; koy(a, b)
    if t > k("su") - .1: q = eout((t - k("su") + .1) / .4); [koy(a, sekil(spl([(x - r * q, y), (x, y - r * .8 * q), (x + r * q, y), (x, y + r * .8 * q)]), 12, ramp("#ffd8b0", 6, .35))) for x, y, r in ((170, 390, 26), (212, 426, 15), (146, 430, 12))]
    f.kam(t, d, (180, 340, 1.0), (180, 390, 1.35), sars_=sars(t - k("doktora"), 6)); f.et("BÜYÜK YANIK", 180, 150, 180, 380, ac(t, .4, k("su")), PEM); f.et("SU TOPLADI", 180, 150, 172, 384, ac(t, k("su"), k("doktora")), TUR); f.uyari("DOKTORA GÖRÜN", t > k("doktora"))


def sonraki(a): from bolum06 import kesik; kesik(a, 1.)
@B
def s10(f, t, d, k): siradaki(f, t, d, k, sonraki, "KESİK DERİ")


SES = [(1, .72, "cizir", 1), (1, .8, "vus", 1), (1, "beyni", "pit", 1), (2, "elektrik", "elektrik", .8), (3, .2, "elektrik", .7), (3, "omuriliğe", "pit", 1), (4, "Çek", "darbe", .7), (4, "Çek", "elektrik", .8), (5, "kasılır", "kopus", .5), (6, .5, "vus", 1.2), (7, .3, "elektrik", .5), (7, "ulaşır", "agir", .9), (8, "Buz", "pit", 1), (8, "diş", "pit", 1), (8, "yoğurt", "pit", 1), (9, "su", "fokur", .8), (9, "doktora", "agir", .8)]
FON = [(1, 1, "ates", 1), (6, 6, "ates", 1), (2, 5, "ugultu", .9), (7, 7, "ugultu", .9), (8, 8, "akarsu", 1), (9, 9, "ugultu", .6), (10, 10, "kus", 1)]
if __name__ == "__main__": B.calis(SES, FON)
