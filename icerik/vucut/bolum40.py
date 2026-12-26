from sahne import *
from bolum05 import oda
B = Bolum(40)
def adz(a, x, y, r=8): ust(a, sekil([(x - r, y - r * .6), (x, y - r * 1.2), (x + r, y - r * .6), (x + r, y + r * .7), (x, y + r * 1.2), (x - r, y + r * .7)], 7, ramp("#a86af0")))
def kaf(a, x, y, r=9): ust(a, sekil([(x - r, y - r * .6), (x, y - r * 1.2), (x + r, y - r * .6), (x + r, y + r * .7), (x, y + r * 1.2), (x - r, y + r * .7)], 7, ramp("#8a4a1e"))); boyar(a, lambda e: e.line([x - 4, y - 4, x + 4, y + 4], fill=C("#f0d0a0"), width=3))
def goz_alti(a, q=1., dy=0): [yumusak(a, np.clip(1.2 - np.hypot((XX - x) / 20, (YY - 212 - dy) / 9), 0, 1) * .55 * q, C("#5a3a7a")) for x in (152, 208)]
def uykusuz(a, t, ifade="uykulu"): a[:] = (oda() * .5).astype(np.uint8); dy = 5 * math.sin(t * 1.6); adam(a, ifade, dy=dy); goz_alti(a, 1, dy); b = np.clip(a.astype(int) * [.8, .85, 1.1], 0, 255); a[:] = b.astype(np.uint8)
def beyin_dolu(a, t, n, soluk=0.): a[:] = kafa_kesit(0); koy(a, beyin_kesit(0)); r = np.random.default_rng(8); [adz(a, 170 + 92 * math.sqrt(u) * math.cos(v * 6.283), 190 + 62 * math.sqrt(u) * math.sin(v * 6.283) + 3 * math.sin(t * 3 + i), 7) for i, (u, v) in enumerate(r.uniform(0, 1, (40, 2))[:n])]; soluk and karart(a, np.clip(1.4 - np.hypot((XX - 170) / 110, (YY - 190) / 80), 0, 1), soluk, "#2a2a4a")
KP = (66, 142, 218, 294)
def alici(a, t, dolu=(0, 0, 0, 0), kah=(0, 0, 0, 0), hiz=1.):
    """sinir ucu yüzeyi: dört alıcı yuva; dolu: adenozin, kah: kahve"""
    a[:] = boya(.42 + .05 * np.sin(XX / 19 + np.sin(YY / 15)), ramp("#2a3a6a")); q = YY > 390 + 5 * np.sin(XX / 25); a[q] = boya(.58 + .05 * np.sin(XX / 8) * np.sin(YY / 7) - (YY - 390) / 800, ramp("#e8a85a"))[q]; a[np.abs(YY - 390 - 5 * np.sin(XX / 25)) < 2] = INK
    for i, x in enumerate(KP): ust(a, sekil([(x - 24, 344), (x - 12, 344), (x - 12, 374), (x + 12, 374), (x + 12, 344), (x + 24, 344), (x + 24, 424), (x - 24, 424)], 9, ramp("#4ab0a0" if not dolu[i] else "#7a5ad8"))); dolu[i] and adz(a, x, 362, 11); kah[i] and kaf(a, x, 360, 12)
    Y = yolu([(-10, 520), (120, 500), (240, 530), (370, 510)]); cizgi(a, Y, C("#ffd24a"), 6); [nabiz(a, Y, (t * hiz + j / 4) % 1.05, C("#6affff"), 9) for j in range(4) if hiz > .1]
