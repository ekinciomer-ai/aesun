"""Bölüm 1: Sopa vurunca neden iki çizgi çıkar?  python3 bolum01.py [kare t1,t2,..|video cikti.mp4]"""
import sys, json, subprocess
from parca import *
K_ = (1, 2, 3)
METIN = ["Sopa koluna bir kez vurdu. Ama kolunda iki çizgi çıktı. Neden?",
 "Çarpma anında sopa deriyi çukurlaştırır. Tam altındaki kan, iki yana itilir.",
 "Sopanın iki kenarında doku aşırı gerilir ve küçük damarlar yırtılır. Ortadakiler ise çoğunlukla sağlam kalır.",
 "Acı beyne iki dalga hâlinde ulaşır. Önce keskin ve hızlı olan gelir. Hemen ardından, yavaş yavaş zonklayan ikinci acı.",
 "Yırtılan damarlardan kan dokuya sızar. Bu yüzden orta soluk, iki yan kırmızı kalır. Adli tıpta buna, tren rayı morluğu denir.",
 "Dakikalar içinde alarm hücreleri histamin salar. Damarlardan sıvı sızar ve kolun şişer.",
 "Bir iki gün içinde çizgiler morarır. Sonra temizlikçi hücreler gelir ve sızan kanı yutar.",
 "Parçalanan kan önce yeşile, sonra sarıya döner. Çoğu morluk, yaklaşık iki haftada kaybolur.",
 "Ama kolunu oynatamıyorsan ya da ağrın gittikçe artıyorsa, bekleme. Doktora git.",
 "Peki, kırılan bir kemik kendini nasıl onarır? Sıradaki videoda."]
try: ZAM = json.load(open(D + "/ses01.json"))   # her satır: {"sure":sn, "kelime":[bas,...]}
except Exception: ZAM = [{"sure": len(m) / 15.5, "kelime": [len(" ".join(m.split()[:i])) / 15.5 for i in range(len(m.split()))]} for m in METIN]
BAS_PAY = [1.55] + [.12] * 9; SON_PAY = [.3] * 9 + [1.1]
SURE = [a + z["sure"] + b for a, z, b in zip(BAS_PAY, ZAM, SON_PAY)]; BASLA = [sum(SURE[:i]) for i in range(11)]; TOPLAM = BASLA[-1]
KAN = kan_yer(); RK = C("#cc1630"); MOR = C("#6a2a9a"); YES = C("#5a8a34"); SARI = C("#d8b02a"); SS = 170


def kz(i, kel, n=0):
    """i. satırdaki kelimenin sahne içi zamanı"""
    w = METIN[i].split(); j = [k for k, x in enumerate(w) if x.lower().startswith(kel.lower())][n]; return BAS_PAY[i] + ZAM[i]["kelime"][j]


class Kare:
    """dünya + kamera + HUD"""
    def __init__(s): s.a = np.zeros((H, W, 3), np.uint8); s.h = np.zeros((H, W, 3), np.uint8); s.h[:] = K_; s.cam = (180, 320, 1, 0, 0); s.flas = 0
    def e(s, x, y):
        cx, cy, z, dx, dy = s.cam; w, h = W / z, H / z; x0 = min(W - w, max(0, cx - w / 2 + dx)); y0 = min(H - h, max(0, cy - h / 2 + dy)); return (x - x0) * z, (y - y0) * z
    def et(s, m, x, y, hx, hy, p, r=(255, 255, 255)): hx, hy = s.e(hx, hy); etiket(s.h, m, x, y, hx, hy, p, r)
    def bitir(s):
        o = kamera(s.a, *s.cam); m = (s.h != K_).any(2)
        if m.any(): m3 = m.repeat(3, 0).repeat(3, 1); o[m3] = s.h.repeat(3, 0).repeat(3, 1)[m3]
        return np.full_like(o, 255) if s.flas else o


