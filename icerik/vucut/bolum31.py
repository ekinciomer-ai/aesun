from sahne import *
from bolum23 import tutan, o2, co2
B = Bolum(31, bas={1: .5})
def su_ust(a, y, t): m = YY > y + 7 * np.sin(XX / 23 + t * 3); yumusak(a, m * .78, C("#2a90cc")); boyar(a, lambda e: e.line([(x, y + 7 * math.sin(x / 23 + t * 3)) for x in range(-4, 368, 6)], fill=(230, 248, 255), width=4))
def denizde(a, t, ifade="endise", q=0.): a[:] = deniz(); y = 40 + 60 * q + 12 * math.sin(t * 2.4); koy(a, beden_poz(), 0, y); koy(a, kafa(ifade), 0, y); su_ust(a, 290, t)
def kese(a, x, y, r, renk="#f09aa6", ic="#5a1a30", su=0., t=0): ust(a, sekil([(x + (r + 9) * math.cos(i * .2618) * (1 + .03 * math.sin(i * 3)), y + (r + 9) * math.sin(i * .2618)) for i in range(24)], 12, ramp(renk))); m = np.hypot(XX - x, YY - y) < r; a[m] = boya(.6 - (YY - y) / (r * 5), ramp(ic))[m]; su and yumusak(a, (m & (YY > y + r - 2 * r * su + 3 * np.sin(XX / 7 + t * 4))) * .85, C("#3aa0e8"))
KS = [(110, 200), (236, 180), (60, 320), (180, 310), (300, 310), (112, 440), (242, 440)]
def keseler(a, t, dol=1., su=0., kaygan=1., n=True):
    a[:] = boya(.36 + .06 * np.sin(XX / 11 + np.sin(YY / 9)), ramp("#8a3048")); tup(a, [(180, -10), (180, 90), (180, 310)], 15, C("#e8b0b8")); [tup(a, [(180, 200), ((180 + x) / 2, (200 + y) / 2), (x, y)], 10, C("#e8b0b8")) for x, y in KS]
    for i, (x, y) in enumerate(KS):
        r = (50 + 5 * math.sin(t * 2.4)) * lerp(.42, 1, dol); kese(a, x, y, r, su=su, t=t); kaygan > 0 and boyar(a, lambda e: e.arc([x - r + 3, y - r + 3, x + r - 3, y + r - 3], 0, 360 * kaygan, fill=C("#ffe46a"), width=5)); c = [(x + (r + 13) * math.cos(j / 3), y + (r + 13) * math.sin(j / 3)) for j in range(-2, 9)]; tup(a, c, 5, RK)


