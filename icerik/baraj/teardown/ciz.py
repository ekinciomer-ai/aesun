"""Nasıl Yapıldı · baraj teardown çizimleri (cairo).
   tam_sahne(): gövde tamamlandıktan sonra araya giren 'parçalarına ayır' sahnesi (1080x1920)
   kutu():      yapım aşamalarında köşede açılan küçük teknik çizim kartı."""
import cairocffi as cairo, math, random

W, H = 1080, 1920
BG = (0.055, 0.13, 0.24); GRID = (0.12, 0.24, 0.40); LINE = (0.86, 0.93, 1.0)
ACC = (1.0, 0.78, 0.18); WAT = (0.35, 0.68, 0.95); SOL = (0.70, 0.82, 0.95)
CEK = (0.75, 0.55, 0.35); BET = (0.72, 0.74, 0.78)
F = "Montserrat"
B, N = cairo.FONT_WEIGHT_BOLD, cairo.FONT_WEIGHT_NORMAL
ez = lambda x: 0 if x <= 0 else 1 if x >= 1 else x * x * (3 - 2 * x)
def seg(t, a, b): return ez((t - a) / (b - a))


def yazi(cr, s, x, y, sz, col=LINE, a=1.0, w=B, merkez=False):
    if a <= 0: return
    cr.select_font_face(F, cairo.FONT_SLANT_NORMAL, w); cr.set_font_size(sz)
    if merkez: x -= cr.text_extents(s)[4] / 2
    cr.set_source_rgba(*col, a); cr.move_to(x, y); cr.show_text(s)


def path(cr, poly):
    cr.move_to(*poly[0]); [cr.line_to(*p) for p in poly[1:]]; cr.close_path()


def inside(pt, poly):
    x, y = pt; c = False
    for i in range(len(poly)):
        x1, y1 = poly[i]; x2, y2 = poly[i - 1]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1 + 1e-9) + x1: c = not c
    return c


def izgara(cr, x0, y0, w, h, adim=40, a=1.0):
    cr.set_line_width(1)
    for i in range(0, int(w) + 1, adim):
        cr.set_source_rgba(*GRID, (.9 if i % (adim * 5) == 0 else .45) * a); cr.move_to(x0 + i, y0); cr.line_to(x0 + i, y0 + h); cr.stroke()
    for j in range(0, int(h) + 1, adim):
        cr.set_source_rgba(*GRID, (.9 if j % (adim * 5) == 0 else .45) * a); cr.move_to(x0, y0 + j); cr.line_to(x0 + w, y0 + j); cr.stroke()


def kontur(cr, pp, oran, lw=3.5, col=LINE, a=1.0):
    """Çokgeni 'çizilerek beliriyor' gibi kısmi çiz."""
    if oran <= 0: return
    cr.set_source_rgba(*col, a); cr.set_line_width(lw)
    n = len(pp); L = sum(math.dist(pp[i], pp[(i + 1) % n]) for i in range(n)); kalan = L * oran
    cr.move_to(*pp[0])
    for i in range(n):
        p, q = pp[i], pp[(i + 1) % n]; d = math.dist(p, q)
        if kalan >= d: cr.line_to(*q); kalan -= d
        else: cr.line_to(p[0] + (q[0] - p[0]) * kalan / d, p[1] + (q[1] - p[1]) * kalan / d); break
    cr.stroke()


_R = random.Random(4)
KAYA = [(_R.uniform(0, 1), _R.uniform(0, 1), _R.uniform(.55, 1.2), _R.uniform(0, 1)) for _ in range(1400)]
NOKTA = [(_R.uniform(0, 1), _R.uniform(0, 1)) for _ in range(1600)]


