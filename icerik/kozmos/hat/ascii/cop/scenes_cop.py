import sys as _sy, os as _oo; _sy.path.insert(0, _oo.path.join(_oo.path.dirname(_oo.path.abspath(__file__)), '..', 'ortak'))
from dil import t as _t, yukle; t = _t; yukle(_oo.path.join(_oo.path.dirname(_oo.path.abspath(__file__)), 'ceviri_en.json'))
# Kozmos Lab ASCII (açık tema): "Bunca çöp kamyona nasıl sığıyor?" — 1 birim yaklaşık 60 cm; kamyon +x yönüne bakar, çukur arkada (-x)
import numpy as np, math
from engine import *
def full(x, m): return np.full(x.shape, m, np.int32)
def ease(u): u = min(1.0, max(0.0, u)); return u*u*(3-2*u)
def cyl_z(x, y, z, r, h): return cyl_y(x, z, y, r, h)
def sar(q, T): return q-T*np.round(q/T)
def cz(x, y, a, b, r):
    bx, by = b[0]-a[0], b[1]-a[1]; h = np.clip(((x-a[0])*bx+(y-a[1])*by)/(bx*bx+by*by), 0, 1); return np.hypot(x-a[0]-bx*h, y-a[1]-by*h)-r
def lev(x, y, z, a, b, r, zw, kes): d = np.maximum(cz(x, y, a, b, r), np.abs(z)-zw); return np.maximum(d, z) if kes else d     # z boyunca uzayan levha
def yol_(t, K):
    v = np.array(K[0][1], float)
    for (a, p), (b, q) in zip(K[:-1], K[1:]):
        if t >= a: v = np.array(p, float)+(np.array(q, float)-np.array(p, float))*ease((t-a)/(b-a))
    return v
def teker(x, y, z, cx, ron):
    d = 1e9; m = None; az = np.abs(z)
    px, py = x-cx, y-0.95; an = np.arctan2(py, px)-ron; rr = np.hypot(px, py)
    d, m = cyl_z(px, py, az-1.65, 0.95, 0.32), np.where(rr < 0.5, np.where(np.abs(np.sin(an*2.5)) < 0.35, 25, 5), 25).astype(np.int32); return d, m
def yolzemin(x, y, z, m=26): return box(x, y+0.2, z, 60, 0.2, 7.0), full(x, m)
def agac(x, y, z):
    d, m = capsule(x, y, z, (0, 0, 0), (0, 2.2, 0), 0.2), full(x, 28); q = np.sqrt(x*x+((y-3.6)*0.8)**2+z*z)-1.35; return U(d, m, q*0.85, full(x, 27))
def kisi(x, y, z, renk, kol=0.0):
    d, m = capsule(x, y, z, (0, 1.45, 0), (0, 2.25, 0), 0.32), full(x, renk); d, m = U(d, m, np.sqrt(x*x+(y-2.92)**2+z*z)-0.29, full(x, 31)); d, m = U(d, m, np.maximum(np.sqrt(x*x+(y-2.98)**2+z*z)-0.35, 2.98-y), full(x, 21))
    for s in (-1, 1): d, m = U(d, m, capsule(x, y, z-s*0.17, (0, 1.3, 0), (0, 0.12, 0), 0.14), full(x, 24)); d, m = U(d, m, capsule(x, y, z-s*0.40, (0, 2.2, 0), (0.55, 1.75+kol*s, 0), 0.10), full(x, renk))
    return d, m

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

