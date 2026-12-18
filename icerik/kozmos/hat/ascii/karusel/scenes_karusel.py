import sys as _sy, os as _oo; _sy.path.insert(0, _oo.path.join(_oo.path.dirname(_oo.path.abspath(__file__)), '..', 'ortak'))
from dil import t as _t, yukle; t = _t; yukle(_oo.path.join(_oo.path.dirname(_oo.path.abspath(__file__)), 'ceviri_en.json'))
# Kozmos Lab ASCII (açık tema): "Atlıkarıncadaki atlar nasıl iner kalkar?"
import numpy as np, math
from engine import *

def full(x, m): return np.full(x.shape, m, np.int32)
def frac(v): return v - np.floor(v)

NH = 8            # halka başına at
RIN, ROUT = 2.6, 4.0
RP = 4.9          # platform yarıçapı
WSPD = 0.30       # platform dönüşü rad/sn
CS = 1.9          # krank dönüşü rad/sn
THR = 0.38        # krank dirseği (iniş-kalkış genliği)
YC = 5.0          # krank mili yüksekliği
GY = -1.1         # zemin
GR, PR = 1.6, 0.45  # büyük / küçük dişli
PX = GR + PR + 0.02

def wang(t): return t * WSPD

def phase(k, inner, t):
    return CS * t + k * (np.pi / 2) + (np.pi if inner else 0.0)

def horse_h(k, inner, t):
    return 1.75 + THR * np.sin(phase(k, inner, t))

def kmh(r): return WSPD * r * 3.6

def sky(t):
    k = (ROW / ROWS)[:, None]
    top = np.array([0.80, 0.89, 0.97]); bot = np.array([0.99, 0.95, 0.87])
    return top[None] * (1 - k) + bot[None] * k

def horse_world(k, inner, t, y_off=0.0):
    r = RIN if inner else ROUT
    a = wang(t) + k * 2*np.pi/NH
    return np.array([r*math.cos(a), float(horse_h(k, inner, t)) + y_off, r*math.sin(a)])

def gear(px, py, pz, R0, n, ang, h):
    rr = np.sqrt(px*px + pz*pz)
    a = np.arctan2(pz, px) - ang
    teeth = np.clip(3*np.sin(n*a), -1, 1) * 0.07
    return np.maximum(rr - (R0 + teeth), np.abs(py) - h)

