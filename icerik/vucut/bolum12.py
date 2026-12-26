from sahne import *
from bolum11 import iki_yol
B = Bolum(12)


@B
def s1(f, t, d, k):
    g = k("Parmakları") - .1; a = f.a; a[:] = hamam()
    if t < g:
        adam(a, "rahat", dy=1.5 * math.sin(t * 2)); [yumusak(a, np.clip(1 - np.hypot((XX - (60 + i * 60 + 20 * math.sin(t + i))) / 60, (YY - (520 - (t * 40 + i * 90) % 480)) / 46), 0, 1) * .3, (255, 255, 255)) for i in range(5)]; damlalar(a, t * .5, 9, lambda i, u: (110 + i * 18, 120 + 260 * u), "#aee8ff", 3); f.kam(t, g, (180, 280, 1.0), (180, 240, 1.15)); f.saat("30 DK", t)
    else: q = ease((t - g) / 1.); koy(a, parmak(round(q * 6) / 6)); f.kam(t - g, d - g, (180, 330, 1.1), (240, 370, 1.7), .5); f.et("BURUŞTU", 120, 150, 250, 384, ac(t, g + .7, k("İçine"))); t > k("İçine") and yaz(f.h, 110, 160, "SU MU?", MAV, 48, True)


@B
def s2(f, t, d, k):
    g = k("Oysa") - .1
    if t < g: K = Kesit(-8 * ease(t / 2), 0, t); f.a[:] = K.ciz(bg=hamam()); damlalar(f.a, t * .7, 18, lambda i, u: (20 + i * 20, 90 + 230 * u)); f.kam(t, g, (180, 230, 1.1), (180, 270, 1.4)); t > k("sanır") - .3 and carpi(f.a, 180, 250, 60)
    else: iki_yol(f.a, t, (t * 1.3) % 1.3, (t * .7) % 1.1, 0); f.kam(t - g, d - g, (180, 330, 1.0), (180, 300, 1.25), .3); f.et("ASIL NEDEN: SİNİR", 180, 150, 170, 256, ac(t, g + .3), SARI)


KN = yolu([(180, 244), (174, 270), (188, 292), (172, 316), (186, 340), (178, 366)])
@B
def s3(f, t, d, k):
    K = Kesit(0, 0, t); a = f.a; a[:] = K.ciz(bg=hamam()); a[150:250] = np.where(((YY[150:250] > 206 + 5 * np.sin(XX[150:250] / 22 + t * 3)))[..., None], (a[150:250] * .35 + np.array(C("#4ab8f0")) * .65).astype(np.uint8), a[150:250]); g = k("Buradaki")
    for x in (-110, 0, 110): Y = [(p + x, q) for p, q in KN]; cizgi(a, Y, C("#a8e2ff"), 9); nabiz(a, Y, (t * .8 + x) % 1.05, C("#3a9aff"), 6, 4); Z = yolu([(180 + x + 24, 300), (180 + x + 40, 360), (180 + x + 20, 460), (180, 640)]); cizgi(a, Z, C("#ffd24a"), 3); top(a, 180 + x + 22, 298, 9 if t > g else 6, C("#ffe04a")); t > g and nabiz(a, Z, ((t - g) * .9) % 1.1, C("#fff04a"), 7)
    f.kam(t, d, (180, 260, 1.5), (180, 310, 1.25)); f.et("TER KANALI", 180, 440, 180, 300, ac(t, k("ter") - .2, g), MAV); f.et("SİNİR FARK EDER", 180, 440, 202, 300, ac(t, g + .2), SARI)


def uc_kesit(a, v, fold, t):
    """parmak ucu enine kesit; v damar hacmi 1..0.5; fold kıvrım 0..1"""
    a[:] = hamam(); u = np.arctan2(YY - 320, XX - 180); r = np.hypot(XX - 180, (YY - 320) * .92); n = np.cos(u * 11) * .5 + .5; R = 140 - fold * 24 * n ** 1.5 * np.clip(.4 - np.sin(-u) * -1 + .5, 0, 1); I = .62 - (XX - 180 + YY - 320) / 700
    dis = r < R; a[dis] = boya(I, TEN)[dis]; ic = r < R - 22; a[ic] = boya(I - .04 + .05 * np.sin(XX / 5) * np.sin(YY / 6), ramp("#f08a86"))[ic]; e = dis & ~binary_erosion(dis, iterations=3); a[e] = INK; e = ic & ~binary_erosion(ic, iterations=2); a[e] = C("#b04a50"); hac = r < (R - 34) * (.62 + .38 * v); yumusak(a, hac * .35, C("#d83040"))
    for i in range(14): q = i * 2.4; rr = 20 + 6.6 * i * (.6 + .4 * v); x, y = 180 + math.cos(q) * rr, 320 + math.sin(q) * rr; top(a, x, y, 4 + 9 * v, C("#e02a3a")); top(a, x + math.sin(t * 5 + i) * 2, y, 2 + 3 * v, C("#ff9a90"))