# ---------- kasa (x -3.5..3.4, y 1.75..6.2), çukur (arkada), kürek, duvar
ZW = 1.9; BL = 1.9
KEV = [(0.0, (-4.6, 5.2, 28)), (0.2, (-4.6, 5.2, -58)), (0.4, (-5.3, 3.72, -48)), (0.66, (-5.3, 3.72, 22)), (1.0, (-4.6, 5.2, 28))]     # kürek çevrimi: dayanak x, y, açı (derece; 0 aşağı, + öne)
def kurek(u): return yol_(u, KEV)
def uc(k): a = math.radians(k[2]); return k[0]+BL*math.sin(a), k[1]-BL*math.cos(a)
def kabin(x, y, z):
    k = np.maximum(box(x-6.0, y-3.35, z, 1.25, 1.95, 1.75), (x-7.05+(y-3.6)*0.28)*0.96)-0.06
    cam_ = (np.abs(x-5.95) < 0.66) & (np.abs(y-4.25) < 0.62) & (np.abs(z) > 1.6) | (x > 6.5) & (np.abs(y-4.25) < 0.7) & (np.abs(z) < 1.45); d, m = k, np.where(cam_, 8, 22).astype(np.int32)
    d, m = U(d, m, box(x-7.2, y-1.35, z, 0.18, 0.28, 1.75), full(x, 25)); d, m = U(d, m, box(x-7.25, y-1.95, np.abs(z)-1.3, 0.12, 0.17, 0.25), full(x, 21)); return U(d, m, box(x-5.9, y-5.5, z, 0.25, 0.14, 0.7), full(x, 20))
def duvarx(x, y, z, w, kes):
    d, m = box(x-w-0.2, y-3.95, z, 0.2, 2.02, 1.75), full(x, 21); d2 = cyl_y(y-3.3, x-(w+3.3)/2, z+0.9, 0.24, max(0.02, (3.3-w)/2)); d, m = U(d, m, d2, full(x, 5))
    d2 = cyl_y(y-3.3, x-(0.35*w+0.65*3.3+3.3)/2, z+0.9, 0.36, max(0.02, (3.3-w)*0.175)); d, m = U(d, m, d2, full(x, 24)); return (np.maximum(d, z), m) if kes else (d, m)
def arka(x, y, z, k, ac, kes):
    """çukur + kürek; ac: kapak kalkış açısı (radyan)"""
    hx, hy = -3.5, 6.15; c, s_ = math.cos(ac), math.sin(ac); px, py = x-hx, y-hy; X, Y = hx+c*px-s_*py, hy+s_*px+c*py
    d, m = lev(X, Y, z, (-3.6, 6.15), (-5.5, 6.15), 0.11, ZW, kes), full(x, 22)
    d, m = U(d, m, lev(X, Y, z, (-5.5, 6.15), (-6.6, 4.75), 0.11, ZW, kes), full(x, 22))
    px, py = X+5.2, Y-3.05; r = np.hypot(px, py); tr = np.maximum(np.maximum(np.abs(r-1.55)-0.11, py-0.05), px-1.15); tr = np.maximum(tr, np.abs(z)-ZW); tr = np.maximum(tr, z) if kes else tr; d, m = U(d, m, tr, full(x, 22))
    d, m = U(d, m, lev(X, Y, z, (-4.08, 1.92), (-3.5, 2.05), 0.11, ZW, kes), full(x, 22))
    yan = np.minimum(np.maximum(np.maximum(np.abs(X+5.05)-1.5, np.abs(Y-4.6)-1.6), (-(X+5.5)*0.786+(Y-6.15)*0.618)), np.maximum(r-1.6, py-0.1)); dd = np.maximum(yan, np.abs(z+ZW)-0.07); d, m = U(d, m, dd, full(x, 30 if kes else 22))
    if not kes: d, m = U(d, m, np.maximum(yan, np.abs(z-ZW)-0.07), np.where((np.abs(sar(X+Y, 1.0)) < 0.25) & (Y < 3.0), 21, 22).astype(np.int32))
    if k is not None:
        u = uc(k); zz = 1.66; d, m = U(d, m, lev(X, Y, z, (k[0], k[1]), u, 0.17, zz, kes), full(x, 20)); d, m = U(d, m, lev(X, Y, z, (k[0], k[1]), (k[0]+0.45, min(5.9, k[1]+0.75)), 0.15, zz, kes), full(x, 24))
        d, m = U(d, m, capsule(X, Y, z+0.9, (-4.0, 5.95, 0), (k[0], k[1], 0), 0.13), full(x, 5)); d, m = U(d, m, cyl_z(X-k[0], Y-k[1], z, 0.3, zz+0.05) if not kes else np.maximum(cyl_z(X-k[0], Y-k[1], z, 0.3, zz+0.05), z-0.05), full(x, 25))
    return d, m
