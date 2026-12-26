from sahne import *
B = Bolum(6, bas={1: 1.1}, son={8: .7})
def kesik(a, p, t=0, kan=1.):
    a[:] = mutfak(); koy(a, parmak()); L = [(150, 256), (158, 290), (172, 324), (182, 348)]
    if p > 0: Y = yolu(L)[:max(2, int(p * 43))]; boyar(a, lambda d: (d.line(Y, fill=C("#5a0a18"), width=9), d.line(Y, fill=C("#d81830"), width=5)))
    if kan > 0 and p > .4:
        for i in range(5): u = (t * .5 + i / 5) % 1; x = 158 + i * 6; top(a, x + 3 * math.sin(i * 3), lerp(290 + i * 12, 420, u ** 1.5), 5 * kan, RK)
        tup(a, [(162, 296), (166, 340), (168, 380), (170, 418)], 5 * kan, RK)
Y0, YD = 250, 400
def ymask(w, K): return (np.abs(XX - 180 + 5 * np.sin(YY / 9)) < w * (1 - (YY - Y0) / (YD - Y0))) & (YY > Y0 + (K.dis[None] if hasattr(K.dis, "shape") else K.dis) - 2) & (YY < YD)
def yara(a, t, w=46, dol=1., kabuk=0., kirmizi=0.):
    """deri kesitinde V yara; dol: pıhtı doluluğu, kabuk: üst kabuk"""
    K = Kesit(0, 0, t); a[:] = K.ciz(bg=mutfak()); m = ymask(w, K); a[m] = boya(.25 + (YY - Y0) / 500, ramp("#5a1020"))[m]; k = m & (YY > lerp(YD, Y0 - 4, dol)); I = .45 + .16 * np.sin(XX / 5 + YY / 7) * np.sin(YY / 5 - XX / 9); a[k] = boya(I, ramp("#b02034"))[k]; e = m & ~binary_erosion(m, iterations=2); a[e] = C("#3a0a14")
    if kirmizi: yumusak(a, (YY > Y0) * np.clip(1.2 - np.hypot((XX - 180) / 120, (YY - 300) / 100), 0, 1) * .45 * kirmizi, C("#ff2a2a"))
    if kabuk: kabukc(a, w, 0, 0)
    return K
@FC(4)
def kabuk_s(w): return sekil(spl([(180 - w - 14, 252), (180 - w * .5, 238), (180, 232), (180 + w * .5, 237), (180 + w + 14, 252), (180 + w * .5, 264), (180, 268), (180 - w * .5, 263)], 8), 12, ramp("#7a3a22"), [([(180 - w * .6 + i * w * .3, 236), (180 - w * .5 + i * w * .3, 262)], 2, 4) for i in range(5)])
def kabukc(a, w, x, y): koy(a, kabuk_s(int(w)), x, y)


@B
def s1(f, t, d, k):
    g = .7; a = f.a; q = t - g; z = k("birkaç"); kesik(a, pr(t, g, g + .25), t, 1 - .85 * pr(t, z, z + 1.2))
    if q < .9:   # bıçak ve domates
        y = lerp(-150, 0, ease(t / g)) if q < 0 else -170 * ease((q - .25) / .5); koy(a, sekil(spl([(60, 20), (150, 8), (160, 250), (120, 236), (80, 150)], 6), 14, ramp("#cfd8e4")), 0, y); koy(a, sekil(spl([(60, -160), (110, -166), (128, 14), (72, 24)], 6), 16, ramp("#8a5430")), 0, y); koy(a, sekil(spl([(236, 470), (290, 452), (346, 480), (352, 540), (296, 580), (236, 546)]), 50, ramp("#e03a2a")))
    0 < q < .3 and yildiz(a, 162, 300, 20 + q * 130); f.kam(t, d, (180, 320, 1.05), (175, 330, 1.5), sars_=sars(q, 8)); q > 0 and yuzkart(f.h, "bagir" if q < 1.4 else "endise" if t < z else "saskin"); f.et("KAN DURDU", 180, 450, 170, 380, ac(t, z + .6), YESL)


