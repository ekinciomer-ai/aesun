from sahne import *
B = Bolum(20, bas={1: 1.2})
UZ = 250
def kil(a, p, t, n=1, bg=None, parla=0, kok=0.):
    """kıl kökü kesiti; p 0 yatık .. 1 dik; kas kasılınca kıl dikilir, tepe oluşur"""
    a[:] = avlu() if bg is None else bg; X0 = [180] if n == 1 else [50, 180, 310]; h = sum(26 * p * np.exp(-((XX[0] - x + 16) / 38) ** 2) for x in X0); yz = 270 - h
    m = YY > yz; a[m] = boya(.55 + .08 * np.sin(XX / 11 + np.sin(YY / 9)) - (YY - 270) / 1400, ramp("#e88a92"))[m]; ep = (YY > yz) & (YY < yz + 34); a[ep] = boya(.62 + .16 * np.sin(XX / 5) * np.sin((YY - yz) / 4), ramp("#e8b08a"))[ep]; e = np.abs(YY - yz) < 1.6; a[e] = INK; e = np.abs(YY - yz - 34) < 1.2; a[e] = C("#a8505a"); yg = YY > 540 + 5 * np.sin(XX / 17); a[yg] = boya(.6 + .2 * np.sin(XX / 9) * np.sin(YY / 9), ramp("#f0c050"))[yg]
    for x in X0:
        k_ = math.radians(lerp(42, 4, p)); bx, by = x + 34 - 26 * p, 486 - 12 * p; dx, dy = math.sin(-k_), -math.cos(k_); tx, ty = x - 20, 270 - 24 * p; ux = [(bx, by), (lerp(bx, tx, .5), lerp(by, ty, .5)), (tx, ty)]
        ust(a, uzuv([(bx + 6, by - 14), (lerp(bx, tx, .45), lerp(by, ty, .45)), (tx, ty + 8)], [24, 19, 13], ramp("#d87a6a"))); w = 13 + 8 * p; Ka, Kb = (bx - 4, by - 40), (x - 118 + 6 * p, 316 - 8 * p); ust(a, uzuv([Ka, (lerp(Ka[0], Kb[0], .5), lerp(Ka[1], Kb[1], .5) + 8 * (1 - p)), Kb], [w * .6, w, w * .5], ramp("#e02a44" if p > .2 else "#c84a58"), [([(lerp(Ka[0], Kb[0], .1), lerp(Ka[1], Kb[1], .1) + z), (lerp(Ka[0], Kb[0], .9), lerp(Ka[1], Kb[1], .9) + z)], 1.5, 3) for z in (-4, 4)]))
        parla and [nabiz(a, yolu([(x + 150, 660), (x + 80, 560), (bx + 20, by - 10), Ka]), (t * 1.3 + i * .5) % 1.1, C("#fff04a"), 8) for i in range(2)]; top(a, bx, by, 19, C("#b04a5a")); top(a, bx, by + 4, 9, C("#ff8a9a")); L_ = UZ + kok; Y = yolu([(bx, by), (tx, ty), (tx + dx * L_ * .5, ty + dy * L_ * .5), (tx + dx * L_ * .9 - 10, ty + dy * L_ * .9 + 8)]); cizgi(a, Y, C("#3a2418"), 7)
def tuylu(a, p, t, bg=None):
    b, m = kol_yakin(); a[:] = b if bg is None else bg; q = 34 * (1 - p)
    for i in range(46):
        x, y = 40 + (i * 61) % 270, 90 + (i * 97) % 470
        if not m[min(639, y), min(359, x)]: continue
        p > .3 and (top(a, x, y, 4 * p, C("#f0bc90")), None); an = math.radians(lerp(155, 88, p) + 8 * math.sin(i * 3 + t * 2)); L_ = 26; boyar(a, lambda e: e.line([x, y, x + L_ * math.cos(an), y - L_ * math.sin(an)], fill=C("#2a1a14"), width=2))