def doldur(cr, poly, desen, dx=0, dy=0, olcek=1.0):
    """Çokgeni malzeme deseniyle doldur (kaya, nokta=filtre, tarama=kil, beton, plaka)."""
    xs = [p[0] for p in poly]; ys = [p[1] for p in poly]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    pp = [(x + dx, y + dy) for x, y in poly]
    cr.save(); path(cr, pp); cr.clip()
    if desen == "kaya":
        cr.set_source_rgba(*LINE, .07); cr.paint(); cr.set_source_rgba(*LINE, .55); cr.set_line_width(1.6 * olcek)
        for u, v, r, k in KAYA:
            x, y = x0 + u * (x1 - x0), y0 + v * (y1 - y0)
            if not inside((x, y), poly): continue
            rr = r * 9 * olcek
            cr.save(); cr.translate(x + dx, y + dy); cr.scale(1, .7)
            for i in range(6):
                ang = i * math.pi / 3 + k; (cr.move_to if i == 0 else cr.line_to)(rr * math.cos(ang), rr * math.sin(ang))
            cr.close_path(); cr.restore(); cr.stroke()
    elif desen == "nokta":
        cr.set_source_rgba(*ACC, .14); cr.paint(); cr.set_source_rgba(*ACC, .7)
        for u, v in NOKTA:
            x, y = x0 + u * (x1 - x0), y0 + v * (y1 - y0)
            if inside((x, y), poly): cr.arc(x + dx, y + dy, 1.8 * olcek, 0, 2 * math.pi); cr.fill()
    elif desen == "tarama":
        cr.set_source_rgba(*CEK, .45); cr.paint(); cr.set_source_rgba(0.95, 0.80, 0.62, .8); cr.set_line_width(2 * olcek)
        st = 16 * olcek
        k = -(y1 - y0) - 40
        while k < (x1 - x0) + 40:
            cr.move_to(x0 + dx + k, y1 + dy + 20); cr.line_to(x0 + dx + k + (y1 - y0) + 40, y0 + dy - 20); cr.stroke(); k += st
    elif desen == "celik":
        cr.set_source_rgba(.55, .62, .7, .8); cr.paint(); cr.set_source_rgba(.85, .9, .95, .9); cr.set_line_width(2 * olcek)
        for i in range(int(x0), int(x1), 12): cr.move_to(i + dx, y0 + dy); cr.line_to(i + dx, y1 + dy); cr.stroke()
    elif desen in ("beton", "plaka"):
        cr.set_source_rgba(*BET, .32); cr.paint(); cr.set_source_rgba(*BET, .9); cr.set_line_width(1.4 * olcek)
        for u, v in NOKTA[::3]:
            x, y = x0 + u * (x1 - x0), y0 + v * (y1 - y0)
            if inside((x, y), poly): cr.arc(x + dx, y + dy, 1.1 * olcek, 0, 2 * math.pi); cr.fill()
    cr.restore()


# ---------------------------------------------------------------- gövde kesitleri
def kil_govde(cx, hb, Y0, Y1, hc=70):
    """Kil çekirdekli kaya dolgu kesiti: 5 parça (sol kabuk, sol filtre, çekirdek, sağ filtre, sağ kabuk)."""
    c, f = hc * .37, hc * .72               # çekirdek / filtre üst yarı genişlikleri
    cb, fb = hb * .17, hb * .27              # alt yarı genişlikler
    return {
        "kabukL": ([(cx - hb, Y1), (cx - hc, Y0), (cx - f, Y0), (cx - fb, Y1)], "kaya"),
        "filtL": ([(cx - fb, Y1), (cx - f, Y0), (cx - c, Y0), (cx - cb, Y1)], "nokta"),
        "cekir": ([(cx - cb, Y1), (cx - c, Y0), (cx + c, Y0), (cx + cb, Y1)], "tarama"),
        "filtR": ([(cx + cb, Y1), (cx + c, Y0), (cx + f, Y0), (cx + fb, Y1)], "nokta"),
        "kabukR": ([(cx + fb, Y1), (cx + f, Y0), (cx + hc, Y0), (cx + hb, Y1)], "kaya"),
    }


KEMER_K = .22
def govde(tip, Y0, Y1):
    """Parçalar: ad -> (çokgen, desen, patlama ofseti)."""
    P = {}
    if tip == "kil":
        g = kil_govde(540, 470, Y0, Y1)
        off = {"kabukL": (-95, 40), "filtL": (-45, 20), "cekir": (0, -170), "filtR": (45, 20), "kabukR": (95, 40)}
        for k, (p, d) in g.items(): P[k] = (p, d, off[k])
    elif tip == "karma":
        g = kil_govde(285, 250, Y0 + 30, Y1, hc=42)
        off = {"kabukL": (-60, 30), "filtL": (-28, 14), "cekir": (0, -150), "filtR": (28, 14), "kabukR": (60, 30)}
        for k, (p, d) in g.items(): P[k] = (p, d, off[k])
        # beton ağırlık gövdesi: 4 kat × 2 monolit
        x0, x1t, x1b = 590, 690, 1010
        kat = 4
        for i in range(kat):
            ya = Y1 - (Y1 - Y0) * i / kat; yb = Y1 - (Y1 - Y0) * (i + 1) / kat
            xa = x1b + (x1t - x1b) * i / kat; xb = x1b + (x1t - x1b) * (i + 1) / kat
            xm_a = (x0 + xa) / 2; xm_b = (x0 + xb) / 2
            P[f"bet{i}a"] = ([(x0, ya), (x0, yb), (xm_b, yb), (xm_a, ya)], "beton", (20, -38 * i - 10))
            P[f"bet{i}b"] = ([(xm_a, ya), (xm_b, yb), (xb, yb), (xa, ya)], "beton", (70, -38 * i - 10))
    elif tip == "agirlik":
        x0, cw, k = 300, 110, .95
        for i in range(4):
            ya = Y1 - (Y1 - Y0) * i / 4; yb = Y1 - (Y1 - Y0) * (i + 1) / 4
            xa = x0 + cw + (Y1 - ya) * 0 + (ya - Y0) * k; xb = x0 + cw + (yb - Y0) * k
            P[f"bet{i}"] = ([(x0, ya), (x0, yb), (xb, yb), (xa, ya)], "beton", (0, -34 * i - 8))
        P["kapak"] = ([(x0 + 8, Y0 - 34), (x0 + cw - 8, Y0 - 34), (x0 + cw - 8, Y0), (x0 + 8, Y0)], "celik", (0, -150))
    elif tip == "kemer":
        x0, cw = 660, 34
        k = KEMER_K
        for i in range(4):
            ya = Y1 - (Y1 - Y0) * i / 4; yb = Y1 - (Y1 - Y0) * (i + 1) / 4
            xa = x0 + cw + (ya - Y0) * k; xb = x0 + cw + (yb - Y0) * k
            P[f"bet{i}"] = ([(x0, ya), (x0, yb), (xb, yb), (xa, ya)], "beton", (40, -34 * i - 8))
    else:  # cfrd: önü beton kaplı kaya dolgu
        a, b = (100, Y1), (470, Y0)
        def iceri(p, q, d):  # memba yüzüne paralel kaydır
            nx, ny = (q[1] - p[1]), -(q[0] - p[0]); L = math.hypot(nx, ny); return d * nx / L, d * ny / L
        ox, oy = iceri(a, b, -1)
        n1x, n1y = ox * 16, oy * 16; n2x, n2y = ox * 50, oy * 50
        yuz = [a, b, (b[0] + n1x, b[1] + n1y), (a[0] + n1x, a[1] + n1y)]
        gec = [(a[0] + n1x, a[1] + n1y), (b[0] + n1x, b[1] + n1y), (b[0] + n2x, b[1] + n2y), (a[0] + n2x, a[1] + n2y)]
        kaya = [(a[0] + n2x, a[1] + n2y), (b[0] + n2x, b[1] + n2y), (570, Y0), (990, Y1)]
        P["yuz"] = (yuz, "plaka", (-80, -70)); P["gecis"] = (gec, "nokta", (-38, -34)); P["kaya"] = (kaya, "kaya", (30, 0))
        P["plint"] = ([(60, Y1 - 6), (140, Y1 - 6), (140, Y1 + 26), (60, Y1 + 26)], "beton", (-60, 60))
    return P


