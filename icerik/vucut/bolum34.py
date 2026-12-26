from sahne import *
from bolum05 import oda
B = Bolum(34)
def telefon(a, x, y, t=0, z=1.):
    ust(a, sekil([(x - 26 * z, y - 46 * z), (x + 26 * z, y - 46 * z), (x + 26 * z, y + 46 * z), (x - 26 * z, y + 46 * z)], 8, ramp("#2a2a38"))); ox = int(t * 60) % 40
    boyar(a, lambda e: (e.rectangle([x - 21 * z, y - 38 * z, x + 21 * z, y + 38 * z], fill=C("#d8f0ff")), [e.rectangle([x - 17 * z, y + (-34 + j * 20) * z, x + 17 * z, y + (-22 + j * 20) * z], fill=C(("#ff8a5a", "#5ac8a0", "#6a8aff", "#ffd24a")[(j + int(t * 2)) % 4])) for j in range(4)]))
def telefonda(a, t, ifade="bak"): a[:] = (oda() * .42).astype(np.uint8); adam(a, ifade, "ileri", dy=1.5 * math.sin(t * 2)); m = np.clip(1.1 - np.hypot((XX - 190) / 190, (YY - 300) / 230), 0, 1); a[:] = np.clip(a * (.55 + .5 * m[..., None]), 0, 255).astype(np.uint8); yumusak(a, m * .22, C("#8ac8ff")); x, y = POZ["ileri"][0][-1]; telefon(a, x, y - 30, t); ust(a, yumruk_el(x, y + 6))
def film(a, t, yag=1., su=1., delik=0., bosluk=0):
    """göz yüzeyi kesiti: altta pencere hücreleri, üstünde su, en üstte yağ"""
    a[:] = boya(.55 + YY / 1400, ramp("#5a8ab8")); w = 4 * np.sin(XX / 21 + t * 2); hs = 96 * su; ys = 400 - hs + w; r = np.ones((H, W), bool)
    if delik: r = ~((np.abs(XX - 110) < 46 * delik + 5 * np.sin(YY / 9)) | (np.abs(XX - 268) < 56 * delik + 5 * np.sin(YY / 8)))
    m = (YY > ys) & (YY < 402) & r; yumusak(a, m * .85, C("#5ac0f8")); y = (YY > ys - 20 * yag) & (YY <= ys) & r; a[y] = boya(.75 + .12 * np.sin(XX / 9 + t * 3), ramp("#ffd85a"))[y]; e = (np.abs(YY - ys) < 1.4) & r; a[e] = INK
    q = YY >= 400; a[q] = boya(.6 + .05 * np.sin(YY / 5), ramp("#e0b0b8"))[q]
    for r_ in range(3):
        for i in range(-1, 9): x = i * 46 + (r_ % 2) * 23; Y = 424 + r_ * 42; kur = delik and r_ == 0 and (abs(x - 110) < 46 or abs(x - 268) < 56); ust(a, sekil(spl([(x - 21, Y - 17), (x + 21, Y - 17), (x + 21, Y + 18), (x - 21, Y + 18)], 5), 14, ramp("#ff7a5a" if kur else "#f0c0c8"))); top(a, x, Y, 5, C("#8a4a9a"))


@B
def s1(f, t, d, k):
    g = k("Gözleri") - .1; a = f.a
    if t < g: telefonda(a, t); f.kam(t, g, (190, 300, 1.0), (180, 250, 1.35)); f.saat("%d.%02d" % (21 + int(2 * pr(t, .3, g)), int(119 * pr(t, .3, g)) % 60), t)
    else: goz_buyuk(a, .15 * (math.sin(t * 9) > .3), 22, 1.); yumusak(a, np.full((H, W), .12), C("#5aa8ff")); f.kam(t - g, d - g, (180, 320, 1.0), (180, 320, 1.4), .3); f.et("KIZARDI", 180, 480, 70, 330, ac(t, g + .2, k("Suçlu") - .1), PEM); t > k("Suçlu") - .1 and yaz(f.h, 180, 96, "SUÇLU IŞIK MI?", (255, 226, 110), 48, True, k=3)
@B
def s2(f, t, d, k):
    g = k("Her") - .1; a = f.a
    if t < g: film(a, t, 1, ease(t / 1.)); f.kam(t, g, (180, 350, 1.0), (180, 350, 1.4)); f.et("GÖZYAŞI ÖRTÜSÜ", 180, 130, 200, 340, ac(t, .4), MAV)
    else: q = max(0, math.sin((t - g) * 3.6)) ** 4; goz_buyuk(a, q, 26, 0, yas=.2); yumusak(a, np.clip(1 - np.abs(YY - 240 - 170 * (((t - g) * .57) % 1)) / 26, 0, 1) * (np.hypot((XX - 180) / 150, (YY - 322) / 76) < 1) * .6 * (q < .4), (220, 245, 255)); f.kam(t - g, d - g, (180, 320, 1.05), (180, 320, 1.25), .3); f.et("KIRPINCA YENİLENİR", 180, 480, 180, 350, ac(t, g + .2), YESL)
