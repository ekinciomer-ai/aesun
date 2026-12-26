from sahne import *
B = Bolum(35, bas={1: .6})
BL = [((226, 316), (214, 400)), ((232, 330), (238, 442)), ((222, 322), (190, 404))]
def bilek(a, t, don_=0., kop=0., sis=0., mor=0., bg=None, sin_=0):
    """arkadan bilek kesiti; don_: ayağın içe dönmesi; dış taraf sağda"""
    a[:] = avlu() if bg is None else bg; u = math.radians(26 * don_); cx, cy = 180, 380; R = lambda p: [(cx + (x - cx) * math.cos(u) - (y - cy) * math.sin(u), cy + (x - cx) * math.sin(u) + (y - cy) * math.cos(u)) for x, y in p]; S = 34 * sis
    ust(a, sekil(spl(R([(126, 370), (118, 440), (112, 520), (140, 556), (220, 556), (252, 520), (250 + S, 440), (250 + S, 380), (180, 340)]), 8), 40, TEN)); ust(a, sekil(spl([(96, -30), (264, -30), (258, 160), (248 + S * .4, 260), (256 + S, 350), (244 + S * .7, 404), (120, 404), (110, 340), (114, 240), (100, 120)], 8), 44, TEN)); ust(a, sekil(spl([(112, -30), (248, -30), (242, 160), (232, 260), (238 + S * .8, 350), (228 + S * .6, 398), (134, 398), (126, 340), (128, 240), (116, 120)], 8), 34, ramp("#c8485a"))); ust(a, sekil(spl(R([(140, 372), (134, 440), (130, 510), (150, 538), (212, 538), (236, 510), (236 + S * .6, 440), (234 + S * .6, 384)]), 8), 34, ramp("#c8485a")))
    ust(a, uzuv(R([(182, 452), (180, 508)]), [34, 30], KEMIK)); ust(a, sekil(spl(R([(142, 366), (180, 354), (216, 366), (222, 398), (204, 420), (158, 420), (140, 398)])), 24, ramp("#eadcb0"))); ust(a, uzuv([(160, -20), (160, 260), (156, 326)], [24, 23, 34], KEMIK)); ust(a, uzuv([(136, 330), (134, 372)], [13, 10], KEMIK)); ust(a, uzuv([(222, -20), (222, 250), (228, 340), (228, 366)], [12, 12, 15, 11], KEMIK))
    for i, (p, q) in enumerate(BL):
        q = R([q])[0]; ko = kop * (1.4 - .4 * i)
        if ko < .95: g = 1 - min(1, don_) * .5; cizgi(a, yolu([p, ((p[0] + q[0]) / 2 + 7 * g, (p[1] + q[1]) / 2), q]), C("#fff0e0" if not don_ else "#ffd0b0"), max(4, int(13 * g * (1 - ko * .5)))); ko > .2 and [cizgi(a, [((p[0] + q[0]) / 2, (p[1] + q[1]) / 2 - 6 + j * 6), ((p[0] + q[0]) / 2 + 16, (p[1] + q[1]) / 2 - 12 + j * 9)], C("#ffd0b0"), 3, 2) for j in range(3)]
        else: [cizgi(a, yolu([w, (w[0] + 8 + 5 * math.sin(t * 5 + j), w[1] + s * 14), (w[0] + 14 + j * 5 - 5, w[1] + s * (24 + 4 * math.sin(t * 6 + j)))]), C("#ffc8b0"), 4) for w, s in ((p, 1), (q, -1)) for j in range(3)]
    if mor: yumusak(a, np.clip(1.3 - np.hypot((XX - 240 - S * .5) / 60, (YY - 390) / 84), 0, 1) * .62 * mor, C("#5a2a8a"))
    if sin_: Y = yolu([(232, 400), (206, 330), (194, 200), (190, -20)]); cizgi(a, Y, C("#ffd24a"), 5); [nabiz(a, Y, (t * 1.3 + i / 3) % 1.05, C("#ff3a2a"), 9) for i in range(3)]
def kan(a, t, q, n=26): damlalar(a, t * .6, int(n * q) + 1, lambda i, u: (226 + math.cos(i * 2.4) * 62 * u, 380 + math.sin(i * 2.4) * 74 * u), "#d8203a", 6)


@FC(1)
def kaldirim():
    a = avlu().copy(); q = YY > 430; a[q] = boya(.4 + .04 * np.sin(XX / 5) * np.sin(YY / 4), ramp("#5a5e6a"))[q]; ust(a, sekil([(-20, 380), (170, 380), (170, 470), (-20, 470)], 12, ramp("#b8b0a4"))); return a