def carousel_sdf(x, y, z, t, roof=True, plat=True, horses=True):
    w = wang(t)
    lr = np.sqrt(x*x + z*z)
    a = np.arctan2(z, x) - w
    sec = 2*np.pi/NH
    k = np.floor((a + sec/2) / sec)
    al = a - k*sec
    kk = np.mod(k, NH)
    ca, sa = np.cos(al), np.sin(al)
    # zemin + platform
    d, m = y - GY, full(x, 27)
    if plat:
        pl = cyl_y(x, y - 0.15, z, RP, 0.15)
        d, m = U(d, m, pl, full(x, 28))
        skirt = np.maximum(np.abs(lr - RP + 0.05) - 0.05, np.abs(y - (GY + 0.0)/2) - (-GY)/2)
        d, m = U(d, m, skirt, full(x, 24))
    else:   # kesit: platformun yalnız dış halkası
        pl = np.maximum(cyl_y(x, y - 0.15, z, RP, 0.15), 3.0 - lr)
        d, m = U(d, m, pl, full(x, 28))
    # orta direk
    d, m = U(d, m, cyl_y(x, y - 2.8, z, 0.45, 2.8), full(x, 29))
    # tahrik: büyük dişli (platforma bağlı) + küçük dişli + motor
    d, m = U(d, m, gear(x, y + 0.35, z, GR, 24, w, 0.14), full(x, 25))
    pa = -w * GR / PR
    d, m = U(d, m, gear(x - PX, y + 0.35, z, PR, 7, pa, 0.14), full(x, 21))
    d, m = U(d, m, cyl_y(x - PX, y + 0.05, z, 0.07, 0.2), full(x, 13))
    d, m = U(d, m, cyl_y(x - PX - 0.05, y - 0.25, z, 0.32, 0.18), full(x, 24))
    # atlar (iki halka), direkler, krank
    lt = lr * sa
    for inner, R in (((False, ROUT), (True, RIN)) if horses else ()):
        lx = lr * ca - R
        ph = CS * t + kk * (np.pi/2) + (np.pi if inner else 0.0)
        h = 1.75 + THR * np.sin(ph)
        yy = y - h
        body = capsule(lt, yy, lx, (-0.42, 0, 0), (0.40, 0.02, 0), 0.22)
        neck = capsule(lt, yy, lx, (0.36, 0.08, 0), (0.58, 0.48, 0), 0.12)
        head = capsule(lt, yy, lx, (0.58, 0.50, 0), (0.86, 0.38, 0), 0.10)
        legs = np.minimum(
            np.minimum(capsule(lt, yy, np.abs(lx) - 0.1, (0.30, -0.1, 0), (0.58, -0.42, 0), 0.055),
                       capsule(lt, yy, np.abs(lx) - 0.1, (-0.32, -0.1, 0), (-0.62, -0.40, 0), 0.055)),
            capsule(lt, yy, lx, (-0.45, 0.05, 0), (-0.72, -0.22, 0), 0.045))
        hb = np.minimum(np.minimum(body, neck), np.minimum(head, legs))
        hm = (20 + np.mod(kk + (1 if inner else 0), 4)).astype(np.int32)
        s = hb < d; d = np.where(s, hb, d); m = np.where(s, hm, m)
        ytop = YC + THR * np.sin(ph)
        pole = np.maximum(np.sqrt(lt*lt + lx*lx) - 0.05, np.maximum(h - 1.05 - y, y - ytop))
        d, m = U(d, m, pole, full(x, 29))
        # krank: dirsek + pim
        # dirsek: mil merkezinden pime uzanan kapsül (lt-y düzleminde)
        ex, ey = THR*np.cos(ph), THR*np.sin(ph)
        pax, pay = lt, y - YC
        hh = np.clip((pax*ex + pay*ey) / (THR*THR), 0, 1)
        web = np.sqrt((pax - ex*hh)**2 + (pay - ey*hh)**2 + np.maximum(np.abs(lx) - 0.07, 0)**2) - 0.09
        d, m = U(d, m, web, full(x, 7))
        rod = np.sqrt((np.maximum(np.abs(lt - ex/2) - np.abs(ex)/2, 0))**2 + (y - YC - ey)**2 + lx*lx) - 0.05
        d, m = U(d, m, rod, full(x, 29))
    # radyal krank milleri
    if horses: shaft = np.maximum(np.sqrt(lt*lt + (y - YC)**2) - 0.08, np.abs(lr - (ROUT + 0.45) / 2 - 0.1) - (ROUT + 0.45) / 2 + 0.25)
    if horses: d, m = U(d, m, shaft, full(x, 24))
    if roof:
        cone = (lr/5.8 + (y - 5.6)/1.7 - 1) * 0.85
        rf = np.maximum(cone, 5.6 - y)
        d, m = U(d, m, rf, full(x, 30))
        val = np.maximum(np.abs(lr - 5.75) - 0.05, np.abs(y - 5.42) - 0.2)
        d, m = U(d, m, val, full(x, 30))
        d, m = U(d, m, np.sqrt(x*x + (y - 7.4)**2 + z*z) - 0.22, full(x, 29))
    return d, m

class Scene:
    maxd = 60.0; steps = 110; k = 0.8; fog = 0.0; amb = 0.35
    light = np.array([0.5, 0.8, 0.55])
    light_theme = True
    roof = True; plat = True; horses = True
    def sdf(self, x, y, z, t): return carousel_sdf(x, y, z, t, self.roof, self.plat, self.horses)
    def background(self, t): return sky(t)
    def post(self, ch, col, ctx):
        idx, P, m, t = ctx['idx'], ctx['P'], ctx['mat'], ctx['t']
        # tente: kırmızı-krem dilimler
        s = m == 30
        ang = np.arctan2(P[s, 2], P[s, 0]) - wang(t)
        red = np.sin(ang * 16) > 0
        col[idx[s][red]] = np.array([0.88, 0.30, 0.28])
        # direkler: burgulu pirinç
        s = m == 29
        tw = frac(P[s, 1] * 2.5 + np.arctan2(P[s, 2], P[s, 0]) * 0.3) < 0.5
        ch[idx[s][tw]] = ord('/')
        # ahşap platform: tahta çizgileri
        s = m == 28
        rr = np.sqrt(P[s, 0]**2 + P[s, 2]**2)
        ln = frac(rr * 2.0) < 0.12
        ch[idx[s][ln]] = ord('=')
        # dişliler: dış diş halkası koyu, gövde açık ve kollu
        w = wang(t)
        for mm, cx0, R0, ang, nsp in ((25, 0.0, GR, w, 6), (21, PX, PR, -w*GR/PR, 3)):
            s = (m == mm) if mm == 25 else ((m == mm) & (P[:, 1] < 0))
            if not s.any(): continue
            qx, qz = P[s, 0] - cx0, P[s, 2]
            rr = np.sqrt(qx*qx + qz*qz); aa = np.arctan2(qz, qx) - ang
            rim = rr > R0 - 0.16
            spoke = np.abs(np.sin(aa * nsp / 2)) < 0.18
            hub = rr < 0.25 * R0 + 0.08
            dark = rim | spoke | hub
            ii = idx[s]
            ch[ii] = np.where(dark, ord('#'), ord('.'))
            base = np.array([0.18, 0.20, 0.28]) if mm == 25 else np.array([0.85, 0.55, 0.10])
            col[ii] = np.where(dark[:, None], base[None], (base*0.4 + 0.55)[None])
    def particles(self, t):
        # tente kenarında yanıp sönen ampuller
        if not self.roof: return []
        n = 72
        a = np.arange(n) * 2*np.pi/n + wang(t)
        P = np.stack([5.82*np.cos(a), np.full(n, 5.25), 5.82*np.sin(a)], 1)
        on = ((np.arange(n) + int(t * 6)) % 3) == 0
        c = np.where(on, ord('*'), ord('o'))
        k = np.where(on[:, None], np.array([0.95, 0.45, 0.20])[None], np.array([0.85, 0.65, 0.25])[None])
        return [(P, c, k)]
    def labels(self, t): return []
    def extra(self, t, ch, col, dist): clouds(t, ch, col, dist)

