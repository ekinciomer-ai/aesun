"""Kodla çizilen sahne öğeleri + 1. Dünya Savaşı örnek sahneleri (P01-P05)."""
import math, random, cairo
import kukla2 as K, harita as HM

W, H = 1920, 1080

def ease(u): u = min(1, max(0, u)); return u * u * (3 - 2 * u)
def kirp(t, ofs=0):
    for k in (0.7, 3.1, 5.6, 8.3, 11.0, 13.4):
        d = t + ofs - k
        if 0 <= d < 0.16: return math.sin(d / 0.16 * math.pi)
    return 0

def gok(c, ust=(0.55, 0.72, 0.86), alt=(0.93, 0.88, 0.76)):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *ust); g.add_color_stop_rgb(1, *alt); c.set_source(g); c.paint()

def bulut(c, x, y, s, a=0.85):
    c.set_source_rgba(1, 1, 1, a)
    for dx, dy, r in ((0, 0, 1), (.9, .15, .8), (-.9, .2, .75), (.4, -.4, .7)): c.arc(x + dx * s, y + dy * s, r * s, 0, 6.3); c.fill()

def zemin(c, y0, renk=(0.62, 0.55, 0.40)):
    c.rectangle(0, y0, W, H - y0); c.set_source_rgb(*renk); c.fill()
    c.move_to(0, y0); c.line_to(W, y0); K._st(c, 4)

def bina(c, x, y0, w, h, renk, cati=(0.55, 0.25, 0.18), pencere=3, kat=3):
    c.rectangle(x, y0 - h, w, h); K._fill_st(c, renk, 4)
    c.move_to(x - 10, y0 - h); c.line_to(x + w / 2, y0 - h - h * .22); c.line_to(x + w + 10, y0 - h); c.close_path(); K._fill_st(c, cati, 4)
    for k in range(kat):
        for p in range(pencere):
            px = x + w * (p + .5) / pencere - 14; py = y0 - h + h * (k + .3) / kat
            c.rectangle(px, py, 28, h / kat * .45); K._fill_st(c, (0.30, 0.38, 0.45), 2.5)

def minare(c, x, y0, h):
    c.rectangle(x - 16, y0 - h, 32, h); K._fill_st(c, (0.92, 0.88, 0.80), 4)
    c.rectangle(x - 26, y0 - h * .72, 52, 14); K._fill_st(c, (0.85, 0.80, 0.70), 3)
    c.move_to(x - 18, y0 - h); c.line_to(x, y0 - h - 90); c.line_to(x + 18, y0 - h); c.close_path(); K._fill_st(c, (0.40, 0.45, 0.50), 4)

def araba(c, x, y, s=1.0, yon=1, teker_aci=0.0):
    c.save(); c.translate(x, y); c.scale(s * yon, s)
    c.move_to(-230, -40); c.line_to(-210, -110); c.line_to(150, -110); c.line_to(230, -70); c.line_to(240, -40); c.close_path()
    K._fill_st(c, (0.15, 0.20, 0.18), 6)
    c.rectangle(-200, -150, 120, 40); K._fill_st(c, (0.20, 0.25, 0.23), 5)  # arka koltuk
    c.move_to(150, -110); c.line_to(170, -160); K._st(c, 6)  # cam
    for wx in (-150, 160):
        c.arc(wx, -30, 50, 0, 6.3); K._fill_st(c, (0.12, 0.10, 0.09), 6)
        c.arc(wx, -30, 22, 0, 6.3); K._fill_st(c, (0.75, 0.70, 0.60), 4)
        for i in range(6):
            a = teker_aci + i * math.pi / 3; c.move_to(wx, -30); c.line_to(wx + 44 * math.cos(a), -30 + 44 * math.sin(a)); K._st(c, 3, (0.6, 0.55, 0.5))
    for fx in (-120, 60):
        c.save(); c.translate(fx, -130); c.move_to(0, 0); c.line_to(0, -70); K._st(c, 4, (0.3, 0.2, 0.1))
        c.rectangle(0, -70, 40 * (1 + .1 * math.sin(teker_aci * 3)), 26); c.set_source_rgb(0.95, 0.95, 0.95); c.fill()
        c.rectangle(0, -70, 40, 9); c.set_source_rgb(0.85, 0.15, 0.15); c.fill(); c.rectangle(0, -53, 40, 9); c.fill(); c.restore()
    c.restore()

