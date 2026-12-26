from sahne import *
B = Bolum(10, bas={1: 1.1})
@FC(2)
def carsi():
    """Maraş dondurmacısı tezgâhı"""
    a = avlu().copy(); boyar(a, lambda d: [d.polygon([(-10 + i * 40, 40), (30 + i * 40, 40), (30 + i * 40, 92), (10 + i * 40, 106), (-10 + i * 40, 92)], fill=C("#c8202e") if i % 2 else C("#f4f0e4"), outline=INK) for i in range(10)]); boyar(a, lambda d: (d.rectangle([-2, 28, 362, 44], fill=C("#7a4a24"), outline=INK, width=2), d.rectangle([-2, 520, 362, 642], fill=C("#a8682e"), outline=INK, width=2)))
    for x in (20, 340): ust(a, sekil([(x - 22, 452), (x + 22, 452), (x + 26, 530), (x - 26, 530)], 16, ramp("#c87a3a"))); ust(a, sekil([(x - 26, 444), (x + 26, 444), (x + 26, 456), (x - 26, 456)], 5, ramp("#e8b050")))
    return a
def yiyen(a, t, ifade, isirik, x=0, y=0): a[:] = carsi(); adam(a, ifade, dy=y); s = dondurma(isirik); koy(a, s, 196 + x, 200 + y); koy(a, yumruk_el(262 + x, 350 + y, 24)); 


@B
def s1(f, t, d, k):
    g = .8; q = t - g; yiyen(f.a, t, "bak" if q < -.2 else "rahat" if q < .5 else "sik", 0 if q < 0 else 2, lerp(60, -46, ease(t / g)) if q < 0 else lerp(-46, 20, ease((q - .3) / .6)), 0); z = .8
    if q > z: yumusak(f.a, np.clip(1 - np.hypot((XX - 180) / 78, (YY - 100) / 40), 0, 1) * (.55 + .3 * math.sin(t * 10)), C("#5ac8ff")); 0 < q - z < .3 and yildiz(f.a, 180, 96, 26 + (q - z) * 150, C("#aee8ff"))
    f.kam(t, d, (180, 270, 1.05), (180, 170, 1.45), sars_=sars(q - z, 9)); 0 < q < .7 and yaz(f.h, 90, 330, "HAP!", (255, 226, 80), 64, True, k=3); f.et("ALIN: SICAK", 90, 430, 180, 92, ac(t, k("soğuk"), k("ağzı") - .2)); f.et("AĞIZ: SOĞUK", 90, 430, 180, 226, ac(t, k("ağzı") - .1), MAV)


def agizdaki(a, t, sog=1.): a[:] = kafa_kesit(1); koy(a, beyin_kesit(0)); s = sekil(spl([(226, 324), (250, 314), (278, 318), (282, 336), (250, 344), (226, 338)]), 14, ramp("#fff2dc", 6, .3)); koy(a, s, 0, math.sin(t * 5)); yumusak(a, np.clip(1 - np.hypot((XX - 250) / 60, (YY - 302) / 26), 0, 1) * .6 * sog * (.8 + .2 * math.sin(t * 7)), C("#5ac8ff"))
@B
def s2(f, t, d, k):
    agizdaki(f.a, t, ease(t / .8)); g = k("Orada")
    for i in range(6):
        x = 224 + i * 11; [boyar(f.a, lambda e: e.line([(x + 2 * j, 300), (x + 3 + 2 * j, 292), (x - 2 + j, 284)], fill=c, width=2)) for j, c in ((0, C("#ff4a5a")), (2, C("#ffe04a")))] if t > g - .2 else None
    for i in range(10): u = (t * .6 + i / 10) % 1; x, y = 226 + (i * 23) % 56, 326 - 24 * u; boyar(f.a, lambda e: (e.line([x - 3, y, x + 3, y], fill=(230, 250, 255)), e.line([x, y - 3, x, y + 3], fill=(230, 250, 255))))
    f.kam(t, d, (190, 260, 1.05), (252, 302, 2.6)); f.et("DAMAK", 100, 440, 250, 302, ac(t, k("damağın") - .1, g), MAV); f.et("DAMAR VE SİNİR", 180, 440, 250, 292, ac(t, g), SARI)