def clouds(t, ch, col, dist):
    empty = ~np.isfinite(dist) & (ch == 32)
    x = COL / COLS; y = ROW / ROWS
    v = (np.sin((x*3.1 + t*0.02)*6.28 + np.sin(y*9)) * np.sin(y*14 + 0.5) +
         0.6*np.sin((x*7.3 - t*0.03)*6.28 + y*21))
    cl = empty & (v > 0.75) & (y < 0.5)
    h = hash1(ROW.astype(float), COL.astype(float))
    ch[cl] = np.where(h[cl] < 0.5, ord('~'), ord('-'))
    col[cl] = np.array([0.66, 0.74, 0.86])

class S1(Scene):  # açılış
    dur = 7.0
    def cam(self, t):
        a = 0.5 + 0.05*t
        dd = 12.5 - 0.25*t
        return camera((dd*math.sin(a), 3.4 - 0.05*t, dd*math.cos(a)), (0, 2.5, 0), 1.75)

class S2(Scene):  # dişliler (kesit: platform açık)
    dur = 12.0
    plat = False; horses = False; roof = False
    def cam(self, t):
        a = 0.6 + 0.03*t
        return camera((PX*0.5 + 4.2*math.cos(a), 2.6, 4.2*math.sin(a)), (PX*0.5, -0.4, 0.0), 1.7)
    def labels(self, t):
        w = wang(t)
        return [((PX, -0.35, 0.5), _t("KÜÇÜK DİŞLİ")), ((PX + 0.3, -0.1, 0.0), _t("MOTOR")),
                ((GR*math.cos(w + 2.2), -0.35, GR*math.sin(w + 2.2)), _t("BÜYÜK DİŞLİ"))]
    def particles(self, t):
        # temas noktasında küçük kıvılcımlar
        rng = np.random.default_rng(int(abs(t)*10) + 3)
        q = 10
        P = np.stack([np.full(q, GR + 0.05) + rng.uniform(-0.05, 0.05, q), -0.2 + rng.uniform(-0.1, 0.1, q), rng.uniform(-0.15, 0.15, q)], 1)
        return [(P, np.full(q, ord("'")), np.tile([0.9, 0.4, 0.15], (q, 1)))]

class S3(Scene):  # krank mili (kesit: tente açık)
    dur = 13.0
    roof = False
    def cam(self, t):
        w = wang(t); a = w + 0.22
        return camera(((ROUT + 1.7)*math.cos(a), 5.9, (ROUT + 1.7)*math.sin(a)),
                      ((ROUT - 0.6)*math.cos(w + 0.02), 4.85, (ROUT - 0.6)*math.sin(w + 0.02)), 1.5)
    def labels(self, t):
        w = wang(t)
        ph = float(phase(0, False, t))
        ca, sa = math.cos(w), math.sin(w)
        tx, tz = -sa, ca
        pin = (ROUT*ca + THR*math.cos(ph)*tx, YC + THR*math.sin(ph), ROUT*sa + THR*math.cos(ph)*tz)
        rm = (ROUT + RIN) / 2 - 0.4
        return [((rm*ca, YC, rm*sa), _t("KRANK MİLİ")), (pin, _t("DİRSEK")),
                ((ROUT*ca, float(horse_h(0, False, t)) + 1.3, ROUT*sa), _t("DİREK"))]
    def particles(self, t):
        base = Scene.particles(self, t)
        # dirseğin çizdiği daire
        w = wang(t); ca, sa = math.cos(w), math.sin(w)
        u = np.linspace(0, 2*np.pi, 28, endpoint=False)
        P = np.stack([ROUT*ca + THR*np.cos(u)*(-sa), YC + THR*np.sin(u), ROUT*sa + THR*np.cos(u)*ca], 1) * 1.0
        P[:, 0] += 0.12*ca; P[:, 2] += 0.12*sa
        return base + [(P, np.full(len(u), ord('.')), np.tile([0.92, 0.40, 0.20], (len(u), 1)))]

