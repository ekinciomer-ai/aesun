from sahne import *
B = Bolum(33)
def kum(a, x, y, z=1.): ust(a, sekil([(x - 7 * z, y - 2 * z), (x - 1 * z, y - 7 * z), (x + 7 * z, y - 3 * z), (x + 6 * z, y + 5 * z), (x - 3 * z, y + 7 * z)], max(3, 5 * z), ramp("#d8a84a")))
def kumlu(a, t): goz_buyuk(a, .12 + .5 * (int(t * 4) % 3 == 0), 26, .8, yas=.35); kum(a, 222, 300, 1.4)
@FC(3)
def goz_kesit(mercek=1):
    """yandan göz: pencere (kornea) solda"""
    a = boya(.5 + .05 * np.sin(XX / 13 + 2 * np.sin(YY / 17)), ramp("#e0a088")).copy(); a[:, :112] = (np.clip(karanlik()[:, :112].astype(int) + 14, 0, 255)).astype(np.uint8)
    ust(a, sekil(spl([(112 + 2, 120), (136, 128), (120, 196), (96, 232), (104, 246), (140, 226), (190, 150), (190, 60), (120, 60)]), 20, TEN)); ust(a, sekil(spl([(114, 520), (130, 512), (118, 446), (96, 408), (104, 396), (140, 416), (190, 490), (190, 580), (120, 580)]), 20, TEN))
    ust(a, sekil([(226 + 118 * math.cos(i * .15708), 320 + 118 * math.sin(i * .15708)) for i in range(40)], 60, ramp("#f0f0f8"))); m = np.hypot(XX - 226, YY - 320) < 106; a[m] = boya(.72 - (XX - 226) / 500, ramp("#e8c8b8"))[m]
    p = spl([(140, 238), (100, 270), (84, 320), (100, 370), (140, 402), (134, 360), (130, 320), (134, 280)]); ust(a, sekil(p, 26, ramp("#b8ecff"))); ust(a, uzuv([(140, 250), (146, 292)], [7, 6], ramp("#8a5428"))); ust(a, uzuv([(140, 390), (146, 348)], [7, 6], ramp("#8a5428"))); ust(a, sekil(spl([(152, 272), (170, 320), (152, 368), (138, 320)]), 16, ramp("#d8f0ff"))); return a
def sinirler(a, t, vur=0, n=6): [(cizgi(a, Y, C("#ffd24a"), 3, 2), vur and nabiz(a, Y, (t * 1.6 + i / n) % 1.05, C("#ff3a2a"), 6)) for i in range(n) for Y in [yolu([(94 + 3 * abs(i - 2.5), 278 + i * 17), (128, 262 + i * 24), (220, 215 + i * 42), (330, 300 + i * 8)])]]
def damla_yas(a, t, n=9, g=1.): damlalar(a, t * .8, n, lambda i, u: (290 - 225 * u, 262 + 70 * math.sin(u * 1.57) + (i % 3) * 14 + 50 * u), "#8ad8ff", 7 * g)


@B
def s1(f, t, d, k):
    g = k("Minicik") - .15; a = f.a
    if t < g: a[:] = tarla(); adam(a, "bak" if t < k("Kemal'in") - .2 else "sik"); r = np.random.default_rng(4).uniform(0, 1, (46, 2)); boyar(a, lambda e: [e.line([(p * 420 + t * 520) % 420 - 30, 60 + q * 480, (p * 420 + t * 520) % 420 - 14, 57 + q * 480], fill=C("#f0d890"), width=3) for p, q in r]); f.kam(t, g, (180, 290, 1.0), (190, 200, 1.7), sars_=sars(t - k("kaçtı") + .1, 7)); f.et("KUM", 270, 440, 212, 188, ac(t, k("kum") - .1), SARI)
    else: kumlu(a, t); z = pr(t, k("koca") - .2, k("koca") + .4); z and ust(a, sekil(spl([(222 - 50 * z, 300), (222 - 26 * z, 300 - 46 * z), (222 + 30 * z, 300 - 42 * z), (222 + 54 * z, 304), (222 + 30 * z, 300 + 44 * z), (222 - 34 * z, 300 + 40 * z)]), 30, ramp("#b88a4a"))); f.kam(t - g, d - g, (180, 320, 1.0), (206, 312, 1.45), .3, sars_=sars(t - k("koca"), 9)); f.et("KOCA TAŞ GİBİ", 180, 480, 222, 310, ac(t, k("koca")), PEM)