def sars(t, g): return (g * math.sin(t * 71) * math.exp(-t * 6), g * math.cos(t * 57) * math.exp(-t * 6)) if t >= 0 else (0, 0)
def kemal(a, ifade, dx=0, dy=0): koy(a, beden(), 0, dy * .4); koy(a, kafa(ifade), dx, dy)
KOLM = pmask(spl(KOL))
def kucuk_iz(a, renk, kuv=1, sol=1): iz(a, KOLM, 392, 7, 1.8, kuv, renk, sol, cx=294, l=44)
def fb(h, s, p, x=180, y=140, r=(255, 226, 110)):
    if p > 0: yaz(h, x, y - int(6 * (1 - eout(p))), s, r, 48, True, k=3)


def s1(f, t, d):
    hit = .62; t2 = kz(0, "Ama") - .12
    if t < t2:
        a = f.a; a[:] = avlu(); q = t - hit; if_ = "bak" if q < 0 else "saskin" if q < .14 else "sik" if q < .55 else "bagir"
        kemal(a, if_, *(sars(q, 7) if q > 0 else (0, 0)))
        if q > .02: kucuk_iz(a, RK, min(1, q * 1.6), 1)
        def cz(ac, al=1.):
            s = don(sopa(), ac); c = (607 - 170 * math.cos(math.radians(ac)), 296 + 170 * math.sin(math.radians(ac))); koy(a, s, c[0] - s.shape[1] / 2, c[1] - s.shape[0] / 2, al)
        ac = lerp(-62, 17, min(1, max(0, t / hit)) ** 2.4) if q < 0 else 17 if q < .16 else 17 - 70 * eout((q - .16) / .5)
        if q < 0 and t > .3: cz(ac - 9, .3); cz(ac - 4.5, .5)
        if q < .7: cz(ac)
        if 0 <= q < .3:
            im = Image.fromarray(a); dd = ImageDraw.Draw(im); R = 26 + q * 150
            for k in range(11): u = k / 11 * 6.283 + .2; dd.line([294 + R * .5 * math.cos(u), 392 + R * .5 * math.sin(u), 294 + R * math.cos(u), 392 + R * math.sin(u)], fill=(255, 240, 130), width=4)
            a[:] = np.asarray(im)
        f.flas = 0 <= q < .034; z = 1 + .12 * ease(t / .6) + (.16 * eout(q / .2) if q > 0 else 0); f.cam = (lerp(180, 230, ease(t / .7)), lerp(320, 300, ease(t / .7)), z, *sars(q, 14))
        if 0 < q < .6: yaz(f.h, 196, 430, "ŞAK!", (255, 226, 80), 64, k=3)
        if q > .6 and t < t2: balon(f.h, 214, 92, "AAAH!", C("#d8203a"))
        if q > .1: sayac(f.h, "0 SN", t)
    else:
        u = t - t2; b, m = kol_yakin(); f.a[:] = b; iz(f.a, m, 270, 24, 6, eout(u / .5), RK, eout(u / .4)); yk = kz(0, "Neden") - t2; z = 1 + .1 * ease(u / 2) + (3.4 * max(0, (t - d + .5) / .5) ** 2.2 if t > d - .5 else 0)
        f.cam = (190, 262, z, *sars(u, 5)); sayac(f.h, "10 SN", t)
        c2 = kz(0, "iki") - t2
        if u > c2 - .1:
            for k, (x, y) in enumerate(((150, 252), (166, 300))): f.et("%d. ÇİZGİ" % (k + 1), (110, 236)[k], (176, 398)[k], x, y, pr(u, c2 - .1 + k * .25, c2 + .3 + k * .25), C("#ff9aa4"))
        if u > yk: fb(f.h, "NEDEN 2 TANE?", pr(u, yk, yk + .15), y=446)


def kanlar(a, k, p, ofs=0, renk=RK, kal=1., dus=0., al=1.):
    """p: 0 ortada, 1 kenarda; kal: kalan oran"""
    n = int(len(KAN) * kal)
    for i, (x, y, s, x0, g, r) in enumerate(KAN):
        if (i * 37) % len(KAN) >= n: continue
        q = ease((p * 1.5 - g * .5)); X = lerp(x0, x, q) + s * dus * 9 * g; Y = y + dus * 10 * g; c = renk(g) if callable(renk) else renk
        top(a, X, k.ile(X, Y) + ofs, r, c, al)


