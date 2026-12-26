from sahne import *
from bolum06 import ymask
B = Bolum(21, bas={1: 1.4})
@FC(2)
def caydan():
    a = bos(); g = ramp("#c8ccd8"); ust(a, uzuv([(212, 150), (262, 120), (284, 90)], [15, 12, 9], g)); ust(a, sekil(spl([(70, 90), (200, 90), (226, 150), (220, 210), (50, 210), (44, 150)], 6), 60, g)); ust(a, sekil(spl([(96, 64), (174, 64), (204, 92), (66, 92)], 6), 20, g)); top(a, 135, 56, 11, C("#3a2a2a")) if False else ust(a, sekil(spl([(124, 44), (146, 44), (150, 64), (120, 64)]), 10, ramp("#4a3a3a"))); ust(a, sekil(spl([(44, 110), (8, 120), (4, 180), (46, 190), (46, 174), (22, 166), (24, 134), (46, 128)], 6), 8, ramp("#4a3a3a"))); return a[:230, :300]
def dok(a, t, x0, y0, y1, n=30):
    for i in range(n): u = (t * 2.2 + i / n) % 1; x = x0 - 60 * u + 5 * math.sin(i * 7); y = lerp(y0, y1, u * u); boyar(a, lambda e: e.line([x, y, x - 3, y + 16], fill=C("#d8f0ff") if i % 2 else C("#8ad0f4"), width=5))
def buhar(a, t, x, y, n=5): [yumusak(a, np.clip(1 - np.hypot((XX - x - (i - n / 2) * 34 - 8 * math.sin(t * 2 + i)) / 30, (YY - y + (t * 60 + i * 50) % 200) / 32), 0, 1) * .45 * (1 - ((t * 60 + i * 50) % 200) / 200), (255, 255, 255)) for i in range(n)]
def yanik(a, derin, t, kab=0., siy=0., bg=None):
    """deri kesiti; derin: ısının indiği y; kab: su kabarcığı 0..1"""
    b = Kesit(0, 0, t).ciz(bg=mutfak() if bg is None else bg); h = 62 * kab * np.exp(-((XX - 180) / 74.) ** 4); a[:] = b
    m = (YY > 248) & (YY < derin + 8 * np.sin(XX / 21 + t * 2)); yumusak(a, m * np.clip(1 - (YY - 250) / max(20, derin - 230), .25, 1) * .62, C("#ff2a1a"))
    if siy: yumusak(a, m * np.clip(1 - np.abs(XX - 180) / 150, 0, 1) * siy * .8, C("#4a2a1a"))
    if kab > .02: c = a.copy(); yy = np.clip(YY + h, 0, H - 1).astype(int); u = (YY < 288 - h) & (YY > 244 - h) & (h > .5); a[u] = c[yy, XX.astype(int)][u]; s = (YY >= 288 - h) & (YY < 288) & (h > 1); a[s] = boya(.6 + .1 * np.sin(XX / 13 + t * 2) - (YY - 260) / 300, ramp("#f0d890"))[s]
KAT = ("ÜST KAT", "ALT KAT", "YAĞ")


@B
def s1(f, t, d, k):
    g = .7; z = k("Derinin") - .1; b, m = kol_yakin(); a = f.a; a[:] = b; q = ease((t - g) / .8); der = lerp(0, -46, q) if t < 3 else lerp(-46, 0, ease((t - 3) / .6)); r = np.clip(1.3 - np.hypot((XX - 170) / 90, (YY - 330) / 130), 0, 1) * m; yumusak(a, r * .65 * pr(t, g + .5, g + 1.6), C("#ff2418")); g + .3 < t < 3 and (dok(a, t, 212, 150, 330), damlalar(a, t * 2, 16, lambda i, u: (156 + (i - 8) * 16 * u, 330 - 50 * math.sin(u * 3) + 120 * u * u), "#d8f0ff", 3.5)); t > g + .5 and buhar(a, t, 170, 330)
    s = don(caydan(), der); koy(a, s, 250 - s.shape[1] / 2 + 260 * ease((t - 3) / .7) - 60, 90 - s.shape[0] / 2); t > g + .4 and yuzkart(f.h, "bagir" if t < z else "sik", y=440 if False else 92); f.kam(t, d, (180, 270, 1.0), (170, 320, 1.3), sars_=sars(t - g - .5, 10)); t > z and yaz(f.h, 226, 110, "KAÇINCI KAT?", (255, 226, 80), 44, True, k=3)


