from sahne import *
from bolum05 import oda
B = Bolum(9, bas={1: 1.3})
def kafaic(a, dx=0., der=0., parla=0, dy=0.): a[:] = kafa_kesit(0); s = beyin_kesit(parla); s = don(s[60:300, 40:290], der) if der else s[60:300, 40:290]; koy(a, s, 40 + dx - (s.shape[1] - 250) / 2, 60 + dy - (s.shape[0] - 240) / 2)


@B
def s1(f, t, d, k):
    g = .8; q = t - g; a = f.a; kes = k("Kafatası") - .1
    if t < kes:
        a[:] = avlu(); y = lerp(90, 0, ease(t / g)) if q < 0 else 14 * eout(q / .2) * (q < .5) + 26 * ease((q - .1) / .5); adam(a, "bak" if q < 0 else "sik" if q < .9 else "endise", dx=4 * math.sin(q * 30) * (0 < q < .4), dy=y)
        ust(a, sekil([(-20, -20), (380, -20), (380, 44), (-20, 44)], 18, ramp("#8a5a30"), [([(-10, 6 + i * 14), (370, 9 + i * 14)], 1.5, 3) for i in range(3)])); [ust(a, sekil([(x, 30), (x + 34, 30), (x + 34, 660), (x, 660)], 12, ramp("#7a4c28"))) for x in (-14, 340)]; 0 < q < .3 and yildiz(a, 180, 48, 26 + q * 170); 0 < q < .7 and yaz(f.h, 180, 140, "TOK!", (255, 226, 80), 64, True, k=3)
        if q > .5: boyar(a, lambda e: [e.polygon([(180 + 96 * math.cos(p) + 9 * math.cos(z), 60 + 24 * math.sin(p) + 9 * math.sin(z)) if j % 2 == 0 else (180 + 96 * math.cos(p) + 4 * math.cos(z), 60 + 24 * math.sin(p) + 4 * math.sin(z)) for j, z in enumerate(np.arange(10) / 10 * 6.283)], fill=C("#ffe24a"), outline=INK) for p in t * 3 + np.arange(5) * 1.256])
        f.kam(t, kes, (180, 260, 1.0), (180, 170, 1.35), sars_=sars(q, 13)); f.flas = 0 <= q < .034
    else: u = t - kes; kafaic(a, 11 * math.sin(u * 9) * math.exp(-u * .8), 4 * math.sin(u * 9 + 1) * math.exp(-u * .8)); f.kam(u, d - kes, (180, 260, 1.0), (175, 190, 1.45), .4); f.et("KAFATASI DURDU", 180, 430, 268, 140, ac(t, kes + .1, k("ama"))); f.et("BEYİN DURMADI", 180, 430, 180, 180, ac(t, k("ama")), PEM)


@B
def s2(f, t, d, k):
    kafaic(f.a, 2.5 * math.sin(t * 2.2), 0, 0, 2 * math.cos(t * 1.9)); f.kam(t, d, (180, 220, 1.05), (185, 180, 1.6))
    for i in range(18): q = i / 18 * 6.283 + t * .3; x, y = 166 + 101 * math.cos(q), 190 + 76 * math.sin(q); pmask_kov()[int(y), int(x)] and top(f.a, x, y, 3, C("#c8f0ff"))
    f.et("SIVI YASTIK", 180, 430, 258, 200, ac(t, k("sıvı"), k("Bu")), MAV); f.et("KÜÇÜK SARSINTIYI EMER", 180, 430, 180, 180, ac(t, k("emer") - .4), YESL)
@FC(1)
def pmask_kov(): return pmask(spl(KOV))


@B
def s3(f, t, d, k):
    g1 = k("öne") - .1; g2 = k("geri") - .1; dx = 0
    if t > g1: dx = 15 * eout((t - g1) / .18)
    if t > g2: dx = lerp(15, -15, eout((t - g2) / .22)) if t < g2 + .6 else -15 * math.cos((t - g2 - .6) * 8) * math.exp(-(t - g2 - .6) * 1.2)
    kafaic(f.a, dx, -dx * .5); [0 < t - g < .35 and yildiz(f.a, x, y, 22 + (t - g) * 110) for g, x, y in ((g1 + .12, 262, 170), (g2 + .15, 72, 190))]; boyar(f.a, lambda e: okk(e, 200 + dx * 2, 130 if False else 178, 0 if t < g2 else 180, 70, w=12)) if t > g1 else None
    f.kam(t, d, (175, 200, 1.25), (170, 190, 1.55), sars_=sars(t - g1, 10) if t < g2 else sars(t - g2, 12)); f.saat("AĞIR ÇEKİM", t); f.et("ÖNE ÇARPAR", 180, 430, 256, 170, ac(t, g1, g2), TUR); f.et("GERİ SAVRULUR", 180, 430, 78, 190, ac(t, g2), PEM)


