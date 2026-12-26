from sahne import *
B = Bolum(4, son={9: .9})


def kollu(krem=0., yanik=0., t=0):
    """üst kol yakını: üst yarı kremli, alt yarı kremsiz"""
    b, m = kol_yakin(); a = b.copy(); s = YY - 286 + 5 * np.sin(XX / 19)
    if yanik: yumusak(a, m * np.clip(s / 10, 0, 1) * .62 * yanik, C("#e02a30"))
    if krem: yumusak(a, m * np.clip(-s / 5, 0, 1) * krem * (.5 + .22 * np.sin(XX / 13 + YY / 7) + .1), (255, 255, 255))
    return a
def gunes(a, x, y, r, t):
    boyar(a, lambda d: [d.polygon([(x + (r + 4) * math.cos(q - .12), y + (r + 4) * math.sin(q - .12)), (x + (r + 18 + 4 * math.sin(t * 5 + i)) * math.cos(q), y + (r + 18 + 4 * math.sin(t * 5 + i)) * math.sin(q)), (x + (r + 4) * math.cos(q + .12), y + (r + 4) * math.sin(q + .12))], fill=C("#ffc62a"), outline=C("#c87a10")) for i, q in enumerate(np.arange(12) / 12 * 6.283 + t * .3)]); top(a, x, y, r, C("#ffd23a")); boyar(a, lambda d: (d.ellipse([x - 9, y - 6, x - 4, y], fill=INK), d.ellipse([x + 4, y - 6, x + 9, y], fill=INK), d.arc([x - 8, y - 2, x + 8, y + 10], 20, 160, fill=INK, width=2)))
def isin(a, x, y0, y1, c, t, eg=0., bas=0.):
    """dalgalı ışın; y0->y1, t ile akar"""
    p = [(x + eg * (y - y0) + 5 * math.sin((y - t * 160) / 9), y) for y in np.arange(y0 + bas * (y1 - y0), y1, 3)]
    if len(p) > 1: boyar(a, lambda d: (d.line(p, fill=INK, width=6), d.line(p, fill=c, width=3)))
    top(a, x + eg * (y1 - y0), y1, 4, c)
UVB, UVA = C("#ff8a2a"), C("#b06aff")


@B
def s1(f, t, d, k):
    g = k("Birkaç"); q = ease((t - g) / 1.2); a = f.a
    if t < g - .2: a[:] = avlu(); adam(a, "rahat", "asagi"); gunes(a, 310, 60, 26, t); u = ease(t / 1.4); m = KOLM_ & (YY > 340) & (YY < 340 + 60 * u); yumusak(a, m * .8, (255, 255, 255)); f.kam(t, g, (180, 260, 1.0), (285, 370, 1.9), .4); f.et("KREM", 90, 440, 284, 370, ac(t, k("krem"))); return
    a[:] = kollu(1, q); f.kam(t - g, d - g, (180, 280, 1.02), (180, 290, 1.22), 1.); f.saat("0 SAAT" if q < .3 else "4 SAAT", t); f.et("KREMLİ", 110, 150, 150, 210, ac(t, g + .3)); f.et("KREMSİZ", 236, 440, 200, 380, ac(t, g + .9), PEM)
KOLM_ = pmask(spl(KOL))


@B
def s2(f, t, d, k):
    K = Kesit(0, 0, t); a = f.a; a[:] = K.ciz(); a[:236] = np.where((YY[:236] < 236)[..., None], avlu()[:236], a[:236]) if False else a[:236]; gunes(a, 180, 96, 26, t); b1, b2 = k("Biri") - .1, k("öteki") - .1
    if t > .8:
        for i, x in enumerate((70, 150, 230)): isin(a, x, 140, lerp(140, 268, eout((t - .8 - i * .1) / .6)), UVB if t > b1 else (255, 240, 160), t)
        for i, x in enumerate((110, 190, 280)): isin(a, x, 140, lerp(140, 372 if t > b2 else 268, eout((t - .8 - i * .1) / .6 if t < b2 else .5 + (t - b2) / 1.)), UVA if t > b2 else (255, 240, 160), t)
    if t > b1: [top(a, x + math.sin(t * 30 + x) * 2, 272, 6 + 2 * math.sin(t * 14), C("#ff5a2a"), .6) for x in (70, 150, 230)]
    f.kam(t, d, (180, 230, 1.0), (180, 280, 1.25)); f.et("YAKAN IŞIN (UVB)", 180, 450, 150, 268, ac(t, b1, b2), UVB); f.et("DERİNE İNEN (UVA)", 180, 450, 190, 368, ac(t, b2), C("#d8b0ff"))


