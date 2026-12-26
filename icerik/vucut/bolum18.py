from sahne import *
B = Bolum(18, bas={1: 1.1})
def eklem(a, ac_=0., bosluk=0., t=0, gaz=1, bg=None, mr=0):
    """parmak eklemi boyuna kesit; ac_: ayrılma 0..1, bosluk: gaz boşluğu 0..1"""
    a[:] = boya(.42 + .07 * np.sin(XX / 15 + np.sin(YY / 11)), ramp("#8a3a50")) if bg is None else bg; g = 13 + 20 * ac_
    ust(a, sekil([(-20, 170), (380, 170), (380, 470), (-20, 470)], 40, TEN)); ust(a, sekil([(-20, 206), (380, 206), (380, 434), (-20, 434)], 30, ramp("#d86a78"))); ust(a, sekil(spl([(110, 232), (180, 216 - 4 * ac_), (250, 232), (268, 320), (250, 408), (180, 424 + 4 * ac_), (110, 408), (92, 320)]), 24, ramp("#e8b8b0"))); ust(a, sekil(spl([(126, 248), (180, 236), (234, 248), (246, 320), (234, 392), (180, 404), (126, 392), (114, 320)]), 24, ramp("#5ab0e0")))
    for s in (-1, 1): X = lambda v: 180 + s * (v + g); P = [(X(0), 320), (X(8), 274), (X(34), 254), (X(80), 276), (X(220), 280), (X(220), 360), (X(80), 364), (X(34), 386), (X(8), 366)]; ust(a, sekil(spl(P), 34, KEMIK)); tup(a, spl([(X(30), 258), (X(6), 280), (X(2), 320), (X(6), 360), (X(30), 382)], 4, False), 5, C("#a8dcec"))
    if gaz: [top(a, 180 + math.sin(i * 2.1 + t * 1.3) * g * .7, 262 + (i * 37 + t * 9) % 116, 2 + 1.2 * (i % 2), C("#e8faff")) for i in range(int(16 * (1 - .8 * bosluk)))]
    if bosluk > .02: b = sekil(spl([(180, 320 - 46 * bosluk), (180 + 15 * bosluk + 2, 320), (180, 320 + 46 * bosluk), (180 - 15 * bosluk - 2, 320)]), 12, ramp("#f4fbff")); koy(a, b, 0, 0, .92)
    if mr: q = a.astype(float).mean(2); q = np.clip((q - 60) * 1.25, 0, 255); bb = np.hypot((XX - 180) / 20, (YY - 320) / 54) < bosluk; q[bb] = 8; a[:] = np.stack([q * .8, q * .95, q], 2).astype(np.uint8); a[::4] = (a[::4] * .7).astype(np.uint8)
def cek(a, t, g=0): boyar(a, lambda e: [okk(e, 180 + s * (120 + 6 * math.sin(t * 9)), 500, 0 if s > 0 else 180, 50) for s in (-1, 1)])


@B
def s1(f, t, d, k):
    g = .9; z = k("Kemikler") - .1; a = f.a; a[:] = avlu(); q = ease(t / g); s = el_avuc(round(.25 + .75 * q * (t < g + .3), 1)); koy(a, s); 0 <= t - g < .35 and yildiz(a, 176, 250, 40 + (t - g) * 160); f.kam(t, d, (180, 340, 1.0), (180, 290, 1.4), sars_=sars(t - g, 9)); 0 < t - g < 1 and yaz(f.h, 180, 100, "ÇIT!", (255, 226, 80), 64, True, k=3); t > z and yuzkart(f.h, "bak" if t < k("Hayır") else "saskin")
    if t > z: f.et("KEMİK SÜRTMESİ", 230, 480, 180, 270, ac(t, z, 99), PEM); t > k("Hayır") - .1 and carpi(f.h if False else a, 180, 280, 60)