@B
def s3(f, t, d, k):
    g1 = k("daraldığı") - .5; g2 = k("genişlediği") - .5; v = lerp(1, .5, ease((t - g1) / .6)); v = lerp(v, 1.25, eout((t - g2) / .4)); a = f.a; a[:] = damar_zemin(round(v * 20) / 20); akis(a, t, 60 + 60 * v, 14, 118 * v, r=max(9, int(17 * min(1, v)))); yumusak(a, np.full((H, W), .3 * (t < g2)), C("#4ab8ff")); s = -1 if t < g2 else 1; t > g1 and boyar(a, lambda e: [okk(e, x, 320 + z * (118 * v + (40 if s < 0 else 20) + 5 * math.sin(t * 9)), 90 * z * s, 40) for x in (90, 270) for z in (-1, 1)])
    Y = yolu([(-10, 84), (100, 100), (220, 84), (380, 100)]); sinir(a, Y); nabiz(a, Y, ((t - g2) * 1.4) % 1.1 if t > g2 else 0, C("#ff5a4a"), 10); f.kam(t, d, (180, 330, 1.15), (180, 270, 1.05), sars_=sars(t - g2, 8)); f.et("ÖNCE DARALIR", 180, 460, 180, 340, ac(t, g1 + .1, g2), MAV); f.et("SONRA GENİŞLER", 180, 460, 180, 340, ac(t, g2 + .1, k("Bu")), PEM); f.et("SİNİR UYARILDI", 180, 460, 200, 90, ac(t, k("sinir") if False else k("Bu") + .2), SARI)


T1 = yolu([(252, 300), (226, 280), (206, 256), (184, 246), (156, 250)]); T2 = yolu([(276, 132), (292, 170), (286, 214), (236, 236), (190, 244), (156, 250)]); T3 = yolu([(262, 384), (238, 340), (214, 290), (190, 256), (156, 250)])
def uclu(a, t, c1=1, c2=0):
    [tup(a, Y[::5] + [Y[-1]], 3.5, C("#ffd24a")) for Y in (T1, T2, T3)]; top(a, 158, 249, 8, C("#ffd24a")); c1 and nabiz(a, T1, (t * 1.1) % 1.1, C("#ff5a3a"), 7); c2 and nabiz(a, T2[::-1], (t * 1.1) % 1.1, C("#ff5a3a"), 7)
@B
def s4(f, t, d, k):
    agizdaki(f.a, t); uclu(f.a, t); f.kam(t, d, (250, 300, 1.9), (200, 230, 1.35)); f.et("YÜZÜN BÜYÜK SİNİRİ", 180, 450, 200, 254, ac(t, k("yüzün"), k("damağı")), SARI); f.et("DAMAK", 280, 450, 252, 300, ac(t, k("damağı")), MAV); f.et("ALIN", 90, 450, 276, 134, ac(t, k("alnı") - .1), TUR)


def alin(a, t, g=1.): yumusak(a, np.clip(1 - np.hypot((XX - 262) / 46, (YY - 122) / 40), 0, 1) * g * (.65 + .3 * math.sin(t * 9)), C("#ff2a2a")); R = 18 + (t % .6) * 60; boyar(a, lambda e: e.arc([266 - R, 120 - R, 266 + R, 120 + R], -100, 40, fill=C("#ff6a5a"), width=4))
@B
def s5(f, t, d, k):
    g = k("Acıyı") - .1; agizdaki(f.a, t); koy(f.a, beyin_kesit(1)) if int(t * 5) % 2 and t < g else None; uclu(f.a, t, t < g, t > g); t > g and alin(f.a, t); f.kam(t, d, (190, 220, 1.35), (215, 200, 1.5), sars_=sars(t - g, 7)); t < g and yaz(f.h, 110, 100, "NEREDEN?", (255, 226, 110), 48, True); f.et("ACI BURADA", 100, 450, 266, 122, ac(t, k("alnında") - .3), PEM); f.et("SOĞUK BURADA", 210, 480 if False else 450, 250, 302, ac(t, g, k("alnında") - .3), MAV)


def zarf(a, x, y, der=0): s = np.zeros((60, 84, 4), np.uint8); im = Image.fromarray(s); d = ImageDraw.Draw(im); d.rectangle([2, 4, 81, 55], fill=(255, 250, 235), outline=INK, width=2); d.line([(3, 5), (42, 34), (80, 5)], fill=INK, width=2); d.ellipse([34, 26, 50, 42], fill=C("#d8203a"), outline=INK); s = don(np.asarray(im), der); koy(a, s, x - s.shape[1] / 2, y - s.shape[0] / 2)
@B
def s6(f, t, d, k):
    g = k("Yalnızca"); a = f.a; a[:] = kafa_kesit(0); koy(a, beyin_kesit(0)); f.kam(t, d, (180, 240, 1.05), (210, 200, 1.35))
    if t < g: f.et("BUZ YOK", 180, 430, 170, 180, ac(t, k("donmaz") - .3), YESL)
    else: u = ease((t - g) / 1.1); zarf(a, lerp(170, 276, u), lerp(190, 118, u) - 50 * math.sin(u * 3.14), -20 * math.sin(t * 6) * (u < 1)); boyar(a, lambda e: okk(e, 256, 296, 90, 50, C("#8ad0ff"))); u >= 1 and alin(a, t, .5); f.et("DOĞRU ADRES: DAMAK", 180, 440, 252, 302, ac(t, g + .4, k("yanlış")), MAV); f.et("YANLIŞ ADRES: ALIN", 180, 440, 272, 130, ac(t, k("yanlış")), PEM)


