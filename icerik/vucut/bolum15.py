from sahne import *
from bolum01 import holo
B = Bolum(15, bas={1: 1.2})
def tarlada(a, t, q=0, ayak=0, sis=0, mor=0., isir=1):
    a[:] = tarla(); b = bacak(ayak, sis); koy(a, b, -10); m = b[..., 3] > 0
    if mor: M_ = np.roll(m, -10, 1); yumusak(a, np.clip(1.3 - np.hypot((XX - 170) / 90, (YY - 440) / (90 + 220 * mor)), 0, 1) * M_ * .6 * mor, C("#5a2070")); yumusak(a, np.clip(1.1 - np.hypot((XX - 190) / 40, (YY - 450) / 40), 0, 1) * M_ * .5 * mor, C("#c01838"))
    if q: s = yilan(isir, int(t * 6) % 2)[:, ::-1]; koy(a, s, lerp(360, 188, q), 400)
    return m
def isirik(a, x=186, y=452): [top(a, x + s * 7, y, 3.5, C("#8a0a1c")) for s in (-1, 1)]


@B
def s1(f, t, d, k):
    g = .85; q = t - g; z = k("kaçtı") - .5; tarlada(f.a, t, lerp(0, .7, ease(t / .5)) + .3 * ease((q + .12) / .12) if t < z else 1 - 1.2 * ease((t - z) / .8), 0, 0, 0, t < z); q > 0 and isirik(f.a); 0 < q < .3 and yildiz(f.a, 190, 452, 22 + q * 140); f.kam(t, d, (180, 330, 1.0), (195, 440, 1.75), sars_=sars(q, 11)); yuzkart(f.h, "bak" if q < 0 else "bagir" if q < 2 else "endise"); f.et("ENGEREK", 270, 150, 240, 430, ac(t, k("engereğe"), z), TUR); t > k("Zehir") and yaz(f.h, 236, 120, "NEREYE?", (190, 255, 110), 48, True)


ZHR = "#a8e03a"
def dis(a, y):
    for s in (-1, 1): ust(a, sekil(spl([(180 + s * 40 - 13, y - 150), (180 + s * 40 + 13, y - 150), (180 + s * 38 + 7, y - 40), (180 + s * 34, y), (180 + s * 34 - 6, y - 40)], 6), 12, ramp("#f8f4e0")))
@B
def s2(f, t, d, k):
    g = .7; a = f.a; K = Kesit(8 * (t > g) * math.exp(-(t - g) * 2), 0, t); a[:] = K.ciz(bg=tarla()); y = lerp(160, 338, ease(t / g)) - 260 * ease((t - k("Zehir", 0) if False else t - k("Zehir")) / .8); [boyar(a, lambda e: e.line([180 + s * 36, 250, 180 + s * 34, 336], fill=C("#5a0a18"), width=6)) for s in (-1, 1) if t > g]; dis(a, y); q = pr(t, g + .1, g + 2)
    for i in range(int(40 * q)): r = 6 + 8 * math.sqrt(i); top(a, 180 + (-34 if i % 2 else 34) + math.cos(i * 2.4) * r * .8, 346 + math.sin(i * 2.4) * r * .45, 4.5, C(ZHR))
    z = k("doğrudan") - .2; tup(a, [(-10, 470), (90, 476), (200, 466), (370, 474)], 14, C("#e0304a")); f.kam(t, d, (180, 250, 1.4), (180, 360, 1.25), sars_=sars(t - g, 8)); f.et("ZEHİR", 180, 150, 150, 346, ac(t, g + .6, z), C(ZHR)); f.et("KANA KARIŞMAZ", 180, 150, 200, 466, ac(t, z), PEM)


LF = yolu([(60, 400), (120, 380), (190, 398), (260, 380), (330, 330), (380, 250)])
@B
def s3(f, t, d, k):
    a = f.a; a[:] = boya(.45 + .07 * np.sin(XX / 13 + YY / 17) * np.sin(YY / 9), ramp("#d86a80")); [top(a, (i * 61) % 372, 90 + (i * 97) % 520, 15, C("#f0a8b0"), .7) for i in range(54)]; g = k("Oradan") - .1; tup(a, LF[::6] + [LF[-1]], 21, C("#7ac8b0")); tup(a, LF[::6] + [LF[-1]], 14, C("#d8fff0")); [boyar(a, lambda e: e.line([LF[i][0] - 9, LF[i][1] - 12, LF[i][0] + 4, LF[i][1], LF[i][0] - 9, LF[i][1] + 12], fill=C("#4a9a84"), width=3)) for i in range(8, len(LF) - 4, 14)]
    q = pr(t, 0, g)
    for i in range(46): r = (20 + 13 * math.sqrt(i) * 1.6) * (.3 + .7 * q); x, y = 130 + math.cos(i * 2.4 + t * .2) * r, 270 + math.sin(i * 2.4 + t * .2) * r * .9; u = pr(t, g + i * .03, g + i * .03 + .7); X, Y_ = yolda_(LF, ((t - g) * .35 + i * .05) % 1) if u >= 1 else (lerp(x, 100, u), lerp(y, 388, u)); top(a, X, Y_, 5, C(ZHR))
    f.kam(t, d, (130, 280, 1.5), (200, 330, 1.15)); f.et("DOKU ARASI", 180, 150, 130, 260, ac(t, .4, g), C(ZHR)); f.et("LENF KANALI", 180, 470, 210, 392, ac(t, k("lenf") - .2), C("#c8fff0"))


