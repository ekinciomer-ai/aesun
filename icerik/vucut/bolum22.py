from sahne import *
from bolum21 import yanik
B = Bolum(22, bas={1: .5})
def pabuc(a, dx=0, dy=0, renk="#5a3420"): s = sekil(spl([(136, 468), (214, 474), (244, 512), (300, 528), (322, 548), (318, 566), (140, 566), (132, 520)]), 24, ramp(renk), [(spl([(214, 486), (232, 514), (262, 526)], 5, False), 3, 4)]); koy(a, s, dx, dy); ust(a, sekil([(130 + dx, 562 + dy), (324 + dx, 562 + dy), (324 + dx, 576 + dy), (130 + dx, 576 + dy)], 5, ramp("#2a1a14")))
def topuk(a, p, t, kiz=1., bg=None):
    a[:] = avlu() if bg is None else bg; b = bacak(0); m = b[..., 3] > 0; koy(a, b); yumusak(a, np.clip(1.2 - np.hypot((XX - 150) / 40, (YY - 500) / 46), 0, 1) * m * .6 * kiz, C("#ff2a2a")); r = 17 * p; r > 2 and koy(a, sekil(spl([(148 - r, 500), (150 - r * .3, 500 - r * 1.3), (150 + r, 498), (152, 500 + r * 1.2)]), 14, ramp("#f8dca8")))
def adim(a, t, renk="#3a6ad0"): q = math.sin(t * 6); a[:] = avlu(); x = -((t * 120) % 90); boyar(a, lambda e: [e.line([x + i * 90, 600, x + i * 90 + 40, 600], fill=C("#8a7a68"), width=4) for i in range(6)]); koy(a, bacak(0, 0, renk), 40 * q - 10, -18 * max(0, math.cos(t * 6))); pabuc(a, 40 * q - 10, -18 * max(0, math.cos(t * 6)))


@B
def s1(f, t, d, k):
    g = k("Topuğunda") - .1; a = f.a
    if t < g: adim(a, t); f.kam(t, g, (180, 360, 1.0), (190, 470, 1.3)); yuzkart(f.h, "rahat" if t < 1.5 else "endise"); f.saat("%d.00" % (9 + int(9 * t / g)), t)
    else: topuk(a, eout((t - g - .3) / .6), t); f.kam(t - g, d - g, (170, 420, 1.1), (160, 480, 2.0), .3); f.et("DOLU KABARCIK", 230, 440, 150, 500, ac(t, g + .6), SARI); yuzkart(f.h, "sik")


def surtme(a, t, bos_=0., hiz=6.):
    x = 16 * math.sin(t * hiz); b = Kesit(0, 0, t).ciz(bg=avlu()); a[:] = b; sh = (np.clip((292 - YY) / 40, 0, 1) * x).astype(int); xx = np.clip(XX.astype(int) - sh, 0, W - 1); m = YY < 292; a[m] = b[YY.astype(int), xx][m]; tup(a, [(-10, 292), (180, 292), (370, 292)], 1.5, C("#8a2a4a"))
    ust(a, sekil([(-60 + x * 1.6, 150), (420 + x * 1.6, 150), (420 + x * 1.6, 246), (-60 + x * 1.6, 246)], 26, ramp("#6a3e26"), [([(-50 + i * 40 + x * 1.6, 214), (-30 + i * 40 + x * 1.6, 214)], 2.5, 5) for i in range(12)])); return x
