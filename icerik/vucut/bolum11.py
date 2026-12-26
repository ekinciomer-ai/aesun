from sahne import *
from bolum05 import omurilik_kesit
from bolum06 import kesik, yara, ymask
B = Bolum(11, bas={1: 1.1})
def cift(a): kesik(a, 1., 0, 0)
def muslukla(a, t, x=170):
    ust(a, sekil([(x - 90, 20), (x + 10, 20), (x + 18, 34), (x + 18, 92), (x - 8, 92), (x - 8, 54), (x - 90, 54)], 12, ramp("#c8d0dc")))
    for i in range(22): u = (t * 2.2 + i / 22) % 1; y = lerp(92, 236, u); q = x + 5 + 5 * math.sin(i * 7); boyar(a, lambda e: e.line([q, y, q, y + 20], fill=C("#8adcff") if i % 2 else C("#d8f4ff"), width=5))
    damlalar(a, t * 1.5, 14, lambda i, u: (x + 5 + (i - 7) * 13 * u, 246 - 26 * math.sin(u * 3) + 60 * u * u), "#aee8ff", 3)


@B
def s1(f, t, d, k):
    g = .6; kesik(f.a, pr(t, g, g + .2), t, .4 * (t > 1.4)); y = lerp(-150, 0, ease(t / g)) if t < g else -190 * ease((t - g - .2) / .5); koy(f.a, sekil(spl([(60, 20), (150, 8), (160, 250), (120, 236), (80, 150)], 6), 14, ramp("#cfd8e4")), 0, y); z = k("Acı"); yuzkart(f.h, "bak" if t < g else "saskin" if t < z else "sik"); t > z and yumusak(f.a, np.clip(1 - np.hypot((XX - 170) / 80, (YY - 310) / 80), 0, 1) * (.4 + .2 * math.sin(t * 9)), C("#ff2a2a"))
    f.kam(t, d, (180, 320, 1.05), (172, 315, 1.6), sars_=sars(t - g, 5)); t > g and yaz(f.h, 226, 110, "ACI YOK" if t < z else "ACI GELDİ!", (255, 226, 110) if t < z else (255, 120, 120), 40, True)


@B
def s2(f, t, d, k):
    g = .9; q = ease((t - g) / .8); K = Kesit(0, 0, t); a = f.a; a[:] = K.ciz(bg=mutfak()); w = 9; m = ymask(w, K) & (YY < lerp(250, 400, q)); a[m] = C("#5a0a18"); e = binary_dilation(m) & ~m & (YY > 248); a[e] = C("#ff9aa0"); by = lerp(-190, -4, ease(t / g)) + 130 * q - 330 * ease((t - k("İlk")) / .7); koy(a, sekil([(160, 20), (200, 20), (196, 200), (180, 262), (164, 200)], 12, ramp("#cfd8e4")), 0, by); n = k("sinir", 0) if False else k("uyarılır") - .6
    for i in range(10): x = 26 + i * 34; yan = abs(x - 180) < 20 and t > g + .4; top(a, x, 300, 8 + 2 * math.sin(t * 14) if yan else 5, C("#ff4a2a") if yan else C("#ffe9a0")); cizgi(a, yolu([(x, 304), (x + 3, 340), (x - 2, 390)]), C("#ff8a5a") if yan else C("#e8c860"), 2, 2)
    f.kam(t, d, (180, 270, 1.15), (180, 300, 1.8), sars_=sars(t - g, 4)); f.et("DÜZGÜN KESİK", 180, 440, 184, 330, ac(t, k("ayırır") - .3, n)); f.et("AZ SİNİR UYARILDI", 180, 440, 162, 300, ac(t, n), SARI)


UST = yolu([(-10, 250), (80, 236), (170, 262), (260, 240), (320, 220)]); ALT = yolu([(-10, 420), (80, 436), (170, 408), (260, 420), (330, 260)])
def iki_yol(a, t, h1, h2, vur=0):
    a[:] = boya(.4 + .07 * np.sin(XX / 19 + YY / 27) * np.sin(YY / 13), ramp("#7a3a5a")); sinir(a, UST, True, 13); tup(a, ALT[::6] + [ALT[-1]], 5, C("#e89a5a")); koy(a, beyin(int(vur)), 262, 160); s = olcek(parmak()[230:440, 60:350], .42); koy(a, s, -20, 292)
    h1 is not None and nabiz(a, UST, h1, C("#fff04a"), 11); h2 is not None and nabiz(a, ALT, h2, C("#ff5a3a"), 10)
