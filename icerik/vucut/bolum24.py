from sahne import *
from bolum14 import diyafram
B = Bolum(24, bas={1: .5})
def hik(a, q, bg=None, yazi=1):
    """hıçkırık anı; q: hık'tan bu yana geçen süre"""
    v = math.exp(-q * 7) * (q >= 0); a[:] = mutfak() if bg is None else bg; adam(a, "saskin" if 0 <= q < .5 else "endise", dy=-20 * v); 0 <= q < .45 and yazi and yaz(a, 262, 170 - int(40 * q), "HIK!", (255, 226, 80), 56, True, k=3)
def ig(t, a=1.35): return t % a
@FC(1)
def gazoz(): s = sekil(spl([(26, 6), (42, 6), (43, 40), (58, 66), (58, 158), (10, 158), (10, 66), (25, 40)], 5), 22, ramp("#4aa86a"), w=70, h=166); ust(s, sekil([(11, 84), (57, 84), (57, 124), (11, 124)], 8, ramp("#f0e8d0"), w=70, h=166)); ust(s, sekil([(24, 0), (44, 0), (44, 12), (24, 12)], 4, ramp("#d83a3a"), w=70, h=166)); return s
def gogus(a, dol, y=446, sis=0): a[:] = (karanlik() * .8).astype(np.uint8); koy(a, akciger(int(round(dol)))); diyafram(a, y, sis)
MX, MY = 176, 452
def mide(a, s=1., dy=0): m = olcek(mide_s(), .82 * s); koy(a, m, 214 - m.shape[1] / 2, MY + dy + 66 - m.shape[0] / 2)


@B
def s1(f, t, d, k):
    g = k("Sonra") - .1; a = f.a
    if t < g: a[:] = mutfak(); w = abs(math.sin(t * 8)); q = k("gazoz") - .3; adam(a, "rahat" if t > q else "bak", "agiz", dy=4 * w); (koy(a, don(gazoz(), 58), 158, 176) if t > q else koy(a, sekil(spl([(196, 236), (246, 222), (262, 244), (206, 262)]), 10, ramp("#d8a050")))); damlalar(a, t * 2, 8, lambda i, u: (190 + (i - 4) * 14 * u, 250 + 120 * u * u), "#e8c070", 3) if t < q else None; f.kam(t, g, (185, 280, 1.05), (185, 240, 1.4)); f.et("HIZLI YEMEK", 90, 440, 220, 240, ac(t, .3, q), SARI); f.et("GAZOZ", 90, 440, 230, 250, ac(t, q), YESL)
    else: q = ig(t - g); hik(a, q); f.kam(t - g, d - g, (180, 260, 1.1), (180, 230, 1.45), sars_=sars(q, 6))


@B
def s2(f, t, d, k): w = math.sin(t * 2.2); gogus(f.a, 5 + 4 * w, 446 + 16 * w); boyar(f.a, lambda e: okk(e, 180, 500, 90 if math.cos(t * 2.2) > 0 else -90, 46)); f.kam(t, d, (180, 330, 1.0), (180, 390, 1.35)); f.et("DİYAFRAM", 180, 520 if False else 150, 180, 440 + 16 * w, ac(t, k("kubbe") - .2, k("Nefesi")), PEM); f.et("NEFES ALDIRIR", 180, 150, 180, 330, ac(t, k("Nefesi") - .1), MAV)
@B
def s3(f, t, d, k): q = ease((t - .3) / 1.6); gogus(f.a, 5, 446 - 20 * q, 18 * q); a = f.a; mide(a, .9 + .4 * q, -14 * q); damlalar(a, t * .5, 12, lambda i, u: (190 + (i * 17) % 60, 560 - 90 * u), "#ffffff", 4); boyar(a, lambda e: okk(e, 210, 440 - 6 * math.sin(t * 8), -90, 44)); Y = yolu([(120, 200), (110, 320), (120, 440)]); cizgi(a, Y, C("#ffd24a"), 4); t > k("sinirler") - .3 and (nabiz(a, Y, (t * 2) % 1.1, C("#ff5a3a"), 7), top(a, 120, 440, 12 + 3 * math.sin(t * 12), C("#ff3a2a"), .8)); f.kam(t, d, (190, 420, 1.35), (180, 400, 1.15)); f.et("ŞİŞEN MİDE", 240, 150, 230, 510, ac(t, .3, k("sinirler") - .3), TUR); f.et("SİNİR RAHATSIZ", 120, 150, 118, 430, ac(t, k("sinirler") - .2), SARI)


