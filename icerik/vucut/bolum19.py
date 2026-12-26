from sahne import *
from bolum01 import holo
B = Bolum(19)
@FC(2)
def erzurum():
    """karlı sokak, çifte minare, dağ"""
    a = boya(.75 - YY / 900 + .03 * np.sin(XX / 40), ramp("#9ab8d8")); boyar(a, lambda d: (d.polygon([(-10, 330), (60, 200), (120, 260), (210, 150), (300, 250), (370, 190), (370, 340)], fill=C("#7a92b4"), outline=INK), d.polygon([(60, 200), (40, 238), (60, 230), (74, 246), (86, 228)], fill=(255, 255, 255)), d.polygon([(210, 150), (170, 200), (196, 192), (214, 210), (236, 188), (250, 200)], fill=(255, 255, 255))))
    for x in (62, 298): ust(a, sekil([(x - 19, 130), (x + 19, 130), (x + 23, 400), (x - 23, 400)], 18, ramp("#b0623e"), [([(x - 20, y), (x + 20, y)], 2, 3) for y in range(150, 390, 14)])); ust(a, sekil([(x - 26, 120), (x + 26, 120), (x + 22, 136), (x - 22, 136)], 8, ramp("#58a0b0")))
    ust(a, sekil([(90, 262), (270, 262), (270, 420), (90, 420)], 20, ramp("#c89a6a"))); m = pmask(spl([(140, 420), (140, 320), (180, 280), (220, 320), (220, 420)], 6)); a[m] = C("#3a2438"); boyar(a, lambda d: d.line([84, 258, 276, 258], fill=(255, 255, 255), width=10)); y = 400 + 6 * np.sin(XX / 30); q = YY > y; a[q] = boya(.86 - (YY - 400) / 900 + .03 * np.sin(XX / 13) * np.sin(YY / 9), ramp("#d8e8f8"))[q]; return a
def kar(a, t, n=26): damlalar(a, t * .3, n, lambda i, u: ((i * 53) % 372 + 14 * math.sin(u * 9 + i), 660 * u - 10), "#f8fbff", 3)
@FC(12)
def _don(p):
    b = parmak().copy(); m = (b[..., 3] > 0) & (b[..., :3].sum(2) > 160); u = np.clip((XX - 330 + 260 * p + 12 * np.sin(YY / 9)) / 50, 0, 1) * p; c = b[..., :3].astype(float); g = c.mean(2, keepdims=True); w = np.clip(g * .45 * np.array([1, 1.04, 1.1]) + 132, 0, 255); c = np.where(m[..., None], c * (1 - u[..., None]) + w * u[..., None], c); b[..., :3] = c.astype(np.uint8); return b
def donuk(a, p, t, bg=None): a[:] = erzurum() if bg is None else bg; koy(a, _don(round(p * 10) / 10))


@B
def s1(f, t, d, k):
    g = k("Parmak") - .2; a = f.a
    if t < g: a[:] = erzurum(); adam(a, "endise", dx=1.5 * math.sin(t * 34), dy=1, mont="#3a5a8a"); kar(a, t); yumusak(a, np.clip(1 - np.hypot((XX - 210 - 30 * (t % 1)) / 40, (YY - 262) / 22), 0, 1) * .5 * (1 - t % 1), (255, 255, 255)); f.kam(t, g, (180, 290, 1.0), (180, 260, 1.15)); f.et("ERZURUM, EKSİ 20", 180, 430, 180, 300, ac(t, .3, 99), MAV)
    else: donuk(a, pr(t, g, g + 1.4), t); kar(a, t, 14); f.kam(t - g, d - g, (180, 320, 1.0), (235, 320, 1.5), .3); f.et("BEMBEYAZ", 150, 450, 270, 330, ac(t, g + .5, k("hissi")), (255, 255, 255)); f.et("HİS YOK", 150, 450, 270, 330, ac(t, k("hissi")), PEM)


