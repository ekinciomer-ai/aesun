from sahne import *
B = Bolum(27, bas={1: .5})
MIN = ramp("#e8eef6")
@FC(2)
def agiz_ici(): a = boya(.3 + .08 * np.sin(XX / 17 + np.sin(YY / 13)), ramp("#8a2a3e")); q = YY > 430 - 10 * np.sin(XX / 57.); a[q] = boya(.62 + .06 * np.sin(XX / 7) * np.sin(YY / 6) - (YY - 430) / 700, ramp("#e8808e"))[q]; e = np.abs(YY - 430 + 10 * np.sin(XX / 57.)) < 1.8; a[e] = INK; return a
DM = [(180, 214), (128, 184), (88, 196), (70, 250), (78, 330), (94, 410), (104, 520), (130, 600), (156, 560), (180, 480), (204, 560), (230, 600), (256, 520), (266, 410), (282, 330), (290, 250), (272, 196), (232, 184)]
def _ic(k, y0=0): return [(180 + (x - 180) * k, y0 + 330 + (y - 330) * (k * .96 + .02)) for x, y in DM]
def dis(a, t, leke=0., delik=0., plak=0., bg=None):
    """azı dişi kesiti: mine, sarı kat, sinir odası; delik 0..1 üstten sinire iner"""
    a[:] = agiz_ici() if bg is None else bg
    for s in (-1, 1): ust(a, sekil(spl([(180 + s * (120 + 0), 236), (180 + s * 160, 196), (180 + s * 230, 210), (180 + s * 240, 460), (180 + s * 128, 460), (180 + s * 116, 330)]), 40, MIN))
    q = (YY > 440) & (YY < 470); ust(a, sekil(spl(DM), 40, MIN)); ust(a, sekil(spl(_ic(.76, 8)), 30, ramp("#f0d080"), blur=1.5)); P = [(180, 300), (152, 282), (136, 312), (146, 370), (136, 520), (146, 540), (164, 420), (180, 380), (196, 420), (214, 540), (224, 520), (214, 370), (224, 312), (208, 282)]; ust(a, sekil(spl(P), 16, ramp("#e0405a"))); cizgi(a, yolu([(142, 600), (148, 470), (160, 350), (172, 316)]), C("#ffd24a"), 4, 2); cizgi(a, yolu([(218, 600), (212, 470), (200, 350), (188, 316)]), C("#4a86e8"), 3, 2)
    g = (YY > 436 - 12 * np.cos((XX - 180) / 26.)) & ~pmask(spl(DM)); a[g] = boya(.62 + .06 * np.sin(XX / 7) * np.sin(YY / 6) - (YY - 430) / 700, ramp("#e8808e"))[g]
    if leke: m = pmask(spl(DM)) & ~pmask(spl(_ic(.76, 8))); yumusak(a, np.clip(1.4 - np.hypot((XX - 176) / (18 + 20 * leke), (YY - 206) / 26), 0, 1) * m * .95 * leke, (255, 255, 255)); e = m & (np.abs(np.hypot((XX - 176) / (18 + 20 * leke), (YY - 206) / 26) - 1) < .07); leke > .4 and a.__setitem__(e, C("#c8b89a"))
    if delik: d_ = 206 + 96 * delik; w = 9 + 34 * delik; m = pmask(spl([(176 - w * .7, 190), (176 + w * .7, 190), (176 + w, lerp(200, d_, .55)), (176 + w * .4, d_), (176 - w * .4, d_), (176 - w, lerp(200, d_, .5))])) & (YY > 180); a[m] = boya(.3 + .1 * np.sin(XX / 5) * np.sin(YY / 4), ramp("#4a2a1a"))[m]; e = binary_dilation(m, iterations=3) & ~m & pmask(spl(DM)); a[e] = C("#8a5a2a")
    if plak: m = binary_dilation(pmask(spl(DM)), iterations=int(12 * plak)) & ~pmask(spl(DM)) & (YY < 330); a[m] = boya(.6 + .15 * np.sin(XX / 6 + t) * np.sin(YY / 5), ramp("#e8d87a"))[m]