@B
def s3(f, t, d, k): p = (t * 1.6) % 1.4; iki_yol(f.a, t, p, None, p > 1); f.kam(t, d, (180, 330, 1.0), (214, 270, 1.3)); f.et("HIZLI YOL", 180, 130, 170, 256, ac(t, k("Hızlı"), k("keskin") - .2), SARI); f.et("KISA, KESKİN BATMA", 180, 130, 170, 256, ac(t, k("keskin") - .2), SARI)
@B
def s4(f, t, d, k):
    p = (t * .28) % 1.1; iki_yol(f.a, t, (t * 1.6) % 1.4 if t < 1 else None, p, p > 1); f.kam(t, d, (180, 330, 1.05), (210, 370, 1.25)); f.et("YAVAŞ YOL", 180, 470, 170, 410, ac(t, .4, k("Yanan")), TUR); f.et("YANAN, ZONKLAYAN ACI", 180, 470, 170, 410, ac(t, k("Yanan"), k("geç") - .2), PEM); f.et("GEÇ ULAŞIR", 180, 470, 300, 330, ac(t, k("geç") - .2), TUR)


@B
def s5(f, t, d, k):
    K = yara(f.a, t, 24, .5); g = k("Sinir") - .1; q = ease((t - g) / 1.2); yumusak(f.a, np.clip(1.1 - np.hypot((XX - 180) / 130, (YY - 310) / 90), 0, 1) * .4 * q * (YY > 250), C("#ff2a2a"))
    damlalar(f.a, t * .45, 26, lambda i, u: (180 + math.cos(i * 2.4) * 120 * u, 310 + math.sin(i * 2.4) * 60 * u), "#ffd24a", 3.5)
    for i in range(8): x = 54 + i * 36; top(f.a, x, 298, 5 + 6 * q * abs(math.sin(t * 9 + i)), mix(C("#ffe9a0"), C("#ff3a1a"), q))
    f.kam(t, d, (180, 300, 1.7), (180, 300, 1.2)); f.et("KİMYASAL SIZAR", 180, 440, 190, 320, ac(t, k("sızar") - .5, g), SARI); f.et("SİNİR HASSASLAŞIR", 180, 440, 126, 300, ac(t, g + .2), PEM)


@B
def s6(f, t, d, k):
    g = k("Su") - .2; kesik(f.a, 1, t, 0); q = pr(t, 0, g); yumusak(f.a, np.clip(1 - np.hypot((XX - 170) / (40 + 60 * q), (YY - 305) / (40 + 60 * q)), 0, 1) * (.35 + .3 * q + .15 * math.sin(t * 9)) * (parmak()[..., 3] > 0), C("#ff1a2a")); t > g and muslukla(f.a, t)
    yuzkart(f.h, "endise" if t < g else "bagir"); f.kam(t, d, (180, 320, 1.1), (172, 270, 1.35), sars_=sars(t - g, 7)); f.saat("5 DK", t); f.et("ACI BÜYÜR", 180, 450, 170, 320, ac(t, k("büyür") - .4, g), PEM); f.et("SU BİLE YAKAR", 180, 450, 176, 260, ac(t, g + .4), MAV)


def kapi(a, x, y, p):
    """p 0 kapalı .. 1 açık"""
    for s in (-1, 1): X = x + s * (4 + 34 * p); boyar(a, lambda e: (e.rectangle([min(X, X + s * 36), y - 34, max(X, X + s * 36), y + 34], fill=C("#8a5a30"), outline=INK, width=3), e.rectangle([min(X + s * 7, X + s * 29), y - 25, max(X + s * 7, X + s * 29), y + 25], fill=C("#b07a44"), outline=INK)))
