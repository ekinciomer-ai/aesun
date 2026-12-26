from sahne import *
from bolum37 import kulak, isit
B = Bolum(38, bas={1: .5})
@FC(1)
def _kabin():
    a = boya(.72 - np.abs(XX - 180) / 900 - YY / 2600, ramp("#c8ccd8")); [boyar(a, lambda e: e.line([x, 0, x, 640], fill=C("#a8acba"), width=2)) for x in (8, 352)]; boyar(a, lambda e: (e.rectangle([-5, 30, 365, 74], fill=C("#e4e6ee"), outline=INK, width=2), e.line([-5, 62, 365, 62], fill=C("#a8acba"), width=2))); return a
def ucak_cam(a, t, x=286, y=212, z=1., in_=0.):
    P = [(x + 54 * z * math.copysign(abs(math.cos(i * .1571)) ** .6, math.cos(i * .1571)), y + 76 * z * math.copysign(abs(math.sin(i * .1571)) ** .6, math.sin(i * .1571))) for i in range(40)]; ust(a, sekil([(x + (p - x) * 1.24, y + (q - y) * 1.18) for p, q in P], 14, ramp("#eceef4"))); m = pmask(P); g = boya(.86 - (YY - y) / 420, ramp("#6ab8f0")); a[m] = g[m]
    for i in range(5): cx = x + 90 - ((t * 70 + i * 47) % 190); cy = y - 50 + (i * 37) % 100 - 40 * in_ * ((t * .4 + i * .3) % 1); yumusak(a, np.clip(1.3 - np.hypot((XX - cx) / 26, (YY - cy) / 11), 0, 1) * m, (255, 255, 255))
    w = pmask([(x + 60 * z, y + 40 * z), (x - 20 * z, y + 26 * z), (x - 26 * z, y + 32 * z), (x + 60 * z, y + 62 * z)]) & m; a[w] = boya(.7 - (XX - x) / 300, ramp("#d8dce8"))[w]; e = binary_dilation(m) & ~m; a[e] = INK
def koltuk(a): ust(a, sekil(spl([(76, 180), (110, 120), (250, 120), (284, 180), (300, 420), (310, 700), (50, 700), (60, 420)]), 40, ramp("#3a5a9a")))
def ucakta(a, t, ifade="endise", in_=1.): a[:] = _kabin(); ucak_cam(a, t, in_=in_); koltuk(a); adam(a, ifade, dx=0, dy=1.5 * math.sin(t * 5))
def ucak(a, x, y, an=0, z=1.):
    s = np.zeros((90, 190, 4), np.uint8); im = Image.fromarray(s); s = np.array(im); b = bos(); ust(b, sekil([(60, 60), (20, 20), (38, 20), (84, 58)], 8, ramp("#d83a3a"))); ust(b, sekil(spl([(14, 62), (60, 44), (150, 44), (184, 62), (150, 78), (50, 76)]), 18, ramp("#f0f2f8"))); ust(b, sekil([(84, 64), (116, 64), (84, 104), (68, 104)], 8, ramp("#b8c0d0"))); boyar(b, lambda e: [e.ellipse([72 + i * 13, 54, 78 + i * 13, 61], fill=(*C("#3a6ab0"), 255)) for i in range(7)] + [e.polygon([(158, 52), (172, 56), (160, 60)], fill=(*C("#3a6ab0"), 255))]); s = don(olcek(b[14:108, 8:190], z), an); koy(a, s, x - s.shape[1] / 2, y - s.shape[0] / 2)


@B
def s1(f, t, d, k):
    g = k("Sesler") - .1; a = f.a; ucakta(a, t, "bak" if t < k("tıkandı") - .1 else "saskin" if t < g else "endise"); t > g and boyar(a, lambda e: [e.arc([244 + r, 196 - 10 - r * .5, 262 + r, 196 + 10 + r * .5], -60, 60, fill=mix(C("#ffe07a"), C("#c8ccd8"), min(1, r / 70)), width=5) for r in [((t * 40 + i * 24) % 72) for i in range(3)]])
    f.kam(t, d, (190, 280, 1.0), (215, 220, 1.6), sars_=sars(t - k("tıkandı") + .1, 6)); f.et("TIKANDI", 270, 440, 246, 200, ac(t, k("tıkandı") - .1, g), PEM); f.et("SESLER UZAK", 250, 440, 252, 200, ac(t, g + .1), MAV)
