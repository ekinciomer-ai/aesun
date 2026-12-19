import sys as _sy, os as _oo; _sy.path.insert(0, _oo.path.join(_oo.path.dirname(_oo.path.abspath(__file__)), '..', 'ortak'))
from dil import t as _t, yukle; t = _t; yukle(_oo.path.join(_oo.path.dirname(_oo.path.abspath(__file__)), 'ceviri_en.json'))
# Kozmos Lab ASCII (açık tema): "Çarpışan otolar elektriği nereden alır?"
import numpy as np, math
from engine import *

def full(x, m): return np.full(x.shape, m, np.int32)
def frac(v): return v - np.floor(v)

AX, AZ = 7.0, 5.0      # pist yarı boyları
YC = 4.4               # tavan tel ağı yüksekliği
NCAR = 5
CR = 0.62              # tampon yarıçapı

class Car:
    """Bir arabanın konumu ve yönü (zamanla)."""
    def __init__(self, k):
        self.k = k; self.ph = k * 1.37; self.ax = 4.6 - 0.35*k; self.az = 3.2 - 0.2*(k % 3)
        self.wx = 0.33 + 0.05*k; self.wz = 0.47 + 0.04*((k*3) % 5)
    def pos(self, t):
        return np.array([self.ax*math.sin(self.wx*t + self.ph), 0.0, self.az*math.sin(self.wz*t + 2*self.ph)])
    def head(self, t):
        a = self.pos(t + 0.05) - self.pos(t - 0.05)
        return -math.atan2(a[2], a[0])

class Crash:
    """S4: iki araba karşı karşıya gelir, çarpışır, savrulur."""
    TC = 4.2
    def __init__(self, k): self.k = k
    def pos(self, t):
        s = -1 if self.k == 0 else 1
        if t < self.TC: x = s*(4.2 - 0.8*t)
        else:
            u = t - self.TC
            x = s*(4.2 - 0.8*self.TC + 1.5*(1 - math.exp(-u*1.6)))
        z = 0.15*s
        if t > self.TC: z += s*0.9*(1 - math.exp(-(t - self.TC)*1.2))
        return np.array([x, 0.0, z])
    def head(self, t):
        h = 0.0 if self.k == 0 else math.pi
        if t > self.TC: h += (1 if self.k == 0 else -1) * 0.6*(1 - math.exp(-(t - self.TC)*1.4))
        return h
    def squash(self, t):
        return max(0.0, 1 - abs(t - self.TC)/0.35)

def car_sdf(x, y, z, P, h, col, squash=0.0):
    lx, lz = rot_y(x - P[0], z - P[2], h)
    # tampon: yatay, şişkin halka (kauçuk)
    r = np.sqrt((lx/1.25)**2 + (lz/0.95)**2) * 0.95
    q = np.sqrt((r - CR*(1 - 0.18*squash))**2 + (y - 0.28)**2) - 0.2
    d, m = q, full(x, 25)
    # gövde
    body = box(lx, y - 0.55, lz, 1.0, 0.3, 0.72)
    d, m = U(d, m, body, full(x, col))
    seat = box(lx + 0.35, y - 0.95, lz, 0.18, 0.35, 0.55)
    d, m = U(d, m, seat, full(x, col))
    # sürücü
    head = np.sqrt((lx + 0.05)**2 + (y - 1.3)**2 + lz*lz) - 0.22
    d, m = U(d, m, head, full(x, 23 if col != 23 else 22))
    # direk + fırça (arkada)
    pole = np.maximum(np.sqrt((lx + 0.85)**2 + lz*lz) - 0.05, np.maximum(0.8 - y, y - YC + 0.12))
    d, m = U(d, m, pole, full(x, 12))
    brush = box(lx + 0.85, y - YC + 0.1, lz, 0.18, 0.05, 0.12)
    d, m = U(d, m, brush, full(x, 29))
    return d, m

