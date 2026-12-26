from sahne import *
from bolum14 import kosan
B = Bolum(30, bas={1: .5})
@FC(2)
def _mer():
    a = avlu().copy()
    for i in range(7): x, y = -20 + i * 62, 250 + i * 58; ust(a, sekil([(x, y), (370, y) if 0 else (x + 64, y), (x + 64, 660), (x, 660)], 8, ramp("#c8b89a"), blur=1)); boyar(a, lambda e: e.rectangle([x - 3, y - 6, x + 66, y + 6], fill=C("#e8dcc0"), outline=INK, width=2))
    return a
def merdiven(a, t): a[:] = _mer(); boyar(a, lambda e: e.line([(60, 170), (370, 460)], fill=C("#7a4a24"), width=9)); s = tam_boy("sik", .6 * math.sin(t * 5)); s = olcek(s, .8); koy(a, s, 108 + 2 * math.sin(t * 31), 82 + 3 * abs(math.sin(t * 5)))
@FC(2)
def salon():
    a = boya(.6 - YY / 1600 + .02 * np.sin(XX / 3), ramp("#5a7a9a")); q = YY > 500; a[q] = boya(.45 + .06 * ((XX // 40 + YY // 24) % 2), ramp("#4a4a5a"))[q]
    for x in (30, 330): ust(a, sekil([(x - 6, 120), (x + 6, 120), (x + 6, 520), (x - 6, 520)], 6, ramp("#9aa4b4")))
    for y in (200, 300, 400): boyar(a, lambda e: e.rectangle([0, y, 360, y + 8], fill=C("#3a3a4a"), outline=INK, width=2)); [ust(a, sekil([(x - 14, y - 22), (x + 14, y - 22), (x + 14, y), (x - 14, y)], 7, ramp(c))) for x, c in ((70, "#c83a3a"), (120, "#3a6ac8"), (240, "#3aa85a"), (294, "#d8a02a"))]
    return a
def halter(a, x, y): ust(a, uzuv([(x - 54, y), (x + 54, y)], [6, 6], ramp("#b8c0cc"))); [ust(a, sekil([(x + s * 46 - 12, y - 34), (x + s * 46 + 12, y - 34), (x + s * 46 + 12, y + 34), (x + s * 46 - 12, y + 34)], 11, ramp("#3a3f4c"))) for s in (-1, 1)]; ust(a, yumruk_el(x - 4, y))
def yirtik(a, t, L): [(yildiz(a, x, y, 12 + 3 * math.sin(t * 9 + i), n=7, w=3), boyar(a, lambda e: e.line([(x - 5, y - 14), (x + 4, y - 4), (x - 4, y + 4), (x + 5, y + 14)], fill=(40, 6, 14), width=5))) for i, (x, y) in enumerate(L)]
YR = [(120, 215), (238, 262), (160, 330), (90, 388), (264, 402), (190, 440)]


@B
def s1(f, t, d, k):
    g = k("Ertesi") - .15; a = f.a
    if t < g: a[:] = salon(); y = 14 * math.sin(t * 4); adam(a, "bak" if t < k("iyiydi") - .5 else "rahat", "ileri"); halter(a, POZ["ileri"][0][-1][0] + 4, POZ["ileri"][0][-1][1]); f.kam(t, g, (180, 290, 1.0), (190, 270, 1.3)); f.saat("1. GÜN", t)
    else: merdiven(a, t); f.kam(t - g, d - g, (180, 300, 1.0), (180, 250, 1.4), .3, sars_=sars(t - k("inemedi"), 7)); f.saat("2. GÜN 08.00", t); f.et("AĞRIYOR!", 90, 440, 170, 330, ac(t, k("merdivenden") - .1), PEM)
def sise2(a, x, y, c="#e8e4c0"): ust(a, sekil(spl([(x - 40, y - 60), (x - 16, y - 84), (x - 16, y - 116), (x + 16, y - 116), (x + 16, y - 84), (x + 40, y - 60), (x + 44, y + 70), (x - 44, y + 70)], 5), 22, ramp("#c8e0f0"))); ust(a, sekil([(x - 36, y - 30), (x + 36, y - 30), (x + 38, y + 62), (x - 38, y + 62)], 18, ramp(c)))
@B
def s2(f, t, d, k): g = k("Ama") - .1; a = f.a; kas_lif(a, .5 + .5 * math.sin(t * 2), t); a[:] = (a * .45).astype(np.uint8); sise2(a, 180, 300 + 5 * math.sin(t * 2), "#d8d070"); damlalar(a, t * .5, 7, lambda i, u: (156 + (i * 17) % 50, 356 - 90 * u), "#fff8c0", 4); yaz(a, 180, 300, "SÜT ASİDİ", C("#5a4a10"), 24, True, kon=None); t > g and carpi(a, 180, 290, 40 + 60 * eout((t - g) / .3), w=14); f.kam(t, d, (180, 310, 1.0), (180, 300, 1.4), sars_=sars(t - g, 9)); f.et("SUÇLU SANILAN", 180, 470, 180, 340, ac(t, .3, g), SARI); f.et("SUÇLU BU DEĞİL", 180, 470, 180, 340, ac(t, g + .2), YESL)
@B
def s3(f, t, d, k): z = k("hasarlar") - .3; a = f.a; kas_lif(a, .5 + .5 * math.sin(t * 3), t, tit=2.5 if t > z else 0); n = int(6 * pr(t, z, d - .4) + .99) if t > z else 0; yirtik(a, t, YR[:n]); f.kam(t, d, (180, 320, 1.0), (180, 320, 1.55), sars_=sars(t - z, 9)); f.et("KAS LİFİ", 180, 130, 180, 240, ac(t, .4, z), (255, 255, 255)); f.et("MİNİK YIRTIKLAR", 180, 130, 238, 262, ac(t, z + .2), PEM)
@FC(2)
def yokus():
    a = avlu().copy(); a[:] = boya(.86 - YY / 1400, ramp("#8ad0f0")); boyar(a, lambda e: (e.polygon([(-5, 330), (80, 230), (180, 320), (290, 220), (365, 300), (365, 640), (-5, 640)], fill=C("#6a9a7a"), outline=INK))); q = YY > 330 + XX * .5; a[q] = boya(.62 + .06 * np.sin(XX / 5) * np.sin(YY / 7) - (YY - 330 - XX * .5) / 900, ramp("#6aa84a"))[q]; q = np.abs(YY - 344 - XX * .5) < 14; a[q] = boya(.65 + .05 * np.sin(XX / 3), ramp("#c8a878"))[q]; return a
@B
def s4(f, t, d, k):
    g = k("Yokuş") - .1; a = f.a
    if t < g: q = .5 + .5 * math.sin(t * 3 - 1.5); kas_lif(a, 1 - q, t); yirtik(a, t, YR[:3]) if q > .6 else None; boyar(a, lambda e: [okk(e, 180 + s * (110 + 20 * q), 120, 0 if s > 0 else 180, 60) for s in (-1, 1)]); f.kam(t, g, (180, 320, 1.0), (180, 310, 1.25)); f.et("UZARKEN YÜK TAŞIMAK", 180, 480, 180, 380, ac(t, .4), SARI)
    else: a[:] = yokus(); u = (t - g) / (d - g); kosan(a, 90 + 150 * u, 394 + 75 * u, t); boyar(a, lambda e: okk(e, 300, 400, 26, 60)); f.kam(t - g, d - g, (180, 370, 1.1), (190, 390, 1.4), .3); f.et("YOKUŞ AŞAĞI", 180, 470, 110 + 130 * u, 350 + 60 * u, ac(t, g + .2), SARI)
@B
def s5(f, t, d, k):
    g = k("Bölge") - .1; a = f.a; kas_lif(a, .4, t); yirtik(a, t * .3, YR); q = pr(t, 0, 1.6)
    [hucre(a, usta(int(t * 6 + i) % 4, ("#58b0e8", "#e8a83a")[i % 2]), lerp(-60 if i % 2 else 420, x + 20, ease(q * 1.3 - i * .06)), y - 16 + 3 * math.sin(t * 6 + i)) for i, (x, y) in enumerate(YR)]; hucre(a, supurucu(int(t * 6) % 4), 60 + 60 * math.sin(t), 470)
    if t > g: yumusak(a, np.full((H, W), .22 + .1 * math.sin(t * 6)), C("#ff3a3a")); Y = yolu([(-10, 130), (120, 160), (240, 150), (370, 110)]); sinir(a, Y); [nabiz(a, Y, (t * 1.3 + i / 3) % 1.05, C("#ff4a3a"), 9) for i in range(3)]
    f.kam(t, d, (180, 320, 1.05), (180, 290, 1.25)); f.et("ONARIM EKİBİ", 180, 480, 180, 350, ac(t, .6, g), MAV); f.et("SİNİR HASSAS", 180, 480, 200, 154, ac(t, g + .3), SARI)
@B
def s6(f, t, d, k):
    a = f.a; a[:] = karanlik(); L = [("1. GÜN", 40), ("2. GÜN", 190), ("3. GÜN", 230), ("4. GÜN", 130), ("5. GÜN", 50)]; g = k("bir") - .6
    for i, (n, h) in enumerate(L): q = eout((t - .3 - i * .45) / .5); x = 34 + i * 60; c = "#ff5a4a" if h > 180 else "#f0a83a" if h > 100 else "#5ac87a"; q > 0 and ust(a, sekil([(x, 440 - h * q), (x + 46, 440 - h * q), (x + 46, 442), (x, 442)], 12, ramp(c))); yaz(a, x + 23, 450, n.split()[0], (255, 255, 255), 28, True)
    boyar(a, lambda e: e.line([20, 444, 344, 444], fill=(255, 255, 255), width=4)); yaz(a, 180, 480, "GÜN", (190, 190, 220), 28, True); t > g and yildiz(a, 177, 200 + 3 * math.sin(t * 8), 24); f.kam(t, d, (180, 330, 1.0), (180, 320, 1.15)); yaz(f.h, 180, 90, "AĞRI", (255, 130, 120), 46, True, k=3); t > g + .2 and yuzkart(f.h, "sik")
@B
def s7(f, t, d, k): g = k("Aynı") - .1; a = f.a; q = ease(t / 1.6); kas_lif(a, .5 + .5 * math.sin(t * 3), t, 170 - 50 * q, 470 + 50 * q); yumusak(a, np.full((H, W), .16 * (.6 + .4 * math.sin(t * 5))), C("#7affc0")); t > g and cubuk(f.h, 60, 92, 240, .85 - .55 * pr(t, g, g + 1.4), "AĞRI", "#ff8a6a"); f.kam(t, d, (180, 320, 1.15), (180, 320, 1.0)); f.et("DAHA DAYANIKLI", 180, 480, 180, 340, ac(t, .5, g + 9), YESL)
@B
def s8(f, t, d, k):
    g = k("Ağrıyan") - .1; a = f.a
    if t < g: a[:] = avlu(); x = -((t * 60) % 90); boyar(a, lambda e: [e.line([x + i * 90, 600, x + i * 90 + 40, 600], fill=C("#6a5a48"), width=4) for i in range(6)]); s = tam_boy("rahat", math.sin(t * 5)); koy(a, s, 50, 100 + 4 * abs(math.sin(t * 5))); f.kam(t, g, (180, 330, 1.0), (180, 320, 1.2)); f.et("HAFİF YÜRÜYÜŞ", 180, 480, 180, 440, ac(t, .3), YESL)
    else: a[:] = salon(); adam(a, "sik", "ileri", dx=2 * math.sin(t * 40)); halter(a, POZ["ileri"][0][-1][0] + 4, POZ["ileri"][0][-1][1] + 2 * math.sin(t * 30)); carpi(a, 250, 440, 60 * eout((t - g - .4) / .3) + 1); f.kam(t - g, d - g, (190, 310, 1.05), (210, 350, 1.3), .3, sars_=sars(t - g - .4, 6)); f.et("AĞIR YÜK", 90, 130, 240, 430, ac(t, g + .3), PEM)
def cay(a, x, y, c="#8a3410", z=1.): ust(a, sekil(spl([(x - 30 * z, y - 60 * z), (x + 30 * z, y - 60 * z), (x + 20 * z, y - 10 * z), (x + 28 * z, y + 40 * z), (x + 18 * z, y + 58 * z), (x - 18 * z, y + 58 * z), (x - 28 * z, y + 40 * z), (x - 20 * z, y - 10 * z)], 6), 16, ramp("#d8ecf4"))); ust(a, sekil(spl([(x - 24 * z, y - 42 * z), (x + 24 * z, y - 42 * z), (x + 15 * z, y - 8 * z), (x + 22 * z, y + 38 * z), (x + 14 * z, y + 50 * z), (x - 14 * z, y + 50 * z), (x - 22 * z, y + 38 * z), (x - 15 * z, y - 8 * z)], 6), 14, ramp(c)))
@B
def s9(f, t, d, k): g = k("hemen") - .1; a = f.a; a[:] = avlu(); adam(a, "endise", "ileri", dx=1.5 * math.sin(t * 20)); z = k("ağrın") - .1; boyar(a, lambda e: e.rounded_rectangle([16, 326, 140, 486], 12, fill=C("#26204a"), outline=(255, 255, 255), width=3)); cay(a, 78, 404, z=1.1); t > z and yumusak(a, np.clip(1.2 - np.hypot((XX - 280) / 50, (YY - 380) / 90), 0, 1) * (.4 + .2 * math.sin(t * 8)), C("#ff2020")); f.kam(t, d, (180, 310, 1.0), (180, 300, 1.25), sars_=sars(t - g, 6)); f.et("ÇAY RENGİ İDRAR", 130, 130, 78, 370, ac(t, .3, z), TUR); f.et("ŞİDDETLİ AĞRI", 250, 130, 280, 370, ac(t, z + .1, g), PEM); f.uyari("HASTANEYE GİT", t > g)


def sonraki(a): from bolum31 import denizde; denizde(a, 0)
@B
def s10(f, t, d, k): siradaki(f, t, d, k, sonraki, "BOĞULMA")


SES = [(1, .4, "agir", .5), (1, "inemedi", "agir", .9), (2, "Ama", "vus", .7), (3, "hasarlar", "kopus", .6, -.3), (4, "Yokuş", "adim", 1), (5, .5, "cekic", .5), (5, "sinirler", "elektrik", .6), (6, .3, "pit", .8), (6, "zirve", "agir", .7), (7, .4, "fokur", .7), (8, .2, "adim", .8), (8, "Ağrıyan", "pit", 1), (9, "hemen", "agir", .8)]
FON = [(1, 1, "kus", .8), (2, 3, "ugultu", .9), (4, 4, "kus", .8), (5, 7, "ugultu", .9), (8, 9, "kus", .9), (10, 10, "deniz", 1)]
if __name__ == "__main__": B.calis(SES, FON)