def kamyon(x, y, z, k=None, w=None, yol=0.0, kes=False, ac=0.0, kab=True):
    dis = box(x+0.05, y-3.97, z, 3.5, 2.3, ZW+0.08); d = dis; m = np.where(np.abs(sar(x, 1.4)) < 0.10, 24, 22).astype(np.int32)
    if kes:
        ici = np.maximum(box(x+0.3, y-3.97, z, 3.6, 2.12, ZW), -99); d = np.maximum(np.maximum(dis, -ici), z); m = np.where(z > -ZW+0.05, 22, 30).astype(np.int32)
        if w is not None: d2, m2 = duvarx(x, y, z, w, True); d, m = U(d, m, d2, m2)
    d, m = U(d, m, box(x-1.0, y-1.35, z, 5.9, 0.22, 0.85), full(x, 24))
    for cx in (5.5, -0.6, -2.7): d2, m2 = teker(x, y, z, cx, -yol/0.95); d, m = U(d, m, d2, m2)
    if kab: d2, m2 = kabin(x, y, z); d, m = U(d, m, d2, m2)
    d2, m2 = arka(x, y, z, k, ac, kes); return U(d, m, d2, m2)
TM = np.array([25, 23, 24, 34, 12, 23, 25, 24])
def torbalar(x, y, z, C, R):
    """poşetler: C merkez (n,3), R yarıçap (n,3); üstte düğüm"""
    X, Y, Z = x[:, None]-C[None, :, 0], y[:, None]-C[None, :, 1], z[:, None]-C[None, :, 2]; q = (np.sqrt((X/R[None, :, 0])**2+(Y/R[None, :, 1])**2+(Z/R[None, :, 2])**2)-1)*R.min(1)[None]
    kn = np.sqrt(X**2+(Y-R[None, :, 1]*1.05)**2+Z**2)-0.13; q = np.minimum(q, kn); j = q.argmin(1); return q[np.arange(len(j)), j]*0.85, TM[j % 8].astype(np.int32)
def yigin(x, y, z, a, b, ust, alt=1.87):
    """sıkışmış çöp bloğu"""
    w = 0.07*np.sin(y*3.1+1.7*np.sin(y*1.3)); return np.maximum(np.maximum(a+w-x, x-b), np.maximum(np.maximum(y-ust-0.08*np.sin(x*2.9), alt-y), np.maximum(z+0.03, -1.8-z)))*0.85
RG = np.random.default_rng(11); HX, HY = RG.uniform(0, 7.0, 150), RG.uniform(1.8, 6.0, 150)
HC = np.array([[0.14, 0.15, 0.22], [0.40, 0.26, 0.72], [0.16, 0.26, 0.52], [0.66, 0.18, 0.22], [0.34, 0.38, 0.46], [0.10, 0.44, 0.46]])
def bloky(ch, col, ctx, w):
    """bloğu ezilmiş poşetlere böl: duvara bağlı hücreler"""
    s = ctx['mat'] == 1; i = ctx['idx'][s]; P = ctx['P'][s]
    if i.size == 0: return
    D = np.abs(P[:, 0, None]-(w-HX)[None])*1.5+np.abs(P[:, 1, None]-HY[None])*0.9; o = np.argsort(D, 1)[:, :2]; a = D[np.arange(len(o)), o[:, 0]]; b = D[np.arange(len(o)), o[:, 1]]; ken = b-a < 0.10
    ch[i] = np.where(ken, ord('.'), ords("#@%&0$")[o[:, 0] % 6]); col[i] = np.where(ken[:, None], np.array([0.55, 0.52, 0.55])[None], HC[o[:, 0] % 6])