def arena_sdf(x, y, z, t, ceil=True):
    ins = np.maximum(np.abs(x) - AX, np.abs(z) - AZ) < 0
    d, m = y, np.where(ins, 13, 26).astype(np.int32)            # metal pist zemini (koyu), dışı beton
    rim = np.maximum(np.maximum(np.abs(x) - AX - 0.5, np.abs(z) - AZ - 0.5), -np.maximum(np.abs(x) - AX, np.abs(z) - AZ))
    rim = np.maximum(rim, y - 0.55)
    d, m = U(d, m, rim, full(x, 25))                             # lastik çit
    for sx in (-1, 1):
        for sz in (-1, 1):
            d, m = U(d, m, cyl_y(x - sx*(AX + 0.25), y - 2.6, z - sz*(AZ + 0.25), 0.16, 2.6), full(x, 24))
    if ceil:
        gx = np.abs(frac(x/0.7) - 0.5)*0.7; gz = np.abs(frac(z/0.7) - 0.5)*0.7
        inside = np.maximum(np.abs(x) - AX - 0.3, np.abs(z) - AZ - 0.3)
        wire = np.maximum(np.minimum(gx, gz) - 0.03, np.maximum(np.abs(y - YC) - 0.03, inside))
        d, m = U(d, m, wire, full(x, 12))
        frame = np.maximum(np.maximum(np.abs(np.abs(x) - AX - 0.3) - 0.08, np.abs(z) - AZ - 0.4), np.abs(y - YC - 0.05) - 0.08)
        frame2 = np.maximum(np.maximum(np.abs(np.abs(z) - AZ - 0.3) - 0.08, np.abs(x) - AX - 0.4), np.abs(y - YC - 0.05) - 0.08)
        d, m = U(d, m, np.minimum(frame, frame2), full(x, 24))
    return d, m

def sky(t):
    k = (ROW / ROWS)[:, None]
    top = np.array([0.86, 0.90, 0.97]); bot = np.array([0.99, 0.95, 0.88])
    return top[None] * (1 - k) + bot[None] * k

CARS = [Car(k) for k in range(NCAR)]
COLS_ = [20, 21, 22, 23, 20]

class Scene:
    maxd = 60.0; steps = 240; k = 0.9; fog = 0.0; amb = 0.35
    light = np.array([0.4, 0.9, 0.5])
    light_theme = True
    ceil = True
    def cars(self): return CARS
    def sdf(self, x, y, z, t):
        d, m = arena_sdf(x, y, z, t, self.ceil)
        for c, cc in zip(self.cars(), COLS_):
            sq = c.squash(t) if hasattr(c, 'squash') else 0.0
            d2, m2 = car_sdf(x, y, z, c.pos(t), c.head(t), cc, sq)
            d, m = U(d, m, d2, m2)
        return d, m
    def background(self, t): return sky(t)
    def post(self, ch, col, ctx):
        idx, P, m, t = ctx['idx'], ctx['P'], ctx['mat'], ctx['t']
        s = m == 13                                             # zemin: plaka dikişleri
        if s.any():
            seam = (frac(P[s, 0]/1.4) < 0.04) | (frac(P[s, 2]/1.4) < 0.04)
            ch[idx[s][seam]] = ord('+')
    def tips(self, t):
        out = []
        for c in self.cars():
            P = c.pos(t); h = c.head(t)
            out.append(np.array([P[0] - 0.85*math.cos(h), YC - 0.05, P[2] + 0.85*math.sin(h)]))
        return out
    def sparks(self, t):
        P, C, K = [], [], []
        for i, tp in enumerate(self.tips(t)):
            for j in range(4):
                hh = hash1(float(i*7 + j), math.floor(t*14))
                if hh < 0.45: continue
                a = hh*12.0
                P.append(tp + np.array([0.25*math.cos(a), -0.12 - 0.15*hh, 0.25*math.sin(a)]))
                C.append(ord('*' if hh > 0.75 else "'")); K.append([0.98, 0.72, 0.15])
        return [(np.array(P), np.array(C), np.array(K, float))] if P else []
    def particles(self, t): return self.sparks(t)
    def labels(self, t): return []
    def extra(self, t, ch, col, dist): pass

