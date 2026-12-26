from sahne import *
B = Bolum(36, bas={1: .5})
@FC(6)
def _bagdas(ifade="rahat"):
    """bağdaş kurmuş Kemal, sofranın arkasında"""
    b = bos(); s = tam_boy(ifade, 0).copy(); s[280:] = 0; koy4(b, s, 50, 60)
    for q in (-1, 1): ust(b, uzuv([(180 + q * 30, 330), (180 + q * 104, 372), (180 + q * 40, 402)], [30, 26, 20], ramp("#2a4a8a"))); ust(b, uzuv([(180 + q * 40, 402), (180 - q * 34, 414)], [18, 14], ramp("#2a4a8a"))); ust(b, uzuv([(180 - q * 34, 414), (180 - q * 66, 420)], [13, 11]))
    return b
@FC(1)
def _kilim():
    a = mutfak().copy(); q = YY > 400; k = (np.abs((XX % 60) - 30) + np.abs((YY % 60) - 30)); a[q] = boya(.62 + .04 * np.sin(XX * 1.5) - (YY - 400) / 900, ramp("#b83a3a"))[q]; m = q & (np.abs(k - 22) < 4); a[m] = C("#f0d890"); m = q & (k < 10); a[m] = C("#2a5a9a"); boyar(a, lambda e: e.line([0, 400, 360, 400], fill=INK, width=4)); return a
def sofra(a, t, ifade="rahat"):
    a[:] = _kilim(); koy(a, _bagdas(ifade), 0, 2 * math.sin(t * 3)); m = np.hypot((XX - 180) / 150, (YY - 506) / 46); a[m < 1.06] = INK; q = m < 1.03; a[q] = boya(.75 - (XX - 180) / 900 + .04 * np.sin(m * 40), ramp("#c89a5a"))[q]
    for x, y, c in ((100, 500, "#e8a03a"), (180, 520, "#f8f4ec"), (258, 498, "#5aa84a")): e = np.hypot((XX - x) / 36, (YY - y) / 13); a[e < 1.1] = INK; a[e < 1] = C("#f4f4fa"); i = e < .72; a[i] = boya(.7 + .1 * np.sin(XX / 3) * np.sin(YY / 2), ramp(c))[i]
    buhar_ = [yumusak(a, np.clip(1 - np.hypot((XX - 180 - 6 * math.sin(t * 3 + i)) / 12, (YY - 490 + (t * 30 + i * 20) % 60) / 16), 0, 1) * .4, (255, 255, 255)) for i in range(3)]
SY = yolu([(168, -20), (160, 90), (150, 180), (166, 290), (176, 400), (190, 500), (286, 546)])
def bacakta(a, t, u=1., bas=0., renk="#a8e2ff", ayak=0, iz=1., kan=1., don=0):
    """içi görünen bacak: sinir (sarı) + damar (kırmızı); u: sinyalin ulaştığı yer; bas: diz altında baskı"""
    a[:] = (karanlik() * .8).astype(np.uint8); koy(a, bacak(ayak, 0, "#6a7ab8"), 0, 0); D = [(x + 26, y - 4) for x, y in SY]; n = len(D); c = int(n * .36)
    tup(a, D[:c:3] + [D[c]], 7, C("#e0303a")); tup(a, D[c::3] + [D[-1]], 2 + 5 * kan, C("#e0303a" if kan > .5 else "#7a4a6a")); sinir(a, SY, True, 9); [nabiz(a, SY, ((t * .9 + i / 4) % 1.05) * (u if u < 1 else 1), C(renk), 9) for i in range(4) if iz > .05]
    if bas: x, y = SY[c]; ust(a, sekil(spl([(x - 120, y - 40), (x - 40, y - 34), (x - 12 + 6 * bas, y), (x - 40, y + 34), (x - 120, y + 40)]), 30, ramp("#8a90a8"))); ust(a, sekil(spl([(x + 140, y - 40), (x + 70, y - 34), (x + 46 - 8 * bas, y), (x + 70, y + 34), (x + 140, y + 40)]), 30, ramp("#8a90a8")))
    if u < .5: yumusak(a, np.clip((YY - 330) / 160, 0, 1) * pmask(spl([(110, 280), (240, 280), (330, 540), (300, 580), (140, 580)])) * .5, C("#4a5070"))