def evler(x, y, z, yol, d, m):
    X = (x+yol+5.0) % 10.0-5.0; n = np.floor((x+yol+5.0)/10.0); g = box(X, y-3.2, z+13, 3.4, 3.2, 2.2); pc = (np.abs(np.abs(X)-1.7) < 0.7) & (np.abs(y-3.6) < 0.8); mm = np.where(pc, 8, np.where(n % 3 == 0, 30, np.where(n % 3 == 1, 29, 28))).astype(np.int32); d, m = U(d, m, g*0.9, mm)
    cati = np.maximum(np.abs(X)*0.55+(y-8.4)*0.83, np.maximum(6.3-y, np.abs(z+13)-2.5)); return U(d, m, cati*0.9, full(x, 20))
def sokak(x, y, z, yol, d, m, ev=True):
    d2, m2 = yolzemin(x, y, z); m2 = np.where((np.abs(z-4.2) < 0.13) & (((x+yol) % 3.0) < 1.6), 21, np.where(np.abs(z) > 6.3, 27, 26)).astype(np.int32); d, m = U(d, m, d2, m2)
    if ev: d, m = evler(x, y, z, yol, d, m); d, m = U(d, m, box(x, y+0.25, z+14, 60, 0.2, 8), full(x, 27))
    return d, m

# ---------- açılış: mahallede giden kamyon, kaldırımda poşetler
class S1(Scene):
    dur = 9.0; V = 3.4
    def sdf(self, x, y, z, t):
        yl = self.V*t; d, m = kamyon(x, y, z, kurek(0), None, yl); d, m = sokak(x, y, z, yl, d, m); X = (x+yl+4.0) % 8.0-4.0
        C = np.array([[-0.7, 0.55, 5.4], [0.5, 0.5, 5.6], [-0.05, 1.3, 5.5]]); R = np.array([[0.62, 0.6, 0.6], [0.58, 0.55, 0.6], [0.5, 0.5, 0.5]]); d2, m2 = torbalar(X, y, z, C, R); return U(d, m, d2, m2)
    def cam(self, t): u = ease(t/self.dur); a = 2.02-0.42*u; R = 28.0-1.5*u; return camera((0.2+R*math.cos(a), 8.2-1.4*u, R*math.sin(a)), (0.2, 3.2, 0), 1.62)
    def hud(self, t): return _t("sokak: {n}   poşet: {p}").format(n=1+int(t/2.4), p=12+int(t*7))
    def labels(self, t): return [(np.array([0, 6.2, 1.5]), _t("ÇÖP KAMYONU") if t < 0.5*self.dur else _t("HEPSİ NASIL SIĞAR?"))]

CUK = np.array([[-5.75, 2.35, -0.55], [-4.75, 2.25, -0.6], [-5.25, 2.15, -1.2], [-6.05, 3.0, -0.6], [-5.2, 3.05, -0.5], [-4.5, 2.95, -0.9], [-5.65, 3.65, -0.8]]); CR = np.array([[0.58, 0.52, 0.55]]*7)
# ---------- işçiler çukura atar
class S2(Scene):
    dur = 9.0; maxd = 60.0
    def _tz(self, i): return self.dur*(0.06+0.105*i)
    def _C(self, t):
        L = []
        for i in range(7):
            u = (t-self._tz(i))/0.75
            if u <= 0: L.append([-9.35, 2.0, 0.55] if u > -0.7 else [-60, 0, 0]); continue
            u = min(1, u); q = CUK[i]; L.append([-9.35+(q[0]+9.35)*u, 2.0+(q[1]-2.0)*u+5.6*u*(1-u)*(1 if u < 1 else 0), 0.5+(q[2]-0.5)*u])
        return np.array(L, float)
    def sdf(self, x, y, z, t):
        d, m = kamyon(x, y, z, kurek(0), -1.2, 0, True, kab=False); d, m = sokak(x, y, z, 0, d, m, False); d2, m2 = torbalar(x, y, z, self._C(t), CR); d, m = U(d, m, d2, m2)
        sl = max([math.exp(-((t-self._tz(i)-0.1)/0.28)**2) for i in range(7)]); d2, m2 = kisi(x+10.0, y, z-0.3, 21, 0.75*sl); d, m = U(d, m, d2, m2); d2, m2 = kisi(x+8.9, y, z+2.6, 20, 0.3*math.sin(t*3)); return U(d, m, d2, m2)
    def cam(self, t): u = ease(t/self.dur); a = 1.68-0.12*u; R = 20.5-1.0*u; return camera((-5.9+R*math.cos(a), 5.4, R*math.sin(a)), (-5.9, 2.3, 0), 1.62)
    def hud(self, t): n = sum(t > self._tz(i)+0.7 for i in range(7)); return _t("çukur: {n}/7 poşet").format(n=n)+("  "+_t("DOLU") if n == 7 else "")
    def labels(self, t): return [(np.array([-5.2, 1.7, 0]), _t("KÜÇÜK ÇUKUR"))] if t < self._tz(6)+0.7 else [(np.array([-5.65, 3.7, -0.3]), _t("ÇABUCAK DOLDU"))]

