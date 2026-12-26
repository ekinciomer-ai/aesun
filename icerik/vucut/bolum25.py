from sahne import *
from bolum01 import holo
B = Bolum(25, bas={1: .7})
def kriz(a, t, bg=None):
    a[:] = avlu() if bg is None else bg; x = 1.5 * math.sin(t * 38); adam(a, "sik", dx=x); ust(a, uzuv([(292, 340), (326, 420), (300, 452), (216, 404)], [30, 27, 24, 21])); koy(a, yumruk_el(208, 398, 27)); yumusak(a, np.clip(1.2 - np.hypot((XX - 206) / 84, (YY - 392) / 84), 0, 1) * (.5 + .2 * math.sin(t * 6)), C("#ff1a1a")); damlalar(a, t * .6, 8, lambda i, u: (128 + (i * 29) % 104, 120 + 150 * u), "#c8ecff", 3.5)
def buyuk_kalp(a, t, hz=1.2, olu=0., bg=None, durgun=0):
    """ekranı dolduran kalp; olu: kararan bölge 0..1. Dönüş: (x0,y0,ölçek)"""
    a[:] = (karanlik() * .8).astype(np.uint8) if bg is None else bg; b = (t * hz) % 1; K = 0 if durgun else [0, 1, 3, 2, 1, 0, 0, 0][int(b * 8)]; s = olcek(kalp(K), 1.7); x0, y0 = 180 - s.shape[1] / 2, 320 - s.shape[0] / 2; koy(a, s, x0, y0)
    if olu: m = np.zeros((H, W), bool); q = s[..., 3] > 0; yy, xx = np.where(q); m[np.clip(yy + int(y0), 0, H - 1), np.clip(xx + int(x0), 0, W - 1)] = True; u = np.clip(1.25 - np.hypot((XX - 196) / (30 + 76 * olu), (YY - 444) / (30 + 80 * olu)), 0, 1); yumusak(a, np.clip(u * 1.8, 0, 1) * m * .85, C("#4a4450"))
    return x0, y0