@B
def s2(f, t, d, k): x = surtme(f.a, t); boyar(f.a, lambda e: (okk(e, 180 + x * 3, 130, 0 if math.cos(t * 6) > 0 else 180, 70), okk(e, 180 - x * 1.2, 340, 180 if math.cos(t * 6) > 0 else 0, 36, C("#a8e2ff")))); f.kam(t, d, (180, 270, 1.15), (180, 280, 1.5)); f.et("AYAKKABI ÇEKER", 180, 450, 180, 200, ac(t, .3, k("Üstteki")), SARI); f.et("ALT KAT GERİDE", 180, 450, 180, 330, ac(t, k("alttaki") - .2), MAV)
def kab(a, p, t, sivi=1., kuru=0.):
    yanik(a, 248, t, p, 0, avlu())
    if sivi < 1 and p > .03: h = 62 * p * np.exp(-((XX - 180) / 74.) ** 4); s = (YY >= 288 - h) & (YY < 288 - h * sivi) & (h > 1); a[s] = C("#3a1428")
    if kuru: h = 62 * p * np.exp(-((XX - 180) / 74.) ** 4); m = (YY < 288 - h) & (YY > 248 - h) & (np.abs(XX - 180) < 96); yumusak(a, m * .6 * kuru, C("#c89a50"))
@B
def s3(f, t, d, k): kab(f.a, .55 * ease((t - k("katların") + .3) / 1.4), t, 0); f.kam(t, d, (180, 280, 1.2), (180, 270, 1.7)); n = int(10000 * pr(t, .2, k("Orada"))); yaz(f.h, 180, 100, f"{n:,} ADIM".replace(",", "."), (255, 226, 110), 40, True); f.et("KÜÇÜK BOŞLUK", 180, 440, 180, 278, ac(t, k("boşluk") - .3), MAV)
@B
def s4(f, t, d, k): q = pr(t, .4, k("kabarır") + .2); kab(f.a, .55 + .45 * q, t, q); damlalar(f.a, t * .8, 20, lambda i, u: (100 + i * 8, 370 - 84 * u), "#ffeeb0", 4); f.kam(t, d, (180, 290, 1.7), (180, 280, 1.25)); f.et("BERRAK SIVI", 180, 450, 150, 330, ac(t, k("berrak") - .1, k("Boşluk")), SARI); f.et("KABARIR", 180, 450, 180, 262, ac(t, k("kabarır") - .4), TUR)
@B
def s5(f, t, d, k):
    g = k("Üstteki") - .1; b = 1 - .22 * abs(math.sin(t * 3.4)) * (t < g); kab(f.a, b, t); a = f.a
    if t < g: s = el_yan(1.); koy(a, don(s, 0), 60, -150 + 24 * abs(math.sin(t * 3.4))); f.et("DOĞAL YASTIK", 180, 450, 180, 262, ac(t, .3), SARI)
    else: [(lambda u: hucre(a, mikrop(int(t * 9) + i), 60 + i * 48 + 10 * math.sin(t * 3 + i), 60 + 116 * abs(math.sin(t * 2.3 + i)) + (18 if abs(i - 2.5) > 1.5 else 0)))(0) for i in range(6)]; f.et("MİKROP GİREMEZ", 180, 450, 180, 200, ac(t, g + .3), YESL)
    f.kam(t, d, (180, 280, 1.3), (180, 250, 1.1))


@B
def s6(f, t, d, k):
    g = k("Çünkü") - .1; a = f.a
    if t < g: topuk(a, .7, t, .5); damlalar(a, t * .7, 26, lambda i, u: (150 + (i * 23) % 60 + (i % 3) * 30, 380 + (i * 37) % 120 + 80 * u), "#8ad8ff", 4); f.kam(t, g, (180, 440, 1.2), (175, 470, 1.6)); f.et("TERLİ AYAK", 230, 150, 200, 440, ac(t, .3), MAV)
    else: surtme(a, t, hiz=8); yumusak(a, ((YY > 246) & (YY < 300)) * .4, C("#4ab8f0")); q = ease((t - g) / 1.5); f.kam(t - g, d - g, (180, 280, 1.2), (180, 280, 1.45), .3); cubuk(f.h, 40, 92, 280, .3 * q, "KURU DERİ AYRILMA", "#ffd24a"); cubuk(f.h, 40, 142, 280, .85 * q, "NEMLİ DERİ AYRILMA", "#6ad0ff")