@B
def s2(f, t, d, k): g = k("Çok") - .1; a = f.a; a[:] = goz_kesit(); yumusak(a, np.clip(1 - np.hypot(XX - 104, YY - 320) / 80, 0, 1) * .4 * (.5 + .5 * math.sin(t * 4)), (255, 255, 255)); t > g and sinirler(a, t, 1); f.kam(t, d, (180, 320, 1.0), (140, 320, 1.6)); f.et("SAYDAM PENCERE", 130, 130, 92, 300, ac(t, .3, k("Adı") - .1), MAV); f.et("KORNEA", 130, 130, 92, 300, ac(t, k("Adı"), g), MAV); f.et("SİNİR DOLU", 180, 480, 112, 340, ac(t, g + .2), SARI)
@B
def s3(f, t, d, k): g = k("göz") - .1; a = f.a; q = eout((t - g) / .18) * (1 - .8 * pr(t, g + .6, g + .9) + .8 * pr(t, g + 1.1, g + 1.3)); goz_buyuk(a, max(0, q), 26, .4); x = lerp(330, 222, ease(t / .6)); q < .5 and kum(a, x, lerp(180, 300, ease(t / .6)), 1.4); 0 < t - .6 < .35 and yildiz(a, 222, 300, 40); f.kam(t, d, (180, 320, 1.1), (190, 316, 1.35), sars_=sars(t - g, 7)); f.et("TEMAS", 180, 480, 222, 304, ac(t, .6, g), PEM); f.et("KAPAK KAPANIR", 180, 480, 180, 380, ac(t, g + .2), YESL)
@B
def s4(f, t, d, k): g = k("Yaş,") - .1; a = f.a; goz_buyuk(a, 0, 26, .5, yas=.3 + .7 * pr(t, .3, g)); q = ease((t - g) / (d - g - .2)) if t > g else 0; ust(a, sekil(spl([(262, 212), (306, 196), (338, 220), (330, 252), (296, 248), (268, 238)]), 18, ramp("#f0a0b0"))); damla_yas(a, t, 10); kum(a, lerp(222, 44, q), lerp(300, 338, q), 1.4); f.kam(t, d, (210, 290, 1.25), (150, 330, 1.35)); f.et("GÖZYAŞI BEZİ", 200, 130, 300, 226, ac(t, .3, g), MAV); f.et("KÖŞEYE SÜRÜKLER", 150, 480, lerp(222, 44, q), 340, ac(t, g + .2), YESL)
def cizik(a, q=1., c="#ff4a3a", L=((150, 290, 214, 352), (168, 276, 236, 330), (146, 322, 190, 366))): q > 0 and boyar(a, lambda e: [e.line([x0, y0, lerp(x0, x1, q), lerp(y0, y1, q)], fill=C(c), width=5) for x0, y0, x1, y1 in L])
@B
def s5(f, t, d, k):
    g = k("Her") - .1; a = f.a
    if t < g: goz_buyuk(a, .0, 26, .8, yas=.3); w = 26 * math.sin(t * 13); cizik(a, pr(t, .4, g - .2)); kum(a, 190 + w, 312 + w * .5, 1.4); ust(a, parmak_ust()[:, :, :]) if 0 else koy(a, el_yan(.2), 120 + w, 20 + w * .5); f.kam(t, g, (180, 320, 1.0), (185, 320, 1.4), sars_=(1.5 * math.sin(t * 26), 0)); f.et("OVMA!", 90, 130, 190, 312, ac(t, .3), PEM)
    else: q = max(0, math.sin((t - g) * 7)) ** 3; goz_buyuk(a, q, 26, 1., yas=.4); q < .5 and cizik(a); f.kam(t - g, d - g, (185, 320, 1.4), (185, 320, 1.2), .3, sars_=(2 * q * math.sin(t * 60), 0)); f.et("ÇİZİK", 180, 480, 190, 330, ac(t, g + .3), PEM); yuzkart(f.h, "sik" if q > .3 else "endise")
