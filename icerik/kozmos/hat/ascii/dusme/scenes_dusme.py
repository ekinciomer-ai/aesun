import sys as _sy, os as _oo; _sy.path.insert(0, _oo.path.join(_oo.path.dirname(_oo.path.abspath(__file__)), '..', 'ortak'))
from dil import t as _t, yukle; t = _t; yukle(_oo.path.join(_oo.path.dirname(_oo.path.abspath(__file__)), 'ceviri_en.json'))
# Kozmos Lab ASCII (açık tema): "Düşme kulesinde seni kim durdurur?" — 1 birim = 3 m
import numpy as np, math
from engine import *

def full(x, m): return np.full(x.shape, m, np.int32)
UM = 3.0                      # metre / birim
TOP, FREN, DIP = 55.0, 20.0, 5.0   # m: tepe, fren bölgesi başı, duruş
KULE = 20.5                   # kule yüksekliği (birim)
def _dusus():
    y, v, dt, Y, V = TOP, 0.0, 0.01, [], []
    while y > DIP + 0.02 and len(Y) < 3000:
        Y.append(y); V.append(v)
        if y > FREN: v += 9.81*dt
        else: v = max(0.35, math.sqrt(2*9.81*(TOP-FREN)*max(0.0, (y-DIP)/(FREN-DIP))))
        y -= v*dt
    return np.array(Y), np.array(V)
DY, DV = _dusus(); DT = np.arange(len(DY))*0.01
def dusus(t): return (float(np.interp(t, DT, DY)), float(np.interp(t, DT, DV)) if t < DT[-1] else 0.0) if t > 0 else (TOP, 0.0)

def kule_sdf(x, y, z, sonsuz=0.0, zemin=True):
    a, c = np.abs(x), np.abs(z)
    if zemin:
        d, m = y, np.where((a < 7) & (c < 7), 26, 27).astype(np.int32)
        h = np.maximum(y - KULE, -y)
    else:
        d, m = full(x, 0) + 50.0, full(x, 26); h = -50.0*np.ones_like(x)
    yy = y + sonsuz
    dik = np.maximum(np.sqrt((a-0.72)**2 + (c-0.72)**2) - 0.13, h)      # 4 dikme
    d, m = U(d, m, dik, full(x, 24))
    per = 1.6; q = (yy/per) - np.floor(yy/per); ym = (q-0.5)*per
    u, w = np.minimum(a, c), np.maximum(a, c)
    yat = np.maximum(np.maximum(np.sqrt((w-0.72)**2 + (np.abs(ym)-per/2)**2) - 0.07, u-0.75), h)
    s = np.where(a > c, z, x)                                           # çapraz bağ
    cap = np.maximum(np.maximum(np.sqrt((w-0.72)**2 + (0.74*(np.abs(s)*per/1.44*1.0 - np.abs(ym)))**2) - 0.055, u-0.75), h)
    d, m = U(d, m, yat, full(x, 12)); d, m = U(d, m, cap, full(x, 12))
    if zemin:
        d, m = U(d, m, box(x, y-KULE-0.25, z, 1.25, 0.28, 1.25), full(x, 20))   # tepe başlığı
        d, m = U(d, m, box(x, y-0.25, z, 2.6, 0.25, 2.6), full(x, 13))          # platform
    return d, m

def fin_sdf(x, y, z, d, m):      # bakır levhalar: dört yüzde, kuleden dışa
    a, c = np.abs(x), np.abs(z); u, w = np.minimum(a, c), np.maximum(a, c)
    lev = box(u, y-3.9, w-1.12, 0.035, 2.75, 0.3)
    return U(d, m, lev, full(x, 6))

