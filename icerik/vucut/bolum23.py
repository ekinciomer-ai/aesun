from sahne import *
from bolum14 import diyafram
B = Bolum(23, bas={1: .6})
def tutan(a, q, t, bg=None):
    """nefesini tutmuş Kemal: yanaklar şişik, yüz kızarık"""
    a[:] = avlu() if bg is None else bg; ust(a, beden_poz()); x = 2 * math.sin(t * 44) * (q > .6); koy(a, kafa("endise" if q < .7 else "sik"), x, 0)
    if q < .98 or 1: [ust(a, sekil(spl([(180 + x + s * 36, 212), (180 + x + s * 58, 206), (180 + x + s * 72, 224), (180 + x + s * 58, 246), (180 + x + s * 36, 242)]), 18, TEN, kon=C("#b86a48"))) for s in (-1, 1)]
    yumusak(a, np.clip(1.25 - np.hypot((XX - 180) / 78, (YY - 186) / 92), 0, 1) * .55 * q * (YY > 100), C("#e01a3a"))
def o2(a, x, y): top(a, x - 5, y, 7, C("#4ab0ff")); top(a, x + 5, y + 1, 7, C("#4ab0ff"))
def co2(a, x, y): top(a, x - 10, y, 6, C("#8a94a0")); top(a, x + 10, y, 6, C("#8a94a0")); top(a, x, y, 7.5, C("#3a3f4a"))


@B
def s1(f, t, d, k): q = pr(t, .4, k("Oksijeni") - .3); z = k("Oksijeni") - .1; tutan(f.a, q, t) if t < z else (adam(f.a, "x") if False else tutan(f.a, 1, t)); f.kam(t, d, (180, 270, 1.0), (180, 210, 1.75)); f.saat("%d SN" % (40 * q), t); f.et("DAYANAMIYOR", 90, 430, 160, 240, ac(t, k("dayanamadı") - .2, z), PEM); t > z and yaz(f.h, 180, 100, "OKSİJEN BİTTİ Mİ?", (168, 226, 255), 40, True, k=3)


@B
def s2(f, t, d, k): g = k("Onu") - .1; a = f.a; a[:] = damar_zemin(1.); akis(a, t); [o2(a, (i * 47 + t * 90) % 400 - 20, 250 + (i * 37) % 140) for i in range(12)]; t > g and [co2(a, (i * 61 + t * 80) % 420 - 30, 262 + (i * 53) % 120) for i in range(int(9 * pr(t, g, d - .4)))]; f.kam(t, d, (180, 320, 1.1), (180, 320, 1.4)); t < g and cubuk(f.h, 50, 92, 260, .86, "OKSİJEN HÂLÂ VAR", "#4ab0ff"); f.et("BAŞKA BİR GAZ", 180, 470, 200, 320, ac(t, g + .3), SARI)
@B
def s3(f, t, d, k):
    g = k("Nefes") - .1; a = f.a; a[:] = damar_zemin(.7); akis(a, t, 60, 9, 60); q = pr(t, .3, d)
    for i in range(5): x = 40 + i * 70; P = [(56 + 34 * math.cos(p), 56 + 30 * math.sin(p)) for p in np.arange(0, 6.28, .5)]; koy(a, sekil(spl(P, 3), 22, ramp("#e8a05a"), w=112, h=112), x - 56, 92 + 4 * math.sin(t * 3 + i)); top(a, x, 148, 10, C("#8a3a5a"))
    [co2(a, 40 + (i % 5) * 70 + 6 * math.sin(t * 3 + i), lerp(170, 300, ((t * .5 + i * .17) % 1))) for i in range(10)]; [co2(a, 20 + (i * 71) % 330 + 8 * math.sin(t * 2 + i), 282 + (i * 41) % 80) for i in range(int(18 * q))]
    f.kam(t, d, (180, 220, 1.2), (180, 300, 1.2)); f.et("KARBONDİOKSİT", 180, 470, 180, 230, ac(t, k("karbondioksit") - .2, g), SARI); t > g and cubuk(f.h, 50, 92, 260, .2 + .6 * pr(t, g, d - .3), "KARBONDİOKSİT", "#ffd24a")
@B
def s4(f, t, d, k):
    z = k("alarm") - .3; a = f.a; a[:] = kafa_kesit(0); koy(a, beyin_kesit(0)); [co2(a, 160 + 4 * math.sin(t * 3 + i), 470 - ((t * 70 + i * 40) % 200)) for i in range(5)]; al = t > z and int(t * 6) % 2; top(a, 158, 262, 15 + 3 * math.sin(t * 9), C("#ff3a2a") if al else C("#ffd24a")); al and yumusak(a, np.clip(1 - np.hypot((XX - 158) / 120, (YY - 262) / 120), 0, 1) * .5, C("#ff2a1a"))
    f.kam(t, d, (190, 280, 1.2), (165, 270, 1.8), sars_=(2 * math.sin(t * 50) * (t > z), 0)); f.et("BEYİN SAPI ALICISI", 200, 450, 158, 262, ac(t, .4, z), SARI); cubuk(f.h, 50, 92, 260, .5 + .5 * pr(t, .3, z), "KARBONDİOKSİT", "#ff5a4a" if t > z else "#ffd24a"); t > z and yaz(f.h, 180, 440, "ALARM!", (255, 120, 100), 56, True, k=3)


