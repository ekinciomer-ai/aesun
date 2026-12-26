from sahne import *
from bolum20 import nota
B = Bolum(37, bas={1: .8})
@FC(1)
def _dugun():
    a = gece().copy(); boyar(a, lambda e: [e.line(spl([(-10, y), (180, y + 40), (370, y)], 10, False), fill=C("#2a2030"), width=4) for y in (60, 110)])
    q = YY > 540; a[q] = boya(.5 + .05 * np.sin(XX / 7) * np.sin(YY / 5), ramp("#6a5a50"))[q]; return a
def hoparlor(a, x, y, t, z=1.): b = 1 + .1 * max(0, math.sin(t * 15)); ust(a, sekil([(x - 62 * z, y - 120 * z), (x + 62 * z, y - 120 * z), (x + 62 * z, y + 120 * z), (x - 62 * z, y + 120 * z)], 16, ramp("#33323e"))); [(top(a, x, y + dy * z, r * z, C("#6a6a78")), top(a, x, y + dy * z, r * .72 * z * b, C("#1c1c26")), top(a, x, y + dy * z, r * .3 * z * b, C("#8a8a9a"))) for dy, r in ((52, 48), (-62, 28))]
def ses_dalga(a, t, x, y, c="#ffe07a", n=4, s=-1, R=210): boyar(a, lambda e: [e.arc([x - r, y - r, x + r, y + r], *((130, 230) if s < 0 else (-50, 50)), fill=C(c), width=6) for r in [((t * 170 + i * R / n) % R) + 30 for i in range(n)]])
def dugun(a, t, ifade="rahat"):
    a[:] = _dugun(); [top(a, x, y + 40 * (1 - ((x - 180) / 190) ** 2) + 8, 8, C(c), 1 if (int(t * 5) + i) % 3 else .45) for y in (60, 110) for i, (x, c) in enumerate(zip(range(20, 360, 40), ("#ff5a4a", "#ffd24a", "#5ad07a", "#5ab0ff", "#ff8ad0") * 2))]; koy(a, beden_poz(), -70, 5 * abs(math.sin(t * 7)) * .4); koy(a, kafa(ifade), -70, 5 * abs(math.sin(t * 7))); hoparlor(a, 296, 420, t); ses_dalga(a, t, 296, 460)
    [nota(a, 200 + (i * 47) % 130, 300 - ((t * 60 + i * 50) % 170), (255, 210, 120)) for i in range(4)]
def kulak(a, t, ses=0., bas=0., ac_=0., zar=None, siv=0):
    """kulağın içi: solda kanal, zar, üç kemik, salyangoz, boğaza inen boru"""
    a[:] = boya(.5 + .04 * np.sin(XX / 13 + 2 * np.sin(YY / 17)), ramp("#d89078")); ust(a, sekil(spl([(-30, 190), (20, 180), (34, 236), (20, 262), (22, 330), (36, 352), (24, 420), (-30, 440)]), 30, TEN))
    p = spl([(-20, 262), (60, 258), (150, 250), (150, 340), (60, 330), (-20, 334)], 8); m = pmask(p); a[m] = boya(.35 - (YY - 296) / 300, ramp("#5a2a30"))[m]; o = pmask(spl([(154, 236), (200, 214), (246, 224), (262, 280), (244, 344), (200, 362), (154, 344)], 8)); a[o] = boya(.5 - (YY - 290) / 500, ramp("#7a3a48" if not siv else "#8a5a8a"))[o]; e = binary_dilation(m | o, iterations=3) & ~(m | o); a[e] = INK
    g = 4 + 9 * ac_; bo = pmask(hat([(222, 344), (232, 420), (216, 520), (190, 650)], [g + 4, g, g, g + 6])); tup(a, [(222, 344), (232, 420), (216, 520), (190, 650)], g + 9, C("#e8a090")); a[bo] = C("#4a1a28")
    dz = (4 * math.sin(t * 40) * ses if zar is None else zar); Z = yolu([(152, 238), (150 + dz * .7, 266), (149 + dz, 294), (150 + dz * .7, 322), (152, 348)]); cizgi(a, Z, C("#ffe0d0"), 7)
    v = 3 * math.sin(t * 40 - .6) * ses + dz * .5; ust(a, uzuv([(154 + v, 294), (170 + v, 262), (184 + v, 244)], [6, 7, 11], KEMIK)); ust(a, uzuv([(188 + v, 246), (204 + v, 262), (212 + v, 284)], [11, 7, 5], KEMIK)); boyar(a, lambda e: e.ellipse([212 + v, 276, 246 + v, 300], outline=INK, width=9)); boyar(a, lambda e: e.ellipse([214 + v, 278, 244 + v, 298], outline=C("#f0e2c0"), width=5))
    S = [(300 + (46 - q * 2.1) * math.cos(q * .5 + 2.4) * 1.05, 292 + (46 - q * 2.1) * math.sin(q * .5 + 2.4)) for q in [i * .5 for i in range(40)]]; tup(a, [(252, 288)] + S, 14, C("#e8b8d8")); return S
