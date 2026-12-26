from sahne import *
B = Bolum(28, bas={1: .9})
@FC(2)
def urfa():
    """Urfa: kesme taş kemerler ve balıklı havuz"""
    a = boya(.84 - YY / 1500, ramp("#8ad0f0")); q = YY > 90; a[q] = boya(.62 + .05 * np.sin(XX / 9) * np.sin(YY / 7) - ((YY % 34 < 2) | ((XX + (YY // 34) * 23) % 58 < 2)) * .2, ramp("#e0bc80"))[q]
    for x in (0, 120, 240, 360): m = pmask(spl([(x - 42, 470), (x - 42, 230), (x, 180), (x + 42, 230), (x + 42, 470)], 5)); a[m] = boya(.3 + (YY - 180) / 900, ramp("#8a6238"))[m]; e = binary_dilation(m, iterations=3) & ~m; a[e] = C("#5a3a1c")
    boyar(a, lambda d: (d.rectangle([-5, 80, 365, 100], fill=C("#c89a5a"), outline=INK, width=2), [d.polygon([(x, 80), (x + 12, 60), (x + 24, 80)], fill=C("#c89a5a"), outline=INK) for x in range(0, 360, 24)])); m = YY > 470; a[m] = boya(.6 + .08 * np.sin(XX / 17 + YY / 5) - (YY - 470) / 700, ramp("#3a9a9a"))[m]; boyar(a, lambda d: d.rectangle([-5, 462, 365, 478], fill=C("#d8b070"), outline=INK, width=2)); return a
@FC(2)
def biber(ac_=0):
    s = bos(); ust(s, sekil(spl([(60, 60), (120, 44), (180, 60), (230, 110), (250, 180), (238, 240), (222, 262), (214, 220), (190, 160), (130, 124), (70, 116), (46, 90)]), 34, ramp("#d8241a"))); ust(s, uzuv([(58, 88), (30, 78), (14, 50)], [11, 7, 6], ramp("#3a9a3a")))
    if ac_: ust(s, sekil(spl([(76, 74), (122, 60), (172, 74), (212, 118), (230, 180), (222, 226), (204, 170), (170, 124), (126, 106), (78, 102)]), 18, ramp("#ff8a5a"))); [ust(s, sekil(spl([(x, y - 7), (x + 7, y), (x, y + 7), (x - 7, y)], 3), 5, ramp("#f8e8a0"))) for x, y in ((100, 86), (128, 82), (156, 92), (180, 112), (200, 138), (214, 168))]
    return s[30:275, :265]
def kps(a, x, y, r=7): boyar(a, lambda e: (e.line([x, y, x + r * 2.6, y - r * .6, x + r * 3.6, y + r * .5], fill=INK, width=6), e.line([x, y, x + r * 2.6, y - r * .6, x + r * 3.6, y + r * .5], fill=C("#ff8a3a"), width=3))); top(a, x, y, r, C("#ff3a1a"))
def alev(a, t, x, y, s=1.):
    for i in range(14): u = (t * 1.6 + i / 14) % 1; top(a, x + math.sin(i * 5) * 26 * s * (.4 + u) , y + 90 * s * u, (15 - 10 * u) * s, mix(C("#fff04a"), C("#ff2a0a"), u), .9)
def yakan(a, t): a[:] = urfa(); adam(a, "bagir", dy=2 * math.sin(t * 20)); alev(a, t, 180, 250); damlalar(a, t * .8, 10, lambda i, u: (126 + (i * 31) % 110, 110 + 150 * u), "#c8ecff", 4)


@B
def s1(f, t, d, k):
    g = .8; z = k("Ama") - .1; a = f.a
    if t < g + .5: a[:] = urfa(); adam(a, "bak" if t < g else "saskin", "agiz"); b = don(olcek(biber(), .42), 60); koy(a, b, 196 + 40 * (1 - ease(t / g)), 170 + 30 * (1 - ease(t / g)))
    else: yakan(a, t)
    f.kam(t, d, (180, 290, 1.0), (180, 240, 1.35), sars_=sars(t - g - .5, 9)); f.et("URFA BİBERİ", 270, 440, 240, 240, ac(t, .1, g + .7), PEM)
    if t > z: kutu(f.h, 226, 88, 116, 60); yaz(f.h, 284, 96, "36,5°", (154, 255, 176), 44, True, kon=None); f.et("ISI DEĞİŞMEDİ", 230, 440, 200, 250, ac(t, k("hiç") - .3), YESL)
@B
def s2(f, t, d, k): a = f.a; a[:] = mutfak(); g = k("kapsaisin") - .3; b = olcek(biber(int(t > .6)), 1.25); koy(a, b, 14, 150 + 6 * math.sin(t * 2)); t > g and [kps(a, 180 + math.cos(i * 1.05) * (30 + 90 * eout((t - g) / .8)) - 10, 300 + math.sin(i * 1.05) * (30 + 110 * eout((t - g) / .8)) + 6 * math.sin(t * 3 + i), 9) for i in range(6)]; f.kam(t, d, (180, 300, 1.05), (180, 300, 1.35)); f.et("KAPSAİSİN", 180, 470, 172, 420, ac(t, g + .3), PEM)


def dil(a, t, ac_=(0, 0, 0), isi=0.):
    """dil yüzeyi kesiti ve üstünde üç alıcı kapı"""
    a[:] = boya(.32 + .05 * np.sin(XX / 21), ramp("#7a2438")); y0 = 330 + 7 * np.cos(XX[0] / 9.); m = YY > y0; a[m] = boya(.6 + .06 * np.sin(XX / 8) * np.sin(YY / 7) - (YY - 330) / 900, ramp("#e8707e"))[m]; e = np.abs(YY - y0) < 2; a[e] = INK
    for i, x in enumerate((70, 180, 290)):
        q = ac_[i]; Y = yolu([(x, 400), (x + 8, 500), (x - 4, 680)]); cizgi(a, Y, C("#ffd24a"), 5); q > .5 and [nabiz(a, Y, (t * 1.5 + j / 2 + i * .2) % 1.1, C("#ff3a1a"), 9) for j in range(2)]
        for s in (-1, 1): X = x + s * (17 + 15 * q); ust(a, sekil(spl([(X - 13, 300), (X + 13, 300), (X + 16, 350), (X + 12, 404), (X - 12, 404), (X - 16, 350)]), 13, ramp("#5a8ae8" if q < .5 else "#ff8a3a")))
        top(a, x, 286 - 6 * q, 9, C("#c8d0dc")); boyar(a, lambda e: (e.ellipse([x - 3, 281 - 6 * q, x + 3, 287 - 6 * q], fill=INK), e.rectangle([x - 1, 285 - 6 * q, x + 1, 292 - 6 * q], fill=INK)))
@B
def s3(f, t, d, k): g = k("Normalde") - .1; z = k("yakıcı") - .2; q = eout((t - z) / .4); dil(f.a, t, (q, q, q) if t > g else (0, 0, 0)); a = f.a; t > g and ([yumusak(a, np.clip(1 - np.abs(YY - 190 - 14 * np.sin(XX / 22 + t * 4 + i)) / 12, 0, 1) * .6 * pr(t, g, z), C("#ff7a2a")) for i in range(1)], [boyar(a, lambda e: e.line(spl([(x, 270), (x - 9, 240), (x + 9, 210), (x, 170)], 6, False), fill=C("#ff8a3a"), width=5)) for x in (70 + 5 * math.sin(t * 5), 180 + 5 * math.sin(t * 5), 290 + 5 * math.sin(t * 5))]); f.kam(t, d, (180, 350, 1.0), (180, 340, 1.35)); f.et("SICAK ALICISI", 180, 470, 180, 360, ac(t, .5, g), MAV); t > g and (kutu(f.h, 110, 88, 140, 56), yaz(f.h, 180, 94, "%d°" % (37 + 8 * pr(t, g, z)), (255, 160, 100), 44, True, kon=None)); f.et("AÇILDI", 180, 470, 180, 350, ac(t, z + .2), TUR)
def anahtar(a, x, y): boyar(a, lambda e: [(e.ellipse([x - 17 - z, y - 66 - z, x + 17 + z, y - 32 + z], outline=c, width=9 + 2 * z), e.line([x, y - 34, x, y + 14], fill=c, width=8 + 2 * z), e.line([x, y + 2, x + 14, y + 2], fill=c, width=7 + 2 * z), e.line([x, y + 12, x + 12, y + 12], fill=c, width=6 + 2 * z)) for z, c in ((3, INK), (0, C("#ff3a1a")))])
@B
def s4(f, t, d, k): z = k("anahtar") - .1; h = k("soğukta") - .3; q = eout((t - z - .4) / .3); dil(f.a, t, (0, q, 0)); a = f.a; y = lerp(120, 278, ease(t / z)); anahtar(a, 180, y + 0); kps(a, 168, y - 48, 7); t > h and damlalar(a, t * .4, 16, lambda i, u: ((i * 53) % 372, 90 + 200 * u), "#c8f0ff", 5); f.kam(t, d, (180, 260, 1.2), (180, 310, 1.7), sars_=sars(t - z - .4, 6)); f.et("SAHTE ANAHTAR", 80, 130, 172, 210, ac(t, .5, h), PEM); f.et("SOĞUKTA BİLE AÇIK", 180, 470, 180, 350, ac(t, h + .1), MAV)
@B
def s5(f, t, d, k): a = f.a; a[:] = kafa_kesit(0); g = k("Beyin") - .1; al = t > 1.; koy(a, beyin_kesit(1 if al and int(t * 5) % 2 else 0)); yumusak(a, np.clip(1.2 - np.hypot((XX - 250) / 60, (YY - 330) / 40), 0, 1) * .5 * (.7 + .3 * math.sin(t * 8)), C("#ff3a0a")); Y = yolu([(250, 330), (210, 320), (170, 300), (156, 250), (170, 190)]); cizgi(a, Y, C("#ffd24a"), 4); [nabiz(a, Y, (t * 1.2 + i / 3) % 1.05, C("#ff3a1a"), 8) for i in range(3)]; f.kam(t, d, (230, 300, 1.7), (180, 230, 1.2)); t > .5 and (boyar(f.h, lambda e: e.rounded_rectangle([50, 88, 310, 146], 12, fill=(255, 255, 255), outline=INK, width=4)), yaz(f.h, 180, 98, "\"AĞZIM YANIYOR!\"", C("#c81a1a"), 36, True, kon=None)); f.et("BEYİN İNANDI", 180, 460, 170, 190, ac(t, g + .2), TUR)
@B
def s6(f, t, d, k): g = k("Gözün") - .1; a = f.a; a[:] = urfa(); adam(a, "sik" if t < g else "endise", dy=1.5 * math.sin(t * 16)); yumusak(a, np.clip(1.1 - np.hypot((XX - 180) / 76, (YY - 190) / 90), 0, 1) * .35, C("#ff2a1a")); damlalar(a, t * .7, 16, lambda i, u: (118 + (i * 31) % 126, 104 + 190 * u), "#d8f4ff", 4.5); t > g and (damlalar(a, t * .9, 8, lambda i, u: (152 + (i % 2) * 56, 196 + 120 * u), "#8ad8ff", 5), damlalar(a, t * .8, 4, lambda i, u: (174 + (i % 2) * 12, 212 + 60 * u), "#e8f8c0", 4)); f.kam(t, d, (180, 270, 1.1), (180, 200, 1.6)); f.et("TER", 270, 440, 226, 150, ac(t, .4, g), MAV); f.et("GÖZ VE BURUN AKAR", 180, 450, 180, 210, ac(t, g + .2), MAV)


def yuzey(a, t): a[:] = boya(.32 + .05 * np.sin(XX / 21), ramp("#7a2438")); y0 = 400 + 9 * np.cos(XX[0] / 13.); m = YY > y0; a[m] = boya(.6 + .06 * np.sin(XX / 8) * np.sin(YY / 7) - (YY - 400) / 900, ramp("#e8707e"))[m]; a[np.abs(YY - y0) < 2] = INK
@B
def s7(f, t, d, k): yuzey(f.a, t); a = f.a; m = (YY > 250 + 8 * np.sin(XX / 21 + t * 4)) & (YY < 396); yumusak(a, m * .55, C("#4ab8f0")); damlalar(a, t * .9, 26, lambda i, u: (380 - 420 * u, 270 + (i * 29) % 110), "#c8f0ff", 6); [kps(a, 40 + i * 52 + 3 * math.sin(t * 9 + i), 380 + 4 * (i % 2), 9) for i in range(6)]; f.kam(t, d, (180, 330, 1.1), (180, 360, 1.45)); f.et("SU", 90, 130, 110, 270, ac(t, .3, k("Çünkü")), MAV); f.et("KARIŞMAZ, YERİNDE KALIR", 180, 480, 150, 384, ac(t, k("Çünkü") + .2), PEM)
@B
def s8(f, t, d, k):
    g = k("İçlerindeki") - .1; a = f.a
    if t < g: a[:] = urfa(); adam(a, "rahat", "agiz"); s = sekil(spl([(6, 10), (78, 10), (72, 70), (56, 84), (28, 84), (12, 70)], 5), 20, ramp("#c87a3a"), [([(14 + i * 14, 30), (18 + i * 12, 70)], 2, 3) for i in range(5)], w=84, h=92); s = s.copy(); q = np.hypot((np.arange(84)[None] - 42) / 33, (np.arange(92)[:, None] - 13) / 6) < 1; s[q] = (*C("#f8f8f0"), 255); koy(a, s, 196, 232); f.kam(t, g, (180, 290, 1.05), (195, 260, 1.4)); f.et("AYRAN", 270, 440, 240, 262, ac(t, .3), (255, 255, 255))
    else:
        yuzey(a, t); m = (YY > 240 + 8 * np.sin(XX / 21 + t * 4)) & (YY < 396); yumusak(a, m * .8, C("#f4f4ec")); q = t - g
        for i in range(6): u = ease((q - .5 - i * .25) / 1.4); x, y = 40 + i * 52 + 330 * max(0, u - .35), 376 - 130 * u; kps(a, x, y, 9); v = min(1, max(0, (q - i * .25) / .5)); boyar(a, lambda e: (e.arc([x - 20 - 60 * (1 - v), y - 22 - 60 * (1 - v), x + 38 + 60 * (1 - v), y + 24 - 60 * (1 - v)], 20, 320, fill=INK, width=9), e.arc([x - 19 - 60 * (1 - v), y - 21 - 60 * (1 - v), x + 37 + 60 * (1 - v), y + 23 - 60 * (1 - v)], 22, 318, fill=C("#5a9af0"), width=5)))
        f.kam(q, d - g, (180, 330, 1.1), (190, 320, 1.4), .3); f.et("SÜT PROTEİNİ YAKALAR", 180, 480, 150, 330, ac(t, g + .5), MAV)
@B
def s9(f, t, d, k):
    g = k("Yedikten") - .1; h = k("yüz") - .1; a = f.a
    if t < g: goz_buyuk(a, .1 + .2 * (int(t * 3) % 2), 24, .8, yas=.5); s = el_yan(.3); koy(a, s, 120 + 50 * (1 - ease(t / 1.2)), 40); t > .8 and carpi(a, 230, 330, 70); f.kam(t, g, (180, 320, 1.0), (200, 330, 1.25)); f.et("BİBERLİ EL", 180, 480, 260, 340, ac(t, .3), PEM)
    else: a[:] = urfa(); adam(a, "endise", "agiz", dy=6 * math.sin(t * 7)); f.kam(t - g, d - g, (180, 290, 1.0), (180, 250, 1.3), .3, sars_=sars(t - h, 6)); f.et("NEFES DARALIRSA", 180, 440, 200, 330, ac(t, g + .2, h), TUR)
    f.uyari("112'Yİ ARA", t > h)


def sonraki(a): from bolum29 import omuz; omuz(a, 1., 0)
@B
def s10(f, t, d, k): siradaki(f, t, d, k, sonraki, "ÇIKAN OMUZ")


SES = [(1, .8, "isir", 1), (1, 1.4, "alev", 1), (1, "Ama", "pit", 1), (2, "kapsaisin", "fokur", .7), (3, "yakıcı", "cizir", .7), (4, "anahtar", "kilit", 1), (4, "soğukta", "buz", .4), (5, .3, "elektrik", .7), (5, "Beyin", "pit", 1), (6, "Gözün", "damla", .9), (7, .2, "sicra", .7), (8, .3, "yudum", .8), (8, "yakalayıp", "kopus", .3), (9, .9, "pit", 1), (9, "yüz", "agir", .8)]
FON = [(1, 1, "carsi", 1), (6, 6, "carsi", .8), (2, 2, "mutfak", 1), (3, 5, "ugultu", .9), (7, 7, "su", 1.3), (8, 9, "carsi", .8), (10, 10, "kus", 1)]
if __name__ == "__main__": B.calis(SES, FON)