@B
def s1(f, t, d, k):
    g = k("Kalkarken") - .2; h = k("Ayağı") - .1; a = f.a
    if t < g: sofra(a, t); f.kam(t, g, (180, 330, 1.0), (180, 350, 1.3)); f.saat("%d DK" % int(45 * pr(t, .2, g - .3)), t)
    elif t < h: a[:] = _kilim(); s = don(olcek(tam_boy("saskin", .5), .95), 7 * math.sin(t * 5)); koy(a, s, 180 - s.shape[1] / 2, 100); yumusak(a, np.clip(1.1 - np.hypot((XX - 214) / 34, (YY - 540) / 34), 0, 1), C("#5a6080")); f.kam(t - g, h - g, (180, 340, 1.0), (195, 440, 1.35), .3); f.et("HİS YOK!", 90, 130, 214, 530, ac(t, k("hissetmedi") - .3), PEM)
    else: a[:] = _kilim(); b = bacak(int(2 * math.sin(t * 4))); s = b.copy(); m = (YY > 420) & (b[..., 3] > 0); s[m & (TH_(b) > .35)] = 0; koy(a, s); f.kam(t - h, d - h, (190, 400, 1.1), (210, 480, 1.6), .3); yaz(f.h, 180, 96, "AYAĞIM NEREDE?", (255, 226, 110), 48, True, k=3)
def TH_(b): return np.tile(np.array([[0, .5, .12, .62], [.75, .25, .87, .37], [.18, .68, .06, .56], [.93, .43, .81, .31]]), (160, 90))
@B
def s2(f, t, d, k): bacakta(f.a, t); g = k("kablo") - .3; f.kam(t, d, (190, 320, 1.0), (180, 340, 1.4)); f.et("SİNİR", 90, 130, 154, 200, ac(t, .5, g), SARI); f.et("BİR KABLO GİBİ", 250, 470, 172, 370, ac(t, g), SARI)
@B
def s3(f, t, d, k): g = k("sıkışır") - .5; q = ease((t - .3) / (g + .5)); bacakta(f.a, t, 1 if t < g else .5, .1 + .9 * q, kan=1 - .6 * q); boyar(f.a, lambda e: [okk(e, 160 + s * (120 - 8 * math.sin(t * 7)), 190, 0 if s < 0 else 180, 44) for s in (-1, 1)]); f.kam(t, d, (180, 300, 1.1), (165, 215, 2.0), sars_=sars(t - g, 7)); f.et("SIKIŞTI", 180, 470, 158, 220, ac(t, g + .1), PEM)
@B
def s4(f, t, d, k): g = k("Sinyal") - .1; q = pr(t, .2, d - .4); bacakta(f.a, t, .48, 1., iz=1 - q, kan=.4 - .4 * q); f.kam(t, d, (165, 230, 1.5), (200, 410, 1.25)); f.et("KAN AZALDI", 90, 130, 186, 300, ac(t, .2, g), PEM); cubuk(f.h, 60, 92, 240, 1 - .92 * q, "SİNYAL", "#6ad0ff" if q < .6 else "#ff5a4a") if t > g else None; f.et("AYAK SESSİZ", 180, 470, 230, 530, ac(t, k("ayak") - .1), MAV)
@B
def s5(f, t, d, k): g = k("Kan") - .1; q = ease((t - .3) / .6); bacakta(f.a, t, lerp(.45, 1, pr(t, g + .4, d - .3)), 1 - q if q < .98 else 0, kan=pr(t, g - .2, g + .6), renk="#ffd24a"); f.kam(t, d, (165, 230, 1.6), (190, 340, 1.05)); f.et("BASKI BİTTİ", 90, 130, 160, 210, ac(t, .5, g), YESL); f.et("KAN GERİ GELDİ", 100, 130, 190, 320, ac(t, g + .2), PEM)
def igne(a, x, y, an, l=34): boyar(a, lambda e: (e.line([x, y, x + l * math.cos(an), y + l * math.sin(an)], fill=INK, width=5), e.line([x, y, x + l * math.cos(an), y + l * math.sin(an)], fill=(235, 240, 250), width=2))); top(a, x + l * math.cos(an), y + l * math.sin(an), 5, C("#ff5a4a"))
@B
def s6(f, t, d, k):
    g = k("Sen") - .1; a = f.a
    if t < g: bacakta(a, t, 1, 0, iz=0); r = np.random.default_rng(int(t * 9)); [nabiz(a, SY, u, C(c), 9 + 3 * (i % 2)) for i, (u, c) in enumerate(zip(r.uniform(.1, 1, 8), ("#ff4a3a", "#ffe03a", "#5affa0", "#6ad0ff") * 2))]; f.kam(t, g, (180, 330, 1.05), (185, 400, 1.4), sars_=(2 * math.sin(t * 43), 0)); f.et("KARIŞIK SİNYAL", 90, 130, 180, 420, ac(t, .3), SARI)
    else: a[:] = _kilim(); koy(a, bacak(0)); [igne(a, x + 2 * math.sin(t * 30 + i), y, an, 30 + 12 * abs(math.sin(t * 8 + i * 1.7))) for i, (x, y, an) in enumerate([(150, 500, 3.0), (146, 536, 2.8), (200, 480, -.6), (236, 508, -1.2), (268, 520, -1.3), (296, 532, -1.), (180, 562, 1.6), (230, 562, 1.5), (280, 562, 1.4), (212, 440, 0), (144, 440, 3.1)])]; f.kam(t - g, d - g, (200, 440, 1.2), (215, 510, 1.6), .3, sars_=(1.2 * math.sin(t * 50), 0)); f.et("İĞNE İĞNE", 270, 130, 250, 510, ac(t, k("iğne") - .2), PEM); yuzkart(f.h, "sik")