@B
def s2(f, t, d, k): f.a[:] = Kesit(0, 0, t).ciz(bg=mutfak()); f.kam(t, d, (180, 280, 1.5), (180, 320, 1.15)); f.et("ÜST KAT: İNCE ÖRTÜ", 180, 140, 180, 268, ac(t, k("Üstte") - .1, k("altında")), SARI); f.et("ALT KAT: DAMAR VE SİNİR", 180, 140, 180, 330, ac(t, k("altında")), PEM)
def derece(f, t, p, n, c): t > p and (kutu(f.h, 110, 88, 140, 50), yaz(f.h, 180, 96, n + ". DERECE", c, 32, True, kon=None))
@B
def s3(f, t, d, k): q = ease((t - .3) / 1.2); yanik(f.a, lerp(248, 288, q), t); buhar(f.a, t, 180, 246, 4); f.kam(t, d, (180, 300, 1.2), (180, 280, 1.6)); f.et("KIZARIR VE ACIR", 180, 440, 180, 270, ac(t, k("kızarır") - .2), PEM); derece(f, t, k("birinci") - .1, "1", SARI)
@B
def s4(f, t, d, k): z = k("sızar") - .3; yanik(f.a, lerp(288, 372, ease(t / 1.2)), t, ease((t - z) / 1.3)); q = pr(t, z, z + 1); q > 0 and damlalar(f.a, t * .8, 14, lambda i, u: (110 + i * 11, 350 - 70 * u), "#ffe8a0", 3.5); f.kam(t, d, (180, 300, 1.4), (180, 280, 1.3)); f.et("SU TOPLAR", 180, 450, 180, 262, ac(t, k("toplar") - .3, k("çok")), SARI); f.et("ÇOK ACIR", 180, 450, 150, 330, ac(t, k("çok") - .1), PEM); derece(f, t, k("ikinci") - .1, "2", TUR)
@B
def s5(f, t, d, k):
    q = ease((t - .2) / 1.6); yanik(f.a, lerp(372, 434, q), t, 0, .3 + .7 * q); z = k("sinir") - .1
    for i in range(6): x = 40 + i * 56; cizgi(f.a, yolu([(x, 300), (x + 5, 350), (x - 3, 420)]), C("#5a4a40") if t > z else C("#ffd24a"), 4); top(f.a, x, 298, 7, C("#4a3a34") if t > z else C("#ffe04a"))
    t > z and [carpi(f.a, 40 + i * 56, 298, 9, w=4) for i in range(6)]; f.kam(t, d, (180, 330, 1.5), (180, 340, 1.15)); f.et("SİNİR UCU YANDI", 180, 480, 152, 298, ac(t, z + .1, k("acımayabilir") - .5), PEM); f.et("ACIMAYABİLİR", 180, 480, 180, 340, ac(t, k("acımayabilir") - .4), MAV); derece(f, t, .8, "3", PEM)


@B
def s6(f, t, d, k):
    g = k("En") - .1; yanik(f.a, 434, t, 0, 1.); f.kam(t, d, (180, 330, 1.3), (180, 330, 1.1)); L_ = (("1. DERECE", .5, "#ffd24a", .3), ("2. DERECE", 1., "#ff8a4a", .65), ("3. DERECE", .12, "#ff5a5a", 1.))
    if t < g: yaz(f.h, 180, 110, "ACI AZ = HAFİF?", (255, 255, 255), 44, True); t > .9 and (kutu(f.h, 110, 160, 140, 54), yaz(f.h, 180, 166, "YANLIŞ", (255, 120, 120), 44, True, kon=None))
    else: kutu(f.h, 30, 90, 300, 206); yaz(f.h, 180, 96, "ACI", (255, 255, 255), 32, True, kon=None); [cubuk(f.h, 44, 132 + i * 52, 272, v * pr(t, g + i * .25, g + .5 + i * .25), ad, c) for i, (ad, v, c, _) in enumerate(L_)]