def mk(a, i, x, y, t): hucre(a, mikrop(int(t * 8 + i) % 12, ("#7ac83a", "#c85ad0", "#e8a02a")[i % 3]), x, y)
def ustte(i, n, t): x = 90 + 180 * i / max(1, n - 1); return x, 180 + 18 * math.sin((x - 90) / 180 * 3.14) - 4 * abs(math.sin(t * 5 + i))
def seker(a, x, y, r=11): ust(a, sekil([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], 6, ramp("#f8f4ff")))
def dis_yaz(a, t): dis(a, t, .6, .5, .6); [mk(a, i, *ustte(i, 6, t), t) for i in range(6)]
def yatakta(a, t, ifade="baygin"): a[:] = gece(); ust(a, sekil(spl([(30, 130), (330, 130), (350, 300), (10, 300)], 5), 40, ramp("#f0f0fa"))); koy(a, kafa(ifade), 0, 10 + 2 * math.sin(t * 2)); ust(a, sekil([(-20, 296 + 3 * math.sin(t * 2)), (380, 296 + 3 * math.sin(t * 2)), (380, 700), (-20, 700)], 50, ramp("#4a62b8"), [([(-10, 350 + i * 60), (370, 350 + i * 60)], 5, 5) for i in range(5)])); [yaz(a, 250 + int(22 * u), 150 - int(90 * u), "Z", (220, 230, 255), 32 + 8 * (u > .5)) for u in [(t * .5) % 1, (t * .5 + .5) % 1]]


@B
def s1(f, t, d, k):
    g = k("yattı") - .8; z = k("Ağzında") - .1; a = f.a
    if t < g: a[:] = mutfak(); adam(a, "rahat", "agiz", dy=3 * abs(math.sin(t * 8))); b = lambda x, y: (ust(a, sekil([(x - 26, y), (x, y - 15), (x + 26, y), (x, y + 15)], 10, ramp("#d8902a"), [([(x - 14, y - 2), (x + 10, y - 9)], 2, 3)])), top(a, x, y - 3, 6, C("#5aa83a"))); t < 1.4 and b(224, 244); [b(100 + i * 54, 560 + 6 * (i % 2)) for i in range(4)]; f.kam(t, g, (180, 280, 1.0), (185, 240, 1.3)); f.et("BAKLAVA", 270, 440, 224, 250, ac(t, .3), SARI)
    elif t < z: yatakta(a, t); f.kam(t - g, z - g, (180, 280, 1.0), (180, 250, 1.3), .3); f.saat("23.30", t)
    else: dis(a, t, 0, 0, .8); [mk(a, i, *ustte(i, 7, t), t) for i in range(7)]; f.kam(t - z, d - z, (180, 300, 1.05), (180, 200, 1.7), .4); yaz(f.h, 180, 96, "GECE VARDİYASI", SARI, 44, True, k=3)


@B
def s2(f, t, d, k): dis(f.a, t, 0, 0, .3 + .7 * ease(t / 1.2)); g = k("İçinde") - .2; t > g and [mk(f.a, i, *(lambda x, y: (x, y - 14 * (i % 2)))(*ustte(i, 11, t)), t) for i in range(int(11 * pr(t, g, g + 1)))]; f.kam(t, d, (180, 280, 1.1), (180, 200, 2.0)); f.et("YAPIŞKAN TABAKA", 180, 440, 230, 178, ac(t, .5, g), SARI); f.et("MİLYONLARCA BAKTERİ", 180, 440, 180, 186, ac(t, g + .3), YESL)
@B
def s3(f, t, d, k):
    g = k("asit") - .3; dis(f.a, t, 0, 0, .7); a = f.a
    for i in range(6): x, y = ustte(i, 6, t); mk(a, i, x, y, t); r = 11 * (1 - ease((t - .3 - i * .12) / 1.2)); r > 2 and seker(a, x + 6, y - 34, r)
    t > g and damlalar(a, t * .9, 18, lambda i, u: (96 + (i * 31) % 170, 196 + 44 * u), "#b8f03a", 4.5); f.kam(t, d, (180, 210, 1.5), (180, 205, 1.95)); f.et("ŞEKER", 90, 440, 120, 160, ac(t, .2, g), (255, 255, 255)); f.et("ASİT", 180, 440, 180, 220, ac(t, g), C("#c8ff5a"))
