import sys as _sy, os as _oo; _sy.path.insert(0, _oo.path.join(_oo.path.dirname(_oo.path.abspath(__file__)), '..', 'ortak'))
from dil import t as _t, yukle; t = _t; yukle(_oo.path.join(_oo.path.dirname(_oo.path.abspath(__file__)), 'ceviri_en.json'))
# Kozmos Lab ASCII (açık tema): "Beton kamyonunun kazanı neden hep döner?" — 1 birim yaklaşık 60 cm; kamyon +x yönüne bakar, kazanın ağzı arkada (-x)
import numpy as np, math
from engine import *

def full(x, m): return np.full(x.shape, m, np.int32)
def ease(u): u = min(1.0, max(0.0, u)); return u*u*(3-2*u)
def cyl_z(x, y, z, r, h): return cyl_y(x, z, y, r, h)

# ---------- kazan: eksen a (0 = dip, kabin tarafı; 7.2 = ağız), v = eksene dik yukarı
EG = math.radians(14); EX = np.array([-math.cos(EG), math.sin(EG)]); EN_ = np.array([math.sin(EG), math.cos(EG)]); O = np.array([3.75, 3.55])
AA, RR = [0.0, 0.25, 2.0, 4.0, 7.2], [1.05, 1.35, 2.0, 2.0, 0.95]
KB = 2*math.pi/4.6                                # kanat adımı: 4,6 birimde bir tur; dönüş artıyken sarmal dibe (a küçülür) yürür
def yer(a, v, z=0.0): return np.array([O[0]+EX[0]*a+EN_[0]*v, O[1]+EX[1]*a+EN_[1]*v, z])
def ic(x, y, z):
    px, py = x-O[0], y-O[1]; a = px*EX[0]+py*EX[1]; v = px*EN_[0]+py*EN_[1]; return a, v, np.sqrt(v*v+z*z), np.arctan2(z, v)
def sar(q, T): return q-T*np.round(q/T)
def yari(a): return np.interp(a, AA, RR)
def kazan(x, y, z, rot, kesik=False, kanat=True):
    a, v, r, an = ic(x, y, z); R = yari(a); uc = np.maximum(-a, a-7.2); f = np.abs(sar(an-rot-KB*a, math.pi))
    d = np.maximum((r-R)*0.92, uc); m = np.where(f < 0.40, 20, 30).astype(np.int32)
    if not kesik: 
        d = np.maximum(d, -np.maximum((r-R+0.12)*0.92, 6.0-a)); return d, m
    d = np.maximum(np.maximum(d, -np.maximum((r-R+0.13)*0.92, 0.13-a)), z); m = np.where(r > R-0.05, 20, 5).astype(np.int32)
    if kanat:
        h = 0.62*np.minimum(1, R/1.6); b = np.maximum(np.maximum(f*r/np.sqrt(1+(KB*r)**2)-0.065, np.abs(r-R+h/2+0.05)-h/2), np.maximum(uc+0.1, z-0.05)); d, m = U(d, m, b*0.8, np.where(sar(an-rot-KB*a, 2*math.pi)**2 < 1.6, 22, 21).astype(np.int32))
    return d, m
def beton(x, y, z, hh, rot):
    """kazanın içindeki beton; hh(a, y) yüzeyin üstünde kalan (artı) uzaklık"""
    a, v, r, an = ic(x, y, z); return np.maximum(np.maximum((r-yari(a)+0.14)*0.92, z+0.03), np.maximum(np.maximum(hh(a, v, y), 0.14-a), a-7.25))*0.9

def teker(x, y, z, cx, ron):
    d = 1e9; m = None; az = np.abs(z)
    px, py = x-cx, y-0.95; an = np.arctan2(py, px)-ron; rr = np.hypot(px, py)
    d, m = cyl_z(px, py, az-1.65, 0.95, 0.32), np.where(rr < 0.5, np.where(np.abs(np.sin(an*2.5)) < 0.35, 25, 5), 25).astype(np.int32); return d, m