KAS = np.array([[-2.75, 2.45, -0.7], [-1.85, 2.4, -0.6], [-2.2, 2.45, -1.35], [-2.9, 3.35, -0.7], [-2.1, 3.3, -0.7], [-1.55, 3.25, -0.8], [-2.5, 4.15, -0.8]])
# ---------- kürek çevrimi
class S3(Scene):
    dur = 10.0; maxd = 60.0
    def _u(self, t): k = t/self.dur; return float(np.interp(k, [0, 0.10, 0.22, 0.34, 0.58, 0.88, 1], [0, 0, 0.2, 0.4, 0.66, 1, 1]))
    def _C(self, t):
        u = self._u(t); a = ease((u-0.42)/0.24); b = ease((u-0.66)/0.34); A = CUK+np.array([0.55, 0.0, 0])*a; A[:, 0] = np.maximum(A[:, 0], CUK[:, 0]+(-4.35-CUK[:, 0])*0.55*a); M = np.array([-3.9, 3.0, -0.8]); D = A+(KAS-A)*b; D[:, 1] += 0.5*math.sin(math.pi*b); return D
    def sdf(self, x, y, z, t):
        d, m = kamyon(x, y, z, kurek(self._u(t)), -0.9, 0, True, kab=False); d, m = sokak(x, y, z, 0, d, m, False); s_ = ease((self._u(t)-0.5)/0.3); d2, m2 = torbalar(x, y, z, self._C(t), CR*(1-0.10*s_)); return U(d, m, d2, m2)
    def cam(self, t): u = ease(t/self.dur); a = 1.62-0.06*u; R = 15.5+0.5*u; return camera((-4.2+0.7*u+R*math.cos(a), 5.0, R*math.sin(a)), (-4.2+0.7*u, 2.75, 0), 1.62)
    def hud(self, t): u = self._u(t); return _t("kürek: HAZIR") if u < 0.02 else (_t("kürek: İNİYOR") if u < 0.41 else (_t("kürek: SÜPÜRÜYOR") if u < 0.67 else _t("kürek: YUKARI İTİYOR")))
    def labels(self, t):
        u = self._u(t); k = kurek(u); e = uc(k)
        if u < 0.42: return [(np.array([(k[0]+e[0])/2, (k[1]+e[1])/2, 0.1]), _t("DEV KÜREK"))]
        if u < 0.67: return [(np.array([e[0], e[1], 0.1]), _t("SÜPÜRÜR"))]
        return [(np.array([-2.3, 3.4, 0]), _t("KASAYA İTER"))]

