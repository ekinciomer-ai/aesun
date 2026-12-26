from sahne import *
from bolum01 import holo
from bolum25 import buyuk_kalp
B = Bolum(26, bas={1: .8})
def golge(a, t, q, ifade="saskin"):
    """gece sokak; duvarda büyüyen gölge"""
    a[:] = gece(); from bolum20 import kedi; s = np.asarray(Image.fromarray(kedi(1.)).resize((int(360 * (1 + .25 * q)), int(640 * (1 + .25 * q))), Image.NEAREST))[:, ::-1].copy(); m = s[..., 3] > 0; s[m, :3] = (14, 10, 30); k_ = bos(); koy4_ = s[:640, -360:]; k_[:koy4_.shape[0], :koy4_.shape[1]] = koy4_; koy(a, k_, lerp(-340, -8, q), -250, .8); adam(a, ifade, dx=2 * math.sin(t * 40) * (q > .5) + 40 * 0, mont="#5a4a7a" if False else None); damlalar(a, t * .7, 5, lambda i, u: (130 + i * 24, 120 + 130 * u), "#c8ecff", 3) if q > .8 and ifade != "rahat" else None


@B
def s1(f, t, d, k): z = k("Kim") - .1; q = ease((t - .5) / 1.5); golge(f.a, t, q, "bak" if t < 1.6 else "saskin"); f.kam(t, d, (180, 300, 1.0), (180, 220, 1.55), sars_=sars(t - k("belirdi") + .3, 5)); f.et("GÖLGE", 280, 440, 284, 190, ac(t, k("gölge") - .2, k("Kemal'in")), C("#c8b8ff")); f.et("KALP HIZLANDI", 200, 440, 206, 400, ac(t, k("kalbi") - .1, z), PEM); t > z and boyar(f.h, lambda e: (e.ellipse([140, 420, 220, 500], fill=C("#5a5a68"), outline=INK, width=4), e.ellipse([152, 430 + 4 * (int(t * 5) % 2), 208, 484 + 4 * (int(t * 5) % 2)], fill=C("#ff3a2a"), outline=INK, width=4)))


@B
def s2(f, t, d, k):
    a = f.a; a[:] = kafa_kesit(0); koy(a, beyin_kesit(0)); g = k("alarm") - .2; boyar(a, lambda e: (e.ellipse([258, 214, 284, 240], fill=(245, 248, 255), outline=INK, width=2), e.ellipse([274, 220, 285, 233], fill=(40, 24, 20)))); Y = yolu([(262, 228), (230, 214), (196, 224), (182, 222)]); cizgi(a, Y, C("#ffd24a"), 4); nabiz(a, Y, (t * 1.4) % 1.1, C("#a8e2ff"), 7); al = t > g; top(a, 178, 222, 14 + 4 * math.sin(t * 12) * al, C("#ff2a1a") if al else C("#d88a4a")); al and int(t * 6) % 2 and yumusak(a, np.clip(1 - np.hypot((XX - 178) / 110, (YY - 222) / 110), 0, 1) * .5, C("#ff2a1a")); boyar(a, lambda e: None)
    f.kam(t, d, (230, 230, 1.5), (190, 224, 2.1), sars_=(1.5 * math.sin(t * 50) * al, 0)); f.et("GÖZ", 270, 440, 270, 228, ac(t, .2, g), MAV); f.et("ALARM MERKEZİ", 150, 440, 178, 222, ac(t, g + .1, k("tehlike") - .1), PEM); t > k("tehlike") - .1 and yaz(f.h, 180, 96, "TEHLİKE!", (255, 110, 90), 60, True, k=3)


def bobrek(a, x, y, s, t, bez=1., q=1.):
    koy(a, olcek(sekil(spl([(40, 6), (70, 20), (76, 62), (58, 104), (30, 108), (14, 84), (30, 58), (16, 30)]), 26, ramp("#a83a34"), w=92, h=116)[:, ::s], q), x - 46 * q, y - 58 * q); koy(a, olcek(sekil(spl([(10, 34), (32, 6), (58, 14), (68, 36), (40, 30)]), 12, ramp("#ffc83a"), w=78, h=44)[:, ::s], q * bez), x - 39 * q * bez, y - (58 + 34 * bez) * q)
