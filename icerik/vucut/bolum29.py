from sahne import *
B = Bolum(29, bas={1: .8})
def omuz(a, q=0., t=0, kas=1., bag=0., kol=0., bg=None, sinir_=0.):
    """önden sağ omuz kesiti; q: top kemiğin yuvadan çıkışı 0..1; kol: yana açılma derecesi"""
    a[:] = avlu() if bg is None else bg; hx, hy = 214 - 62 * q, 250 + 74 * q; an = math.radians(12 + kol); dx, dy = math.sin(an), math.cos(an); ux, uy = hx + 300 * dx, hy + 300 * dy
    ust(a, sekil(spl([(-40, 130), (60, 120), (180, 150), (252 - 6 * q, 176 + 14 * q), (290 - 30 * q, 230), (296 + 90 * dx - 50 * q, 330), (330 * dx + 236 - 40 * q, 690), (330 * dx + 100 - 40 * q, 690), (168, 440), (160, 690), (-40, 690)], 8), 60, TEN)); ust(a, sekil(spl([(-40, 156), (60, 148), (170, 176), (236, 198), (266 - 26 * q, 246), (268 + 90 * dx - 50 * q, 340), (330 * dx + 210 - 40 * q, 690), (330 * dx + 126 - 40 * q, 690), (150, 420), (130, 690), (-40, 690)], 8), 40, ramp("#c8485a")))
    [ust(a, uzuv([(-20, 330 + i * 70), (60, 322 + i * 70), (112, 360 + i * 70)], [13, 13, 11], KEMIK)) for i in range(4)]; ust(a, sekil(spl([(60, 236), (130, 214), (168, 226), (176, 262), (168, 300), (140, 330), (108, 450), (84, 440), (66, 330)]), 24, ramp("#e8d8b0"))); ust(a, uzuv([(-20, 214), (60, 188), (130, 196), (196, 184)], [13, 13, 12, 13], KEMIK)); ust(a, sekil(spl([(168, 216), (180, 226), (176, 262), (182, 294), (168, 304), (158, 260)]), 9, ramp("#7ac0e0")))
    if sinir_: Y = yolu([(20, 160), (100, 250), (168, 340), (200, 420), (ux - 50, uy)]); cizgi(a, Y, C("#ffd24a"), 6)
    if bag < .5: [cizgi(a, yolu([(172, y), ((172 + hx) / 2 - 6, (y + hy) / 2 + s * 34), (hx - 6, hy + s * 38)]), C("#f0c0b8"), 9) for y, s in ((214, -1), (304, 1))]
    else: [cizgi(a, yolu([(x, y), (x + w * 14, y + 8 * math.sin(t * 6 + j)), (x + w * 26, y + 6 * j - 6)]), C("#f0c0b8"), 5) for x, y, w in ((172, 214, 1), (172, 304, 1), (hx + 8, hy - 40, 1)) for j in range(3)]
    ust(a, uzuv([(hx + 12 * dx, hy + 12 * dy), (hx + 90 * dx, hy + 90 * dy), (ux, uy)], [32, 23, 22], KEMIK)); top(a, hx, hy, 42, C("#f4e6c4")); boyar(a, lambda e: e.arc([hx - 42, hy - 42, hx + 42, hy + 42], 110, 260, fill=C("#8ac8e0"), width=7))
    if kas < 1: g = .5 + .5 * math.sin(t * 9); [ust(a, uzuv([p, ((p[0] + hx + 60) / 2 + 20, (p[1] + hy) / 2 - 20), (hx + 60 * dx + 18, hy + 70)], [8, 15 + 5 * g, 8], ramp("#e8303a"))) for p in ((186, 186),)]
    return hx, hy