def delikli(a, ac_, t, akan=1., ic=1.):
    a[:] = damar_zemin(round(ac_, 2)); R = 118 * ac_; m = (np.abs(XX - 180 + 3 * np.sin(YY / 6)) < 24) & (YY < 320 - R + 22); a[m] = boya(np.full((H, W), .34), ramp("#8a1a2c"))[m]; e = m & ~binary_erosion(m, iterations=2); e[int(320 - R + 14):] = 0; a[e] = C("#5a0a18"); akis(a, t, 90 * ic, 15, R)
    for i in range(int(9 * akan)): u = (t * .8 + i / max(1, int(9 * akan))) % 1; hucre(a, alyuvar(int(t * 8 + i * 5) % 16, 13), 180 + 12 * math.sin(i * 7 + u * 4), lerp(320 - R + 40, 20, u))
    return 320 - R
@B
def s2(f, t, d, k):
    q = ease((t - k("büzer") + .5) / 1.3); R = delikli(f.a, lerp(1, .62, q), t, 1 - .5 * q); o = 6 * math.sin(t * 7); boyar(f.a, lambda e: [okk(e, x, 320 + s * (150 - 34 * q - o), -90 * s, 40) for x in (60, 300) for s in (-1, 1)])
    f.kam(t, d, (180, 320, 1.05), (180, 290, 1.3)); f.saat("10 SN", t); f.et("DAMAR BÜZÜLÜR", 180, 440, 90, 390, ac(t, k("büzer") - .2, k("Böylece") + .3), PEM); f.et("DAHA AZ KAN", 180, 440, 182, 170, ac(t, k("Böylece") + .3))