@B
def s3(f, t, d, k):
    g = k("Bezler") - .1; a = f.a; a[:] = holo() if t < g else (karanlik() * .8).astype(np.uint8)
    if t < g: [bobrek(a, 180 + s * 46, 470, s, t, 1 + .1 * math.sin(t * 8), .5) for s in (-1, 1)]; Y = yolu([(180, 150), (180, 300), (184, 380), (214, 440)]); [nabiz(a, Y, (t * 1.1 + i / 3) % 1.05, C("#ff4a3a"), 8) for i in range(3)]; f.kam(t, g, (180, 300, 1.0), (180, 430, 1.7)); f.et("BÖBREK ÜSTÜ BEZİ", 180, 130, 222, 432, ac(t, k("böbreklerin") - .2), SARI)
    else: tup(a, [(-10, 500), (180, 510), (370, 500)], 34, C("#8a1a2c")); [hucre(a, alyuvar(int(t * 8 + i) % 16, 13), (i * 50 + t * 130) % 400 - 20, 500 + (i % 3 - 1) * 14) for i in range(8)]; bobrek(a, 180, 330, 1, t, 1 + .08 * math.sin(t * 14), 1.7); damlalar(a, t * .9, 22, lambda i, u: (150 + (i * 13) % 70 + 40 * math.sin(i) * u, 220 + 280 * u), "#ffe03a", 6); f.kam(t - g, d - g, (180, 340, 1.05), (180, 380, 1.3), .3); f.et("ADRENALİN", 280, 150, 170, 420, ac(t, k("adrenalin") - .1), SARI)
@B
def s4(f, t, d, k):
    g = k("kaslara") - .2; a = f.a
    if t < g: buyuk_kalp(a, t, 2.4); f.kam(t, g, (180, 320, 1.1), (180, 330, 1.35), sars_=(0, 4 * math.sin(t * 15))); kutu(f.h, 100, 88, 160, 56); yaz(f.h, 180, 94, "%d ATIM" % (72 + 58 * pr(t, .1, g - .2)), (255, 130, 130), 40, True, kon=None)
    else: from bolum05 import kol_kas; a[:] = (karanlik() * .8).astype(np.uint8); koy(a, kol_kas(5)); yumusak(a, np.full((H, W), .12), C("#ff2a1a")); Y = yolu([(-10, 250), (60, 260), (120, 300), (200, 330), (250, 370)]); tup(a, Y[::5], 9, RK); [nabiz(a, Y, (t * 1.6 + i / 4) % 1.05, C("#ffb0a0"), 7) for i in range(4)]; f.kam(t - g, d - g, (180, 320, 1.1), (180, 320, 1.35), .3); f.et("KASA DAHA ÇOK KAN", 180, 130, 180, 320, ac(t, g + .3), PEM)
@B
def s5(f, t, d, k):
    g = k("Göz") - .1; a = f.a
    if t < g: q = ease(t / 1.2); a[:] = (karanlik() * .8).astype(np.uint8); koy(a, akciger(5 + int(5 * q))); [nabiz(a, yolu([(180, 10), (180, 150), (180, 255), (180 + s * 50, 310), (180 + s * 80, 370)]), (t * 1.5 + j / 3) % 1.05, C("#a8e2ff"), 6 + 4 * q) for s in (-1, 1) for j in range(3)]; f.kam(t, g, (180, 320, 1.05), (180, 320, 1.3)); f.et("HAVA YOLU GENİŞLER", 180, 480, 180, 280, ac(t, .3), MAV)
    else: goz_buyuk(a, 0, 20 + 28 * eout((t - g - .2) / .6), 0); f.kam(t - g, d - g, (180, 320, 1.0), (180, 322, 1.4), .3); f.et("BEBEK BÜYÜR", 180, 480, 190, 330, ac(t, g + .4), SARI)
@B
def s6(f, t, d, k):
    g = k("Artık") - .1; a = f.a
    if t < g: a[:] = damar_zemin(1.); akis(a, t, 150); [(lambda x, y: ust(a, sekil([(x - 11, y - 11), (x + 11, y - 11), (x + 11, y + 11), (x - 11, y + 11)], 7, ramp("#f8f4ff"))))((i * 53 + t * 130) % 420 - 30, 252 + (i * 41) % 136) for i in range(int(12 * pr(t, 0, 1.4)))]; f.kam(t, g, (180, 320, 1.1), (180, 320, 1.35)); f.et("ŞEKER = YAKIT", 180, 480, 200, 330, ac(t, .3), (255, 255, 255))
    else: from bolum14 import kosan; a[:] = gece(); x = -((t * 260) % 120); boyar(a, lambda e: [e.line([x + i * 120, 590, x + i * 120 + 60, 590], fill=C("#8a90b8"), width=4) for i in range(5)]); s = np.zeros((170, 110, 3), np.uint8); b = bos(); q = np.zeros((H, W, 3), np.uint8); q[:] = (1, 2, 3); kosan(q, 180, 400, t); m = ~(q == (1, 2, 3)).all(2); b[m, :3] = q[m]; b[m, 3] = 255; c = olcek(b[250:410, 110:250], 2.4); koy(a, c, 180 - c.shape[1] / 2, 590 - c.shape[0]); f.kam(t - g, d - g, (180, 400, 1.0), (180, 400, 1.2), .3); yaz(f.h, 180, 100, "KAÇ" if t < k("savaşmaya") - .2 else "YA DA SAVAŞ", (255, 226, 80), 56, True, k=3)