class S4(Scene):  # dalga
    dur = 12.0
    def cam(self, t):
        return camera((0.4 - 0.04*t, 2.3, 10.0), (0.2, 2.1, 0), 1.75)
    def particles(self, t):
        base = Scene.particles(self, t)
        P, C, K = [], [], []
        for k in range(NH):
            p = horse_world(k, False, t)
            if p[2] < 0: continue
            v = math.cos(float(phase(k, False, t)))
            for j in range(3):
                P.append(p + np.array([0.0, (1.0 + 0.22*j) * (1 if v > 0 else -1) + (0.0 if v > 0 else -0.2), 0.6]))
                C.append(ord('^' if v > 0 else 'v') if j == 2 else ord('|'))
                K.append([0.90, 0.35, 0.20] if v > 0 else [0.20, 0.40, 0.75])
        if not P: return base
        return base + [(np.array(P), np.array(C), np.array(K, float))]

class S5(Scene):  # dış at daha hızlı + kapanış
    dur = 13.0
    roof = False
    def cam(self, t):
        return camera((0.5, 15.5 - 0.15*t, 7.5), (0, 0.6, 0.4), 1.7)
    def particles(self, t):
        out = []
        for inner, colr, ch_ in ((True, [0.05, 0.55, 0.60], ord('@')), (False, [0.92, 0.28, 0.18], ord('@'))):
            r = RIN if inner else ROUT
            u = np.tile(np.linspace(0.15, 2.6, 80), 3); rr = r + np.repeat([-0.09, 0.0, 0.09], 80)
            a = wang(t - u)
            P = np.stack([rr*np.cos(a), np.full(240, 4.5), rr*np.sin(a)], 1)
            out.append((P, np.full(240, ch_), np.tile(colr, (240, 1))))
        return out
    def labels(self, t):
        if t > self.dur - 3.6: return []
        return [(horse_world(0, True, t, 0.5), _t("İÇ AT")), (horse_world(0, False, t, 0.5), _t("DIŞ AT"))]
    def extra(self, t, ch, col, dist):
        clouds(t, ch, col, dist)
        tl = t - (self.dur - 3.4)
        if tl <= 0: return
        band = (ROW >= LOGO_R0 - 2) & (ROW <= LOGO_R1 + 2)
        ch[band] = 32
        s = LOGO_MASK & (COL < (tl / 1.0) * COLS)
        wv = 0.5 + 0.5*np.sin(COL[s]*0.25 - ROW[s]*0.12 + t*3)
        h = hash1(ROW[s].astype(float), COL[s].astype(float), math.floor(t*6))
        ch[s] = ords("@#%&$8")[(h*6).astype(int)]
        col[s] = np.array([0.12, 0.18, 0.40])[None]*(1 - wv[:, None]) + np.array([0.85, 0.25, 0.15])[None]*wv[:, None]

def _logo():
    from PIL import Image, ImageDraw, ImageFont
    im = Image.new('L', (COLS, ROWS), 0)
    f = ImageFont.truetype(SANS_B, 200)
    for txt, yy, wcells in (("KOZMOS", round(15*ROWS/96), round(70*COLS/90)), ("LAB", round(26*ROWS/96), round(34*COLS/90))):
        d0 = ImageDraw.Draw(Image.new('L', (10, 10)))
        bb = d0.textbbox((0, 0), txt, font=f)
        tmp = Image.new('L', (bb[2]-bb[0]+8, bb[3]-bb[1]+8), 0)
        ImageDraw.Draw(tmp).text((4-bb[0], 4-bb[1]), txt, fill=255, font=f)
        hcells = max(1, round(tmp.height * wcells / tmp.width * CW / CH))
        tmp = tmp.resize((wcells, hcells), Image.LANCZOS)
        im.paste(tmp, ((COLS - wcells)//2, yy), tmp)
    a = np.asarray(im) > 90
    a = a | np.roll(a, 1, 1)
    return a.reshape(-1)
LOGO_MASK = _logo()
_rows = ROW[LOGO_MASK]; LOGO_R0, LOGO_R1 = int(_rows.min()), int(_rows.max())

SCENES = [S1(), S2(), S3(), S4(), S5()]