@B
def s4(f, t, d, k):
    z = k("Kas") - .1; a = f.a; q = eout((t - z) / .18) - .8 * ease((t - z - .8) / .6) if t > z else 0; gogus(a, 5 + 4 * q, 440 + 44 * q); Y = yolu([(180, 30), (110, 120), (96, 300), (120, 440)]); cizgi(a, Y, C("#ffd24a"), 4); t < z and nabiz(a, Y, t / z, C("#ff5a3a"), 11); [nabiz(a, yolu([(180, 10), (180, 150), (180, 260), (180 + s * 60, 320)]), ((t - z) * 2.4 + j * .3) % 1.05, C("#a8e2ff"), 8) for s in (-1, 1) for j in range(3) if z < t < z + 1]
    f.kam(t, d, (180, 320, 1.0), (180, 370, 1.3), sars_=sars(t - z, 13)); f.et("ZAMANSIZ EMİR", 230, 130, 98, 280, ac(t, .3, z), SARI); f.et("BİRDEN ÇEKİLDİ", 180, 140, 180, 470, ac(t, z + .1, k("hava") - .2), PEM); f.et("HAVA DALDI", 180, 140, 180, 220, ac(t, k("hava") - .1), MAV)


def sestel(a, ac_, t=0):
    """üstten ses telleri; ac_ 1 açık .. 0 kapalı"""
    a[:] = boya(.35 + .06 * np.sin(XX / 13 + np.sin(YY / 11)), ramp("#a83a4a")); h = np.hypot((XX - 180) / 1., (YY - 320) / 1.15); m = h < 140; a[m] = boya(.55 - (h - 60) / 300, ramp("#e0808a"))[m]; e = np.abs(h - 140) < 3; a[e] = INK; m = h < 98; a[m] = boya(.2 + (98 - h) / 500, ramp("#3a0c1c"))[m]; [yumusak(a, (np.abs(h - r) < 3) * .4, C("#c86a78")) for r in (40, 62, 82)]
    ic = h < 128; g = ac_ * 58 * np.clip((YY - 216) / 190, 0, 1) + 1.5; dx = np.abs(XX - 180); d1 = ic & (dx >= g); a[d1] = boya(.5 + .1 * np.sin(dx / 6 + YY / 40) - (YY - 320) / 700, ramp("#d8707c"))[d1]; tel = ic & (dx >= g) & (dx < g + 22); a[tel] = boya(.9 - (dx - g) / 60 + .04 * np.sin(YY / 5), ramp("#f8ece0"))[tel]
    for q in (g, g + 22): e = ic & (np.abs(dx - q) < 1.6); a[e] = C("#7a2a3a")
    e = np.abs(h - 128) < 2.5; a[e] = INK; ust(a, sekil(spl([(96, 214), (130, 176), (180, 164), (230, 176), (264, 214), (226, 210), (180, 202), (134, 210)]), 22, ramp("#f0a8a8")))
@B
def s5(f, t, d, k):
    z = k("kapanır") - .4; h = k("hık") - .1; a = f.a; sestel(a, 1 - eout((t - z) / .14), t)
    if t < z: [top(a, 180 + (i - 5) * 26 * (1 - u), lerp(80, 330, u), 9 * (1 - .4 * u), C("#c8ecff"), .85) for i in range(11) for u in [(t * 1.6 + i / 11) % 1]]
    else: [top(a, 180 + (i - 5) * (12 + 24 * abs(math.sin(t * 8 + i))), 250 - 70 * abs(math.sin(t * 6 + i)), 9, C("#c8ecff"), .85) for i in range(11)]
    f.kam(t, d, (180, 320, 1.0), (180, 320, 1.4), sars_=sars(t - z, 12) if t < h else sars(t - h, 12)); f.et("SES TELLERİ", 180, 480, 200, 370, ac(t, .3, z), SARI); f.et("KAPI KAPANDI", 180, 480, 180, 330, ac(t, z + .1, h), PEM); t > h and yaz(f.h, 180, 96, "HIK!", (255, 226, 80), 72, True, k=3)