def isit(a, S, t, c="#6ad0ff", h=.8): nabiz(a, S, (t * h) % 1.1, C(c), 8)
def tuyler(a, t, dal=1., kir=0., olu=False, sin_=0):
    """salyangozun içi: tüy hücreleri, dal: dalga gücü, kir: kırılma 0..1"""
    a[:] = boya(.55 - YY / 1100 + .04 * np.sin(XX / 23 + t * 2), ramp("#4a6ac0")); w = 14 * dal; Y = [(x, 210 + w * math.sin(x / 40 - t * 8)) for x in range(-10, 372, 8)]; [boyar(a, lambda e: e.line([(x, y + j * 26) for x, y in Y], fill=C(("#8ad0ff", "#6ab0f0", "#5a98e0")[j]), width=5)) for j in range(3)]
    q = YY > 400; a[q] = boya(.6 + .05 * np.sin(XX / 9) * np.sin(YY / 8) - (YY - 400) / 900, ramp("#c87aa0"))[q]
    for i in range(6):
        x = 32 + i * 60; k_ = min(1, max(0, kir * 1.8 - (i * 37 % 60) / 75)); ol = olu and k_ > .4; sr = "#7a7088" if ol else "#f0a8d0"; ust(a, sekil(spl([(x - 20, 392), (x + 20, 392), (x + 24, 440), (x + 16, 500), (x - 16, 500), (x - 24, 440)]), 20, ramp(sr))); top(a, x, 462, 8, C("#4a4258" if ol else "#8a4a9a")); boyar(a, lambda e: ([e.ellipse([x + s * 9 - 3, 424, x + s * 9 + 3, 431], fill=INK) for s in (-1, 1)] if not ol else [e.line([x + s * 9 - 4, 424, x + s * 9 + 4, 432], fill=INK, width=3) for s in (-1, 1)]))
        for j in range(4):
            X = x - 15 + j * 10; an = .32 * dal * math.sin(X / 40 - t * 8) + k_ * (1.2 + .25 * j); L_ = 62 - 8 * abs(j - 1.5); cizgi(a, yolu([(X, 394), (X + L_ * .5 * math.sin(an * .5), 394 - L_ * .5 * math.cos(an * .5)), (X + L_ * math.sin(an), 394 - L_ * math.cos(an))], 5), C("#ffe8a0" if not ol else "#9a90a0"), 5, 3)
        cizgi(a, yolu([(x, 500), (x + 4, 560), (x - 4, 650)]), C("#ffd24a" if not ol else "#6a6070"), 5); sin_ and not ol and nabiz(a, yolu([(x, 500), (x + 4, 560), (x - 4, 650)]), (t * 1.6 + i * .23) % 1.1, C("#6affff"), 8)


@B
def s1(f, t, d, k):
    g = k("Eve") - .15; h = k("İçeride") - .1; a = f.a
    if t < g: dugun(a, t); f.kam(t, g, (180, 320, 1.0), (180, 300, 1.25), sars_=(2.5 * math.sin(t * 47) * max(0, math.sin(t * 15)), 0)); f.saat("GECE 23.00", t)
    elif t < h: a[:] = (__import__("bolum05").oda() * .6).astype(np.uint8); adam(a, "endise"); [boyar(a, lambda e: e.arc([116 - r, 196 - r, 116 + r, 196 + r], 120, 240, fill=(255, 240, 150), width=5)) for r in [((t * 60 + i * 18) % 54) + 10 for i in range(3)]]; f.kam(t - g, h - g, (180, 270, 1.05), (140, 210, 1.7), .3); yaz(f.h, 180, 92, "ÇIIIIIN", (255, 240, 150), 50, True, k=3)
    else: tuyler(a, t, .4, .7); f.kam(t - h, d - h, (180, 380, 1.1), (180, 370, 1.5), .3); f.et("EZİLEN NE?", 180, 130, 150, 370, ac(t, h + .1), PEM)