def kamyon(x, y, z, rot, yol, kesik=False, kanat=True, oluk=False):
    d, m = kazan(x, y, z, rot, kesik, kanat)
    d, m = U(d, m, box(x-0.9, y-1.45, z, 6.3, 0.20, 0.85), full(x, 24))
    for cx in (5.6, -1.2, -3.4): d2, m2 = teker(x, y, z, cx, -yol/0.95); d, m = U(d, m, d2, m2)
    # kabin: eğik ön cam, yan cam, tampon
    k = np.maximum(box(x-6.1, y-3.35, z, 1.15, 1.95, 1.75), (x-7.05+(y-3.6)*0.28)*0.96)-0.06
    cam_ = (np.abs(x-6.05) < 0.62) & (np.abs(y-4.25) < 0.62) & (np.abs(z) > 1.6) | (x > 6.5) & (np.abs(y-4.25) < 0.7) & (np.abs(z) < 1.45); d, m = U(d, m, k, np.where(cam_, 8, 22).astype(np.int32))
    d, m = U(d, m, box(x-7.2, y-1.35, z, 0.18, 0.28, 1.75), full(x, 25)); d, m = U(d, m, box(x-7.25, y-1.95, np.abs(z)-1.3, 0.12, 0.17, 0.25), full(x, 21))
    # ayaklar, arka çerçeve, doldurma hunisi, oluk
    d, m = U(d, m, box(x-4.2, y-2.3, z, 0.16, 0.85, 0.7), full(x, 24)); zz = np.abs(z)-1.15
    d, m = U(d, m, capsule(x, y, zz, (-2.6, 1.6, 0), (-2.9, 4.3, 0), 0.13), full(x, 24)); d, m = U(d, m, capsule(x, y, zz, (-4.6, 1.6, 0), (-3.0, 4.3, 0), 0.10), full(x, 24))
    hx, hy = x+3.75, y-6.35; hu = np.maximum(np.abs(np.maximum(np.abs(hx), np.abs(z))-(0.55+0.35*hy))*0.9-0.06, np.abs(hy)-0.55); d, m = U(d, m, hu if not kesik else np.maximum(hu, z), full(x, 21))
    if oluk is not None: d2 = olukd(x, y, z, oluk); d, m = U(d, m, d2, full(x, 21))
    return d, m
OA, OB, OK = np.array([-3.75, 4.05]), np.array([-6.6, 1.95]), np.array([-4.5, 2.2])      # oluğun üst ucu, inik uç, katlı uç
def olukd(x, y, z, inik):
    B = OB if inik else OK; u = B-OA; L = np.hypot(*u); u = u/L; px, py = x-OA[0], y-OA[1]; s = px*u[0]+py*u[1]; w = -px*u[1]+py*u[0]; w = -w if u[0] < 0 else w
    r = np.sqrt((w-0.42)**2+z*z); return np.maximum(np.maximum(np.abs(r-0.55)-0.05, w-0.40), np.maximum(-s, s-L))*0.9
def yolzemin(x, y, z, m=26): return box(x, y+0.2, z, 60, 0.2, 7.0), full(x, m)
def agac(x, y, z):
    d, m = capsule(x, y, z, (0, 0, 0), (0, 2.2, 0), 0.2), full(x, 28); q = np.sqrt(x*x+((y-3.6)*0.8)**2+z*z)-1.35; return U(d, m, q*0.85, full(x, 27))
def kisi(x, y, z, renk, kol=0.0):
    d, m = capsule(x, y, z, (0, 1.45, 0), (0, 2.25, 0), 0.32), full(x, renk); d, m = U(d, m, np.sqrt(x*x+(y-2.92)**2+z*z)-0.29, full(x, 31)); d, m = U(d, m, np.maximum(np.sqrt(x*x+(y-2.98)**2+z*z)-0.35, 2.98-y), full(x, 21))
    for s in (-1, 1): d, m = U(d, m, capsule(x, y, z-s*0.17, (0, 1.3, 0), (0, 0.12, 0), 0.14), full(x, 24)); d, m = U(d, m, capsule(x, y, z-s*0.40, (0, 2.2, 0), (0.55, 1.75+kol*s, 0), 0.10), full(x, renk))
    return d, m

