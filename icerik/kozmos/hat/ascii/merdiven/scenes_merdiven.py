import sys as _sy, os as _oo; _sy.path.insert(0, _oo.path.join(_oo.path.dirname(_oo.path.abspath(__file__)), '..', 'ortak'))
from dil import t as _t, yukle; t = _t; yukle(_oo.path.join(_oo.path.dirname(_oo.path.abspath(__file__)), 'ceviri_en.json'))
# Kozmos Lab ASCII (açık tema): "Yürüyen merdiven: basamaklar nereye gidiyor?" — 1 birim = bir basamak derinliği (yaklaşık 40 cm)
import numpy as np, math
from engine import *

def full(x, m): return np.full(x.shape, m, np.int32)
def ease(u): u = min(1.0, max(0.0, u)); return u*u*(3-2*u)
def cyl_z(x, y, z, r, h): return cyl_y(x, z, y, r, h)

# ---------- 2B yollar: yoğun nokta listesi + ızgarada en yakın uzaklık/yol konumu tablosu (merdiven z boyunca düz olduğu için yeter)
XR, YR, DG = (-13.0, 13.0), (-7.5, 11.5), 0.05
_gx, _gy = np.arange(XR[0], XR[1], DG), np.arange(YR[0], YR[1], DG)
class Yol:
    def __init__(self, P, th=None):
        self.P = P = np.asarray(P, float); self.s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); self.L = float(self.s[-1]); self.th = th
        A, B = P[:-1], P[1:]-P[:-1]; bb = (B*B).sum(1)+1e-12; D = np.full((len(_gx), len(_gy)), 1e9); S = np.zeros_like(D); X, Y = _gx[:, None], _gy[None]
        for k in range(len(A)):
            h = np.clip(((X-A[k, 0])*B[k, 0]+(Y-A[k, 1])*B[k, 1])/bb[k], 0, 1); d = (X-A[k, 0]-h*B[k, 0])**2+(Y-A[k, 1]-h*B[k, 1])**2; q = d < D; D[q] = d[q]; S[q] = (self.s[k]+h*(self.s[k+1]-self.s[k]))[q]
        self.D = np.sqrt(D).astype(np.float32); self.S = S.astype(np.float32)
    def bak(self, x, y):
        """(uzaklık, en yakın yol konumu); uzaklık çift doğrusal, tablo dışında alttan tahmin"""
        fx, fy = (x-XR[0])/DG, (y-YR[0])/DG; cx, cy = np.clip(fx, 0, len(_gx)-1.001), np.clip(fy, 0, len(_gy)-1.001); i, j = cx.astype(int), cy.astype(int); u, v = cx-i, cy-j; D = self.D
        d = (D[i, j]*(1-u)+D[i+1, j]*u)*(1-v)+(D[i, j+1]*(1-u)+D[i+1, j+1]*u)*v
        return d+np.hypot(fx-cx, fy-cy)*DG*0.7, self.S[i, j]
    def nok(self, s): return np.interp(s, self.s, self.P[:, 0]), np.interp(s, self.s, self.P[:, 1])

XA, DY, XB, RD = 3.9, 4.5, 6.2, 1.3                             # eğimli kısmın yarı boyu, yükseklik, sahanlık ucu, dönüş yarıçapı
def profil(xb, n=150):
    """üst hat: sahanlık, eğim, sahanlık (köşeler yumuşak)"""
    x = np.linspace(-xb, xb, n); g = lambda q: 0.5*(q+np.sqrt(q*q+0.35)); e = DY/(2*XA); return np.stack([x, e*(g(x+XA)-g(x-XA))], 1)
def halka(xb, r, dy0, n=150):
    U_ = profil(xb, n)+[0, dy0]; A_ = profil(xb, n)[::-1]+[0, dy0-2*r]; q = np.linspace(0, math.pi, 26)[1:-1]
    sag = np.stack([U_[-1, 0]+r*np.sin(q), U_[-1, 1]-r+r*np.cos(q)], 1); A_[:, 1] += (U_[-1, 1]-2*r)-A_[0, 1]; sol = np.stack([U_[0, 0]-r*np.sin(q), A_[-1, 1]+r-r*np.cos(q)], 1)
    return np.concatenate([U_, sag, A_, sol, U_[:1]]), n