ETIKET = {   # numara, başlık, alt yazı, (etiket x, y), (ok ucu parça adı veya nokta)
 "kil": [("Kil çekirdek", "suyu geçirmeyen kalp", "cekir"), ("Filtre katmanları", "kili yıkanmaktan korur", "filtL"),
         ("Kaya dolgu gövde", "84,5 milyon m³", "kabukR"), ("Temel + perde", "kayaya enjeksiyon", "perde"),
         ("Derivasyon", "nehri yoldan çeker", "tunel"), ("Türbin (8 adet)", "her biri 640 ton", "turbin")],
 "karma": [("Kil çekirdek", "kaya dolgu kanatta", "cekir"), ("Beton bloklar", "blok blok döküldü", "bet2b"),
           ("Kaya dolgu", "sol yamaç", "kabukL"), ("Temel + perde", "kayaya enjeksiyon", "perde"),
           ("Derivasyon", "nehri yoldan çeker", "tunel"), ("Türbin (8 adet)", "toplam 1.330 MW", "turbin")],
 "cfrd": [("Beton ön yüz", "suyu tutan plakalar", "yuz"), ("Geçiş bölgesi", "ince kırma taş", "gecis"),
          ("Sıkıştırılmış kaya", "24 milyon m³", "kaya"), ("Plint", "ön yüzü temele bağlar", "plint"),
          ("Derivasyon", "nehri yoldan çeker", "tunel"), ("Türbin (6 adet)", "her biri 200 MW", "turbin")],
}
YER = {  # etiket kutusu konumları (sol üst köşe referansı: daire merkezinin solu)
 "kil": [(360, 380), (40, 470), (690, 560), (330, 1330), (40, 1420), (400, 1548)],
 "karma": [(260, 390), (640, 380), (30, 500), (330, 1330), (40, 1420), (400, 1548)],
 "cfrd": [(40, 420), (40, 540), (640, 560), (300, 1330), (40, 1420), (400, 1548)],
}

YER["agirlik"] = [(620, 520), (420, 420), (640, 680), (330, 1330), (40, 1420), (400, 1548)]
YER["kemer"] = [(40, 400), (560, 430), (150, 990), (330, 1330), (40, 1420), (400, 1548)]
ETIKET["agirlik"] = [("Beton bloklar", "kat kat döküldü", "bet2"), ("Dolusavak kapağı", "seli bırakır", "kapak"), ("Muayene galerisi", "gövdenin içi", "galeri"),
                     ("Temel + perde", "kayaya enjeksiyon", "perde"), ("Derivasyon", "nehri yoldan çeker", "tunel"), ("Türbinler", "", "turbin")]
ETIKET["kemer"] = [("Kemer", "yukarıdan görünüş", "kemer"), ("Beton bloklar", "kat kat döküldü", "bet1"), ("Kaya yamaçlar", "yükü taşır", "yamac"),
                   ("Temel + perde", "kayaya enjeksiyon", "perde"), ("Derivasyon", "nehri yoldan çeker", "tunel"), ("Türbinler", "", "turbin")]


