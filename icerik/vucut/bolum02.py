from sahne import *
from bolum01 import rontgen, holo
B = Bolum(2, bas={1: 1.35}, son={9: 1.0})


def zemin(a): a[:] = kemik_zemin()
r_ = np.random.default_rng(8); PIH = [(180 + r_.normal() * 26, KY + r_.uniform(-46, 46), r_.uniform(0, 1), r_.choice([5, 6, 7])) for _ in range(150)]
def pihti(a, p, solma=0., t=0):
    for i, (x, y, g, r) in enumerate(PIH):
        q = pr(p, g * .7, g * .7 + .3)
        if q > 0 and (i % 10) / 10 >= solma: top(a, lerp(180, x, q), lerp(KY + 30 * (1 if y > KY else -1), y, q), r, mix(C("#c81830"), C("#6a1020"), g))


@B
def s1(f, t, d, k):
    hit = .55; q = t - hit; a = f.a; a[:] = avlu()
    if q < 0:
        b = bos(); ust(b, beden_poz("yana", "yana")); ust(b, kafa("saskin")); s = don(b, 24 * (1 - t / hit)); koy(a, s, 180 - s.shape[1] / 2, 320 - s.shape[0] / 2 - 640 * (1 - (t / hit) ** 2))
    else:
        adam(a, "sik" if q < .5 else "bagir" if q < 1.4 else "endise", "asagi", "asagi", *sars(q, 6)); yumusak(a, np.clip(1 - np.hypot((XX - 296) / 30, (YY - 392) / 40), 0, 1) * (.6 + .2 * math.sin(t * 9)) * (a[..., 0] > 90), C("#e02a3a"))
        if q < .3: yildiz(a, 296, 392, 26 + q * 150)
        if q < .7: yaz(f.h, 180, 430, "KÜT!", (255, 226, 80), 64, True, k=3)
    pe = k("Peki") - .2; g = ease((t - pe) / .5)
    if g > 0: x0, x1, y0, y1 = 248, 344, int(lerp(500, 300, g)), 500; a[y0:y1, x0:x1] = rontgen()[y0:y1, x0:x1]; boyar(a, lambda e: e.rectangle([x0, y0, x1, y1], outline=(255, 255, 255), width=2))
    z = ease((t - pe) / 1.6); f.cam = (lerp(180, 290, z), lerp(320, 398, z), 1.02 + 1.3 * z, *sars(q, 14)); f.flas = 0 <= q < .034; f.et("KIRIK", 120, 200, 294, 398, ac(t, pe + .9), PEM); q > 0 and f.saat("0 SN", t)


@B
def s2(f, t, d, k):
    zemin(f.a); p = pr(t, .4, k("pıhtılaşır") + .6); kemik_yatay(f.a, 9, 15); pihti(f.a, p)
    for i in range(14):
        u = (t * .9 + i / 14) % 1; s_ = 1 if i % 2 else -1; t < k("pıhtılaşır") and top(f.a, 180 + math.sin(i * 5) * 46 * u, KY + s_ * (10 + 58 * u), 4, RK)
    f.kam(t, d, (180, KY, 1.25), (180, KY, 1.7), 1.6); f.saat("1 SAAT" if t > k("Bu") else "1 DK", t); f.et("KAN SIZAR", 180, 150, 190, KY - 34, ac(t, .5, k("Bu")), PEM); f.et("KAN PIHTISI", 180, 150, 196, KY - 26, ac(t, k("pıhtılaşır")), PEM)


@B
def s3(f, t, d, k):
    zemin(f.a); y = pr(t, k("yutar") - .3, d); kemik_yatay(f.a, 9, 15); pihti(f.a, 1, .55 * y)
    for i in range(7):
        x, yy = 150 + i * 11, KY + (-1) ** i * (20 + i * 3); y < (i + 1) / 8 and koy(f.a, sekil(spl([(2, 3), (9, 1), (12, 8), (5, 12)]), 4, KEMIK, w=14, h=14, blur=.6), x, yy)
    for i in range(5):
        s_ = -1 if i % 2 else 1; g = ease((t - .1 - i * .2) / 1.); x = lerp(180 + s_ * 260, 180 + s_ * (24 + i * 15) + 9 * math.sin(t * 1.6 + i), g); hucre(f.a, supurucu(int(t * 6 + i) % 4, int(t * 4 + i) % 2, "#8a7ae6" if i % 3 else "#4ab8a8"), x, KY + s_ * 34 + 8 * math.sin(t * 2 + i * 2), s_ < 0)
    f.kam(t, d, (180, KY, 1.35), (180, KY, 1.6), .5); f.saat("3 GÜN", t); f.et("TEMİZLİKÇİ HÜCRE", 180, 150, 206, KY - 36, ac(t, .9, k("Ölü")), C("#c8c0ff")); f.et("ÖLÜ PARÇALARI YUTAR", 180, 150, 170, KY - 20, ac(t, k("Ölü")), SARI)