def fincan(a, x, y, z=1.): ust(a, sekil(spl([(x + 26 * z, y - 14 * z), (x + 50 * z, y - 12 * z), (x + 46 * z, y + 14 * z), (x + 22 * z, y + 14 * z)], 6), 8, ramp("#f0f0f8"))); ust(a, sekil(spl([(x - 34 * z, y - 26 * z), (x + 34 * z, y - 26 * z), (x + 26 * z, y + 26 * z), (x - 26 * z, y + 26 * z)], 5), 22, ramp("#f8f8ff"))); ust(a, sekil([(x - 58 * z, y + 24 * z), (x + 58 * z, y + 24 * z), (x + 40 * z, y + 36 * z), (x - 40 * z, y + 36 * z)], 8, ramp("#e0e4f0"))); m = np.hypot((XX - x) / (32 * z), (YY - y + 26 * z) / (8 * z)); a[m < 1.12] = INK; a[m < 1] = C("#4a2410"); a[(m < .8) & (m > .6)] = C("#8a5a30"); boyar(a, lambda e: [e.arc([x - 22 * z + i * 16 * z, y - 8 * z, x - 10 * z + i * 16 * z, y + 6 * z], 0, 360, fill=C("#d83a4a"), width=3) for i in range(3)])


@B
def s1(f, t, d, k):
    g = k("Beyninde") - .1; a = f.a
    if t < g: uykusuz(a, t); f.kam(t, g, (180, 290, 1.0), (180, 210, 1.6)); f.saat("04.00", t); f.et("HÂLÂ UYANIK", 180, 440, 208, 200, ac(t, k("hâlâ") - .1), SARI)
    else: beyin_dolu(a, t, int(26 * pr(t, g, d - .3))); f.kam(t - g, d - g, (180, 280, 1.1), (170, 200, 1.7), .3); f.et("NE BİRİKİYOR?", 180, 470, 176, 200, ac(t, g + .3), C("#d8b0ff"))
@B
def s2(f, t, d, k): g = k("Geriye") - .1; a = f.a; alici(a, t, hiz=1.6); q = pr(t, g, d - .3); t < g and [yildiz(a, x, 500 + 10 * math.sin(x), 18 + 4 * math.sin(t * 12 + x), n=7, w=3) for x in (80, 190, 300)]; [adz(a, 30 + (i * 67) % 310 + 5 * math.sin(t * 2 + i), lerp(480, 130 + (i * 43) % 180, ease(min(1, (t - g - i * .1) / 1.2))), 10) for i in range(int(18 * q) + 1) if t > g + i * .1]; f.kam(t, d, (180, 460, 1.4) if t < g else (180, 330, 1.2), (180, 330, 1.05)); f.et("ENERJİ HARCANIR", 180, 130, 190, 500, ac(t, .4, g), SARI); f.et("ADENOZİN", 180, 470, 180, 250, ac(t, k("adenozin") - .1), C("#d8b0ff"))
@B
def s3(f, t, d, k):
    g = k("Uyku") - .1; a = f.a; n = min(4, int(pr(t, .3, g - .2) * 4.6)); alici(a, t, tuple(i < n for i in range(4)), hiz=1.6 - .34 * n); [adz(a, KP[i], lerp(150, 362, min(1, max(0, ((t - .3) / (g - .5) * 4.6 - i)))) , 11) for i in range(n, 4)]; [adz(a, 30 + (i * 67) % 310 + 5 * math.sin(t * 2 + i), 110 + (i * 43) % 150, 9) for i in range(8)]
    f.kam(t, d, (180, 340, 1.05), (180, 370, 1.35)); t > k("yavaşla") - .1 and t < g and (boyar(f.h, lambda e: e.rounded_rectangle([90, 88, 270, 144], 12, fill=(255, 255, 255), outline=INK, width=4)), yaz(f.h, 180, 98, "\"YAVAŞLA\"", C("#5a2ab0"), 38, True, kon=None)); t > g and cubuk(f.h, 60, 92, 240, .3 + .65 * pr(t, g, d - .2), "UYKU BASKISI", "#b88aff"); t > g and yuzkart(f.h, "uykulu", y=160)