# ---------- sıkıştırma: kürek ile duvar arası
class S4(Scene):
    dur = 12.0; maxd = 60.0; W0 = -0.35
    def _p(self, t): k = t/self.dur; return ease((k-0.30)/0.42)
    def _C(self, t):
        p = self._p(t); a = -3.62+1.55*p; w = (self.W0-a)/3; L = []; R = []
        for r in range(4):
            for c in range(3):
                j = 0.16*math.sin(r*2.3+c*1.7)*(1-p*0.6); L.append([a+w*(c+0.5)+j*w*0.5, 2.42+(0.98-0.10*p)*r+0.10*math.sin(c*2.1+r), -0.62-0.15*(c % 2)]); R.append([w*0.56, 0.56-0.03*p, 0.58])
        return np.array(L), np.array(R)
    def sdf(self, x, y, z, t):
        p = self._p(t); k = np.array([-4.6+1.45*p, 5.2-0.25*p, 28-10*p]); d, m = kamyon(x, y, z, k, self.W0, 0, True, kab=False); d, m = sokak(x, y, z, 0, d, m, False); C, R = self._C(t); d2, m2 = torbalar(x, y, z, C, R); d, m = U(d, m, d2, m2)
        u = uc(k); return U(d, m, lev(x, y, z, u, (u[0], 2.1), 0.15, 1.6, True), full(x, 20))
    def particles(self, t):
        k = t/self.dur; g = ease((k-0.33)/0.06)*(1-ease((k-0.80)/0.08))
        if g <= 0: return []
        n = int(70*g); i = np.arange(n); f = (hash1(i*1.0, 2.0)+t*0.45) % 1; x0 = -3.0+2.6*hash1(i*1.0, 5.0); y0 = 2.5+3.0*hash1(i*1.0, 9.0); P = np.stack([x0+0.25*np.sin(t*4+i), y0+2.4*f, np.full(n, 0.25)], 1); return [(P, np.where(f < 0.5, ord('o'), ord('°') if False else ord('.')), np.array([0.05, 0.50, 0.95]))]
    def cam(self, t): u = ease(t/self.dur); a = 1.52+0.08*u; R = 14.6-0.6*u; return camera((-2.3+R*math.cos(a), 5.0, R*math.sin(a)), (-2.3, 2.9, 0), 1.62)
    def hud(self, t): p = self._p(t); return _t("çöp: %{n}   hava: {h}").format(n=int(100-45*p), h=_t("ÇIKIYOR") if 0.02 < p < 0.98 else (_t("İÇERİDE") if p <= 0.02 else _t("ÇIKTI")))
    def labels(self, t):
        k = t/self.dur
        if k < 0.30: return [(np.array([self.W0+0.2, 4.6, 0]), _t("KALIN DUVAR"))]
        if k < 0.52: return [(np.array([-2.3, 3.4, 0]), _t("ARADA SIKIŞIR"))]
        return [(np.array([-1.5, 5.4, 0.2]), _t("HAVASI ÇIKAR"))] if k < 0.78 else [(np.array([-1.3, 3.6, 0]), _t("ÇÖP KÜÇÜLDÜ"))]

# ---------- kasa doldukça duvar öne çekilir
class S5(Scene):
    dur = 9.0; maxd = 60.0; N = 4
    def _faz(self, t): k = min(0.999, max(0, (t/self.dur-0.04)/0.86))*self.N; return int(k), k-int(k)
    def _w(self, t): n, f = self._faz(t); return -1.3+4.1*(n+ease((f-0.62)/0.38))/self.N
    def sdf(self, x, y, z, t):
        n, f = self._faz(t); w = self._w(t); d, m = kamyon(x, y, z, kurek(f), w, 0, True); d, m = sokak(x, y, z, 0, d, m, False); a = -3.45+0.5*max(0, math.sin(math.pi*min(1, max(0, (f-0.66)/0.34)))); d, m = U(d, m, yigin(x, y, z, a, w, 5.85), full(x, 1))
        if 0.12 < f < 0.9: b = ease((f-0.45)/0.21); c = ease((f-0.66)/0.24); q = CUK[:4]+np.array([0.5*b, 0, 0]); q = q+(np.array([-3.3, 3.3, -0.8])-q)*c; d2, m2 = torbalar(x, y, z, q, CR[:4]*(1-0.3*c)); d, m = U(d, m, d2, m2)
        return d, m
    def post(self, ch, col, ctx): bloky(ch, col, ctx, self._w(ctx['t']))
    def particles(self, t): n = 22; w = self._w(t); i = np.arange(n); f = (i/n+t*0.35) % 1; return [(np.stack([w+0.5+f*max(0.1, 3.0-w), np.full(n, 5.0), np.full(n, 0.1)], 1), np.full(n, ord('>')), np.array([0.90, 0.20, 0.12]))] if w < 2.3 else []
    def cam(self, t): u = ease(t/self.dur); a = 1.63-0.07*u; R = 24.0-0.5*u; return camera((0.3+R*math.cos(a), 5.6, R*math.sin(a)), (0.3, 3.2, 0), 1.62)
    def hud(self, t): return _t("kasa: %{n} dolu").format(n=int(round(100*(self._w(t)+3.5)/6.3)))
    def labels(self, t): return [(np.array([self._w(t)+0.2, 5.0, 0.1]), _t("DUVAR ÖNE ÇEKİLİR"))] if t < 0.62*self.dur else [(np.array([-0.5, 4.2, 0]), _t("SIMSIKI DOLDU"))]