HO = np.clip(1.25 - np.hypot((XX - 206) / 58, (YY - 292) / 72), 0, 1)
@B
def s2(f, t, d, k): a = f.a; kulak(a, t, .3); yumusak(a, HO * (.18 + .14 * math.sin(t * 5)), C("#8ae0ff")); [top(a, 180 + (i * 29) % 58 + 3 * math.sin(t * 3 + i), 322 + 8 * math.sin(t * 4 + i * 2) - (i % 3) * 14, 5, C("#a8e8ff")) for i in range(7)]; f.kam(t, d, (170, 310, 1.0), (200, 295, 2.0)); f.et("HAVA ODASI", 180, 130, 206, 300, ac(t, k("hava") - .2), MAV); f.et("KULAK ZARI", 100, 470, 150, 320, ac(t, .3, k("hava") - .2), SARI)
@B
def s3(f, t, d, k): g = k("Boru") - .1; a = f.a; kulak(a, t, .2); yumusak(a, np.clip(1.2 - np.hypot((XX - 222) / 30, (YY - 460) / 110), 0, 1) * (.2 + .16 * math.sin(t * 6)), C("#ffe86a")); t > g and [carpi(a, 230, 420, 16)]; f.kam(t, d, (200, 340, 1.1), (222, 420, 1.7)); f.et("İNCE BORU", 100, 130, 230, 400, ac(t, .5, g), SARI); f.et("KAPALI", 100, 130, 230, 420, ac(t, g + .1), PEM)
@B
def s4(f, t, d, k):
    a = f.a; q = pr(t, 0, d - .3); a[:] = boya(.9 - YY / 1000, ramp("#6ab0f0")); boyar(a, lambda e: e.polygon([(-5, 560), (70, 520), (150, 556), (240, 510), (365, 560), (365, 645), (-5, 645)], fill=C("#5a9a5a"), outline=INK)); r = np.random.default_rng(5); P = r.uniform(0, 1, (170, 2)); [top(a, 360 * u + 3 * math.sin(t * 5 + i), 60 + 500 * (v ** .55), 3.5, C("#e8f8ff"), .85) for i, (u, v) in enumerate(P)]; y = lerp(150, 440, q); ucak(a, 180, y, -14, 1.1)
    boyar(a, lambda e: [okk(e, 180 + (86 + 8 * math.sin(t * 8)) * math.cos(w), y + (70 + 8 * math.sin(t * 8)) * math.sin(w), math.degrees(w) + 180, 20 + 20 * q) for w in (-2.4, -1.57, -.7, .7, 1.57, 2.4)]); f.kam(t, d, (180, 300, 1.0), (180, 380, 1.3)); cubuk(f.h, 60, 92, 240, .3 + .65 * q, "HAVA BASINCI", "#ffb03a")
@B
def s5(f, t, d, k): g = k("Kulak") - .1; q = ease((t - g + .5) / 1.); a = f.a; kulak(a, t, .1, zar=3 + 15 * q); boyar(a, lambda e: [okk(e, 96 + 10 * q + 6 * math.sin(t * 9), y, 0, 40 + 10 * q) for y in (270, 296, 322)]); [top(a, 190 + (i * 29) % 40, 330 - i * 12, 4.5, C("#a8e8ff")) for i in range(3)]; f.kam(t, d, (180, 310, 1.2), (165, 296, 2.2), sars_=sars(t - g, 6)); f.et("İÇERİDE BASINÇ DÜŞÜK", 180, 470, 206, 320, ac(t, .5, g), MAV); f.et("ZAR İÇERİ ÇÖKTÜ", 180, 470, 164, 300, ac(t, g + .3), PEM)
@B
def s6(f, t, d, k):
    g = k("Sesler") - .1; a = f.a
    if t < g: kulak(a, t, .0, zar=17 + .6 * math.sin(t * 40)); boyar(a, lambda e: [e.arc([x - 20, 262, x + 20, 330], -60, 60, fill=C("#ffe07a"), width=5) for x in [((t * 90 + i * 42) % 126) - 10 for i in range(3)]]); f.kam(t, g, (150, 300, 1.7), (160, 296, 2.1)); f.et("TİTREYEMİYOR", 180, 470, 164, 300, ac(t, .3), PEM)
    else: ucakta(a, t, "sik" if t > k("kulağın") - .2 else "endise"); yumusak(a, np.clip(1.2 - np.hypot((XX - 246) / 34, (YY - 200) / 38), 0, 1) * (.45 + .25 * math.sin(t * 9)), C("#ff2020")); f.kam(t - g, d - g, (190, 270, 1.1), (215, 215, 1.6), .3); yaz(f.h, 180, 92, "B O Ğ U K", (170, 190, 220), 46, True, k=3) if t < k("kulağın") - .2 else None; f.et("AĞRI", 270, 440, 246, 200, ac(t, k("kulağın") - .1), PEM)
