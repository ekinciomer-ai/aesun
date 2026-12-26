from sahne import *
B = Bolum(16, bas={1: .8})
SX, SY_ = 22, 112
def kolda(a, t, dolu=0, bump=0., sinek=True, y=0, bg=None):
    b, m = kol_yakin(); a[:] = (b * [.72, .74, .95]).astype(np.uint8) if bg is None else b
    if bump: r = 18 + 26 * bump; h = np.hypot(XX - 176, (YY - 300) * 1.15); yumusak(a, np.clip(1.25 - h / (r * 1.8), 0, 1) * m * .55, C("#ff3a3a")); I = np.clip(1 - h / r, 0, 1); yumusak(a, np.clip(I * 1.6, 0, 1) * .5 * ((XX - 176 + YY - 300) < 0), (255, 232, 214)); yumusak(a, np.clip(I * 1.6, 0, 1) * .4 * ((XX - 176 + YY - 300) > 8), C("#a82a3a")); top(a, 176, 300, 3, C("#8a1a20"))
    sinek and koy(a, olcek(sivri(int(t * 20) % 2 if y else 0, dolu), 1.5), 176 - SX * 1.5, 300 - SY_ * 1.5 + y)


@B
def s1(f, t, d, k):
    g = k("Kolunda") - .1; a = f.a; z = k("dişi") - .5
    if t < g: a[:] = gece(); adam(a, "rahat", dy=2 * math.sin(t * 1.6)); u = ease(t / g); s = olcek(sivri(int(t * 22) % 2, 0), .5); koy(a, s, lerp(20, 270, u) + 16 * math.sin(t * 9), lerp(40, 330, u) + 14 * math.cos(t * 11)); yaz(f.h, 246, 60 - int(t * 14) % 24, "z", (200, 220, 255), 40); f.kam(t, g, (180, 270, 1.0), (240, 320, 1.4))
    else: kolda(a, t); f.kam(t - g, d - g, (200, 270, 1.0), (200, 260, 1.45), .4); f.et("SİVRİSİNEK", 90, 440, 200, 240, ac(t, g + .4, z)); f.et("DİŞİ", 90, 440, 200, 240, ac(t, z), PEM)


