from sahne import *
from bolum01 import holo
B = Bolum(3, son={9: 1.0})
JX0, JX1, JY0, JY1, JC = 40, 330, 210, 430, 320


@FC(2)
def lab():
    a = np.zeros((H, W, 3), np.uint8); a[:] = boya(.55 - YY / 1300 + .04 * ((XX.astype(int) % 40 == 0) | (YY.astype(int) % 40 == 0)), ramp("#3a5a78")); ust(a, sekil([(-20, 430), (380, 430), (380, 700), (-20, 700)], 12, ramp("#8a94a4")))
    for x in (60, 180, 300): yumusak(a, np.clip(1 - np.hypot((XX - x) / 90, (YY - 20) / 150), 0, 1) * .6, (255, 250, 220)); boyar(a, lambda d: d.rectangle([x - 34, 8, x + 34, 18], fill=(255, 255, 240), outline=INK))
    return a
def yaricap(x, delik, bosluk):
    """delik ucu x oranı 0..1; bosluk 0..1"""
    u = (x - JX0) / (JX1 - JX0); r = np.where(u < delik, 5., 0.); return r + np.where(u < delik, bosluk * 82 * np.exp(-((u - .42) / .2) ** 2) + bosluk * 14, 0)
def jel(a, delik=0., bosluk=0., catlak=0., t=0, renk="#e8b86a", izgara=False, zemin=True, kal=1., op=.72):
    if zemin: a[:] = lab()
    m = (XX > JX0) & (XX < JX1) & (YY > JY0) & (YY < JY1); I = .62 + .1 * np.sin(XX / 37 + YY / 51) - (YY - JY0) / 700; q = boya(I, ramp(renk)); a[m] = (a[m] * (1 - op) + q[m] * op).astype(np.uint8)
    r = yaricap(XX[0], delik, bosluk)[None] * kal; dy = np.abs(YY - JC)
    if izgara:   # yer değiştiren çizgi ağı
        for y0 in range(JY0 + 10, JY1, 18):
            s = np.sign(y0 - JC) or 1; yy = JC + s * np.sqrt((y0 - JC) ** 2 + r[0] ** 2 * .8 + .01); yy = np.minimum(np.maximum(yy, JY0 + 2), JY1 - 2); boyar(a, lambda d: d.line([(x, yy[x]) for x in range(JX0 + 2, JX1 - 1, 4)], fill=mix(C(renk), INK, .45), width=2))
    h = m & (dy < r); a[h] = boya(.12 + .5 * (dy / np.maximum(r, 1)) ** 3, ramp(renk))[h]; e = h & ~binary_erosion(h, iterations=2); a[e] = (255, 250, 225)
    if catlak > 0:
        g = np.random.default_rng(6)
        for i in range(26):
            x = JX0 + (JX1 - JX0) * g.uniform(.12, .75); l = catlak * 70 * math.exp(-(((x - JX0) / 290 - .42) / .2) ** 2) * g.uniform(.5, 1) + 4; s = 1 if i % 2 else -1; p = [(x, JC + s * 4), (x + g.uniform(-9, 9), JC + s * l * .5), (x + g.uniform(-14, 14), JC + s * l)]; boyar(a, lambda d: (d.line(p, fill=mix(C(renk), INK, .6), width=3), d.line([(u + 1, v) for u, v in p], fill=(255, 250, 225), width=1)))
    boyar(a, lambda d: (d.rectangle([JX0, JY0, JX1, JY1], outline=INK, width=2), d.line([JX0 + 3, JY0 + 3, JX1 - 3, JY0 + 3], fill=(255, 255, 245), width=2), d.line([JX0 + 3, JY0 + 3, JX0 + 3, JY1 - 3], fill=(255, 255, 245), width=2), d.polygon([(JX0 + 16, JY0 + 10), (JX0 + 30, JY0 + 10), (JX0 + 14, JY0 + 120), (JX0 + 10, JY0 + 120)], fill=mix(C(renk), (255, 255, 255), .55))))
@FC(2)
def kursun(): return sekil(spl([(2, 4), (26, 3), (40, 8), (46, 12), (40, 16), (26, 21), (2, 20), (1, 12)], 6), 10, ramp("#c8803a"), [([(10, 2), (10, 22)], 1.5, 2)], w=48, h=25, blur=1)
def kur(a, x, y=JC, t=0, iz_=True):
    if iz_: boyar(a, lambda d: [d.line([x - 34 - i * 14, y - 8 + i * 5, x - 70 - i * 22, y - 8 + i * 5], fill=(255, 255, 255), width=2) for i in range(4)])
    s = kursun(); koy(a, s, x - 24, y - 12)