@B
def s5(f, t, d, k): a = f.a; a[:] = (karanlik() * .8).astype(np.uint8); w = max(0, math.sin(t * 5)) ** 3; koy(a, akciger(6)); diyafram(a, 446 + 22 * w); w > .4 and yumusak(a, np.clip(1 - np.abs(YY - 460) / 50, 0, 1) * .4, C("#ff3a2a")); boyar(a, lambda e: [okk(e, 110 + i * 70, 500 + 14 * w, 90, 40) for i in range(3)]); boyar(a, lambda e: e.rectangle([160, 168, 200, 182], fill=C("#d83a4a"), outline=INK, width=3)); f.kam(t, d, (180, 340, 1.05), (180, 390, 1.35), sars_=(0, 5 * w)); f.et("DİYAFRAM ÇEKİYOR", 180, 150, 180, 440, ac(t, .4, k("Göğsünde")), PEM); f.et("ZORLANMA", 180, 150, 180, 320, ac(t, k("Göğsünde")), TUR)
@B
def s6(f, t, d, k):
    g = k("ağzın") - .2; a = f.a
    if t < g: tutan(a, 1, t); f.kam(t, g, (180, 210, 1.7), (180, 210, 1.9))
    else: a[:] = avlu(); q = t - g; adam(a, "bagir" if q < 1.6 else "rahat", dy=4 * math.sin(q * 5)); [co2(a, 180 + (i - 5) * 26 * u, 246 + 60 * u - 160 * u * u) for i in range(11) for u in [(q * .7 + i / 11) % 1]]; q > 1 and [o2(a, 180 + (i - 4) * 30 * (1 - u), 60 + 180 * u) for i in range(9) for u in [(q * .8 + i / 9) % 1]]; f.kam(q, d - g, (180, 240, 1.7), (180, 280, 1.1)); f.et("GAZ DIŞARI", 90, 440, 150, 270, ac(t, g + .4), SARI)


@B
def s7(f, t, d, k):
    g = k("Alarm") - .1; a = f.a; w = math.sin(t * 13); a[:] = deniz(); adam(a, "bagir" if w > 0 else "endise", dy=5 * w); m = YY > 470 + 7 * np.sin(XX / 24 + t * 3); yumusak(a, m * .72, C("#2a90cc")); [yumusak(a, np.clip(1 - np.hypot((XX - 180) / 40, (YY - 262 - 30 * u) / 26), 0, 1) * .5 * (1 - u), (255, 255, 255)) for u in [(t * 2.1) % 1]]; t < g and carpi(a, 180, 250, 70); f.kam(t, d, (180, 300, 1.0), (180, 260, 1.25)); f.et("HIZLI SOLUMA", 180, 440, 180, 250, ac(t, .5, g), PEM)
    if t > g: q = pr(t, g, d - .3); cubuk(f.h, 40, 92, 280, .15 + .3 * q, "ALARM GECİKTİ", "#ffd24a"); cubuk(f.h, 40, 142, 280, .8 - .7 * q, "OKSİJEN", "#4ab0ff")
@B
def s8(f, t, d, k): z = k("bayılabilir") - .3; a = f.a; a[:] = su_alti(); balik(a, (t * 40) % 440 - 40, 150); balik(a, 400 - (t * 30) % 460, 470, "#ff7a8a", -1); q = ease((t - z) / 1.); s = tam_boy("sakin" if t < z else "baygin", round(math.sin(t * 5) * 2) / 2 if t < z else 0); s = don(s, -34 * q); koy(a, s, 180 - s.shape[1] / 2, 150 - (s.shape[0] - 310) / 2 + 60 * q + 5 * math.sin(t * 2)); yumusak(a, np.full((H, W), .22), C("#1a6ab0")); baloncuk(a, t, 180, 230, 7 if t < z else 3); f.kam(t, d, (180, 300, 1.05), (180, 330, 1.3)); f.et("UYARI YOK", 180, 130, 180, 240, ac(t, .5, z), SARI); f.et("BAYILDI", 180, 130, 180, 280, ac(t, z + .3, k("asla")), PEM); f.uyari("YALNIZ DALMA", t > k("asla") - .2)


@B
def s9(f, t, d, k): from bolum05 import oda; g = k("hemen"); a = f.a; a[:] = oda(); ust(a, sekil(spl([(50, 330), (310, 330), (330, 420), (330, 660), (30, 660), (30, 420)], 6), 40, ramp("#a8483a"))); w = math.sin(t * 7); adam(a, "endise" if w < 0 else "saskin", "agiz", dy=5 * w + 20); f.kam(t, d, (180, 290, 1.0), (180, 250, 1.3), sars_=sars(t - g, 6)); f.et("NEFES YETMİYOR", 180, 440, 200, 340, ac(t, .5, g), TUR); f.uyari("112'Yİ ARA", t > g)


def sonraki(a): from bolum24 import hik; hik(a, .1)
@B
def s10(f, t, d, k): siradaki(f, t, d, k, sonraki, "HIÇKIRIK")


SES = [(1, .3, "nefes", 1), (1, "Oksijeni", "pit", 1), (2, "Hayır", "pit", 1), (2, "Onu", "agir", .6), (3, "karbondioksit", "fokur", .8), (4, "alarm", "elektrik", .9), (5, .5, "kopus", .4), (5, 2, "kopus", .4), (6, "ağzın", "nefes", 1.2), (7, .2, "soluk", 1), (7, "Alarm", "pit", 1), (8, .3, "fokur", 1), (8, "bayılabilir", "agir", .9), (9, .3, "soluk", .8), (9, "hemen", "agir", .8)]
FON = [(1, 1, "kus", 1), (6, 6, "kus", 1), (2, 5, "ugultu", .9), (3, 5, "kalp", 1.1), (7, 7, "deniz", 1), (8, 8, "su", 1.6), (9, 9, "ates", .5), (10, 10, "mutfak", 1)]
if __name__ == "__main__": B.calis(SES, FON)
