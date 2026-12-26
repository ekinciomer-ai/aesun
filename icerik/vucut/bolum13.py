from sahne import *
from bolum05 import oda
B = Bolum(13, bas={1: 1.4})
@FC(2)
def dev_yumruk():
    a = bos(); ust(a, uzuv([(470, 250), (360, 240), (270, 226)], [50, 48, 46], ramp("#7a2a3a"))); ust(a, sekil(spl([(150, 170), (200, 150), (266, 160), (284, 220), (262, 280), (200, 290), (152, 270), (140, 220)]), 50, TEN)); [ust(a, uzuv([(150, 176 + i * 27), (196, 174 + i * 27)], [16, 17], TEN)) for i in range(4)]; ust(a, uzuv([(250, 270), (206, 284), (168, 270)], [17, 16, 13], TEN)); return a
def vurus(a, q, t=0):
    a[:] = avlu(); adam(a, "saskin" if q < 1 else "sik", dx=-14 * (q >= 1)); koy(a, dev_yumruk(), lerp(300, 34, min(1, q)), -20); q >= 1 and yildiz(a, 170, 176, 44)
def morgoz(a, q, bur=1., dx=0, dy=0):
    """göz altı morluk + şiş burun"""
    for s in (-1, 1): yumusak(a, np.clip(1.1 - np.hypot((XX - 180 - s * 27 - dx) / 24, (YY - 176 - dy) / 15), 0, 1) * .6 * q, C("#5a2a8a"))
    yumusak(a, np.clip(1.1 - np.hypot((XX - 180 - dx) / 20, (YY - 180 - dy) / 26), 0, 1) * .55 * bur, C("#e02a3a"))
def burun_kan(a, t, q=1., dx=0):
    for s in (-1, 1): tup(a, [(180 + s * 7 + dx, 196), (180 + s * 8 + dx, 206), (180 + s * 9 + dx, 206 + 24 * q)], 3, RK)
    damlalar(a, t * .8, 4, lambda i, u: (173 + (i % 2) * 15 + dx, 226 + 260 * u * u), "#d81830", 4)


@B
def s1(f, t, d, k):
    g = .8; q = t - g; a = f.a; a[:] = avlu(); adam(a, "saskin" if q < 0 else "sik" if q < 1 else "endise", dx=-16 * math.exp(-max(0, q) * 3) * (q >= 0)); q < .9 and koy(a, dev_yumruk(), lerp(330, 34, ease(t / g) ** 2) if q < 0 else 34 + 330 * ease((q - .1) / .6), -20); 0 <= q < .3 and yildiz(a, 170, 180, 34 + q * 200)
    if q > .5: burun_kan(a, t, pr(q, .5, 1.2)); yumusak(a, np.clip(1 - np.hypot((XX - 180) / 26, (YY - 184) / 30), 0, 1) * .5, C("#e02a3a"))
    f.kam(t, d, (180, 270, 1.0), (180, 190, 1.7), sars_=sars(q, 15)); f.flas = 0 <= q < .034; 0 < q < .8 and yaz(f.h, 90, 330, "ÇAT!", (255, 226, 80), 64, True, k=3)


def burun(a, kir=0., eg=0.):
    """yandan burun kesiti üstüne kemik + kıkırdak"""
    a[:] = kafa_kesit(0); koy(a, beyin_kesit(0)); K1 = [(284, 208), (290, 226), (297, 246)]; K2 = [(299, 250), (308 - 9 * eg, 266 + 3 * eg), (316 - 20 * eg, 283 + 4 * eg)]
    if kir: ust(a, uzuv(K1[:2], [4, 5], KEMIK, blur=1)); ust(a, uzuv([(287 - 5 * kir, 232 + 2 * kir), (294 - 6 * kir, 248 + 3 * kir)], [5, 4.5], KEMIK, blur=1))
    else: ust(a, uzuv(K1, [4, 5, 5], KEMIK, blur=1))
    ust(a, uzuv(K2, [5, 6, 5], ramp("#7ac8e0"), blur=1))
@B
def s2(f, t, d, k):
    burun(f.a, 0, .25 * math.sin(t * 6) * (t > k("esnek") - .4)); f.kam(t, d, (200, 260, 1.2), (282, 248, 3.2)); f.et("İNCE KEMİK", 110, 150, 290, 226, ac(t, k("ince") - .2)); f.et("ESNEK KIKIRDAK", 180, 440, 310, 270, ac(t, k("esnek") - .3), MAV)