@B
def s7(f, t, d, k):
    from bolum11 import muslukla; g = k("Buz") - .1; b, m = kol_yakin(); a = f.a; a[:] = b; yumusak(a, np.clip(1.3 - np.hypot((XX - 170) / 90, (YY - 330) / 130), 0, 1) * m * (.65 - .3 * pr(t, 0, g)), C("#ff2418")); 
    if t < g: muslukla(a, t); f.saat("%d DK" % (20 * pr(t, .8, g - .3)), t); f.et("SERİN, AKAN SU", 190, 450, 175, 250, ac(t, .3, 99), MAV)
    else: [ust(a, sekil(spl([(x, 250), (x + 60, 244), (x + 66, 306), (x + 4, 312)], 4), 18, ramp("#c8ecff"))) for x in (70, 130)]; ust(a, sekil(spl([(210, 236), (276, 236), (280, 300), (206, 300)], 4), 14, ramp("#f8e070"))); carpi(a, 132, 280, 44); carpi(a, 243, 270, 44); f.et("BUZ", 100, 440, 130, 300, ac(t, g + .1), PEM); f.et("YAĞ", 260, 440, 243, 296, ac(t, k("yağ")), PEM)
    f.kam(t, d, (175, 280, 1.05), (175, 300, 1.25))


@B
def s8(f, t, d, k):
    g = k("Deriye") - .1; a = f.a
    if t < g: a[:] = mutfak(); koy(a, el_avuc(0.)); q = ease((t - .7) / 1.1); y = lerp(262, 90, q); yumusak(a, np.clip(1.2 - np.hypot((XX - 180) / 100, (YY - 420) / 110), 0, 1) * .3, C("#ff2418")); boyar(a, lambda e: (e.ellipse([200, y - 9, 236, y + 13], outline=INK, width=9), e.ellipse([202, y - 7, 234, y + 11], outline=C("#ffd24a"), width=5))); f.kam(t, g, (180, 340, 1.0), (195, 260, 1.35)); f.et("YÜZÜK VE SAAT ÇIKSIN", 180, 460, 218, y + 6, ac(t, .3, 99), YESL)
    else: b, m = kol_yakin(); a[:] = b; ust(a, sekil(spl([(90, 200), (240, 190), (250, 400), (170, 430), (84, 410)], 5), 16, ramp("#6a8ad8"), [([(110, 230 + i * 36), (230, 226 + i * 36)], 3, 4) for i in range(5)])); x = 6 * math.sin(t * 7); koy(a, el_yan(.8), 170 + x, 0); carpi(a, 190, 300, 60); f.kam(t - g, d - g, (180, 310, 1.0), (185, 300, 1.25), .3); f.et("YAPIŞAN KUMAŞI ÇEKME", 180, 460, 170, 380, ac(t, g + .2), PEM)


@B
def s9(f, t, d, k): g = k("hemen"); z = k("yüzdeyse") - .3; a = f.a; a[:] = mutfak(); adam(a, "sik"); q = ease(t / 1.2); m = kafa("sik")[..., 3] > 0; yumusak(a, np.clip(1.2 - np.hypot((XX - 296) / 44, (YY - 420) / 120), 0, 1) * .6 * q, C("#ff2418")); t > z and yumusak(a, np.clip(1.2 - np.hypot((XX - 214) / 36, (YY - 200) / 46), 0, 1) * .65, C("#ff2418")); buhar(a, t, 250, 330, 4); f.kam(t, d, (180, 300, 1.0), (195, 250, 1.3), sars_=sars(t - g, 7)); f.et("BÜYÜK YANIK", 120, 430, 292, 420, ac(t, .2, k("derinse") - .2), PEM); f.et("DERİN YANIK", 120, 430, 292, 420, ac(t, k("derinse") - .2, z), TUR); f.et("YÜZDE", 90, 430, 214, 210, ac(t, z, g), PEM); f.uyari("112'Yİ ARA", t > g)


def sonraki(a): from bolum22 import topuk; topuk(a, 1., 0)
@B
def s10(f, t, d, k): siradaki(f, t, d, k, sonraki, "SU TOPLAYAN AYAK")


SES = [(1, 1.2, "sicra", .9), (1, 1.4, "cizir", 1), (1, "Derinin", "pit", 1), (2, "Üstte", "pit", 1), (2, "altında", "pit", 1), (3, .4, "cizir", .7), (3, "birinci", "pit", 1), (4, "sızar", "fokur", .9), (4, "ikinci", "pit", 1), (5, .3, "cizir", .9), (5, "sinir", "kopus", .5), (6, "En", "agir", .7), (7, "Buz", "buz", .8), (8, .8, "cam", .5), (8, "Deriye", "kumas", .8), (9, "hemen", "agir", .9)]
FON = [(1, 1, "mutfak", 1), (2, 6, "ugultu", .9), (4, 5, "kalp", .8), (7, 7, "akarsu", 1), (8, 9, "mutfak", 1), (10, 10, "kus", 1)]
if __name__ == "__main__": B.calis(SES, FON)