_z, _n = halka(XB, RD, 0.0); _d = np.gradient(_z, axis=0); _fi = np.unwrap(np.arctan2(_d[:, 1], _d[:, 0])); _fi -= _fi[5]
_fi[:_n] = 0.0; _fi[-1] = -2*math.pi; ZIN = Yol(_z, _fi)                      # zincir: yukarıda basamak hep yatay, dönüşte zincirle döner
NB = round(ZIN.L); PB = ZIN.L/NB                                              # basamak sayısı ve aralığı
UST = float(ZIN.s[_n-1])                                                      # üst hattın uzunluğu
_p = profil(XB); _e = np.gradient(_p, axis=0); _e /= np.linalg.norm(_e, axis=1)[:, None]; _nr = np.stack([-_e[:, 1], _e[:, 0]], 1)
TB = np.array([-0.42, -0.62])                                                 # ikinci tekerlek çiftinin basamaktaki yeri
YOLA, YOLB = Yol(_p-_nr*0.25), Yol(_p+TB-_nr*0.25); ORTA, UHAT = Yol(_p+[0, -RD]), Yol(_p)
_t0, _ = halka(XB+0.9, 0.95, 3.0); TUT = Yol(_t0)                            # el tutamağı: kapalı döngü

def basamak(x, y, z, off, kirmizi=None, teker=True, zw=1.25, ust=False, sade=False):
    """zincire dizili basamaklar; en yakın üç basamak hesaplanır. off: zincirin ilerlemesi"""
    _, s0 = (UHAT if ust else ZIN).bak(x, y); i0 = np.round((s0-off)/PB); d = np.full(x.shape, 1e9); m = full(x, 24); az = np.abs(z)
    for j in (-1, 0, 1):
        i = i0+j; s = (i*PB+off) % ZIN.L; px, py = ZIN.nok(s); th = np.interp(s, ZIN.s, ZIN.th); c, q = np.cos(th), np.sin(th); X, Y = x-px, y-py; u, v = c*X+q*Y, -q*X+c*Y
        r = full(x, 24) if kirmizi is None else np.where((i.astype(int) % NB) == kirmizi, 20, 24).astype(np.int32)
        a = box(u+0.35, v-0.28, z, 0.50, 0.06, zw); d, m = U(d, m, a, np.where((r != 20) & (np.abs(u-0.10) < 0.07), 21, r))        # basılan yüzey + sarı kenar
        d, m = U(d, m, box(u+0.82, v+0.02, z, 0.04, 0.30, zw), np.where(r == 20, 20, 23).astype(np.int32))                               # dikey yüz
        d, m = U(d, m, np.maximum(capsule(u, v, az*0, (0.0, 0.0, 0), (TB[0], TB[1], 0), 0.07), np.abs(az-zw+0.02)-0.06), r); d, m = U(d, m, np.maximum(capsule(u, v, az*0, (TB[0], TB[1], 0), (-0.80, 0.2, 0), 0.05), np.abs(az-zw+0.02)-0.06), r)
        if teker:
            d, m = U(d, m, cyl_z(u, v, az-zw-0.17, 0.18, 0.09), full(x, 25 if sade else 20)); d, m = U(d, m, cyl_z(u-TB[0], v-TB[1], az-zw-0.42, 0.18, 0.09), full(x, 25 if sade else 22))
    return d*0.9, m
def kisi(x, y, z, renk, adim=None, s=1.0, tut=False):
    """ayakta duran/yürüyen kişi; ayaklar y=0, yüzü +x"""
    x, y, z = x/s, y/s, z/s; a = 0.0 if adim is None else 0.42*math.sin(adim); d, m = capsule(x, y, z, (0, 2.0, 0), (0, 3.05, 0), 0.42), full(x, renk)
    d, m = U(d, m, np.sqrt((x-0.05)**2+(y-3.88)**2+z*z)-0.36, full(x, 31)); d, m = U(d, m, np.maximum(np.sqrt((x+0.02)**2+(y-3.95)**2+z*z)-0.40, 3.88-y+0.6*(x-0.05)), full(x, 25))
    for sg in (-1, 1): d, m = U(d, m, capsule(x, y, z-sg*0.2, (0, 1.8, 0), (sg*a*1.5, 0.16, 0), 0.17), full(x, 24)); d, m = U(d, m, capsule(x, y, z-sg*0.2, (sg*a*1.5, 0.1, 0), (sg*a*1.5+0.28, 0.1, 0), 0.11), full(x, 25))
    d, m = U(d, m, capsule(x, y, z-0.50, (0, 3.0, 0), (0.1, 2.0, 0.1), 0.12), full(x, renk)); el = (0.75, 2.45, -0.75) if tut else (-0.05, 2.0, -0.55); return_ = U(d, m, capsule(x, y, z, (0, 3.0, -0.45), el, 0.12), full(x, renk)); return return_[0]*s, return_[1]
