import sys as _sy, os as _oo; _sy.path.insert(0, _oo.path.join(_oo.path.dirname(_oo.path.abspath(__file__)), '..', 'ortak'))
from dil import t as _t, yukle; t = _t; yukle(_oo.path.join(_oo.path.dirname(_oo.path.abspath(__file__)), 'ceviri_en.json'))
# Kozmos Lab ASCII (açık tema): "Açılır köprü nasıl kalkıyor?" — 1 birim yaklaşık 3 m; yol x boyunca, su yolu z boyunca; kanatlar x=±6,2 mafsalında döner
import numpy as np, math
from engine import *

def full(x, m): return np.full(x.shape, m, np.int32)
def ease(u): u = min(1.0, max(0.0, u)); return u*u*(3-2*u)
def cyl_z(x, y, z, r, h): return cyl_y(x, z, y, r, h)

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

def sar(q, T): return q-T*np.round(q/T)
def rot(u, v, a): c, s = math.cos(a), math.sin(a); return c*u+s*v, -s*u+c*v
PX, PY, L = 6.2, 3.55, 6.2                        # mafsal yeri, kanat boyu
def kanat(x, y, z, th, disli=True, yari=False):
    """tek denklem, iki kanat (|x| aynası): a orta boşluğa doğru, b yukarı"""
    a, b = rot(PX-np.abs(x), y-PY, th)
    d = box(a-L/2+0.02, b-0.28, z, L/2-0.03, 0.14, 1.75); m = np.where(b > 0.40, np.where((np.abs(z) < 0.10) & (np.abs(sar(a, 1.3)) < 0.40), 21, 25), 24).astype(np.int32)
    # alttan kafes kiriş: uca doğru incelir
    h = np.clip(0.95-0.13*a, 0.12, 1.0); zz = np.abs(z)-1.45; k = np.maximum(np.maximum(np.maximum(b-0.14, -b+0.14-h), np.abs(zz)-0.09), np.maximum(-a, a-L+0.1))*0.8
    s = np.abs(sar(a+b*0.9, 0.9)); m2 = np.where((s < 0.16) | (b < 0.26-h), 24, 22).astype(np.int32); d, m = U(d, m, k, m2)
    # görünmeyen arka uç + ağırlık
    d, m = U(d, m, box(a+1.1, b+0.32, z, 1.25, 0.24, 1.35), full(x, 24)); w = box(a+2.35, b+0.62, z, 0.62, 0.66, 1.5)-0.03
    d, m = U(d, m, w, np.where((np.abs(sar(b, 0.44)) < 0.05) | (np.abs(sar(a, 0.62)) < 0.05), 24, 20).astype(np.int32))
    if disli:
        r = np.hypot(a, b); an = np.arctan2(b, a); R = 1.62+0.09*np.sign(np.sin(an*30)); g = np.maximum(np.maximum(r-R, 1.12-r), np.abs(z-1.66)-0.13); g = np.maximum(g, np.maximum(b*1.0+a*0.10, a*0.98+b*0.17))*0.75
        d, m = U(d, m, g, np.where(r > 1.45, 21, 29).astype(np.int32))
    d, m = U(d, m, cyl_z(a, b, z, 0.30, 1.95), np.where(np.hypot(a, b) < 0.14, 25, 5).astype(np.int32)); return d, m
def pinyon(x, y, z, th):
    X = PX-np.abs(x); Y = y-(PY-2.04); r = np.hypot(X, Y); an = np.arctan2(Y, X)+th*1.62/0.42; d = np.maximum(r-0.40-0.08*np.sign(np.sin(an*8)), np.abs(z-1.66)-0.20)*0.75; m = np.where(np.abs(np.sin(an*2)) < 0.30, 25, 20).astype(np.int32)
    return U(d, m, cyl_z(X, Y, z-2.05, 0.13, 0.35), full(x, 5))
def ayak(x, y, z, kesik):
    """içi boş taş ayak: X 4,2..10; ön yüz (z>1,2) kesitte açık"""
    X = np.abs(x)-7.1; dis = box(X, y-0.6, z, 2.95, 2.75, 2.5); oy = box(X+0.05, y-1.65, z, 2.55, 2.1, 2.1); d = np.maximum(dis, -oy)
    if kesik: d = np.maximum(d, z-0.0)
    sr = np.floor((y+3)/0.55); tas = (np.abs(sar(y, 0.55)) < 0.05) | (np.abs(sar(X+0.45*(sr % 2)+z, 1.25)) < 0.05); m = np.where(tas, 12, 2).astype(np.int32); m = np.where((oy < 0.12) & (oy > -0.3) & (z < 0.1), 26, m).astype(np.int32)
    return d, m
