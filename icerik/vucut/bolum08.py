from sahne import *
from bolum05 import omurilik_kesit, noron, oda
B = Bolum(8, bas={1: 1.2})
def baldir(a, t, sert=0., ayak=0, bg=None, sis=0, kiz=0.):
    a[:] = gece() if bg is None else bg; b = bacak(ayak, sis); x = 2 * math.sin(t * 50) * sert; koy(a, b, x); m = b[..., 3] > 0
    if sert: q = np.clip(1.15 - np.hypot((XX - 136 - x) / 40, (YY - 262) / 90), 0, 1) * m; yumusak(a, q * .55 * sert, C("#ff3a3a")); boyar(a, lambda d: [d.line(spl([(124 + i * 13 + x, 196), (116 + i * 14 + x, 260), (128 + i * 12 + x, 330)], 8, False), fill=C("#b8404a"), width=2) for i in range(4)])
    if kiz: yumusak(a, np.clip(1.3 - np.hypot((XX - 170) / 90, (YY - 300) / 170), 0, 1) * m * .55 * kiz, C("#ff3030"))


@B
def s1(f, t, d, k):
    g = .8; q = t - g; baldir(f.a, t, ease(q / .3)); 0 < q < .3 and yildiz(f.a, 120, 262, 24 + q * 160); f.kam(t, d, (180, 330, 1.0), (150, 275, 1.75), sars_=sars(q, 9)); yuzkart(f.h, "rahat" if q < 0 else "bagir" if q < 1.8 else "sik"); 0 < q < 1.1 and yaz(f.h, 230, 170, "GIRT!", (255, 226, 80), 64, True, k=3); f.et("TAŞ GİBİ", 250, 440, 130, 262, ac(t, k("taş"), k("Peki")), PEM)


@B
def s2(f, t, d, k):
    g = k("Kasılınca") - .1; g2 = k("gevşeyince") - .2; q = ease((t - g) / .7) * (1 - ease((t - g2) / .7)) if t > g else .15 + .15 * math.sin(t * 3); kas_lif(f.a, q, t); f.kam(t, d, (180, 320, 1.5), (180, 320, 1.1)); f.et("KAYAN LİFLER", 180, 120, 180, 230, ac(t, .5, g)); f.et("KISALIR", 180, 120, 180, 230, ac(t, g + .2, g2), PEM); f.et("UZAR", 180, 120, 180, 230, ac(t, g2 + .2), MAV)


NY = yolu([(380, 60), (300, 80), (230, 70), (190, 110), (180, 168)])
def sinyalli(f, t, c=(255, 240, 74), hiz=2.4): Y = NY; sinir(f.a, Y); [nabiz(f.a, Y, (t * hiz + i / 3) % 1.05, c, 9) for i in range(3)]
@B
def s3(f, t, d, k): kas_lif(f.a, ease(t / .5), t, tit=2.5); sinyalli(f, t); f.kam(t, d, (190, 220, 1.35), (180, 320, 1.15)); (int(t * 5) % 3) and t > k("kasıl") - .2 and yaz(f.h, 110, 96, "KASIL!", (255, 226, 80), 48, True); f.et("KİLİTLENDİ", 180, 470, 180, 380, ac(t, k("kilitlenir") - .2), PEM)


@B
def s4(f, t, d, k):
    a = f.a; kas_lif(a, 1, t, tit=2); yumusak(a, np.full((H, W), .25 + .1 * math.sin(t * 7)), C("#ff2020"))
    for i in range(5):
        Y = yolu([(40 + i * 70, 420 - (i % 2) * 90), (56 + i * 62, 300), (90 + i * 46, 200), (180, 60), (180, -10)]); tup(a, Y[::6] + [Y[-1]], 3, C("#ffd24a")); top(a, *Y[0], 9 + 3 * abs(math.sin(t * 9 + i)), C("#ff6a3a")); [boyar(a, lambda e: e.line([Y[0][0], Y[0][1], Y[0][0] + 20 * math.cos(q + i), Y[0][1] + 20 * math.sin(q + i)], fill=C("#ffd24a"), width=3)) for q in (.4, 1.4, 2.5)]; nabiz(a, Y, (t * 1.2 + i * .2) % 1.1, C("#ff5a4a"), 8)
    f.kam(t, d, (180, 360, 1.4), (180, 300, 1.05)); yuzkart(f.h, "sik"); f.et("AĞRI UCU", 230, 470, 180, 332, ac(t, k("ağrı") - .2), TUR)


def kart(f, i, t0, t, ad, ciz):
    q = eout((t - t0) / .4)
    if q <= 0: return
    y = 112 + i * 134; x = lerp(400, 30, q); boyar(f.a, lambda e: (e.rounded_rectangle([x, y, x + 300, y + 120], 10, fill=C("#26204a"), outline=(255, 255, 255), width=3))); ciz(f.a, x + 62, y + 60); q > .9 and yaz(f.h, 226, y + 40, ad, (255, 255, 255), 40, True)