def musluk(a, t, x=170, y=170): ust(a, uzuv([(370, y - 40), (x + 40, y - 44), (x, y - 30), (x, y)], [16, 15, 14, 13], ramp("#c8d4e0"))); boyar(a, lambda e: e.rectangle([x - 8, y + 10, x + 8, 640], fill=C("#7ad0f8"))); [boyar(a, lambda e: e.line([x - 5 + i * 5, y + 12 + (t * 500 + i * 90) % 420, x - 5 + i * 5, y + 44 + (t * 500 + i * 90) % 420], fill=(240, 252, 255), width=3)) for i in range(3)]
@B
def s6(f, t, d, k):
    g = k("gözü") - .1; h = k("Sonra") - .1; a = f.a
    if t < g: a[:] = mutfak(); musluk(a, t); s = olcek(el_yan(.3), .8); koy(a, s, 40 + 7 * math.sin(t * 9), 130); koy(a, s[:, ::-1], 14 - 7 * math.sin(t * 9), 170); [top(a, 130 + (i * 37) % 110, 370 + (i * 23) % 60 + 4 * math.sin(t * 5 + i), 6 + i % 4, (240, 250, 255), .85) for i in range(12)]; f.kam(t, g, (180, 330, 1.05), (175, 370, 1.4)); f.et("ÖNCE ELLERİNİ YIKA", 180, 130, 170, 380, ac(t, .3), YESL)
    elif t < h: goz_buyuk(a, .05, 26, .6, yas=1); u = pr(t, g + .3, h - .2); [boyar(a, lambda e: e.line(spl([(370, 120 + j * 9), (280, 210 + j * 11), (180, 300 + j * 8), (60, 380 + j * 9), (-10, 480 + j * 9)], 8, False), fill=C(("#7ad0f8", "#c8f0ff")[(j + int(t * 9)) % 2]), width=9)) for j in range(6)]; kum(a, lerp(222, -20, u), lerp(300, 460, u), 1.4); f.kam(t - g, h - g, (180, 320, 1.0), (170, 330, 1.25), .3); f.et("TEMİZ SU", 90, 130, 250, 250, ac(t, g + .2), MAV)
    else: goz_buyuk(a, max(0, math.sin((t - h) * 9)) ** 2, 26, .2, yas=.3); f.kam(t - h, d - h, (180, 320, 1.1), (180, 320, 1.25), .3); f.et("BOLCA KIRP", 180, 480, 180, 330, ac(t, h + .1), YESL)