@B
def s4(f, t, d, k):
    g = k("büzül") - .2; q = ease((t - g) / 1.6); uc_kesit(f.a, 1 - .65 * q, .25 * ease((t - k("Parmak")) / 2), t); o = 5 * math.sin(t * 7); boyar(f.a, lambda e: [okk(e, 180 + math.cos(p) * (84 - o), 320 + math.sin(p) * (84 - o), math.degrees(p) + 180, 38) for p in (.8, 2.35, 3.95, 5.5)]) if g < t < k("Parmak") + .5 else None; f.kam(t, d, (180, 320, 1.0), (180, 320, 1.2)); t < k("Parmak") and yaz(f.h, 180, 92, "BÜZÜL!", (255, 226, 80), 64, True, k=3); f.et("HACİM AZALIR", 180, 120, 180, 250, ac(t, k("hacim") - .3), PEM)
@B
def s5(f, t, d, k): g = k("Altı") - .4; q = ease((t - g) / 1.3); uc_kesit(f.a, .35, .25 + .75 * q, t); f.kam(t, d, (180, 320, 1.1), (180, 390, 1.6)); f.et("ÜST DERİ: AYNI", 180, 150, 180, 440, ac(t, .6, g)); f.et("KIVRIM", 180, 150, 180, 440, ac(t, k("kıvrımlar") - .2), SARI)


@B
def s6(f, t, d, k):
    a = f.a; a[:] = hamam(); g = k("Siniri") - .1; q = round(ease((t - .4) / 2) * 6) / 6; s1_ = olcek(parmak(q)[230:440], .8); s2_ = olcek(parmak(0)[230:440], .8); koy(a, s1_, 0, 120); koy(a, s2_, 0, 330)
    for y in (232, 442): m = (YY > y + 5 * np.sin(XX / 20 + t * 3)) & (YY < y + 74); yumusak(a, m * .5, C("#4ab8f0"))
    f.kam(t, d, (180, 320, 1.0), (180, 360, 1.12)); yaz(f.h, 86, 92, "SAĞLAM SİNİR", (154, 255, 176), 32); t > g and (yaz(f.h, 86, 312, "KESİK SİNİR", (255, 154, 164), 32), carpi(a, 40, 350, 16, w=6)); f.et("BURUŞMAZ", 250, 460, 190, 420, ac(t, k("buruşmaz") - .3), PEM)


