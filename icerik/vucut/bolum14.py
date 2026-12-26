from sahne import *
B = Bolum(14, bas={1: .9, 5: .5})
@FC(1)
def biberlik():
    a = bos(); ust(a, sekil(spl([(40, 10), (74, 10), (80, 60), (72, 90), (84, 130), (80, 160), (34, 160), (30, 130), (42, 90), (34, 60)], 6), 24, ramp("#8a4a24"))); ust(a, sekil(spl([(46, 8), (57, 0), (68, 8), (57, 18)]), 10, ramp("#e8b050"))); return a[:170, :100]
def zerre(a, t, n, f, r=2.2):
    for i in range(n): u = (t + i / n) % 1; x, y = f(i, u); boyar(a, lambda e: e.rectangle([x - r, y - r, x + r, y + r], fill=C("#2a2018") if i % 3 else C("#8a6a3a")))
def hapsu(a, t, q):
    a[:] = mutfak(); adam(a, "bagir", dy=8); damlalar(a, t * 1.8, 44, lambda i, u: (180 + math.cos(i * 2.4) * 260 * u, 226 + math.sin(i * 2.4) * 200 * u + 60 * u * u), "#c8f0ff", 3 + 2 * q); yumusak(a, np.clip(1 - np.hypot((XX - 180) / 200, (YY - 260) / 180), 0, 1) * .25, (255, 255, 255))


@B
def s1(f, t, d, k):
    g = k("Birazdan") - .1; a = f.a; a[:] = mutfak(); adam(a, "bak" if t < .8 else "saskin" if t < g else "sik", dy=3 * math.sin(t * 9) * (t > g)); s = don(biberlik(), 130 + 12 * math.sin(t * 14) * (t < 2)); koy(a, s, 214 + 160 * ease((t - 2) / .5), 40); t < 2.6 and zerre(a, t * .9, 24, lambda i, u: (lerp(230 + (i * 7) % 30, 172 + (i % 2) * 14, u ** .8), lerp(150, 198, u) + 20 * math.sin(u * 6 + i)))
    f.kam(t, d, (190, 230, 1.1), (180, 190, 1.75)); f.et("KARABİBER", 100, 430, 220, 170, ac(t, k("karabiber") - .2, g))


NS = yolu([(262, 284), (236, 262), (204, 250), (156, 252)])
@B
def s2(f, t, d, k):
    a = f.a; a[:] = kafa_kesit(0); koy(a, beyin_kesit(0)); g = k("Beyin") - .1; zerre(a, t * .5, 16, lambda i, u: (lerp(350, 226 + (i * 9) % 50, u), lerp(300, 262 + (i * 13) % 26, u ** .7)), 1.6); [cizgi(a, [(228 + i * 12, 298), (229 + i * 12 + 2 * math.sin(t * 8 + i), 288)], C("#ffd24a"), 2, 2) for i in range(5)]; cizgi(a, NS, C("#ffd24a"), 4); t > g - .6 and nabiz(a, NS, ((t - g + .6) * 1.1) % 1.1, C("#ff5a3a"), 7); t > g and top(a, 156, 252, 12 + 3 * math.sin(t * 9), C("#ffe04a"), .8)
    f.kam(t, d, (270, 280, 2.6), (210, 250, 1.7)); f.et("SİNİR UCU", 180, 440, 252, 292, ac(t, k("sinir") - .2, g), SARI); f.et("BEYİN SAPI", 180, 440, 156, 254, ac(t, g + .2), SARI)