@B
def s2(f, t, d, k):
    g = k("yumurtaları") - .3; a = f.a; q = pr(t, .4, g); a[:] = gece(); s = olcek(sivri(int(t * 3) % 2, 1 if q > .5 else 0), 2.); koy(a, s, 14, 110 + 4 * math.sin(t * 3)); m = YY > 470 + 4 * np.sin(XX / 17 + t * 3); yumusak(a, m * .75, C("#2a6ab0")); n = int(24 * pr(t, g, g + 1.4)); [ust(a, uzuv([(96 + (i % 12) * 15, 452 + (i // 12) * 14), (98 + (i % 12) * 15, 470 + (i // 12) * 14)], [5, 6], ramp("#f0e8d0"), blur=1)) for i in range(n)]
    f.kam(t, d, (180, 230, 1.3), (180, 350, 1.12)); f.et("YALNIZ DİŞİ EMER", 180, 100, 210, 200, ac(t, .4, g), PEM); f.et("YUMURTA", 180, 400, 180, 456, ac(t, g + .5), SARI)


IG = [(-15, "#d8dce8"), (-9, "#a8b0c8"), (-3, "#ffd24a"), (3, "#7ac8f0"), (9, "#a8b0c8"), (15, "#d8dce8")]
def igneler(a, t, acik, y1, ara=1.):
    for i, (x, c) in enumerate(IG): X = 180 + x * lerp(.35, 1.6, acik) * ara; z = 9 * math.sin(t * 16 + i * 3.1) * (i in (0, 1, 4, 5)); cizgi(a, [(180 + x * .35, -10), (X, y1 - 70), (X, y1 + z)], C(c), 4)
@B
def s3(f, t, d, k):
    g = k("Bunlarla") - .1; K = Kesit(3, 0, t); a = f.a; a[:] = K.ciz(bg=gece()); q = ease((t - g) / (d - g - .2)); tup(a, [(-10, 392), (100, 384), (200, 396), (370, 386)], 13, C("#e0304a")); igneler(a, t, 1 - .6 * q, lerp(190, 384, q)); t < g and cizgi(a, [(160, -10), (152, 90)], C("#7a6450"), 7) ; t < g and cizgi(a, [(200, -10), (208, 90)], C("#7a6450"), 7)
    f.kam(t, d, (180, 160, 1.7), (180, 310, 1.35), sars_=(1.5 * math.sin(t * 40) * (t > g), 0)); f.et("6 İNCE PARÇA", 180, 440, 190, 150, ac(t, k("altı") - .2, g), SARI); f.et("DAMARI ARAR", 180, 440, 184, 386, ac(t, k("damarı") - .3), PEM)


@B
def s4(f, t, d, k):
    a = f.a; a[:] = damar_zemin(1.); akis(a, t, 90, 14); g = k("tükürüğünü") - .3; igneler(a, 0, .3, 330, 1.); damlalar(a, t * .6, 18, lambda i, u: (182 + 130 * u + 10 * math.sin(i), 330 + (i % 7 - 3) * 16 * u), "#8affc8", 5) if t > g else None; [hucre(a, alyuvar(i, 10), 172, 330 - 340 * ((t * .9 + i / 5) % 1)) for i in range(5)]
    f.kam(t, d, (180, 300, 1.2), (190, 330, 1.45)); f.et("TÜKÜRÜK", 180, 470, 220, 334, ac(t, g + .3, k("Tükürük,")), C("#a8ffd8")); f.et("PIHTIYI ÖNLER", 180, 470, 250, 330, ac(t, k("pıhtılaşmasını") - .3), C("#a8ffd8"))


@B
def s5(f, t, d, k):
    a = f.a; a[:] = Kesit(3, 0, t).ciz(bg=gece()); g = k("histamin") - .3; damlalar(a, t * .15, 16, lambda i, u: (110 + (i * 47) % 140 + 12 * math.sin(u * 6), 300 + (i * 29) % 70), "#8affc8", 4)
    for i in range(4): x, y = 60 + i * 80, 340 + 8 * math.sin(t * 5 + i); hucre(a, alarmci(int(t * 8 + i)), x, y); t > g and damlalar(a, t * .8 + i * .1, 9, lambda j, u: (x + math.cos(j * .7) * 50 * u, y - 10 + math.sin(j * .7) * 46 * u), "#ff8ac0", 3.5)
    f.kam(t, d, (180, 330, 1.7), (180, 320, 1.3)); f.et("SAVUNMA HÜCRESİ", 180, 150, 140, 336, ac(t, .5, g), TUR); f.et("HİSTAMİN", 180, 150, 158, 320, ac(t, g + .3), C("#ffb0d8"))


@B
def s6(f, t, d, k):
    g = k("Kabarık") - .3; a = f.a; q = ease((t - .4) / 1.4); h = 26 * ease((t - g) / 1.2) * np.exp(-((XX - 180) / 70) ** 2); b = Kesit(0, 0, t).ciz(bg=gece()); yy = np.clip(YY + h * np.clip((420 - YY) / 160, 0, 1) * (YY > 180), 0, H - 1).astype(int); a[:] = b[yy, XX.astype(int)]
    for i in range(6): x = 40 + i * 56; tup(a, [(x - 10, 372), (x - 8, 326), (x, 306), (x + 8, 326), (x + 10, 372)], 2.5 + 4 * q, C("#ff3a48"))
    for i in range(5): Y = yolu([(68 + i * 56, 290), (74 + i * 54, 360), (180, 480), (180, 640)]); cizgi(a, Y, C("#ffd24a"), 3); nabiz(a, Y, (t * .9 + i * .2) % 1.1, C("#fff04a"), 6)
    yumusak(a, np.clip(1 - np.hypot((XX - 180) / 120, (YY - 290) / 80), 0, 1) * .4 * q, C("#ff2a3a")); f.kam(t, d, (180, 330, 1.5), (180, 280, 1.2)); f.et("DAMAR GENİŞLER", 180, 450, 152, 330, ac(t, k("genişletir") - .5, k("kaşıntı")), PEM); f.et("KAŞINTI SİNYALİ", 180, 450, 180, 480, ac(t, k("kaşıntı"), g), SARI); f.et("KABARIK YUMRU", 180, 150, 180, 226, ac(t, g + .2), TUR)


@B
def s7(f, t, d, k):
    g = k("Kaşıntı") - .2; w = math.sin(t * 15) * (t < g); kolda(f.a, t, 0, .4 + .6 * pr(t, .5, d - .5), False, bg=1); koy(f.a, don(el_yan(.7), 0), 104 + 14 * w, -14 + 8 * w + 150 * ease((t - g) / .5)); [boyar(f.a, lambda e: e.line([120 + i * 26, 250, 128 + i * 26, 340], fill=C("#e84a4a"), width=2)) for i in range(4)] if t > 1.4 else None; yuzkart(f.h, "rahat" if t < k("ama") else "sik"); f.kam(t, d, (185, 310, 1.05), (180, 300, 1.45)); f.et("DAHA ÇOK HİSTAMİN", 200, 450, 176, 300, ac(t, k("daha") - .1, g), C("#ffb0d8")); f.et("KAŞINTI BÜYÜR", 200, 450, 176, 300, ac(t, g + .1), PEM)


@B
def s8(f, t, d, k):
    g = k("Soğuk,") - .2; q = ease((t - .8) / .6); kolda(f.a, t, 0, 1 - .5 * pr(t, g, d), False, bg=1); koy(f.a, sekil(spl([(90, 250), (180, 236), (270, 246), (280, 320), (262, 376), (180, 386), (96, 372), (82, 310)]), 26, ramp("#8ac8f0"), [(spl([(100, 280 + i * 32), (180, 270 + i * 32), (264, 284 + i * 32)], 6, False), 3, 5) for i in range(3)]), 0, lerp(-420, 0, q)); q >= 1 and damlalar(f.a, t * .4, 9, lambda i, u: (100 + i * 20, 384 + 120 * u * u), "#aee8ff", 3.5); f.kam(t, d, (180, 320, 1.05), (180, 310, 1.35)); f.et("SOĞUK BEZ", 180, 150, 180, 260, ac(t, k("soğuk") - .1), MAV); yuzkart(f.h, "sik" if t < 1.4 else "rahat") if t > g else None


@B
def s9(f, t, d, k):
    a = f.a; a[:] = gece(); g = k("yüzün") - .3; h = k("hemen"); q = ease((t - g) / 1.) if t > g else 0; ust(a, beden_poz()); s = kafa("endise"); s2_ = np.asarray(Image.fromarray(s[30:250, 70:290]).resize((int(220 * (1 + .16 * q)), int(220 * (1 + .04 * q))), Image.NEAREST)); koy(a, s2_, 180 - s2_.shape[1] / 2, 30 - 5 * q + 2 * math.sin(t * 7)); yumusak(a, np.clip(1 - np.hypot((XX - 180) / 90, (YY - 170) / 90), 0, 1) * .35 * q, C("#ff2a3a")); f.kam(t, d, (180, 270, 1.05), (180, 210, 1.3), sars_=sars(t - h, 6)); f.et("NEFES DARALIR", 180, 410, 180, 330, ac(t, k("nefesin"), g), TUR); f.et("YÜZ ŞİŞER", 180, 410, 220, 190, ac(t, g + .2, h), PEM); f.uyari("112'Yİ ARA", t > h)


def sonraki(a): from bolum17 import diz; diz(a, 0, .8)
@B
def s10(f, t, d, k): siradaki(f, t, d, k, sonraki, "ÇIKAN DİZ")


SES = [(1, .1, "sinek", 1), (1, "Kolunda", "sinek", .8), (1, "dişi", "pit", 1), (2, "yumurtaları", "pit", 1), (3, "altı", "pit", 1), (3, "Bunlarla", "testere", .5), (4, "tükürüğünü", "fokur", .8), (5, "histamin", "fokur", .7), (6, "genişletir", "kopus", .4), (6, "Kabarık", "pit", 1), (7, .2, "kasi", .8), (7, 1.3, "kasi", .8), (7, "Kaşıntı", "agir", .6), (8, 1.3, "sicra", .4), (9, "hemen", "agir", .8)]
FON = [(1, 2, "gece", 1), (9, 9, "gece", 1), (3, 6, "ugultu", .9), (7, 8, "gece", .7), (4, 4, "kalp", .8), (10, 10, "kus", 1)]
if __name__ == "__main__": B.calis(SES, FON)
