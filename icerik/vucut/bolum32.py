from sahne import *
from bolum01 import holo
B = Bolum(32, bas={1: .5})
def siringa(a, x, y, p=0.):
    """ucu (x,y), sağa uzanır"""
    ust(a, sekil([(x, y - 1), (x + 60, y - 3), (x + 60, y + 3), (x, y + 1)], 3, ramp("#c8d4e0"))); ust(a, sekil([(x + 60, y - 17), (x + 170, y - 17), (x + 170, y + 17), (x + 60, y + 17)], 12, ramp("#d8f0f8"))); z = 98 * (1 - p); z > 3 and ust(a, sekil([(x + 63, y - 12), (x + 64 + z, y - 12), (x + 64 + z, y + 12), (x + 63, y + 12)], 9, ramp("#5ad0a8"))); ust(a, sekil([(x + 66 + z, y - 5), (x + 200 + z * .6, y - 5), (x + 200 + z * .6, y + 5), (x + 66 + z, y + 5)], 5, ramp("#e8ecf4"))); ust(a, sekil([(x + 198 + z * .6, y - 18), (x + 207 + z * .6, y - 18), (x + 207 + z * .6, y + 18), (x + 198 + z * .6, y + 18)], 5, ramp("#e8ecf4")))
def asili(a, t): a[:] = kol_yakin()[0]; q = ease(t / .6); siringa(a, lerp(330, 214, q), 300, pr(t, .8, 1.8))
def parca_(a, x, y, r=1., c="#e85ad0"): ust(a, sekil([(x, y - 15 * r), (x + 10 * r, y - 2 * r), (x + 6 * r, y + 13 * r), (x - 6 * r, y + 13 * r), (x - 10 * r, y - 2 * r)], 8, ramp(c)))
def bh(a, x, y, r, c, sek, t=0, n=6):
    """savunma hücresi: çevresinde kilit çıkıntıları"""
    for i in range(n): q = i * 6.283 / n + t * .4; X, Y = x + math.cos(q) * (r + 7), y + math.sin(q) * (r + 7); boyar(a, lambda e: (e.line([x + math.cos(q) * r * .8, y + math.sin(q) * r * .8, X, Y], fill=INK, width=8), e.line([x + math.cos(q) * r * .8, y + math.sin(q) * r * .8, X, Y], fill=C(sek), width=5), e.polygon([(X + 6 * math.cos(q + j * 2.09), Y + 6 * math.sin(q + j * 2.09)) for j in range(3)], fill=C(sek), outline=INK) if sek == "#e85ad0" else e.rectangle([X - 5, Y - 5, X + 5, Y + 5], fill=C(sek), outline=INK)))
    top(a, x, y, r, C(c)); boyar(a, lambda e: ([e.ellipse([x + s * r * .36 - 3, y - 5, x + s * r * .36 + 3, y + 2], fill=INK) for s in (-1, 1)], e.arc([x - r * .3, y, x + r * .3, y + r * .4], 20, 160, fill=INK, width=3)))
def anti(a, x, y, an=0., z=1., c="#ffe03a"): R = lambda p: [(x + z * (u * math.cos(an) - v * math.sin(an)), y + z * (u * math.sin(an) + v * math.cos(an))) for u, v in p]; boyar(a, lambda e: [(e.line(R(p), fill=q, width=int(w * z))) for q, w in ((INK, 10), (C(c), 6)) for p in ([(0, 20), (0, 0)], [(0, 0), (-12, -14)], [(0, 0), (12, -14)])])
def ic_(): return (boya(.42 + .08 * np.sin(XX / 13 + 2 * np.sin(YY / 17)), ramp("#7a3a6a")))
_ic = FC(1)(ic_)
def mkr(a, x, y, z, t, c="#7ac83a"): s = olcek(mikrop(int(t * 8) % 12, c), z); koy(a, s, x - s.shape[1] / 2, y - s.shape[0] / 2)