def gogus(a, dol, bg=None): a[:] = (karanlik() * .8).astype(np.uint8) if bg is None else bg; koy(a, akciger(int(round(dol)))); 
def diyafram(a, y, sis=0): ust(a, uzuv([(30, y + 40), (90, y + 6), (180, y - 6 - sis), (270, y + 6), (330, y + 40)], [8, 10, 11, 10, 8], ramp("#c83a4a")))
@B
def s3(f, t, d, k): q = ease((t - .4) / (d - .9)); gogus(f.a, 1 + 9 * q); diyafram(f.a, 440 + 26 * q); [nabiz(f.a, yolu([(180, 20), (180, 150), (180, 250), (180 + s * 60, 310)]), (t * .9 + j * .33) % 1.05, C("#a8e2ff"), 8) for s in (-1, 1) for j in range(3)]; f.kam(t, d, (180, 330, 1.25), (180, 320, 1.0)); f.et("DERİN NEFES", 180, 100, 180, 170, ac(t, .5, k("Akciğerler")), MAV); f.et("AKCİĞER DOLAR", 180, 480, 250, 330, ac(t, k("Akciğerler") - .1), YESL)
@B
def s4(f, t, d, k):
    g = k("boğaz") - .1; h = k("göğüs") - .1; q = pr(t, h, d - .3); gogus(f.a, 10 - 2 * q); diyafram(f.a, 466 - 22 * q); x = 2 * math.sin(t * 50) * q; t > g and boyar(f.a, lambda e: (e.rectangle([160, 168, 200, 182], fill=C("#d83a4a"), outline=INK, width=3))); t > h and boyar(f.a, lambda e: [okk(e, 180 + s * (150 - 10 * math.sin(t * 9)), 250 + j * 90, 180 if s > 0 else 0, 46) for s in (-1, 1) for j in range(2)] + [okk(e, 120 + j * 120, 500 + 6 * math.sin(t * 9), -90, 46) for j in range(2)])
    yumusak(f.a, np.full((H, W), .22 * q), C("#ff2a2a")); f.kam(t, d, (180, 220, 1.3), (180, 330, 1.05), sars_=(x, 0)); f.et("BOĞAZ KAPANDI", 180, 440, 180, 176, ac(t, g + .1, h), PEM); t > h and cubuk(f.h, 60, 90, 240, .2 + .8 * q, "BASINÇ", "#ff5a5a" if q > .6 else "#ffd24a")


@B
def s5(f, t, d, k):
    g = .5; a = f.a
    if t < g: a[:] = mutfak(); adam(a, "sik", dy=-14 * ease(t / g))
    else: hapsu(a, t - g, 1)
    f.kam(t, d, (180, 220, 1.5), (180, 280, 1.0), sars_=sars(t - g, 16)); f.flas = 0 <= t - g < .034; t > g and t < g + 1.4 and yaz(f.h, 180, 400, "HAPŞUU!", (255, 226, 80), 64, True, k=3); f.et("DAMLACIK", 90, 440, 110, 300, ac(t, k("damlacıklar"), 99), MAV)


def araba(a, x, y): ust(a, sekil(spl([(x - 60, y), (x - 52, y - 24), (x - 26, y - 30), (x - 8, y - 52), (x + 30, y - 52), (x + 48, y - 28), (x + 62, y - 20), (x + 62, y)], 5), 20, ramp("#d83a3a"))); boyar(a, lambda e: (e.polygon([(x - 14, y - 32), (x - 2, y - 46), (x + 10, y - 46), (x + 10, y - 32)], fill=C("#a8e2ff"), outline=INK), e.polygon([(x + 15, y - 32), (x + 15, y - 46), (x + 27, y - 46), (x + 38, y - 32)], fill=C("#a8e2ff"), outline=INK), [(e.ellipse([x + q - 13, y - 13, x + q + 13, y + 13], fill=INK), e.ellipse([x + q - 6, y - 6, x + q + 6, y + 6], fill=C("#c8ccd8"))) for q in (-34, 36)]))
def kosan(a, x, y, t):
    w = math.sin(t * 13); ust(a, uzuv([(x, y - 50), (x - 16 * w, y - 26), (x - 22 * w - 8, y - 4)], [8, 7, 6], ramp("#2a4a8a"))); ust(a, uzuv([(x, y - 50), (x + 16 * w, y - 26), (x + 14 * w - 6, y - 4)], [8, 7, 6], ramp("#3a62b0"))); ust(a, uzuv([(x + 4, y - 88), (x, y - 50)], [12, 11], ramp("#e9edf6"))); ust(a, uzuv([(x + 4, y - 84), (x + 16 * w, y - 66), (x + 18 * w + 10, y - 60)], [6, 5, 5])); s = olcek(kafa("rahat")[30:250, 80:280], .2); koy(a, s, x - 14, y - 134)
@B
def s6(f, t, d, k):
    a = f.a; a[:] = avlu(); g = k("Bir") - .1; a[330:] = boya(.4 + .04 * np.sin(XX / 5) * np.sin(YY / 4), ramp("#5a5e6a"))[330:]; boyar(a, lambda e: [e.rectangle([(i * 80 - (t * 300) % 80), 440, (i * 80 - (t * 300) % 80) + 40, 446], fill=(255, 255, 255)) for i in range(6)])
    araba(a, lerp(-80, 460, (t % 1.6) / 1.6) if t < g else lerp(200, 520, (t - g) / .6), 420); t > g and (kosan(a, 190 + 20 * math.sin(t), 540 - 30, t), damlalar(a, t * 1.4, 14, lambda i, u: (230 + 110 * u, 420 + (i % 7) * 10), "#c8f0ff", 3)); f.kam(t, d, (180, 360, 1.05), (180, 400, 1.2)); f.et("SÖYLENEN: OTOMOBİL", 180, 150, 180, 380, ac(t, k("otomobil") - .2, g), PEM); f.et("ÖLÇÜLEN: KOŞAN İNSAN", 180, 150, 190, 400, ac(t, k("ölçülen")), YESL)