@B
def s2(f, t, d, k):
    g = k("Parmaklara") - .1; a = f.a
    if t < g: a[:] = holo(); yumusak(a, np.clip(1.3 - np.hypot((XX - 180) / 90, (YY - 400) / 120), 0, 1) * (.5 + .1 * math.sin(t * 6)), C("#ff5a2a")); [yumusak(a, np.clip(1.2 - np.hypot((XX - 180 - s * 128) / 34, (YY - 540) / 90), 0, 1) * .6 * ease(t), C("#3a7aff")) for s in (-1, 1)]; b = (t * 1.3) % 1; K_l = olcek(kalp([0, 1, 3, 2, 1, 0, 0, 0][int(b * 8)]), .5); koy(a, K_l, 180 - K_l.shape[1] / 2, 330); f.kam(t, g, (180, 380, 1.0), (180, 390, 1.2)); f.et("İÇ ORGANLAR SICAK", 180, 130, 180, 390, ac(t, .5, 99), TUR)
    else: q = ease((t - g) / 1.4); a[:] = damar_zemin(round(1 - .62 * q, 1)); [hucre(a, alyuvar(int(t * 5 + i) % 16, 14), (i * 60 + t * (70 - 46 * q)) % 400 - 20, 320 + (i % 3 - 1) * 30 * (1 - .7 * q)) for i in range(int(9 - 3 * q))]; q < 1 and boyar(a, lambda e: [okk(e, x, 320 + s * (150 - 50 * q), -90 * s, 40) for x in (90, 180, 270) for s in (-1, 1)]); f.kam(t - g, d - g, (180, 320, 1.1), (180, 320, 1.3), .3); f.et("DAMAR DARALIR", 180, 130, 180, 270, ac(t, g + .3), MAV)


