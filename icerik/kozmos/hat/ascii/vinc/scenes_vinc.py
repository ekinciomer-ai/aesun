import sys as _sy, os as _oo; _sy.path.insert(0, _oo.path.join(_oo.path.dirname(_oo.path.abspath(__file__)), '..', 'ortak'))
from dil import t as _t, yukle; t = _t; yukle(_oo.path.join(_oo.path.dirname(_oo.path.abspath(__file__)), 'ceviri_en.json'))
# Kozmos Lab ASCII (açık tema): "Kule vinç neden devrilmez, nasıl uzar?" — 1 birim = 3 m
import numpy as np, math
from engine import *

def full(x, m): return np.full(x.shape, m, np.int32)
UM = 3.0                      # metre / birim
KOL, ARKA = 13.0, 4.8         # uzun kol, kısa kol (birim)
def ease(u): u = min(1.0, max(0.0, u)); return u*u*(3-2*u)
def sinir(r): return min(18.0, 300.0/max(r, 1.0))      # t: 300 t·m sınıfı vinç, en çok 18 t

def kafes(x, y, z, y0, y1, g=0.5, per=1.0):
    """kare kesitli kafes kule parçası: 4 dikme + yatay + çapraz"""
    a, c = np.abs(x), np.abs(z); h = np.maximum(y - y1, y0 - y)
    d = np.maximum(np.sqrt((a-g)**2 + (c-g)**2) - 0.095, h)
    q = (y - y0)/per; ym = (q - np.floor(q) - 0.5)*per
    u, w = np.minimum(a, c), np.maximum(a, c)
    yat = np.maximum(np.maximum(np.sqrt((w-g)**2 + (np.abs(ym)-per/2)**2) - 0.055, u-g), h)
    s = np.where(a > c, z, x); k = per/(2*g)
    cap = np.maximum(np.maximum(np.sqrt((w-g)**2 + ((s*k - ym)/math.sqrt(1+k*k))**2) - 0.045, u-g), h)
    return np.minimum(d, np.minimum(yat, cap))

def kol_kafes(x, y, z, x0, x1):
    """üçgen kesitli kol: iki alt kiriş, bir üst kiriş, zikzak bağlar"""
    h = np.maximum(x - x1, x0 - x); c = np.abs(z); per = 1.3
    d = np.maximum(np.sqrt((c-0.34)**2 + y*y) - 0.085, h)
    d = np.minimum(d, np.maximum(np.sqrt(z*z + (y-0.85)**2) - 0.085, h))
    q = (x-x0)/per; xm = np.abs(q - np.floor(q) - 0.5)*per            # 0..per/2
    v = np.clip(y/0.85, 0, 1)
    zik = np.sqrt(((xm - v*per/2)*0.8)**2 + (c - 0.34*(1-v))**2) - 0.05
    zik = np.maximum(np.maximum(zik, np.abs(y-0.42)-0.45), h)
    alt = np.maximum(np.maximum(np.sqrt(xm**2 + y*y) - 0.05, c-0.34), h)
    return np.minimum(d, np.minimum(zik, alt))