@B
def s7(f, t, d, k):
    g = k("Çatıyı") - .1; a = f.a; kab(a, 1 if t < g else 1 - .75 * ease((t - g) / .7), t, 1 if t < g else .5); y = lerp(-150, 0, ease(t / .8)) if t < g else -200 * ease((t - g - .5) / .5); ust(a, sekil([(174, 20 + y), (186, 20 + y), (181, 212 + y), (179, 212 + y)], 5, ramp("#d8e0ea"))); top(a, 180, 18 + y, 9, C("#e84a5a"))
    if t < g: t > .7 and carpi(a, 180, 190, 52)
    else: m = (np.abs(XX - 180) < 12) & (YY > 180) & (YY < 288); a[m] = C("#3a1428"); [hucre(a, mikrop(int(t * 9) + i), 180 + (i % 5 - 2) * 40 * (1 - u) + (i % 3 - 1) * 14 * u, lerp(90, 276, u)) for i in range(9) for u in [min(1, max(0, (t - g) * .8 - i * .11))] if u > 0]
    f.kam(t, d, (180, 250, 1.1), (180, 250, 1.4)); f.et("PATLATMA", 180, 440, 180, 200, ac(t, .4, g), PEM); f.et("MİKROBA AÇIK KAPI", 180, 440, 180, 260, ac(t, g + .3), PEM)


@B
def s8(f, t, d, k):
    q = pr(t, .4, d - .5); kab(f.a, 1 - .94 * q, t, 1, q); a = f.a; n = int(24 * q); [ust(a, sekil([(76 + i * 9, 289), (84 + i * 9, 289), (84 + i * 9, 299), (76 + i * 9, 299)], 4, ramp("#ff9ab0"))) for i in range(n)]; [hucre(a, usta(int(t * 9) % 6, "#58b0e8"), 76 + n * 9, 300)] if q < 1 else None
    f.kam(t, d, (180, 280, 1.2), (180, 290, 1.5)); f.saat("%d. GÜN" % (1 + int(6 * q)), t); f.et("YENİ DERİ", 100, 450, 110, 294, ac(t, .6, k("Sıvı")), YESL); f.et("SIVI GERİ EMİLİR", 180, 450, 180, 276, ac(t, k("Sıvı"), k("eski")), MAV); f.et("ESKİ DERİ KURUR", 180, 450, 200, 260, ac(t, k("eski") - .1), TUR)


@B
def s9(f, t, d, k): g = k("doktora"); z = k("iltihap") - .3; topuk(f.a, 1, t, 1.5 + .3 * math.sin(t * 6)); t > z and damlalar(f.a, t * .5, 7, lambda i, u: (146 + i * 2, 510 + 70 * u * u), "#e8e07a", 5); yuzkart(f.h, "sik"); f.kam(t, d, (170, 430, 1.2), (160, 480, 1.9), sars_=sars(t - g, 5)); f.et("KIZARIR, ISINIR", 230, 150, 150, 470, ac(t, .2, z), PEM); f.et("İLTİHAP", 230, 150, 150, 530, ac(t, z + .1, g), SARI); f.uyari("DOKTORA GÖRÜN", t > g)


def sonraki(a): from bolum23 import tutan; tutan(a, 1., 0)
@B
def s10(f, t, d, k): siradaki(f, t, d, k, sonraki, "NEFES TUTMAK")


SES = [(1, .2, "adim", 1), (1, "Topuğunda", "pit", 1), (2, .3, "kumas", .8), (2, 2, "kumas", .8), (3, .2, "adim", .8), (3, "boşluk", "pit", 1), (4, "berrak", "fokur", .9), (5, "Üstteki", "pit", 1), (6, "Terli", "damla", .8), (6, "Çünkü", "kumas", .8), (7, .8, "pit", 1), (7, "Çatıyı", "sak", .5), (7, "mikroplara", "fokur", .6), (8, "eski", "kagit", .5), (9, "doktora", "agir", .7)]
FON = [(1, 1, "kus", 1), (2, 5, "ugultu", .9), (6, 6, "kus", .7), (7, 9, "kus", .7), (10, 10, "kus", 1)]
if __name__ == "__main__": B.calis(SES, FON)