@B
def s4(f, t, d, k):
    zemin(f.a); es = k("esnektir"); p = ease((t - .5) / 2.6); s_ = 9 * (1 - p) + 5 * math.sin((t - es + .5) * 9) * (t > es - .5) * math.exp(-max(0, t - es + .5) * .8); kemik_yatay(f.a, s_, lerp(15, 11, p), p); pihti(f.a, 1, .55 + .45 * p)
    for i in range(4): s2_ = -1 if i % 2 else 1; hucre(f.a, usta(int(t * 5 + i), "#4ac8a0"), 180 + s2_ * (34 + i * 12), KY + s2_ * -52 + 3 * math.sin(t * 6 + i), s2_ > 0)
    f.kam(t, d, (180, KY, 1.5), (180, KY, 1.3)); f.saat("2 HAFTA", t); f.et("YUMUŞAK KÖPRÜ", 180, 150, 180, KY - 26, ac(t, k("yumuşak"), es - .5), C("#a0f0e0")); f.et("KIKIRDAK: ESNER", 180, 150, 180, KY - 26, ac(t, es - .5), C("#a0f0e0"))


@B
def s5(f, t, d, k):
    zemin(f.a); ka = k("kalsiyum") - .6; p = pr(t, ka, d - .3); kemik_yatay(f.a, 0, 10, 1, p, .25 + .6 * p)
    for i in range(5): s_ = -1 if i % 2 else 1; hucre(f.a, usta(int(t * 7 + i), "#58b0e8"), 180 + s_ * (22 + i * 17), KY - 56 - (i % 3) * 4 + 3 * math.sin(t * 7 + i), s_ > 0)
    if t > ka - .3:
        for i in range(26): u = (t * 1.1 + i * .137) % 1; x = 110 + (i * 53) % 140; top(f.a, x, lerp(200, KY - 20, u), 3.5, (250, 250, 255))
    f.kam(t, d, (180, KY - 10, 1.3), (180, KY - 10, 1.65)); f.saat("6 HAFTA", t); f.et("KEMİK USTASI", 180, 132, 158, KY - 54, ac(t, .5, ka), MAV); f.et("KALSİYUM", 180, 132, 200, KY - 70, ac(t, ka, k("sert") - .1)); f.et("SERT KEMİK", 180, 132, 180, KY - 24, ac(t, k("sert")), SARI)


@B
def s6(f, t, d, k):
    zemin(f.a); p = .85 + .15 * ease(t / 1.); kemik_yatay(f.a, 0, 8, 1, 1.3, p); o = 5 * math.sin(t * 6); boyar(f.a, lambda e: (okk(e, 180, KY - 86 + o, 90, 36), okk(e, 180, KY + 86 - o, -90, 36)))
    f.kam(t, d, (180, KY, 1.2), (180, KY, 1.5), .5); f.saat("3 AY", t); f.et("ESKİSİNDEN KALIN", 180, 140, 200, KY - 52, ac(t, k("kalın") - .3), SARI)