def ust_sdf(x, y, z, H, r, hal, yukm=20, yuk=True):
    """dönen üst kısım (kol +x yönünde); y: dünya, H: kule tepesi"""
    v = y - H
    d, m = cyl_y(x, v-0.18, z, 0.72, 0.18), full(x, 13)
    d, m = U(d, m, kafes(x, v, z, 0.36, 3.4, 0.38, 0.76), full(x, 21))                 # tepe kulesi
    d, m = U(d, m, kol_kafes(x, v-0.95, z, 0.4, KOL), full(x, 21))
    d, m = U(d, m, box(x+ARKA/2+0.2, v-0.95, np.abs(z)-0.42, ARKA/2, 0.12, 0.08), full(x, 21))
    d, m = U(d, m, box(x+ARKA/2+0.2, v-0.95, z, ARKA/2, 0.04, 0.42), full(x, 12))
    for i in range(3): d, m = U(d, m, box(x+ARKA-0.15-i*0.62, v-0.45, z, 0.27, 1.05, 0.62), full(x, 1))    # beton bloklar
    d, m = U(d, m, box(x-0.75, v-0.55, z-0.85, 0.42, 0.5, 0.36), full(x, 22))          # kabin
    for a, b in (((0, 3.4, 0), (8.6, 1.8, 0)), ((0, 3.4, 0), (4.0, 1.8, 0)), ((0, 3.4, 0.3), (-ARKA+0.3, 1.1, 0.42)), ((0, 3.4, -0.3), (-ARKA+0.3, 1.1, -0.42))):
        d, m = U(d, m, capsule(x, v, z, a, b, 0.05), full(x, 24))
    d, m = U(d, m, box(x-r, v-0.74, z, 0.42, 0.12, 0.46), full(x, 13))                 # araba
    d, m = U(d, m, capsule(x, v, np.abs(z), (r, 0.7, 0.12), (r, 0.7-hal, 0.05), 0.045), full(x, 25))
    d, m = U(d, m, box(x-r, v-0.7+hal, z, 0.16, 0.24, 0.12), full(x, 20))
    if yuk:
        yv = v-0.7+hal
        for s in (-1, 1): d, m = U(d, m, capsule(x-r, yv, z, (0, -0.2, 0), (s*0.75, -1.0, 0), 0.035), full(x, 25))
        d, m = U(d, m, box(x-r, yv+1.35, z, 0.95, 0.34, 0.45), full(x, yukm))
    return d, m

def bina_sdf(x, y, z, hb, cx=5.2, cz=-5.6):
    """kat kat yükselen betonarme bina (dünya eksenleri)"""
    X, Z = x-cx, z-cz; per = 1.15; hb = max(0.12, hb)
    n = math.floor(hb/per)
    q = np.clip(np.round(y/per), 0, n)
    d, m = box(X, y-q*per, Z, 3.0, 0.11, 2.4), full(x, 10)
    kx = np.abs(np.abs(X)-1.35)-1.35; kz = np.abs(Z)-2.1
    kol = np.maximum(np.maximum(np.abs(kx), np.abs(kz))-0.13, np.maximum(y-hb, -y))
    d, m = U(d, m, kol, full(x, 12))
    ic = np.maximum(box(X, y-n*per/2, Z, 2.2, max(0.05, n*per/2-0.3), 1.7), -y)
    return U(d, m, ic, full(x, 30))

def sky(t):
    k = (ROW / ROWS)[:, None]
    top = np.array([0.86, 0.90, 0.97]); bot = np.array([0.99, 0.95, 0.88])
    return top[None] * (1 - k) + bot[None] * k

class Scene:
    maxd = 110.0; steps = 200; k = 0.8; fog = 0.0; amb = 0.35
    light = np.array([0.45, 0.8, 0.6]); light_theme = True
    bina = True
    def boy(self, t): return 10.0                        # kule boyu (birim)
    def aci(self, t): return 0.0                         # kolun yönü
    def araba(self, t): return 7.0
    def halat(self, t): return 5.0
    def binah(self, t): return max(0.3, self.boy(t)-3.6)
    def yukm(self, t): return 20
    def hud(self, t): return _t("kule boyu: {h} m").format(h=f"{self.boy(t)*UM:.0f}")
    def zemin(self, x, y, z):
        d, m = y, np.where((np.abs(x) < 11) & (np.abs(z) < 11), 26, 27).astype(np.int32)
        d, m = U(d, m, box(x, y-0.55, z, 2.1, 0.7, 2.1), full(x, 1))
        return U(d, m, box(x, y-1.3, z, 0.85, 0.12, 0.85), full(x, 13))
    def sdf(self, x, y, z, t):
        H = self.boy(t); d, m = self.zemin(x, y, z)
        d, m = U(d, m, kafes(x, y, z, 0.8, H), full(x, 24))
        if self.bina:
            d2, m2 = bina_sdf(x, y, z, self.binah(t)); d, m = U(d, m, d2, m2)
        a = self.aci(t); X, Z = rot_y(x, z, a)
        d2, m2 = ust_sdf(X, y, Z, H, self.araba(t), self.halat(t), self.yukm(t))
        return U(d, m, d2, m2)
    def nokta(self, t, P):
        """üst kısım koordinatından dünyaya"""
        a = self.aci(t); X, Z = rot_y(np.array(P[0], float), np.array(P[2], float), -a)
        return np.array([float(X), P[1]+self.boy(t), float(Z)])
    def background(self, t): return sky(t)
    def post(self, ch, col, ctx): pass
    def particles(self, t): return []
    def labels(self, t): return []
    def extra(self, t, ch, col, dist): pass