def s2(f, t, d):
    gir = .15; p = ease((t - gir) / 1.15); der = 50 * p; k = Kesit(der, t=t); f.a[:] = k.ciz(); ky = kz(1, "iki") - .25; q = pr(t, kz(1, "Tam") - .1, ky + .7)
    kanlar(f.a, k, q); s = sopa_kesik(); yy = lerp(60, 250 + 50 - 37, ease(t / (gir + 1.1))); koy(f.a, s, 180 - s.shape[1] / 2 , yy - s.shape[0] / 2)
    if .75 < t < 1.7:
        im = Image.fromarray(f.a); dd = ImageDraw.Draw(im)
        for g in range(3): R = 40 + (t - .75) * 150 - g * 16; R > 30 and dd.arc([180 - R, 300 - R, 180 + R, 300 + R], 20, 160, fill=(255, 250, 240), width=2)
        f.a[:] = np.asarray(im)
    if q > 0:
        im = Image.fromarray(f.a); dd = ImageDraw.Draw(im); o = 5 * math.sin(t * 9)
        for s_ in (-1, 1): x = 180 + s_ * (96 + o); dd.polygon([(x, 330), (x, 318), (x + s_ * 20, 336), (x, 354), (x, 342), (x - s_ * 22, 342), (x - s_ * 22, 330)], fill=(255, 226, 80), outline=INK)
        f.a[:] = np.asarray(im)
    z = 2.4 - 1.4 * eout(t / .45) + .12 * ease((t - .5) / 3); f.cam = (180, 300, z, *sars(t - .9, 5)); sayac(f.h, "0,00 SN" if t < .9 else "0,01 SN", t)
    c = kz(1, "çukur"); f.et("SOPA", 280, 150, 196, yy - 20, pr(t, .35, .8) if t < c else 0, C("#ffd29a")); f.et("DERİ ÇÖKER", 256, 176, 214, k.ile(214, 254), pr(t, c, c + .4) if t < ky else 0)
    f.et("KAN İKİ YANA KAÇAR", 180, 448, 238, 336, pr(t, ky, ky + .5), C("#ff9aa4"))


def yirtik(a, k, p, t):
    if p <= 0: return
    im = Image.fromarray(a); dd = ImageDraw.Draw(im)
    for i, x in enumerate((112, 125, 236, 249)):
        y = k.ile(x, 322 + (i % 2) * 12); g = 7 * p; dd.polygon([(x - 6, y - g), (x + 1, y - g + 4), (x + 6, y - g), (x + 6, y + g), (x - 1, y + g - 4), (x - 6, y + g)], fill=C("#3a0612"))
        for j in range(4): u = (t * 1.9 + j / 4 + i * .3) % 1; an = -1.57 + (j - 1.5) * .8; dd.rectangle([x + math.cos(an) * u * 34 - 2, y + math.sin(an) * u * 28 + u * u * 26 - 2, x + math.cos(an) * u * 34 + 1, y + math.sin(an) * u * 28 + u * u * 26 + 1], fill=RK)
    a[:] = np.asarray(im)