@B
def s1(f, t, d, k):
    g = k("Bir") - .1; h = k("Kemik") - .1; a = f.a
    if t < g: q = ease((t - .3) / .6); z = t > .9; a[:] = kaldirim(); s = tam_boy("bak" if not z else "bagir", .8 * math.sin(t * 7) * (not z)); s = olcek(s, .72); s = don(s, -14 * eout((t - .9) / .3)) if z else s; koy(a, s, lerp(20, 130, q), lerp(28, 122, q)); 0 < t - .95 < .4 and yildiz(a, 236, 470, 34 + (t - .95) * 80); f.kam(t, g, (180, 320, 1.0), (210, 420, 1.5), sars_=sars(t - .95, 12)); f.et("BURKULDU", 90, 130, 236, 465, ac(t, 1.1), PEM)
    elif t < h: a[:] = avlu(); s = bacak(0, int(4 * pr(t, g, g + 1)) * 8); koy(a, s); yumusak(a, np.clip(1.2 - np.hypot((XX - 190) / 60, (YY - 480) / 60), 0, 1) * .5, C("#ff2a2a")); f.kam(t - g, h - g, (190, 400, 1.2), (195, 460, 1.6), .3); f.et("ŞİŞTİ", 90, 130, 200, 470, ac(t, g + .2), PEM)
    else: bilek(a, t, .3 * math.sin(t * 2)); f.kam(t - h, d - h, (180, 340, 1.0), (190, 360, 1.5), .3); f.et("KEMİK Mİ?", 90, 130, 226, 320, ac(t, h + .1), SARI); f.et("BAĞ MI?", 280, 130, 236, 400, ac(t, k("bağ") - .1), MAV)