@FC(2)
def hucre_zemin():
    a = np.zeros((H, W, 3), np.uint8); a[:] = boya(.5 + .05 * np.sin(XX / 13) * np.sin(YY / 17), ramp("#c85a8a"))
    ust(a, sekil(spl([(30, 150), (180, 120), (336, 150), (352, 320), (330, 480), (180, 510), (30, 480), (10, 320)]), 60, ramp("#f0a0c0"))); top(a, 180, 316, 116, C("#7a5ad0")); return a
@B
def s3(f, t, d, k):
    a = f.a; a[:] = hucre_zemin(); g = k("bozar") - .7; q = t - g; n = 15
    def dna(e):
        for i in range(n):
            y = 224 + i * 13; u = i * .55 + t * 1.2; x = 40 * math.sin(u); kop = i in (6, 7, 8) and q > 0; c1, c2 = [(C("#ff6a6a"), C("#ffd24a")), (C("#6ad0ff"), C("#8af08a"))][i % 2]; s = 14 * eout(q) if kop else 0
            e.line([180 - x, y, 180 - x * .1 - s * np.sign(x), y + s * .6], fill=c1, width=5); e.line([180 + x * .1 + s * np.sign(x), y - s * .6, 180 + x, y], fill=c2, width=5)
        for s_ in (-1, 1): p = [(180 + s_ * 40 * math.sin(j / 4 * .55 + t * 1.2), 224 + j / 4 * 13) for j in range(n * 4 - 3)]; e.line(p, fill=INK, width=9); e.line(p, fill=(250, 245, 255), width=5)
    boyar(a, dna)
    for j in range(3): u = (t - g + .5 - j * .25) / .5; 0 < u < 1 and isin(a, 40 + 12 * j, 60, lerp(60, 310, u), UVB, t, .5, max(0, u - .4))
    if 0 < q < .4: yildiz(a, 180, 315, 26 + q * 140)
    f.kam(t, d, (180, 316, 1.0), (180, 316, 1.6), 1.2, sars(q, 9)); f.et("DERİ HÜCRESİ", 180, 140, 90, 220, ac(t, .4, k("Hücrenin"))); f.et("ŞİFRE: DNA", 180, 140, 170, 260, ac(t, k("Hücrenin"), g), MAV); f.et("ŞİFRE BOZULDU", 180, 140, 180, 312, ac(t, g + .1), PEM)


@B
def s4(f, t, d, k):
    K = Kesit(0, 8 * ease(t / 2), t); a = f.a; a[:] = K.ciz(); g = k("genişler"); q = ease((t - g + .5) / 1.2); yumusak(a, (YY > 254) * np.clip(1 - (YY - 254) / 130, 0, 1) * .5 * q, C("#ff2a2a"))
    for i in range(10): x = 14 + i * 37; tup(a, [(x - 8, 358), (x - 6, 322), (x, 304), (x + 6, 322), (x + 8, 366)], 2 + 3 * q, C("#ff3a48")); u = (t * 1.3 + i * .3) % 1; top(a, *yolda_([(x - 8, 358), (x - 6, 322), (x, 304), (x + 6, 322), (x + 8, 366)], u), 3, (255, 210, 210))
    for i in range(4): hucre(a, alarmci(int(t * 8 + i)), 60 + i * 80, 336 + 3 * math.sin(t * 7 + i))
    for i in range(9): u = (t * .7 + i / 9) % 1; boyar(a, lambda e: e.line([(20 + i * 40 + 4 * math.sin(v * 9 + t * 8), 244 - u * 60 - v * 22) for v in np.arange(0, 1, .1)], fill=mix(C("#ff6a3a"), C("#3a2a4a"), u), width=3)) if t > g else None
    f.kam(t, d, (180, 300, 1.4), (180, 290, 1.1)); f.saat("4 SAAT", t); f.et("DAMAR GENİŞLER", 180, 440, 162, 320, ac(t, g, k("bölge")), PEM); f.et("GÜNEŞ YANIĞI", 180, 140, 180, 252, ac(t, k("kızarır")), C("#ff9a6a"))