@B
def s7(f, t, d, k):
    q = pr(t, .3, k("geçer") + .2); yiyen(f.a, t, "sik" if q < .5 else "endise" if q < .9 else "rahat", 2, 20); yumusak(f.a, np.clip(1 - np.hypot((XX - 180) / 78, (YY - 100) / 40), 0, 1) * (.7 + .2 * math.sin(t * 10)) * (1 - q), C("#ff4a4a")); f.kam(t, d, (180, 180, 1.4), (180, 260, 1.05)); kutu(f.h, 20, 92, 104, 104); boyar(f.h, lambda e: (e.ellipse([32, 104, 112, 184], fill=(250, 250, 255), outline=INK, width=3), e.pieslice([38, 110, 106, 178], -90, -90 + 180 * q, fill=C("#ff7a5a")), e.line([72, 144, 72 + 28 * math.sin(3.14 * q), 144 - 28 * math.cos(3.14 * q)], fill=INK, width=4))); yaz(f.h, 72, 198, f"{int(30 * q)} SN", (255, 226, 110), 40, True)


@B
def s8(f, t, d, k):
    g = k("Küçük") - .1; n = int(max(0, t - g) / .9); u = (max(0, t - g) % .9) / .9; yiyen(f.a, t, "rahat" if u < .5 else "bak", 0 if t < g else min(3, 1 + n), -46 * math.sin(u * 3.14) * (t > g) + 10, 0); f.kam(t, d, (180, 260, 1.05), (180, 220, 1.3)); f.et("KÜÇÜK LOKMA", 180, 450, 226, 220, ac(t, g + .1, k("yavaş")), YESL); f.et("YAVAŞ YE", 180, 450, 226, 220, ac(t, k("yavaş")), YESL)


@B
def s9(f, t, d, k):
    a = f.a; a[:] = avlu(); g = k("hemen"); q = pr(t, k("ani"), g); adam(a, "endise" if t < k("ani") else "bagir" if t < g else "sik"); yumusak(a, np.clip(1 - np.hypot((XX - 180) / 96, (YY - 96) / 64), 0, 1) * q * (.75 + .2 * math.sin(t * 11)), C("#ff1a2a")); t > k("ani") and [simsek(a, (180 + s * 150, 30 + i * 60), (180 + s * 70, 84 + i * 20), t + i, C("#ff6a5a"), g=10) for s in (-1, 1) for i in range(2)]
    f.kam(t, d, (180, 270, 1.0), (180, 210, 1.3), sars_=sars(t - g, 7)); f.et("ANİ VE ÇOK ŞİDDETLİ", 180, 400, 180, 90, ac(t, k("ani"), g), PEM); f.uyari("112'Yİ ARA", t > g)


def sonraki(a): from bolum11 import cift; cift(a)
@B
def s10(f, t, d, k): siradaki(f, t, d, k, sonraki, "BIÇAK KESİĞİ")


SES = [(1, .8, "isir", 1.2), (1, 1.6, "buz", .8), (1, 1.65, "elektrik", .5), (1, "ağzı", "pit", 1), (2, "damağın", "buz", .7), (2, "Orada", "pit", 1), (3, "daraldığı", "kopus", .4), (3, "genişlediği", "fokur", 1), (4, "Sinyal", "elektrik", .6), (5, "karıştırır", "fokur", .6), (5, "Acıyı", "agir", .7), (6, "donmaz", "pit", 1), (6, "Yalnızca", "vus", .8), (6, "yanlış", "pit", 1), (7, "geçer", "pit", 1), (8, "Küçük", "isir", .7), (8, "yavaş", "isir", .7), (9, "ani", "elektrik", .8), (9, "hemen", "agir", .9)]
FON = [(1, 1, "kus", 1), (7, 10, "kus", 1), (2, 6, "ugultu", .9), (3, 3, "kalp", .7)]
if __name__ == "__main__": B.calis(SES, FON)