@B
def s4(f, t, d, k):
    g = k("Yalnızca") - .1; h = k("Adenozin") - .1; a = f.a
    if t < g: a[:] = mutfak(); fincan(a, 180, 380, 1.9); [yumusak(a, np.clip(1 - np.hypot((XX - 160 - i * 22 - 8 * math.sin(t * 3 + i)) / 14, (YY - 300 + (t * 50 + i * 30) % 90) / 26), 0, 1) * .5, (255, 255, 255)) for i in range(3)]; f.kam(t, g, (180, 350, 1.0), (180, 360, 1.35)); f.et("TÜRK KAHVESİ", 180, 130, 180, 330, ac(t, .2), C("#ffcf9a"))
    else: q = ease((t - g) / .7); alici(a, t, kah=(q > .9,) * 4, hiz=1.6); q <= .9 and [kaf(a, x, lerp(120, 360, q), 12) for x in KP]; n = 6 + int(16 * pr(t, h, d - .2)); [adz(a, 20 + (i * 67) % 330 + 5 * math.sin(t * 2 + i), 90 + (i * 43) % 230 + 5 * abs(math.sin(t * 4 + i)), 9) for i in range(n)]; f.kam(t - g, d - g, (180, 350, 1.15), (180, 310, 1.05), .3); f.et("KAHVE KAPIYI TUTAR", 180, 480, 180, 370, ac(t, g + .6, h), C("#ffcf9a")); f.et("ARKADA BİRİKİYOR", 180, 480, 180, 230, ac(t, h + .2), C("#d8b0ff"))
@B
def s5(f, t, d, k): g = k("yorgunluk") - .2; a = f.a; q = ease(t / g); alici(a, t, (t > g,) * 4, hiz=1.6 if t < g else .15); [kaf(a, x + 60 * q, lerp(360, 60, q), 12) for x in KP if q < .97]; [adz(a, 20 + (i * 67) % 330, lerp(90 + (i * 43) % 230, 338 - (i % 3) * 16, ease((t - g) / .5)), 9) for i in range(22)]; t > g and karart(a, np.ones((H, W)), .3 * pr(t, g, g + .6), "#0a0820"); f.kam(t, d, (180, 330, 1.05), (180, 350, 1.4), sars_=sars(t - g - .3, 14)); f.et("KAHVE GİDİYOR", 180, 130, 200, 300, ac(t, .2, g), C("#ffcf9a")); t > g and yaz(f.h, 180, 90, "ÇÖKTÜ!", (255, 120, 110), 62, True, k=3); t > g + .3 and yuzkart(f.h, "uykulu", y=160)
@B
def s6(f, t, d, k): g = k("alkol") - .3; a = f.a; a[:] = gece(); w = math.sin(t * 2.2); s = don(olcek(tam_boy("uykulu", .7 * math.sin(t * 4)), .95), 9 * w * (.4 + .6 * pr(t, g - .5, g))); b = np.zeros_like(a); al = .45 * pr(t, g, g + .5); al and koy(a, s, 180 - s.shape[1] / 2 + 26 * w + 16, 108, al); koy(a, s, 180 - s.shape[1] / 2 + 26 * w, 108); f.kam(t, d, (180, 340, 1.0), (180, 310, 1.2), sars_=(6 * math.sin(t * 2), 0)); f.saat("%d SAAT UYANIK" % max(1, int(17 * pr(t, .1, k("saat") + .5))), t); f.et("SARHOŞ GİBİ YAVAŞ", 180, 480, 180, 420, ac(t, g + .2), PEM)
@B
def s7(f, t, d, k):
    g = k("Gözün") - .1; a = f.a
    if t < g: z = k("kapanır") - .2; beyin_dolu(a, t, 30, .85 * ease((t - z) / .3) if t > z else 0); f.kam(t, g, (180, 260, 1.15), (170, 200, 1.7)); f.et("KAPANDI", 180, 470, 170, 190, ac(t, z + .2), PEM)
    else: goz_buyuk(a, .28, 32, .8); boyar(a, lambda e: None); karart(a, np.ones((H, W)), .35 + .25 * math.sin((t - g) * 5), "#0a0820"); f.kam(t - g, d - g, (180, 320, 1.0), (180, 320, 1.4), .3); f.et("GÖZ AÇIK, BEYİN UYUYOR", 180, 480, 180, 330, ac(t, g + .3), C("#d8b0ff"))