def yol_sabit(x, y, z):
    X = np.abs(x)-PX; d = np.maximum(box(X-15.1, y-PY-0.28, z, 14.98, 0.14, 1.75), -1e9); m = np.where(y > PY+0.40, np.where((np.abs(z) < 0.10) & (np.abs(sar(X, 1.3)) < 0.40), 21, 25), 26).astype(np.int32); d, m = U(d, m, box(X-15.1, y-PY-0.62, np.abs(z)-1.72, 14.98, 0.06, 0.05), full(x, 24)); X2 = np.where(X > 4, sar(X, 3.0), 9)
    return U(d, m, np.maximum(box(X2, y-1.0, z, 0.30, 2.6, 1.5), -X+4.2), full(x, 26))
def su(x, y, z, t): w = 0.07*np.sin(x*1.3+t*2)+0.06*np.sin(z*1.1-t*1.6+x*0.4); return (y-w)*0.85, full(x, 3)
def kiyi(x, y, z): return box(np.abs(x)-27, y+0.0, z, 15.0, 0.6, 90), full(x, 27)
def araba(x, y, z, renk):
    d, m = box(x, y-0.38, z, 0.78, 0.20, 0.40)-0.05, full(x, renk); d, m = U(d, m, box(x-0.05, y-0.72, z, 0.42, 0.20, 0.35)-0.03, full(x, 8))
    for cx in (-0.48, 0.48): d, m = U(d, m, cyl_z(x-cx, y-0.18, np.abs(z)-0.38, 0.19, 0.09), full(x, 25))
    return d, m
def bekleyen(x, y, z, d, m, kay=0.0):
    y0 = y-PY-0.42
    for cx, cz, r in ((-8.4, 0.75, 20), (-10.6, 0.75, 21), (8.2, 0.75, 22), (10.3, 0.75, 20)): d2, m2 = araba((x-cx-kay)*(1 if cx < 0 else -1), y0, z-cz, r); d, m = U(d, m, d2, m2)
    X = np.abs(x)-6.9; d, m = U(d, m, box(X, y0-0.75, z, 0.07, 0.07, 1.5), np.where(np.abs(sar(z, 0.8)) < 0.2, 20, 30).astype(np.int32)); return U(d, m, box(X, y0-0.4, np.abs(z)-1.55, 0.10, 0.42, 0.10), full(x, 24))
def gemi(x, y, z, sz, t, renk=22):
    """pruvası -z yönünde"""
    Z = z-sz; Y = y-0.10*math.sin(t*1.5); w = 1.75*np.sqrt(np.clip(1-(np.clip(-Z-1.0, 0, 4.2)/4.2)**2, 0, 1)); d = np.maximum(np.maximum(np.abs(x)-w*(0.72+0.22*np.clip(Y, 0, 1.4)), np.abs(Z+0.6)-4.5), np.maximum(Y-1.35, -Y-0.8))*0.7; m = np.where(Y > 1.12, 30, np.where(Y < 0.35, 20, renk)).astype(np.int32)
    d, m = U(d, m, box(x, Y-2.0, Z-1.5, 1.1, 0.75, 1.5)-0.04, np.where((np.abs(Y-2.25) < 0.24) & (np.abs(sar(x+Z, 0.7)) < 0.24), 8, 30).astype(np.int32)); d, m = U(d, m, box(x, Y-3.15, Z-1.2, 0.8, 0.45, 0.9)-0.03, np.where(np.abs(Y-3.2) < 0.2, 8, 30).astype(np.int32))
    d, m = U(d, m, np.maximum(np.hypot(x, Z-2.6)-0.42, np.abs(Y-3.4)-1.0), np.where(Y > 3.95, 25, 20).astype(np.int32)); d, m = U(d, m, capsule(x, Y, Z, (0, 1.2, -1.7), (0, 7.0, -1.7), 0.10), full(x, 28)); return U(d, m, capsule(x, Y, np.abs(x)*0+Z, (0, 5.4, -1.7), (0, 3.4, 0.4), 0.06), full(x, 28))
def birlestir(*L):
    d, m = L[0]
    for d2, m2 in L[1:]: d, m = U(d, m, d2, m2)
    return d, m
def uc(X, th, a, b): c, s = math.cos(th), math.sin(th); return np.array([(PX-(c*a-s*b))*X, PY+s*a+c*b, 0.0])   # yerelden dünyaya (X=+1 sağ, -1 sol)