@B
def s1(f, t, d, k):
    g = .7; z = k("Omzu") - .1; h = k("Kol") - .2; a = f.a
    if t < z: a[:] = avlu(); q = ease(t / g) ** 2; s = tam_boy("saskin" if t < g else "sik", 0); s = don(s, -80 * q); koy(a, s, 180 - s.shape[1] / 2, lerp(60, 560, q) - s.shape[0] * (.5 + .1 * q) + (190 if q < .01 else 190 * (1 - q))); 0 < t - g < .4 and yildiz(a, 280, 540, 40 + (t - g) * 180); f.kam(t, z, (180, 320, 1.0), (200, 420, 1.35), sars_=sars(t - g, 15))
    elif t < h: a[:] = avlu(); adam(a, "sik"); m = np.zeros((H, W), bool); yumusak(a, np.clip(1.2 - np.hypot((XX - 290) / 40, (YY - 330) / 50), 0, 1) * .5, C("#ff2a2a")); ust(a, sekil([(258, 300), (292, 304), (300, 324), (300, 372), (282, 380), (262, 330)], 12, TEN)); f.kam(t - z, h - z, (180, 280, 1.0), (240, 300, 1.7), .3); f.et("KÖŞELİ OMUZ", 90, 440, 294, 312, ac(t, z + .2), TUR)
    else: omuz(a, 1, t, bag=1); f.kam(t - h, d - h, (180, 300, 1.0), (180, 300, 1.35), .3); f.et("YUVADAN ÇIKTI", 180, 460, 152, 324, ac(t, h + .3), PEM)


@B
def s2(f, t, d, k): w = math.sin(t * 2.6); omuz(f.a, 0, t, kol=34 + 44 * w); f.kam(t, d, (180, 330, 1.0), (190, 300, 1.2)); f.et("EN HAREKETLİ EKLEM", 180, 130, 214, 250, ac(t, .4, k("bedeli")), YESL); f.et("AMA GEVŞEK", 180, 130, 214, 250, ac(t, k("bedeli") - .1), PEM)
@B
def s3(f, t, d, k):
    g = k("Onu") - .1; omuz(f.a, 0, t, kol=6 * math.sin(t * 2)); a = f.a
    if t < g: s = np.zeros((70, 200, 4), np.uint8); boyar(a, lambda e: e.rounded_rectangle([20, 372, 340, 472], 12, fill=C("#26204a"), outline=(255, 255, 255), width=3)); top(a, 120, 412, 32, C("#f4e6c4")); ust(a, sekil(spl([(84, 442), (156, 442), (146, 456), (94, 456)], 4), 7, ramp("#7ac0e0"))); yaz(a, 180, 404, "BÜYÜK TOP,", (255, 255, 255), 28); yaz(a, 180, 432, "SIĞ TABAK", (255, 226, 110), 28)
    f.kam(t, d, (190, 300, 1.05), (200, 270, 1.6) if t > g + 9 else (190, 330, 1.2)); f.et("YUVA", 90, 130, 170, 260, ac(t, k("küçük") - .1, g), MAV); f.et("BAĞ TUTAR", 180, 130, 196, 212, ac(t, k("bağlar") - .1), SARI)