def cakil(ch, col, ctx, X, Y, r, m=1, fx=None):
    """beton yüzeyindeki hücrelere çakıl boya: X, Y çakıl merkezleri"""
    s = ctx['mat'] == m; i = ctx['idx'][s]; P = ctx['P'][s]
    if i.size == 0 or len(X) == 0: return
    px, py = (P[:, 0], P[:, 1]); D = (px[:, None]-X[None])**2+(py[:, None]-Y[None])**2; j = D.argmin(1); q = np.sqrt(D[np.arange(len(j)), j])/r[j]; h = q < 1
    ch[i[h]] = ords("@#0")[(q[h]*2.99).astype(int)]; c = np.array([[0.32, 0.27, 0.30], [0.50, 0.28, 0.16], [0.24, 0.30, 0.42]]); col[i[h]] = c[j[h] % 3]

def gok(t):
    k = (ROW / ROWS)[:, None]
    return np.array([0.86, 0.92, 0.98])[None]*(1-k) + np.array([0.99, 0.96, 0.89])[None]*k
def duvar(ch, col, dist):
    b = (ch == 32) & ~np.isfinite(dist); s = b & (ROW % 9 == 4) & (COL % 2 == 0); ch[s] = ord('-'); col[s] = np.array([0.78, 0.82, 0.88]); s = b & (COL % 18 == 9) & (ROW % 2 == 0); ch[s] = ord(':'); col[s] = np.array([0.78, 0.82, 0.88])

class Scene:
    maxd = 90.0; steps = 150; k = 0.85; fog = 0.0; amb = 0.35
    light = np.array([0.35, 0.8, 0.75]); light_theme = True
    def hud(self, t): return ""
    def background(self, t): return gok(t)
    def post(self, ch, col, ctx): pass
    def particles(self, t): return []
    def labels(self, t): return []
    def extra(self, t, ch, col, dist): pass
def manzara(x, y, z, yol, d, m, agaclar=True):
    d2, m2 = yolzemin(x, y, z); m2 = np.where((np.abs(z-4.2) < 0.13) & (((x+yol) % 3.0) < 1.6), 21, np.where(np.abs(z) > 6.3, 27, 26)).astype(np.int32); d, m = U(d, m, d2, m2)
    if agaclar: X = (x+yol+6.0) % 12.0-6.0; d2, m2 = agac(X, y, z+9.5); d, m = U(d, m, d2*0.8, m2); d, m = U(d, m, box(x, y+0.25, z+14, 60, 0.2, 8), full(x, 27))
    return d, m
def okcuk(n, a0, a1, v, z, t, hiz, ters=False):
    """eksen boyunca akan ok parçacıkları"""
    s = (np.arange(n)/n+t*hiz) % 1.0; a = a0+(a1-a0)*s; P = np.stack([yer(q, v, z) for q in a]); return P

# ---------- açılış: yolda dönen kazan
class S1(Scene):
    dur = 9.0; V = 4.2; W = 1.5
    def sdf(self, x, y, z, t): d, m = kamyon(x, y, z, self.W*t, self.V*t); return manzara(x, y, z, self.V*t, d, m)
    def cam(self, t): u = ease(t/self.dur); a = 1.10+0.42*u; R = 26.0-1.5*u; return camera((0.3+R*math.cos(a), 7.4-1.6*u, R*math.sin(a)), (0.4, 3.0, 0), 1.62)
    def hud(self, t): return _t("kazan: DÖNÜYOR   tur: {n}").format(n=int(self.W*t/(2*math.pi)*1.0)+1)
    def labels(self, t):
        k = t/self.dur; L = []
        if 0.10 < k < 0.58: L.append((yer(3.0, 2.0, 0.6), _t("HEP DÖNER")))
        if k > 0.62: L.append((yer(3.0, 2.0, 0.6), _t("PEKİ DURURSA?")))
        return L