def etiket(cr, n, baslik, alt, x, y, a):
    if a <= 0: return
    cr.set_source_rgba(*ACC, a); cr.arc(x + 24, y - 10, 24, 0, 2 * math.pi); cr.fill()
    yazi(cr, str(n), x + 24, y, 28, BG, a, merkez=True)
    yazi(cr, baslik, x + 60, y - 2, 34, LINE, a)
    if alt: yazi(cr, alt, x + 60, y + 34, 25, SOL, a, N)


def ok(cr, x1, y1, x2, y2, a):
    if a <= 0: return
    cr.set_source_rgba(*ACC, a * .9); cr.set_line_width(2.5); cr.move_to(x1, y1); cr.line_to(x2, y2); cr.stroke()
    cr.arc(x2, y2, 6, 0, 2 * math.pi); cr.fill()


def turbin(cr, bx, by, ac, gor, yazi_a, olcek=1.0):
    """Patlatılmış türbin: jeneratör, mil, çark, salyangoz. ac=0 birleşik, 1 açık."""
    par = [("jeneratör", 150, 52), ("mil", 26, 60), ("çark", 120, 40), ("salyangoz", 190, 46)]
    s = olcek; konum = {}
    y = by
    for i, (ad, gw, gh) in enumerate(par):
        gw, gh = gw * s, gh * s
        yy = y + i * 36 * s * ac
        cr.set_source_rgba(*LINE, .12 * gor); cr.rectangle(bx - gw / 2, yy, gw, gh); cr.fill()
        cr.set_source_rgba(*LINE, gor); cr.set_line_width(3 * s); cr.rectangle(bx - gw / 2, yy, gw, gh); cr.stroke()
        if ad == "çark":
            for k in range(7):
                xx = bx - gw / 2 + 12 * s + k * (gw - 24 * s) / 6
                cr.move_to(xx, yy + 4 * s); cr.curve_to(xx + 10 * s, yy + 14 * s, xx - 6 * s, yy + 26 * s, xx + 6 * s, yy + gh - 4 * s); cr.stroke()
        if ad == "jeneratör":
            for k in range(5):
                xx = bx - gw / 2 + 15 * s + k * (gw - 30 * s) / 4; cr.move_to(xx, yy + 8 * s); cr.line_to(xx, yy + gh - 8 * s); cr.stroke()
        if yazi_a > 0: yazi(cr, ad, bx + gw / 2 + 12 * s, yy + gh / 2 + 9 * s, 24 * s, SOL, yazi_a, N)
        konum[ad] = (bx - gw / 2, yy, gw, gh)
        y += gh + 6 * s
    return konum


def altyazi(cr, metin, t, bas, sure, y=1665):
    """Videodaki gibi kelime kelime vurgulanan alt yazı (5-6 kelimelik gruplar)."""
    kel = metin.split()
    if not kel or t < bas: return
    agir = [len(k) + 2 for k in kel]; top = sum(agir); acc = 0; zam = []
    for a in agir: zam.append(bas + sure * acc / top); acc += a
    i = max(j for j in range(len(kel)) if zam[j] <= t) if t >= zam[0] else 0
    if t > bas + sure + .6: return
    # grupla: cümle sonu ya da 6 kelime
    gr, g = [], []
    for j, k in enumerate(kel):
        g.append(j)
        if len(g) >= 6 or k[-1] in ".?!," and len(g) >= 3: gr.append(g); g = []
    if g: gr.append(g)
    grup = next(g for g in gr if i in g)
    cr.select_font_face(F, cairo.FONT_SLANT_NORMAL, B); cr.set_font_size(54)
    # satırlara böl (max ~ 900 px)
    satir, sat = [], []
    for j in grup:
        deneme = " ".join(kel[x] for x in sat + [j])
        if cr.text_extents(deneme)[4] > 900 and sat: satir.append(sat); sat = [j]
        else: sat.append(j)
    satir.append(sat)
    for si, s in enumerate(satir):
        tam = " ".join(kel[x] for x in s); x = W / 2 - cr.text_extents(tam)[4] / 2; yy = y + si * 68
        for j in s:
            w = kel[j] + " "
            renk = ACC if j == i else (1, 1, 1)
            cr.move_to(x, yy); cr.text_path(w); cr.set_source_rgba(0, 0, 0, .85); cr.set_line_width(10); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke()
            cr.move_to(x, yy); cr.set_source_rgba(*renk, 1); cr.show_text(w)
            x += cr.text_extents(w)[4]