def KD(p): return [(180 + (x - 100) * 1.7, 320 + (y - 110) * 1.7) for x, y in p]
def plakli(a, t, plak=0., catlak=0., pih=0., hiz=90):
    """kalp damarı boyuna kesit: plak alt duvarda büyür; pih: pıhtı doluluğu 0..1"""
    a[:] = damar_zemin(1.); ust_y = 400 - 122 * plak * np.exp(-((XX[0] - 186) / 86) ** 2); acik = 1 - pih; v = hiz * (1 - .6 * plak) * acik
    for i in range(14):
        x = (i * 44 + t * v) % 420 - 30; 
        if pih > .6: x = 110 - (i * 23) % 130 + 3 * math.sin(t * 4 + i)
        y = 250 + (i * 37) % 130; lim = 400 - 122 * plak * math.exp(-((x - 186) / 86) ** 2) - 20; y = min(y, lim - (i % 3) * 14); hucre(a, alyuvar(int(t * 6 + i) % 16, 15), x, max(244, y))
    m = (YY > ust_y) & (YY < 422); plak > .03 and (a.__setitem__(m, boya(.62 + .12 * np.sin(XX / 7) * np.sin(YY / 6) - (YY - 320) / 500, ramp("#f0c850"))[m]), a.__setitem__(np.abs(YY - ust_y) < 2.2, C("#8a4a1a")))
    if catlak: c = (np.abs(XX - 186 + 6 * np.sin(YY / 6)) < 9 * catlak * np.clip((400 - YY) / 90, 0, 1)) & (YY > ust_y - 2) & (YY < 390); a[c] = C("#5a0a18")
    n = int(26 * pih); [hucre(a, pulcuk(i % 3, 1), 138 + (i % 7) * 16 + (i // 7 % 2) * 7, 274 - (i // 7) * 15 + 6 * math.sin(i)) for i in range(n)]


@B
def s1(f, t, d, k): z = k("Kalbinde") - .1; kriz(f.a, t); f.kam(t, d, (180, 290, 1.0), (195, 340, 1.5) if t < z else (192, 310, 1.55), sars_=(1.5 * math.sin(t * 9), 0)); f.et("AĞIR BASKI", 80, 130, 196, 390, ac(t, .5, k("Kolu")), PEM); f.et("KOL UYUŞTU", 80, 130, 60, 440, ac(t, k("Kolu"), k("soğuk")), TUR); f.et("SOĞUK TER", 80, 130, 150, 160, ac(t, k("soğuk"), z), MAV)
@B
def s2(f, t, d, k):
    g = k("Onu") - .1; buyuk_kalp(f.a, t); a = f.a; Y = yolu(KD(KDAMAR)); Z = yolu(KD([(114, 124), (144, 140), (156, 160)])); t > g and [(cizgi(a, q, C("#ffe04a"), 6), nabiz(a, q, (t * .9 + j * .5) % 1.1, C("#ff4a3a"), 7)) for q in (Y, Z) for j in range(2)]; f.kam(t, d, (180, 320, 1.0), (185, 330, 1.45)); f.et("KASI DA KAN İSTER", 180, 110, 150, 400, ac(t, k("kendi") - .1, g), TUR); f.et("KALBİN KENDİ DAMARI", 180, 110, 204, 350, ac(t, g + .1), SARI)
@B
def s3(f, t, d, k): q = pr(t, .3, d - .5); plakli(f.a, t, .15 + .75 * q); f.kam(t, d, (180, 320, 1.1), (180, 330, 1.45)); f.saat("%d. YIL" % (1 + 19 * q), t); f.et("YAĞLI PLAK", 180, 460, 186, 370, ac(t, k("yağlı") - .2, k("Yol")), SARI); f.et("YOL DARALDI", 180, 460, 186, 262, ac(t, k("Yol")), PEM)
@B
def s4(f, t, d, k): z = k("çatlar") - .1; h = k("üstüne") - .3; plakli(f.a, t, .9, eout((t - z) / .25), .75 * pr(t, h, d - .3)); 0 < t - z < .35 and yildiz(f.a, 186, 292, 30 + (t - z) * 120, n=9); f.kam(t, d, (180, 330, 1.3), (180, 300, 1.7), sars_=sars(t - z, 10)); f.et("PLAK ÇATLADI", 180, 470, 186, 300, ac(t, z + .1, h), PEM); f.et("PIHTI KURULUR", 180, 470, 184, 262, ac(t, h + .2), TUR)
@B
def s5(f, t, d, k):
    g = k("kalbin") - .1; a = f.a
    if t < g: plakli(a, t, .9, 1, .75 + .25 * ease(t)); f.kam(t, g, (180, 300, 1.7), (180, 300, 1.4)); f.et("DAMAR TIKANDI", 180, 460, 184, 258, ac(t, .3), PEM)
    else: buyuk_kalp(a, t, 1.5, .5 * ease((t - g) / 1.2)); top(a, *KD([(112, 130)])[0], 9, C("#3a1a10")); f.kam(t - g, d - g, (180, 320, 1.05), (190, 390, 1.5), .3); f.et("OKSİJENSİZ BÖLGE", 180, 110, 196, 440, ac(t, g + .5), C("#d8d0e8"))
@B
def s6(f, t, d, k): q = pr(t, .2, d - .3); buyuk_kalp(f.a, t, 1.7, .4 + .6 * q); f.kam(t, d, (190, 380, 1.15), (190, 400, 1.55), sars_=(1.5 * math.sin(t * 40) * q, 0)); f.saat("%d DK" % (90 * q), t); cubuk(f.h, 100, 140, 220, 1 - .6 * q, "CANLI KAS", "#7aff9a" if q < .5 else "#ff7a5a"); f.et("HER DAKİKA DEĞERLİ", 180, 470, 196, 440, ac(t, k("her") - .2), SARI)


@B
def s7(f, t, d, k):
    g = k("Bazı") - .1; a = f.a
    if t < g: a[:] = holo(); [(lambda q: (yumusak(a, np.clip(1.3 - np.hypot((XX - x) / rx, (YY - y) / ry), 0, 1) * q * (.6 + .15 * math.sin(t * 7)), C("#ff2a1a")), q > .5 and f.et(ad, ex, ey, x, y, ac(t, k(w)), PEM)))(ease((t - k(w) + .2) / .5)) for x, y, rx, ry, w, ad, ex, ey in ((200, 380, 60, 60, "Ağrı", "GÖĞÜS", 90, 460), (302, 420, 34, 130, "kola", "KOL", 270, 130), (180, 250, 44, 24, "çeneye", "ÇENE", 80, 130))]; f.kam(t, g, (180, 320, 1.0), (190, 320, 1.15))
    else: a[:] = avlu(); adam(a, "endise", dy=6 * math.sin(t * 5)); yumusak(a, np.full((H, W), .15), C("#202848")); f.kam(t - g, d - g, (180, 290, 1.0), (180, 240, 1.35), .3); f.et("NEFES DARLIĞI", 90, 440, 180, 330, ac(t, k("nefes") - .1, k("halsizlik") - .1), TUR); f.et("HALSİZLİK", 180, 440, 180, 200, ac(t, k("halsizlik") - .1), MAV)
@B
def s8(f, t, d, k):
    g = k("Bu,") - .1 if False else k("hastanede") - .7; a = f.a
    if t < g: q = ease((t - .3) / 1.2); plakli(a, t, .9 - .55 * q, 1 - q, 1 - q, 120); f.kam(t, g, (180, 300, 1.5), (180, 320, 1.1)); f.et("DAMAR AÇILDI", 180, 460, 186, 280, ac(t, .8), YESL)
    else: buyuk_kalp(a, t, 1.1, .3, avlu()); tabela(a, 180, 120); f.kam(t - g, d - g, (180, 320, 1.0), (180, 300, 1.12), .3); f.et("KASIN ÇOĞU KURTULUR", 180, 480, 160, 380, ac(t, g + .3), YESL)


@B
def s9(f, t, d, k): g = k("Hemen") - .1; h = k("Arabayı") - .1; kriz(f.a, t); a = f.a; f.kam(t, d, (180, 300, 1.0), (185, 300, 1.2), sars_=sars(t - g, 8)); f.et("BEKLEME", 90, 130, 200, 390, ac(t, .3, g), PEM); f.uyari("112'Yİ ARA", t > g, y=418 if t < h else 340); t > h and (boyar(f.h, lambda e: (e.ellipse([140, 424, 220, 504], fill=C("#2a2a34"), outline=(255, 255, 255), width=3), e.ellipse([150, 434, 210, 494], fill=C("#8a94a4")), e.ellipse([168, 452, 192, 476], fill=C("#2a2a34")), e.rectangle([150, 460, 210, 468], fill=C("#2a2a34")))), carpi(f.h, 180, 464, 34))


def sonraki(a): from bolum26 import golge; golge(a, 0, 1.)
@B
def s10(f, t, d, k): siradaki(f, t, d, k, sonraki, "KORKU")


SES = [(1, .3, "agir", 1), (1, "Kalbinde", "pit", 1), (2, "Onu", "pit", 1), (3, "yağlı", "fokur", .8), (4, "çatlar", "sak", .6), (4, "üstüne", "fokur", .9), (5, "tıkarsa", "agir", .8), (6, "ölmeye", "agir", .7), (7, "kola", "pit", 1), (7, "sırta", "pit", 1), (7, "çeneye", "pit", 1), (7, "nefes", "soluk", .8), (8, .6, "fokur", 1), (8, "hastanede", "siren", .5), (9, "Hemen", "agir", 1)]
FON = [(1, 1, "kus", .8), (1, 6, "kalp", 1.4), (2, 6, "ugultu", .9), (7, 7, "ugultu", .7), (8, 8, "ekg", 1), (9, 9, "kalp", 1.3), (10, 10, "gece", 1)]
if __name__ == "__main__": B.calis(SES, FON)