@B
def s6(f, t, d, k):
    q = ig(t); hik(f.a, q); f.kam(t, d, (180, 230, 1.0), (180, 190, 1.25), sars_=sars(q, 5)); kutu(f.h, 24, 88, 312, 74); boyar(f.h, lambda e: e.line([(34 + x, 134 - (30 * math.exp(-((((x / 292 * 5.4 + t - 5.4) % 1.35) - .06) / .04) ** 2) if x / 292 * 5.4 + t - 5.4 > -9 else 0)) for x in range(0, 292, 2)], fill=(255, 226, 90), width=3)); f.et("DURDURAMAZSIN", 180, 450, 180, 330, ac(t, k("durduramazsın") - .4), PEM)


@B
def s7(f, t, d, k):
    from bolum08 import su_bardak
    def yz(a, x, y): b = bos(); tutan_(b); s = olcek(b[60:290, 90:270], .44); koy(a, s, x - s.shape[1] / 2, y - s.shape[0] / 2)
    def tutan_(b): koy4(b, kafa("endise"), 0, 0)
    kartlar(f, t, [(k("Nefes") - .1, "NEFES TUT", yz, 0), (k("soğuk") - .1, "SOĞUK SU", lambda a, x, y: su_bardak(a, x, y, .8), 0)], mutfak()); g = k("güçlü") - .3; f.kam(t, d, (180, 320, 1.0), (180, 300, 1.08)); t > g and (kutu(f.h, 40, 390, 280, 74), yaz(f.h, 180, 396, "GÜÇLÜ KANIT YOK", (255, 226, 110), 40, True, kon=None), yaz(f.h, 180, 432, "zararı da görülmedi" if False else "kesin çare değil", (255, 255, 255), 28, True, kon=None))


@B
def s8(f, t, d, k): g = k("Yavaş") - .1; a = f.a; q = ig(t, 1.3 + t * .5); (hik(a, q) if t < g - .8 else (a.__setitem__(slice(None), mutfak()), adam(a, "rahat", "agiz" if t > g else "asagi", dy=2 * math.sin(t * 3)))); t > g and koy(a, sekil(spl([(200, 238), (238, 226), (250, 246), (208, 260)]), 10, ramp("#d8a050"))); f.kam(t, d, (180, 270, 1.05), (180, 250, 1.3)); f.saat("%d DK" % (1 + 3 * t), t) if t < g else None; f.et("KENDİ GEÇER", 180, 440, 180, 320, ac(t, k("kendiliğinden") - .2, g), YESL); f.et("YAVAŞ YE", 180, 440, 220, 250, ac(t, g + .1), YESL)
@B
def s9(f, t, d, k): from bolum05 import oda; g = k("doktora"); q = ig(t, 1.1); hik(f.a, q, oda()); yumusak(f.a, np.full((H, W), .18), C("#101840")); f.kam(t, d, (180, 280, 1.05), (180, 230, 1.35), sars_=sars(t - g, 5)); f.saat("%d. GÜN" % (1 + min(2, int(t * 1.2))), t); f.et("2 GÜNDEN UZUN", 180, 440, 180, 320, ac(t, k("iki") - .1, g), PEM); f.uyari("DOKTORA GÖRÜN", t > g)


def sonraki(a): from bolum25 import kriz; kriz(a, 0)
@B
def s10(f, t, d, k): siradaki(f, t, d, k, sonraki, "KALP KRİZİ")


SES = [(1, .2, "isir", .8), (1, "gazoz", "gazoz", .9), (1, "Sonra", "hik", 1), (2, "kubbe", "pit", 1), (3, .4, "fokur", 1), (3, "sinirler", "elektrik", .5), (4, "Kas", "kopus", .5), (4, "hava", "nefes", 1), (5, "kapanır", "kapi", .8, -.4), (5, "hık", "hik", 1), (6, .02, "hik", 1), (6, 1.37, "hik", .9), (6, 2.72, "hik", .8), (7, "Nefes", "pit", 1), (7, "soğuk", "sicra", .5), (8, "Yavaş", "pit", 1), (9, 1.1, "hik", .6), (9, "doktora", "agir", .7)]
FON = [(1, 1, "mutfak", 1), (6, 8, "mutfak", 1), (2, 5, "ugultu", .9), (9, 9, "gece", .8), (10, 10, "kus", 1)]
if __name__ == "__main__": B.calis(SES, FON)