# ---------- iki kazan kesiti: dönen ve duran
class S2(Scene):
    dur = 12.0; R = 2.35; YU, YA = 2.75, -2.95; DUR = 0.40; maxd = 40.0
    rng = np.random.default_rng(5); n = 46; RO = np.sqrt(rng.uniform(0.02, 1, n)); FI = rng.uniform(0, 6.283, n); RB = rng.uniform(0.11, 0.20, n); LY = rng.uniform(0, 1, n)
    def _don(self, t): return -1.5*t
    def _durma(self, t): b = self.DUR*self.dur; return -1.5*min(t, b)-(0.35*(1-math.exp(-max(0, t-b)*3)))
    def _cok(self, t): return ease((t-self.DUR*self.dur-0.4)/3.2)
    def halka(self, x, y, z, a, egim, i):
        r = np.hypot(x, y); d = np.maximum(np.abs(r-self.R)-0.10, np.abs(z)-0.55); m = np.where(np.abs(sar(np.arctan2(y, x)-a, math.pi/2)) < 0.22, 20, 30).astype(np.int32)
        c, s = math.cos(a), math.sin(a); X, Y = np.abs(c*x+s*y), -s*x+c*y; d, m = U(d, m, box(X-self.R+0.33, Y, z, 0.30, 0.06, 0.62), full(x, 22))
        c, s = math.cos(egim), math.sin(egim); yy = -s*x+c*y; b = np.maximum(np.maximum(r-self.R+0.13, yy+0.05), np.abs(z)-0.5); return U(d, m, b, full(x, 1))
    def _egim(self, t, i): return 0.42 if i == 0 else 0.42*(1-ease((t-self.DUR*self.dur)/0.9))
    def sdf(self, x, y, z, t):
        d, m = self.halka(x, y-self.YU, z, self._don(t), -self._egim(t, 0), 0); d2, m2 = self.halka(x, y-self.YA, z, self._durma(t), -self._egim(t, 1), 1); return U(d, m, d2, m2)
    def post(self, ch, col, ctx):
        t = ctx['t']; R = self.R-0.2
        for i, Y0 in ((0, self.YU), (1, self.YA)):
            f = self.FI-(1.7*(t if i == 0 else min(t, self.DUR*self.dur+0.3))); X = self.RO*R*0.80*np.cos(f); Y = -R*0.52+self.RO*R*0.36*np.sin(f); e = -self._egim(t, i); c, s = math.cos(e), math.sin(e); X, Y = c*X-s*Y, s*X+c*Y
            if i: 
                q = self._cok(t); u = np.clip((q*1.6-0.6*self.LY), 0, 1); X2 = X*0.78; Y2 = -np.sqrt(np.maximum((R-0.06)**2-X2**2, 0))+0.12+0.55*self.LY; X = X+(X2-X)*u; Y = Y+(np.minimum(Y, Y2)-Y)*u
            cakil(ch, col, ctx, X, Y+Y0, self.RB)
        q = self._cok(t)
        if q > 0.3:                                 # üstte ayrılan su
            s = (ctx['mat'] == 1) & (ctx['P'][:, 1] < 0) & (ctx['P'][:, 1] > self.YA-0.05-0.42*(q-0.3)/0.7); i = ctx['idx'][s]; ch[i] = ords("~=-~")[((COL[i]+int(t*5)) % 4)]; col[i] = MAT_COL[3]
    def cam(self, t): u = ease(t/self.dur); a = 1.40+0.22*u; return camera((20.5*math.cos(a), -0.6, 20.5*math.sin(a)), (0, -1.7, 0), 1.62)
    def hud(self, t): return _t("çakıl · kum · çimento · su")
    def labels(self, t):
        k = t/self.dur; L = [(np.array([0, self.YU+0.75, 0.5]), _t("DÖNÜYOR: KARIŞIK"))]
        if k > self.DUR: L.append((np.array([0, self.YA+0.75, 0.5]), _t("DURDU: ÇAKIL DİPTE") if self._cok(t) > 0.5 else _t("DURDU")))
        return L

# ---------- kesit: boş kazan ve iki sarmal kanat
class Kesit(Scene):
    W = 0.9; maxd = 50.0
    def rot(self, t): return self.W*t
    def ayak(self, x, y, z, d, m):
        d, m = U(d, m, box(x-4.05, y-3.35, z, 0.28, 0.75, 0.75), full(x, 24)); p = yer(5.9, -1.75); d, m = U(d, m, box(x-p[0], y-p[1]-0.15, z+0.4, 0.30, 0.22, 0.6), full(x, 25)); return d, m
    def cam(self, t): u = ease(t/self.dur); a = 1.42+0.24*u; R = 17.6-1.0*u; return camera((0.35+R*math.cos(a), 6.2-0.6*u, R*math.sin(a)), (0.35, 4.3, 0), 1.6)
    def extra(self, t, ch, col, dist): duvar(ch, col, dist)