def s3(f, t, d):
    ty = kz(2, "yırtılır") - .35; to = kz(2, "Ortadakiler") - .1; kal = ease((t - to) / .9); der = lerp(50, 5, kal); k = Kesit(der, t=t); f.a[:] = k.ciz(); p = pr(t, ty, ty + .5)
    kanlar(f.a, k, 1, dus=p * .5); yirtik(f.a, k, p if t < to + 1.2 else 0, t)
    s = sopa_kesik(); koy(f.a, s, 180 - s.shape[1] / 2, 263 - s.shape[0] / 2 - 330 * ease((t - to) / 1.0) + (1.2 * math.sin(t * 40) if t < ty else 0))
    if t < ty + .3:   # gerilme çizgileri
        im = Image.fromarray(f.a); dd = ImageDraw.Draw(im)
        for s_ in (-1, 1):
            for j in range(3): y = 268 + j * 22; x = 180 + s_ * (50 + 3 * math.sin(t * 22 + j)); dd.line([(x, y), (x + s_ * 22, y - 5)], fill=(255, 255, 255), width=2)
        f.a[:] = np.asarray(im)
    g = ease(t / .6) * (1 - ease((t - to + .3) / .8)); f.cam = (lerp(180, 236, g), lerp(300, 306, g), 1.12 + .95 * g, *sars(t - ty, 6)); sayac(f.h, "0,1 SN", t)
    f.et("GERİLİR", 250, 150, 238, k.ile(238, 280), pr(t, .5, .9) if t < ty else 0, (255, 226, 110)); f.et("DAMAR YIRTILDI", 180, 450, 249, k.ile(249, 330), pr(t, ty, ty + .4) if t < to else 0, C("#ff9aa4"))
    f.et("ORTA SAĞLAM", 180, 160, 180, k.ile(180, 306), pr(t, to + .8, to + 1.2), C("#9affb0"))


YOL = spl([(294, 392), (292, 352), (274, 318), (232, 298), (196, 286), (181, 262), (180, 210), (180, 158)], 14, False)
def yolda(u): i = min(1, max(0, u)) * (len(YOL) - 1); j = int(i); q = YOL[min(j + 1, len(YOL) - 1)]; return lerp(YOL[j][0], q[0], i - j), lerp(YOL[j][1], q[1], i - j)
@functools.lru_cache(2)
def holo():
    a = karanlik().copy(); a[:] = (a * .6).astype(np.uint8); m = ((XX.astype(int) % 20 == 0) | (YY.astype(int) % 20 == 0)) & ((XX + YY).astype(int) % 2 == 0); a[m] = C("#24407a")
    b = np.zeros((H, W, 4), np.uint8); koy(a, beden("#2f62c8")); koy(a, kafa("sakin", "#2f62c8"))
    im = Image.fromarray(a); d = ImageDraw.Draw(im)
    for y in range(230, 640, 15): d.rounded_rectangle([173, y, 187, y + 10], 3, fill=C("#9cc4ff"), outline=C("#16306a"))
    d.line(YOL, fill=C("#16306a"), width=8, joint="curve"); d.line(YOL, fill=C("#e8c860"), width=4, joint="curve"); a[:] = np.asarray(im); return a
def s4(f, t, d):
    h = kz(3, "Önce"); y = kz(3, "Hemen"); u1 = pr(t, h + .15, h + .65); u2 = pr(t, y - .1, y + 1.9); a = f.a; a[:] = holo()
    v1, v2 = h + .65 < t < h + 1.1, t > y + 1.9 and int(t * 5) % 2; koy(a, beyin(1 if v1 or v2 else 0), 136, 118); N = Image.fromarray(a); dd = ImageDraw.Draw(N)
    R = 12 + 3 * math.sin(t * 12); dd.ellipse([294 - R, 392 - R, 294 + R, 392 + R], outline=C("#ff4a5a"), width=3)
    if v1 or t > y + 1.9: q = (t - h - .65 if v1 else (t - y - 1.9) % .5) ; R = 40 + q * 90; dd.ellipse([180 - R, 144 - R, 180 + R, 144 + R], outline=(255, 226, 80) if v1 else C("#ff5a5a"), width=3)
    a[:] = np.asarray(N)
    for u, c, r in ((u1, C("#fff04a"), 7), (u2, C("#ff3a3a"), 9)):
        if 0 < u < 1:
            for j in range(5): q = yolda(u - j * .035 * (2 if r == 7 else 1)); top(a, *q, max(2, r - j * 1.3), c)
    f.cam = (190, lerp(300, 270, ease(t / d)), 1.02 + .14 * ease(t / d), *(sars(t - h - .65, 6)))
    f.et("HIZLI ACI: KESKİN", 180, 440, 276, 322, pr(t, h, h + .4) if t < y - .1 else 0, (255, 240, 110)); f.et("YAVAŞ ACI: ZONKLAR", 180, 440, 276, 322, pr(t, y, y + .4), C("#ff9a9a")); f.et("BEYİN", 290, 72, 206, 140, pr(t, .3, .7) if t < h else 0, C("#ffb8d0"))
    # yüz penceresi
    ifd = "saskin" if t < h + .6 else "sik" if t < y + 1.3 else "bagir"; s = np.asarray(Image.fromarray(np.concatenate([avlu(), np.full((H, W, 1), 255, np.uint8)], 2))).copy(); koy(s[..., :3], kafa(ifd)); c = olcek(s[66:276, 90:270], .56)
    ox, oy = 12, 92 + int(2 * math.sin(t * 30)) * (ifd != "saskin"); f.h[oy - 3:oy + c.shape[0] + 3, ox - 3:ox + c.shape[1] + 3] = INK; f.h[oy - 1:oy + c.shape[0] + 1, ox - 1:ox + c.shape[1] + 1] = 255; f.h[oy:oy + c.shape[0], ox:ox + c.shape[1]] = c[..., :3]
    sayac(f.h, "1 SN", t)


