from sahne import *
from bolum31 import keseler, kese, KS
B = Bolum(39, bas={1: .5})
@FC(6)
def dayi(ifade="endise"):
    """Kemal'in dayısı: kır saç, kasket, yelek"""
    b = bos(); koy4(b, beden_poz("agiz" if ifade == "bagir" else "asagi", "asagi", "#d8dce4", True) if 0 else beden_poz("agiz" if ifade in ("bagir", "sik") else "asagi", "asagi", "#c8d4e4"), 0, 0); m = (b[..., 3] > 0) & (YY > 300) & (np.abs(XX - 180) > 26 + (YY - 300) * .02) & (np.abs(XX - 180) < 74) & pmask(spl(ATLET, 8)); b[m, :3] = boya(np.clip(b[..., :3].astype(float).mean(2) / 330, 0, .95), ramp("#6a4a34"))[m]
    h = kafa(ifade).copy(); r, g, bl = (h[..., i].astype(int) for i in range(3)); L = (r + g + bl) / 3; s = (h[..., 3] > 0) & (L < 105) & (r >= bl) & (r - bl > 8) & ((YY < 172) | ((YY > 214) & (YY < 246) & (np.abs(XX - 180) < 44))) & (r < 130); h[s, :3] = boya(np.clip(.38 + L / 150, 0, .95), ramp("#a8a8b0"))[s]; koy4(b, h, 0, 0)
    ust(b, sekil(spl([(112, 128), (120, 92), (180, 74), (244, 92), (250, 128), (180, 136)]), 26, ramp("#6a6a70"), [([(140 + i * 20, 84), (136 + i * 22, 128)], 2, 2) for i in range(5)])); ust(b, sekil(spl([(116, 124), (180, 134), (248, 124), (240, 146), (180, 156), (122, 146)]), 9, ramp("#4a4a52"))); return b
def dayi_sahne(a, t): a[:] = avlu(); o = max(0, math.sin(t * 5)) ** 2; koy(a, dayi("bagir" if o > .3 else "sik"), 0, 7 * o); o > .3 and [yumusak(a, np.clip(1 - np.hypot(XX - 210 - 40 * u - i * 8, YY - 250 - 14 * i * u) / (10 + 16 * u), 0, 1) * .5, (235, 235, 225)) for i in range(-1, 2) for u in [(t * 1.6) % 1]]
def tuycuk(a, t, hiz=1., yatik=0., kisa=1., sivi=1., olu=0., kir=8, kayma=None, siyah=0.):
    """soluk borusu duvarı: tüycükler + üstte akan yapışkan sıvı"""
    a[:] = boya(.62 - YY / 1500, ramp("#e8b0b0")); q = YY > 440; a[q] = boya(.6 + .05 * np.sin(XX / 9) * np.sin(YY / 8) - (YY - 440) / 900, ramp("#d86a7a"))[q]; siyah and yumusak(a, np.ones((H, W)) * .4 * siyah, C("#3a3438"))
    for i in range(7):
        x = 6 + i * 58; ol = (i * 37 % 100) / 100 < olu; ust(a, sekil(spl([(x - 25, 432), (x + 25, 432), (x + 25, 520), (x - 25, 520)], 5), 18, ramp("#f0a0a8" if not ol else "#8a7a80"))); top(a, x, 486, 8, C("#8a4a9a" if not ol else "#4a4450"))
        for j in range(5):
            X = x - 20 + j * 10; fz = t * 9 * hiz - X / 26; s = math.sin(fz) * min(1, hiz * 1.5) * .7 * (not ol) + yatik * (1.25 if j % 2 else 1.05); L_ = 74 * kisa * (.35 if ol else 1); cizgi(a, yolu([(X, 434), (X + L_ * .5 * math.sin(s * .5), 434 - L_ * .5 * math.cos(s * .5)), (X + L_ * math.sin(s), 434 - L_ * math.cos(s))], 5), C("#ffe8d8" if not ol else "#9a8a88"), 5, 3)
    if sivi: y0 = 352 - 60 * (sivi - 1) + 5 * np.sin(XX / 27 - t * 3 * hiz); y1 = 372 + 3 * np.sin(XX / 19); m = (YY > y0 - 34) & (YY < y1); yumusak(a, m * .78, C(mix_hex("#b8e8a0", "#6a5a30", siyah))); e = np.abs(YY - y0 + 34) < 1.6; a[e] = INK
    k_ = t * 70 * hiz if kayma is None else kayma
    for i in range(kir): X = (i * 61 + k_) % 420 - 30; Y = 338 - 30 * (sivi - 1) * ((i * 7) % 5) / 4 + 5 * math.sin(i * 3 + t); (hucre(a, mikrop(int(t * 6 + i) % 12, "#7ac83a"), X, Y) if i % 3 == 0 else ust(a, sekil(spl([(X - 8, Y - 3), (X, Y - 9), (X + 9, Y - 2), (X + 4, Y + 8), (X - 6, Y + 7)]), 6, ramp("#7a6a5a" if not siyah else "#2a2428"))))