@B
def s1(f, t, d, k): g = k("Bağıramadı") - .1; denizde(f.a, t, "bak" if t < k("yoruldu") - .3 else "endise" if t < g else "saskin", 1.3 * pr(t, .8, d)); f.kam(t, d, (180, 280, 1.0), (180, 250, 1.45)); f.et("YORULDU", 270, 440, 210, 260, ac(t, k("yoruldu") - .1, g), SARI); t > k("sessizdir") - .3 and yaz(f.h, 180, 92, "SESSİZ OLUR", (255, 226, 110), 50, True, k=3)
@B
def s2(f, t, d, k): a = f.a; g = k("Kanında") - .1; a[:] = su_alti(); balik(a, (t * 40) % 420 - 30, 470); s = tam_boy("sakin" if t < g else "sik", math.sin(t * 5)); koy(a, s, 54, 60 + 30 * pr(t, 0, d)); baloncuk(a, t, 180, 150, 5); yumusak(a, np.full((H, W), .3), C("#1a5a9a")); t > g and [co2(a, 130 + (i * 37) % 100, 250 + (i * 53) % 90 + 4 * math.sin(t * 4 + i)) for i in range(int(12 * pr(t, g, d - .3)))]; f.kam(t, d, (180, 300, 1.0), (180, 210, 1.6)); f.et("NEFES TUTULDU", 180, 440, 180, 172, ac(t, .5, g), MAV); t > g and cubuk(f.h, 60, 92, 240, .3 + .65 * pr(t, g, d - .2), "KARBONDİOKSİT", "#ffb03a")
@B
def s3(f, t, d, k):
    from bolum24 import sestel; g = k("ses") - .1; a = f.a
    if t < g: a[:] = kafa_kesit(1); koy(a, beyin_kesit(0)); Y = yolu([(330, 318), (262, 304), (222, 330), (210, 400), (206, 520)]); q = pr(t, k("Su") - .3, g); [top(a, *[p + 3 * math.sin(i * 7 + j) for j, p in enumerate(yolda_(Y, ((t * .9 + i / 16) % 1) * max(.15, q)))], 6, C("#4ab8ff")) for i in range(16)]; f.kam(t, g, (200, 280, 1.1), (220, 340, 1.7)); f.et("SU BOĞAZDA", 90, 130, 216, 350, ac(t, k("boğaza") - .2), MAV)
    else: sestel(a, 1 - ease((t - g - .2) / .5)); damlalar(a, t * .7, 14, lambda i, u: (60 + (i * 47) % 240, 90 + 120 * u), "#4ab8ff", 7); f.kam(t - g, d - g, (180, 310, 1.05), (180, 310, 1.3), .3, sars_=sars(t - g - .6, 6)); f.et("KAPI KAPANIR", 180, 480, 180, 330, ac(t, g + .6), PEM)
@B
def s4(f, t, d, k): g = k("Onları") - .1; q = pr(t, .5, g); keseler(f.a, t, 1, .5 * q, 1 - pr(t, g, d - .4)); f.kam(t, d, (180, 320, 1.0), (180, 320, 1.4)); f.et("HAVA KESESİ", 180, 130, 180, 270, ac(t, .3, g), (255, 255, 255)); f.et("KAYGAN MADDE SİLİNİR", 180, 480, 214, 340, ac(t, g + .1), SARI)
@B
def s5(f, t, d, k): q = ease((t - .2) / 1.3); a = f.a; keseler(a, t, 1 - q, .45, 0); g = k("Oksijen") - .1; t > g and [o2(a, 180 + 20 * math.cos(i * 2.1), 310 + 14 * math.sin(i * 2.1 + t * 3)) for i in range(4)]; t > g + .4 and carpi(a, 180, 376, 26); f.kam(t, d, (180, 320, 1.1), (180, 320, 1.6), sars_=sars(t - .2, 5)); f.et("KESE SÖNDÜ", 180, 130, 180, 290, ac(t, .5, g), PEM); f.et("OKSİJEN GEÇEMEZ", 180, 480, 180, 340, ac(t, g + .2), MAV)
@B
def s6(f, t, d, k): a = f.a; a[:] = kafa_kesit(0); koy(a, beyin_kesit(0)); g = k("Dakikalar") - .1; q = pr(t, .4, d - .3); karart(a, np.clip(1.4 - np.hypot((XX - 170) / 110, (YY - 190) / 80), 0, 1), .8 * q, "#4a5078"); [o2(a, *yolda_(yolu([(200, 620), (196, 420), (180, 280), (170, 200)]), (t * .5 + i / 4) % 1)) for i in range(int(4 * (1 - q) + .5))]; f.kam(t, d, (180, 300, 1.05), (175, 220, 1.5)); cubuk(f.h, 60, 92, 240, 1 - .9 * q, "OKSİJEN", "#6ad0ff" if q < .6 else "#ff5a4a"); f.et("DAKİKALAR ÖNEMLİ", 180, 470, 170, 200, ac(t, g + .1), PEM)
def simit(a, x, y, r=54): m = np.hypot(XX - x, (YY - y) * 1.5); q = np.abs(m - r) < 17; e = np.abs(m - r) < 20; a[e] = INK; an = (np.arctan2((YY - y) * 1.5, XX - x) / math.pi * 4).astype(int) % 2 == 0; I = .8 - np.abs(m - r) / 34; a[q & an] = boya(I, ramp("#ff5a2a"))[q & an]; a[q & ~an] = boya(I, ramp("#f8f4ec"))[q & ~an]
@B
def s7(f, t, d, k):
    g = k("Can") - .1; a = f.a; a[:] = deniz(); s = olcek(kafa("endise"), .4); s2_ = s; koy(a, s2_, 176, 236 + 5 * math.sin(t * 3)); su_ust(a, 338, t)
    if t < g: s = don(tam_boy("bagir", 0), -34); s = olcek(s, .62); koy(a, s, -20 + 10 * t, 96 + 8 * t); carpi(a, 90, 250, 66 * eout((t - .5) / .3) + 1); f.kam(t, g, (180, 320, 1.0), (170, 300, 1.2)); f.et("SEN DE ATLAMA", 180, 460, 100, 270, ac(t, .5), PEM)
    else: q = ease((t - g) / 1.); x, y = lerp(40, 196, q), lerp(560, 392, q) - 120 * math.sin(q * 3.14); cizgi(a, yolu([(40, 640), ((40 + x) / 2, 560 - 40 * (1 - q)), (x, y + 20)]), C("#f0e0b0"), 6); simit(a, x, y); f.kam(t - g, d - g, (180, 340, 1.05), (200, 350, 1.3), .3); f.et("CAN SİMİDİ AT", 100, 130, x, y, ac(t, g + .5, k("yardım") - .1), YESL); f.et("YARDIM ÇAĞIR", 100, 130, 250, 320, ac(t, k("yardım")), TUR)