@B
def s7(f, t, d, k):
    a = f.a; gogus(a, 5 + 2 * math.sin(t * 2)); b = (t * 1.3) % 1; s = kalp(int([0, 1, 3, 2, 1, 0, 0, 0][int(b * 8)])); koy(a, s, 80, 250); R = 90 + b * 90; b < .6 and boyar(a, lambda e: e.ellipse([180 - R, 370 - R, 180 + R, 370 + R], outline=C("#ff7a8a"), width=3)); kutu(f.h, 24, 88, 312, 74); boyar(f.h, lambda e: e.line([(34 + x, 126 + (-28 if 6 < (x + t * 97) % 75 < 11 else 14 if 11 <= (x + t * 97) % 75 < 15 else 0)) for x in range(0, 292, 2)], fill=(120, 255, 150), width=3)); f.kam(t, d, (180, 340, 1.05), (180, 360, 1.4)); f.et("KALP DURMAZ", 180, 470, 180, 380, ac(t, k("durmaz") - .3), YESL)


@B
def s8(f, t, d, k):
    a = f.a; a[:] = kafa_kesit(0); koy(a, beyin_kesit(0)); q = ease((t - .4) / .8); g = k("Basınç") - .1; s = olcek(el_yan(.8)[230:380, 50:330], .52); koy(a, s, lerp(420, 268, q), 278); yumusak(a, np.clip(1.1 - np.hypot((XX - 220) / 90, (YY - 320) / 90), 0, 1) * (.3 + .25 * pr(t, .8, d)) * (XX < 322), C("#ff2a2a")); o = 5 * math.sin(t * 10)
    top(a, 120, 262, 12, C("#ffb0a0")); t > g and boyar(a, lambda e: (okk(e, 170 - o, 288, 200, 60), okk(e, 206, 400 + o, 90, 60))); f.kam(t, d, (220, 300, 1.2), (190, 310, 1.5), sars_=(2 * math.sin(t * 50) * (t > g), 0)); f.et("HAPŞIRIĞI TUTMA", 180, 440, 290, 300, ac(t, .6, g), PEM); f.et("KULAK", 80, 150, 120, 262, ac(t, k("kulağa") - .1), TUR); f.et("BOĞAZ", 250, 440, 206, 390, ac(t, k("boğaza") - .1), TUR)


@B
def s9(f, t, d, k):
    a = f.a; a[:] = mutfak(); g = k("doktora"); adam(a, "sik" if t < 1.6 else "endise", dy=6 * (t < 1.6)); ust(a, uzuv([(292, 340), (262, 262), (128, 238)], [30, 28, 23])); damlalar(a, t * 1.2, 8, lambda i, u: (150 + i * 9, 226 + 16 * u), "#c8f0ff", 3) if t < 1.6 else None; f.kam(t, d, (180, 260, 1.05), (190, 240, 1.4), sars_=sars(t - g, 5)); f.et("DİRSEĞİN İÇİNE", 180, 440, 200, 250, ac(t, .3, g), YESL); f.uyari("DOKTORA DANIŞ", t > g)


def sonraki(a): from bolum15 import tarlada; tarlada(a, 0, 1)
@B
def s10(f, t, d, k): siradaki(f, t, d, k, sonraki, "YILAN ISIRIĞI")


SES = [(1, .3, "tuz", .6), (1, "karabiber", "pit", 1), (1, "Birazdan", "nefes", .9), (2, "Beyin", "elektrik", .6), (3, .4, "nefes", 1.2), (4, "boğaz", "kapi", .5), (4, "göğüs", "kopus", .5), (5, .45, "hapsu", 1.2), (6, "otomobil", "vus", 1.2), (6, "ölçülen", "pit", 1), (7, "durmaz", "kalpatis", 1), (8, .8, "darbe", .4), (8, "Basınç", "agir", .8), (9, .3, "hapsu", .5), (9, "doktora", "pit", 1)]
FON = [(1, 1, "mutfak", 1), (5, 5, "mutfak", 1), (9, 9, "mutfak", 1), (2, 4, "ugultu", .9), (7, 7, "kalp", 1.4), (8, 8, "ugultu", .9), (6, 6, "kus", 1), (10, 10, "bocek", 1)]
if __name__ == "__main__": B.calis(SES, FON)