@B
def s1(f, t, d, k):
    g = k("Kolu") - .1; h = k("İçeride") - .1; a = f.a
    if t < g: asili(a, t); f.kam(t, g, (190, 300, 1.0), (205, 300, 1.4))
    elif t < h: a[:] = kol_yakin()[0]; ust(a, sekil([(176, 284), (244, 284), (244, 316), (176, 316)], 9, ramp("#e8b88a"))); boyar(a, lambda e: e.rectangle([198, 288, 222, 312], fill=C("#f8e8d0"))); yumusak(a, np.clip(1.2 - np.hypot((XX - 210) / 80, (YY - 300) / 70), 0, 1) * (.35 + .15 * math.sin(t * 8)), C("#ff3a3a")); yuzkart(f.h, "endise"); f.kam(t - g, h - g, (205, 300, 1.1), (205, 300, 1.4), .3)
    else: a[:] = _ic(); [bh(a, 60 + (i % 3) * 120, 260 + (i // 3) * 110 + 5 * abs(math.sin(t * 6 + i)), 28, ("#6ab0ff", "#8a7ae6")[i % 2], "#ffb03a", 0) for i in range(6)]; parca_(a, 180, 150 + 5 * math.sin(t * 4), 1.6); f.kam(t - h, d - h, (180, 300, 1.05), (180, 270, 1.25), .3); yaz(f.h, 180, 88, "TATBİKAT!", (255, 226, 80), 60, True, k=3)
@B
def s2(f, t, d, k): g = k("Mikrobun") - .1; z = k("parçasını") - .5; a = f.a; a[:] = _ic(); q = ease((t - z) / .6) if t > z else 0; b = a.copy(); mkr(b, 180, 300, 5., t * .3); a[:] = b if t < g else np.where((np.arange(H)[:, None, None] + 0 * b) >= 0, (b * (1 - .55 * pr(t, g, g + .8)) + a * .55 * pr(t, g, g + .8)), 0).astype(np.uint8); t < g and carpi(a, 180, 300, 100 * eout((t - .4) / .3) + 1, w=14); t > z and (yumusak(a, np.clip(1 - np.hypot(XX - 180, YY - lerp(230, 400, q)) / 90, 0, 1) * .7, C("#ffd0ff")), parca_(a, 180, lerp(230, 400, q), 2.6)); f.kam(t, d, (180, 310, 1.0), (180, 330, 1.35)); f.et("HASTALIK DEĞİL", 180, 470, 180, 340, ac(t, .5, g), YESL); f.et("ZAYIFLATILMIŞ", 180, 470, 180, 320, ac(t, g + .3, z), SARI); f.et("SADECE BİR PARÇA", 180, 130, 180, 390, ac(t, z + .2), PEM)
@B
def s3(f, t, d, k):
    g = k("savunma") - .5; a = f.a
    if t < g: a[:] = _ic(); q = ease((t - .5) / 1.2); x = lerp(50, 200, q); z = olcek(supurucu(int(t * 6) % 4, int(q < .95)), 2.2); koy(a, z, x - z.shape[1] / 2, 330 - z.shape[0] / 2); q < .95 and parca_(a, 260, 320 + 5 * math.sin(t * 5), 1.6); f.kam(t, g, (180, 320, 1.0), (200, 320, 1.35)); f.et("NÖBETÇİ HÜCRE", 180, 470, x, 350, ac(t, .2), MAV)
    else: a[:] = holo(); D = [(118, 350), (128, 376), (112, 398)]; Y = yolu([(80, 480), (76, 430), (100, 400), (118, 372)]); [(top(a, x, y, 13, C("#7ae0a0"))) for x, y in D]; cizgi(a, Y, C("#7ae0a0"), 5); u = pr(t, g + .2, d - .5); X, Y_ = yolda_(Y, u); top(a, X, Y_, 11, C("#8a7ae6")); parca_(a, X + 9, Y_ - 9, .6); yumusak(a, np.clip(1 - np.hypot(XX - 118, YY - 374) / 60, 0, 1) * .5 * (.6 + .4 * math.sin(t * 7)), C("#a0ffc8")); f.kam(t - g, d - g, (180, 330, 1.05), (130, 390, 2.2), .3); f.et("SAVUNMA MERKEZİ", 180, 130, 118, 366, ac(t, g + .3), YESL)
@B
def s4(f, t, d, k):
    g = k("seçilir") - .3; a = f.a; a[:] = _ic(); R_ = [("#6ab0ff", "#ffb03a"), ("#8a7ae6", "#5ae0d0"), ("#e8a05a", "#ff5a4a"), ("#7ac87a", "#e8e8f0")]
    if t < g + .6: [bh(a, 70 + (i % 3) * 110, 200 + (i // 3) * 120, 30 + (5 * math.sin(t * 9) if i == 4 and t > g else 0), *(("#ffd24a", "#e85ad0") if i == 4 else R_[i % 4]), t if i != 4 else 0) for i in range(9)]; parca_(a, lerp(330, 180, ease(t / g)), lerp(120, 276, ease(t / g)), 1.3); t > g and yildiz(a, 180, 320, 60)
    else: n = 1 + int(17 * pr(t, g + .6, d - .4)); [bh(a, 180 + 25 * math.sqrt(i) * 1.9 * math.cos(i * 2.4), 320 + 25 * math.sqrt(i) * 1.9 * math.sin(i * 2.4), 22, "#ffd24a", "#e85ad0", t) for i in range(n)]
    f.kam(t, d, (180, 320, 1.0), (180, 320, 1.4 if t < g + .6 else 1.15)); f.et("UYAN HÜCRE", 180, 480, 180, 340, ac(t, g, k("çoğalır") - .2), SARI); f.et("ÇOĞALIYOR", 180, 480, 180, 330, ac(t, k("çoğalır") - .2), YESL)
@B
def s5(f, t, d, k): g = k("Antikor,") - .1; a = f.a; a[:] = _ic(); z = 28; bh(a, 80, 330 + 5 * math.sin(t * 3), 46, "#ffd24a", "#e85ad0", t); mk_ = (270, 320); mkr(a, *mk_, 3.4, t); [(lambda u: anti(a, lerp(110, mk_[0] + math.cos(i * .9) * 62, u), lerp(330, mk_[1] + math.sin(i * .9) * 62, u), (i * .9 - 1.57 + 3.14) * u + 6 * (1 - u) * t, 1.2))(ease((t - .4 - i * .3) / .9)) for i in range(7) if t > .4 + i * .3]; f.kam(t, d, (170, 320, 1.0), (230, 320, 1.4)); f.et("ANTİKOR", 90, 130, 150, 320, ac(t, .5, g), SARI); f.et("İŞARETLENDİ", 180, 480, 270, 330, ac(t, g + .5), YESL)
@B
def s6(f, t, d, k): g = k("Çoğu") - .1; a = f.a; a[:] = avlu(); q = pr(t, .3, 1.4) * (1 - pr(t, g, d - .4)); adam(a, "endise" if t < g + .5 else "rahat"); yumusak(a, np.clip(1.2 - np.hypot((XX - 290) / 46, (YY - 370) / 60), 0, 1) * .6 * q, C("#ff2a2a")); yumusak(a, np.clip(1.1 - np.hypot((XX - 180) / 80, (YY - 160) / 60), 0, 1) * .35 * q, C("#ff4a1a")); f.kam(t, d, (180, 300, 1.0), (190, 270, 1.25)); f.et("KOL AĞRISI", 90, 440, 290, 370, ac(t, .2, g), PEM); kutu(f.h, 24, 84, 116, 54); yaz(f.h, 82, 92, "%s°" % ("%.1f" % (36.6 + 1.3 * q)).replace(".", ","), (255, 160, 110) if q > .4 else (154, 255, 176), 40, True, kon=None); f.et("KISA SÜRER", 90, 440, 180, 330, ac(t, g + .2), YESL)
@B
def s7(f, t, d, k): g = k("Yüzü") - .1; a = f.a; a[:] = _ic(); q = pr(t, 0, 1.4); [bh(a, 60 + (i % 3) * 120, 200 + (i // 3) * 120, 24 * (1 - q) + 1, "#ffd24a", "#e85ad0", t) for i in range(9) if i != 4 and q < 1]; bh(a, 120, 340, 24 + 28 * q, "#5ad0a8", "#e85ad0", t * .5); q > .7 and (boyar(a, lambda e: (e.rounded_rectangle([206, 220, 338, 400], 8, fill=C("#f0e0b8"), outline=INK, width=4))), yaz(a, 272, 228, "ARANIYOR", C("#8a1a1a"), 28, True, kon=None), mkr(a, 272, 324, 2.6, t * .2)); f.kam(t, d, (180, 330, 1.0), (190, 325, 1.25)); f.et("HAFIZA HÜCRESİ", 130, 480, 120, 350, ac(t, k("hafıza") - .1, g), YESL); f.et("YÜZÜ UNUTMAZ", 180, 480, 272, 330, ac(t, g + .1), SARI)
@B
def s8(f, t, d, k): g = k("hazırdır") - .3; h = k("Bu") - .1; a = f.a; a[:] = _ic(); q = ease((t - g) / .8); [mkr(a, 300 + (i % 2) * 40 - 30 * pr(t, 0, g) + 60 * pr(t, h, d) * 2, 190 + i * 56 + 5 * math.sin(t * 5 + i), 1.6 * (1 - .8 * pr(t, h + i * .15, h + 1 + i * .15)) + .1, t) for i in range(5)]; [bh(a, lerp(-60, 60 + (i % 2) * 74, q) + 40 * pr(t, h, h + .6), 196 + i * 45, 24, ("#5ad0a8", "#ffd24a")[i % 2], "#e85ad0", t) for i in range(7)]; t > g + .4 and [anti(a, 180 + 130 * ((t * 1.3 + i / 9) % 1), 180 + (i * 53) % 260, 1.57, 1.) for i in range(9)]; f.kam(t, d, (190, 320, 1.0), (200, 320, 1.25), sars_=sars(t - h, 7)); f.et("GERÇEK MİKROP", 250, 130, 290, 240, ac(t, .2, g), PEM); t > h and yaz(f.h, 180, 92, "ÇOK DAHA HIZLI", (154, 255, 176), 50, True, k=3)
@B
def s9(f, t, d, k): g = k("yüz", 1) - .1; a = f.a; a[:] = avlu(); z = k("yüzün") - .1; q = ease((t - z) / .8) if t > z else 0; adam(a, "endise", "agiz", dy=5 * math.sin(t * 7)); [ust(a, sekil(spl([(180 + s * 30, 200), (180 + s * (56 + 10 * q), 200), (180 + s * (62 + 14 * q), 228), (180 + s * 40, 244)]), 18, TEN)) for s in (-1, 1) if q > .1]; q and yumusak(a, np.clip(1.1 - np.hypot((XX - 180) / 90, (YY - 200) / 80), 0, 1) * .35 * q, C("#ff2a2a")); f.kam(t, d, (180, 290, 1.0), (180, 230, 1.35), sars_=sars(t - g, 7)); f.et("NEFES DARLIĞI", 180, 440, 200, 320, ac(t, k("nefesin") - .1, z), TUR); f.et("YÜZ ŞİŞMESİ", 180, 440, 230, 220, ac(t, z + .1, g), TUR); f.uyari("112'Yİ ARA", t > g)


def sonraki(a): from bolum33 import kumlu; kumlu(a, 1.)
@B
def s10(f, t, d, k): siradaki(f, t, d, k, sonraki, "GÖZE KAÇAN KUM")


SES = [(1, .6, "pit", 1), (1, "İçeride", "siren", .5), (2, .4, "vus", .6), (2, "parçasını", "pit", 1), (3, .9, "isir", .6), (3, "savunma", "vus", .7), (4, "seçilir", "pit", 1), (4, "çoğalır", "fokur", .9), (5, .5, "pit", .7), (5, "Antikor,", "kilit", .8), (6, .3, "agir", .5), (7, "hafıza", "pit", 1), (8, "hazırdır", "vus", 1), (8, "Bu", "darbe", .5), (9, "yüzün", "agir", .8)]
FON = [(1, 1, "kus", .7), (2, 5, "ugultu", .9), (6, 6, "kus", .9), (7, 8, "ugultu", .9), (9, 9, "kus", .8), (10, 10, "ruzgar", .8)]
if __name__ == "__main__": B.calis(SES, FON)