@B
def s4(f, t, d, k): z = k("kayar") - .3; q = eout((t - z) / .25); omuz(f.a, q * .55 + .45 * ease((t - k("Çoğunlukla") + .2) / .5) if t > z else 0, t, kol=lerp(0, 74, ease(t / z)) - 20 * q, bag=0); boyar(f.a, lambda e: t < z and okk(e, 300, 300 + 5 * math.sin(t * 9), -50, 60)); 0 < t - z < .35 and yildiz(f.a, 190, 280, 46 + (t - z) * 160); f.kam(t, d, (190, 320, 1.0), (180, 300, 1.4), sars_=sars(t - z, 14)); f.et("KOL ZORLANDI", 100, 130, 250, 300, ac(t, .2, z), SARI); f.et("TOP KAYDI", 100, 130, 180, 290, ac(t, z + .1, k("Çoğunlukla")), PEM); f.et("ÖNE DOĞRU", 100, 130, 152, 324, ac(t, k("Çoğunlukla")), PEM)
@B
def s5(f, t, d, k): g = k("Kaslar") - .1; z = k("yırtılabilir") - .5; omuz(f.a, 1, t, kas=0 if t > g else 1, bag=float(t > z)); a = f.a; 0 < t - z < .3 and yildiz(a, 172, 260, 40); z < t < g and damlalar(a, t * .6, 14, lambda i, u: (174 + math.cos(i * 2.4) * 50 * u, 260 + math.sin(i * 2.4) * 50 * u), "#e01a30", 4.5); f.kam(t, d, (175, 270, 1.6), (190, 300, 1.2), sars_=sars(t - z, 8)); f.et("BAĞ YIRTILDI", 90, 130, 172, 216, ac(t, z + .1, g), PEM); f.et("KAS KİLİTLEDİ", 180, 470, 214, 260, ac(t, g + .2), TUR)
@B
def s6(f, t, d, k): z = k("ezilirse") - .3; omuz(f.a, 1, t, bag=1, sinir_=1); a = f.a; Y = yolu([(20, 160), (100, 250), (168, 340), (200, 420), (230, 620)]); u = (t * .9) % 1.1; nabiz(a, Y, u if t < z else min(u, .46), C("#ff4a3a"), 9); t > z and (yildiz(a, 152, 330, 24 + 5 * math.sin(t * 12), n=9, w=3), yumusak(a, np.clip(1.2 - np.hypot((XX - 236) / 60, (YY - 520) / 110), 0, 1) * .6, C("#6a7aa8"))); f.kam(t, d, (180, 320, 1.3), (190, 380, 1.15)); f.et("SİNİR", 90, 130, 100, 250, ac(t, .3, z), SARI); f.et("EZİLDİ", 90, 130, 152, 330, ac(t, z + .1, k("uyuşma") - .1), PEM); f.et("KOL UYUŞUR", 180, 150, 236, 480, ac(t, k("uyuşma") - .1), MAV)
@B
def s7(f, t, d, k): g = k("Siniri") - .1; a = f.a; omuz(a, 1 - .2 * abs(math.sin(t * 4)), t, bag=1, sinir_=1); s = el_yan(.6); koy(a, s, 180 + 14 * math.sin(t * 8), 10); carpi(a, 190, 300, 78); f.kam(t, d, (185, 310, 1.0), (185, 310, 1.25), sars_=sars(t - g, 7)); yaz(f.h, 180, 96, "FİLM DEĞİL!", (255, 226, 80), 56, True, k=3) if t < g else None; f.et("DAMAR VE SİNİR KOPAR", 180, 470, 150, 330, ac(t, g + .2), PEM)
@B
def s8(f, t, d, k):
    g = k("eşarpla") - .4; a = f.a; a[:] = avlu(); q = ease((t - g) / .8); adam(a, "sik" if t < g else "endise", "ileri")
    if q > 0: es = sekil(spl([(330, 400), (330, 500), (250, 508), (206, 486), (214, 452), (270, 440)], 5), 22, ramp("#4a9ac8"), [([(230, 470), (320, 480)], 4, 4)]); ust(a, uzuv([(218, 462), (190, 380), (150, 282)], [9, 9, 8], ramp("#4a9ac8"))); ust(a, uzuv([(322, 420), (280, 340), (218, 280)], [9, 9, 8], ramp("#4a9ac8"))); koy(a, es, 0, lerp(200, 0, q))
    f.kam(t, d, (190, 310, 1.0), (200, 335, 1.15)); f.et("KOLU OYNATMA", 90, 130, 300, 400, ac(t, .3, g), PEM); f.et("EŞARPLA AS", 100, 130, 250, 480, ac(t, g + .4), YESL)
@B
def s9(f, t, d, k): g = k("hastaneye") - .3; h = k("Omzu") - .1; q = ease((t - h) / 1.5) if t > h else 0; omuz(f.a, 1 - q, t, bag=0 if q > .5 else 1); tabela(f.a, 270, 150); f.kam(t, d, (180, 310, 1.0), (190, 300, 1.2)); t < h and f.uyari("HASTANEYE GİT", t > g); f.et("GÜVENLE YERİNE KONUR", 180, 470, 210, 256, ac(t, h + .8), YESL)


def sonraki(a): from bolum30 import merdiven; merdiven(a, 0)
@B
def s10(f, t, d, k): siradaki(f, t, d, k, sonraki, "KAS AĞRISI")


SES = [(1, .7, "dusme", 1.1), (1, .75, "kemik", .8), (1, "Kol", "pit", 1), (2, .3, "vus", 1), (2, "bedeli", "agir", .6), (3, "küçük", "pit", 1), (3, "bağlar", "pit", 1), (4, "kayar", "kemik", 1.1, -.3), (5, "yırtılabilir", "kopus", 1, -.4), (5, "Kaslar", "kopus", .4), (6, "ezilirse", "elektrik", .8), (7, .3, "pit", 1), (7, "Siniri", "agir", .8), (8, "eşarpla", "kumas", .9), (9, "hastaneye", "agir", .7), (9, "Omzu", "kemik", .5)]
FON = [(1, 1, "kus", 1), (2, 6, "ugultu", .9), (7, 9, "kus", .7), (10, 10, "kus", 1)]
if __name__ == "__main__": B.calis(SES, FON)