# ---------- açılış: gemi gelir, yol ikiye ayrılır
class S1(Scene):
    dur = 9.0
    def th(self, t): return 1.02*ease((t-0.10*self.dur)/(0.80*self.dur))
    def sdf(self, x, y, z, t): d, m = birlestir(kanat(x, y, z, self.th(t), False), ayak(x, y, z, False), yol_sabit(x, y, z), su(x, y, z, t), kiyi(x, y, z), gemi(x, y, z, 10.5-4.5*t/self.dur, t)); return bekleyen(x, y, z, d, m)
    def cam(self, t): u = ease(t/self.dur); a = 1.36+0.10*u; R = 31.0-1.5*u; return camera((R*math.cos(a), 11.0-1.0*u, R*math.sin(a)), (0, 2.6, 0), 1.62)
    def hud(self, t): return _t("yol: AÇILIYOR   açı: {n}°").format(n=int(math.degrees(self.th(t))))
    def labels(self, t):
        k = t/self.dur
        if 0.10 < k < 0.52: return [(uc(-1, self.th(t), 5.6, 0.4), _t("YOL İKİYE AYRILIR"))]
        if k > 0.56: return [(uc(1, self.th(t), 4.2, 0.4), _t("KİM KALDIRIYOR?"))]
        return []

# ---------- kesit: görünmeyen arka uç
class S2(Scene):
    dur = 7.0
    def th(self, t): return 0.30*ease((t-0.45*self.dur)/(0.5*self.dur))
    def sdf(self, x, y, z, t): x = np.maximum(x, 0.02); return birlestir(kanat(x, y, z, self.th(t), False), ayak(x, y, z, True), yol_sabit(x, y, z))
    def cam(self, t): u = ease(t/self.dur); a = 1.40+0.14*u; R = 15.5-1.0*u; return camera((6.2+R*math.cos(a), 4.6, R*math.sin(a)), (6.2, 1.5, 0), 1.62)
    def hud(self, t): return _t("kesit: KÖPRÜ AYAĞININ İÇİ")
    def labels(self, t):
        k = t/self.dur; L = []
        if k < 0.50: L.append((uc(1, self.th(t), -1.0, -0.2), _t("GİZLİ ARKA UÇ")))
        else: L.append((uc(1, self.th(t), -2.35, -0.6)+[0, 0, 1.5], _t("DEV AĞIRLIK")))
        return L
    def extra(self, t, ch, col, dist): duvar(ch, col, dist)

# ---------- tahterevalli dengesi
class S3(Scene):
    dur = 12.0; YU, YA = 5.4, -1.6; maxd = 50
    def eg(self, t, i): t0 = (0.10, 0.34)[i]*self.dur; q = max(0, t-t0); return (0.0 if t < t0 else 0.0)+0.26*(1-ease(q/1.6)) + 0.10*math.exp(-q*0.55)*math.sin(q*2.2)*(q > 0)
    def terazi(self, x, y, z, e, i):
        X = x+2.0; a, b = rot(X, y, e); d, m = box(a-2.05, b, z, 4.75, 0.15, 0.85), np.where((b > 0.10) & (np.abs(z) < 0.12) & (np.abs(sar(a, 1.2)) < 0.36), 21, 25 if i else 28).astype(np.int32)
        d, m = U(d, m, np.maximum(np.maximum(np.abs(X)*0.88+(y+0.15)*0.47, -y-2.0), np.abs(z)-0.9), np.where(np.abs(sar(y, 0.5)) < 0.06, 24, 22).astype(np.int32)); d, m = U(d, m, cyl_z(X, y, z, 0.20, 1.05), full(x, 21))
        if i:
            d, m = U(d, m, box(a+2.0, b-0.02, z, 0.80, 0.85, 1.05)-0.04, np.where((np.abs(sar(b, 0.55)) < 0.05) | (np.abs(sar(a, 0.7)) < 0.05), 24, 20).astype(np.int32)); h = np.clip(0.75-0.13*a, 0.12, 1); d, m = U(d, m, np.maximum(np.maximum(np.maximum(b, -b-h), np.abs(np.abs(z)-0.7)-0.08), np.maximum(-a+0.5, a-6.6))*0.8, np.where(np.abs(sar(a+b*0.9, 0.8)) < 0.15, 24, 22).astype(np.int32))
        else:
            s = 1.0; d2, m2 = kisi(a+1.9, b-0.12, z, 20, 0.1); d, m = U(d, m, d2, m2); s = 0.62; d2, m2 = kisi(-(a-6.0)/s, (b-0.12)/s, z/s, 23, 0.1); d, m = U(d, m, d2*s, m2)
        return U(d, m, box(x-0.2, y+2.2, z, 6.0, 0.18, 1.6), full(x, 27 if i == 0 else 26))
    def sdf(self, x, y, z, t):
        s = y > 2.0; e = np.where(s, 1, 0); d1, m1 = self.terazi(x, y-self.YU, z, self.eg(t, 0)*-1, 0); d2, m2 = self.terazi(x, y-self.YA, z, self.eg(t, 1)*-1, 1); return U(d1, m1, d2, m2)
    def cam(self, t): u = ease(t/self.dur); a = 1.40+0.20*u; return camera((0.2+22*math.cos(a), 3.4, 22*math.sin(a)), (0.2, 0.2, 0), 1.62)
    def hud(self, t): return _t("uzun ve hafif  =  kısa ve ağır")
    def labels(self, t):
        k = t/self.dur; L = []
        if k < 0.36: L.append((np.array([4.0, self.YU+1.6, 0.5]), _t("TAHTEREVALLİ")))
        else:
            e = -self.eg(t, 1); L.append((np.array([-4.0, self.YA+1.0, 1.0]), _t("KISA AMA AĞIR"))); L.append((np.array([2.6, self.YA+0.2, 0.8]), _t("UZUN YOL")))
        return L
    def extra(self, t, ch, col, dist): duvar(ch, col, dist)