def tam_sahne(cr, t, tip, ad, yukseklik, L, metin=None, vo_bas=.35, vo_sure=None, etiket_l=None, yer_l=None, ozel=None):
    ozel = ozel or {}
    """L saniyelik parçalarına ayırma sahnesi. Gövde çizilir, açılır, etiketler sırayla gelir."""
    cr.set_source_rgb(*BG); cr.paint(); izgara(cr, 0, 0, W, H)
    a0 = seg(t, 0, .5)
    yazi(cr, "PEKİ İÇİNDE NE VAR?", W / 2, 150, 34, ACC, a0, merkez=True)
    yazi(cr, ad, W / 2, 225, 66, LINE, a0, merkez=True)
    yazi(cr, "parçalarına ayrılmış kesit", W / 2, 278, 32, SOL, a0, N, merkez=True)
    Y0, Y1 = 640, 1040
    ciz = seg(t, .2, 1.4); ex = seg(t, 1.5, 3.1)
    P = govde(tip, Y0, Y1)
    # memba suyu
    sa = 1 - ex * .6; su_y = Y0 + 40
    sx0, sx1 = {"agirlik": (0, 300), "kemer": (560, 660)}.get(tip, (0, 110 if tip != "kil" else 120))
    cr.set_source_rgba(*WAT, .22 * sa); cr.rectangle(sx0, su_y, sx1 - sx0, Y1 - su_y); cr.fill()
    cr.set_source_rgba(*WAT, .9 * sa); cr.set_line_width(3)
    for k in range(2):
        x0 = sx0 + 6 + k * 46; cr.move_to(x0, su_y)
        for q in range(5): cr.line_to(x0 + q * 9, su_y + 5 * math.sin(q * 1.4 + t * 3))
        cr.stroke()
    # temel + enjeksiyon perdesi
    fy = 50 * ex
    cr.set_source_rgba(*LINE, .10); cr.rectangle(30, Y1 + fy, 1020, 60); cr.fill()
    kontur(cr, [(30, Y1 + fy), (1050, Y1 + fy), (1050, Y1 + 60 + fy), (30, Y1 + 60 + fy)], ciz, 3)
    px = {"kil": 540, "karma": 285, "cfrd": 100, "agirlik": 350, "kemer": 700}[tip]
    cr.set_line_width(2); cr.set_dash([10, 8]); cr.set_source_rgba(*LINE, ciz)
    for gx in range(-60, 61, 20):
        cr.move_to(px + gx, Y1 + 60 + fy); cr.line_to(px + gx, Y1 + 60 + fy + 140 * seg(t, .8, 1.8)); cr.stroke()
    cr.set_dash([])
    nokta = {"perde": (px + 60, Y1 + 60 + fy + 120)}
    # derivasyon tüneli
    tx, ty = 130 - 20 * ex, Y1 + 190 + 40 * ex
    cr.set_line_width(3); cr.set_source_rgba(*LINE, ciz)
    cr.arc(tx, ty, 44, 0, 2 * math.pi); cr.stroke(); cr.arc(tx, ty, 32, 0, 2 * math.pi); cr.stroke()
    cr.set_source_rgba(*WAT, .5 * ciz); cr.arc(tx, ty + 6, 28, 0.15, math.pi - .15); cr.fill()
    cr.set_source_rgba(*LINE, .5 * ciz); cr.set_dash([12, 8]); cr.move_to(tx + 44, ty); cr.line_to(tx + 260, ty); cr.stroke(); cr.set_dash([])
    nokta["tunel"] = (tx + 30, ty - 32)
    # gövde parçaları
    for k, (poly, desen, (ox, oy)) in P.items():
        dx, dy = ox * ex, oy * ex
        doldur(cr, poly, desen, dx, dy)
        kontur(cr, [(x + dx, y + dy) for x, y in poly], ciz, 3.5)
        xs = [x + dx for x, _ in poly]; ys = [y + dy for _, y in poly]
        nokta[k] = (sum(xs) / len(xs), sum(ys) / len(ys))
    if tip == "agirlik":   # muayene galerisi / iç boşluk (Itaipu: içi boş)
        gx, gy, gw, gh = (350, 770, 190, 210) if ozel.get("bos") else (340, Y1 - 85, 36, 36)
        dy = -8 * ex
        cr.set_source_rgba(*BG, .95 * ciz); cr.rectangle(gx, gy + dy, gw, gh); cr.fill()
        kontur(cr, [(gx, gy + dy), (gx + gw, gy + dy), (gx + gw, gy + gh + dy), (gx, gy + gh + dy)], ciz, 2.5, ACC)
        nokta["galeri"] = (gx + gw / 2, gy + gh / 2 + dy)
    if tip == "kemer":     # yukarıdan görünüş: kemer, yamaçlar, itki okları
        pa = seg(t, .3, 1.4)
        wl = [(40, 560), (120, 560), (110, 760), (130, 940), (40, 940)]; wr = [(500, 560), (420, 560), (430, 760), (410, 940), (500, 940)]
        for w_ in (wl, wr): doldur(cr, w_, "kaya", olcek=.8); kontur(cr, w_, pa, 2.5)
        cr.set_source_rgba(*WAT, .28 * pa); cr.move_to(120, 560); cr.line_to(420, 560); cr.line_to(428, 700); cr.curve_to(380, 610, 160, 610, 112, 700); cr.close_path(); cr.fill()
        cr.set_source_rgba(*BET, .9 * pa); cr.set_line_width(ozel.get("kalin", 22)); cr.move_to(112, 712); cr.curve_to(160, 622, 380, 622, 428, 712); cr.stroke()
        cr.set_source_rgba(*LINE, pa); cr.set_line_width(2); cr.move_to(112, 712); cr.curve_to(160, 622, 380, 622, 428, 712); cr.stroke()
        aa = seg(t, 2.4, 3.0)
        for (x1, y1, x2, y2) in ((200, 670, 122, 728), (340, 670, 418, 728)):
            if aa <= 0: continue
            cr.set_source_rgba(*ACC, aa); cr.set_line_width(5); cr.move_to(x1, y1); cr.line_to(x1 + (x2 - x1) * aa, y1 + (y2 - y1) * aa); cr.stroke()
            ang = math.atan2(y2 - y1, x2 - x1); ex2, ey2 = x1 + (x2 - x1) * aa, y1 + (y2 - y1) * aa
            cr.move_to(ex2, ey2); cr.line_to(ex2 - 16 * math.cos(ang - .4), ey2 - 16 * math.sin(ang - .4)); cr.line_to(ex2 - 16 * math.cos(ang + .4), ey2 - 16 * math.sin(ang + .4)); cr.close_path(); cr.fill()
        for k_ in range(3):
            xx = 200 + k_ * 70; cr.set_source_rgba(*WAT, aa); cr.set_line_width(3); cr.move_to(xx, 575); cr.line_to(xx, 610); cr.stroke()
            cr.move_to(xx, 618); cr.line_to(xx - 7, 604); cr.line_to(xx + 7, 604); cr.close_path(); cr.fill()
        nokta["kemer"] = (270, 627); nokta["yamac"] = (70, 800)
    # yükseklik ölçüsü
    ha = seg(t, .9, 1.4) * (1 - seg(t, 1.5, 2.0)) + seg(t, 3.2, 3.8)
    if ha > 0:
        xd = 1046
        cr.set_source_rgba(*ACC, ha); cr.set_line_width(2.5); cr.move_to(xd, Y0); cr.line_to(xd, Y1); cr.stroke()
        for yy, s in ((Y0, 1), (Y1, -1)):
            cr.move_to(xd - 12, yy); cr.line_to(xd + 12, yy); cr.stroke()
            cr.move_to(xd, yy); cr.line_to(xd - 9, yy + 18 * s); cr.line_to(xd + 9, yy + 18 * s); cr.close_path(); cr.fill()
        cr.save(); cr.translate(xd - 16, (Y0 + Y1) / 2 + 55); cr.rotate(-math.pi / 2); yazi(cr, f"{yukseklik} m", 0, 0, 34, ACC, ha); cr.restore()
    # cebri boru + türbin
    tb = seg(t, 2.2, 3.8); bx, by = 830, 1170
    pa = seg(t, 2.0, 2.8)
    cr.set_source_rgba(*WAT, .8 * pa); cr.set_line_width(14)
    ys = by + 52 + 60 + 40 + 18 + 3 * 36 * tb + 23
    cr.move_to(660, Y1 + 62 + fy); cr.curve_to(660, ys - 60, 690, ys, bx - 96, ys); cr.stroke()
    kon = turbin(cr, bx, by, tb, seg(t, 2.0, 2.4), seg(t, 3.8, 4.3))
    j = kon["çark"]; nokta["turbin"] = (j[0], j[1] + j[3] / 2)
    # etiketler
    EL = etiket_l or ETIKET[tip]; YL = yer_l or YER[tip]
    n = len(EL); bas_e = 3.4; ara = max(.45, (L - bas_e - 1.2) / n)
    for i, (bas, alt, hedef) in enumerate(EL):
        a = seg(t, bas_e + i * ara, bas_e + i * ara + .4)
        x, y = YL[i]
        hx, hy = nokta.get(hedef, (x, y))
        if hedef not in ("tunel", "turbin"): ok(cr, x + 24, y + 14 if hy > y else y - 34, hx, hy, a)
        etiket(cr, i + 1, bas, alt, x, y, a)
    if metin: altyazi(cr, metin, t, vo_bas, vo_sure or (L - 1))
    # giriş/çıkış kararması
    k = 1 - seg(t, 0, .25) + seg(t, L - .25, L)
    if k > 0: cr.set_source_rgba(0, 0, 0, min(1, k)); cr.paint()


