from sahne import *
from bolum01 import holo
from bolum05 import oda, kol_kas
B = Bolum(7, bas={1: .9})
TELY = lambda x: 404 + 10 * math.sin(x / 50)
def tutus(a, t, kiv=1., akim=True):
    a[:] = oda(); boyar(a, lambda d: (d.line([(x, TELY(x)) for x in range(-10, 371, 6)], fill=INK, width=20), d.line([(x, TELY(x)) for x in range(-10, 371, 6)], fill=C("#e8e8ee"), width=15), d.line([(x, TELY(x)) for x in range(84, 280, 6)], fill=C("#8a4a1a"), width=11), d.line([(x, TELY(x) - 2) for x in range(84, 280, 6)], fill=C("#f0a050"), width=4)))
    koy(a, el_avuc(round(kiv, 1)), (2 * math.sin(t * 70)) if akim and kiv > .8 else 0, 0)
    if akim and kiv > .8: [simsek(a, (100, TELY(100)), (70 + i * 20, 300 - i * 30), t + i, g=12) for i in range(2)]; [simsek(a, (262, TELY(262)), (300 + i * 20, 320 + i * 60), t + i * 3, g=12) for i in range(2)]; yumusak(a, np.clip(1 - np.hypot((XX - 180) / 190, (YY - 400) / 170), 0, 1) * (.18 + .12 * math.sin(t * 40)), C("#fff27a"))


@B
def s1(f, t, d, k):
    g = .6; q = t - g; tutus(f.a, t, ease(t / g)); f.kam(t, d, (180, 380, 1.05), (180, 390, 1.35), sars_=(3 * math.sin(t * 60), 2 * math.cos(t * 53)) if q > 0 else (0, 0)); f.flas = 0 <= q < .034; yuzkart(f.h, "bak" if q < 0 else "sik" if int(t * 6) % 3 else "bagir"); 0 < q < 1 and yaz(f.h, 230, 170, "ZZZT!", (255, 240, 90), 64, True, k=3); f.et("SOYULMUŞ KABLO", 180, 470, 100, 404, ac(t, k("soyulmuş"), k("Elini"))); f.et("AÇILMIYOR", 180, 470, 180, 420, ac(t, k("Elini")), PEM)


SY = yolu([(-10, 250), (60, 260), (120, 300), (146, 330)])
def kas_sahne(a, b, t, dx=0): a[:] = (karanlik() * .7).astype(np.uint8); koy(a, kol_kas(round(b * 11) / 11), dx, 0); tup(a, SY[::6] + [SY[-1]], 3, C("#ff7a6a"))
@B
def s2(f, t, d, k):
    P = 1.5; u = (t % P) / P; b = ease((u - .3) / .2) * (1 - ease((u - .65) / .25)); kas_sahne(f.a, b, t); nabiz(f.a, SY, u / .3 if u < .33 else 0, C("#fff04a"), 9); g = k("yollar"); koy(f.a, beyin(int(u < .3)), 22, 150 - 60)
    boyar(f.a, lambda e: e.line([(60, 170), (40, 220), (-6, 250)], fill=C("#ff7a6a"), width=5)); f.kam(t, d, (170, 300, 1.05), (185, 330, 1.2)); f.et("BEYİN: KÜÇÜK SİNYAL", 200, 470, 64, 132, ac(t, .5, k("kasılır", 0)), SARI); u > .33 and t > k("kasılır") - .2 and yaz(f.h, 90, 440, "KASIL" if u < .65 else "GEVŞE", (255, 154, 164) if u < .65 else (168, 226, 255), 48, True)


@B
def s3(f, t, d, k):
    g = k("elli"); kas_sahne(f.a, 1, t, 2.5 * math.sin(t * 60)); nabiz(f.a, SY, (t * 5) % 1.1, C("#fff04a"), 9); simsek(f.a, (-10, 250), (146, 330), t, g=9)
    kutu(f.h, 24, 88, 312, 84); boyar(f.h, lambda e: (e.line([34, 130, 326, 130], fill=C("#5a4a8a"), width=1), e.line([(34 + x, 130 - 30 * math.sin(x / 7 + t * 40)) for x in range(0, 292, 2)], fill=(255, 240, 90), width=3)))
    f.kam(t, d, (180, 330, 1.05), (180, 320, 1.3)); f.et("SANİYEDE 50 KEZ", 180, 184, 180, 172, ac(t, g - .2, k("Kas"))); f.et("GEVŞEYEMİYOR", 180, 470, 142, 326, ac(t, k("Kas")), PEM)


