import sys as _sy, os as _oo; _sy.path.insert(0, _oo.path.join(_oo.path.dirname(_oo.path.abspath(__file__)), '..', 'ortak'))
from dil import t as _t, yukle; t = _t; yukle(_oo.path.join(_oo.path.dirname(_oo.path.abspath(__file__)), 'ceviri_en.json'))
# Kozmos Lab ASCII (açık tema): "Korsan gemisini kim sallıyor?" (gondol / sallanan gemi)
import numpy as np, math
from engine import *

def full(x, m): return np.full(x.shape, m, np.int32)
YA = 7.4      # aks yüksekliği
R = 5.2       # aks → güverte mesafesi
RB = 6.1      # gövde altının yarıçapı (tekerleklerin sürttüğü yay)
ZW = 1.3      # gövde yarı genişliği
TR_ = 0.45    # tahrik tekerleği yarıçapı
W_ = 1.4      # sarkaç açısal hızı

def ship_sdf(x, y, z, th, lift=0.0):
    c, s = math.cos(th), math.sin(th)
    u = c*x + s*(y - YA); v = -s*x + c*(y - YA)          # gemi çerçevesi (aks merkezli)
    rr = np.sqrt(u*u + v*v)
    hull = np.maximum(np.maximum(rr - RB, v - (-R + 1.0)), np.abs(z) - ZW)
    d, m = hull, full(x, 20)
    deck = np.maximum(np.maximum(rr - RB + 0.15, np.abs(v - (-R + 1.05)) - 0.06), np.abs(z) - ZW - 0.05)
    d, m = U(d, m, deck, full(x, 28))
    # pruva / pupa direkleri
    for sx in (-1, 1):
        d, m = U(d, m, capsule(u, v, z, (sx*4.1, -R + 0.9, 0), (sx*4.7, -R + 2.6, 0), 0.16), full(x, 28))
    # koltuk sıraları + yolcular
    for i in range(-3, 4):
        uu = i*0.95
        seat = box(u - uu, v - (-R + 1.35), z, 0.12, 0.3, ZW - 0.15)
        d, m = U(d, m, seat, full(x, 24))
        for k, zz in enumerate((-0.75, 0.0, 0.75)):
            hd = np.sqrt((u - uu - 0.3)**2 + (v - (-R + 1.85 + lift))**2 + (z - zz)**2) - 0.2
            d, m = U(d, m, hd, full(x, 21 + (i + k) % 3))
    # taşıyıcı kollar (aks → güverte)
    for sz in (-1, 1):
        for sx in (-1, 1):
            d, m = U(d, m, capsule(u, v, z, (0, 0, sz*(ZW + 0.2)), (sx*3.0, -R + 1.0, sz*(ZW - 0.1)), 0.11), full(x, 24))
    return d, m

def frame_sdf(x, y, z):
    d, m = y, np.where(np.abs(x) < 9, 26, 27).astype(np.int32)
    for sz in (-1, 1):
        for sx in (-1, 1):
            d, m = U(d, m, capsule(x, y, z, (0, YA + 0.3, sz*2.0), (sx*5.4, 0, sz*2.6), 0.2), full(x, 12))
    d, m = U(d, m, cyl_y(x, z, y - YA, 0.28, 2.3), full(x, 13))        # aks (z boyunca)
    # tahrik: kaide + iki lastik tekerlek + motor
    d, m = U(d, m, box(x, y - 0.2, z, 1.6, 0.2, 0.9), full(x, 13))
    for sx in (-0.62, 0.62):
        d, m = U(d, m, cyl_y(x - sx, z, y - (YA - RB - TR_), TR_, 0.32), full(x, 25))
    d, m = U(d, m, box(x, y - 0.55, z - 1.3, 0.7, 0.35, 0.35), full(x, 24))
    return d, m

def sky(t):
    k = (ROW / ROWS)[:, None]
    top = np.array([0.86, 0.90, 0.97]); bot = np.array([0.99, 0.95, 0.88])
    return top[None] * (1 - k) + bot[None] * k