@B
def s3(f, t, d, k): g = k("Yağ,") - .1; a = f.a; film(a, t, 1. + .3 * (t < g) * math.sin(t * 6), 1); u = (t * .8); [top(a, 30 + (i * 53) % 320, lerp(360, 314, abs(((u + i / 8) % 1) * 2 - 1)), 6, C("#c8f0ff")) for i in range(9)]; t > g and [boyar(a, lambda e: okk(e, x, 250 - 6 * math.sin(t * 6), 270, 34, (200, 230, 255))) for x in ()]; yildiz(a, 60 + (int(t * 3) * 97) % 260, 286, 12, n=7, w=3) if t > g else None; f.kam(t, d, (180, 340, 1.1), (180, 310, 1.6)); f.et("YAĞ", 100, 130, 130, 292, ac(t, .3, g), SARI); f.et("SU", 260, 130, 240, 350, ac(t, .7, g), MAV); f.et("SU UÇAMAZ", 180, 480, 180, 310, ac(t, g + .3), YESL)
def sayi(f, n, c, p=0): kutu(f.h, 74, 84, 212, 62); yaz(f.h, 180, 90, "%d / DAKİKA" % n, c, 40, True, kon=None)
@B
def s4(f, t, d, k): a = f.a; q = max(0, math.sin(t * 5.2)) ** 4; goz_buyuk(a, q, 26, 0, yas=.15); f.kam(t, d, (180, 320, 1.0), (180, 320, 1.25)); sayi(f, max(1, int(15 * pr(t, .1, d - .5))), (154, 255, 176)); f.et("NORMAL KIRPIŞ", 180, 480, 180, 330, ac(t, .5), YESL)
@B
def s5(f, t, d, k): g = k("Çoğu") - .1; a = f.a; q = (max(0, math.sin(t * 2.2)) ** 6) * (.55 if t > g else 1); goz_buyuk(a, q, 21, .5); boyar(a, lambda e: [e.rectangle([152 + 0, 290 + j * 12, 186, 297 + j * 12], fill=C(("#ff8a5a", "#5ac8a0", "#8ab0ff")[(j + int(t * 2)) % 3])) for j in range(3)]) if q < .2 else None; yumusak(a, np.full((H, W), .14), C("#5aa8ff")); f.kam(t, d, (180, 320, 1.05), (180, 320, 1.4)); sayi(f, int(15 - 8 * pr(t, .2, g - .4)), (255, 140, 120)); f.et("YARIM KIRPIŞ", 180, 480, 180, 330, ac(t, g + .2), PEM)
@B
def s6(f, t, d, k): g = k("Açıkta") - .1; q = pr(t, .2, g - .3); a = f.a; film(a, t, 1 - .7 * q, 1 - .55 * q, pr(t, g * .45, g + .3)); damlalar(a, t * .6, int(14 * q) + 1, lambda i, u: ((i * 47) % 360, 330 - 200 * u), "#d8f4ff", 4); t > g and (yumusak(a, np.clip(1 - np.abs(YY - 420) / 60, 0, 1) * (.35 + .2 * math.sin(t * 8)), C("#ff2a1a")), [yildiz(a, x, 408, 20 + 3 * math.sin(t * 9 + x), n=7, w=3) for x in (110, 268)]); f.kam(t, d, (180, 350, 1.05), (180, 380, 1.45)); f.et("ÖRTÜ KOPTU", 180, 130, 110, 380, ac(t, g * .6, g), PEM); f.et("KURU VE YANIYOR", 180, 130, 268, 410, ac(t, g + .1), TUR)
@B
def s7(f, t, d, k): a = f.a; g = k("Bu") - .1; a[:] = (oda() * .8).astype(np.uint8); adam(a, "sik" if int(t * 2) % 3 == 0 else "endise"); damlalar(a, t * .8, 12, lambda i, u: (152 + (i % 2) * 56 + 3 * math.sin(i), 200 + 160 * u), "#8ad8ff", 6); f.kam(t, d, (180, 270, 1.15), (180, 200, 1.9)); f.et("AŞIRI SULANMA", 180, 450, 208, 230, ac(t, .4, g), MAV); f.et("KURULUĞA TEPKİ", 180, 450, 208, 230, ac(t, g), SARI)
@FC(2)
def manzara():
    a = boya(.9 - YY / 900, ramp("#8ad0f0")); boyar(a, lambda e: (e.ellipse([250, 90, 300, 140], fill=C("#fff2a0")), e.polygon([(-5, 330), (70, 210), (130, 290), (210, 160), (300, 280), (365, 230), (365, 420), (-5, 420)], fill=C("#8aa8b8"), outline=INK), e.polygon([(186, 200), (210, 160), (238, 200), (222, 196), (208, 210)], fill=(250, 252, 255)))); q = YY > 370 + 12 * np.sin(XX / 40); a[q] = boya(.65 + .06 * np.sin(XX / 5) * np.sin(YY / 6) - (YY - 370) / 900, ramp("#6ab04a"))[q]; ust(a, sekil([(96, 380), (132, 380), (132, 420), (96, 420)], 8, ramp("#f0e8d8"))); ust(a, sekil([(102, 300), (112, 290), (112, 380), (100, 380)], 5, ramp("#f0e8d8"))); boyar(a, lambda e: (e.pieslice([92, 352, 136, 408], 180, 360, fill=C("#6a90a8"), outline=INK), e.polygon([(99, 300), (106, 268), (113, 300)], fill=C("#6a90a8"), outline=INK))); b = np.zeros((H, W), bool); b[:46] = b[520:] = True; b[:, :30] = b[:, 330:] = True; b[:, 174:186] = True; b[300:310] = True; a[b] = boya(.6 + .06 * np.sin(XX / 3 + np.sin(YY / 30)), ramp("#9a6a3a"))[b]; return a