@B
def s1(f, t, d, k):
    from bolum05 import oda; g = k("kolundaki") - .4; z = k("dikildi") - .8; a = f.a
    if t < g: a[:] = oda(); q = ease(t / .8); boyar(a, lambda e: (e.rectangle([210, 90, 360, 480], fill=C("#bcd8f0"), outline=INK, width=4), e.polygon([(210, 90), (210 + 150 * (1 - q * .7), 90 + 22 * q), (210 + 150 * (1 - q * .7), 480 + 40 * q), (210, 480)], fill=C("#8a5a30"), outline=INK))); damlalar(a, t * .8, 22, lambda i, u: (350 - 330 * u, 130 + (i * 37) % 330 + 20 * math.sin(u * 8 + i)), "#ffffff", 3); adam(a, "saskin" if t > .8 else "sakin", dx=1.5 * math.sin(t * 36) * (t > 1)); f.kam(t, g, (180, 300, 1.0), (180, 270, 1.15))
    else: tuylu(a, ease((t - z) / .5), t); f.kam(t - g, d - g, (180, 320, 1.1), (170, 310, 1.6), .3, sars_=sars(t - z, 5)); f.et("DİKEN DİKEN", 200, 450, 170, 300, ac(t, z + .3), SARI)


@B
def s2(f, t, d, k): kil(f.a, .08 + .08 * math.sin(t * 3), t); f.kam(t, d, (180, 330, 1.0), (150, 410, 1.6)); f.et("KIL KÖKÜ", 260, 130, 212, 480, ac(t, .3, k("minicik")), SARI); f.et("MİNİK KAS", 180, 130, 134, 392, ac(t, k("minicik") - .1, k("sen")), PEM); f.et("SEN YÖNETEMEZSİN", 180, 130, 134, 392, ac(t, k("sen")), TUR)
@B
def s3(f, t, d, k): kil(f.a, .12 + .3 * ease((t - k("emir")) / .6), t, parla=t > .8); koy(f.a, beyin(int(t * 3) % 2), 250, 40); damlalar(f.a, t * .6, 16, lambda i, u: (20 + (i * 47) % 200, 60 + 200 * u), "#c8ecff", 3); f.kam(t, d, (180, 300, 1.0), (170, 390, 1.35)); f.et("SOĞUK", 90, 130, 90, 260, ac(t, .3, k("sinirlerle") - .2), MAV); f.et("KASIL EMRİ", 220, 150, 250, 550, ac(t, k("sinirlerle") - .1), SARI)
@B
def s4(f, t, d, k): z = k("dikilir") - .5; q = ease((t - z + .3) / .6); kil(f.a, .12 + .88 * q, t, 3); f.kam(t, d, (180, 380, 1.25), (180, 290, 1.1), sars_=sars(t - z, 5)); f.et("KAS KASILDI", 100, 130, 134, 392, ac(t, .2, z + .5), PEM); f.et("KÜÇÜK TEPE", 250, 440, 166, 246, ac(t, k("tepe") - .3), SARI)


def kurk(a, p, t):
    a[:] = erz(); y0 = 430; a[y0:] = boya(.55 + .06 * np.sin(XX / 9) * np.sin(YY / 7), ramp("#e0a0a0"))[y0:]
    for i in range(110): x = -10 + i * 3.5; an = math.radians(lerp(24, 86, p) + 6 * math.sin(i * 1.7 + t * 2)); L_ = 150 + 20 * math.sin(i * 5); c = ("#b8742e", "#d8984a", "#8a5220")[i % 3]; boyar(a, lambda e: e.line([x, y0 + 8, x + L_ * math.cos(an), y0 + 8 - L_ * math.sin(an)], fill=C(c), width=4))
    if p > .5: [top(a, (i * 47 + 8 * math.sin(t * 2 + i)) % 360, y0 - 20 - (i * 31) % 100, 7, C("#ff9a4a"), .85) for i in range(26)]
def erz(): from bolum19 import erzurum; return erzurum()
@B
def s5(f, t, d, k): z = k("Dik") - .2; kurk(f.a, .1 + .9 * ease((t - z) / .7), t); damlalar(f.a, t * .4, 24, lambda i, u: ((i * 53) % 372, 270 * u), "#f8fbff", 3); f.kam(t, d, (180, 330, 1.0), (180, 370, 1.3)); f.et("SICAK HAVA HAPSOLUR", 180, 150, 180, 380, ac(t, k("sıcak") - .2), TUR); f.et("KÜRK", 180, 150, 180, 400, ac(t, .3, z), SARI)