def pole_pts(c, t, n=8):
    P = c.pos(t); h = c.head(t)
    bx, bz = P[0] - 0.85*math.cos(h), P[2] + 0.85*math.sin(h)
    return [np.array([bx, YC - (YC - 0.8)*j/(n - 1), bz]) for j in range(n)]

class S1(Scene):  # açılış: üstten genel bakış
    dur = 8.0
    def cam(self, t):
        a = 0.6 + 0.03*t
        return camera((13.0*math.sin(a), 6.5 - 0.1*t, 13.0*math.cos(a)), (0, 1.0, 0), 1.6)

class S2(Scene):  # direk ve tavan
    dur = 12.0
    def cam(self, t):
        P = CARS[0].pos(t)
        return camera((P[0] + 5.0, 2.0, P[2] + 5.6), (P[0] - 0.6, 2.6, P[2]), 1.5)
    def labels(self, t):
        c = CARS[0]; tp = self.tips(t)[0]; pp = pole_pts(c, t)
        return [(tp + np.array([0.6, 0.02, 0.4]), _t("TAVAN TEL AĞI")), (pp[4], _t("DİREK")), (tp + np.array([0, -0.08, 0]), _t("FIRÇA"))]

class S3(Scene):  # devre: tavan → direk → motor → teker → zemin
    dur = 13.0
    def cam(self, t):
        P = CARS[1].pos(t)
        return camera((P[0] + 1.0, 2.4, P[2] + 6.4), (P[0], 1.9, P[2]), 1.55)
    def labels(self, t):
        c = CARS[1]; P = c.pos(t); pp = pole_pts(c, t)
        return [(pp[0] + np.array([1.2, 0.03, 0]), _t("TAVAN")), (P + np.array([0, 0.55, 0.7]), _t("MOTOR")),
                (P + np.array([1.4, 0.0, 0.8]), _t("ZEMİN"))]
    def particles(self, t):
        base = self.sparks(t)
        c = CARS[1]; P = c.pos(t); pp = pole_pts(c, t, 10)
        path = pp + [P + np.array([0, 0.5, 0]), P + np.array([0.2, 0.05, 0.5])] + \
               [P + np.array([0.5 + 0.45*j, 0.02, 0.5]) for j in range(1, 7)]
        path = np.array(path)
        n = len(path); ph = (t*4.0) % 1.0
        Q, C, K = [], [], []
        for i in range(n - 1):
            for f in (ph, (ph + 0.5) % 1):
                Q.append(path[i]*(1 - f) + path[i + 1]*f)
                C.append(ord('v' if i < 9 else '>'))
                K.append([0.92, 0.45, 0.15] if i < 10 else [0.20, 0.42, 0.85])
        return base + [(np.array(Q), np.array(C), np.array(K, float))]

class S4(Scene):  # çarpışma
    dur = 12.0
    ceil = False
    CR2 = [Crash(0), Crash(1)]
    def cars(self): return self.CR2
    def cam(self, t):
        return camera((0.6, 3.2, 6.8), (0, 0.7, 0), 1.6)
    def labels(self, t):
        if t < 1.0: return []
        P = self.CR2[0].pos(t); h = self.CR2[0].head(t)
        return [(P + np.array([0.9*math.cos(h), 0.3, 0.6]), _t("TAMPON"))]
    def tips(self, t): return []
    def particles(self, t):
        tc = Crash.TC
        if not (tc - 0.05 < t < tc + 1.2): return []
        u = (t - tc)/1.2
        P, C, K = [], [], []
        for j in range(18):
            a = j/18*2*math.pi
            P.append(np.array([0.0 + 1.2*u*math.cos(a), 0.4 + 0.8*u*abs(math.sin(a)), 0.0 + 1.2*u*math.sin(a)]))
            C.append(ord('*' if j % 2 else '+')); K.append([0.95, 0.45, 0.2])
        return [(np.array(P), np.array(C), np.array(K, float))]

class S5(Scene):  # kapanış
    dur = 12.0
    def cam(self, t):
        return camera((0.4, 7.0 + 0.2*t, 15.0), (0, 1.6, 0), 1.75)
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