@B
def s1(f, t, d, k):
    a = f.a; b = lab().copy(); koy(b, beden_poz("asagi", "asagi", "#cfe4ee"), 0, -60); koy(b, kafa("bak"), 0, -60 + math.sin(t * 3)); a[:] = b; a[400:] = lab()[400:] if False else a[400:]; ust(a, sekil([(-20, 430), (380, 430), (380, 700), (-20, 700)], 12, ramp("#8a94a4"))); jel(a, zemin=False, op=.9)
    f.kam(t, d, (180, 270, 1.05), (180, 320, 1.2), .8); f.et("BALİSTİK JEL", 180, 455, 200, 380, ac(t, k("balistik")), SARI)


@B
def s2(f, t, d, k):
    g = .7; u = pr(t, g, g + 1.8); jel(f.a, delik=u * .97, t=t); x = lerp(-60, JX0, ease(t / g)) if t < g else lerp(JX0, JX1 - 10, u); kur(f.a, x, t=t, iz_=t < g)
    if 0 < t - g < .35: yildiz(f.a, JX0, JC, 20 + (t - g) * 120)
    f.cam = (lerp(110, 200, ease((t - g) / 2)), JC, 1.7 - .55 * ease((t - g) / 2), *sars(t - g, 8)); f.saat("ÇOK AĞIR ÇEKİM", t); f.et("EZİLEN YOL", 180, 160, 130, JC - 4, ac(t, k("ezer"), k("Arkasında")), PEM); f.et("KALICI DELİK", 180, 160, 170, JC, ac(t, k("kalıcı")), SARI)


@B
def s3(f, t, d, k):
    g = k("Delik"); q = eout((t - g) / 1.3); jel(f.a, .97, q, t=t); o = 1 + .02 * math.sin(t * 20) * q
    if t > g: boyar(f.a, lambda e: [okk(e, 162, JC + s_ * (40 + 60 * q), 90 * s_, 34) for s_ in (-1, 1)])
    f.cam = (170, JC, lerp(1.45, 1.12, q) * o, *sars(t - g, 12)); f.saat("0,002 SN", t); f.et("GEÇİCİ BOŞLUK", 180, 150, 162, JC - 60, ac(t, k("genişler")), SARI)


@B
def s4(f, t, d, k):
    g = k("Jel") - .2; q = 1 - ease((t - g) / .7); w = .18 * math.sin((t - g) * 11) * math.exp(-(t - g) * 2) if t > g else 0; jel(f.a, .97, max(0, q + w), 1 - q); f.kam(t, d, (170, JC, 1.1), (165, JC, 1.7)); f.saat("0,01 SN", t); f.et("SANİYENİN YÜZDE BİRİ", 180, 150, 162, JC - 70, ac(t, .5, g)); f.et("GERİYE KALAN YIRTIK", 180, 150, 162, JC - 24, ac(t, k("geriye")), PEM)


def doku(f, t, d, k, renk, ad, geri):
    g = .7; q = math.sin(min(1, max(0, (t - g) / 1.1)) * math.pi) if geri else eout((t - g) / .4) * (1 - .55 * ease((t - g - .5) / .6)); w = .10 * math.sin((t - g - 1.1) * 13) * math.exp(-(t - g - 1.1) * 2.5) if geri and t > g + 1.1 else 0; jel(f.a, .97 if t > g else 0, max(0, q * .8 + w), 0 if geri else pr(t, g + .15, g + .5) * 1.3, renk=renk, izgara=True)
    if .3 < t < g + .3: kur(f.a, lerp(-60, 400, (t - .3) / .7))
    f.kam(t, d, (170, JC, 1.1), (170, JC, 1.35), sars_=sars(t - g, 6)); yaz(f.h, 180, 150, ad, (255, 255, 255), 48, True, k=3)
@B
def s5(f, t, d, k): doku(f, t, d, k, "#d04a50", "KAS", True); f.et("YERİNE DÖNER", 180, 450, 170, JC + 20, ac(t, k("çoğu")), YESL)
@B
def s6(f, t, d, k): doku(f, t, d, k, "#8a3a2c", "KARACİĞER", False); f.et("ÇATLAR", 180, 450, 170, JC + 40, ac(t, k("çatlatabilir")), PEM)