def mix_hex(a, b, x): return "#%02x%02x%02x" % mix(C(a), C(b), x)
def duman(a, t, n=9, k=.5, y=230): [yumusak(a, np.clip(1 - np.hypot((XX - ((i * 83 + t * 60) % 460 - 50)) / 70, (YY - y - 50 * math.sin(i * 2 + t)) / 44), 0, 1) * k, C("#5a5660")) for i in range(n)]


@B
def s1(f, t, d, k):
    g = k("Sebebi,") - .15; a = f.a
    if t < g: dayi_sahne(a, t); f.kam(t, g, (180, 290, 1.0), (185, 230, 1.4), sars_=(3 * math.sin(t * 47) * max(0, math.sin(t * 5)), 0)); f.saat("HER SABAH", t); f.et("DAYISI", 80, 440, 170, 330, ac(t, .2), (255, 255, 255))
    else: tuycuk(a, t, .12, .9, siyah=.5, kayma=0); f.kam(t - g, d - g, (180, 380, 1.1), (180, 390, 1.45), .3); f.et("TEMİZLİKÇİLER DURMUŞ", 180, 130, 180, 400, ac(t, g + .3), PEM)
@B
def s2(f, t, d, k): g = k("Üstlerinde") - .1; tuycuk(f.a, t, 1, 0, 1, 1 if t > g else 0, kir=0); f.kam(t, d, (180, 360, 1.0), (180, 390, 1.45)); f.et("TÜYCÜKLER", 180, 130, 180, 400, ac(t, k("tüycüklerle") - .2, g), SARI); f.et("YAPIŞKAN SIVI", 180, 130, 180, 340, ac(t, g + .2), YESL)
@B
def s3(f, t, d, k):
    g = k("Tüycükler") - .1; a = f.a; tuycuk(a, t, 1, kir=9 if t > .8 else 5); t < 1.6 and [ust(a, sekil(spl([(x - 7, y - 3), (x, y - 8), (x + 8, y - 2), (x + 4, y + 7), (x - 6, y + 6)]), 6, ramp("#7a6a5a"))) for x, y in [(40 + i * 50, lerp(80, 330, min(1, t / 1.2 - i * .05))) for i in range(7)]]
    t > g and boyar(a, lambda e: okk(e, 180 + 40 * ((t * 1.2) % 1), 250, 0, 80)); f.kam(t, d, (180, 330, 1.0), (180, 360, 1.3)); f.et("TOZ VE MİKROP", 180, 130, 160, 330, ac(t, .4, g), TUR); f.et("BOĞAZA DOĞRU", 180, 130, 220, 250, ac(t, g + .2), YESL)
@B
def s4(f, t, d, k): z = k("felç") - .2; g = k("Bir") - .1; q = pr(t, .2, z); a = f.a; tuycuk(a, t, max(.02, 1 - q), 1.0 * q, olu=.5 * pr(t, g, g + .5), siyah=.75 * q, kayma=30); duman(a, t, 9, .62 * pr(t, 0, .8), 210); f.kam(t, d, (180, 330, 1.0), (180, 400, 1.5)); f.et("DUMAN", 180, 130, 190, 220, ac(t, .2, z), (220, 220, 230)); f.et("FELÇ OLDU", 180, 130, 180, 400, ac(t, z + .1, g), PEM); f.et("BİR KISMI ÖLDÜ", 180, 130, 180, 480, ac(t, g + .2), PEM)
@B
def s5(f, t, d, k): q = ease(t / (d - .5)); a = f.a; tuycuk(a, t, .02, 1.1, olu=.5, siyah=.8, sivi=1 + 2.2 * q, kir=int(9 + 14 * q), kayma=20); f.kam(t, d, (180, 370, 1.4), (180, 320, 1.05)); yaz(f.h, 180, 90, "BANT DURDU", (255, 120, 100), 54, True, k=3) if t < k("Balgam,") - .1 else None; f.et("BİRİKİYOR", 180, 130, 180, 260, ac(t, k("Balgam,")), PEM)
@B
def s6(f, t, d, k):
    g = k("Vücut") - .1; a = f.a; o = max(0, math.sin((t - g) * 6)) ** 2 if t > g else 0
    if t < g: a[:] = _yol_ = kafa_kesit(0); koy(a, beyin_kesit(0)); [ust(a, sekil(spl([(212 + (i % 2) * 6 - 8, 430 + i * 22), (212 + (i % 2) * 6, 422 + i * 22), (220 + (i % 2) * 6, 432 + i * 22), (212 + (i % 2) * 6, 440 + i * 22)]), 7, ramp("#5a5a2a"))) for i in range(9)]; f.kam(t, g, (190, 330, 1.05), (210, 450, 1.5)); f.et("BALGAM", 90, 130, 214, 470, ac(t, .3), YESL)
    else: a[:] = kafa_kesit(1); koy(a, beyin_kesit(0)); Y = yolu([(206, 640), (208, 440), (224, 350), (262, 310), (370, 316)]); [top(a, *yolda_(Y, ((t - g) * 1.3 + i / 12) % 1), 6, C("#8a9a3a")) for i in range(12)]; f.kam(t - g, d - g, (200, 340, 1.1), (240, 320, 1.6), .3, sars_=(5 * o * math.sin(t * 60), 4 * o)); yaz(f.h, 180, 90, "ÖHÖ! ÖHÖ!", (255, 226, 80), 54, True, k=3) if o > .25 else None