def duman(c, x, y, s, t, a=0.7):
    for i in range(6):
        r = s * (0.5 + 0.12 * i + 0.08 * math.sin(t * 2 + i)); ox = (i - 3) * s * .3; oy = -i * s * .25 - t * 10
        c.arc(x + ox, y + oy, r, 0, 6.3); c.set_source_rgba(0.55, 0.55, 0.55, a * (1 - i / 7)); c.fill()

def cerceve(c, x, y, w, h):
    c.rectangle(x - 18, y - 18, w + 36, h + 36); K._fill_st(c, (0.55, 0.38, 0.18), 5)
    c.rectangle(x, y, w, h); K._fill_st(c, (0.88, 0.82, 0.68), 4)

def tac(c, x, y, s, ang=0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.move_to(-60, 0); c.line_to(-60, -50); c.line_to(-30, -25); c.line_to(0, -60); c.line_to(30, -25); c.line_to(60, -50); c.line_to(60, 0); c.close_path()
    K._fill_st(c, (0.92, 0.75, 0.22), 5)
    for xx in (-30, 0, 30): c.arc(xx, -12, 8, 0, 6.3); c.set_source_rgb(0.75, 0.12, 0.15); c.fill()
    c.restore()

def domino(c, x, y, aci, renk=(0.97, 0.95, 0.90), h=150):
    c.save(); c.translate(x, y); c.rotate(aci)
    c.rectangle(-22, -h, 44, h); K._fill_st(c, renk, 4)
    c.move_to(-22, -h / 2); c.line_to(22, -h / 2); K._st(c, 3)
    for dy in (-h * .78, -h * .25): c.arc(0, dy, 6, 0, 6.3); c.set_source_rgb(.1, .1, .1); c.fill()
    c.restore()

# ------------------- SAHNELER (her biri: f(c, t, d)) -------------------
def s_karanlik_harita(c, t, d):
    k = HM.Kamera(17, 49, 30 + 4 * ease(t / d)); HM.ciz(c, k, sinir_titresim=3 * ease((t - 1) / 2), t=t)
    if t < 0.8: c.set_source_rgba(0, 0, 0, 1 - t / 0.8); c.paint()

def s_taclar(c, t, d):
    gok(c, (0.18, 0.16, 0.20), (0.35, 0.28, 0.25))
    c.rectangle(260, 720, 1400, 40); K._fill_st(c, (0.45, 0.28, 0.15), 5)
    for i, x in enumerate((480, 800, 1120, 1440)):
        dt = t - 0.6 - i * 0.55
        if dt < 0: tac(c, x, 720, 1.4)
        else:
            y = 720 + min(400, 0.5 * 2200 * dt * dt); tac(c, x + dt * 60, y, 1.4, dt * 3)

def s_kuzenler(c, t, d):
    gok(c, (0.80, 0.74, 0.62), (0.70, 0.60, 0.46))
    cerceve(c, 300, 140, 1320, 760)
    g = cairo.LinearGradient(0, 140, 0, 900); g.add_color_stop_rgb(0, .88, .80, .64); g.add_color_stop_rgb(1, .78, .68, .50)
    c.rectangle(300, 140, 1320, 760); c.set_source(g); c.fill()
    bak_s = (math.sin(t * 0.8), 0)
    K.ciz(c, 640, 860, 520, "george", t=t, kirp=kirp(t), bak=(0.6 * ease((t - 2) / .4), 0), kas=0.3)
    K.ciz(c, 960, 860, 540, "kaiser", t=t, kirp=kirp(t, 1.1), bak=(-0.7 * ease((t - 2.2) / .4) + 0.7 * ease((t - 4) / .4), 0), kas=-0.6 * ease((t - 2.5) / .5))
    K.ciz(c, 1280, 860, 520, "nikola", t=t, kirp=kirp(t, 2.0), bak=(-0.6 * ease((t - 2.4) / .4), 0), sag_kol=-8 + 40 * ease((t - 5) / .5))

def s_ittifak_harita(c, t, d):
    k = HM.Kamera(15, 49, 34)
    u = ease((t - 0.5) / 1.5); v = ease((t - 3.0) / 1.5)
    boya = {}
    for a in ("German Empire", "Austro-Hungarian Empire", "Kingdom of Italy"):
        boya[a] = tuple(HM.RENK[None][i] * (1 - u) + HM.RENK["ittifak"][i] * u for i in range(3))
    for a in ("France", "Russian Empire", "United Kingdom of Great Britain and Ireland"):
        boya[a] = tuple(HM.RENK[None][i] * (1 - v) + HM.RENK["itilaf"][i] * v for i in range(3))
    HM.ciz(c, k, boya=boya, t=t)
    if u > 0.5: HM.etiket(c, 980, 330, "ÜÇLÜ İTTİFAK", 40, zemin=(0.98, 0.88, 0.72))
    if v > 0.5: HM.etiket(c, 1500, 220, "ÜÇLÜ İTİLAF", 40, zemin=(0.85, 0.95, 0.82))

def s_domino(c, t, d):
    gok(c, (0.85, 0.80, 0.70), (0.70, 0.62, 0.50)); zemin(c, 820, (0.55, 0.40, 0.28))
    isim = ["SIRBİSTAN", "AVUSTURYA", "RUSYA", "ALMANYA", "FRANSA", "BELÇİKA", "İNGİLTERE"]
    for i in range(7):
        x = 300 + i * 210; dt = t - 1.5 - i * 0.35
        aci = 0 if dt < 0 else min(math.radians(68), dt * 4.5)
        domino(c, x, 820, aci, h=230)
        c.save(); c.select_font_face("Fira Sans", 0, 1); c.set_font_size(26); e = c.text_extents(isim[i])
        c.move_to(x - e.width / 2, 880); c.set_source_rgb(0.15, 0.1, 0.07); c.show_text(isim[i]); c.restore()

def s_balkan(c, t, d):
    k = HM.Kamera(20 + 0.5 * ease(t / d), 43.5, 70 + 25 * ease(t / d))
    HM.ciz(c, k, boya={"Serbia": HM.RENK["sirbistan"], "Austro-Hungarian Empire": HM.RENK["ittifak"]}, vurgu=["Serbia"], sinir_titresim=2.5, t=t)
    x, y = k.p(18.41, 43.86); c.arc(x, y, 14 + 4 * math.sin(t * 6), 0, 6.3); K._fill_st(c, (0.85, 0.15, 0.15), 4)
    HM.etiket(c, x, y - 60, "SARAYBOSNA", 34)

def _sokak(c, t, kam_x=0):
    gok(c, (0.60, 0.76, 0.90), (0.96, 0.90, 0.78)); bulut(c, 300 - kam_x * .1 + t * 6, 160, 60); bulut(c, 1400 - kam_x * .1 + t * 4, 120, 50)
    c.save(); c.translate(-kam_x, 0)
    minare(c, 1250, 640, 420)
    renkler = [(0.92, 0.82, 0.64), (0.85, 0.72, 0.60), (0.95, 0.88, 0.74), (0.80, 0.70, 0.58), (0.90, 0.80, 0.70)]
    for i, x in enumerate(range(-200, 2600, 330)): bina(c, x, 640, 280, 360 + (i % 3) * 40, renkler[i % 5])
    c.rectangle(-400, 640, 3600, 500); c.set_source_rgb(0.68, 0.62, 0.52); c.fill()
    c.rectangle(-400, 640, 3600, 30); K._fill_st(c, (0.80, 0.76, 0.66), 3)
    c.restore()

def s_arsiduk_ziyaret(c, t, d):
    _sokak(c, t, kam_x=t * 40)
    for i, x in enumerate(range(80, 1900, 180)):
        K.ciz(c, x, 700, 200, "sivil" if i % 3 else "avusturya", t=t + i, kirp=kirp(t, i * .7), sag_kol=-8 + (100 if (i + int(t * 2)) % 4 == 0 else 0), yon=1 if i % 2 else -1)
    ax = 400 + t * 120
    araba(c, ax, 1000, 1.25, 1, t * 4)
    K.ciz(c, ax - 180, 870, 260, "arsiduk", t=t, kirp=kirp(t), sag_kol=-8 + 120 * (0.5 + 0.5 * math.sin(t * 3)), bak=(-0.4, 0))
    K.ciz(c, ax - 60, 870, 230, "sophie", t=t, kirp=kirp(t, 1.4), bak=(-0.3, 0))
    K.ciz(c, ax + 150, 860, 220, "sofor", t=t, kirp=kirp(t, 2), bak=(0.8, 0))

def s_bomba(c, t, d):
    _sokak(c, t, 200)
    araba(c, 1300, 1000, 1.1, 1, 0)
    K.ciz(c, 1140, 880, 230, "arsiduk", t=t, kirp=kirp(t), bak=(-1, 0), kas=1)
    K.ciz(c, 1240, 880, 210, "sophie", t=t, bak=(-1, 0), kas=1)
    araba(c, 450, 1000, 1.0, 1, 0)
    if t > 0.8:
        u = t - 0.8
        if u < 0.25: c.set_source_rgba(1, 1, 1, (0.25 - u) * 3); c.paint()
        duman(c, 450, 840, 120, u, 0.85)

def s_harita_yanlis_donus(c, t, d):
    c.set_source_rgb(0.93, 0.89, 0.78); c.paint()
    c.set_source_rgb(0.55, 0.70, 0.78); c.rectangle(0, 700, W, 120); c.fill()  # Miljacka nehri
    c.set_source_rgb(0.80, 0.74, 0.62)
    for x in range(0, W, 300): c.rectangle(x + 20, 120, 240, 540); c.fill()
    c.set_source_rgb(0.98, 0.96, 0.90); c.rectangle(0, 660, W, 40); c.fill(); c.rectangle(1020, 100, 60, 560); c.fill()
    c.set_source_rgb(0.15, 0.1, 0.07); c.select_font_face("Fira Sans", 0, 1); c.set_font_size(30)
    c.move_to(80, 690); c.show_text("RIHTIM"); c.save(); c.move_to(1062, 600); c.rotate(-math.pi / 2); c.show_text("FRANZ JOSEPH SOKAĞI"); c.restore()
    u = ease(t / 2.5)
    c.set_source_rgb(0.15, 0.55, 0.25); c.set_line_width(14); c.set_dash([30, 18]); c.move_to(100, 680); c.line_to(100 + 1700 * u, 680); c.stroke()
    v = ease((t - 2.5) / 1.5)
    if v > 0:
        c.set_source_rgb(0.85, 0.15, 0.15); c.move_to(1050, 680); c.line_to(1050, 680 - 420 * v); c.stroke()
        if v > 0.9:
            c.set_dash([]); c.set_font_size(54); c.move_to(1110, 300); c.show_text("YANLIŞ DÖNÜŞ!")
    c.set_dash([])

def s_geri_vites(c, t, d):
    _sokak(c, t, 900)
    K.ciz(c, 1480, 760, 260, "princip", t=t, kirp=kirp(t), bak=(-1, 0.2), kas=-0.8)
    x = 900 - 60 * ease(t / 1.2) + 40 * ease((t - 1.6) / 1.0)
    araba(c, x, 1000, 1.25, 1, -t * 2)
    K.ciz(c, x - 180, 870, 260, "arsiduk", t=t, kirp=kirp(t, .8), bak=(0.3, 0))
    K.ciz(c, x - 60, 870, 230, "sophie", t=t, bak=(0.3, 0))
    K.ciz(c, x + 150, 860, 220, "sofor", t=t, bak=(-1, 0), kas=1, agiz=0.6 if 0.5 < t < 1.5 else 0)

def s_flas(c, t, d):
    _sokak(c, t, 900)
    c.set_source_rgba(0, 0, 0, 0.55); c.paint()
    if 0.4 < t < 0.55 or 0.75 < t < 0.9: c.set_source_rgb(1, 1, 1); c.paint()
    if t > 0.9:
        c.set_source_rgba(0, 0, 0, min(0.9, (t - 0.9))); c.paint()
        tac(c, 960, 540 + min(300, (t - 0.9) * 200), 1.6, (t - 0.9) * 0.8)

def s_yazi(c, t, d, satir1="", satir2=""):
    c.set_source_rgb(0.06, 0.05, 0.05); c.paint()
    c.select_font_face("Fira Sans", 0, 1); a = ease(t / .6) * (1 - ease((t - d + .5) / .5))
    for i, s in enumerate((satir1, satir2)):
        if not s: continue
        c.set_font_size(90 if i == 0 else 48); e = c.text_extents(s)
        c.move_to(960 - e.width / 2, 520 + i * 90); c.set_source_rgba(0.97, 0.92, 0.80, a); c.show_text(s)

PLAN = {
    "P01": [s_karanlik_harita, s_taclar, lambda c, t, d: s_yazi(c, t, d, "1914", "BİRİNCİ DÜNYA SAVAŞI")],
    "P02": [s_kuzenler],
    "P03": [s_ittifak_harita, s_domino, s_balkan],
    "P04": [s_arsiduk_ziyaret, s_bomba],
    "P05": [s_harita_yanlis_donus, s_geri_vites, s_flas],
}