PY = [(156 + (i % 4) * 16 + (i // 4 % 2) * 7, 266 - (i // 4) * 17) for i in range(20)]
def tikac(a, p, t):
    for i, (x, y) in enumerate(PY):
        q = eout((p * 1.5 - i / 40) / .5) if p < 1 else 1
        if q > 0: s = -1 if i % 2 else 1; hucre(a, pulcuk(int(t * 5 + i) % 6, q > .9), lerp(180 + s * 230, x, q), lerp(320 + 20 * math.sin(i), y, q ** 2))
@B
def s3(f, t, d, k):
    p = pr(t, .1, k("tıkarlar") + .3); delikli(f.a, .62, t, .5 * (1 - p)); tikac(f.a, p, t); f.kam(t, d, (180, 290, 1.2), (180, 260, 1.7)); f.saat("1 DK", t); f.et("KAN PULCUĞU", 180, 440, 172, 262, ac(t, .5, k("Birbirine"))); f.et("DELİK TIKANDI", 180, 440, 180, 230, ac(t, k("tıkarlar") - .2), YESL)


AG = [((120 + (i * 37) % 120, 168 + (i * 53) % 60), (120 + (i * 71 + 40) % 120, 214 + (i * 29) % 66)) for i in range(20)]
@B
def s4(f, t, d, k):
    a = f.a; delikli(a, .62, t, 0); g = k("yakalar"); tikac(a, 1, t)
    for i in range(7): q = eout((t - g + .4 - i * .12) / .7); x, y = 136 + (i * 41) % 92, 200 + (i * 23) % 60; q > 0 and hucre(a, alyuvar(i, 14), lerp(x + (120 if i % 2 else -120), x, q), lerp(330, y, q))
    def ag(e):
        for i, (p, q) in enumerate(AG):
            u = pr(t, .3 + i * .1, .7 + i * .1)
            if u > 0: E = (lerp(p[0], q[0], u), lerp(p[1], q[1], u)); e.line([p, E], fill=INK, width=5); e.line([p, E], fill=C("#f6ecd0"), width=3)
    boyar(a, ag); s = k("sertleşir"); t > s - .2 and yumusak(a, np.clip(1.1 - np.hypot((XX - 180) / 70, (YY - 224) / 60), 0, 1) * .4 * pr(t, s - .2, s + .3), C("#6a1020"))
    f.kam(t, d, (180, 260, 1.5), (180, 235, 1.95)); f.saat("5 DK", t); f.et("İPLİK AĞI", 180, 440, 190, 222, ac(t, .6, s - .2)); f.et("SERT PIHTI", 180, 440, 180, 230, ac(t, s - .2), PEM)


@B
def s5(f, t, d, k):
    g = k("kabuk") - .3; q = ease((t - g) / .8); yara(f.a, t); q > 0 and koy(f.a, kabuk_s(46), 0, -70 * (1 - q)); h = k("şantiyenin") - .3
    for i in range(4): s = -1 if i % 2 else 1; t > h and hucre(f.a, usta(int(t * 6 + i), ["#58b0e8", "#4ac8a0"][i % 2]), 180 + s * (14 + i * 5), 292 + i * 20 + 40 * (1 - eout((t - h) / .4)), s > 0)
    f.kam(t, d, (180, 290, 1.15), (180, 285, 1.6)); f.saat("1 GÜN", t); f.et("KABUK", 180, 140, 200, 240, ac(t, g + .5, h), TUR); f.et("ŞANTİYENİN ÇATISI", 180, 140, 180, 236, ac(t, h + .2), SARI)


@B
def s6(f, t, d, k):
    yara(f.a, t, 46, .55, 1, ease((t - k("kızarıklık") + .5) / .8)); n = 7
    for i in range(n):
        yen = .8 + i * (d - 1.6) / n * .7; x, y = 150 + (i * 43) % 64, 284 + (i * 31) % 70
        if t < yen: hucre(f.a, mikrop(int(t * 6 + i) % 12), x + 3 * math.sin(t * 5 + i), y + 2 * math.cos(t * 6 + i))
    for j in range(3): i = min(n - 1, int(max(0, t - .4) / ((d - 1.6) / n * .7) + j) % n); x, y = 150 + (i * 43) % 64, 284 + (i * 31) % 70; hucre(f.a, supurucu(int(t * 7 + j) % 4, int(t * 5 + j) % 2, ["#8a7ae6", "#f0f0ff", "#4ab8e8"][j]), x + 16 * math.sin(t * 2 + j * 2), y + 10 * math.cos(t * 1.7 + j), j == 1)
    f.kam(t, d, (180, 310, 1.6), (180, 300, 1.35)); f.saat("2 GÜN", t); f.et("MİKROP", 90, 440, 160, 320, ac(t, .3, k("İlk")), YESL); f.et("SAVUNMA HÜCRESİ", 200, 150, 186, 310, ac(t, k("hücreleri"), k("kızarıklık") - .2), C("#c8c0ff")); f.et("KIZARIR VE ŞİŞER", 180, 150, 110, 262, ac(t, k("kızarıklık") - .1), PEM)


@B
def s7(f, t, d, k):
    g = k("yürür") - .4; q = ease((t - g) / (d - g - .5)); w = lerp(46, 30, q); K = yara(f.a, t, w, 1, 0); dam = pr(t, .3, 2.4)
    for i in range(4):
        for s in (-1, 1): Y = yolu([(180 + s * 96, 390 - i * 26), (180 + s * 60, 372 - i * 28), (180 + s * 30, 374 - i * 26), (180 + s * 6, 362 - i * 26)]); n = int(len(Y) * dam); n > 3 and (tup(f.a, Y[:n:4] + [Y[n - 1]], 3.5, C("#ff4a55")), top(f.a, *Y[n - 1], 5, C("#ff9a90")))
    for i in range(12): s = -1 if i % 2 else 1; r = i // 2; x = 180 + s * (6 + r * 14 + (1 - q) * 62); y = 250 - abs(math.sin(t * 8 + i)) * 4 * (q < 1); top(f.a, x, y, 9, C("#f0a088")); boyar(f.a, lambda e: (e.rectangle([x - 4, y - 3, x - 3, y], fill=INK), e.rectangle([x + 3, y - 3, x + 4, y], fill=INK), e.line([x - 3, y + 3, x + 3, y + 3], fill=INK)))
    kabukc(f.a, 46, 0, -16); f.kam(t, d, (180, 330, 1.35), (180, 268, 1.75)); f.saat("1 HAFTA", t); f.et("YENİ DAMAR", 180, 440, 150, 350, ac(t, .6, g), PEM); f.et("DERİ HÜCRESİ", 180, 150, 120, 248, ac(t, g + .2, k("ortada")), TUR); f.et("BULUŞTULAR", 180, 150, 180, 248, ac(t, k("ortada") + .3), YESL)


@B
def s8(f, t, d, k):
    g = k("Koparırsan") - .1; a = f.a
    if t < g:
        q = max(0, t - k("düşer") + .2); K = Kesit(0, 0, t); a[:] = K.ciz(bg=mutfak()); yumusak(a, np.clip(1 - np.hypot((XX - 180) / 60, (YY - 268) / 26), 0, 1) * .5 * (YY > 250), C("#ffb0b0")); s = don(kabuk_s(46)[190:310, 110:250], -q * 90); koy(a, s, 180 - s.shape[1] / 2 + q * 90, 250 - s.shape[0] / 2 - 60 * q + 300 * q * q); f.et("KENDİ DÜŞER", 180, 140, 190, 236, ac(t, .5), YESL)
    else:
        q = t - g; yara(a, t, 40, .8); kabukc(a, 46, 60 * eout(q / .5), -90 * eout(q / .5)); koy(a, el_yan(.4), 60 + 60 * eout(q / .5), -150 - 90 * eout(q / .5) + 74)
        for i in range(9): u = (q * .9 + i / 9) % 1; top(a, 180 + (i - 4) * 14 * u, 262 - 80 * u + 120 * u * u, 5, RK)
        f.et("ÇATI AÇILDI", 180, 440, 180, 270, ac(t, k("çatı") - .1), PEM)
    f.kam(t, d, (180, 280, 1.2), (180, 280, 1.45), sars_=sars(t - g, 8)); f.saat("2 HAFTA", t)


@B
def s9(f, t, d, k):
    a = f.a; a[:] = mutfak(); koy(a, parmak()); b = sekil(spl([(110, 238), (170, 232), (226, 240), (232, 330), (222, 424), (160, 430), (104, 420), (98, 330)]), 24, ramp("#f0f0f4"), [([(100, 262 + i * 34), (230, 268 + i * 34)], 2, 3) for i in range(5)]); koy(a, b); r = 20 + 34 * pr(t, .3, d); m = (np.hypot((XX - 164), (YY - 320) * .8 + 6 * np.sin(XX / 9)) < r) & (b[..., 3] > 0); a[m] = (a[m] * .25 + np.array(RK) * .75).astype(np.uint8); o = 4 * math.sin(t * 5); boyar(a, lambda e: okk(e, 164, 222 + o, 90, 44))
    f.kam(t, d, (175, 320, 1.1), (170, 325, 1.35), sars_=sars(t - k("hastaneye"), 6)); f.saat("10 DK", t); f.et("BASTIR", 260, 160, 166, 200, ac(t, k("bastırmana") - .2, k("hastaneye"))); f.uyari("HASTANEYE GİT", t > k("hastaneye"))


def sonraki(a): from bolum07 import tutus; tutus(a, 0, 1.)
@B
def s10(f, t, d, k): siradaki(f, t, d, k, sonraki, "ELEKTRİK ÇARPMASI")


SES = [(1, .6, "vus", 1), (1, .72, "sak", .7), (1, "birkaç", "pit", 1), (2, "büzer", "fokur", .7), (3, .3, "fokur", .7), (3, "tıkarlar", "pit", 1), (4, "yakalar", "kopus", .4), (4, "sertleşir", "pit", 1), (5, "kabuk", "isir", .6), (6, 1., "isir", .6), (6, 1.8, "isir", .6), (6, 2.6, "isir", .6), (7, "ortada", "pit", 1), (8, "düşer", "vus", .6), (8, "Koparırsan", "kopus", 1), (9, "hastaneye", "agir", .8)]
FON = [(1, 1, "mutfak", 1), (8, 9, "mutfak", 1), (2, 7, "su", .9), (2, 4, "kalp", .6), (10, 10, "kus", 1)]
if __name__ == "__main__": B.calis(SES, FON)