def bol(f, ust, t):
    """bölünmüş ekran: üstte kol yakını (110..), altta kesit"""
    f.a[:SS + 80 + 66] = ust[104:104 + SS + 146]; f.a[SS + 142:SS + 146] = (255, 255, 255); f.a[SS + 146:SS + 148] = INK
def ust_kol(renk, kuv, sol): b, m = kol_yakin(); a = b.copy(); iz(a, m, 270, 24, 6, kuv, renk, sol); return a


def s5(f, t, d):
    k = Kesit(0, 4, t); q = pr(t, 0, 2); f.a[:] = k.ciz(ofs=SS); kanlar(f.a, k, 1, SS, dus=.5 + .6 * q)
    for i in range(10): u = (t * .8 + i / 10) % 1; x = 180 + (1 if i % 2 else -1) * (52 + 16 * u + i % 3 * 6); top(f.a, x, k.ile(x, 310 + u * 56) + SS, 2.5, RK)
    us = ust_kol(RK, .8 + .2 * q, 1); tr = kz(4, "tren") - .15
    if t > tr:
        w = pr(t, tr, tr + .5); im = Image.fromarray(us); dd = ImageDraw.Draw(im)
        for j in range(12):
            u = -138 + j * 25
            if (u + 138) / 276 > w: break
            P = lambda uu, v: (170 + uu * EK[0] - v * EK[1], 270 + uu * EK[1] + v * EK[0]); dd.polygon([P(u, -32), P(u + 8, -32), P(u + 8, 32), P(u, 32)], fill=C("#8a5a30"), outline=INK)
        us = np.asarray(im).copy(); b, m = kol_yakin(); iz(us, m, 270, 24, 5, 1, RK, 0); u = -210 + 420 * pr(t, tr + .3, tr + 2.1); s = don(olcek(tren(), 1.6), 17); koy(us, s, 170 + u * EK[0] - s.shape[1] / 2 + 8, 270 + u * EK[1] - s.shape[0] / 2 - 14)
        for j in range(5): v = (t * 1.5 + j / 5) % 1; top(us, 170 + (u - v * 50) * EK[0], 232 + u * EK[1] - v * 26, 4 + v * 8, C("#e8ecf4"), 1 - v * .8)
    bol(f, us, t); sayac(f.h, "1 DK", t); so = kz(4, "orta") - .1; ki = kz(4, "iki") - .1
    f.et("KAN SIZIYOR", 180, 372, 238, k.ile(238, 320) + SS, pr(t, .3, .7) if t < so else 0, C("#ff9aa4")); f.et("KAN YOK", 110, 372, 180, k.ile(180, 330) + SS, pr(t, so, so + .35)); f.et("KAN BURADA", 254, 340, 240, k.ile(240, 320) + SS, pr(t, ki, ki + .35), C("#ff9aa4"))
    if t > tr: fb(f.h, "TREN RAYI", pr(t, tr, tr + .15), x=206, y=250)