# ---------------------------------------------------------------- köşe kutusu
KX, KY, KW, KH = 30, 1030, 360, 360


def kutu(cr, tur, lt, ld, a):
    """Köşedeki küçük teknik çizim kartı. lt: kutunun açılmasından beri geçen süre, ld: kutu süresi."""
    if a <= 0: return
    cr.save(); cr.translate(KX - 60 * (1 - a), KY); cr.push_group()
    cr.set_source_rgba(*BG, .9); cr.rectangle(0, 0, KW, KH); cr.fill()
    izgara(cr, 0, 0, KW, KH, 24, .9)
    cr.set_source_rgba(*ACC, 1); cr.set_line_width(3); cr.rectangle(1.5, 1.5, KW - 3, KH - 3); cr.stroke()
    for (x, y) in ((0, 0), (KW, 0), (0, KH), (KW, KH)):  # köşe işaretleri
        cr.rectangle(x - 6, y - 6, 12, 12); cr.fill()
    yazi(cr, "TEKNİK ÇİZİM", 18, 34, 20, ACC, 1)
    baslik = {"tunel": "Derivasyon tüneli", "cekirdek": "Kil çekirdek", "dolgu": "Katman katman dolgu",
              "turbin": "Türbin parçaları", "karma": "Karma gövde · plan", "beton": "Beton bloklar",
              "kaya_yuz": "Kaya gövde + beton yüz", "plaka": "Ön yüz plakaları",
              "agirlik": "Beton ağırlık kesiti", "kemer_plan": "Kemer · yukarıdan"}[tur]
    yazi(cr, baslik, 18, 62, 24, LINE, 1)
    c = seg(lt, .2, 1.2)
    cr.rectangle(3, 70, KW - 6, KH - 73); cr.clip()
    cr.translate(0, 70); w, h = KW, KH - 70
    if tur == "tunel":
        dag = [(10, h - 20), (90, 70), (170, 40), (260, 90), (350, h - 20)]
        cr.set_source_rgba(*LINE, .08); path(cr, dag); cr.fill(); kontur(cr, dag, c, 2.5)
        cr.set_source_rgba(*LINE, c); cr.set_line_width(2.5); cr.arc(180, 180, 30, 0, 2 * math.pi); cr.stroke()
        cr.set_source_rgba(*WAT, .8 * c); cr.arc(180, 184, 24, .1, math.pi - .1); cr.fill()
        # akan su okları
        for k in range(3):
            u = ((lt * .6 + k / 3) % 1)
            cr.set_source_rgba(*WAT, c * (1 - abs(u - .5) * 2)); cr.arc(60 + u * 240, h - 40, 6, 0, 2 * math.pi); cr.fill()
        yazi(cr, "nehir → tünel → mansap", w / 2, h - 6, 18, SOL, c, N, merkez=True)
    elif tur in ("cekirdek", "dolgu"):
        g = kil_govde(w / 2, 160, 50, h - 30, hc=26)
        for k, (p, d) in g.items():
            vurgu = (tur == "cekirdek" and k == "cekir")
            if tur == "dolgu":
                # katmanlar alttan yukarı dolar
                cr.save(); cr.rectangle(0, h - 30 - (h - 80) * seg(lt, .2, max(1.5, ld - .8)), w, h); cr.clip()
                doldur(cr, p, d, olcek=.55); cr.restore()
            else:
                doldur(cr, p, d, olcek=.55)
            kontur(cr, p, c, 2.5 if vurgu else 1.6, ACC if vurgu else LINE)
        if tur == "dolgu":
            for i in range(1, 8):
                yy = h - 30 - i * (h - 80) / 8
                cr.set_source_rgba(*LINE, .35 * c); cr.set_line_width(1); cr.move_to(20, yy); cr.line_to(w - 20, yy); cr.stroke()
            yy = h - 30 - (h - 80) * seg(lt, .2, max(1.5, ld - .8))
            xr = 60 + (w - 120) * (.5 + .5 * math.sin(lt * 2.2))
            cr.set_source_rgba(*ACC, c); cr.arc(xr, yy - 12, 12, 0, 2 * math.pi); cr.fill()
            yazi(cr, "her katman silindirle", w / 2, h - 6, 18, SOL, c, N, merkez=True)
        else:
            p = .5 + .5 * math.sin(lt * 4)
            cr.set_source_rgba(*WAT, .8 * c); cr.set_line_width(3)
            for k in range(3):
                y = 110 + k * 40; cr.move_to(40, y); cr.line_to(w / 2 - 30 - 6 * p, y); cr.stroke()
            yazi(cr, "su burada durur", w / 2, h - 6, 18, SOL, c, N, merkez=True)
    elif tur == "turbin":
        turbin(cr, w / 2, 8, seg(lt, .6, 1.8) * .45, c, 0, .62)
        for k in range(4):
            u = ((lt * .8 + k / 4) % 1); cr.set_source_rgba(*WAT, c * .9); cr.arc(30 + u * 60, 150 + u * 40, 5, 0, 2 * math.pi); cr.fill()
        yazi(cr, "jeneratör · mil · çark · salyangoz", w / 2, h - 6, 16, SOL, c, N, merkez=True)
    elif tur == "karma":
        # plan görünüş: vadi, sol yarı kaya dolgu, sağ yarı beton bloklar
        cr.set_source_rgba(*WAT, .25 * c); cr.rectangle(20, 20, w - 40, 60); cr.fill()
        sol = [(30, 100), (180, 100), (180, 170), (30, 170)]
        doldur(cr, sol, "kaya", olcek=.5); kontur(cr, sol, c, 2)
        for i in range(6):
            bl = [(180 + i * 25, 100), (205 + i * 25, 100), (205 + i * 25, 170), (180 + i * 25, 170)]
            if lt > .3 + i * .25:
                doldur(cr, bl, "beton", olcek=.5); kontur(cr, bl, 1, 2)
        yazi(cr, "kaya dolgu", 105, 200, 18, SOL, c, N, merkez=True); yazi(cr, "beton", 255, 200, 18, SOL, c, N, merkez=True)
        yazi(cr, "Fırat ↓", w / 2, h - 6, 18, SOL, c, N, merkez=True)
    elif tur == "beton":
        for i in range(5):
            for j in range(4):
                gec = .2 + i * .25 + j * .12
                if lt < gec: continue
                a2 = seg(lt, gec, gec + .25)
                x = 30 + i * 60; y = h - 40 - (j + 1) * 40 - (i % 2) * 20
                bl = [(x, y + 40), (x, y), (x + 56, y), (x + 56, y + 40)]
                cr.set_source_rgba(*BET, .35 * a2); path(cr, bl); cr.fill(); kontur(cr, bl, a2, 2)
        yazi(cr, "bloklar sırayla, şaşırtmalı", w / 2, h - 6, 18, SOL, c, N, merkez=True)
    elif tur in ("kaya_yuz", "plaka"):
        P = govde("cfrd", 0, 600)
        tf = lambda p: [(8 + x * .33, 30 + y * .33) for x, y in p]
        for k in ("kaya", "gecis", "yuz"):
            p, d, o = P[k]; q = tf(p)
            if k == "yuz" and tur == "plaka":
                f = seg(lt, .3, max(1.6, ld - .8))
                cr.save(); cr.rectangle(0, 30 + 198 * (1 - f), w, h); cr.clip()
                cr.set_source_rgba(*BET, .95 * c); path(cr, q); cr.fill(); cr.restore()
            elif k == "yuz":
                cr.set_source_rgba(*BET, (.6 + .35 * math.sin(lt * 4)) * c); path(cr, q); cr.fill()
            else:
                doldur(cr, q, d, olcek=.5)
            kontur(cr, q, c, 2.4 if k == "yuz" else 1.6, ACC if k == "yuz" else LINE)
        cr.set_source_rgba(*WAT, .35 * c); cr.move_to(0, 60); cr.line_to(8 + 0.33 * (100 + 370 * 540 / 600), 60); cr.line_to(8 + 33, 228); cr.line_to(0, 228); cr.close_path(); cr.fill()
        yazi(cr, "beton yüz suyu tutar", w / 2, h - 6, 18, SOL, c, N, merkez=True)
    elif tur == "agirlik":
        q = [(150, 30), (196, 30), (300, h - 40), (150, h - 40)]
        cr.set_source_rgba(*WAT, .35 * c); cr.rectangle(10, 60, 140, h - 100); cr.fill()
        doldur(cr, q, "beton", olcek=.6); kontur(cr, q, c, 2.2)
        for k in range(4):
            u = ((lt * .7 + k / 4) % 1); yy = 80 + k * 38
            cr.set_source_rgba(*WAT, c); cr.set_line_width(3); cr.move_to(40 + 60 * u, yy); cr.line_to(140, yy); cr.stroke()
            cr.move_to(146, yy); cr.line_to(134, yy - 6); cr.line_to(134, yy + 6); cr.close_path(); cr.fill()
        aa = .5 + .5 * math.sin(lt * 3)
        cr.set_source_rgba(*ACC, c); cr.set_line_width(5); cr.move_to(205, 90); cr.line_to(205, 175 + 8 * aa); cr.stroke()
        cr.move_to(205, 190 + 8 * aa); cr.line_to(193, 170 + 8 * aa); cr.line_to(217, 170 + 8 * aa); cr.close_path(); cr.fill()
        yazi(cr, "kendi ağırlığıyla tutar", w / 2, h - 6, 18, SOL, c, N, merkez=True)
    elif tur == "kemer_plan":
        wl = [(10, 20), (70, 20), (64, 150), (80, h - 40), (10, h - 40)]; wr = [(w - 10, 20), (w - 70, 20), (w - 64, 150), (w - 80, h - 40), (w - 10, h - 40)]
        for q in (wl, wr): doldur(cr, q, "kaya", olcek=.5); kontur(cr, q, c, 1.8)
        cr.set_source_rgba(*WAT, .3 * c); cr.move_to(70, 20); cr.line_to(w - 70, 20); cr.line_to(w - 64, 140); cr.curve_to(w - 110, 70, 110, 70, 64, 140); cr.close_path(); cr.fill()
        cr.set_source_rgba(*BET, c); cr.set_line_width(14); cr.move_to(64, 150); cr.curve_to(110, 80, w - 110, 80, w - 64, 150); cr.stroke()
        aa = seg(lt, .8, 1.6)
        for (x1, y1, x2, y2) in ((140, 112, 78, 158), (w - 140, 112, w - 78, 158)):
            cr.set_source_rgba(*ACC, aa * c); cr.set_line_width(4); cr.move_to(x1, y1); cr.line_to(x1 + (x2 - x1) * aa, y1 + (y2 - y1) * aa); cr.stroke()
        for k in range(3):
            xx = w / 2 - 50 + k * 50; u = (lt * .8 + k / 3) % 1
            cr.set_source_rgba(*WAT, c); cr.set_line_width(3); cr.move_to(xx, 30 + 20 * u); cr.line_to(xx, 60 + 20 * u); cr.stroke()
        yazi(cr, "yük iki yamaca aktarılır", w / 2, h - 6, 18, SOL, c, N, merkez=True)
    cr.pop_group_to_source(); cr.paint_with_alpha(a); cr.restore()