@B
def s7(f, t, d, k):
    g = k("kırar") - .5; a = f.a; a[:] = kemik_zemin(); q = t - g
    if q < 0: kemik_yatay(a, 0, 0); a[KY - 36:KY + 36, 170:191] = a[KY - 36:KY + 36, 60:81]; kur(a, 150, lerp(-40, KY - 50, ease(t / g))) if False else koy(a, don(kursun(), -90), 168, lerp(-60, KY - 84, (t / g) ** 1.5))
    else:
        kemik_yatay(a, 10 * eout(q), 6 + 26 * eout(q)); r = np.random.default_rng(3)
        for i in range(22): an = r.uniform(0, 6.28); v = r.uniform(30, 110); u = eout(q / 1.2); s = don(sekil(spl([(2, 3), (10, 1), (13, 8), (5, 12)]), 4, KEMIK, w=15, h=14, blur=.6), i * 40 + u * 200); koy(a, s, 172 + math.cos(an) * v * u, KY - 7 + math.sin(an) * v * .8 * u)
        q < .3 and yildiz(a, 180, KY, 30 + q * 160)
    f.kam(t, d, (180, KY, 1.15), (180, KY, 1.35), sars_=sars(q, 12)); f.et("KEMİK PARÇALARI", 180, 150, 210, KY - 44, ac(t, k("Kopan")), SARI)


@B
def s8(f, t, d, k):
    a = f.a; a[:] = holo(); g = k("En"); q = pr(t, g, d); r = 60 * q; yumusak(a, np.clip(1.3 - np.hypot((XX - 200) / (r + 1), (YY - 460) / (r * 1.2 + 1)), 0, 1) * .85 * (q > 0) * pmask(spl(GOVDE)), C("#e01a30"))
    for i in range(10): u = (t * .8 + i / 10) % 1; q > 0 and top(a, 200 + math.cos(i * 2.4) * u * r, 460 + math.sin(i * 2.4) * u * r * 1.1, 4, RK)
    if t < g: yuzkart(f.h, "bak", 12, 92); yaz(f.h, 66, 212, "FİLM", (255, 255, 255), 32, True); boyar(f.h, lambda e: (e.line([14, 94, 112, 208], fill=C("#e02a3a"), width=7), e.line([112, 94, 14, 208], fill=C("#e02a3a"), width=7))) if t > k("gerçek") else None
    f.kam(t, d, (180, 330, 1.05), (195, 430, 1.4)); f.et("İÇ KANAMA", 180, 150, 200, 450, ac(t, k("içeride")), PEM)


@B
def s9(f, t, d, k):
    a = f.a; a[:] = gece(); g2 = k("Yaralanma")
    for x in range(-10, 370, 30): y = 150 + 26 * math.sin((x + 10) / 360 * math.pi); top(a, x, y, 5, [C("#ffd24a"), C("#ff6a5a"), C("#6ad0ff")][x // 30 % 3])
    u = pr(t, .3, k("geri") + .3); x, y = lerp(24, 336, u), 330 - 1300 * u * (1 - u) + 20 * u; an = math.degrees(math.atan2(-(1300 * (1 - 2 * u) - 20), 312)); s = don(kursun(), -an); u < 1 and koy(a, s, x - s.shape[1] / 2, y - s.shape[0] / 2); boyar(a, lambda e: [e.ellipse([lerp(24, 336, v) - 2, 330 - 1300 * v * (1 - v) + 20 * v - 2, lerp(24, 336, v) + 2, 330 - 1300 * v * (1 - v) + 20 * v + 2], fill=(255, 255, 255)) for v in np.arange(0, u, .06)])
    adam(a, "saskin" if t < g2 else "endise", dy=math.sin(t * 4))
    f.kam(t, d, (180, 280, 1.02), (180, 260, 1.15), sars_=sars(t - g2, 6)); f.et("GERİ DÜŞER", 180, 440, 330, 250, ac(t, k("geri"), k("can"))); f.uyari("HAVAYA ATEŞ ETME", k("can") < t < g2); f.uyari("112'Yİ ARA", t > g2)


def sonraki(a): from bolum04 import kollu; a[:] = kollu(1, 1)
@B
def s10(f, t, d, k): siradaki(f, t, d, k, sonraki, "GÜNEŞ KREMİ")


SES = [(1, "balistik", "pit", 1), (2, .1, "vus", 1), (2, .7, "darbe", 1), (2, "kalıcı", "pit", 1), (3, "Delik", "agir", 1.2), (4, "Jel", "fokur", 1), (4, "geriye", "kopus", .6), (5, .65, "darbe", .5), (5, "çoğu", "pit", 1), (6, .65, "darbe", .5), (6, .8, "kemik", .8), (7, "kırar", "kemik", 1, -.5), (7, "kırar", "darbe", .7, -.5), (8, "içeride", "agir", .8), (9, .3, "silah", .5), (9, "can", "agir", .7), (9, "Yaralanma", "pit", 1)]
FON = [(1, 7, "ugultu", 1), (8, 8, "kalp", 1), (9, 9, "gece", 1), (10, 10, "kus", 1)]
if __name__ == "__main__": B.calis(SES, FON)