def mineral(a, x, y): ust(a, sekil([(x, y - 8), (x + 7, y), (x, y + 8), (x - 7, y)], 4, ramp("#8ad8f8")))
@B
def s4(f, t, d, k): g = k("Önce") - .2; q = ease((t - g) / 1.2); dis(f.a, t, q, 0, .5); a = f.a; [mk(a, i, *ustte(i, 5, t), t) for i in range(5)]; damlalar(a, t * .9, 10, lambda i, u: (110 + (i * 31) % 140, 190 + 30 * u), "#b8f03a", 4); [mineral(a, 176 + (i - 4) * 15 + (i - 4) * 14 * u, 212 - 120 * u) for i in range(9) for u in [(t * .6 + i / 9) % 1]]; f.kam(t, d, (180, 220, 1.4), (178, 205, 2.1)); f.et("MİNERAL SÖKÜLÜR", 180, 440, 160, 190, ac(t, .5, g), C("#a8e8ff")); f.et("BEYAZ LEKE", 180, 440, 176, 208, ac(t, g + .2), (255, 255, 255))
@B
def s5(f, t, d, k): q = pr(t, k("koyabilir") - .4, d - .6); dis(f.a, t, 1 - .95 * q, 0, .1); a = f.a; damlalar(a, t * .5, 26, lambda i, u: ((i * 47) % 360, 60 + 150 * u), "#a8e2ff", 6); [mineral(a, 176 + (i - 4) * (15 + 14 * (1 - u)), 90 + 122 * u) for i in range(9) for u in [(t * .6 + i / 9) % 1]]; f.kam(t, d, (178, 205, 2.0), (180, 230, 1.35)); f.et("TÜKÜRÜK", 90, 440, 110, 130, ac(t, .3, k("diş") - .1), MAV); f.et("DİŞ KENDİNİ ONARIR", 180, 440, 176, 206, ac(t, k("diş")), YESL)
@B
def s6(f, t, d, k):
    g = k("Şeker") - .1; a = f.a
    if t < g: yatakta(a, t); f.kam(t, g, (180, 260, 1.0), (180, 250, 1.35)); cubuk(f.h, 60, 92, 240, .9 - .7 * pr(t, .5, g - .2), "TÜKÜRÜK", "#6ad0ff")
    else: dis(a, t, 1, .12 * ease((t - g) / 2), 1); [mk(a, i, *(lambda x, y: (x, y - 16 * (i % 2) - 10 * abs(math.sin(t * 7 + i))))(*ustte(i, 12, t)), t) for i in range(12)]; [seker(a, 100 + i * 54, 120 + 20 * math.sin(t * 3 + i), 10) for i in range(4)]; f.kam(t - g, d - g, (180, 240, 1.2), (180, 195, 1.8), .3); f.et("BAKTERİ KAZANDI", 180, 440, 180, 180, ac(t, k("bakteriler") - .1), PEM)