def koltuk_sdf(x, y, z, yg, koltuk=True, kalk=0.0):
    a, c = np.abs(x), np.abs(z); u, w = np.minimum(a, c), np.maximum(a, c); v = y - yg
    halka = np.maximum(np.maximum(np.abs(w-1.62)-0.12, np.abs(np.abs(v-0.35)-0.75)-0.09), u-1.74)
    d, m = halka, full(x, 20)
    # mıknatıs çiftleri: levhanın iki yanında N/S sıra
    for i in range(4):
        d, m = U(d, m, box(u-0.17, v-(-0.22+i*0.38), w-1.28, 0.07, 0.17, 0.16), full(x, 7 + i % 2))
    if koltuk:
        uu = np.abs(u-0.85)
        d, m = U(d, m, box(u-0.85, v-0.55, w-1.86, 0.72, 0.95, 0.09), full(x, 24))        # sırt
        d, m = U(d, m, box(uu-0.4, v+0.05, w-2.2, 0.3, 0.09, 0.32), full(x, 21))          # oturak
        for k, (uk, mk) in enumerate(((0.45, 22), (1.25, 23))):
            g = capsule(u, v, w, (uk, 0.12, 2.15), (uk, 0.75, 2.08), 0.17); d, m = U(d, m, g, full(x, mk))
            b = np.sqrt((u-uk)**2 + (v-1.12-kalk)**2 + (w-2.1)**2) - 0.19; d, m = U(d, m, b, full(x, 28))
            d, m = U(d, m, capsule(u, v, w, (uk, 0.1, 2.4), (uk, -0.45-0.0*kalk, 2.55+kalk), 0.09), full(x, 24))
            d, m = U(d, m, capsule(u, v, w, (uk-0.2, 0.7, 2.15), (uk-0.24, 0.55+3.2*kalk, 2.5), 0.06), full(x, mk))
            d, m = U(d, m, capsule(u, v, w, (uk+0.2, 0.7, 2.15), (uk+0.24, 0.55+3.2*kalk, 2.5), 0.06), full(x, mk))
    return d, m

def kanca_sdf(x, y, z, yk, d, m, acik=0.0):
    v = y - yk; a = np.abs(x)
    c = np.abs(z); u, w = np.minimum(a, c), np.maximum(a, c)
    d, m = U(d, m, np.maximum(np.maximum(np.abs(w-1.5)-0.2, np.abs(v)-0.16), u-1.7), full(x, 21))
    d, m = U(d, m, capsule(u, v, w, (0.0, 0, 1.5), (0.0+acik*0.35, -0.75, 1.62), 0.1), full(x, 13))
    d, m = U(d, m, np.maximum(np.sqrt(u*u + (w-1.5)**2) - 0.05, np.maximum(-v, y-KULE)), full(x, 25))   # halat
    return d, m

def sky(t):
    k = (ROW / ROWS)[:, None]
    top = np.array([0.86, 0.90, 0.97]); bot = np.array([0.99, 0.95, 0.88])
    return top[None] * (1 - k) + bot[None] * k

class Scene:
    maxd = 90.0; steps = 200; k = 0.85; fog = 0.0; amb = 0.35
    light = np.array([0.45, 0.8, 0.6]); light_theme = True
    kalk0 = 0.0; zemin = True; koltuk = True
    def konum(self, t): return dusus(t)                  # (m, m/s)
    def kanca(self, t): return None                       # (m, açıklık)
    def yuk(self, t): return max(0.0, self.konum(t)[0]-DIP)
    def hiz(self, t): return abs(self.konum(t)[1])*3.6
    def sdf(self, x, y, z, t):
        ym, v = self.konum(t)
        d, m = kule_sdf(x, y, z)
        d, m = fin_sdf(x, y, z, d, m)
        d2, m2 = koltuk_sdf(x, y, z, ym/UM, self.koltuk, 0.12*min(1.0, v/12.0))
        d, m = U(d, m, d2, m2)
        k = self.kanca(t)
        if k: d, m = kanca_sdf(x, y, z, k[0]/UM + 1.95, d, m, k[1])
        return d, m
    def background(self, t): return sky(t)
    def post(self, ch, col, ctx): pass
    def particles(self, t): return []
    def labels(self, t): return []
    def extra(self, t, ch, col, dist): pass

class S1(Scene):  # açılış: yüksel, bekle, düş
    dur = 9.0
    def konum(self, t):
        if t < 3.4: return DIP + (TOP-DIP)*(0.5-0.5*math.cos(math.pi*t/3.4)), 14.0*math.sin(math.pi*t/3.4)*0.8
        return dusus(t-4.2)
    def kanca(self, t): return (self.konum(t)[0] if t < 4.2 else TOP), (0.0 if t < 4.2 else 1.0)
    def cam(self, t):
        a = 0.5 + 0.03*t
        return camera((22*math.sin(a), 3.2, 22*math.cos(a)), (0, 9.6, 0), 1.62)