@B
def s4(f, t, d, k):
    g = k("Bu"); q = .5 + .06 * math.sin(t * 9) if t < g else lerp(.5, 1, ease((t - g) / .4)); tutus(f.a, t, q, t > g); o = 5 * math.sin(t * 8); boyar(f.a, lambda e: (okk(e, 180, 300 + o, 90, 92, C("#ff5a5a"), 16), okk(e, 300, 296 - o, -90, 46, C("#8ad0ff"), 8))) if t < g else None
    f.kam(t, d, (180, 350, 1.0), (180, 390, 1.4), sars_=(2 * math.sin(t * 60), 0) if t > g else (0, 0)); t < g and (cubuk(f.h, 20, 92, 156, pr(t, .3, 1.1) * .95, "KAPATAN", "#ff5a5a"), cubuk(f.h, 190, 92, 150, pr(t, .3, 1.1) * .5, "AÇAN", "#8ad0ff")); f.et("KİLİTLENDİ", 180, 150, 170, 390, ac(t, k("kilitlenir") - .2), PEM)


@B
def s5(f, t, d, k):
    K = Kesit(0, 0, t); a = f.a; a[:] = K.ciz(bg=oda()); g = k("içeride") - .2; q = pr(t, .4, d - .5); ic = np.clip(1.15 - np.hypot((XX - 180) / (60 + 100 * q), (YY - 480) / (40 + 90 * q)), 0, 1) * (YY > 300); yumusak(a, ic * .7 * q, C("#ff5a1a")); yumusak(a, ic ** 2 * .6 * q * (.7 + .3 * math.sin(t * 9)), C("#fff07a"))
    m = np.hypot((XX - 180) / 1.7, YY - 256) < 9; a[m & (YY > 249)] = C("#2a1210"); [simsek(a, (180, 250), (180 + s * (40 + 30 * i), 460 + i * 46), t + i + s, g=18) for i in range(2) for s in (-1, 1)]
    for i in range(6): u = (t * .7 + i / 6) % 1; top(a, 176 + 9 * math.sin(i + u * 5), 244 - 70 * u, 4 + 5 * u, mix((120, 110, 120), (220, 220, 230), u), .6)
    f.kam(t, d, (180, 250, 1.8), (180, 400, 1.1), .3); f.et("DIŞTA KÜÇÜK İZ", 180, 150, 184, 254, ac(t, k("Deride"), g)); f.et("İÇERİDE BÜYÜK YANIK", 180, 150, 180, 460, ac(t, g), TUR)


GO = yolu([(306, 640), (302, 520), (294, 400), (266, 330), (214, 360), (196, 400), (150, 350), (90, 330), (66, 400), (58, 520), (54, 640)])
@B
def s6(f, t, d, k):
    a = f.a; a[:] = holo(); g = k("Kalp"); s = kalp(int(t * 14) % 4 if t > g else [0, 2, 3, 1][int(t * 5) % 4], z=1.); s = olcek(s, .5) if True else s; x = 2.5 * math.sin(t * 60) if t > g else 0; boyar(a, lambda e: e.line(GO, fill=C("#fff04a"), width=3)); koy(a, s, 196 - s.shape[1] / 2 + x, 400 - s.shape[0] / 2); nabiz(a, GO, (t * .9) % 1.1, C("#fff04a"), 8, 7); simsek(a, (230, 360), (190, 420), t, g=10)
    kutu(f.h, 24, 88, 312, 84); y = lambda x: (-28 if 6 < (x + t * 90) % 74 < 11 else 14 if 11 <= (x + t * 90) % 74 < 15 else 0) if t < g else 9 * math.sin(x / 5 + t * 30) + 6 * math.sin(x / 3.1 - t * 23); boyar(f.h, lambda e: e.line([(34 + x, 130 + y(x)) for x in range(0, 292, 2)], fill=(120, 255, 150) if t < g else (255, 90, 100), width=3))
    f.kam(t, d, (180, 420, 1.1), (190, 400, 1.7)); f.et("KALPTEN GEÇEN AKIM", 180, 460, 196, 400, ac(t, k("yol"), g), SARI); f.et("KALP TİTRİYOR", 180, 460, 196, 400, ac(t, k("titremeye") - .5), PEM)


def salter(a, x, y, p):
    ust(a, sekil([(x - 62, y - 90), (x + 62, y - 90), (x + 62, y + 90), (x - 62, y + 90)], 12, ramp("#d8dce4"))); ust(a, sekil([(x - 36, y - 60), (x + 36, y - 60), (x + 36, y + 60), (x - 36, y + 60)], 8, ramp("#3a4050"))); yy = lerp(-34, 34, p); ust(a, sekil([(x - 26, y + yy - 20), (x + 26, y + yy - 20), (x + 26, y + yy + 20), (x - 26, y + yy + 20)], 12, ramp("#e02a3a" if p < .5 else "#3aa85a"))); return y + yy