TREAD = 0.34
def kisi_yer(q):
    """q: üst hat boyunca konum; uçlardan sonra düz zeminde yürür. (x, y, yürüyor mu)"""
    if q < 0: return -XB+q-0.35, TREAD, True
    if q > UST: return XB+(q-UST)-0.35, DY_+TREAD, True
    a, b = ZIN.nok(q); return float(a)-0.35, float(b)+TREAD, False
DY_ = float(_p[-1, 1])
def zemin(x, y, z, ust=True, zz=4.5, onu=99.0):
    """alt ve üst kat döşemesi (basamaklar tarak plakasının altından çıkar/girer)"""
    d, m = np.maximum(box(x+XB+0.15+5.0, y-0.17, z, 5.0, 0.16, zz), z-onu), full(x, 28)
    d, m = U(d, m, np.maximum(box(x+XB+0.25, y-0.24, z, 0.35, 0.12, 1.3), z-onu), full(x, 21))
    if ust: d, m = U(d, m, np.maximum(box(x-XB-0.15-5.0, y-DY_-0.17, z, 5.0, 0.16, zz), z-onu), full(x, 28)); d, m = U(d, m, np.maximum(box(x-XB-0.25, y-DY_-0.24, z, 0.35, 0.12, 1.3), z-onu), full(x, 21))
    return d, m
def tutamak(x, y, z, off, zler=(1,), kalin=0.17, renk=25):
    q, s = TUT.bak(x, y); m = np.where(((s-off) % 2.0) < 0.35, 20, renk).astype(np.int32); d = np.full(x.shape, 1e9)
    for zz in zler: d = np.minimum(d, np.sqrt(q*q+(z-zz*1.75)**2)-kalin)
    return d, m
def cam_panel(x, y, z, zz):
    """korkuluk paneli: tutamak halkasının içi"""
    q, _ = ORTA.bak(x, y-RD-2.05); return np.maximum(np.maximum(q-0.95, np.abs(x)-XB-1.2), np.abs(z-zz*1.75)-0.05)
def yan(x, y, z, zz, r=1.72): q, _ = ORTA.bak(x, y); return np.maximum(q-r, np.abs(z-zz*1.98)-0.08)
def disli(x, y, z, cx, cy, r, a, zz=1.15, n=16):
    px, py = x-cx, y-cy; an = np.arctan2(py, px)-a; rr = np.sqrt(px*px+py*py); d = np.maximum(rr-r-0.07*np.sign(np.sin(an*n)), np.abs(np.abs(z)-zz)-0.09)*0.7
    del_ = np.maximum(np.abs(rr-r*0.58)-r*0.20, 0.13*r+0.05-np.abs(np.sin(an*2.5))*rr*0.4); return np.maximum(d, -del_*0.7)

def gok(t):
    k = (ROW / ROWS)[:, None]
    return np.array([0.93, 0.94, 0.98])[None]*(1-k) + np.array([0.99, 0.97, 0.91])[None]*k
def duvar(ch, col, dist):
    """arka duvar: seyrek karo çizgileri"""
    b = (ch == 32) & ~np.isfinite(dist); s = b & (ROW % 9 == 4) & (COL % 2 == 0); ch[s] = ord('-'); col[s] = np.array([0.80, 0.82, 0.88]); s = b & (COL % 18 == 9) & (ROW % 2 == 0); ch[s] = ord(':'); col[s] = np.array([0.80, 0.82, 0.88])

class Scene:
    maxd = 80.0; steps = 150; k = 0.85; fog = 0.0; amb = 0.35
    light = np.array([-0.35, 0.8, 0.65]); light_theme = True
    def hud(self, t): return ""
    def background(self, t): return gok(t)
    def post(self, ch, col, ctx): pass
    def particles(self, t): return []
    def labels(self, t): return []
    def extra(self, t, ch, col, dist): duvar(ch, col, dist)