# ---------- dişli ve motor
class S4(Scene):
    dur = 10.0
    def th(self, t): return 0.06+0.62*ease((t-0.05*self.dur)/(0.90*self.dur))
    def sdf(self, x, y, z, t):
        x = np.maximum(x, 0.02); h = self.th(t); d, m = birlestir(kanat(x, y, z, h, True), pinyon(x, y, z, h), ayak(x, y, z, True), yol_sabit(x, y, z)); d, m = U(d, m, box(x-7.75, y-0.05, z-1.3, 0.75, 0.52, 0.65)-0.05, np.where(np.abs(sar(x, 0.24)) < 0.05, 24, 22).astype(np.int32)); d, m = U(d, m, capsule(x, y, z, (6.2, PY-2.04, 2.2), (7.5, 0.25, 2.2), 0.13), full(x, 25)); return U(d, m, cyl_z(x-7.5, y-0.25, z-2.05, 0.30, 0.18), full(x, 5))
    def cam(self, t): u = ease(t/self.dur); a = 1.40+0.16*u; R = 15.0; return camera((6.0+R*math.cos(a), 4.0, R*math.sin(a)), (6.0, 1.7, 0), 1.62)
    def particles(self, t):
        n = 60; rg = np.random.default_rng(4); y = 4.6+4.5*rg.uniform(0, 1, n); s = (rg.uniform(0, 1, n)+t*0.32) % 1.0; P = np.stack([-0.5+6.5*s, y, np.full(n, 1.9)], 1); return [(P, np.full(n, ord('>')), np.array([0.10, 0.45, 0.85]))]
    def hud(self, t): return _t("motorun işi: SÜRTÜNME + RÜZGÂR")
    def labels(self, t):
        k = t/self.dur; L = []
        if k < 0.42: L.append((np.array([7.9, 0.2, 2.0]), _t("MOTOR")))
        elif k < 0.72: L.append((np.array([PX, PY-2.04, 1.9]), _t("DİŞLİYİ ÇEVİRİR")))
        else: L.append((np.array([3.0, 6.9, 1.9]), _t("RÜZGÂRI YENER")))
        return L
    def extra(self, t, ch, col, dist): duvar(ch, col, dist)