@B
def s3(f, t, d, k):
    g = .8; q = t - g; z = k("dayanamaz") - .2; e = eout(q / .15) * (1 - .8 * ease((t - z - .8) / .8)) if q > 0 else 0; burun(f.a, eout((t - z) / .2), e); x = lerp(200, 128, ease(t / g)) if q < 0 else 128 + 230 * ease((t - z - .7) / .7); koy(f.a, olcek(dev_yumruk()[130:310, 130:], .7), 180 + x, 205); 0 < t - z < .35 and yildiz(f.a, 290, 230, 14 + (t - z) * 60, n=9, w=3)
    f.kam(t, d, (260, 250, 1.6), (285, 246, 2.7), sars_=sars(q, 8) if t < z else sars(t - z, 8)); f.saat("AĞIR ÇEKİM", t); f.et("KIKIRDAK BÜKÜLÜR", 180, 440, 302, 276, ac(t, k("bükülür") - .3, z), MAV); f.et("KEMİK ÇATLADI", 180, 440, 290, 232, ac(t, z + .1), PEM)


@B
def s4(f, t, d, k):
    a = f.a; a[:] = boya(.52 + .07 * np.sin(XX / 11 + np.sin(YY / 9)), ramp("#e07a86")); g = k("yırtılınca") - .2; r = np.random.default_rng(5)
    for i in range(9): x0, y0 = r.uniform(20, 340), 90 if i % 2 else 560; Y = yolu([(x0, y0), (lerp(x0, 180, .5) + r.uniform(-40, 40), lerp(y0, 320, .5)), (180 + r.uniform(-30, 30), 320 + r.uniform(-30, 30)), (r.uniform(20, 340), 650 - y0)]); tup(a, Y[::6] + [Y[-1]], 4.5, C("#e0203a")); nabiz(a, Y, (t * .7 + i * .13) % 1.05, C("#ff9a90"), 4, 4)
    if t > g:
        q = t - g; m = np.hypot((XX - 180) + 7 * np.sin(YY / 5), (YY - 320) * .8) < 26 * eout(q / .3); a[m] = C("#4a0614"); [hucre(a, alyuvar(int(t * 8 + i * 5) % 16, 14), 180 + (i % 9 - 4) * 16 * ((t * .8 + i / 22) % 1), 326 + 330 * ((t * .8 + i / 22) % 1) ** 1.5) for i in range(22)]; m = np.abs(XX - 180 + 6 * np.sin(YY / 13 + t * 5)) < 15; m &= (YY > 330) & (YY < 330 + 500 * q); yumusak(a, m * .6, RK)
    f.kam(t, d, (180, 320, 1.0), (180, 340, 1.35), sars_=sars(t - g, 8)); f.et("İNCE DAMAR AĞI", 180, 150, 190, 300, ac(t, k("ince"), g)); f.et("YIRTILDI", 180, 150, 180, 316, ac(t, g + .1), PEM)


@B
def s5(f, t, d, k):
    a = f.a; a[:] = avlu(); q = pr(t, .3, d - .6); adam(a, "endise", dy=math.sin(t * 3)); morgoz(a, ease((q - .3) / .6), ease(q * 2), 0, math.sin(t * 3)); f.kam(t, d, (180, 230, 1.15), (180, 180, 1.9)); f.saat("%d DK" % (1 + int(29 * q)), t); f.et("ŞİŞER", 90, 430, 178, 184, ac(t, k("şişer") - .2, k("Kan")), TUR); f.et("MORLUK", 270, 430, 206, 178, ac(t, k("morluk") - .3), C("#d0a8ff"))


@B
def s6(f, t, d, k):
    g = k("Öne") - .2; a = f.a; geri = t < g; q = ease(t / .7) if geri else ease((t - g) / .6); b = kafa_kesit(0).copy(); koy(b, beyin_kesit(0)); der = 32 * q if geri else lerp(32, -28, q); Y = yolu([(296, 288), (250, 292), (208, 300), (201, 340), (208, 420)]) if geri else yolu([(300, 292), (306, 298)]); geri and nabiz(b, Y, (t * 1.2) % 1.1, C("#ff1a2a"), 8, 7); geri and tup(b, Y[:int(1 + 56 * pr(t, .8, 2))][::5] + [Y[min(56, int(56 * pr(t, .8, 2)))]], 4, RK)
    im = Image.fromarray(b).rotate(der, Image.NEAREST, center=(150, 420), translate=(0 if geri else -100 * q, 0), fillcolor=C("#1a1c3a")); a[:] = np.asarray(im)
    if geri: t > 1.2 and carpi(a, 180, 130 if False else 460, 44)
    else: boyar(a, lambda e: None); (lambda s: koy(a, s, lerp(330, 212, q), 294))(olcek(el_yan(.8)[230:380, 50:330], .5)); 
    f.kam(t, d, (180, 270, 1.05), (200, 290, 1.25)); f.et("GERİYE ATMA", 180, 92, 190, 230, ac(t, .4, g), PEM); f.et("ÖNE EĞİL, SIK", 180, 92, 244, 356, ac(t, g + .3), YESL)