@B
def s5(f, t, d, k):
    a = f.a; a[:] = boya(.42 + .06 * np.sin(XX / 21 + YY / 33), ramp("#b8506a")); g = k("yıpratır") - .8; q = ease((t - g) / 1.4)
    for i in range(9):
        y = 210 + i * 30; s = i % 2 * 26; kop = i % 3 == 1; sag = 26 * q * (1 - abs(i - 4) / 6); p = [(x, y + 7 * math.sin(x / 26 + i) + sag * math.sin(x / 360 * math.pi)) for x in range(-10, 371, 12)]
        if kop and q > 0: c = 15 + (i % 2) * 3; o = 16 * q; tup(a, [(x - o * j / c, yy + o * (j / c) ** 3 * 1.4) for j, (x, yy) in enumerate(p[:c])][::2], 6, C("#f0d8c8")); tup(a, [(x + o * (1 - j / 14), yy + o * (1 - j / 14) ** 3 * 1.4) for j, (x, yy) in enumerate(p[c:])][::2], 6, C("#f0d8c8"))
        else: tup(a, p[::2], 6, C("#f0d8c8"))
    for i, x in enumerate((90, 190, 290)): isin(a, x, 40, lerp(40, 260 + i * 60, eout((t - .4 - i * .3) / .8)), UVA, t)
    f.kam(t, d, (180, 330, 1.25), (180, 330, 1.05), .6); f.et("DESTEK LİFİ", 180, 140, 120, 268, ac(t, k("diri"), g)); f.et("LİF KOPAR", 180, 140, 196, 262, ac(t, g + .3, k("Erken")), PEM); f.et("ERKEN KIRIŞIKLIK", 180, 140, 180, 330, ac(t, k("Erken")), TUR)


def kremkat(a, kal=1., K=None):
    ys = 250 + (K.dis if K else 0); m = (YY < ys[None] + 2) & (YY > ys[None] - 30 * kal - 3 * np.sin(XX / 17) * kal); a[m] = boya(.8 - (YY - 215) / 160, ramp("#eef2fa"))[m]; e = m & ~binary_erosion(m); a[e] = C("#8a94b0")
def suzgec(a, x, y, t, yan=0): top(a, x, y, 8, C("#ffd24a") if yan else C("#7ad0f0")); boyar(a, lambda d: (d.rectangle([x - 4, y - 2, x - 3, y + 1], fill=INK), d.rectangle([x + 2, y - 2, x + 3, y + 1], fill=INK), d.arc([x - 4, y - 1, x + 4, y + 5], 10, 170, fill=INK)))
def kremli(f, t, kal=1., n=7, ter=False):
    K = Kesit(0, 0, t); a = f.a; a[:] = K.ciz(); gunes(a, 180, 70, 24, t); kremkat(a, kal, K)
    for i in range(7):
        x = 36 + i * 48; ph = (t * .9 + i * .37) % 1; var = i < n; y1 = 232 if var else (268 if i % 2 else 350); isin(a, x, 110, lerp(110, y1, min(1, ph * 2)), UVB if i % 2 else UVA, t, 0, max(0, ph * 2 - 1))
        if var:
            suzgec(a, x, 236, t, ph > .5)
            if ph > .5: u = (ph - .5) * 2; boyar(a, lambda e: [e.line([(x + s_ * (10 + v * 5) + 2 * math.sin(v * 6 + t * 9), 226 - u * 22 - v * 12) for v in np.arange(0, 1, .12)], fill=C("#ff8a5a"), width=2) for s_ in (-1, 1)])
        elif ph > .5: top(a, x, y1, 7 * (1 - ph) * 2 + 2, C("#ff4a2a"))
    if ter:
        for i in range(12): u = (t * .6 + i / 12) % 1; x = 20 + i * 30; top(a, x + 14 * u, 226 - 18 * math.sin(u * 3.14), 4, C("#8ad8ff"))
    return K