@FC(1)
def kir_gece(): a = boya(.55 - YY / 1500, ramp("#24407a")).copy(); r = np.random.default_rng(3); boyar(a, lambda e: ([e.rectangle([x, y, x + 1, y + 1], fill=(255, 255, 230)) for x, y in zip(r.uniform(0, 360, 70), r.uniform(0, 260, 70))], e.ellipse([280, 60, 320, 100], fill=C("#fff2b0")), e.polygon([(-5, 330), (60, 262), (130, 300), (220, 244), (300, 296), (365, 268), (365, 430), (-5, 430)], fill=C("#1c2c4a"), outline=INK))); return a
def yol(a, t, kay=0.):
    a[:] = kir_gece(); q = YY > 330; a[q] = boya(.3 + .04 * np.sin(XX / 3) * np.sin(YY / 5), ramp("#2a4a3a"))[q]; u = np.clip((YY - 330) / 310, 0, 1); cx = 180 + kay * 150 * (1 - u * .3) * u; m = q & (np.abs(XX - cx) < 14 + 230 * u); a[m] = boya(.34 + .1 * u, ramp("#5a5e70"))[m]; e = q & (np.abs(np.abs(XX - cx) - 14 - 210 * u) < 2 + 6 * u); a[e] = (230, 230, 220); s = q & (np.abs(XX - cx) < 1 + 9 * u) & (((1 / (u + .08)) * 2.2 + t * 5) % 2 < 1); a[s] = (240, 235, 200); yumusak(a, np.clip(1.1 - np.hypot((XX - 180) / (30 + 190 * u), (YY - 520) / 190), 0, 1) * q * .35, C("#fff0b0"))
def direksiyon(a, an): ust(a, sekil([(-20, 560), (380, 560), (380, 660), (-20, 660)], 20, ramp("#2a2a34"))); m = np.hypot(XX - 180, YY - 640); r = (np.abs(m - 128) < 13); e = np.abs(m - 128) < 16; a[e] = INK; a[r] = boya(.6 - np.abs(m - 126) / 30, ramp("#4a4a58"))[r]; [koy(a, yumruk_el(180 + 128 * math.sin(w + an), 640 - 128 * math.cos(w + an), 27), 0, 0) for w in (-.75, .75)]
@B
def s8(f, t, d, k):
    g = k("Uykun") - .1; a = f.a
    if t < g: kap = max(0, math.sin(t * 1.7 - .6)) ** 2; yol(a, t, .9 * math.sin(t * .9)); direksiyon(a, .25 * math.sin(t * .9)); f.kam(t, g, (180, 340, 1.0), (180, 400, 1.2)); m = np.abs(YY - 320) > 330 * (1 - .8 * kap); karart(a, m, .93, "#080610"); f.uyari("UYKULU SÜRME!", t > k("ölüm") - .3)
    else: from bolum14 import araba; q = ease((t - g) / (d - g - .4)); a[:] = kir_gece(); a[420:] = boya(.32 + .04 * np.sin(XX / 5) * np.sin(YY / 4), ramp("#5a5e6a"))[420:]; boyar(a, lambda e: e.line([0, 520, 360, 520], fill=(235, 235, 220), width=5)); araba(a, lerp(20, 200, q), lerp(470, 560, q)); int(t * 4) % 2 and [top(a, lerp(20, 200, q) + s * 60, lerp(470, 560, q) - 16, 7, C("#ffb020")) for s in (-1, 1)]; f.kam(t - g, d - g, (180, 400, 1.05), (190, 440, 1.35), .3); f.et("SAĞA ÇEK", 180, 130, lerp(20, 200, q), 520, ac(t, g + .3), YESL)