@B
def s7(f, t, d, k):
    g = k("Şekil") - .1; a = f.a; a[:] = avlu(); q = ease((t - g) / (d - g - .4)) if t > g else 0; adam(a, "sik" if t < g else "endise"); morgoz(a, .9 - .6 * q, .9 - .8 * q); t < g and (koy(a, yumruk_el(214 + 5 * math.sin(t * 9), 196, 20)), koy(a, yumruk_el(146 + 5 * math.sin(t * 9), 196, 20)), carpi(a, 180, 190, 56)); f.kam(t, d, (180, 230, 1.2), (180, 190, 1.7)); t > g and f.saat("%d. GÜN" % (1 + int(5 * q)), t); f.et("KENDİN DÜZELTME", 180, 440, 180, 200, ac(t, .5, g), PEM); f.et("ŞİŞLİK İNİNCE BELLİ OLUR", 180, 440, 180, 190, ac(t, g + .4), YESL)


def burun_alt(a, q, t):
    """alttan bakışta burun: iki delik, arada bölme; q: bölmede biriken kan"""
    a[:] = boya(.55 - (XX - 180 + YY - 320) / 1000, TEN); ust(a, sekil(spl([(180, 150), (236, 176), (290, 262), (312, 318), (284, 356), (232, 350), (180, 366), (128, 350), (76, 356), (48, 318), (70, 262), (124, 176)]), 70, TEN))
    for s in (-1, 1):
        P = spl([(180 + s * 26, 262), (180 + s * 60, 252), (180 + s * 96, 290), (180 + s * 100, 322), (180 + s * 62, 330), (180 + s * 28, 318)]); m = pmask(P); a[m] = boya(.25 + (YY - 250) / 400, ramp("#5a1526"))[m]; e = m & ~binary_erosion(m, iterations=2); a[e] = INK
        w = 8 + 78 * q; b = pmask(spl([(180 + s * 22, 250), (180 + s * (22 + w * .6), 256), (180 + s * (22 + w), 292), (180 + s * (22 + w * .7), 332), (180 + s * 22, 336)])) & m; a[b] = boya(.75 - (XX - 180) * s / 260 + .06 * math.sin(t * 7), ramp("#a01232"))[b]
        q < .5 and boyar(a, lambda e: okk(e, 180 + s * 74, 306 - 10 * math.sin(t * 5), -90, 40, C("#a8e2ff")))
    ust(a, sekil(spl([(180, 400), (240, 386), (310, 420), (350, 470), (270, 462), (180, 446), (90, 462), (10, 470), (50, 420), (120, 386)]), 26, ramp("#4a2e1e"), [([(30 + i * 24, 440), (40 + i * 23, 410)], 2, 3) for i in range(14)])); ust(a, sekil(spl([(90, 520), (150, 502), (180, 510), (210, 502), (270, 520), (180, 550)]), 18, ramp("#c8605a")))
@B
def s8(f, t, d, k):
    q = ease((t - .5) / 2.2); burun_alt(f.a, q, t); f.kam(t, d, (180, 330, 1.0), (180, 310, 1.3), sars_=sars(t - k("Bu"), 7)); f.et("BÖLMEDE KAN", 180, 130, 180, 300, ac(t, k("kan") - .3, k("Bu")), PEM); f.uyari("ACİL DURUM", t > k("Bu"))


@B
def s9(f, t, d, k):
    a = f.a; a[:] = avlu(); g = k("berrak") - .3; h = k("hemen"); adam(a, "endise"); morgoz(a, .7, .6); burun_kan(a, t) if t < g else damlalar(a, t * .8, 6, lambda i, u: (173 + (i % 2) * 15, 200 + 280 * u * u), "#bfeaff", 4); f.kam(t, d, (180, 250, 1.1), (180, 210, 1.5), sars_=sars(t - h, 6)); f.et("DURMAYAN KAN", 180, 420, 180, 220, ac(t, .5, g), PEM); f.et("BERRAK SU", 180, 420, 188, 230, ac(t, g + .1, h), MAV); f.uyari("HASTANEYE GİT", t > h)


def sonraki(a): from bolum14 import hapsu; hapsu(a, 0, .5)
@B
def s10(f, t, d, k): siradaki(f, t, d, k, sonraki, "HAPŞIRIK")


SES = [(1, .5, "vus", 1), (1, .8, "darbe", 1.1), (1, .85, "kemik", 1), (2, "ince", "pit", 1), (2, "esnek", "pit", 1), (3, .8, "darbe", .6), (3, "dayanamaz", "kemik", 1), (4, "yırtılınca", "kopus", 1), (5, "şişer", "fokur", .7), (5, "morluk", "pit", 1), (6, 1.2, "pit", 1), (6, "Öne", "vus", .8), (7, .5, "pit", 1), (8, "kan", "fokur", .8), (8, "Bu", "agir", .8), (9, "berrak", "damla", .7), (9, "hemen", "agir", .8)]
FON = [(1, 1, "kus", 1), (5, 5, "kus", 1), (7, 7, "kus", 1), (9, 9, "kus", 1), (2, 4, "ugultu", .9), (4, 4, "kalp", 1), (6, 6, "ugultu", .7), (8, 8, "kalp", .9), (10, 10, "kus", 1)]
if __name__ == "__main__": B.calis(SES, FON)