@B
def s7(f, t, d, k):
    """pencere yüzeyi: hücreler kayıp çiziği kapatır"""
    a = f.a; a[:] = boya(.8 - YY / 1500, ramp("#a8e0f8")); q = YY > 420; a[q] = boya(.6 + .05 * np.sin(YY / 5 + np.sin(XX / 21)), ramp("#8ac0e8"))[q]; u = ease((t - .5) / (k("Çoğu") - .4)); ara = 116 * (1 - u)
    for r in range(3):
        for s in (-1, 1):
            for i in range(5): x = 180 + s * (ara / 2 + 24 + i * 46 + (r % 2) * 6); y = 396 - r * 40; ust(a, sekil(spl([(x - 22, y - 16), (x + 22, y - 16), (x + 22, y + 18), (x - 22, y + 18)], 5), 14, ramp("#7ab8f0" if i else "#5ae0b0"))); top(a, x, y, 6, C("#5a4aa8"))
            if ara > 4 and r == 1: x = 180 + s * (ara / 2 + 24); boyar(a, lambda e: okk(e, x - s * 4, 280, 180 if s > 0 else 0, 34))
    f.kam(t, d, (180, 360, 1.05), (180, 356, 1.4)); f.et("ÇİZİK", 180, 130, 180, 380, ac(t, .2, k("hızlı") + .3), PEM); f.et("HÜCRELER KAPATIR", 180, 130, 180, 356, ac(t, k("hızlı") + .3, k("Çoğu") - .1), YESL); t > k("Çoğu") - .1 and yaz(f.h, 180, 100, "1-2 GÜN", (154, 255, 176), 54, True, k=3)
@B
def s8(f, t, d, k): g = k("Gözü") - .1; a = f.a; a[:] = avlu(); adam(a, "sik" if t < g else "endise"); q = ease((t - g) / .5) if t > g else 0; t < g and (cizgi(a, [(212, 190), (246, 172)], C("#8a5a2a"), 5), koy(a, olcek(el_yan(.7), .7), 214, 0), carpi(a, 250, 200, 54 * eout((t - .6) / .3) + 1)); q and (ust(a, sekil(spl([(208, 166 - 60 * (1 - q)), (242, 190 - 60 * (1 - q)), (208, 218 - 60 * (1 - q)), (176, 190 - 60 * (1 - q))]), 24, ramp("#f4f0e4"))), cizgi(a, yolu([(118, 150), (184, 178 - 60 * (1 - q))]), C("#f4f0e4"), 4)); f.kam(t, d, (180, 270, 1.1), (195, 210, 1.7)); f.et("ÇIKARMA", 180, 440, 226, 190, ac(t, .5, g), PEM); f.et("KAPAT, BASTIRMA", 180, 440, 210, 200, ac(t, g + .3), YESL)
@B
def s9(f, t, d, k): g = k("hemen") - .1; a = f.a; a[:] = avlu(); adam(a, "bak"); q = .5 + .5 * math.sin(t * 1.6); b = Image.fromarray(a); n = 6 + int(14 * q); s = np.asarray(b.resize((W // n, H // n), Image.BOX).resize((W, H), Image.BILINEAR)); t < g and a.__setitem__(slice(None), s); t >= g and (adam(a, "endise"), tabela(a, 264, 64)); f.kam(t, d, (180, 290, 1.0), (180, 250, 1.25), sars_=sars(t - g, 6)); f.et("BULANIK GÖRME", 180, 130, 180, 200, ac(t, .2, g), TUR); f.uyari("GÖZ DOKTORUNA GİT", t > g)


def sonraki(a): from bolum34 import telefonda; telefonda(a, 0)
@B
def s10(f, t, d, k): siradaki(f, t, d, k, sonraki, "EKRAN VE GÖZ")


SES = [(1, "kaçtı", "pit", 1), (1, "koca", "agir", 1), (2, .4, "cam", .4), (2, "Çok", "elektrik", .6), (3, .6, "pit", 1), (3, "göz", "kapi", .4), (4, .4, "damla", 1), (4, "Yaş,", "su_akis", .6), (5, .4, "kumas", .8), (5, "Her", "agir", .5), (6, .2, "su_akis", 1), (6, "gözü", "sicra", .6), (6, "Sonra", "pit", .9), (7, "hızlı", "fokur", .9), (8, .6, "pit", 1), (8, "Gözü", "kumas", .8), (9, "hemen", "agir", .8)]
FON = [(1, 1, "ruzgar", 1.4), (2, 5, "ugultu", .9), (6, 6, "mutfak", 1), (7, 7, "ugultu", .9), (8, 9, "ruzgar", .7), (10, 10, "gece", .8)]
if __name__ == "__main__": B.calis(SES, FON)