class S3(Kesit):
    dur = 9.0
    def sdf(self, x, y, z, t): d, m = kazan(x, y, z, self.rot(t), True); return self.ayak(x, y, z, d, m)
    def hud(self, t): return _t("kanat: 2   şekil: SARMAL")
    def labels(self, t):
        k = t/self.dur; L = []
        if k < 0.40: L.append((yer(3.0, 0.1, -1.2), _t("İÇİ BOŞ DEĞİL")))
        else: L.append((yer(2.2, -1.45, -0.3), _t("1. KANAT"))); L.append((yer(4.7, 1.2, -0.3), _t("2. KANAT")))
        return L
class S4(Kesit):
    dur = 11.0; W = 1.5
    rng = np.random.default_rng(8); n = 60; A = rng.uniform(0, 1, n); B = rng.uniform(0, 1, n); RB = rng.uniform(0.09, 0.16, n)
    def sdf(self, x, y, z, t):
        d, m = kazan(x, y, z, self.rot(t), True); d, m = self.ayak(x, y, z, d, m); return U(d, m, beton(x, y, z, lambda a, v, y_: y_-(4.0+0.07*np.sin(a*2.3+t*3)), self.rot(t)), full(x, 1))
    def post(self, ch, col, ctx):
        t = ctx['t']; f = 2*math.pi*self.A-1.3*t; r = np.sqrt(self.B)*0.95; X = 2.0+2.4*r*np.cos(f); Y = 2.95+0.8*r*np.sin(f)-0.09*(X-2.0); cakil(ch, col, ctx, X, Y, self.RB)
    def particles(self, t): return [(okcuk(26, 6.6, 0.6, 1.0, 0.1, t, 0.16), np.full(26, ord('>')), np.array([0.90, 0.20, 0.12]))]
    def hud(self, t): return _t("yön: KARIŞTIRMA   beton: DİBE DOĞRU")
    def labels(self, t):
        k = t/self.dur; L = []
        if k < 0.52: L.append((yer(3.6, 1.0, 0.1), _t("DİBE DOĞRU İTER")))
        else: L.append((yer(6.9, -0.6, 0), _t("AĞIZDAN DÖKÜLMEZ")))
        return L

# ---------- şantiye: ters dönüş, beton oluktan akar
class S5(Scene):
    dur = 11.0; W = 1.5; T0 = 0.26
    def rot(self, t): b = self.T0*self.dur; return self.W*(min(t, b*0.55)-max(0, t-b*0.8))
    def ak(self, t): return ease((t-0.44*self.dur)/1.2)
    def sdf(self, x, y, z, t):
        r = self.rot(t); d, m = kamyon(x, y, z, r, 0, kesik=True, oluk=True); d, m = manzara(x, y, z, 0, d, m, False); g = ease((t-self.T0*self.dur)/3.0); q = self.ak(t); az = ease((t-0.5*self.dur)/(0.5*self.dur))
        ust = lambda a, v, y_: (1-g)*(y_-4.0)+g*(v+0.62+0.45*az-0.10*np.sin(a*2.7+t*4))
        d, m = U(d, m, beton(x, y, z, ust, r), full(x, 1))
        if q > 0:
            a = OA+(OB-OA)*q; ag = yer(7.15, -0.72); d, m = U(d, m, capsule(x, y, z, (ag[0], ag[1], 0), (OA[0]-0.05, OA[1]+0.25, 0), 0.20), full(x, 1)); w = 0.03*np.sin(x*7+t*14); d, m = U(d, m, capsule(x, y, z, (OA[0], OA[1]+0.22, 0), (a[0], a[1]+0.22, 0), 0.30)+w, full(x, 1))
            if q >= 1:
                d, m = U(d, m, capsule(x, y, z, (OB[0]-0.05, OB[1]+0.2, 0), (OB[0]-0.45, 0.3, 0), 0.24)+w, full(x, 1)); h = 0.35+0.95*ease((t-0.44*self.dur-1.2)/(0.5*self.dur)); rr = np.hypot(x-OB[0]+0.5, z); d, m = U(d, m, np.maximum((y-h*np.exp(-(rr/1.25)**2)-0.03)*0.6, np.maximum(rr-2.1, -y-0.3)), full(x, 1))
        d2, m2 = kisi(x+8.6, y, z+0.9, 20, 0.12*math.sin(t*4)); return U(d, m, d2, m2)
    def post(self, ch, col, ctx):
        t = ctx['t']; rg = np.random.default_rng(3); n = 70; g = ease((t-self.T0*self.dur)/3.0); a = 7.2*((rg.uniform(0, 1, n)+0.05*max(0, t-self.T0*self.dur)) % 1.0); v = -0.75-rg.uniform(0, 1, n)*np.maximum(np.interp(a, AA, RR)-0.95, 0.05); P = np.stack([yer(p, q) for p, q in zip(a, v)]); cakil(ch, col, ctx, P[:, 0], P[:, 1], rg.uniform(0.08, 0.15, n))
    def particles(self, t):
        if t < self.T0*self.dur: return [(okcuk(26, 6.6, 0.6, 0.9, 0.1, t, 0.16), np.full(26, ord('>')), np.array([0.90, 0.20, 0.12]))]
        return [(okcuk(26, 0.6, 6.9, 0.9, 0.1, t, 0.16), np.full(26, ord('<')), np.array([0.10, 0.35, 0.90]))]
    def cam(self, t): u = ease(t/self.dur); a = 1.60+0.10*u; R = 27.0-1.0*u; return camera((-0.9+R*math.cos(a), 6.0, R*math.sin(a)), (-0.9, 3.2, 0), 1.62)
    def hud(self, t): return _t("yön: BOŞALTMA   beton: AĞZA DOĞRU") if t > self.T0*self.dur else _t("yön: KARIŞTIRMA   beton: DİBE DOĞRU")
    def labels(self, t):
        k = t/self.dur; L = []
        if 0.14 < k < 0.44: L.append((yer(2.8, 1.9, 0), _t("TERS YÖNE DÖNER")))
        elif 0.44 <= k < 0.68: L.append((yer(4.0, 1.0, 0.1), _t("AĞZA TAŞIR")))
        if k > 0.66: L.append((np.array([OB[0]+1.0, OB[1]+1.1, 0.4]), _t("OLUKTAN AKAR")))
        return L