@B
def s2(f, t, d, k): a = f.a; bilek(a, t, .12 * math.sin(t * 2.4)); yumusak(a, np.clip(1 - np.hypot((XX - 224) / 44, (YY - 370) / 70), 0, 1) * .4 * (.5 + .5 * math.sin(t * 6)), C("#a8ffd0")); f.kam(t, d, (180, 330, 1.0), (215, 370, 2.0)); f.et("DIŞ BAĞLAR", 180, 480, 232, 390, ac(t, k("sağlam") - .3), YESL); f.et("KEMİK", 90, 130, 160, 300, ac(t, .4, k("sağlam") - .3), (255, 255, 255))
@B
def s3(f, t, d, k): g = k("Dıştaki") - .1; q = ease((t - .3) / 1.) * (.6 + .4 * ease((t - g) / .8)); a = f.a; bilek(a, t, q); t > .4 and boyar(a, lambda e: okk(e, 90, 500 - 60 * q, 230, 50)); f.kam(t, d, (180, 350, 1.0), (215, 370, 1.75), sars_=((1.5 * math.sin(t * 50)) if t > g else 0, 0)); f.et("İÇE DÖNDÜ", 90, 130, 130, 470, ac(t, .5, g), SARI); f.et("HALAT GİBİ GERİLDİ", 180, 130, 230, 380, ac(t, g + .2), TUR)
@B
def s4(f, t, d, k): g = k("Ağırsa") - .1; z = k("kopar") - .25; q = .42 * ease(t / .8) if t < z else 1.; a = f.a; bilek(a, t, .9 if t < z else .6, q); (0 < t - z < .35) and yildiz(a, 230, 380, 40 + (t - z) * 160); f.kam(t, d, (215, 370, 1.5), (218, 375, 2.0), sars_=sars(t - z, 13)); f.et("BİRKAÇ LİF", 180, 130, 236, 385, ac(t, .3, g), SARI); f.et("TAMAMEN KOPTU", 180, 130, 230, 385, ac(t, z + .1), PEM)
@B
def s5(f, t, d, k): g = k("Bilek") - .1; a = f.a; q = pr(t, .2, g + .6); bilek(a, t, .1, 1., q, pr(t, g + .5, d - .3)); kan(a, t, 1); f.kam(t, d, (215, 375, 1.7), (195, 350, 1.15)); f.et("KAN VE SIVI", 90, 130, 226, 380, ac(t, .3, g), PEM); f.et("ŞİŞLİK", 90, 130, 262, 380, ac(t, g, k("morarır") - .1), TUR); f.et("MORLUK", 90, 130, 250, 400, ac(t, k("morarır") - .1), C("#c8a0ff"))
@B
def s6(f, t, d, k): g = k("Böylece") - .1; a = f.a; bilek(a, t, .1, 1., 1, .8, sin_=1); f.kam(t, d, (205, 380, 1.5), (190, 320, 1.0)); f.et("ACI SİNYALİ", 90, 130, 194, 220, ac(t, .3, g), SARI); t > g and (boyar(f.h, lambda e: e.rounded_rectangle([46, 88, 314, 146], 12, fill=(255, 255, 255), outline=INK, width=4)), yaz(f.h, 180, 98, "\"ÜSTÜNE BASMA!\"", C("#c81a1a"), 38, True, kon=None)); t > g and yuzkart(f.h, "sik", y=160)
@B
def s7(f, t, d, k):
    a = f.a; a[:] = (avlu() * .5).astype(np.uint8)
    def otur(x, y): s = olcek(kafa("rahat"), .42); koy(a, s, x - 75, y - 88)
    def buz(x, y): ust(a, sekil(spl([(x - 40, y - 24), (x + 40, y - 24), (x + 44, y + 30), (x - 44, y + 30)], 5), 20, ramp("#6ac0f8"))); [ust(a, sekil([(x + i * 22 - 8, y - 6), (x + i * 22 + 8, y - 6), (x + i * 22 + 8, y + 10), (x + i * 22 - 8, y + 10)], 6, ramp("#e0f8ff"))) for i in (-1, 0, 1)]
    def sar(x, y): s = olcek(bacak(0)[330:580, 110:330], .42); koy(a, s, x - 40, y - 52); [cizgi(a, [(x - 28, y - 34 + i * 13), (x + 6, y - 26 + i * 13)], C("#f8f0e0"), 9, 3) for i in range(5)]
    def yukari(x, y): ust(a, sekil(spl([(x - 10, y + 14), (x + 56, y + 14), (x + 56, y + 44), (x - 10, y + 44)], 5), 14, ramp("#f0f0fa"))); s = olcek(don(bacak(0)[200:580, 90:330], 90), .28); koy(a, s, x - 60, y - 40); boyar(a, lambda e: okk(e, x + 40, y - 34 - 5 * math.sin(t * 7), 270, 28))
    for i, (w, ad, c) in enumerate((("dinlen", "DİNLEN", otur), ("soğuk", "SOĞUK", buz), ("sar", "SAR", sar), ("bacağını", "YUKARI", yukari))):
        q = eout((t - k(w) + .3) / .4)
        if q > 0: x = 98 + (i % 2) * 164; y = 230 + (i // 2) * 170 + 60 * (1 - q); boyar(a, lambda e: e.rounded_rectangle([x - 76, y - 76, x + 76, y + 80], 12, fill=C("#26204a"), outline=(255, 255, 255), width=3)); c(x, y - 14); yaz(a, x, y + 44, ad, (255, 226, 110), 32, True)
    f.kam(t, d, (180, 310, 1.0), (180, 310, 1.05))
@B
def s8(f, t, d, k): g = k("Zayıf") - .1; a = f.a; w = math.sin(t * 3) * (1 if t < g else 1.8); a[:] = avlu(); ust(a, sekil([(90, 540), (270, 540), (270, 556), (90, 556)] if 0 else [(180 + (x - 180) * math.cos(w * .12) - (y - 548) * math.sin(w * .12), 548 + (x - 180) * math.sin(w * .12) + (y - 548) * math.cos(w * .12)) for x, y in ((90, 540), (270, 540), (270, 556), (90, 556))], 8, ramp("#b87a3a"))); ust(a, sekil([(180 + 26 * math.cos(i * .4), 578 + 22 * math.sin(i * .4)) for i in range(16)], 16, ramp("#3a8ad0"))); s = don(olcek(tam_boy("bak" if t < g else "saskin", w * .3), .88), -5 * w); koy(a, s, 180 - s.shape[1] / 2 + 6 * w, 545 - s.shape[0] + 26); f.kam(t, d, (180, 360, 1.05), (180, 390, 1.3)); f.et("DENGE ÇALIŞMASI", 90, 96, 180, 545, ac(t, k("denge") - .2, g), YESL); f.et("YENİDEN BURKULUR", 92, 96, 190, 520, ac(t, g + .2), PEM)
@B
def s9(f, t, d, k): g = k("Hastaneye") - .1; a = f.a; a[:] = avlu(); s = don(olcek(tam_boy("sik", 0), .95), 7 + 3 * math.sin(t * 6)); koy(a, s, 40, 90 + 6 * abs(math.sin(t * 6))); boyar(a, lambda e: e.line([(292, 250), (300, 560)], fill=C("#7a4a24"), width=11)); tabela(a, 280, 120); yumusak(a, np.clip(1.1 - np.hypot((XX - 190) / 60, (YY - 540) / 40), 0, 1) * (.5 + .2 * math.sin(t * 8)), C("#ff2020")); f.kam(t, d, (180, 330, 1.0), (180, 330, 1.2), sars_=sars(t - g, 6)); f.et("YÜRÜYEMİYORSAN", 90, 92, 190, 530, ac(t, .3, k("kırık") - .2), TUR); f.et("KIRIK OLABİLİR", 90, 92, 190, 530, ac(t, k("kırık") - .2, g), PEM); f.uyari("HASTANEYE GİT", t > g)


def sonraki(a): from bolum36 import sofra; sofra(a, 0)
@B
def s10(f, t, d, k): siradaki(f, t, d, k, sonraki, "UYUŞAN AYAK")


SES = [(1, .95, "kemik", 1), (1, "Kemik", "pit", 1), (2, "sağlam", "pit", .9), (3, .4, "agir", .7), (3, "Dıştaki", "kopus", .3), (4, .3, "kopus", .6), (4, "kopar", "kopus", 1.2, -.25), (5, .4, "fokur", 1), (6, .3, "elektrik", .8), (6, "Böylece", "pit", 1), (7, "soğuk", "buz", .8), (7, "sar", "kumas", .9), (7, "bacağını", "pit", .8), (8, "Zayıf", "agir", .7), (9, "Hastaneye", "agir", .8)]
FON = [(1, 1, "carsi", .8), (2, 6, "ugultu", .9), (7, 9, "kus", 1), (10, 10, "mutfak", .8)]
if __name__ == "__main__": B.calis(SES, FON)