@B
def s8(f, t, d, k):
    def karin(a, x, y): koy(a, olcek(mide_s(), .5), x - 44, y - 42 + 4 * math.sin(t * 9))
    def soluk(a, x, y): koy(a, olcek(akciger(5 + int(4 * abs(math.sin(t * 2)))), .32), x - 58, y - 106)
    kartlar(f, t, [(.2, "BASTIRMA", karin, 1), (k("öncelik") - .4, "ÖNCE SOLUK", soluk, 0)], deniz()); f.kam(t, d, (180, 300, 1.0), (180, 290, 1.06))
@B
def s9(f, t, d, k): g = k("Kişi") - .1; a = f.a; a[:] = deniz(); q = YY > 470; a[q] = boya(.7 + .05 * np.sin(XX / 5) * np.sin(YY / 4), ramp("#e0c088"))[q]; adam(a, "endise" if t > g else "bagir", "agiz"); tabela(a, 96, 66) if t > g else None; f.kam(t, d, (180, 300, 1.0), (180, 260, 1.25), sars_=sars(t - .3, 6)); f.uyari("112'Yİ ARA", .2 < t < g); f.et("HASTANEDE İZLENMELİ", 180, 450, 180, 330, ac(t, k("hastanede") - .3), YESL)


def sonraki(a): from bolum32 import asili; asili(a, 1.)
@B
def s10(f, t, d, k): siradaki(f, t, d, k, sonraki, "AŞI")


SES = [(1, .3, "sicra", .7), (2, .2, "hapsu", .5), (2, "Kanında", "agir", .7), (3, "boğaza", "yudum", .8), (3, "ses", "pit", 1), (4, .5, "fokur", .9), (5, .3, "buhar", .5), (5, "Oksijen", "pit", 1), (6, .3, "agir", .9), (7, .5, "pit", 1), (7, "Can", "sicra", .9, .6), (8, .3, "pit", .8), (8, "öncelik", "nefes", .9), (9, .3, "agir", .8)]
FON = [(1, 1, "deniz", 1.1), (2, 2, "su", 1.2), (3, 5, "ugultu", .9), (6, 6, "kalp", 1), (7, 9, "deniz", 1), (10, 10, "kus", 1)]
if __name__ == "__main__": B.calis(SES, FON)