class S1(Scene):  # açılış: vinç döner, bina ve kule birlikte uzar
    dur = 9.0
    def boy(self, t): return 7.0 + 2.0*(ease((t-self.dur*0.34)/1.3) + ease((t-self.dur*0.62)/1.3))
    def binah(self, t): return 2.6 + 5.2*ease((t-1.0)/(self.dur-1.5))
    def aci(self, t): return -0.55 + 0.75*ease(t/self.dur)
    def araba(self, t): return 7.5
    def halat(self, t): return 3.2 + 0.9*math.sin(t*0.7)
    def cam(self, t):
        a = 0.62 + 0.02*t
        return camera((27*math.sin(a), 6.5, 27*math.cos(a)), (2.6, 4.0, 0), 1.55)

class S2(Scene):  # denge: uzun kol, beton bloklar, temel
    dur = 11.0; bina = False
    def boy(self, t): return 9.0
    def aci(self, t): return 0.0
    def araba(self, t): return 8.0
    def halat(self, t): return 4.2 + 0.25*math.sin(t*0.8)
    def cam(self, t):
        u = ease((t-self.dur*0.70)/1.8)                  # sonda temele iner
        ro = np.array([9.5, 9.5, 24.0])*(1-u) + np.array([5.2, 4.4, 10.5])*u
        ta = np.array([3.6, 5.2, 0.0])*(1-u) + np.array([0.0, -0.7, 0.0])*u
        return camera(ro, ta, 1.45)
    def labels(self, t):
        k = t/self.dur
        if k > 0.76: return [(np.array([1.5, 0.7, 2.1]), _t("BETON TEMEL"))]
        if k > 0.68: return []
        L = [(self.nokta(t, (8.0, -4.7, 0.4)), _t("YÜK"))]
        if k > 0.24: L.append((self.nokta(t, (-4.2, -0.3, 0.6)), _t("BETON BLOKLAR")))
        return L

class S3(Scene):  # araba kol boyunca açılır, sınır düşer
    dur = 13.0; bina = False
    def boy(self, t): return 8.0
    def _r(self, t): return 9.0 + 21.0*ease((t-self.dur*0.28)/(self.dur*0.60))      # m
    def araba(self, t): return self._r(t)/UM
    def halat(self, t): return 3.6
    def yukm(self, t): return 20 if sinir(self._r(t)) < 12 else (21 if sinir(self._r(t)) < 16.5 else 22)
    def hud(self, t): return _t("uzaklık: {r} m   sınır: {c} ton").format(r=f"{self._r(t):.0f}", c=f"{sinir(self._r(t)):.0f}")
    def cam(self, t):
        return camera((12.5+0.1*t, 7.8, 17.5), (5.0, 5.0, 0), 1.45)
    def labels(self, t):
        r = self._r(t)
        return [(self.nokta(t, (r/UM, -4.1, 0.45)), _t("EN ÇOK {c} TON").format(c=f"{sinir(r):.0f}"))]
    def particles(self, t):                              # kolun altında yanan sınır cetveli
        r = self._r(t); P, C, K = [], [], []
        for i in range(150):
            m = 6.0 + i*0.2
            if m > r: break
            for j in range(max(1, round(sinir(m)/3))):
                P.append((m/UM, self.boy(t)+2.25+j*0.17, 0.0)); C.append(ord('#'))
                q = (sinir(m)-10)/8.0; K.append((0.90-0.78*q, 0.25+0.38*q, 0.15+0.42*q))
        return [(np.array(P), np.array(C), np.array(K, float))]