def _s(x, g, p): return 436 - 38 * g - 60 * p * max(0, 1 - ((x - 180) / 84) ** 2)
def nota(a, x, y, c=(255, 226, 140)): boyar(a, lambda e: (e.ellipse([x - 9, y - 6, x + 5, y + 6], fill=C("#1c1228")), e.line([x + 4, y, x + 4, y - 30, x + 14, y - 22], fill=C("#1c1228"), width=6), e.ellipse([x - 7, y - 4, x + 3, y + 4], fill=c), e.line([x + 4, y, x + 4, y - 28, x + 13, y - 21], fill=c, width=3)))
@FC(12)
def kedi(p=0., k=0):
    """yandan kedi; p kabarma"""
    a = bos(); R = ramp("#e08a34"); g = 1 + .35 * p; y = 420 - 46 * p; ust(a, uzuv([(90, 430), (64, 350), (72, 270 - 60 * p), (96, 226 - 70 * p)], [10 * g, 12 + 12 * p, 14 + 16 * p, 8 + 9 * p], R)); [ust(a, uzuv([(x, 440), (x - 2, 500), (x + 4, 548)], [15, 11, 10], R)) for x in (112, 146, 228, 258)]; ust(a, uzuv([(110, 436), (180, 436 - 60 * p), (252, 424)], [38 * g, 38 * g, 36 * g], R, [([(130 + i * 26, 400 - 50 * p), (134 + i * 26, 440)], 5, 5) for i in range(5)])); hx, hy = 292, 384 + 10 * p
    [ust(a, sekil([(hx + s * 34, hy - 20), (hx + s * 30, hy - 58 + 8 * p), (hx + s * 6, hy - 34)], 10, R)) for s in (-1, 1)]; ust(a, sekil(spl([(hx, hy - 40), (hx + 36, hy - 22), (hx + 42, hy + 8), (hx + 20, hy + 32), (hx - 20, hy + 32), (hx - 42, hy + 8), (hx - 36, hy - 22)]), 34, R))
    im = Image.fromarray(a); d = ImageDraw.Draw(im)
    for s in (-1, 1): x = hx + s * 17; d.ellipse([x - 9, hy - 12, x + 9, hy + 6], fill=C("#c8f06a"), outline=INK, width=2); w = 5 if p > .5 else 2; d.ellipse([x - w, hy - 10, x + w, hy + 4], fill=INK); [d.line([hx + s * 14, hy + 14, hx + s * 50, hy + 8 + i * 7], fill=(255, 255, 255), width=2) for i in range(3)]
    d.polygon([(hx - 5, hy + 7), (hx + 5, hy + 7), (hx, hy + 13)], fill=C("#d8506a"))
    if p > .5: d.ellipse([hx - 10, hy + 14, hx + 10, hy + 28], fill=C("#7a1a2a"), outline=INK, width=2); [d.polygon([(hx + s * 7, hy + 16), (hx + s * 3, hy + 16), (hx + s * 5, hy + 22)], fill=(255, 255, 255)) for s in (-1, 1)]
    else: d.arc([hx - 10, hy + 10, hx, hy + 20], 0, 160, fill=INK, width=2); d.arc([hx, hy + 10, hx + 10, hy + 20], 20, 180, fill=INK, width=2)
    if p > .4: [d.line([x, _s(x, g, p) + 6, x - 7 + (i % 3) * 2, _s(x, g, p) - 20 - 5 * (i % 2)], fill=C("#a85a1c"), width=4) for i, x in enumerate(range(92, 262, 8))]
    return np.asarray(im)
@B
def s6(f, t, d, k): z = k("kabarır") - .4; p = round(eout((t - z) / .3) * 5) / 5; a = f.a; a[:] = avlu(); koy(a, kedi(p), 1.5 * math.sin(t * 40) * (p > .5), 40); f.kam(t, d, (180, 430, 1.05), (190, 420, 1.3), sars_=sars(t - z, 9)); f.et("NORMAL", 180, 150, 180, 440, ac(t, .1, z)); t > z and yaz(f.h, 180, 100, "DAHA BÜYÜK!", (255, 226, 80), 56, True, k=3)


@B
def s7(f, t, d, k):
    g = k("Korku") - .1; z = k("dokunaklı") - .2; a = f.a
    if t < g: tuylu(a, .2 + .8 * ease((t - k("emir")) / .5), t); f.kam(t, g, (180, 320, 1.1), (180, 310, 1.35)); f.et("EMİR SÜRÜYOR", 200, 450, 170, 300, ac(t, k("emir") - .2, 99), SARI)
    else:
        a[:] = gece(); adam(a, "saskin" if t < z else "rahat", dx=1.5 * math.sin(t * 36) * (t < z)); f.kam(t - g, d - g, (180, 300, 1.0), (180, 260, 1.2), .3); t < z and yaz(f.h, 180, 96, "KORKU", PEM, 56, True)
        if t > z: ust(a, uzuv([(60, 300), (330, 470)], [9, 9], ramp("#d8a860"), [([(110 + i * 34, 331 + i * 21), (116 + i * 34, 335 + i * 21)], 5, 5) for i in range(6)])); [nota(a, 40 + (i * 70 + int(t * 40)) % 300, 230 - (i * 31 + int(t * 34)) % 170) for i in range(5)]; f.et("NEY SESİ", 180, 470, 200, 388, ac(t, z + .1), SARI)