class S2(Scene):  # halat + kanca, bırakış
    dur = 10.0
    def _b(self): return self.dur - 1.6
    def konum(self, t):
        b = self._b(); u = b - 1.2
        if t < u: return 30 + 25*(1-(1-t/u)**2), 6.0*(1-t/u)
        return dusus(t-b)
    def kanca(self, t): return (self.konum(t)[0] if t < self._b() else TOP), min(1.0, max(0.0, (t-self._b()+0.1)/0.15))
    def cam(self, t):
        yk = self.kanca(t)[0]/UM + 1.2
        return camera((5.6, yk+1.6, 8.2), (0, yk, 0), 1.6)
    def labels(self, t):
        yk = self.kanca(t)[0]/UM + 1.95
        return [(np.array([0, yk-0.45, 1.62]), _t("KANCA")), (np.array([0, yk+1.1, 1.5]), _t("ÇEKME HALATI"))][:2 if t < self._b()-2.2 else 1]

class S3(Scene):  # serbest düşüş: kamera koltukla iner
    dur = 11.0
    def konum(self, t):                              # gösterge ağır çekim: düşüş sahne boyuna yayılır
        u = 2.67*min(1.0, max(0.0, t/self.dur)); return TOP - 0.5*9.81*u*u, 9.81*u
    def yol(self, t): return (0.5*9.81*t*t if t < 2.65 else 34.4 + 26.0*(t-2.65))/UM
    def sdf(self, x, y, z, t):
        d, m = kule_sdf(x, y, z, sonsuz=-self.yol(t)*0.35, zemin=False)
        kalk = 0.10*min(1.0, t/0.8)*(1+0.25*math.sin(t*5))
        d2, m2 = koltuk_sdf(x, y, z, 0.0, True, kalk)
        return U(d, m, d2, m2)
    def cam(self, t):
        a = 0.55 + 0.05*t
        return camera((9.6*math.sin(a), 1.7, 9.6*math.cos(a)), (0, 0.25, 0), 1.6)
    def particles(self, t):
        P, C = [], []
        L = self.yol(t)
        for j in range(170):
            r = 3.2 + 4.0*float(hash1(float(j), 1.0)); a = 6.283*float(hash1(float(j), 2.0))
            y = (float(hash1(float(j), 3.0))*14 + L*0.9) % 14 - 7
            for k in range(3): P.append((r*math.sin(a), y+0.22*k, r*math.cos(a))); C.append(ord('|'))
        return [(np.array(P), np.array(C), np.tile(np.array([0.45, 0.58, 0.80]), (len(P), 1)))]
    def labels(self, t):
        return [(np.array([0.45, 1.3, 2.1]), _t("SEN VE KOLTUK: AYNI HIZ"))] if t > 1.0 else []

class S4(Scene):  # mıknatıs bakır levhanın yanından geçer (koltuklar sökülü kesit)
    dur = 13.0; koltuk = False
    def konum(self, t): return 16.5 - 8.6*(1-math.exp(-t/6.0))/(1-math.exp(-self.dur/6.0)), 27*math.exp(-t/3.2)
    def cam(self, t):
        y = self.konum(t)[0]/UM
        return camera((2.9, y+1.7, 5.2), (0.05, y+0.15, 1.0), 1.75)
    def labels(self, t):
        y = self.konum(t)[0]/UM
        L = [(np.array([0.2, y+0.55, 1.44]), _t("MIKNATIS")), (np.array([0, y-1.0, 1.42]), _t("BAKIR LEVHA"))]
        return L[:1] if t < 1.6 else (L if t < 5.5 else L + [(np.array([0.08, y+1.35, 1.2]), _t("AKIM"))])
    def particles(self, t):
        if t < 3.0: return []
        y = self.konum(t)[0]/UM; P, C, K = [], [], []
        for hal, sg in ((y-0.75, 1), (y+1.35, -1)):              # girdap akımı halkaları
            for r in (0.14, 0.23, 0.30):
                for j in range(40):
                    a = sg*(t*5) + j/40*6.283
                    P.append((0.08, hal+r*1.7*math.sin(a), 1.16+r*math.cos(a))); C.append(ord('@') if j % 4 else ord('#')); K.append((0.80, 0.08, 0.10) if j % 4 else (0.35, 0.02, 0.45))
        return [(np.array(P), np.array(C), np.array(K, float))]

class S5(Scene):  # duruş + kapanış
    dur = 12.0
    def konum(self, t): return dusus(t-0.5)
    def kanca(self, t): return TOP, 1.0
    def cam(self, t):
        return camera((9.5, 6.2, 15.5), (0, 5.4, 0), 1.6)
    def labels(self, t):
        y, v = self.konum(t)
        if t > self.dur-3.6 or y > FREN: return []
        return [(np.array([0, y/UM+0.3, 1.9]), _t("FREN: SÜRTÜNME YOK"))]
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