@B
def s7(f, t, d, k):
    g = k("Soğuk") - .1; q = ease((t - .2) / 1.8); dis(f.a, t, 1, .12 + .42 * q, .5); a = f.a; damlalar(a, t * .8, 8, lambda i, u: (164 + (i * 9) % 26, 200 + 50 * u), "#b8f03a", 4)
    if t > g: damlalar(a, t * 1.1, 30, lambda i, u: ((i * 41) % 360, 40 + 220 * u), "#8ae0ff", 7); simsek(a, (176, 256), (172, 330), t); simsek(a, (172, 330), (142, 620), t + .3); yuzkart(f.h, "sik")
    f.kam(t, d, (180, 230, 1.7), (180, 280, 1.2), sars_=sars(t - g, 8)); f.et("MİNE DELİNDİ", 200, 450, 178, 214, ac(t, .3, k("yumuşak") - .2), PEM); f.et("YUMUŞAK KAT", 200, 450, 120, 280, ac(t, k("yumuşak") - .1, g), SARI); f.et("SOĞUK SIZLATIR", 210, 450, 176, 256, ac(t, g + .2), MAV)
@B
def s8(f, t, d, k): g = k("Açılan") - .1; b = max(0, math.sin(t * 7)) ** 2; dis(f.a, t, 1, .54 + .46 * ease(t / 1.2), .4); a = f.a; yumusak(a, np.clip(1.2 - np.hypot((XX - 180) / (60 + 40 * b), (YY - 350) / (90 + 50 * b)), 0, 1) * (.3 + .5 * b), C("#ff1a2a")); [mk(a, i, 166 + (i % 3) * 12, 250 + i * 12, t) for i in range(5)]; f.kam(t, d, (180, 300, 1.4), (180, 270, 1.6) if t < g else (180, 270, 1.6), sars_=(0, 4 * b)); f.et("ZONKLAMA", 180, 450, 180, 340, ac(t, k("zonklama") - .2, g), PEM); f.et("KENDİ KAPANMAZ", 180, 450, 176, 240, ac(t, g + .1), TUR); yuzkart(f.h, "bagir" if b > .4 else "sik")


@B
def s9(f, t, d, k): g = k("hemen") - .1; q = ease((t - .2) / 1.); a = f.a; a[:] = avlu(); adam(a, "sik"); ust(a, sekil(spl([(210, 206), (238 + 14 * q, 196), (250 + 20 * q, 226), (236 + 16 * q, 254), (208, 250)]), 22, TEN, kon=C("#b86a48"))); yumusak(a, np.clip(1.2 - np.hypot((XX - 236) / 44, (YY - 226) / 46), 0, 1) * (.5 + .12 * math.sin(t * 7)) * q, C("#ff2a2a")); t > k("ateşin") - .3 and yumusak(a, np.clip(1.1 - np.hypot((XX - 180) / 90, (YY - 150) / 70), 0, 1) * .3, C("#ff4a1a")); f.kam(t, d, (180, 280, 1.0), (190, 220, 1.5), sars_=sars(t - g, 6)); f.et("YÜZ ŞİŞTİ", 270, 440, 248, 240, ac(t, .5, k("ateşin") - .2), PEM); f.et("ATEŞ", 270, 440, 200, 130, ac(t, k("ateşin") - .2, g), TUR); f.uyari("DİŞ HEKİMİNE GİT", t > g)


def sonraki(a): from bolum28 import yakan; yakan(a, 0)
@B
def s10(f, t, d, k): siradaki(f, t, d, k, sonraki, "ACI BİBER")


SES = [(1, .2, "isir", .8), (1, "yattı", "pit", .8), (1, "Ağzında", "fokur", .8), (2, "İçinde", "fokur", 1), (3, .5, "isir", .8), (3, "asit", "cizir", .5), (4, "söker", "kopus", .3), (4, "Önce", "pit", 1), (5, "koyabilir", "damla", .9), (6, "bakteriler", "agir", .7), (7, .3, "kemik", .6), (7, "Soğuk", "elektrik", .9), (8, "zonklama", "agir", 1), (8, "Açılan", "pit", 1), (9, "hemen", "agir", .8)]
FON = [(1, 1, "mutfak", 1), (2, 5, "ugultu", .9), (6, 6, "gece", 1), (7, 8, "ugultu", .9), (8, 8, "kalp", 1.3), (9, 9, "kus", 1), (10, 10, "ates", .6)]
if __name__ == "__main__": B.calis(SES, FON)