@B
def s7(f, t, d, k):
    a = f.a; g = k("Önce") - .1
    if t < g:
        a[:] = oda(); adam(a, "sik", "ileri", dx=2 * math.sin(t * 60)); [simsek(a, (300, 440), (190 + i * 30, 380 + i * 50), t + i, g=14) for i in range(3)]; yumusak(a, np.clip(1 - np.hypot((XX - 180) / 190, (YY - 380) / 260), 0, 1) * (.15 + .1 * math.sin(t * 40)), C("#fff27a")); e_ = min(t / .8, 1); koy(a, el_yan(0.), 250 - 40 * ease(e_), 60 if False else 40); t > k("sakın") and carpi(a, 268, 330, 40); f.kam(t, g, (190, 320, 1.0), (240, 330, 1.35)); f.uyari("DOKUNMA!", k("dokunma") < t < g)
    else:
        a[:] = oda(); p = ease((t - g - .5) / .25); y = salter(a, 180, 300, p); koy(a, don(el_yan(.9), 0), 96, y - 300 - 20 + 0); f.kam(t - g, d - g, (180, 310, 1.2), (180, 310, 1.45), sars_=sars(t - g - .7, 8)); f.et("ŞALTER", 180, 150, 180, 220, ac(t, g + .2)); f.uyari("AKIM KESİLDİ", t > g + .9, "#1c7a3a")


def priz(a, x, y): ust(a, sekil([(x - 60, y - 60), (x + 60, y - 60), (x + 60, y + 60), (x - 60, y + 60)], 12, ramp("#f0f0f4"))); boyar(a, lambda d: (d.ellipse([x - 42, y - 42, x + 42, y + 42], fill=C("#c8ccd8"), outline=INK, width=2), d.ellipse([x - 36, y - 36, x + 36, y + 36], fill=C("#dfe3ec")), [d.ellipse([x + s * 17 - 6, y - 6, x + s * 17 + 6, y + 6], fill=INK) for s in (-1, 1)], [d.rectangle([x - 5, y + s * 36 - 4, x + 5, y + s * 36 + 4], fill=C("#c8a050"), outline=INK) for s in (-1, 1)]))
@B
def s8(f, t, d, k):
    a = f.a; a[:] = oda(); priz(a, 86, 330); g = k("Su,") if False else k("Su"); x = lerp(230, 112, ease(t / 1.2)); koy(a, el_yan(0.), x, 30)
    for i in range(12): u = (t * .7 + i / 12) % 1; top(a, x + 70 + i * 17, lerp(340 + 14 * math.sin(i), 520, u ** 2), 4 if i % 2 else 5, C("#7ad4ff"))
    yumusak(a, (XX > x + 50) * (np.abs(YY - 345) < 50) * (.12 + .06 * np.sin(XX / 9 + YY / 5 + t * 4)) * (np.abs(YY - 345) < 46), C("#a8e8ff")); t > g and [simsek(a, (104, 330), (x + 70, 326 + i * 10), t + i, g=12) for i in range(2)]; t > k("dokunma") - .2 and t < g and carpi(a, 190, 330, 44)
    f.kam(t, d, (180, 330, 1.05), (160, 330, 1.35)); q = ease((t - g - .5) / 1.6); t > g and (cubuk(f.h, 20, 92, 156, lerp(.95, .2, q), "DİRENÇ", "#8ad0ff"), cubuk(f.h, 190, 92, 150, lerp(.12, .95, q), "AKIM", "#ff5a5a")); f.et("ISLAK EL", 180, 440, 220, 340, ac(t, .5, g), MAV)


@B
def s9(f, t, d, k):
    a = f.a; a[:] = oda(); g = k("kalbi") - .3; adam(a, "endise" if t < k("İyi") else "rahat", dy=1.5 * math.sin(t * 3)); s = olcek(kalp([0, 2, 3, 1][int(t * 5) % 4]), .5); q = ease((t - g) / .4)
    if q > 0: pencere(a, (lambda: (lambda z: z)(np.full((150, 130, 3), C("#1a2a5a"), np.uint8)))(), 225, 250); koy(a, s, 290 - s.shape[1] / 2, 325 - s.shape[0] / 2)
    f.kam(t, d, (180, 290, 1.0), (195, 310, 1.2)); f.uyari("112'Yİ ARA", k("yüz") < t); f.et("KALP KONTROLÜ", 100, 350, 290, 330, ac(t, g + .3), PEM)


def sonraki(a): from bolum08 import baldir; baldir(a, 0, 1.)
@B
def s10(f, t, d, k): siradaki(f, t, d, k, sonraki, "KRAMP")


SES = [(1, .6, "elektrik", 1), (1, 1.2, "elektrik", .8), (1, 1.9, "elektrik", .6), (2, "yollar", "pit", 1), (2, "kasılır", "kopus", .4), (3, "elli", "elektrik", .9), (3, "Kas", "elektrik", .6), (4, "kilitlenir", "agir", .8), (5, "ısıtır", "cizir", .9), (5, "içeride", "agir", .7), (6, "geçendir", "elektrik", .7), (6, "titremeye", "agir", .8), (7, "dokunma", "elektrik", .7), (7, "şalteri", "darbe", .6), (8, .8, "damla", .8), (8, "Su", "elektrik", .8), (9, "yüz", "pit", 1), (9, "kalbi", "kalpatis", 1)]
FON = [(1, 1, "hum", 1), (3, 8, "hum", 1), (2, 2, "ugultu", .8), (9, 9, "kalp", .8), (10, 10, "kus", 1)]
if __name__ == "__main__": B.calis(SES, FON)