@B
def s2(f, t, d, k): eklem(f.a, .3 + .1 * math.sin(t * 2), 0, t); f.kam(t, d, (180, 320, 1.0), (180, 320, 1.7)); f.et("KAYGAN SIVI", 180, 130, 180, 256, ac(t, k("kaygan") - .2, k("gaz")), MAV); f.et("ÇÖZÜLMÜŞ GAZ", 180, 130, 186, 300, ac(t, k("gaz") - .1), C("#e8faff"))
@B
def s3(f, t, d, k): z = k("anda") - .1; q = .3 * ease(t / z) if t < z else .3 + .7 * eout((t - z) / .12); eklem(f.a, q, eout((t - z) / .2) if t > z else 0, t); cek(f.a, t); f.kam(t, d, (180, 360, 1.05), (180, 330, 1.4), sars_=(1.6 * math.sin(t * 50), 0) if t < z else sars(t - z, 12)); 0 < t - z < .35 and yildiz(f.a, 180, 320, 60 + (t - z) * 160); f.et("KEMİKLER DİRENİR", 180, 130, 160, 320, ac(t, .4, z), SARI); t > z and yaz(f.h, 180, 96, "ÇIT!", (255, 226, 80), 64, True, k=3)
@B
def s4(f, t, d, k): z = k("gaz") - .3; q = ease((t - z) / .8); eklem(f.a, .3 + .7 * ease(t / z), q, t); f.kam(t, d, (180, 320, 1.3), (180, 320, 2.0)); t < z + .3 and cubuk(f.h, 60, 92, 240, 1 - .85 * ease(t / z), "BASINÇ", "#6ad0ff"); f.et("GAZ BOŞLUĞU", 180, 110, 180, 306, ac(t, z + .3), C("#e8faff"))


@B
def s5(f, t, d, k):
    z = k("açıldığı") - .1; eklem(f.a, .3 + .7 * eout((t - z) / .15) if t > z else .3 * ease(t / z), eout((t - z) / .2) if t > z else 0, t, mr=1); f.kam(t, d, (180, 320, 1.0), (180, 320, 1.35)); kutu(f.h, 24, 88, 312, 74); n = lambda x: (30 if abs(x - (z * 60)) < 5 else 3) * math.sin(x * 2.2) * (x < t * 60); boyar(f.h, lambda e: (e.line([(34 + x, 126 + n(x * d * 60 / 292) * .9) for x in range(292)], fill=(255, 226, 90), width=2), e.line([34 + 292 * t / d, 96, 34 + 292 * t / d, 156], fill=(255, 120, 120), width=2))); yaz(f.h, 36, 166, "SES KAYDI", (255, 255, 255), 24)
    f.et("BOŞLUK AÇILDI, SES DUYULDU", 180, 470, 180, 330, ac(t, z + .2), SARI); 0 < t - z < .3 and yildiz(f.a, 180, 320, 60)


@B
def s6(f, t, d, k):
    g = k("Yaklaşık") - .2; q = pr(t, g, d - .3); eklem(f.a, .5, 1 - q if t > g else 1, t); f.kam(t, d, (180, 320, 1.5), (180, 320, 1.15)); f.saat("%d DK" % (20 * q), t); f.et("HEMEN ÇITLAMAZ", 180, 460, 180, 330, ac(t, .5, g), PEM); f.et("GAZ YENİDEN ÇÖZÜLÜR", 180, 460, 184, 320, ac(t, g + .4), MAV)


@B
def s7(f, t, d, k):
    g = k("Araştırmalar") - .1; a = f.a; a[:] = avlu(); adam(a, "bak" if t < g else "rahat"); boyar(a, lambda e: (e.rounded_rectangle([20, 380, 340, 470], 14, fill=(255, 255, 255), outline=INK, width=4), e.polygon([(300, 466), (326, 466), (340, 500)], fill=(255, 255, 255)))) if t < g else None; t < g and yaz(f.a, 180, 392, "\"Çıtlatma,", INK, 40, True, kon=None); t < g and yaz(f.a, 180, 426, "kireçlenir!\"", INK, 40, True, kon=None)
    if t > g: q = eout((t - g) / .4); s = olcek(rontgen_el(), .9); koy(a, s, 180 - s.shape[1] / 2, lerp(660, 300, q)); f.et("BÖYLE BİR BAĞ GÖRÜLMEDİ", 180, 130, 180, 400, ac(t, k("göstermedi") - .8), YESL)
    f.kam(t, d, (180, 330, 1.0), (180, 350, 1.12))