def s6(f, t, d):
    his = kz(5, "histamin") - .1; si = kz(5, "sıvı") - .1; ss = kz(5, "şişer") - .5; sis = 4 + 34 * ease((t - si) / (d - si)); k = Kesit(0, sis, t); a = f.a; a[:] = k.ciz(); kanlar(a, k, 1, dus=1.1, kal=.9)
    A = [(84, 322), (150, 336), (214, 324), (284, 332)]
    if t > si:
        for i in range(70):
            r_ = np.random.default_rng(i); x = r_.uniform(60, 300); u = pr(t, si + r_.uniform(0, 1.6), si + r_.uniform(1.2, 3)); u > 0 and top(a, x, k.ile(x, lerp(358, r_.uniform(294, 350), u)) + 1.5 * math.sin(t * 4 + i), r_.uniform(3, 5), C("#7fd0ff"))
    for i, (x, y) in enumerate(A):
        g = eout((t - .1 - i * .15) / .4)
        if g > 0: s = olcek(alarmci(int(t * 8 + i)), max(.05, g * 1.05)); koy(a, s, x - s.shape[1] / 2, k.ile(x, y) - s.shape[0] / 2 + 2 * math.sin(t * 7 + i))
        if t > his:
            for j in range(14): u = ((t - his) * .55 + j / 14) % 1; an = j * 2.4 + i; u < (t - his) * .55 + .02 and top(a, x + math.cos(an) * u * 58, k.ile(x, y) + math.sin(an) * u * 34, 2.5, C("#ffd93a"))
    f.cam = (180, 290, lerp(1.35, 1.08, ease((t - si) / 1.2)), 0, 0); sayac(f.h, "3 DK", t); f.et("ALARM HÜCRESİ", 180, 150, 150, k.ile(150, 324), pr(t, .5, .9) if t < his else 0, C("#ffc08a")); f.et("HİSTAMİN", 180, 440, 236, 346, pr(t, his, his + .4) if t < si else 0, (255, 226, 110)); f.et("SIVI SIZIYOR", 180, 450, 176, 345, pr(t, si, si + .4) if t < ss else 0, C("#a8e2ff")); f.et("ŞİŞLİK", 180, 140, 180, k.ile(180, 250), pr(t, ss, ss + .35), C("#ff9aa4"))