@B
def s2(f, t, d, k): g = k("Üç") - .1; a = f.a; S = kulak(a, t, 1.); boyar(a, lambda e: [e.arc([x - 20, 262, x + 20, 330], -60, 60, fill=C("#ffe07a"), width=5) for x in [((t * 130 + i * 42) % 150) - 10 for i in range(4)]]); t > g and isit(a, [(150, 294), (184, 244), (212, 284), (246, 288)] + S[:10], t, "#ffe07a", 1.4); f.kam(t, d, (150, 300, 1.15), (195, 285, 1.9)); f.et("KULAK ZARI", 120, 470, 150, 320, ac(t, .5, g), SARI); f.et("ÜÇ MİNİK KEMİK", 180, 470, 196, 262, ac(t, g + .2), (255, 255, 255))
@B
def s3(f, t, d, k): a = f.a; S = kulak(a, t, .4); isit(a, S, t); yumusak(a, np.clip(1 - np.hypot(XX - 300, YY - 292) / 90, 0, 1) * .35 * (.5 + .5 * math.sin(t * 5)), C("#ffd0ff")); f.kam(t, d, (200, 300, 1.2), (290, 292, 2.4)); f.et("SALYANGOZ", 180, 130, 300, 262, ac(t, k("salyangoza") - .1, k("sıvı") - .1), C("#ffc0ff")); f.et("İÇİ SIVI DOLU", 180, 130, 300, 262, ac(t, k("sıvı") - .1), MAV)
@B
def s4(f, t, d, k): g = k("Dalga") - .1; tuyler(f.a, t, .15 if t < g else .15 + .9 * ease((t - g) / .6)); f.kam(t, d, (180, 370, 1.05), (180, 370, 1.4)); f.et("TÜY HÜCRELERİ", 180, 130, 180, 370, ac(t, .5, g), SARI); f.et("DALGA GEÇİYOR", 180, 130, 200, 230, ac(t, g + .2), MAV)
@B
def s5(f, t, d, k):
    g = k("beyne") - .5; a = f.a
    if t < g: tuyler(a, t, 1, sin_=1); f.kam(t, g, (180, 380, 1.2), (180, 460, 1.35)); f.et("ELEKTRİK SİNYALİ", 180, 130, 152, 560, ac(t, k("elektrik") - .2), MAV)
    else: a[:] = kafa_kesit(0); koy(a, beyin_kesit(int(t * 5) % 2)); Y = yolu([(236, 300), (200, 290), (170, 260), (160, 200)]); cizgi(a, Y, C("#ffd24a"), 5); [nabiz(a, Y, (t * 1.5 + i / 3) % 1.05, C("#6affff"), 8) for i in range(3)]; f.kam(t - g, d - g, (190, 270, 1.3), (170, 210, 1.7), .3); f.et("SESİ DUYDUN", 180, 470, 160, 200, ac(t, g + .2), YESL)