@B
def s9(f, t, d, k):
    g = k("uykuda") - .2; h = k("doktora") - .1; a = f.a
    if t < g: uykusuz(a, t); n = 1 + int(20 * pr(t, .2, g - .1)); f.kam(t, g, (180, 280, 1.0), (180, 240, 1.2)); kutu(f.h, 96, 84, 168, 60); yaz(f.h, 180, 90, "%d. GECE" % n, (216, 176, 255), 44, True, kon=None)
    else: from bolum27 import yatakta; dur = t > g + .5; yatakta(a, 0 if dur else t, "baygin"); f.kam(t - g, d - g, (180, 280, 1.0), (180, 250, 1.3), .3, sars_=sars(t - h, 6)); f.et("NEFES DURUYOR", 180, 440, 180, 250, ac(t, g + .5, h), PEM)
    f.uyari("DOKTORA GÖRÜN", t > h)
@B
def s10(f, t, d, k):
    g = k("sabah") - .1; h = k("Sen") - .1; a = f.a
    if t < g: beyin_dolu(a, t, int(30 * (1 - pr(t, .3, g - .2)))); yumusak(a, np.clip(1 - np.abs((XX - 170) + (YY - 190) * .4 - 240 * ((t * .8) % 1) + 120) / 24, 0, 1) * (np.hypot((XX - 170) / 100, (YY - 190) / 70) < 1) * .5, (255, 255, 255)); f.kam(t, g, (175, 230, 1.3), (175, 210, 1.6)); f.et("TEMİZLENİYOR", 180, 470, 170, 190, ac(t, .3), YESL)
    elif t < h: a[:] = avlu(); adam(a, "rahat", dy=5 * math.sin(t * 5)); [yildiz(a, x, y, 14 + 4 * math.sin(t * 8 + x), n=7, w=3) for x, y in ((80, 130), (290, 110), (300, 270))]; f.kam(t - g, h - g, (180, 280, 1.05), (180, 250, 1.3), .3); f.et("TAZE BEYİN", 180, 440, 180, 130, ac(t, g + .2), YESL)
    else:
        a[:] = avlu(); adam(a, "bak" if t < k("Yorumlara") else "rahat", "agiz", dy=3 * math.sin(t * 6)); u = eout((t - h) / .4); S = [("KALP", lambda x, y: koy(a, olcek(kalp(int(t * 6) % 4), .3), x - 30, y - 34)), ("BEYİN", lambda x, y: koy(a, olcek(beyin_kesit(0)[90:290, 60:290], .3), x - 34, y - 30)), ("CİĞER", lambda x, y: koy(a, olcek(akciger(5)[170:440, 60:300], .24), x - 29, y - 33)), ("KEMİK", lambda x, y: ust(a, uzuv([(x - 24, y + 14), (x + 24, y - 14)], [9, 9], KEMIK)))]
        for i, (_, c) in enumerate(S): w = -2.75 + i * .8 + .06 * math.sin(t * 3); x, y = 180 + 138 * u * math.cos(w), 190 + 118 * u * math.sin(w); top(a, x, y, 37, C("#26204a")); c(x, y)
        f.kam(t - h, d - h, (180, 290, 1.0), (180, 270, 1.12), .3); t > k("Yorumlara") - .1 and f.uyari("YORUMLARA YAZ!", 1, "#1c50b8")


SES = [(1, "hâlâ", "pit", .8), (1, "Beyninde", "agir", .7), (2, .4, "elektrik", .7), (2, "adenozin", "pit", .9), (3, .5, "kilit", .8), (3, "yavaşla", "agir", .6), (4, .3, "kopus", .0), (4, "Yalnızca", "kilit", .9), (4, "Adenozin", "fokur", .8), (5, "yorgunluk", "dusme", .9), (6, "alkol", "agir", .7), (7, "kapanır", "agir", .9), (8, "ölüm", "agir", 1), (8, "Uykun", "pit", 1), (9, .3, "pit", .6), (9, "uykuda", "horlama", .8), (10, .4, "su_akis", .5), (10, "Sen", "pit", 1), (10, "Yorumlara", "pit", 1)]
FON = [(1, 1, "gece", 1), (2, 3, "ugultu", .9), (4, 4, "mutfak", .9), (5, 5, "ugultu", .9), (6, 6, "gece", 1), (7, 7, "ugultu", .9), (8, 9, "gece", 1), (10, 10, "kus", 1)]
if __name__ == "__main__": B.calis(SES, FON)