@B
def s4(f, t, d, k):
    a = f.a; a[:] = boya(.4 + .07 * np.sin(XX / 19 + YY / 27) * np.sin(YY / 13), ramp("#8a4a7a")); g = k("gerilir") - .4; q = ease((t - g) / .5); b = k("bükülür") - .2; w = ease((t - b) / .4)
    for i in range(6):
        y = 130 + i * 74; A = (10 * (1 - q) + 4) * math.cos(i); Y = yolu([(-20, y), (70, y + A + 26 * w * math.sin(i + t * 3)), (140, y - A - 34 * w * math.sin(i * 2 + 1)), (220, y + A + 34 * w * math.cos(i)), (290, y - A), (380, y)], 16); sinir(a, Y, True, 11 - 4 * q); nabiz(a, Y, (t * .7 + i * .17) % 1.1 if q < .5 or i % 2 else 0, C("#fff04a"), 7)
        if q > .8 and i % 2 == 0: top(a, 176, y + 4, 9 + 2 * math.sin(t * 12), C("#ff4a3a"), .8)
    boyar(a, lambda e: (okk(e, 44 - 14 * q, 60, 180, 40), okk(e, 316 + 14 * q, 60, 0, 40))) if t > g else None; f.kam(t, d, (180, 320, 1.45), (180, 320, 1.1), sars_=sars(t - g, 7)); f.et("SİNİR TELİ", 180, 470, 170, 350, ac(t, .4, g)); f.et("GERİLDİ", 180, 470, 170, 350, ac(t, g + .2, b), TUR); f.et("BÜKÜLDÜ", 180, 470, 170, 350, ac(t, b), PEM)


@B
def s5(f, t, d, k):
    from bolum05 import noron; a = f.a; a[:] = boya(.4 + .07 * np.sin(XX / 19 + YY / 27) * np.sin(YY / 13), ramp("#5a3a8a")); g = k("Beyin") - .1; q = pr(t, g, d); noron(a, 180, 300, 58, C("#6ab0ff") if t > g else C("#8a90b0"), t, 0)
    for i in range(22): an = i * 2.4; r = 40 + 90 * ((t * .5 + i * .13) % 1) if t < g else 130 - 100 * ((t * .7 + i * .13) % 1); top(a, 180 + math.cos(an) * r, 300 + math.sin(an) * r, 5, [C("#ffd24a"), C("#ff7a9a"), C("#8affa8")][i % 3])
    f.kam(t, d, (180, 300, 1.3), (180, 300, 1.05), sars_=(2 * math.sin(t * 40), 0) if t < g else (0, 0)); f.et("DÜZEN BOZULDU", 180, 470, 220, 330, ac(t, .5, g), PEM); t > g and cubuk(f.h, 70, 92, 220, 1 - .85 * q, "ENERJİ", "#ffd24a"); f.et("ONARIM SÜRÜYOR", 180, 470, 200, 320, ac(t, g + .4), YESL)


