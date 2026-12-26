from sahne import *
B = Bolum(17, bas={1: .9})
KIKIR = ramp("#8ac8e0")
def kapak(a, x, y, r=0, s=1.): p = sekil(spl([(60, 26), (88, 40), (92, 66), (62, 100), (30, 68), (34, 40)]), 26, ramp("#f4d890"), w=122, h=122); p = don(p, r) if r else p; koy(a, p, x - p.shape[1] / 2, y - p.shape[0] / 2)
def diz(a, t, k=0., y=0., bag=0., sis=0., don_=0., bg=None, et=1):
    """önden diz kesiti; k: kapağın dışa kayması 0..1, bag: iç bağın yırtılması"""
    a[:] = saha() if bg is None else bg; g = 34 * sis; ust(a, sekil(spl([(92, -40), (84, 160), (70 - g, 290), (92 - g * .5, 420), (112, 700), (248, 700), (264, 420), (286 + g, 290), (276, 160), (268, -40)]), 46, TEN)); g *= .7
    ust(a, sekil(spl([(112, -40), (106, 160), (92 - g, 290), (112 - g * .5, 420), (130, 700), (230, 700), (244, 420), (264 + g, 290), (254, 160), (248, -40)]), 30, ramp("#c8485a")))
    tib = [(116, 352), (180, 346), (244, 352), (240, 392), (206, 440), (200, 700), (160, 700), (154, 440), (120, 392)]; tib = [(180 + (x - 180) * (1 - .1 * abs(don_)) + 16 * don_, yy) for x, yy in tib]; ust(a, sekil(spl(tib), 30, KEMIK)); ust(a, sekil(spl([(150, -40), (210, -40), (206, 160), (252, 244), (250, 306), (214, 334), (180, 312), (146, 334), (110, 306), (108, 244), (154, 160)]), 34, KEMIK, [([(180, 210), (180, 306)], 9, 9)]))
    tup(a, spl([(112, 312), (146, 338), (180, 318), (214, 338), (248, 312)], 3, False), 5, C("#8ac8e0")); tup(a, spl([(120, 350), (180, 343), (240, 350)], 3, False), 5, C("#8ac8e0")); X = 180 + 84 * k; Y = 264 + y
    cizgi(a, [(180, 40), (X, Y - 34)], C("#e8d8c0"), 18); cizgi(a, [(X, Y + 34), (180 + 16 * don_, 410)], C("#e8d8c0"), 15)
    if bag < .5: cizgi(a, yolu([(112, 236), ((112 + X - 26) / 2, 244), (X - 28, Y)]), C("#f0a0a8"), int(12 - 6 * k))
    else: [cizgi(a, yolu([p, (p[0] + s * 14, p[1] + 6 * math.sin(t * 6 + i)), (p[0] + s * 26, p[1] + 4 * i - 4)]), C("#f0a0a8"), 4) for s, p in ((1, (112, 236)), (-1, (X - 28, Y))) for i in range(3)]
    kapak(a, X, Y, -16 * k)