# ---------- tam açılış: ağırlık çukura iner, gemi geçer, yol kapanır
class S5(Scene):
    dur = 11.0
    def th(self, t): k = t/self.dur; return 1.28*(ease((k-0.02)/0.32)-ease((k-0.66)/0.30))
    def sz(self, t): k = t/self.dur; return 11.0-38.0*min(1, max(0, (k-0.14)/0.62))**1.25
    def sdf(self, x, y, z, t):
        h = self.th(t); d, m = birlestir(kanat(x, y, z, h, True), pinyon(x, y, z, h), ayak(x, y, z, True), yol_sabit(x, y, z), kiyi(x, y, z)); d2, m2 = su(x, y, z, t); d, m = U(d, m, np.maximum(d2, -box(np.abs(x)-7.1, y, z+0.6, 2.9, 3.0, 2.2)), m2)
        d2, m2 = gemi(x, y, z, self.sz(t), t); d, m = U(d, m, d2, m2); return bekleyen(x, y, z, d, m)
    def cam(self, t): u = ease(t/self.dur); a = 1.52+0.10*u; R = 31.0; return camera((R*math.cos(a), 7.6, R*math.sin(a)), (0, 3.0, 0), 1.62)
    def hud(self, t): k = t/self.dur; return _t("açı: {n}°   ağırlık: AŞAĞIDA").format(n=int(math.degrees(self.th(t)))) if 0.2 < k < 0.72 else _t("açı: {n}°").format(n=int(math.degrees(self.th(t))))
    def labels(self, t):
        k = t/self.dur
        if k < 0.36: return [(uc(1, self.th(t), -2.35, -0.6)+[0, 0, 1.5], _t("ÇUKURA İNER"))]
        if k < 0.60: return [(np.array([0, 5.0, self.sz(t)]), _t("GEMİ GEÇER"))]
        if k > 0.70: return [(uc(-1, self.th(t), 5.2, 0.4), _t("YOL KAPANIR"))]
        return []

# ---------- Londra'daki ünlü köprü + kapanış
def kule(x, y, z):
    X, Z = np.abs(x)-7.3, z; pen = (np.abs(sar(y-0.6, 1.7)) < 0.42) & ((np.abs(sar(X, 0.9)) < 0.17) | (np.abs(sar(Z, 0.9)) < 0.17)); d = np.maximum(box(X, y-6.6, Z, 1.35, 5.4, 1.75), -box(X, y-PY-1.35, Z, 9, 1.05, 1.0)); m = np.where(pen, 24, np.where(np.abs(sar(y, 1.7)) < 0.09, 12, 30)).astype(np.int32)
    q = np.maximum(np.maximum(np.abs(X)*1.15, np.abs(Z)*0.95)+(y-14.6)*0.55, 12.0-y)*0.75; d, m = U(d, m, q, np.where(np.abs(sar(y, 0.5)) < 0.09, 12, 24).astype(np.int32)); XX, ZZ = np.abs(X)-1.3, np.abs(Z)-1.65
    d, m = U(d, m, np.maximum(np.hypot(XX, ZZ)-0.32, np.abs(y-7.0)-5.9), full(x, 30)); return U(d, m, np.maximum(np.hypot(XX, ZZ)*0.9+(y-14.6)*0.22, 12.9-y)*0.8, full(x, 24))
class S6(Scene):
    dur = 14.0
    def th(self, t): return 1.22*ease((t-0.34*self.dur)/(0.36*self.dur))
    def sdf(self, x, y, z, t):
        d, m = birlestir(kanat(x, y, z, self.th(t), False), ayak(x, y, z, False), yol_sabit(x, y, z), su(x, y, z, t), kiyi(x, y, z), kule(x, y, z)); X = np.abs(x)
        d, m = U(d, m, box(x, y-10.6, np.abs(z)-0.9, 6.2, 0.42, 0.22), np.where((np.abs(sar(x+y, 0.8)) < 0.10) | (np.abs(np.abs(y-10.6)-0.36) < 0.08), 24, 22).astype(np.int32))
        s = np.clip((X-8.4)/9.5, 0, 1); yy = 10.6-6.2*np.sqrt(s)*(2-s)*0.98+0.0; d, m = U(d, m, np.maximum(np.hypot((y-yy)*0.62, np.abs(z)-1.6)-0.13, np.maximum(8.5-X, X-18))*0.7, full(x, 22)); return U(d, m, np.maximum(np.maximum(np.hypot(sar(X, 1.2), np.abs(z)-1.6)-0.045, y-yy), np.maximum(PY-y, np.maximum(9.0-X, X-18))), full(x, 22))
    def cam(self, t): u = ease(t/self.dur); a = 1.16+0.20*u; R = 38.0; return camera((R*math.cos(a), 11.0, R*math.sin(a)), (0, 6.2, 0), 1.62)
    def hud(self, t): return _t("Londra   kanat: 2   her biri: 1000+ TON")
    def labels(self, t):
        if t > self.dur-3.6: return []
        k = t/self.dur; return [(uc(1, self.th(t), 3.0, 0.1)+[0, 0, 1.7], _t("BİN TONDAN AĞIR"))] if k < 0.42 else [(uc(-1, self.th(t), 4.6, 0.3), _t("DAKİKALAR İÇİNDE"))]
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