def su_bardak(a, x, y, p): ust(a, sekil([(x - 24, y - 40), (x + 24, y - 40), (x + 18, y + 42), (x - 18, y + 42)], 8, ramp("#c8e8f8"))); h = 76 * p; boyar(a, lambda e: e.polygon([(x - 15 - 5 * p, y + 38 - h), (x + 15 + 5 * p, y + 38 - h), (x + 15, y + 38), (x - 15, y + 38)], fill=C("#3a9ae8")))
@B
def s5(f, t, d, k):
    def yuz(a, x, y): s = olcek(kafa("endise")[30:250, 80:280], .46); koy(a, s, x - s.shape[1] / 2, y - s.shape[0] / 2)
    def kas(a, x, y): ust(a, uzuv([(x - 44, y + 20), (x, y), (x + 44, y - 20)], [5, 24 + 2 * math.sin(t * 9), 5], ramp("#e0404a"), [([(x - 20, y + 4), (x + 20, y - 14)], 3, 3)]))
    f.a[:] = (gece() * .55).astype(np.uint8); kart(f, 0, k("yorgunluk") - .2, t, "YORGUNLUK", yuz); kart(f, 1, k("susuzluk") - .2, t, "SUSUZLUK", lambda a, x, y: su_bardak(a, x, y, .15 + .1 * math.sin(t * 3))); kart(f, 2, k("gergin") - .2, t, "GERGİN KAS", kas); f.kam(t, d, (180, 320, 1.0), (180, 320, 1.05)); t < k("Ama") and yaz(f.h, 180, 250, "NEDENİ?", (255, 226, 110), 64, True, k=3)


@B
def s6(f, t, d, k):
    g = k("çek") - .5; q = ease((t - g) / .8); baldir(f.a, t, 1 - .7 * q, round(4 * q)); o = 6 * math.sin(t * 5); boyar(f.a, lambda e: okk(e, 268 - 20 * q, 440 - 40 * q + o, -110, 80, w=13)) if t > g - .3 else None; f.kam(t, d, (190, 380, 1.1), (200, 420, 1.3)); yuzkart(f.h, "sik" if q < .8 else "endise"); f.et("AYAK UCU KENDİNE", 200, 470 if False else 200, 290, 520 - 40 * q, ac(t, g), YESL)


@B
def s7(f, t, d, k):
    g = k("Gevşe") - .1; a = f.a
    if t < g: a[:] = omurilik_kesit(); Y = yolu([(-10, 560), (60, 470), (60, 300), (120, 250), (150, 300)]); tup(a, Y[::6] + [Y[-1]], 4, C("#8ad0ff")); noron(a, 150, 306, 17, C("#6ab0ff"), t, t > k("haber")); nabiz(a, Y, (t * 1.1) % 1.1, C("#8affff"), 9); f.kam(t, g, (120, 420, 1.3), (170, 310, 1.3)); f.et("OMURİLİK", 220, 150, 160, 300, ac(t, .5), MAV)
    else: q = ease((t - k("lifler") + .3) / .9); kas_lif(a, 1 - q, t, tit=2 * (1 - q)); sinyalli(f, t, C("#8affa8"), 1.2); f.kam(t - g, d - g, (180, 260, 1.3), (180, 320, 1.1)); yaz(f.h, 120, 96, "GEVŞE!", (154, 255, 176), 48, True); f.et("LİFLER AYRILDI", 180, 470, 180, 380, ac(t, k("ayrılır") - .3), YESL)


@B
def s8(f, t, d, k):
    baldir(f.a, t, .25, 0, oda()); koy(f.a, el_yan(.2), 60 + 5 * math.sin(t * 5), -60 + 34 * math.sin(t * 5)); g = k("su", 0) - .3
    if t > g: q = eout((t - g) / .4); su_bardak(f.a, lerp(-60, 60, q), 430, 1 - .7 * pr(t, g + .5, d))
    f.kam(t, d, (180, 300, 1.05), (165, 320, 1.25)); f.et("HAFİFÇE OV", 180, 150, 160, 240, ac(t, k("ov") - .4), YESL); f.et("SU İÇ", 80, 200, 62, 400, ac(t, g + .3), MAV)


@B
def s9(f, t, d, k):
    g = k("bacağın") - .2; q = ease((t - g) / 1.2); baldir(f.a, t, 0, 0, oda(), round(16 * q), q); f.kam(t, d, (180, 320, 1.05), (165, 310, 1.35), sars_=sars(t - k("doktora"), 6)); f.et("ŞİŞ VE KIRMIZI", 200, 150, 140, 270, ac(t, g + .5, k("doktora")), PEM); f.uyari("DOKTORA GÖRÜN", t > k("doktora"))
    for i in range(4): t < g and t > .3 + i * .25 and boyar(f.a, lambda e: e.arc([70 - i * 14, 210 - i * 14, 170 + i * 14, 320 + i * 14], 130, 230, fill=C("#ff5a5a"), width=4))


def sonraki(a): from bolum09 import kafaic; kafaic(a, 14, 0)
@B
def s10(f, t, d, k): siradaki(f, t, d, k, sonraki, "BEYİN SARSINTISI")


SES = [(1, .8, "kemik", .7), (1, .85, "darbe", .6), (1, "taş", "pit", 1), (2, "Kasılınca", "kopus", .4), (2, "gevşeyince", "fokur", .5), (3, "sinir", "elektrik", .7), (3, "kilitlenir", "agir", .8), (4, "ağrı", "elektrik", .5), (5, "yorgunluk", "vus", .7), (5, "susuzluk", "vus", .7), (5, "gergin", "vus", .7), (6, "çek", "vus", .7), (7, "haber", "elektrik", .5), (7, "ayrılır", "fokur", .8), (8, "su", "damla", .9), (9, "doktora", "agir", .8)]
FON = [(1, 1, "gece", 1), (5, 6, "gece", 1), (2, 4, "ugultu", .9), (7, 7, "ugultu", .9), (4, 4, "kalp", .8), (8, 9, "kus", .7), (10, 10, "kus", 1)]
if __name__ == "__main__": B.calis(SES, FON)