@B
def s6(f, t, d, k): kremli(f, t); f.kam(t, d, (180, 220, 1.05), (180, 240, 1.5)); f.et("SÜZGEÇ MADDE", 180, 440, 180, 238, ac(t, k("süzgeç"), k("onu")), MAV); f.et("ZARARSIZ ISI", 180, 440, 190, 218, ac(t, k("ısıya") - .4), C("#ffb08a"))
@B
def s7(f, t, d, k):
    g = k("Bu"); q = pr(t, .3, g); y = ease((t - k("yenilemek")) / .5); kal = lerp(lerp(1, .25, q), 1, y); kremli(f, t, kal, int(lerp(lerp(7, 2, q), 7, y)), q < 1); f.kam(t, d, (180, 230, 1.35), (180, 240, 1.15)); f.saat("%d SAAT" % int(2 * q + .01), t); f.et("KREM AZALIR", 180, 440, 150, 244, ac(t, k("azalır"), g), PEM); f.et("2 SAATTE BİR YENİLE", 180, 440, 180, 230, ac(t, k("iki")), YESL)


@B
def s8(f, t, d, k):
    a = f.a; K = Kesit(0, 0, t); a[:] = K.ciz(); g = k("İnce"); b = a.copy(); kremkat(a, .22, K); kremkat(b, 1., K); a[:, 182:] = b[:, 182:]; boyar(a, lambda e: e.line([181, 100, 181, 640], fill=(255, 255, 255), width=3))
    for i in range(6): x = 30 + i * 60; ince = x < 180; ph = (t * .8 + i * .3) % 1; y1 = (300 + i * 30 if ince else 232); isin(a, x, 120, lerp(120, y1, min(1, ph * 1.6)), UVB if i % 2 else UVA, t, 0, max(0, ph * 1.6 - .7)); ince and ph > .6 and top(a, x, y1, 6, C("#ff4a2a"))
    f.kam(t, d, (180, 250, 1.05), (180, 260, 1.2)); f.et("AZ SÜRÜLEN", 92, 150, 90, 246, ac(t, .5), PEM); f.et("YETERLİ", 280, 150, 270, 230, ac(t, .9), YESL); f.et("KORUMA DÜŞER", 180, 440, 90, 300, ac(t, g), PEM)


@B
def s9(f, t, d, k):
    b, m = kol_yakin(); a = f.a; a[:] = b; q = ease((t - .6) / 2.); R = 9 + 13 * q; u = np.arctan2(YY - 290, XX - 176); r = R * (1 + q * .28 * np.sin(u * 3 + 1) + q * .14 * np.sin(u * 7)); h = np.hypot(XX - 176, YY - 290) < r; I = .5 - .25 * q * np.sin(XX / 5) - (XX - 176 + YY - 290) / 120; a[h] = boya(I, ramp("#6a3a24"))[h]; e = h & ~binary_erosion(h); a[e] = C("#2a120c")
    f.kam(t, d, (180, 290, 1.3), (180, 290, 1.9), sars_=sars(t - k("doktora"), 5)); f.et("BÜYÜYOR", 180, 150, 180, 282, ac(t, k("büyüyen"), k("rengi")), TUR); f.et("RENGİ DEĞİŞİYOR", 180, 150, 180, 282, ac(t, k("rengi"), k("doktora")), TUR); f.uyari("DOKTORA GÖSTER", t > k("doktora"))


def sonraki(a): from bolum05 import soba_sahne; soba_sahne(a, 0, 1.)
@B
def s10(f, t, d, k): siradaki(f, t, d, k, sonraki, "SICAK SOBA")


SES = [(1, "krem", "fokur", .6), (1, "Birkaç", "pit", 1), (2, "Biri", "pit", 1), (2, "öteki", "pit", 1), (3, "bozar", "elektrik", 1, -.7), (3, "bozar", "kopus", .7, -.6), (4, "alarm", "pit", 1), (4, "yanar", "cizir", .8), (5, "yıpratır", "kopus", .8, -.6), (6, "yakalar", "pit", 1), (6, "ısıya", "cizir", .5), (7, "suyla", "damla", .8), (7, "yenilemek", "pit", 1), (8, "Çoğu", "pit", .8), (9, "büyüyen", "pit", 1), (9, "doktora", "agir", .8)]
FON = [(1, 1, "kus", 1), (9, 10, "kus", 1), (2, 8, "ugultu", .8)]
if __name__ == "__main__": B.calis(SES, FON)