@B
def s7(f, t, d, k):
    zemin(f.a); p = pr(t, .5, d - .4); kemik_yatay(f.a, 0, 8 * (1 - p), 1, 1.3, 1 - p); R = 34 + 26 * (1 - p)
    if p > .97: f.a[KY - 36:KY + 36, 172:189] = f.a[KY - 36:KY + 36, 60:77]
    for i in range(4): s_ = -1 if i % 2 else 1; hucre(f.a, usta(int(t * 9 + i), "#e88a4a", "cekic"), 180 + s_ * (14 + i * 18), KY - R - 18, s_ > 0)
    for i in range(12): u = (t * 1.4 + i / 12) % 1; p < 1 and boyar(f.a, lambda e: e.rectangle([150 + i * 6 + (i - 6) * 9 * u, KY - R - 40 * u + 90 * u * u, 153 + i * 6 + (i - 6) * 9 * u, KY - R - 37 * u + 90 * u * u], fill=C("#fbf3da"), outline=INK))
    f.kam(t, d, (180, KY - 12, 1.6), (180, KY - 12, 1.3)); f.saat("6 AY" if p < .5 else "1 YIL", t); f.et("FAZLALIK YONTULUR", 180, 132, 166, KY - R, ac(t, .5, k("aylarca")), TUR); f.et("ESKİ HÂLİ", 180, 132, 200, KY - 30, ac(t, k("bazen")), YESL)


def alci(a):
    P, r = POZ["ileri"]; s = sekil(hat(P[1:], [31, 30, 28, 26]), 28, ramp("#e6e8ee", 6, .4), [([(260 + i * 11, 440), (254 + i * 11, 510)], 2, 1.5) for i in range(7)]); boyar(a, lambda e: (e.line([(150, 300), (262, 500)], fill=C("#23407a"), width=12), e.line([(150, 300), (262, 500)], fill=C("#3f6fc0"), width=8), e.line([(212, 300), (300, 460)], fill=C("#3f6fc0"), width=8))); koy(a, s); koy(a, yumruk_el(224, 470, 21))
@B
def s8(f, t, d, k):
    a = f.a; a[:] = avlu(); adam(a, "bak" if t < k("işi") else "rahat", "ileri", dy=1.5 * math.sin(t * 3)); alci(a); f.kam(t, d, (190, 330, 1.05), (240, 410, 1.5)); f.et("ALÇI: SABİT TUTAR", 180, 150, 286, 470, ac(t, k("Yalnızca"), k("işi") - .1)); f.et("ONARIMI VÜCUT YAPAR", 180, 150, 286, 470, ac(t, k("işi")), YESL)


@B
def s9(f, t, d, k):
    a = f.a; a[:] = avlu(); adam(a, "endise", dx=1.5 * math.sin(t * 5)); yumusak(a, np.clip(1 - np.hypot((XX - 296) / 34, (YY - 400) / 56), 0, 1) * .8 * (a[..., 0] > 90), MOR); f.kam(t, d, (190, 300, 1.05), (225, 300, 1.35), sars_=sars(t - k("Hemen"), 6)); R = 30 + 4 * math.sin(t * 8); boyar(a, lambda e: [e.arc([296 - R - g, 400 - R - g, 296 + R + g, 400 + R + g], -60, 60, fill=C("#ff3a4a"), width=3) for g in (0, 12)])
    f.et("ŞİŞ", 90, 400, 280, 380, ac(t, k("şiştiyse"), k("şekli"))); f.et("ŞEKLİ BOZUK", 110, 400, 280, 400, ac(t, k("şekli"), k("onu")), TUR); f.et("OYNATMA", 110, 400, 280, 400, ac(t, k("onu"), k("Hemen")), PEM); f.uyari("HASTANEYE GİT", t > k("Hemen"))


def sonraki(a):
    from bolum03 import jel; jel(a, delik=.62, bosluk=.9)
@B
def s10(f, t, d, k): siradaki(f, t, d, k, sonraki, "BALİSTİK JEL")


SES = [(1, .3, "vus", 1), (1, .55, "darbe", 1), (1, .6, "kemik", 1), (1, "Peki", "pit", 1), (2, .5, "kopus", .7), (2, "pıhtılaşır", "fokur", .8), (3, "yutar", "isir", .6), (3, "yutar", "isir", .6, .45), (3, "temizler", "isir", .6), (4, "yumuşak", "fokur", .8), (4, "esnektir", "pit", 1), (5, "kalsiyum", "pit", 1), (5, "sert", "kemik", .5), (6, "kalın", "pit", 1), (7, "yontar", "cekic", .8), (7, "aylarca", "cekic", .8), (8, "Yalnızca", "pit", 1), (9, "Hemen", "agir", .8)]
FON = [(1, 1, "kus", 1), (8, 10, "kus", 1), (2, 7, "su", .9), (2, 7, "kalp", .6)]
if __name__ == "__main__": B.calis(SES, FON)