class S4(Scene):  # tırmanma: çerçeve iter, yeni parça girer
    dur = 14.0; bina = False
    M = 6.0
    def _g(self, t): return 2.0*ease((t-self.dur*0.20)/(self.dur*0.26))
    def _s(self, t): return ease((t-self.dur*0.50)/(self.dur*0.20))
    def boy(self, t): return self.M + self._g(t)
    def hud(self, t): return _t("kule boyu: {h} m").format(h=f"{30 + (6 if t > self.dur*0.80 else 0)}")
    def sdf(self, x, y, z, t):
        H, M = self.boy(t), self.M; d, m = self.zemin(x, y, z)
        d, m = U(d, m, kafes(x, y, z, 0.8, M), full(x, 24))
        d2, m2 = ust_sdf(x, y, z, H, 8.5, 2.0, 20, False); d, m = U(d, m, d2, m2)
        # tırmanma çerçevesi: üst kısma bağlı, kuleyi dıştan sarar
        a, c = np.abs(x), np.abs(z); v = y - H
        dik = np.maximum(np.maximum(np.abs(a-0.86), np.abs(c-0.86))-0.09, np.maximum(v, -4.4-v))
        u, w = np.minimum(a, c), np.maximum(a, c)
        hal = np.full(x.shape, 9.0)
        for yv in (-0.08, -2.35, -4.35): hal = np.minimum(hal, np.maximum(np.maximum(np.abs(w-0.86), np.abs(v-yv))-0.09, u-0.95))
        d, m = U(d, m, np.minimum(dik, hal), full(x, 20))
        # piston: alttaki kirişten üst kısmı iter
        d, m = U(d, m, box(x, y-(M-1.95), z-1.0, 0.95, 0.12, 0.16), full(x, 13))
        d, m = U(d, m, capsule(x, y, z, (0, M-1.85, 1.12), (0, M-0.55, 1.12), 0.17), full(x, 22))
        d, m = U(d, m, capsule(x, y, z, (0, M-0.6, 1.12), (0, H-0.1, 1.12), 0.085), full(x, 5))
        # yeni kule parçası: kol yönünden kayarak girer
        if t > self.dur*0.08:
            xs = 5.6*(1-self._s(t)); ys = M - 2.6*(1-ease((t-self.dur*0.34)/(self.dur*0.13)))
            d, m = U(d, m, kafes(x-xs, y, z, ys+0.02, ys+1.98), full(x, 23))
            if xs > 0.05:
                d, m = U(d, m, capsule(x, y, z, (xs, ys+2.0, 0), (xs, H+0.7, 0), 0.04), full(x, 25))
        return d, m
    def cam(self, t):
        return camera((8.6, 8.2+0.5*self._g(t), 11.5), (1.55, 5.3+0.35*self._g(t), 0), 1.45)
    def labels(self, t):
        H, M, k = self.boy(t), self.M, t/self.dur; L = []
        if k < 0.50: L.append((np.array([0.0, M-1.2, 1.25]), _t("PİSTON")))
        if k < 0.20: L.append((np.array([-0.86, H-2.3, 0.86]), _t("ÇERÇEVE")))
        if 0.48 < k < 0.80: L.append((np.array([5.6*(1-self._s(t))+0.4, M+0.6, 0.5]), _t("YENİ PARÇA")))
        if k >= 0.80: L.append((np.array([0.5, M+1.0, 0.5]), _t("+6 METRE")))
        return L

class S5(Scene):  # tekrar tekrar uzar, sonra kısalır + kapanış
    dur = 13.0
    def boy(self, t):
        k = t/self.dur
        return 5.0 + sum(2.0*ease((k-0.03-i*0.095)/0.06) for i in range(4)) - sum(2.0*ease((k-0.55-i*0.075)/0.055) for i in range(3))
    def binah(self, t): return 1.6 + 7.8*ease((t/self.dur-0.02)/0.42)
    def aci(self, t): return 0.15 + 0.5*math.sin(t*0.35)
    def araba(self, t): return 7.0
    def halat(self, t): return 2.6
    def cam(self, t):
        a = 0.66
        return camera((29*math.sin(a), 8.5, 29*math.cos(a)), (2.6, 5.0, 0), 1.45)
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