@B
def s7(f, t, d, k): g = k("Hava") - .1; z = k("pıt") - .05; a = f.a; q = ease((t - g + .5) / .5) if t > g - .5 else 0; zr = 17 * (1 - eout((t - z) / .15)) if t > z else 17; kulak(a, t, .5 * (t > z), ac_=q, zar=zr if t < z + .3 else None); q > .3 and damlalar(a, t * .9, 12, lambda i, u: (lerp(196, 226, min(1, u * 1.6)) if u < .8 else 206, 620 - 300 * u), "#a8e8ff", 5); 0 < t - z < .4 and yildiz(a, 156, 294, 30 + (t - z) * 150); f.kam(t, d, (205, 400, 1.2), (180, 305, 1.7), sars_=sars(t - z, 8)); f.et("BORU AÇILDI", 100, 130, 230, 420, ac(t, g - .2, z), YESL); t > z and yaz(f.h, 180, 88, "PIT!", (154, 255, 176), 64, True, k=3); t < g and yuzkart(f.h, "bagir" if int(t * 1.4) % 2 else "rahat")
@B
def s8(f, t, d, k):
    def uyku(a, x, y): koy(a, olcek(kafa("baygin"), .3), x - 54, y - 62); yaz(a, x + 26, y - 50, "Z", (255, 255, 255), 24)
    def sakiz(a, x, y): [ust(a, don(sekil([(4, 4), (56, 4), (56, 18), (4, 18)], 6, ramp(c), w=60, h=22), 0)[:0]) if 0 else koy(a, sekil([(4, 4), (56, 4), (56, 18), (4, 18)], 6, ramp(c), w=60, h=22), x - 32, y - 28 + i * 19 + 2 * math.sin(t * 6 + i)) for i, c in enumerate(("#7ae0a0", "#ff9ac0", "#7ab8ff"))]
    def biberon(a, x, y): ust(a, sekil(spl([(x - 18, y - 12), (x + 18, y - 12), (x + 20, y + 46), (x - 20, y + 46)], 5), 14, ramp("#e8f4ff"))); ust(a, sekil([(x - 15, y + 6), (x + 15, y + 6), (x + 16, y + 42), (x - 16, y + 42)], 10, ramp("#fffdf4"))); ust(a, sekil([(x - 19, y - 24), (x + 19, y - 24), (x + 19, y - 12), (x - 19, y - 12)], 5, ramp("#ff8ab0"))); ust(a, sekil(spl([(x - 9, y - 24), (x - 5, y - 44), (x + 5, y - 44), (x + 9, y - 24)], 5), 8, ramp("#e8b070")))
    kartlar(f, t, [(.1, "UYUMA", uyku, 1), (k("sakız") - .3, "SAKIZ ÇİĞNE", sakiz, 0), (k("Bebeğe") - .2, "BİBERON", biberon, 0)], _kabin()); f.kam(t, d, (180, 310, 1.0), (180, 310, 1.05))
@B
def s9(f, t, d, k): g = k("doktora") - .1; z = k("tıkanıklık") - .2; a = f.a; a[:] = avlu(); adam(a, "endise"); t < z and (top(a, 250, 214, 5, C("#d81e2e")), damlalar(a, t * .5, 2, lambda i, u: (251, 218 + 70 * u), "#d81e2e", 4)); f.kam(t, d, (190, 270, 1.05), (205, 225, 1.5), sars_=sars(t - g, 6)); f.et("KAN GELİRSE", 270, 440, 250, 220, ac(t, .4, z), TUR); f.et("GÜNLERCE TIKALIYSA", 180, 440, 246, 200, ac(t, z + .1, g), SARI); f.uyari("DOKTORA GÖRÜN", t > g)


def sonraki(a): from bolum39 import dayi_sahne; dayi_sahne(a, 0)
@B
def s10(f, t, d, k): siradaki(f, t, d, k, sonraki, "SİGARA DUMANI")


SES = [(1, "tıkandı", "pit", 1), (2, "hava", "pit", .8), (3, "Boru", "kapi", .4), (4, .3, "buhar", .4), (5, "Kulak", "agir", .8), (6, "kulağın", "elektrik", .5), (7, .3, "yudum", .9), (7, "pıt", "tapa", 1.1), (8, .2, "pit", .8), (8, "sakız", "pit", .8), (8, "Bebeğe", "pit", .8), (9, "doktora", "agir", .7)]
FON = [(1, 1, "ucak", 1), (2, 3, "ugultu", .9), (4, 4, "ucak", 1.1), (5, 5, "ugultu", .9), (6, 6, "ucak", .7), (7, 7, "ugultu", .8), (8, 8, "ucak", .9), (9, 9, "kus", .8), (10, 10, "kus", .8)]
if __name__ == "__main__": B.calis(SES, FON)