def ZP(s): a, b = ZIN.nok(s % ZIN.L); return np.array([float(a), float(b), 1.5])

# ---------- açılış: dışarıdan merdiven ve insanlar
class S1(Scene):
    dur = 9.0; V = 1.25
    def _q(self, t): return [(1.0+i*7.0+self.V*t+0.0) % 21.0-4.0 for i in range(3)]
    def sdf(self, x, y, z, t):
        d, m = basamak(x, y, z, self.V*t, teker=False, zw=1.5); d2, m2 = zemin(x, y, z); d, m = U(d, m, d2, m2)
        for s in (-1, 1): d, m = U(d, m, yan(x, y, z, s), full(x, 24))
        d, m = U(d, m, cam_panel(x, y, z, -1), full(x, 22)); d2, m2 = tutamak(x, y, z, self.V*t, (-1, 1)); d, m = U(d, m, d2, m2)
        for i, q in enumerate(self._q(t)):
            X, Y, yu = kisi_yer(q); X = PB*0+X; d2, m2 = kisi(x-X, y-Y, z-(-0.5, 0.45, -0.1)[i], (20, 23, 21)[i], q*2.6 if yu else None, 0.92); d, m = U(d, m, d2, m2)
        return d, m
    def cam(self, t): u = ease(t/self.dur); a = 2.18-0.30*u; R = 26.5-2.5*u; return camera((R*math.cos(a), 11.5-1.5*u, R*math.sin(a)), (0.2+0.7*u, 0.7+0.5*u, 0), 1.62)
    def hud(self, t): return _t("basamak: BİTMİYOR")
    def labels(self, t):
        k = t/self.dur; L = []
        if 0.10 < k < 0.52: L.append((np.array([0.0, 2.6, 1.0]), _t("HEP YUKARI")))
        if k > 0.55: L.append((np.array([XB, DY_+0.4, 1.0]), _t("NEREYE GİDİYOR?")))
        return L

# ---------- yandan kesit: kapalı zincir, basamak altta geri döner
class S2(Scene):
    dur = 11.0; V = 2.1; K = 0
    def _off(self, t): return 6.2+self.V*t
    def sdf(self, x, y, z, t):
        o = self._off(t); d, m = basamak(x, y, z, o, kirmizi=0, sade=True); d2, m2 = zemin(x, y, z, onu=1.3); d, m = U(d, m, d2, m2)
        q, s = ZIN.bak(x, y); d, m = U(d, m, np.sqrt(q*q+(np.abs(z)-1.42)**2)-0.06, full(x, 25)); d, m = U(d, m, yan(x, y, z, -1, 1.95), full(x, 30))
        for cx, cy in ((XB, DY_-RD), (-XB, -RD)): d, m = U(d, m, disli(x, y, z, cx, cy, 1.12, -o/RD, 0.9), full(x, 29))
        d2, m2 = tutamak(x, y, z, o, (-1,)); d, m = U(d, m, d2, m2)
        for i in (5, 27): X, Y, yu = kisi_yer((i*PB+self.V*t) % 24-4.0); d2, m2 = kisi(x-X, y-Y, z+0.2, (23, 21)[i > 9], (X*2.6) if yu else None, 0.92); d, m = U(d, m, d2, m2)
        return d, m
    def cam(self, t): u = ease(t/self.dur); a = 1.50-0.10*u; R = 27.0-1.5*u; return camera((R*math.cos(a), 4.6, R*math.sin(a)), (0, 0.3, 0), 1.62)
    def hud(self, t): return _t("zincir: KAPALI DÖNGÜ   basamak: {n}").format(n=NB)
    def labels(self, t):
        s = self._off(t) % ZIN.L; L = []; P = ZP(s)
        if s < UST-1.0: L.append((P+[0, 0.3, 0], _t("ZİNCİRE BAĞLI BASAMAK")))
        elif s < UST+math.pi*RD+0.8: L.append((P, _t("ALTA KIVRILIR")))
        elif s < ZIN.L-math.pi*RD-0.5: L.append((P, _t("ALTTAN GERİ DÖNER")))
        else: L.append((P, _t("BAŞTAN BAŞLAR")))
        return L
    def particles(self, t):
        n = 40; s = (np.arange(n)/n*(UST-1)+self.V*t) % (UST-1)+UST+math.pi*RD+0.5; a, b = ZIN.nok(s); P = np.stack([a, b-1.15, np.full(n, 1.9)], 1); return [(P, np.full(n, ord('<')), np.array([0.90, 0.25, 0.12]))]