def bilye(a, x, y, i): top(a, x, y, 13, C(["#3a9ae8", "#e84a5a", "#4ac87a", "#ffb03a"][i % 4])); boyar(a, lambda e: e.arc([x - 7, y - 7, x + 7, y + 7], 20, 150, fill=(255, 255, 255), width=2))
@B
def s7(f, t, d, k):
    a = f.a; a[:] = hamam(); g = k("Bir") - .1; u = ease(((t * .9) % 1)) if t > g else 0; q = (t * .9) % 1; koy(a, sekil(spl([(20, 420), (170, 420), (150, 500), (40, 500)], 6), 20, ramp("#c87a3a"))); koy(a, sekil(spl([(200, 420), (350, 420), (330, 500), (220, 500)], 6), 20, ramp("#c87a3a"))); [bilye(a, 46 + (i * 29) % 100, 416 - (i // 4) * 16, i) for i in range(9)]; [bilye(a, 226 + (i * 29) % 100, 416 - (i // 4) * 16, i + 1) for i in range(min(9, int(max(0, t - g) * .9)))]
    x = 95 + 180 * (ease(q * 2) if q < .5 else ease(2 - q * 2)); y = 396 - 100 * math.sin(3.14 * min(1, q * 2)) if q < .5 else 340; t > g and q < .5 and bilye(a, x, y, int(t * .9)); s = don(olcek(parmak(1)[230:440, 40:350], .42), -70); koy(a, s, x - s.shape[1] / 2 + 14, y - s.shape[0] - 4)
    f.kam(t, d, (180, 400, 1.15), (180, 330, 1.1)); z = k("buruşuk") - .1; t > z and (cubuk(f.h, 20, 92, 320, pr(t, z, z + 1.6), "BURUŞUK", "#9affb0"), cubuk(f.h, 20, 142, 320, .75 * pr(t, z, z + 1.6), "DÜZ", "#ffb08a"))


@B
def s8(f, t, d, k):
    g = k("Ama") - .1; a = f.a; a[:] = boya(.42 + .05 * np.sin(XX / 9) * np.sin(YY / 7), ramp("#4a5468")); ust(a, sekil([(90, 60), (270, 60), (282, 120), (282, 420), (268, 470), (92, 470), (78, 420), (78, 120)], 50, ramp("#3a3c44")))
    def desen(e):
        for i in range(-1, 9): y = 80 + ((i * 50 + t * 160) % 440); 60 < y < 440 and [e.line([(180 + s * 8, y), (180 + s * 50, y - 22), (180 + s * 92, y - 16)], fill=C("#101218"), width=9) for s in (-1, 1)]
        e.line([180, 66, 180, 466], fill=C("#101218"), width=10)
    boyar(a, desen); damlalar(a, t * 1.5, 30, lambda i, u: (180 + (-1 if i % 2 else 1) * (96 + 110 * u), 120 + (i * 37) % 320 - 40 * math.sin(u * 3)), "#7ad4ff", 4); m = YY > 474 + 6 * np.sin(XX / 14 + t * 7); yumusak(a, m * .7, C("#3a9ae8"))
    f.kam(t, d, (180, 300, 1.0), (180, 340, 1.2)); f.et("OLUK SUYU ATAR", 180, 150, 230, 240, ac(t, k("oluklar"), g), MAV); t > g and (kutu(f.h, 40, 300, 280, 100), yaz(f.h, 180, 304, "KESİN DEĞİL", (255, 226, 110), 48, True, kon=None), yaz(f.h, 180, 354, "deneyler farklı çıktı", (255, 255, 255), 32, True, kon=None))


@B
def s9(f, t, d, k):
    a = f.a; a[:] = gece(); q = ease((t - .3) / 1.5); b = el_avuc(0.).copy(); c = b[..., :3].copy(); m = (b[..., 3] > 0) * np.clip((300 - YY) / 60, 0, 1); yumusak(c, m * .8 * q, C("#f4f6ff")); b[..., :3] = c; koy(a, b, 1.5 * math.sin(t * 30)); damlalar(a, t * .3, 20, lambda i, u: ((i * 53) % 360 + 12 * math.sin(u * 9 + i), 640 * u), "#f4f8ff", 2.5); f.kam(t, d, (180, 330, 1.0), (180, 240, 1.35), sars_=sars(t - k("doktora"), 6)); f.et("BEYAZ VE UYUŞUK", 180, 440, 150, 190, ac(t, .8, k("doktora")), MAV); f.uyari("DOKTORA GÖRÜN", t > k("doktora"))


def sonraki(a): from bolum13 import vurus; vurus(a, 1.)
@B
def s10(f, t, d, k): siradaki(f, t, d, k, sonraki, "KIRIK BURUN")


SES = [(1, "Parmakları", "fokur", .8), (1, "İçine", "damla", .8), (2, "sanır", "pit", 1), (2, "Oysa", "elektrik", .5), (3, "Su", "damla", .9), (3, "Buradaki", "pit", 1), (4, "büzül", "kopus", .4), (5, "Altı", "fokur", .8), (6, "Siniri", "pit", 1), (7, "Bir", "cam", .5), (7, "buruşuk", "cam", .5), (8, "oluklar", "sicra", .5), (8, "Ama", "pit", 1), (9, "doktora", "agir", .8)]
FON = [(1, 1, "hamam", 1), (6, 7, "hamam", 1), (3, 3, "su", 1), (2, 2, "ugultu", .9), (4, 5, "ugultu", .9), (4, 5, "kalp", .7), (8, 8, "akarsu", .7), (9, 9, "ruzgar", 1), (10, 10, "kus", 1)]
if __name__ == "__main__": B.calis(SES, FON)