@B
def s6(f, t, d, k): g = k("Tüyler") - .1; z = k("kırılır") - .3; q = .45 * pr(t, g, z) + .55 * ease((t - z) / .5) if t > g else 0; tuyler(f.a, t * 1.5, 2.6, q); f.kam(t, d, (180, 330, 1.0), (180, 375, 1.6), sars_=(4 * math.sin(t * 43), 4 * math.cos(t * 37))); f.et("FIRTINA", 180, 130, 200, 230, ac(t, k("dalga") - .1, g), MAV); f.et("TÜYLER KIRILDI", 180, 130, 180, 380, ac(t, z + .2), PEM)
@B
def s7(f, t, d, k): g = k("Ama") - .1; tuyler(f.a, t, .5, lerp(.42, 0, ease((t - .4) / 1.6)) if t < g else ease((t - g) / .7), olu=t > g); t > g and karart(f.a, np.ones((H, W)), .25, "#1a1630"); f.kam(t, d, (180, 370, 1.1), (180, 400, 1.45)); f.et("HAFİFSE DÜZELEBİLİR", 180, 130, 180, 360, ac(t, .4, g), YESL); f.et("ÖLEN GERİ GELMEZ", 180, 130, 92, 420, ac(t, g + .3), PEM)
@B
def s8(f, t, d, k):
    def uzak(a, x, y): hoparlor(a, x - 14, y, t, .4); boyar(a, lambda e: okk(e, x + 32 + 4 * math.sin(t * 7), y, 0, 34))
    def tikac(a, x, y): [ust(a, don(sekil(spl([(4, 10), (30, 4), (44, 12), (30, 21), (4, 15)], 5), 9, ramp("#ff9a3a"), w=50, h=26), 0)[:0]) if 0 else koy(a, sekil(spl([(4, 10), (30, 4), (50, 13), (30, 22), (4, 17)], 5), 9, ramp(c), w=56, h=28), x - 30, y - 28 + i * 30) for i, c in enumerate(("#ff9a3a", "#ffc83a"))]
    def kis(a, x, y): boyar(a, lambda e: (e.arc([x - 32, y - 36, x + 32, y + 30], 180, 360, fill=C("#e8e8f4"), width=7), e.rounded_rectangle([x - 40, y - 8, x - 22, y + 30], 5, fill=C("#ff5a4a"), outline=INK, width=2), e.rounded_rectangle([x + 22, y - 8, x + 40, y + 30], 5, fill=C("#ff5a4a"), outline=INK, width=2))); n = 4 - int(3 * pr(t, k("sesini"), k("sesini") + .8)); boyar(a, lambda e: [e.rectangle([x - 15 + i * 9, y + 26 - i * 8, x - 9 + i * 9, y + 30], fill=C("#7aff9a") if i < n else C("#5a5a6a")) for i in range(4)])
    kartlar(f, t, [(.1, "UZAKLAŞ", uzak, 0), (k("tıkacı") - .5, "TIKAÇ TAK", tikac, 0), (k("sesini") - .6, "SESİ KIS", kis, 0)], _dugun()); f.kam(t, d, (180, 310, 1.0), (180, 310, 1.05))
@B
def s9(f, t, d, k): g = k("bekleme,") - .1; a = f.a; a[:] = avlu(); adam(a, "saskin" if t < g else "endise"); boyar(a, lambda e: [e.arc([30 - r, 196 - r, 30 + r, 196 + r], -50, 50, fill=(255, 240, 150), width=5) for r in [((t * 50 + i * 20) % 60) + 6 for i in range(3)]]); carpi(a, 246, 196, 24 * eout((t - .5) / .3) + 1); f.kam(t, d, (180, 280, 1.0), (195, 220, 1.4), sars_=sars(t - g, 7)); f.et("BİR KULAK DUYMUYOR", 180, 440, 246, 200, ac(t, .4, g), TUR); f.uyari("HASTANEYE GİT", t > g)


def sonraki(a): from bolum38 import ucakta; ucakta(a, 0)
@B
def s10(f, t, d, k): siradaki(f, t, d, k, sonraki, "UÇAKTA KULAK")


SES = [(1, .1, "davul", .9), (1, "Eve", "cinla", .8), (1, "İçeride", "agir", .8), (2, .4, "davul", .5), (2, "Üç", "pit", .9), (3, .3, "fokur", .7), (4, "Dalga", "su_akis", .6), (5, .4, "elektrik", .7), (6, .2, "davul", 1), (6, "kırılır", "kopus", .9, -.3), (7, "Ama", "agir", .8), (8, .2, "pit", .8), (8, "tıkacı", "pit", .8), (8, "sesini", "pit", .8), (9, "bekleme,", "agir", .8)]
FON = [(1, 1, "carsi", 1), (2, 7, "ugultu", .9), (8, 9, "kus", .7), (10, 10, "ucak", .8)]
if __name__ == "__main__": B.calis(SES, FON)