@FC(1)
def rontgen_el():
    s = el_avuc(0.).copy(); m = s[..., 3] > 0; g = s[..., :3].mean(2); s[..., :3] = np.stack([g * .15, g * .32, g * .5], 2).astype(np.uint8); s[..., 3] = m * 255
    for x0, y0, x1, y1 in ((96, 340, 86, 214), (150, 330, 150, 170), (196, 330, 200, 176), (240, 344, 252, 206)):
        for i in range(4): u, v = i / 4, (i + .82) / 4; ust(s, uzuv([(lerp(x0, x1, u) + 6, lerp(y0 + 90, y1, u)), (lerp(x0, x1, v) + 6, lerp(y0 + 90, y1, v))], [8, 6.5], ramp("#d8ecf8")))
    q = np.zeros((420, 300, 4), np.uint8); q[..., 3] = 255; q[..., :3] = C("#0a1a2c"); c = olcek(s, .66); koy(q, c, 32, 6) if False else None; h, w = c.shape[:2]; y0 = 0; r = q[y0:y0 + min(h, 420), 30:30 + w]; c = c[:r.shape[0], :r.shape[1]]; m = c[..., 3] > 0; r[m] = c[m]; q[:5] = q[-5:] = q[:, :5] = q[:, -5:] = 255; return q


@B
def s8(f, t, d, k): z = k("Bağları") - .1; q = ease(t / z); eklem(f.a, .6 + .4 * q, .4, t); a = f.a; [cizgi(a, yolu([(100, y), (180, y + (-10 if y < 300 else 10) + 3 * math.sin(t * 30)), (260, y)]), C("#ff6a7a") if t > z else C("#f0d8c8"), 9) for y in (228, 412)]; t > z and [yildiz(a, 180, y, 24 + 6 * math.sin(t * 12), n=9, w=3) for y in (222, 418)]; cek(a, t); f.kam(t, d, (180, 330, 1.05), (180, 320, 1.35), sars_=(2 * math.sin(t * 46) * q, 0)); f.et("ZORLAMA", 180, 130, 180, 320, ac(t, .3, z), PEM); f.et("BAĞ İNCİNİR", 180, 130, 180, 226, ac(t, z + .1), PEM)
@B
def s9(f, t, d, k): g = k("doktora"); a = f.a; a[:] = avlu(); koy(a, el_avuc(round(.2 + .1 * math.sin(t * 4), 1))); q = ease(t / 1.6); yumusak(a, np.clip(1.2 - np.hypot((XX - 174) / 34, (YY - 262) / 34), 0, 1) * (.5 * q + .15 * math.sin(t * 8)), C("#ff1a2a")); yuzkart(f.h, "sik"); f.kam(t, d, (180, 330, 1.0), (176, 280, 1.4), sars_=sars(t - g, 5)); f.et("AĞRI", 280, 150, 180, 262, ac(t, .3, k("şişiyorsa") - .3), PEM); f.et("ŞİŞLİK", 280, 150, 180, 262, ac(t, k("şişiyorsa") - .3, g), TUR); f.uyari("DOKTORA GÖRÜN", t > g)


def sonraki(a): from bolum19 import donuk; donuk(a, 1., 0)
@B
def s10(f, t, d, k): siradaki(f, t, d, k, sonraki, "DONAN PARMAK")


SES = [(1, .9, "kemik", 1), (1, "Hayır", "pit", 1), (2, "kaygan", "fokur", .7), (2, "gaz", "pit", 1), (3, "anda", "kemik", 1.1, -.1), (4, "gaz", "fokur", .8), (5, "açıldığı", "kemik", 1, -.1), (6, "Yaklaşık", "fokur", .6), (7, "Araştırmalar", "kagit", .8), (8, "Bağları", "kopus", .7), (9, "doktora", "agir", .8)]
FON = [(1, 1, "kus", 1), (2, 6, "ugultu", .9), (7, 7, "kus", 1), (8, 8, "ugultu", .9), (9, 9, "kus", .8), (10, 10, "ruzgar", 1)]
if __name__ == "__main__": B.calis(SES, FON)