def temizlik(a, k, t, gel, n=4):
    for i in range(n):
        s_ = -1 if i % 2 else 1; hx, hy = 180 + s_ * (50 + (i // 2) * 26) + 7 * math.sin(t * 1.3 + i * 2), 318 + (i // 2) * 24 + 5 * math.cos(t * 1.7 + i); g = ease((t - gel - i * .2) / 1.1)
        if g > 0: x = lerp(180 + s_ * 230, hx, g); s = supurucu(int(t * 6 + i) % 4, int(t * 4 + i) % 2, "#8a7ae6" if i % 3 else "#4ab8a8"); koy(a, s[:, ::s_], x - 23, k.ile(x, hy) + SS - 25)
def s7(f, t, d):
    te = kz(6, "temizlikçi") - .4; mo = ease((t - .2) / (kz(6, "morarır"))); c = mix(RK, MOR, mo); k = Kesit(0, lerp(30, 14, t / d), t); f.a[:] = k.ciz(ofs=SS); kanlar(f.a, k, 1, SS, c, kal=lerp(.95, .6, pr(t, te + .8, d)), dus=1.1); temizlik(f.a, k, t, te)
    bol(f, ust_kol(c, 1, lerp(1, .6, mo)), t); sayac(f.h, "GÜN 1" if t < te - .3 else "GÜN 3", t); f.et("MORARDI", 250, 210, 226, 152, pr(t, .9, 1.3) if t < te else 0, C("#d8b0ff")); f.et("TEMİZLİKÇİ HÜCRE", 180, 366, 232, k.ile(232, 306) + SS, pr(t, te + .7, te + 1.1), C("#c8c0ff"))


def s8(f, t, d):
    ye = kz(7, "yeşile"); sa = kz(7, "sarıya"); ka = kz(7, "iki"); c = mix(MOR, YES, ease((t - ye + .5) / .7)); c = mix(c, SARI, ease((t - sa + .4) / .8)) if t > sa - .4 else c; son = pr(t, ka - .6, ka + .9); k = Kesit(0, 14 * (1 - pr(t, 0, sa)), t); f.a[:] = k.ciz(ofs=SS)
    kanlar(f.a, k, 1, SS, c, kal=lerp(.6, .3, pr(t, 0, ka - .6)) * (1 - son), dus=1.1); temizlik(f.a, k, t + 50 if son < 1 else t, 40, 4 if son < .5 else 2)
    bol(f, ust_kol(c, lerp(.95, .7, pr(t, 0, sa)) * (1 - son), .6 * (1 - pr(t, 0, sa))), t); sayac(f.h, "GÜN 4" if t < ye - .4 else "GÜN 6" if t < sa - .3 else "GÜN 10" if t < ka - .3 else "GÜN 14", t)
    f.et("YEŞİL", 260, 210, 226, 152, pr(t, ye - .1, ye + .2) if t < sa - .1 else 0, C("#b8f08a")); f.et("SARI", 260, 210, 226, 152, pr(t, sa - .1, sa + .2) if t < ka - .4 else 0, (255, 226, 110)); f.et("İZ KALMADI", 236, 210, 200, 150, pr(t, ka + .5, ka + .9), C("#9affb0"))


def s9(f, t, d):
    a = f.a; a[:] = avlu(); kemal(a, "endise", 1.5 * math.sin(t * 5), 1.5 * math.sin(t * 3)); m = KOLM & (np.hypot((XX - 294) / 34, (YY - 392) / 52) < 1); yumusak(a, m * np.clip(1 - np.hypot((XX - 294) / 34, (YY - 392) / 52), 0, 1) * .8, MOR); kucuk_iz(a, C("#8a1a4a"))
    dk = kz(8, "Doktora") - .1; ag = kz(8, "ağrın") - .1; f.cam = (lerp(180, 215, ease(t / 2)), 280, 1.05 + .22 * ease(t / d), *sars(t - dk, 6)); x, y = 294, 392; R = 26 + 4 * math.sin(t * 8); im = Image.fromarray(a); dd = ImageDraw.Draw(im); [dd.arc([x - R - g, y - R - g, x + R + g, y + R + g], -60, 60, fill=C("#ff3a4a"), width=3) for g in (0, 12)]; a[:] = np.asarray(im)
    f.et("KOL OYNAMIYOR", 130, 440, 280, 380, pr(t, .4, .8) if t < ag else 0, C("#ffd29a")); f.et("AĞRI ARTIYOR", 130, 440, 280, 380, pr(t, ag, ag + .4) if t < dk else 0, C("#ff9aa4"))
    if t > dk: kutu(f.h, 40, 418, 280, 62, C("#c01c30"), INK, C("#ff7a80")); yaz(f.h, 180, 424, "DOKTORA GİT", (255, 255, 255), 48, True)


@functools.lru_cache(2)
def rontgen():
    a = holo_bos().copy(); koy(a, sekil(spl(KOL), 30, ramp("#3a76d8", 6, .4)))
    def kem(p, w): return sekil(spl(p), w, KEMIK, blur=1.4)
    koy(a, kem([(282, 330), (292, 318), (306, 326), (306, 342), (299, 356), (300, 386), (303, 396), (296, 392), (290, 400), (287, 392), (287, 356), (278, 344)], 9)); koy(a, kem([(288, 402), (292, 398), (297, 404), (304, 400), (303, 440), (308, 470), (304, 486), (294, 482), (282, 486), (280, 470), (287, 440)], 9)); return a
def holo_bos(): a = (karanlik() * .7).astype(np.uint8); a[(YY.astype(int) % 6 == 0)] = C("#1c3266"); return a
def s10(f, t, d):
    a = f.a; a[:] = avlu(); s_ = kz(9, "Sıradaki"); kemal(a, "rahat" if t < 1.0 else "bak", 0, 1.5 * math.sin(t * 4)); g = ease((t - .5) / .8); x0, x1, y0, y1 = 248, 344, int(lerp(500, 300, g)), 500
    if g > 0: a[y0:y1, x0:x1] = rontgen()[y0:y1, x0:x1]; a[y0:y1, [x0, x0 + 1, x1 - 2, x1 - 1]] = (255, 255, 255); a[[y0, y0 + 1, y1 - 2, y1 - 1], x0:x1] = (255, 255, 255)
    z = ease((t - 1.2) / 1.6); f.cam = (lerp(200, 294, z), lerp(300, 398, z), 1.05 + 1.75 * z + .05 * math.sin(t * 6) * (z > .9), *sars(t - 1.4, 5)); f.et("KIRIK KEMİK", 180, 140, 295, 398, pr(t, 1.3, 1.7), C("#a8e2ff"))
    if t > s_: kutu(f.h, 36, 418, 288, 62, C("#1c50b8"), INK, C("#7ab0ff")); yaz(f.h, 180, 424, "SIRADAKİ BÖLÜM", (255, 255, 255), 48, True)


SAHNE = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10]
def altyaz(h, i, t):
    w = METIN[i].split(); z = ZAM[i]["kelime"]; t -= BAS_PAY[i]
    if t < 0 or t > ZAM[i]["sure"] + .15: return
    gr, b = [], 0
    for j in range(len(w)):
        if j > b and (len(" ".join(w[b:j + 1])) > 23 or w[j - 1][-1] in ".,?!"): gr.append((b, j)); b = j
    gr.append((b, len(w))); c = max([j for j in range(len(w)) if z[j] <= t + .02] or [0])
    for b, e in gr:
        if b <= c < e: altyazi(h, [x.strip(".,") for x in w[b:e]], c - b, 538 if i in (4, 6, 7) else 520)


def kare(T):
    T = min(T, TOPLAM - 1e-4); i = max(j for j in range(10) if BASLA[j] <= T); f = Kare(); SAHNE[i](f, T - BASLA[i], SURE[i]); altyaz(f.h, i, T - BASLA[i]); return f.bitir()


def parca_uret(ar):
    n, a, b, cik = ar; p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", "30", "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "15", "-pix_fmt", "yuv420p", "-threads", "1", f"{cik}_{n}.mp4"], stdin=subprocess.PIPE)
    for q in range(a, b): p.stdin.write(kare(q / 30).tobytes())
    p.stdin.close(); p.wait(); return f"{cik}_{n}.mp4"


if __name__ == "__main__":
    if sys.argv[1] == "kare":
        ks = [float(x) for x in sys.argv[2].split(",")]; im = [Image.fromarray(kare(t)).resize((270, 480), Image.BOX) for t in ks]; n = 7; S = Image.new("RGB", (270 * n, 480 * -(-len(im) // n)))
        for i, x in enumerate(im): S.paste(x, (i % n * 270, i // n * 480))
        S.save(sys.argv[3])
    else:
        from multiprocessing import Pool
        cik = sys.argv[2]; N = round(TOPLAM * 30); b = [N * i // 16 for i in range(17)]
        with Pool(4) as h: ps = h.map(parca_uret, [(i, b[i], b[i + 1], cik) for i in range(16)], 1)
        open(cik + ".txt", "w").write("".join(f"file '{p}'\n" for p in ps)); subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", cik + ".txt", "-c", "copy", cik + "_goruntu.mp4"], check=True); [os.remove(p) for p in ps]