BL = yolu([(186, 450), (170, 400), (166, 320), (160, 240), (166, 140), (170, 20), (170, -20)])
@B
def s4(f, t, d, k):
    a = f.a; w = math.sin(t * 6); a[:] = tarla(); b = bacak(max(0, round(2 + 2 * w)), 0, "#3a6ad0"); koy(a, b, 0, -4 * abs(w)); hiz = .2 + .35 * pr(t, k("Zehir") - .6, d); ust(a, uzuv([(150, 160), (140 + 3 * w, 260), (160, 380)], [10, 24 + 7 * w, 8], ramp("#d8404a"))); cizgi(a, BL, C("#d8fff0"), 8); [top(a, *yolda_(BL, (t * hiz + i / 12) % 1), 6, C(ZHR)) for i in range(12)]; isirik(a, 196, 452); boyar(a, lambda e: [okk(e, 140 + s * (60 - 9 * w), 270, 0 if s < 0 else 180, 34) for s in (-1, 1)])
    f.kam(t, d, (180, 330, 1.05), (165, 280, 1.4)); f.et("KAS SIKAR", 270, 150, 150, 260, ac(t, k("kaslar") - .2, k("Zehir")), PEM); t > k("Zehir") and cubuk(f.h, 60, 90, 240, .2 + .8 * pr(t, k("Zehir"), d - .4), "YAYILMA HIZI", ZHR)


@B
def s5(f, t, d, k):
    g = k("Bacak") - .3; q = ease((t - g) / 1.8)
    if t < g: a = f.a; a[:] = damar_zemin(1.); akis(a, t); [hucre(a, alyuvar(int(t * 6 + i) % 16, 14), 180 + (i - 4) * 14 * ((t * .7 + i / 9) % 1), 202 - 170 * ((t * .7 + i / 9) % 1)) for i in range(9)]; m = (np.abs(XX - 180 + 6 * np.sin(YY / 5)) < 22) & (YY < 218) & (YY > 160); a[m] = C("#5a0a18"); [top(a, 30 + (i * 41) % 320, 208 + 6 * math.sin(t * 5 + i), 6, C(ZHR)) for i in range(14)]; f.kam(t, g, (180, 280, 1.1), (180, 220, 1.5)); f.et("DUVAR BOZULUR", 180, 440, 180, 204, ac(t, .5), C(ZHR))
    else: tarlada(f.a, t, 0, 0, round(15 * q), q); isirik(f.a); f.kam(t - g, d - g, (180, 330, 1.05), (185, 400, 1.35), .3); yuzkart(f.h, "bagir" if int(t * 2) % 2 else "sik"); f.et("ŞİŞER VE MORARIR", 236, 150, 190, 420, ac(t, g + .5), C("#e0b0ff"))


@B
def s6(f, t, d, k):
    from bolum06 import delikli, tikac; g = 1.; p = 1 - pr(t, g, g + 1.8); delikli(f.a, .8, t, 1 - p); p > .02 and tikac(f.a, max(.02, p) if p < 1 else 1, t); [top(f.a, 180 + 60 * math.cos(i * 2.4 + t), 240 + 46 * math.sin(i * 2.4 + t), 5.5, C(ZHR)) for i in range(16)]; f.kam(t, d, (180, 250, 1.6), (180, 280, 1.15)); f.et("PIHTI DAĞILIR", 180, 440, 180, 240, ac(t, k("pıhtılaşmasını") - .3, k("Bu")), C(ZHR)); f.et("KANAMA RİSKİ", 180, 440, 180, 170, ac(t, k("kanama") - .3), PEM)


@B
def s7(f, t, d, k):
    def bic(a, x, y): ust(a, sekil([(x - 40, y - 8), (x + 6, y - 12), (x + 6, y + 8), (x - 30, y + 8)], 8, ramp("#d8e0ea"))); ust(a, sekil([(x + 6, y - 10), (x + 42, y - 8), (x + 42, y + 8), (x + 6, y + 8)], 8, ramp("#8a5430")))
    def agz(a, x, y): s = olcek(kafa("saskin")[30:250, 80:280], .46); koy(a, s, x - s.shape[1] / 2, y - s.shape[0] / 2)
    def ip(a, x, y): ust(a, uzuv([(x, y - 46), (x, y + 46)], [20, 17])); [cizgi(a, [(x - 22, y - 8 + i * 8), (x + 22, y - 5 + i * 8)], C("#c8a060"), 5) for i in range(3)]
    kartlar(f, t, [(k("kesme") - .3, "KESME", bic, 1), (k("emme") - .3, "EMME", agz, 1), (k("bağlama") - .5, "SIKMA", ip, 1)], tarla()); f.kam(t, d, (180, 320, 1.0), (180, 320, 1.06))