@B
def s8(f, t, d, k):
    g = k("Yirmi", 1) - .1; h = k("gözünü") - .1; a = f.a
    if t < h: a[:] = manzara(); f.kam(t, h, (180, 330, 1.0), (180, 300, 1.7)); f.et("UZAĞA BAK", 180, 480, 110, 350, ac(t, .4, g), YESL); t > g and (kutu(f.h, 110, 84, 140, 60), yaz(f.h, 180, 90, "%d SN" % max(1, int(20 * pr(t, g, h - .2))), (255, 226, 110), 44, True, kon=None)); t < g and yaz(f.h, 180, 92, "20 DAKİKADA BİR", (255, 226, 110), 44, True, k=3)
    else: q = ease((t - h - .2) / .4); goz_buyuk(a, q, 26, 0, yas=.2); f.kam(t - h, d - h, (180, 320, 1.05), (180, 320, 1.2), .3); f.et("TAM KAPAT", 180, 480, 180, 380, ac(t, h + .3), YESL)
@B
def s9(f, t, d, k): g = k("göz") - .1; z = k("ışığa") - .1; h = k("görme") - .1; a = f.a; a[:] = avlu(); adam(a, "sik" if t < h else "endise"); z < t < h and yumusak(a, np.clip(1.3 - np.hypot(XX - 330, YY - 40) / 330, 0, 1) * (.8 + .1 * math.sin(t * 9)), (255, 255, 220)); h < t < g and karart(a, np.clip(np.hypot((XX - 180) / 100, (YY - 200) / 110) - .4, 0, 1), .9, "#06040c"); t > g and tabela(a, 264, 64); f.kam(t, d, (180, 280, 1.0), (180, 230, 1.35), sars_=sars(t - g, 6)); f.et("AĞRI", 180, 440, 206, 190, ac(t, .1, z), PEM); f.et("IŞIK RAHATSIZ EDİYOR", 180, 440, 206, 190, ac(t, z, h), SARI); f.et("GÖRME KAYBI", 180, 440, 206, 190, ac(t, h, g), TUR); f.uyari("GÖZ DOKTORUNA GİT", t > g)


def sonraki(a): from bolum35 import bilek; bilek(a, 0, 1., 1.)
@B
def s10(f, t, d, k): siradaki(f, t, d, k, sonraki, "BURKULAN BİLEK")


SES = [(1, .5, "pit", .6), (1, "Gözleri", "cizir", .4), (1, "Suçlu", "pit", 1), (2, .3, "damla", .8), (2, "Her", "su_akis", .5), (3, "Yağ,", "pit", .9), (4, .6, "pit", .5), (4, 1.8, "pit", .5), (4, 3., "pit", .5), (5, "Çoğu", "agir", .6), (6, "Açıkta", "cizir", .7), (7, .3, "damla", 1), (8, .3, "pit", .8), (8, "gözünü", "pit", .8), (9, "ışığa", "cam", .4), (9, "göz", "agir", .8)]
FON = [(1, 1, "gece", 1), (2, 6, "ugultu", .9), (7, 7, "gece", .9), (8, 9, "kus", 1), (10, 10, "kus", .8)]
if __name__ == "__main__": B.calis(SES, FON)