# ---------- yakın çekim: iki tekerlek çifti, iki ayrı yol
class S3(Scene):
    dur = 12.0; V = 0.40; maxd = 45.0; k = 0.8
    def sdf(self, x, y, z, t):
        o = self.V*t; d, m = basamak(x, y, z, o, zw=1.25, ust=True); az = np.abs(z)
        for Y, zz, r in ((YOLA, 1.42, 20), (YOLB, 1.67, 22)): q, _ = Y.bak(x, y); d, m = U(d, m, np.maximum(q-0.06, np.abs(az-zz)-0.11), full(x, r))
        d, m = U(d, m, yan(x, y, z, -1, 1.95), full(x, 30)); i = round((UST*0.56-self.V*self.dur*0.5)/PB)
        X, Y = ZIN.nok(i*PB+o); bx, by = x-float(X)+0.35, y-float(Y)-TREAD; d, m = U(d, m, box(bx, by-0.62, z-0.55, 0.34, 0.55, 0.26)-0.05, full(x, 21)); return U(d, m, np.maximum(np.abs(np.maximum(np.abs(bx)-0.16, np.abs(by-1.3)-0.22))-0.04, np.abs(z-0.55)-0.06), full(x, 25))
    def cam(self, t): u = ease(t/self.dur); a = 1.42-0.18*u; R = 9.6-1.0*u; return camera((0.1+R*math.cos(a), 3.0-0.3*u, R*math.sin(a)), (0.1, 1.05, 0), 1.6)
    def hud(self, t): return _t("basamağın eğimi: 0 derece")
    def _tk(self, t, hx, b):
        i = round((UST*0.5+hx-self.V*t)/PB); s = i*PB+self.V*t; X, Y = ZIN.nok(s); return np.array([float(X)+(TB[0] if b else 0), float(Y)+(TB[1] if b else 0), 1.8 if b else 1.55])
    def labels(self, t):
        k = t/self.dur; L = []
        if k < 0.30: L.append((self._tk(t, -1.0, False), _t("1. TEKERLEK ÇİFTİ")))
        if 0.12 < k < 0.36: L.append((self._tk(t, -1.0, True)+[0, -0.05, 0], _t("2. TEKERLEK ÇİFTİ")) if k > 0.30 else (self._tk(t, 1.0, True), _t("2. TEKERLEK ÇİFTİ")))
        if 0.38 < k < 0.64: a, b = YOLA.nok(YOLA.L*0.34); L.append((np.array([a, b, 1.5]), _t("1. YOL"))); a, b = YOLB.nok(YOLB.L*0.63); L.append((np.array([a, b, 1.8]), _t("2. YOL")))
        if k > 0.68: p = self._tk(t, 0.9, False); L.append((p+[-0.3, 0.33, -0.3], _t("BASAMAK HEP DÜZ")))
        return L

# ---------- giriş: yollar yataylaşır, basamaklar düz zemin olur
class S4(Scene):
    dur = 12.0; V = 0.95; maxd = 50.0; k = 0.8
    def sdf(self, x, y, z, t):
        o = self.V*t; d, m = basamak(x, y, z, o, zw=1.25); az = np.abs(z)
        for Y, zz, r in ((YOLA, 1.42, 20), (YOLB, 1.67, 22)): q, _ = Y.bak(x, y); d, m = U(d, m, np.maximum(q-0.06, np.abs(az-zz)-0.11), full(x, r))
        d2, m2 = zemin(x, y, z, ust=False, onu=1.3); d, m = U(d, m, d2, m2); d, m = U(d, m, disli(x, y, z, -XB, -RD, 1.12, -o/RD, 0.9), full(x, 29)); d, m = U(d, m, yan(x, y, z, -1, 1.95), full(x, 30))
        d2, m2 = tutamak(x, y, z, o, (-1,)); d, m = U(d, m, d2, m2)
        X, Y, yu = kisi_yer(self.V*(t-self.dur*0.46)); d2, m2 = kisi(x-X, y-Y, z-0.1, 20, X*2.6 if yu else None, 0.92); return U(d, m, d2, m2)
    def cam(self, t): u = ease(t/self.dur); a = 1.62-0.12*u; R = 14.0-0.8*u; return camera((-3.9+0.5*u+R*math.cos(a), 4.4, R*math.sin(a)), (-3.9+0.5*u, -0.1, 0), 1.6)
    def hud(self, t): return _t("sahanlık: YATAY   ilerisi: EĞİMLİ")
    def labels(self, t):
        k = t/self.dur; L = []
        if 0.04 < k < 0.34: L.append((np.array([-5.0, -0.92, 1.7]), _t("YOLLAR YATAYLAŞIR")))
        if 0.36 < k < 0.68: L.append((np.array([-4.9, 0.36, 1.2]), _t("BASAMAKLAR AYNI HİZADA")))
        if k > 0.72: L.append((np.array([-1.0, 1.9, 1.2]), _t("SONRA MERDİVEN OLUR")))
        return L