@B
def s7(f, t, d, k): g = k("his") - .2; a = f.a; bacakta(a, t, 1, 0, renk="#7affa8", ayak=int(2 * math.sin(t * 4)) if t > g else 0); f.kam(t, d, (190, 420, 1.4), (190, 320, 1.0)); cubuk(f.h, 60, 92, 240, .15 + .85 * pr(t, .2, g + .4), "HİS", "#7aff9a"); f.et("DÜZELDİ", 100, 470, 250, 530, ac(t, g + .2), YESL)
@B
def s8(f, t, d, k):
    g = k("Bileğin") - .1; h = k("Önce") - .1; a = f.a; a[:] = _kilim()
    if t < g: s = olcek(tam_boy("bak", math.sin(t * 6)), .95); koy(a, s, 60, 100); carpi(a, 180, 330, 80 * eout((t - .5) / .3) + 1, w=12); f.kam(t, g, (180, 340, 1.0), (180, 340, 1.2)); f.et("HEMEN YÜRÜME", 180, 480, 200, 480, ac(t, .4), PEM)
    elif t < h: koy(a, bacak(-3 - int(2 * math.sin(t * 12)))); yildiz(a, 190, 500, 34); f.kam(t - g, h - g, (190, 430, 1.2), (200, 480, 1.5), .3, sars_=sars(t - g, 9)); f.et("BİLEK DÖNEBİLİR", 180, 130, 190, 490, ac(t, g + .1), TUR)
    else: w = 3 * math.sin((t - h) * 5); koy(a, bacak(int(round(w)))); boyar(a, lambda e: okk(e, 330, 470 - 12 * w, 270 if math.cos((t - h) * 5) > 0 else 90, 44)); f.kam(t - h, d - h, (200, 430, 1.15), (215, 470, 1.4), .3); f.et("ÖNCE OYNAT", 90, 130, 270, 520, ac(t, h + .1), YESL)
@B
def s9(f, t, d, k): z = k("vücudunun") - .1; g = k("hemen") - .1; a = f.a; a[:] = avlu(); adam(a, "endise"); q = .45 + .2 * math.sin(t * 7); b = binary_dilation(kafa("endise")[..., 3] > 0) if t < z else ((beden_poz()[..., 3] > 0) | (kafa("endise")[..., 3] > 0)); yumusak(a, (b & (XX > 180)) * q, C("#5a4ae0")); f.kam(t, d, (180, 220, 1.4) if t < z else (180, 260, 1.2), (180, 290, 1.0), sars_=sars(t - g, 7)); f.et("YÜZDE", 280, 440, 214, 210, ac(t, .3, z), TUR); f.et("TEK YANDA", 270, 440, 270, 380, ac(t, z + .1, g), TUR); f.uyari("112'Yİ ARA", t > g)


def sonraki(a): from bolum37 import dugun; dugun(a, 0)
@B
def s10(f, t, d, k): siradaki(f, t, d, k, sonraki, "YÜKSEK SES")


SES = [(1, "Kalkarken", "kumas", .8), (1, "Ayağı", "pit", 1), (2, .4, "elektrik", .5), (3, "sıkışır", "agir", .8), (4, "Sinyal", "agir", .5), (5, .4, "buhar", .4), (5, "Kan", "fokur", .9), (6, .3, "elektrik", .8), (6, "iğne", "cizir", .7), (7, "his", "pit", 1), (8, .5, "pit", 1), (8, "Bileğin", "kemik", .5), (9, "hemen", "agir", .9)]
FON = [(1, 1, "mutfak", 1.1), (2, 5, "ugultu", .9), (6, 6, "mutfak", .7), (7, 7, "ugultu", .8), (8, 8, "mutfak", .9), (9, 9, "kus", .8), (10, 10, "carsi", .8)]
if __name__ == "__main__": B.calis(SES, FON)