@FC(4)
def yatan(ayakkabi=0):
    b = bacak(0, 10).copy()
    if ayakkabi: m = (b[..., 3] > 0) & (YY > 500); c = ramp("#4a3a30"); b[m, :3] = boya(.62 - (XX - 180) / 500, c)[m]; e = m & ~binary_erosion(m, iterations=3); b[e, :3] = INK
    return olcek(np.asarray(Image.fromarray(b).rotate(90, Image.NEAREST, expand=True)), .6)
@B
def s8(f, t, d, k):
    a = f.a; a[:] = tarla(); g = k("Bacağını") - .1; z = .9; q = ease((t - g) / .7); ust(a, sekil([(-20, 428), (380, 428), (380, 470), (-20, 470)], 14, ramp("#7a9a5a"))); b = yatan(int(t < z)); y = 440 - b.shape[0] + 46; koy(a, b, -10, y)
    if z <= t < z + .7: c = olcek(np.asarray(Image.fromarray(np.where((YY > 500)[..., None] & (bacak(0, 10)[..., 3:] > 0), bacak(0, 10), 0).astype(np.uint8)).rotate(90, Image.NEAREST, expand=True)), .6).copy(); m = c[..., 3] > 0; c[m, :3] = C("#4a3a30"); koy(a, c, -10 + 200 * (t - z), y - 120 * (t - z))
    if q > 0: ust(a, sekil([(20, lerp(700, 420, q)), (300, lerp(700, 420, q)), (300, lerp(700, 436, q)), (20, lerp(700, 436, q))], 6, ramp("#b8803a"))); [ust(a, sekil([(x, 318), (x + 18, 318), (x + 18, 440), (x, 440)], 8, ramp("#e8e8f0"))) for x in (50, 130, 210) if q > .9]
    f.kam(t, d, (180, 380, 1.0), (190, 380, 1.2)); yuzkart(f.h, "endise"); f.et("AYAKKABIYI ÇIKAR", 220, 480, 330, 330, ac(t, .2, g), SARI); f.et("SABİT TUT", 180, 490, 150, 428, ac(t, k("sabit") - .3), YESL)


def sise(a, x, y): ust(a, sekil(spl([(x - 26, y - 20), (x - 14, y - 34), (x + 14, y - 34), (x + 26, y - 20), (x + 26, y + 46), (x - 26, y + 46)], 5), 18, ramp("#a8e0f0"))); ust(a, sekil([(x - 16, y - 52), (x + 16, y - 52), (x + 16, y - 34), (x - 16, y - 34)], 7, ramp("#8a94a4"))); boyar(a, lambda e: e.rectangle([x - 22, y - 6, x + 22, y + 26], fill=(255, 255, 255), outline=INK))
@B
def s9(f, t, d, k):
    a = f.a; a[:] = tarla(); g = k("Panzehir") - .1; h = k("Yılanı") - .1; adam(a, "endise"); g < t and (sise(a, 296, 440 - 30 * eout((t - g) / .4)), yaz(f.h, 292, 470, "PANZEHİR", (168, 226, 255), 32, True)); t > h and (koy(a, yilan(0, int(t * 5) % 2), -14, 420), carpi(a, 110, 490, 40)); f.kam(t, d, (180, 300, 1.0), (180, 330, 1.12)); f.uyari("112'Yİ ARA", True, y=300 if t > g else 418)


def sonraki(a): from bolum16 import kolda; kolda(a, 0)
@B
def s10(f, t, d, k): siradaki(f, t, d, k, sonraki, "SİVRİSİNEK")


SES = [(1, .1, "tisla", 1), (1, .85, "sak", .8), (1, "kaçtı", "tisla", .7), (2, .7, "sak", .5), (2, 1.2, "fokur", .7), (3, "Oradan", "fokur", .8), (4, "kaslar", "kopus", .4), (4, "Zehir", "agir", .7), (5, "bozar", "cizir", .7), (5, "Bacak", "agir", .7), (6, 1.4, "fokur", .9), (6, "kanama", "pit", 1), (7, "kesme", "pit", 1), (7, "emme", "pit", 1), (7, "bağlama", "pit", 1), (8, "sabit", "pit", 1), (9, "yüz", "agir", .8), (9, "Panzehir", "pit", 1), (9, "Yılanı", "tisla", .7)]
FON = [(1, 1, "bocek", 1), (4, 4, "bocek", .8), (7, 9, "bocek", 1), (2, 3, "ugultu", .9), (5, 6, "kalp", 1.2), (5, 6, "ugultu", .8), (10, 10, "gece", 1)]
if __name__ == "__main__": B.calis(SES, FON)