@FC(2)
def saha():
    a = avlu().copy(); a[250:] = boya(.45 + .08 * np.sin(XX / 3) * np.sin(YY / 2.3) + .1 * ((XX // 60 + YY // 70) % 2), ramp("#2f9a46"))[250:]
    def c(d): [d.line([x, 60, x, 250], fill=(230, 236, 245), width=1) for x in range(0, 361, 14)]; [d.line([0, y, 360, y], fill=(230, 236, 245), width=1) for y in range(60, 251, 14)]; d.line([0, 250, 360, 250], fill=(255, 255, 255), width=5); d.arc([40, 420, 320, 560], 0, 360, fill=(255, 255, 255), width=5)
    boyar(a, c); return a


@B
def s1(f, t, d, k):
    from bolum09 import futbol; g = k("Dizinden") - .2; z = k("çıktı") - .5
    if t < g: a = f.a; a[:] = saha(); q = ease((t - .5) / .4); adam(a, "rahat" if t < .7 else "saskin", "yana", dx=14 * q, dy=3 * abs(math.sin(t * 7)), ust_renk="#d83a3a"); futbol(a, 70 + 60 * t, 560 - 60 * abs(math.sin(t * 5)), t * 6); f.kam(t, g, (180, 300, 1.0), (190, 330, 1.15)); f.buyuk if False else None
    else: diz(f.a, t, eout((t - z) / .3), bag=0); f.kam(t - g, d - g, (180, 290, 1.0), (195, 280, 1.35), .3, sars_=sars(t - z, 13)); 0 < t - z < .35 and yildiz(f.a, 226, 262, 40 + (t - z) * 150); t > z and yaz(f.h, 180, 100, "ÇIT!" if t < z + .9 else "KAPAK ÇIKTI", (255, 226, 80), 64 if t < z + .9 else 44, True, k=3); yuzkart(f.h, "bak" if t < z else "bagir", y=92 if t < z else 160, z=.5) if t < z else None


@B
def s2(f, t, d, k):
    g = k("Tıpkı") - .2; y = 26 * math.sin(t * 2.6); diz(f.a, t, 0, y); f.kam(t, d, (180, 290, 1.1), (180, 270, 1.35) if t < g else (180, 270, 1.35)); f.et("DİZ KAPAĞI", 90, 120, 180, 250 + y, ac(t, .4, k("olukta") - .2), SARI); f.et("OLUK", 270, 120, 186, 220, ac(t, k("olukta") - .2, g), MAV)
    if t > g: q = ease((t - g) / .4); h = f.a; yy = int(lerp(700, 290, q)); boyar(h, lambda e: (e.rectangle([-5, yy, 365, 1400], fill=C("#2a2446"), outline=(255, 255, 255), width=3), [e.rectangle([i * 30 - (t * 90) % 30, yy + 112, i * 30 + 16 - (t * 90) % 30, yy + 122], fill=C("#8a5a30")) for i in range(14)], e.rectangle([0, yy + 106, 360, yy + 111], fill=C("#c8d0dc")))); T = olcek(tren(), 1.7); koy(h, T, 180 - T.shape[1] / 2 + 60 * math.sin(t * 1.6), yy + 108 - T.shape[0])


@B
def s3(f, t, d, k):
    g = k("yana") - .3; z = k("raydan") - .2; q = ease(t / g); p = .35 * ease((t - g) / .8) + .65 * eout((t - z) / .3); diz(f.a, t, p, don_=-q); a = f.a; boyar(a, lambda e: (e.arc([90, 460, 270, 540], 20, 160, fill=C("#ffe250"), width=7), okk(e, 98, 526, 215, 30))); p > .02 and boyar(a, lambda e: okk(e, 300 + 6 * math.sin(t * 9), 262, 0, 44))
    f.kam(t, d, (180, 360, 1.0), (205, 275, 1.4), sars_=sars(t - z, 11)); 0 < t - z < .3 and yildiz(a, 262, 262, 36 + (t - z) * 140); f.et("BACAK DÖNDÜ", 180, 130, 180, 480, ac(t, .3, g), SARI); f.et("DIŞA KAYDI", 100, 130, 250, 250, ac(t, z + .1), PEM)


@B
def s4(f, t, d, k):
    g = k("yırtılır") - .2; h = k("kanama") - .4; p = 1; q = t - g; diz(f.a, t, .7 + .3 * ease(t / g), bag=float(q > 0)); a = f.a; 0 < q < .3 and yildiz(a, 170, 246, 30 + q * 120, n=9)
    if t > h: damlalar(a, t * .5, 26, lambda i, u: (170 + math.cos(i * 2.4) * 80 * u, 256 + math.sin(i * 2.4) * 60 * u + 20 * u), "#e01a30", 5); yumusak(a, np.clip(1.2 - np.hypot((XX - 170) / 100, (YY - 270) / 80), 0, 1) * .55 * ease((t - h) / 1.2), C("#a00a20"))
    f.kam(t, d, (180, 270, 1.5), (190, 270, 1.2), sars_=sars(q, 10)); f.et("İÇ BAĞ", 90, 130, 170, 246, ac(t, .3, g), SARI); f.et("YIRTILDI", 90, 130, 160, 246, ac(t, g + .1, h), PEM); f.et("İÇ KANAMA", 90, 130, 160, 280, ac(t, h + .1), PEM)


@B
def s5(f, t, d, k):
    q = ease((t - .3) / (d - 1)); diz(f.a, t, 1, bag=1, sis=q); yumusak(f.a, np.clip(1.2 - np.hypot((XX - 180) / 130, (YY - 280) / 110), 0, 1) * .5 * q, C("#d01a3a")); f.kam(t, d, (180, 290, 1.25), (180, 290, 1.02)); yuzkart(f.h, "endise" if t < 1.5 else "sik"); f.et("HIZLA ŞİŞER", 200, 450, 270, 300, ac(t, .5, k("Bacak")), PEM); f.et("DÜZELMEZ", 200, 450, 180, 380, ac(t, k("bükülü") - .1), TUR); f.saat("30 DK" if t > 2 else "%d DK" % (1 + 14 * t), t)


@B
def s6(f, t, d, k):
    g = k("çarpar") - .3; q = t - g; p = 1 - ease(t / g) * .62 if q < 0 else .38 - .38 * ease((q - .5) / .6); diz(f.a, t, p, 16 * (q > 0), bag=1); a = f.a; 0 < q < .3 and yildiz(a, 236, 296, 24 + q * 120, n=9)
    if q > 0: [koy(a, don(sekil([(2, 4), (12, 1), (17, 9), (8, 15)], 5, KIKIR, w=20, h=18), (i * 70 + t * 90) // 15 * 15), 230 + math.cos(i * 1.3 + .4) * 60 * eout(q / 1.4), 300 + math.sin(i * 1.3 + .4) * 44 * eout(q / 1.4)) for i in range(5)]
    f.kam(t, d, (200, 280, 1.2), (215, 296, 1.8), sars_=sars(q, 9)); f.et("KIKIRDAĞA ÇARPAR", 180, 440, 240, 310, ac(t, g - .2, k("Kıkırdaktan")), PEM); f.et("KOPAN PARÇA", 180, 440, 256, 326, ac(t, k("parçalar") - .3), MAV)


@B
def s7(f, t, d, k):
    g = k("Bacağı") - .1; a = f.a; diz(a, t, 1, bag=1, sis=.8)
    if t < g: s = el_yan(.5); koy(a, s, 236 + 12 * math.sin(t * 6), -44); carpi(a, 200, 270, 60)
    else:
        q = ease((t - g) / .6); [ust(a, sekil(spl([(180 + s * lerp(250, 118, q) - 34, 150), (180 + s * lerp(250, 118, q) + 34, 150), (180 + s * lerp(250, 118, q) + 34, 460), (180 + s * lerp(250, 118, q) - 34, 460)], 4), 30, ramp("#6aa0d8"))) for s in (-1, 1)]; q > .95 and [ust(a, sekil([(50, y), (310, y + 4), (310, y + 26), (50, y + 22)], 9, ramp("#f0f0f4"))) for y in (170, 410)]
    f.kam(t, d, (180, 290, 1.0), (180, 300, 1.15)); f.et("ZORLA İTME", 120, 130, 200, 270, ac(t, .3, g), PEM); f.et("SABİT TUT", 180, 480, 180, 420, ac(t, k("destekle") - .1), YESL)


@B
def s8(f, t, d, k):
    g = k("Uyluk") - .1; w = .5 + .5 * math.sin(t * 5); q = ease((t - g) / .8) if t > g else 0; diz(f.a, t, .5 * abs(math.sin(t * 3)) * (1 - q), bag=0); a = f.a
    if t > g: [ust(a, uzuv([(180 + s * 44, -20), (180 + s * (40 + 4 * w), 90), (180 + s * 16, 214)], [22 + 6 * w, 34 + 8 * w, 9], ramp("#e0485a"), [([(180 + s * (36 + i * 8), 0), (180 + s * (28 + i * 5), 170)], 2, 3) for i in range(3)])) for s in (-1, 1)]; [boyar(a, lambda e: okk(e, 180, 210 - 10 * w, -90, 46))]
    f.kam(t, d, (180, 280, 1.2), (180, 210, 1.1)); f.et("YİNE ÇIKABİLİR", 180, 450, 200, 270, ac(t, .5, g), PEM); f.et("GÜÇLÜ UYLUK KASI", 180, 450, 210, 120, ac(t, g + .3), YESL)


@B
def s9(f, t, d, k): g = k("hemen"); diz(f.a, t, 1, bag=1, sis=.9, bg=avlu()); yumusak(f.a, np.clip(1.2 - np.hypot((XX - 180) / 130, (YY - 280) / 110), 0, 1) * .35, C("#d01a3a")); yuzkart(f.h, "sik"); f.kam(t, d, (180, 290, 1.0), (190, 280, 1.25), sars_=sars(t - g, 6)); f.et("KAPAK YANDA", 240, 150, 264, 256, ac(t, .3, k("açamıyorsan") - .3), PEM); f.et("BACAK AÇILMIYOR", 230, 150, 200, 380, ac(t, k("açamıyorsan") - .3, g), TUR); f.uyari("HASTANEYE GİT", t > g)


def sonraki(a): from bolum18 import eklem; eklem(a, 1., 1., 0)
@B
def s10(f, t, d, k): siradaki(f, t, d, k, sonraki, "ÇITLAYAN PARMAK")


SES = [(1, .5, "top", 1), (1, "çıktı", "kemik", 1.1, -.5), (2, "olukta", "pit", 1), (2, "Tıpkı", "tren", .8), (3, "raydan", "kemik", 1, -.2), (4, "yırtılır", "kopus", 1, -.2), (4, "kanama", "fokur", .8), (5, "Bacak", "agir", .6), (6, "çarpar", "darbe", .6, -.3), (6, "parçalar", "pit", 1), (7, .4, "pit", 1), (7, "Bacağı", "kumas", .8), (8, "Uyluk", "kopus", .4), (9, "hemen", "agir", .8)]
FON = [(1, 1, "saha", 1), (2, 4, "ugultu", .9), (5, 5, "saha", .7), (4, 4, "kalp", 1), (6, 6, "ugultu", .9), (7, 8, "saha", .6), (9, 10, "kus", 1)]
if __name__ == "__main__": B.calis(SES, FON)