IN_ = yolu([(180, 650), (180, 520), (180, 400), (180, 330)]); CK = yolu([(180, 270), (180, 180), (180, 90)])
def kapili(a, t, p, em): a[:] = omurilik_kesit(); tup(a, IN_[::5] + [IN_[-1]], 6, C("#ff8a5a")); tup(a, CK[::5] + [CK[-1]], 6, C("#ff8a5a")); koy(a, beyin(0), 136, 40); nabiz(a, IN_, (t * 1.1) % 1.05, C("#ff3a2a"), 11); nabiz(a, IN_, (t * 1.1 + .5) % 1.05, C("#ff3a2a"), 11); em and cizgi(a, yolu([(210, 90), (262, 150), (262, 240), (222, 296)]), C("#6ad0ff"), 4); em and nabiz(a, yolu([(210, 90), (262, 150), (262, 240), (222, 296)]), (t * 1.4) % 1.1, C("#8af0ff"), 9); kapi(a, 180, 300, p); p > .5 and [nabiz(a, CK, (t * 1.6 + i / 3) % 1.05, C("#ff3a2a"), 11) for i in range(3)]
@B
def s7(f, t, d, k):
    g = k("Omuriliğe") - .2; p = 1 - ease((t - g - .3) / .5); kapili(f.a, t, p, t > g); f.kam(t, d, (180, 200, 1.1), (180, 280, 1.45), sars_=sars(t - g - .7, 6)); yuzkart(f.h, "saskin"); f.et("SESİ KIS EMRİ", 250, 440, 262, 200, ac(t, g + .2), MAV); cubuk(f.h, 190, 92, 150, .15 + .8 * p, "ACI", "#ff5a5a")
@B
def s8(f, t, d, k):
    g = k("açılır") - .3; p = ease((t - g) / .3); kapili(f.a, t, p, 0); f.kam(t, d, (180, 290, 1.5), (180, 230, 1.15), sars_=sars(t - g, 11)); yuzkart(f.h, "rahat" if t < g else "bagir"); f.et("KAPI AÇILDI", 180, 440, 180, 300, ac(t, g + .2), PEM); cubuk(f.h, 190, 92, 150, .15 + .8 * p, "ACI", "#ff5a5a")


@B
def s9(f, t, d, k):
    g = k("Hastaneye"); a = f.a; a[:] = mutfak(); b = el_avuc(round(.3 + .2 * math.sin(t * 3), 1)); koy(a, b); s = el_avuc(0.); m = (XX > 120) & (XX < 182) & (YY < 306); c = s.copy(); c[~m, 3] = 0; gr = c[..., :3].mean(2, keepdims=True); c[..., :3] = np.clip(gr * [.9, .95, 1.1], 0, 255); koy(a, c)
    f.kam(t, d, (180, 330, 1.0), (165, 260, 1.4), sars_=sars(t - g, 6)); f.et("UYUŞUK", 270, 150, 154, 190, ac(t, .5, k("bükülmüyorsa"))); f.et("BÜKÜLMÜYOR", 270, 150, 154, 210, ac(t, k("bükülmüyorsa"), g), TUR); f.uyari("HASTANEYE GİT", t > g)


def sonraki(a): a[:] = hamam(); koy(a, parmak(1))
@B
def s10(f, t, d, k): siradaki(f, t, d, k, sonraki, "BURUŞUK PARMAK")


SES = [(1, .55, "bicak", 1), (1, "Acı", "agir", .7), (2, .9, "bicak", .8), (2, "uyarılır", "pit", 1), (3, "Hızlı", "elektrik", .7), (4, "Yavaş", "fokur", .7), (5, "sızar", "fokur", .8), (5, "Sinir", "pit", 1), (6, "Su", "damla", 1), (7, "Omuriliğe", "kapi", .8), (8, "açılır", "kapi", 1), (8, "Acı", "agir", .9), (9, "Hastaneye", "agir", .8)]
FON = [(1, 1, "mutfak", 1), (6, 6, "akarsu", .6), (9, 9, "mutfak", 1), (2, 5, "ugultu", .9), (7, 8, "ugultu", .9), (7, 8, "kalp", .8), (10, 10, "hamam", 1)]
if __name__ == "__main__": B.calis(SES, FON)