def yikik(a, t, q):
    if q < .05: return keseler(a, t, 1, 0, 0)
    keseler(a, t, 1, 0, 0); r = [ (170, 210, 70), (100, 370, 84), (250, 390, 90)]
    for i, (x, y, R) in enumerate(r): z = ease(q * 1.6 - i * .25); z > .05 and (kese(a, x, y, R * (.6 + .5 * z), "#a89a9c", "#2a2028"), boyar(a, lambda e: [e.line([(x + R * math.cos(w), y + R * math.sin(w)), (x + R * .55 * math.cos(w + .2), y + R * .55 * math.sin(w + .2))], fill=C("#a89a9c"), width=7) for w in (.4, 1.9, 3.3, 4.7)]))
@B
def s7(f, t, d, k): g = k("Bu") - .1; a = f.a; q = pr(t, .6, g); yikik(a, t, q); duman(a, t, 5, .3, 300); f.kam(t, d, (180, 310, 1.05), (180, 330, 1.4)); f.saat("%d. YIL" % (1 + int(29 * pr(t, .1, g))), t); f.et("DUVARLAR YIKILDI", 180, 480, 180, 380, ac(t, k("yıkılır") - .2, g), PEM); f.et("GERİ DÖNMEZ", 180, 480, 180, 380, ac(t, g + .2), PEM)
@B
def s8(f, t, d, k): g = k("Bir") - .1; q = pr(t, .3, g); a = f.a; tuycuk(a, t, .05 + .95 * q, 1.1 * (1 - q), .35 + .65 * q, siyah=.8 * (1 - q), sivi=2.4 - 1.4 * pr(t, g, d - .4), kir=int(16 - 9 * pr(t, g, d - .4)), kayma=(t - .3) ** 2 * 16 if t > .3 else 0); f.kam(t, d, (180, 390, 1.4), (180, 350, 1.05)); f.et("BIRAKINCA UZAR", 180, 130, 180, 400, ac(t, .4, g), YESL); f.et("TEMİZLİK BAŞLADI", 180, 130, 180, 330, ac(t, k("temizliğin") - .2), YESL); g < t < k("temizliğin") and yaz(f.h, 180, 96, "ÖHÖ!", (255, 226, 80), 50, True, k=3)
@B
def s9(f, t, d, k): z = k("haftalarca") - .3; g = k("doktora") - .1; a = f.a; a[:] = avlu(); koy(a, dayi("sik" if t < z else "endise"), 0, 4 * max(0, math.sin(t * 6))); q = t < z; q and (ust(a, sekil(spl([(150, 330), (250, 316), (272, 400), (240, 440), (160, 436), (138, 390)], 6), 20, ramp("#f8f8fc"))), [top(a, x, y, r, C("#c81e2e")) for x, y, r in ((200, 366, 8), (216, 380, 5), (188, 384, 4), (206, 394, 4))]); f.kam(t, d, (185, 320, 1.15), (185, 270, 1.3), sars_=sars(t - g, 6)); f.et("KAN GÖRÜRSEN", 90, 130, 200, 370, ac(t, .3, z), TUR); (z < t < g) and yaz(f.h, 180, 92, "HAFTALARCA SÜRERSE", (255, 190, 110), 42, True, k=3); f.uyari("DOKTORA GÖRÜN", t > g)


def sonraki(a): from bolum40 import uykusuz; uykusuz(a, 0)
@B
def s10(f, t, d, k): siradaki(f, t, d, k, sonraki, "UYKUSUZ BEYİN")


SES = [(1, .3, "oksuruk", 1), (1, "Sebebi,", "agir", .7), (2, "tüycüklerle", "pit", .8), (2, "Üstlerinde", "fokur", .7), (3, .8, "pit", .7), (3, "Tüycükler", "su_akis", .5), (4, .2, "cizir", .5), (4, "felç", "agir", .9), (5, .2, "agir", .7), (6, "Vücut", "oksuruk", 1), (7, "yıkılır", "kopus", .6), (8, .4, "fokur", .7), (8, "Bir", "oksuruk", .5), (9, "doktora", "agir", .8)]
FON = [(1, 1, "kus", .9), (2, 5, "ugultu", .9), (6, 8, "ugultu", .8), (9, 9, "kus", .8), (10, 10, "gece", .9)]
if __name__ == "__main__": B.calis(SES, FON)