@B
def s7(f, t, d, k): from bolum24 import mide_s; a = f.a; a[:] = holo(); q = ease(t / .8); s = olcek(mide_s(), 1.1); s = s.copy(); g = s[..., :3].astype(float).mean(2, keepdims=True); s[..., :3] = np.clip(s[..., :3] * (1 - .8 * q) + g * .8 * q * np.array([.8, .85, 1.1]), 0, 255).astype(np.uint8); koy(a, s, 90 + 2 * math.sin(t * 24), 390); z = k("Karnındaki") - .1; boyar(a, lambda e: [e.rectangle([x, 440, x + 13, 490], fill=(255, 255, 255), outline=INK, width=3) for x in (166, 188)]) if t < z else damlalar(a, t * .5, 9, lambda i, u: (130 + (i * 31) % 110, 540 - 130 * u), "#ffd0f0", 5); f.kam(t, d, (180, 400, 1.15), (180, 450, 1.55)); f.et("SİNDİRİM BEKLEMEDE", 180, 130, 180, 440, ac(t, .3, z), MAV); f.et("TUHAF HİS", 180, 130, 180, 460, ac(t, z), PEM)


@B
def s8(f, t, d, k):
    from bolum20 import kedi; g = k("Yavaş") - .1; a = f.a; a[:] = gece(); w = math.sin(t * 2.4)
    if t < g: s = olcek(kedi(0.), .8); koy(a, s, 30, 100); f.kam(t, g, (190, 440, 1.5), (190, 420, 1.2)); f.et("SADECE KEDİ", 180, 150, 240, 420, ac(t, .3), SARI)
    else: adam(a, "rahat", dy=6 * w); s = olcek(kedi(0.), .42); koy(a, s, 190, 340); [yumusak(a, np.clip(1 - np.hypot((XX - 180 - 50 * u) / (20 + 30 * u), (YY - 244 - 26 * u) / (14 + 20 * u)), 0, 1) * .5 * (1 - u), (220, 240, 255)) for u in [(t * .38) % 1]]; f.kam(t - g, d - g, (180, 290, 1.05), (180, 270, 1.2), .3); z = k("fren") - .4; t > z - .5 and cubuk(f.h, 60, 92, 240, .85 - .55 * pr(t, z - .5, d - .3), "KALP HIZI", "#7aff9a"); f.et("YAVAŞ NEFES", 90, 440, 180, 250, ac(t, g + .2, z), MAV); f.et("FREN DEVREDE", 180, 440, 200, 390, ac(t, z), YESL)
@B
def s9(f, t, d, k): g = k("doktora"); a = f.a; a[:] = avlu(); adam(a, "endise", dx=1.5 * math.sin(t * 34)); yumusak(a, np.clip(1.2 - np.hypot((XX - 206) / 60, (YY - 400) / 60), 0, 1) * max(0, math.sin(t * 13)) * .6, C("#ff1a1a")); f.kam(t, d, (180, 290, 1.0), (180, 240, 1.35), sars_=sars(t - g, 5)); f.et("TEHLİKE YOK AMA SIK SIK", 180, 440, 206, 400, ac(t, .5, g), TUR); f.uyari("DOKTORA DANIŞ", t > g)


def sonraki(a): from bolum27 import dis_yaz; dis_yaz(a, 0)
@B
def s10(f, t, d, k): siradaki(f, t, d, k, sonraki, "ÇÜRÜK DİŞ")


SES = [(1, "belirdi", "agir", 1.1), (1, "Kim", "pit", 1), (2, "alarm", "elektrik", .8), (2, "tehlike", "agir", .8), (3, "böbreklerin", "pit", 1), (3, "Bezler", "fokur", 1), (4, "kaslara", "vus", 1), (5, .2, "nefes", 1), (5, "Göz", "pit", 1), (6, .3, "cam", .4), (6, "kaçmaya", "adim", 1), (7, "Karnındaki", "fokur", .9), (8, .3, "miyav", 1), (8, "Yavaş", "nefes", .8), (9, "doktora", "agir", .7)]
FON = [(1, 1, "gece", 1), (1, 6, "kalp", 1.4), (2, 5, "ugultu", .9), (6, 6, "gece", 1), (7, 7, "ugultu", .9), (8, 8, "gece", 1), (9, 10, "kus", 1)]
if __name__ == "__main__": B.calis(SES, FON)