class Scene:
    maxd = 60.0; steps = 240; k = 0.9; fog = 0.0; amb = 0.35
    light = np.array([0.4, 0.9, 0.5])
    light_theme = True
    def amp(self, t): return 0.9
    def theta(self, t): return self.amp(t) * math.sin(W_ * t)
    def lift(self, t):
        a = self.amp(t); th = self.theta(t)
        return 0.18 * max(0.0, (abs(th)/a - 0.92)/0.08) if a > 1.0 else 0.0
    def sdf(self, x, y, z, t):
        d, m = frame_sdf(x, y, z)
        d2, m2 = ship_sdf(x, y, z, self.theta(t), self.lift(t))
        return U(d, m, d2, m2)
    def cars(self): return []
    def background(self, t): return sky(t)
    def post(self, ch, col, ctx): pass
    def contact(self, t):
        return np.array([0.0, YA - RB, 0.0])
    def particles(self, t):
        # tekerlek temasında kıvılcım/ok: gemi altından geçerken
        th = self.theta(t)
        if abs(th) > 0.35: return []
        om = self.amp(t) * W_ * math.cos(W_ * t)
        P, C, K = [], [], []
        for j in range(6):
            h = hash1(float(j), math.floor(t*12))
            P.append(np.array([(-1 if om > 0 else 1)*(0.2 + 0.25*j), YA - RB - 0.05 + 0.1*h, 0.9*(h - 0.5)]))
            C.append(ord('>' if om < 0 else '<')); K.append([0.92, 0.45, 0.15])
        return [(np.array(P), np.array(C), np.array(K, float))]
    def labels(self, t): return []
    def extra(self, t, ch, col, dist): pass

class S1(Scene):  # açılış: sallanan gemi
    dur = 9.0
    def amp(self, t): return 1.0
    def cam(self, t):
        a = 0.35 + 0.02*t
        return camera((11.5*math.sin(a), 4.6, 11.5*math.cos(a)), (0, 4.3, 0), 1.5)
    def particles(self, t): return []

class S2(Scene):  # alttaki tekerlekler
    dur = 12.0
    def amp(self, t): return 0.45
    def cam(self, t):
        return camera((3.2, 1.6, 5.2), (0, 1.0, 0), 1.5)
    def labels(self, t):
        return [(np.array([0.62, 1.2, 0.3]), _t("LASTİK TEKERLEK")), (np.array([0, 0.6, 1.3]), _t("MOTOR")),
                (np.array([-1.6, YA - RB + 0.4, 0.6]), _t("GÖVDE ALTI"))]

class S3(Scene):  # salınım büyür
    dur = 13.0
    def amp(self, t): return 0.35 + 0.95*min(1.0, t/11.0)
    def cam(self, t):
        return camera((1.0, 4.6, 13.5), (0, 4.4, 0), 1.5)
    def labels(self, t):
        th = self.theta(t); c, s = math.cos(th), math.sin(th)
        p = np.array([s*R, YA - c*R + 2.2, 0.0])
        return [(p, _t("HER GEÇİŞTE BİR İTİŞ"))] if t > 1.0 else []

class S4(Scene):  # tepede ağırlıksız an
    dur = 12.0
    def amp(self, t): return 1.35
    def cam(self, t):
        th = self.theta(t); c, s = math.cos(th), math.sin(th)
        P = np.array([s*R, YA - c*R, 0.0])
        return camera((P[0]*0.6 + 6.0, P[1]*0.6 + 3.0, 10.5), (P[0]*0.7, P[1]*0.7 + 1.4, 0), 1.55)
    def labels(self, t):
        if self.lift(t) <= 0.02: return []
        th = self.theta(t); c, s = math.cos(th), math.sin(th)
        return [(np.array([s*(R - 2.2), YA - c*(R - 2.2), 0.0]), _t("AĞIRLIKSIZ AN"))]
    def particles(self, t): return []

class S5(Scene):  # fren + kapanış
    dur = 12.0
    def amp(self, t): return 1.2*math.exp(-t/3.0) + 0.02
    def cam(self, t):
        return camera((0.4, 6.0 + 0.15*t, 15.0), (0, 3.9, 0), 1.65)
    def labels(self, t):
        return [(np.array([0.62, 1.2, 0.3]), _t("FREN"))] if 0.8 < t < 6.5 else []
    def extra(self, t, ch, col, dist):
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