# ---------- el tutamağı: ikinci kapalı döngü, aynı motor + kapanış
class S5(Scene):
    dur = 12.0; V = 1.5
    MK = np.array([3.0, 1.15])                                                 # motor yeri (üst sahanlığın altı)
    def sdf(self, x, y, z, t):
        o = self.V*t; d, m = basamak(x, y, z, o, teker=False); d2, m2 = zemin(x, y, z, onu=1.3); d, m = U(d, m, d2, m2); d, m = U(d, m, yan(x, y, z, -1, 1.95), full(x, 30))
        d2, m2 = tutamak(x, y, z, o, (-1, 1), 0.24, 21); d, m = U(d, m, d2, m2)
        for cx, cy in ((XB, DY_-RD), (-XB, -RD)): d, m = U(d, m, disli(x, y, z, cx, cy, 1.12, -o/RD, 0.9), full(x, 29))
        # motor: altta, zincirle üst dişliye; dişliden tutamağın kasnağına ikinci zincir
        mx, my = x-7.0, y+0.55; d, m = U(d, m, cyl_z(mx, my, z-1.3, 0.95, 1.0), full(x, 23)); d, m = U(d, m, cyl_z(mx, my, z-2.35, 0.42, 0.14), full(x, 25)); d, m = U(d, m, box(mx, my+1.05, z-1.3, 1.1, 0.14, 1.1), full(x, 13))
        a = -o/0.42; d, m = U(d, m, capsule(mx-0.27*math.cos(a), my-0.27*math.sin(a), z, (0, 0, 2.4), (0, 0, 2.52), 0.08), full(x, 20))
        kx, ky = self._kas(); d, m = U(d, m, disli(x, y, z-0.55, kx, ky, 0.62, -o/0.62, 1.2, 12), full(x, 20))
        for (p, q), r1, r2 in ((((7.0, -0.55), (XB, DY_-RD)), 0.42, 0.7), (((XB, DY_-RD), (kx, ky)), 0.7, 0.5)):
            v = np.array(q)-p; v = v/np.linalg.norm(v); nn = np.array([-v[1], v[0]])
            for s in (-1, 1): d, m = U(d, m, capsule(x, y, z, (*(np.array(p)+s*r1*nn), 2.35), (*(np.array(q)+s*r2*nn), 2.35), 0.07), full(x, 25))
        d, m = U(d, m, cyl_z(x-XB, y-DY_+RD, z-1.9, 0.7, 0.5), full(x, 29))
        X, Y, yu = kisi_yer((8+self.V*t) % 20-3.0); d2, m2 = kisi(x-X, y-Y, z-0.65, 20, X*2.6 if yu else None, 0.92, True); return U(d, m, d2, m2)
    def _kas(self): a, b = profil(XB)[int(150*0.80)]; return float(a), float(b)+3.0-2*0.95-0.80
    def cam(self, t): u = ease(t/self.dur); a = 1.40-0.14*u; R = 27.0-1.0*u; return camera((0.5+R*math.cos(a), 6.2, R*math.sin(a)), (0.5, 1.2, 0), 1.62)
    def hud(self, t): return _t("basamak ve tutamak: AYNI HIZ")
    def labels(self, t):
        k = t/self.dur; L = []
        if k < 0.34: L.append((np.array([-1.0, 4.7, 1.9]), _t("EL TUTAMAĞI: KAPALI DÖNGÜ")))
        if 0.36 < k < 0.72: L.append((np.array([7.0, -0.3, 2.4]), _t("AYNI MOTOR")))
        return L
    def extra(self, t, ch, col, dist):
        duvar(ch, col, dist)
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