# ---------- boşaltma + kapanış
class S6(Scene):
    dur = 14.0; maxd = 70.0; rg = np.random.default_rng(4); NB = 22
    BX = rg.uniform(-9.6, -5.9, NB); BY = np.sort(rg.uniform(0, 1, NB)); BZ = rg.uniform(-1.6, 0.6, NB); YK = np.array([0.5+2.3*b*max(0.1, 1-abs(x+7.6)/2.3) for x, b in zip(BX, BY)])
    def _son(self): return self.dur-4.0
    def _ac(self, t): return 1.35*ease((t-0.05*self.dur)/(0.16*self.dur))
    def _q(self, t): a = 0.27*self.dur; return ease((t-a)/max(1, self._son()-a))
    def _w(self, t): return 2.8-6.1*self._q(t)
    def sdf(self, x, y, z, t):
        w = self._w(t); q = self._q(t); d, m = kamyon(x, y, z, kurek(0), w, 0, True, self._ac(t)); d, m = sokak(x, y, z, 0, d, m, False)
        if w > -3.25: sol = -3.45-1.0*min(1, q*6)*(1-ease((q-0.85)/0.15)); d, m = U(d, m, yigin(x, y, z, sol, w, 5.85), full(x, 1))
        if q > 0:
            i = np.arange(self.NB); u = np.clip((q-0.04-0.86*i/self.NB)/0.10, 0, 1); s = u > 0; h = 4.6-2.4*hash1(i*1.0, 3.0); X = -4.5+(self.BX+4.5)*u; Y = h+(self.YK-h)*u*u; C = np.stack([X, Y, self.BZ], 1)[s]
            if len(C): d2, m2 = torbalar(x, y, z, C, np.tile([[0.66, 0.5, 0.6]], (len(C), 1))); d, m = U(d, m, d2, m2)
        return d, m
    def post(self, ch, col, ctx): bloky(ch, col, ctx, self._w(ctx['t']))
    def particles(self, t):
        q = self._q(t); w = self._w(t); n = 22
        if q <= 0.01 or q > 0.97: return []
        f = (np.arange(n)/n+t*0.35) % 1; return [(np.stack([3.0-f*max(0.1, 2.5-w), np.full(n, 5.0), np.full(n, 0.1)], 1), np.full(n, ord('<')), np.array([0.10, 0.35, 0.90]))]
    def cam(self, t): u = ease(t/self.dur); a = 1.64-0.08*u; R = 28.0; return camera((-1.4+R*math.cos(a), 6.6, R*math.sin(a)), (-1.4, 4.6, 0), 1.62)
    def hud(self, t): q = self._q(t); return _t("kapak: AÇILIYOR") if q <= 0 else (_t("duvar: ARKAYA İTİYOR") if q < 0.99 else _t("kasa: BOŞ"))
    def labels(self, t):
        if t > self.dur-3.6: return []
        q = self._q(t)
        if q <= 0.0: a = self._ac(t); return [(np.array([-3.5-2.6*math.cos(a*0.9), 6.1-2.0*math.cos(a)+2.2*math.sin(a), 0]), _t("ARKA KAPAK KALKAR"))]
        return [(np.array([self._w(t)+0.2, 4.6, 0.1]), _t("AYNI DUVAR İTER"))]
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