# ---------- süre sınırı: saat ilerler, beton sertleşir + kapanış
class S6(Scene):
    dur = 14.0; V = 4.2; W = 1.5; SC = np.array([-0.3, 11.2, -2.0])
    def _oran(self, t): return min(1.0, max(0.0, (t-0.22*self.dur)/(0.50*self.dur)))
    def sdf(self, x, y, z, t):
        d, m = kamyon(x, y, z, self.W*t, self.V*t); d, m = manzara(x, y, z, self.V*t, d, m)
        X, Y, Z = x-self.SC[0], y-self.SC[1], z-self.SC[2]; r = np.hypot(X, Y); an = np.arctan2(X, Y) % (2*math.pi); o = self._oran(t)*2*math.pi*0.92
        fm = np.where(an < o, 20, 30); fm = np.where((r > 2.05) & (np.abs(sar(an, math.pi/6)) < 0.06), 25, fm).astype(np.int32); d, m = U(d, m, np.maximum(r-2.6, np.abs(Z)-0.2), fm); d, m = U(d, m, np.maximum(np.abs(r-2.75)-0.18, np.abs(Z)-0.35), full(x, 24))
        d, m = U(d, m, capsule(X, Y, Z, (0, 0, 0.35), (2.0*math.sin(o), 2.0*math.cos(o), 0.35), 0.12), full(x, 25)); return U(d, m, cyl_z(X, Y, Z-0.35, 0.28, 0.15), full(x, 25))
    def cam(self, t): u = ease(t/self.dur); a = 1.42-0.16*u; R = 29.5; return camera((0.3+R*math.cos(a), 6.4, R*math.sin(a)), (0.3, 5.3, 0), 1.62)
    def hud(self, t):
        o = self._oran(t); return _t("beton: TAZE") if o < 0.35 else (_t("beton: KOYULAŞIYOR") if o < 0.8 else _t("beton: SERTLEŞİYOR"))
    def labels(self, t):
        if t > self.dur-3.6: return []
        k = t/self.dur; return [(yer(3.0, 2.0, 0.6), _t("DÖNMEK YETMEZ"))] if k < 0.36 else [(self.SC+[0, -2.6, 0.5], _t("ZAMAN SINIRLI"))]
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

SCENES = [S1(), S2(), S3(), S4(), S5(), S6()]