@B
def s6(f, t, d, k):
    a = f.a; b = np.zeros_like(a); b[:] = oda(); w = 6 * math.sin(t * 2); adam(b, "endise" if t > 1 else "sik", dx=w, dy=3 * math.sin(t * 1.4)); a[:] = b; o = int(8 * abs(math.sin(t * 1.7))); a[:, o:] = (a[:, o:] * .6 + b[:, :W - o] * .4).astype(np.uint8)
    yumusak(a, np.clip(1 - np.hypot((XX - 180 - w) / 80, (YY - 92) / 46), 0, 1) * (.35 + .25 * math.sin(t * 8)), C("#ff3a3a")); f.kam(t, d, (180, 230, 1.0), (180, 200, 1.25)); g = k("Buna")
    for i, (kel, ad) in enumerate((("ağrır", "BAŞ AĞRISI"), ("bulanır", "MİDE BULANTISI"), ("karışır", "KAFA KARIŞIKLIĞI"))):
        if k(kel) - .3 < t < g: x = int(fnt(32).getlength(ad)) + 20; kutu(f.h, 180 - x // 2, 330 + i * 48, x, 38); yaz(f.h, 180, 332 + i * 48, ad, (255, 192, 138), 32, True, kon=None)
    f.uyari("BEYİN SARSINTISI", t > g + .3, "#5a2a8a", 380)


@B
def s7(f, t, d, k):
    a = f.a; a[:] = oda(); g = k("Çoğu") - .1; adam(a, "saskin" if t < g else "endise", dy=math.sin(t * 3)); f.kam(t, d, (180, 280, 1.0), (180, 250, 1.12))
    if t < g: kutu(f.h, 20, 310, 320, 88, C("#7a1a2a") if t > 1.4 else C("#262042")); yaz(f.h, 180, 316, "“BAYILMADIM,", (255, 255, 255), 40, True, kon=None); yaz(f.h, 180, 354, "BİR ŞEYİM YOK.”", (255, 255, 255), 40, True, kon=None); t > 1.6 and yaz(f.h, 180, 410, "YANLIŞ", (255, 90, 100), 64, True, k=3)
    if t > g: [koy(f.a, olcek(kafa("endise" if i < 9 else "rahat")[30:250, 80:280], .2), 74 + (i % 5) * 44, 370 + (i // 5) * 58) for i in range(10) if t > g + i * .07]; f.et("ÇOĞU KİŞİ BAYILMAZ", 180, 500 if False else 330, 180, 390, ac(t, g + .4), SARI)


def futbol(a, x, y, t): top(a, x, y, 26, (240, 240, 245)); boyar(a, lambda e: [e.regular_polygon((x + 15 * math.cos(q + t) * (i > 0), y + 15 * math.sin(q + t) * (i > 0), 7), 5, fill=INK) for i, q in enumerate(np.r_[0, np.arange(5) * 1.256])])
@B
def s8(f, t, d, k):
    a = f.a; a[:] = avlu(); g = k("İyileşmeden") - .1; adam(a, "rahat" if t < g else "bak", dy=2 * math.sin(t * 2)); f.kam(t, d, (180, 300, 1.0), (190, 330, 1.18)); n = min(21, int(pr(t, .4, g) * 22))
    if t < g: kutu(f.h, 92, 380, 176, 112); boyar(f.h, lambda e: [e.rectangle([102 + (i % 7) * 23, 414 + (i // 7) * 24, 120 + (i % 7) * 23, 433 + (i // 7) * 24], fill=C("#4ac87a") if i < n else C("#4a3a74")) for i in range(21)]); yaz(f.h, 180, 380, "DİNLEN", (255, 226, 110), 32, True, kon=None)
    else: q = t - g; futbol(a, 290 - 30 * min(q, 1), 460 - 60 * abs(math.sin(q * 5)) * math.exp(-q * .6), q * 4); q > .6 and carpi(a, 262, 440, 40); f.et("HENÜZ SPOR YOK", 180, 150, 262, 440, ac(t, g + .5), PEM)


@B
def s9(f, t, d, k):
    a = f.a; a[:] = oda(); g = k("hemen"); adam(a, "sik" if t > k("giderek") else "endise", dx=4 * math.sin(t * 2.4), dy=8 * max(0, math.sin(t * 3))); yumusak(a, np.clip(1 - np.hypot((XX - 180) / 90, (YY - 100) / 60), 0, 1) * (.2 + .4 * pr(t, k("giderek"), g)) * (1 + .3 * math.sin(t * 9)), C("#ff2a2a")); f.kam(t, d, (180, 260, 1.0), (180, 220, 1.25), sars_=sars(t - g, 7)); f.et("TEKRAR KUSMA", 180, 400, 180, 236, ac(t, k("kusma") - .3, k("giderek")), TUR); f.et("ARTAN AĞRI", 180, 400, 180, 90, ac(t, k("giderek"), g), PEM); f.uyari("112'Yİ ARA", t > g)


def sonraki(a): a[:] = avlu(); s = olcek(dondurma(0), 2.2); koy(a, s, 180 - s.shape[1] / 2, 130)
@B
def s10(f, t, d, k): siradaki(f, t, d, k, sonraki, "DONDURMA")


SES = [(1, .8, "darbe", 1), (1, .85, "agir", .7), (1, "ama", "fokur", .8), (2, "sıvı", "fokur", .7), (3, "öne", "darbe", .7), (3, "geri", "vus", .8), (3, "geri", "darbe", .7, .15), (4, "gerilir", "kopus", .5), (4, "bükülür", "kopus", .7), (5, "bozulur", "elektrik", .5), (6, "ağrır", "pit", 1), (6, "bulanır", "pit", 1), (6, "karışır", "pit", 1), (6, "Buna", "agir", .7), (7, 1.6, "pit", 1), (8, "İyileşmeden", "darbe", .4), (9, "hemen", "agir", .9)]
FON = [(1, 1, "kus", 1), (8, 8, "kus", 1), (2, 5, "ugultu", .9), (3, 3, "kalp", .8), (6, 6, "kalp", .8), (7, 7, "ugultu", .6), (9, 9, "kalp", 1), (10, 10, "kus", 1)]
if __name__ == "__main__": B.calis(SES, FON)