def hucreler(a, t, buz, boz=0.):
    a[:] = boya(.5 + .05 * np.sin(XX / 9) * np.sin(YY / 7), ramp("#7a9ac8" if buz > .3 else "#d89aa0"))
    for i in range(15):
        x, y = 40 + (i % 4) * 94 + (i // 4 % 2) * 40, 130 + (i // 4) * 116; s = 40 * (1 - .22 * boz); P = [(56 + math.cos(q) * s * (1 + .3 * boz * math.sin(q * 5 + i)), 56 + math.sin(q) * s * (1 + .3 * boz * math.cos(q * 4 + i))) for q in np.arange(0, 6.28, .4)]; koy(a, sekil(spl(P, 3), 22, ramp("#f0a0a8" if buz < .5 else "#c8a8c8"), w=112, h=112), x - 56, y - 56); top(a, x, y, 13 * (1 - .3 * boz), C("#8a3a7a"))
    def kr(e):
        for i in range(20):
            x, y = 87 + (i % 4) * 94 - (i // 4 % 2) * 6, 80 + (i // 4) * 116 + (i % 3) * 9; R = 46 * min(1, max(0, buz * 1.6 - (i * 7 % 10) / 16)); r0 = i * .7
            if R > 3: [e.line([x, y, x + R * math.cos(r0 + q * 1.047), y + R * math.sin(r0 + q * 1.047)], fill=C("#4a86c8"), width=9) for q in range(6)]; [e.line([x, y, x + R * math.cos(r0 + q * 1.047), y + R * math.sin(r0 + q * 1.047)], fill=C("#eefaff"), width=5) for q in range(6)]; [e.line([x + R * .6 * math.cos(r0 + q * 1.047), y + R * .6 * math.sin(r0 + q * 1.047), x + R * .8 * math.cos(r0 + q * 1.047 + z), y + R * .8 * math.sin(r0 + q * 1.047 + z)], fill=C("#d8f2ff"), width=3) for q in range(6) for z in (-.4, .4)]
    boyar(a, kr)
@B
def s3(f, t, d, k): q = pr(t, .5, d - .4); hucreler(f.a, t, q); f.kam(t, d, (180, 300, 1.0), (180, 310, 1.5)); f.et("HÜCRE", 90, 110, 134, 246, ac(t, .3, k("Hücrelerin"))); f.et("BUZ KRİSTALİ", 180, 450, 175, 310, ac(t, k("buz") - .3), MAV)
@B
def s4(f, t, d, k):
    g = k("Damarlar") - .1; a = f.a
    if t < g: hucreler(a, t, 1, ease(t / 1.2)); f.kam(t, g, (180, 300, 1.4), (180, 310, 1.8), sars_=(1.4 * math.sin(t * 40), 0)); f.et("HÜCRE BOZULUR", 180, 450, 175, 310, ac(t, .3, 99), PEM)
    else: a[:] = damar_zemin(.4); n = int(16 * pr(t, k("küçük") - .8, d - .4)); [hucre(a, alyuvar(int(t * 4 + i) % 16, 13), min((i * 50 + (t - g) * 40), 120 - i * 7), 320 + (i % 3 - 1) * 14) for i in range(7)]; [hucre(a, pulcuk(i % 3, 1), 170 + (i % 4) * 20, 292 + (i // 4) * 18) for i in range(n)]; f.kam(t - g, d - g, (180, 320, 1.1), (190, 320, 1.6), .3); f.et("KÜÇÜK PIHTI", 180, 130, 200, 310, ac(t, k("küçük") - .1), PEM)


@B
def s5(f, t, d, k):
    g = k("Deri") - .1; donuk(f.a, 1, t); a = f.a; kar(a, t, 14)
    if t < g: u = (t * 1.2) % 1; s = el_yan(1.); koy(a, s, 190 - 26 * abs(math.sin(t * 6)) + 60, -10); yaz(f.h, 236, 120, "HİS YOK", (168, 226, 255), 44, True)
    yuzkart(f.h, "bak"); f.kam(t, d, (180, 320, 1.05), (220, 320, 1.4)); [f.et(ad, 230, 450, 250, 330, ac(t, k(w) - .1, e), c) for ad, w, e, c in (("SOĞUK", "soğuk", k("sert") - .1, MAV), ("SERT", "sert", k("beyaz") - .1, SARI), ("BEYAZ", "beyaz", 99, (255, 255, 255)))]


@B
def s6(f, t, d, k): donuk(f.a, 1, t); a = f.a; x = 26 * math.sin(t * 9); ust(a, sekil(spl([(190 + x, 150), (250 + x, 130), (310 + x, 150), (330 + x, 210), (290 + x, 250), (216 + x, 250), (180 + x, 204)]), 40, ramp("#e8f2fc"))); damlalar(a, t * 1.4, 16, lambda i, u: (240 + x + (i - 8) * 14 * u, 246 + 190 * u * u), "#ffffff", 4); g = k("Kristaller"); t > .5 and carpi(a, 230, 250, 66); f.kam(t, d, (190, 310, 1.05), (230, 300, 1.35), sars_=(1.5 * math.sin(t * 30), 0)); f.et("KARLA OVMA", 120, 130, 240, 200, ac(t, .3, g), PEM); f.et("YARA BÜYÜR", 120, 450, 250, 320, ac(t, g), PEM)


@B
def s7(f, t, d, k):
    from bolum05 import soba_sahne; g = k("Doğrusu") - .2; a = f.a
    if t < g: soba_sahne(a, t, 0, 0, 0, 0.); carpi(a, 180, 330, 80); f.kam(t, g, (180, 330, 1.0), (180, 330, 1.2)); f.et("SOBAYA TUTMA", 180, 130, 180, 330, ac(t, .3, 99), PEM)
    else:
        q = ease((t - g) / .9); from bolum05 import oda; a[:] = oda(); s = don(olcek(_don(1 - .7 * pr(t, g + .8, d)), .62), -80); ust(a, sekil(spl([(50, 392), (310, 392), (290, 520), (240, 548), (120, 548), (70, 520)], 6), 40, ramp("#c87a3a"))); m = np.hypot((XX - 180) / 124, (YY - 400) / 22) < 1; a[m] = C("#6ac8f0"); koy(a, s, 180 - s.shape[1] / 2, lerp(-300, 30, q)); m = (np.hypot((XX - 180) / 122, (YY - 402) / 21) < 1) & (YY > 396 + 2 * np.sin(XX / 9 + t * 4)); yumusak(a, m * .75, C("#6ac8f0")); ust(a, sekil(spl([(50, 410), (180, 428), (310, 410), (290, 520), (240, 548), (120, 548), (70, 520)], 6), 40, ramp("#c87a3a")))
        [yumusak(a, np.clip(1 - np.hypot((XX - 100 - i * 54 - 8 * math.sin(t * 2 + i)) / 26, (YY - 380 + (t * 40 + i * 40) % 120) / 26), 0, 1) * .3, (255, 255, 255)) for i in range(4)]; f.kam(t - g, d - g, (180, 380, 1.0), (180, 390, 1.2), .3); f.et("ILIK SU", 180, 130, 180, 404, ac(t, g + .5), YESL)


@B
def s8(f, t, d, k):
    g = k("Tekrar") - .2; q = (.5 + .5 * math.cos(t * 2.4)); hucreler(f.a, t, q, pr(t, 0, d)); f.kam(t, d, (180, 300, 1.2), (180, 310, 1.05)); cubuk(f.h, 60, 92, 240, .2 + .8 * pr(t, .2, g), "ZARAR", "#ff5a5a"); yaz(f.h, 180, 150, "DONDU" if q > .5 else "ÇÖZÜLDÜ", (168, 226, 255) if q > .5 else (255, 192, 138), 40, True); f.et("ÇÖZMEK İÇİN ACELE ETME", 180, 460, 180, 310, ac(t, k("çözmek") - .2), SARI)


@B
def s9(f, t, d, k): g = k("hemen"); donuk(f.a, 1, t); a = f.a; kar(a, t, 12); z = k("toplarsa") - .5; q = ease((t - z) / .7); q > 0 and [koy(a, olcek(kure(20, C("#f4d8b0")), q), x - 20 * q, y - 20 * q) for x, y in ((250, 316), (286, 342), (222, 346))]; yuzkart(f.h, "endise"); f.kam(t, d, (180, 320, 1.0), (225, 320, 1.4), sars_=sars(t - g, 6)); f.et("BEYAZ VE HİSSİZ", 210, 450, 270, 330, ac(t, .3, z)); f.et("SU TOPLADI", 210, 450, 256, 326, ac(t, z + .1, g), TUR); f.uyari("HASTANEYE GİT", t > g)


def sonraki(a): from bolum20 import kil; kil(a, 1., 0)
@B
def s10(f, t, d, k): siradaki(f, t, d, k, sonraki, "DİKEN DİKEN TÜYLER")


SES = [(1, "Parmak", "buz", .8), (2, "Parmaklara", "kopus", .3), (3, "buz", "buz", 1), (4, .3, "buz", .8), (4, "küçük", "fokur", .7), (5, "soğuk", "pit", 1), (5, "sert", "pit", 1), (5, "beyaz", "pit", 1), (6, .2, "kumas", .8), (6, "Kristaller", "buz", .7), (7, .3, "cizir", .5), (7, "Doğrusu", "sicra", .5), (8, 1, "buz", .5), (9, "hemen", "agir", .8)]
FON = [(1, 1, "ruzgar", 1), (5, 6, "ruzgar", 1), (9, 9, "ruzgar", 1), (2, 4, "ugultu", .9), (7, 7, "ates", .7), (8, 8, "ugultu", .9), (10, 10, "kus", .8)]
if __name__ == "__main__": B.calis(SES, FON)