@FC(4)
def fare(k=0): a = bos(); R = ramp("#a8a4b0"); ust(a, uzuv([(96, 420), (40, 440 + 6 * k), (20, 400), (44, 370)], [6, 5, 4, 3], ramp("#e8a0a8"))); ust(a, sekil(spl([(90, 420), (110, 340), (180, 310), (250, 340), (310, 396), (300, 418), (240, 436), (120, 436)]), 60, R)); [ust(a, sekil(spl([(x, 330), (x + 26, 312), (x + 42, 336), (x + 22, 358)]), 14, ramp("#e8b0b8"))) for x in (212, 238)]; im = Image.fromarray(a); d = ImageDraw.Draw(im); d.ellipse([268, 368, 282, 382], fill=INK); d.ellipse([271, 370, 275, 374], fill=(255, 255, 255)); d.ellipse([302, 394, 316, 408], fill=C("#e8788a"), outline=INK, width=2); [d.line([296, 408, 340, 398 + i * 10], fill=(255, 255, 255), width=2) for i in range(3)]; [d.ellipse([x, 430, x + 26, 444], fill=C("#e8a0a8"), outline=INK, width=2) for x in (140, 250)]; return np.asarray(im)
@B
def s8(f, t, d, k):
    g = k("Aynı") - .1; a = f.a
    if t < g: from bolum03 import lab; a[:] = lab(); koy(a, fare(int(t * 5) % 2), 0, 30 + 2 * math.sin(t * 9)); f.kam(t, g, (180, 380, 1.0), (190, 390, 1.3)); f.et("FARE DENEYİ", 180, 150, 180, 380, ac(t, .3, 99), MAV)
    else: q = ease((t - g - .4) / 2); kil(a, .9, t, parla=1, kok=-210 + 200 * q); f.kam(t - g, d - g, (180, 340, 1.2), (180, 330, 1.05), .3); f.et("YENİ KIL ÇIKAR", 250, 120, 158, 200, ac(t, k("yeni") - .1), YESL)


@B
def s9(f, t, d, k): from bolum05 import oda; g = k("doktora"); a = f.a; a[:] = oda(); adam(a, "sik" if t > 1 else "endise", dx=2 * math.sin(t * 40)); yumusak(a, np.clip(1.1 - np.hypot((XX - 180) / 80, (YY - 170) / 90), 0, 1) * (.35 + .1 * math.sin(t * 5)), C("#ff3a1a")); f.kam(t, d, (180, 280, 1.0), (180, 210, 1.35), sars_=sars(t - g, 5)); f.et("TİTREME", 90, 440, 120, 380, ac(t, .2, k("yüksek") - .1), MAV); f.et("YÜKSEK ATEŞ", 180, 440, 190, 150, ac(t, k("yüksek") - .1, g), PEM); f.uyari("DOKTORA GÖRÜN", t > g)


def sonraki(a): from bolum21 import caydan; a[:] = mutfak(); koy(a, caydan(), 40, 170)
@B
def s10(f, t, d, k): siradaki(f, t, d, k, sonraki, "KAYNAR SU")


SES = [(1, .1, "kapi", 1), (1, "dikildi", "pit", 1, -.8), (2, "minicik", "pit", 1), (3, "sinirlerle", "elektrik", .6), (4, "dikilir", "kopus", .4, -.5), (4, "tepe", "pit", 1), (5, "Dik", "kumas", .7), (6, "kabarır", "kedi", 1, -.4), (7, "Korku", "agir", .7), (7, "dokunaklı", "ney", 1), (8, .4, "pit", 1), (8, "yeni", "fokur", .5), (9, .2, "nefes", .6), (9, "doktora", "agir", .7)]
FON = [(1, 1, "ruzgar", 1), (2, 4, "ugultu", .9), (5, 5, "ruzgar", 1), (6, 6, "kus", 1), (7, 7, "gece", .8), (8, 8, "ugultu", .9), (9, 9, "ates", .6), (10, 10, "mutfak", 1)]
if __name__ == "__main__": B.calis(SES, FON)
