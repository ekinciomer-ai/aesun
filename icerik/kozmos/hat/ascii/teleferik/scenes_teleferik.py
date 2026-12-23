import sys as _sy, os as _oo; _sy.path.insert(0, _oo.path.join(_oo.path.dirname(_oo.path.abspath(__file__)), '..', 'ortak'))
from dil import t as _t, yukle; t = _t; yukle(_oo.path.join(_oo.path.dirname(_oo.path.abspath(__file__)), 'ceviri_en.json'))
# Kozmos Lab ASCII (açık tema): "Teleferik: halat hiç durmaz, kabin nasıl durur?" — 1 birim = 1 m (kıskaç yakın çekimi ayrı ölçek)
import numpy as np, math
from engine import *

def full(x, m): return np.full(x.shape, m, np.int32)
def ease(u): u = min(1.0, max(0.0, u)); return u*u*(3-2*u)
VH, VY = 5.5, 1.1                      # halat ve istasyon hızı, m/sn (20 ve 4 km/sa)
FR = 16.0; IV = (VH*VH-VY*VY)/(2*FR)   # yavaşlama yolu ve ivmesi
TF = (VH-VY)/IV
KMH = lambda v: f"{v*3.6:.0f}"

def cyl_x(x, y, z, r, h): return cyl_y(y, x, z, r, h)
def cyl_z(x, y, z, r, h): return cyl_y(x, z, y, r, h)

def tasiyici(x, y, z, kapi=0.0, renk=20):
    """kabin + askı kolu + küçük kıskaç; halat y=0, z=0"""
    q = box(x, y+3.55, z, 0.92, 0.95, 0.78) - 0.16
    cam = (np.abs(y+3.25) < 0.52) & ((np.abs(x) < 0.86) | (np.abs(z) < 0.72)) & (np.abs(np.abs(x)-0.0) > 0.05)
    d, m = q, np.where(cam, 22, renk).astype(np.int32)
    if kapi > 0.01:                                       # +z yüzünde açılan kapı
        bos = box(x, y+3.6, z-0.8, 0.55*kapi, 0.86, 0.5); d = np.maximum(d, -bos)
        for s in (-1, 1): d, m = U(d, m, box(x-s*(0.28+0.52*kapi), y+3.6, z-1.02, 0.27, 0.88, 0.04), full(x, 12))
    d, m = U(d, m, capsule(x, y, z, (0, -2.5, 0), (0, -1.7, 0.5), 0.08), full(x, 24))
    d, m = U(d, m, capsule(x, y, z, (0, -1.7, 0.5), (0, 0.15, 0.42), 0.08), full(x, 24))
    d, m = U(d, m, box(x, y-0.18, z-0.18, 0.42, 0.2, 0.26), full(x, 21))
    return U(d, m, box(x, y-0.46, z-0.1, 0.75, 0.05, 0.2), full(x, 13))

def halat_mat(x, y, z, kay, r=0.5, sik=3.2):
    a = np.arctan2(z, y); return np.where(np.sin(a*3 + (x-kay)*sik) > 0.1, 24, 5).astype(np.int32)

def gok(t):
    k = (ROW / ROWS)[:, None]
    top = np.array([0.82, 0.90, 0.98]); bot = np.array([0.99, 0.97, 0.92])
    return top[None] * (1 - k) + bot[None] * k

def daglar(ch, col, dist, kay=0.0, taban=0.62, yuk=0.16):
    """boş hücrelere uzak karlı dağ silueti"""
    for j, (f, tb, yk, c) in enumerate(((0.021, taban-0.07, yuk, (0.62, 0.70, 0.84)), (0.034, taban, yuk*0.75, (0.45, 0.55, 0.74)))):
        X = COL + kay*(j+1)*6 + j*40
        s = 1 - np.abs(((X*f) % 2) - 1); s2 = 1 - np.abs(((X*f*2.7+0.6) % 2) - 1)
        tepe = (tb - yk*(0.75*s + 0.25*s2))*ROWS
        b = (ch == 32) & (ROW > tepe) & ~np.isfinite(dist)
        kar = b & (ROW < tepe + 5 + 3*np.sin(X*0.9)) & (s > 0.55)
        h = hash1(ROW.astype(float), np.floor(X))
        ch[b] = np.where(h[b] < 0.5, ord('^'), np.where(h[b] < 0.75, ord('/'), ord('\\'))); col[b] = np.array(c)
        ch[kar] = ord('*'); col[kar] = np.array([0.70, 0.80, 0.93])

class Scene:
    maxd = 90.0; steps = 170; k = 0.8; fog = 0.0; amb = 0.35
    light = np.array([0.45, 0.8, 0.6]); light_theme = True
    def hud(self, t): return _t("halat: {h} km/sa").format(h=KMH(VH))
    def background(self, t): return gok(t)
    def post(self, ch, col, ctx): pass
    def particles(self, t): return []
    def labels(self, t): return []
    def extra(self, t, ch, col, dist): daglar(ch, col, dist)

def egim(x, x0=8.0): u = np.maximum(x-x0, 0.0); return 0.30*(np.sqrt(u*u+9.0)-3.0)

class S1(Scene):  # açılış: iki yönde akan kabinler, direkler, alt istasyon
    dur = 9.0; maxd = 130.0; k = 0.75
    def sdf(self, x, y, z, t):
        yy = y - egim(x); zem = (y - egim(x)*0.93 + 9.5 + 0.35*np.sin(x*0.35)*np.cos(z*0.3))*0.92
        d, m = zem, full(x, 4)
        s = np.where(z > 0, 1.0, -1.0); Z = (np.abs(z)-2.4)
        rope = np.maximum(np.sqrt(yy*yy + Z*Z)*0.95 - 0.07, -3.0-x); d, m = U(d, m, rope, full(x, 24))
        L = 17.0; X = (x - s*VH*t + 200*L + 4.0) % L - L/2
        c = np.floor((x - s*VH*t + 200*L + 4.0)/L).astype(int)
        dc, mc = tasiyici(X, yy, Z*s, 0.0, 20); renk = np.array([20, 21, 23])[c % 3]; mc = np.where(mc == 20, renk, mc)
        dc = np.maximum(dc*0.9, -2.0-x); d, m = U(d, m, np.where(dc > 1e8, 99, dc), mc)
        for px in (17.0, 41.0, 65.0):                      # direkler
            h = float(egim(np.array(px)))
            d, m = U(d, m, capsule(x, y, z, (px, h-10.5, 0), (px, h+0.9, 0), 0.34), full(x, 13))
            d, m = U(d, m, box(x-px, y-h-0.75, z, 0.22, 0.2, 2.7), full(x, 13))
            for q in (-0.7, 0.0, 0.7): d, m = U(d, m, cyl_z(x-px-q, y-h+0.27-q*0.27, np.abs(z)-2.4, 0.25, 0.1), full(x, 25))
        d, m = U(d, m, box(x+7, y-1.6, z, 6.2, 0.5, 4.6)-0.2, full(x, 20))       # alt istasyon
        d, m = U(d, m, box(x+7, y+5.0, z, 6.0, 0.35, 4.4), full(x, 26))
        for a in (-12.0, -2.4): d, m = U(d, m, box(x-a, y+4.0, np.abs(z)-0.0, 0.4, 5.6, 0.7), full(x, 12))
        return d, m
    def cam(self, t):
        u = ease(t/self.dur)
        return camera((35-7*u, 5.5-1.5*u, 27-3*u), (14-2.0*u, -2.6, 0), 1.75)
    def labels(self, t):
        return [(np.array([17.0-6, float(egim(np.array(11.0))), 2.4]), _t("HALAT"))] if 0.12 < t/self.dur < 0.75 else []
    def extra(self, t, ch, col, dist): daglar(ch, col, dist, t*0.15, 0.50, 0.24)

# ---------- kıskaç yakın çekimi (1 birim ≈ 5 cm): halat x boyunca, kesit z-y düzleminde
PV = (0.35, 1.45)                      # pim (z, y)
def rot2(z, y, a):
    c, s = math.cos(a), math.sin(a); Z, Y = z-PV[0], y-PV[1]
    return c*Z + s*Y + PV[0], -s*Z + c*Y + PV[1]
def kapsul2(z, y, a, b, r):
    pz, py, bz, by = z-a[0], y-a[1], b[0]-a[0], b[1]-a[1]
    h = np.clip((pz*bz+py*by)/(bz*bz+by*by), 0, 1); return np.sqrt((pz-bz*h)**2+(py-by*h)**2)-r
def cene(z, y, yon):
    """halatı saran yay biçimli çene; yon=-1 sol, +1 sağ"""
    r = np.sqrt(z*z+y*y); a = np.arctan2(z*yon, y)         # 0: üst, pi: alt
    ark = np.maximum(np.abs(r-0.78)-0.2, np.maximum(0.25-a, a-2.35)*0.7)
    return np.minimum(ark, kapsul2(z, y, (yon*0.42, 0.72), PV, 0.24))
KOLU = (3.3, 2.0); TEK = 0.42            # kol ucu ve teker yarıçapı
def kiskac(x, y, z, a, kay):
    """a: kol açısı (rad, + = bastırılmış, çene açık); kay: halatın kıskaca göre kayması"""
    ax = np.abs(x); d = np.sqrt(z*z + (y+0.0)**2) - 0.5; m = halat_mat(x, y, z, kay)
    ez = lambda q, w: np.maximum(q, ax-w)*0.9
    d, m = U(d, m, ez(cene(z, y, 1), 0.75), full(x, 13))
    zz, yy = rot2(z, y, -a)                                 # hareketli çene + kol
    d, m = U(d, m, ez(cene(zz, yy, -1), 0.75), full(x, 20))
    d, m = U(d, m, ez(kapsul2(zz, yy, PV, KOLU, 0.2), 0.34), full(x, 20))
    d, m = U(d, m, cyl_x(x, yy-KOLU[1], zz-KOLU[0], 0.13, 0.62), full(x, 13))
    d, m = U(d, m, cyl_z(x, yy-KOLU[1], zz-KOLU[0]-0.42, TEK, 0.2), full(x, 25))      # kol ucundaki teker
    d, m = U(d, m, cyl_x(x, y-PV[1], z-PV[0], 0.2, 0.92), full(x, 29))
    # sabit raf + sarmal yay (kolu yukarı iter)
    d, m = U(d, m, ez(kapsul2(z, y, (0.75, 0.35), (2.35, -0.25), 0.17), 0.6), full(x, 13))
    zs = 1.95; u0 = -0.02; u1 = PV[1]+(KOLU[1]-PV[1])*(zs-PV[0])/(KOLU[0]-PV[0]) - math.tan(a)*(zs-PV[0]) - 0.2
    X, Zs = x, z-zs; rr = np.sqrt(X*X+Zs*Zs); n = 5; adim = (u1-u0)/n
    f = (y-u0)/adim - np.arctan2(X, Zs)/(2*math.pi); f = (f-np.round(f))*adim
    yay = np.maximum(np.sqrt((rr-0.42)**2 + f*f)-0.11, np.maximum(u0-0.1-y, y-u1-0.1))*0.6
    d, m = U(d, m, yay, full(x, 21))
    # askı kolu + kabin çatısı
    d, m = U(d, m, capsule(x, y, z, (0, 0.0, 0.95), (0, -2.6, 1.35), 0.24), full(x, 24))
    d, m = U(d, m, capsule(x, y, z, (0, -2.6, 1.35), (0, -6.4, 0.3), 0.24), full(x, 24))
    return U(d, m, box(x, y+7.6, z-0.2, 2.6, 1.0, 2.2)-0.25, full(x, 23))

class S2(Scene):  # kıskaç: yay çeneleri sıkar
    dur = 11.0; maxd = 40.0; k = 0.75
    def sdf(self, x, y, z, t): return kiskac(x, y, z, -0.01, 0.0)
    def cam(self, t):
        u = ease(t/self.dur); a = -0.50 - 0.30*u; R = 11.0-1.4*ease(t/3.0)
        return camera((R*math.cos(a), 2.2, 0.9+R*math.sin(a)), (0, -0.55, 0.9), 1.6)
    def labels(self, t):
        k = t/self.dur; L = []
        if k < 0.42: L.append((np.array([2.6, 0.42, -0.25]), _t("HALAT")))
        if k > 0.18: L.append((np.array([0.7, 0.2, -0.95]), _t("ÇENE")))
        if k > 0.44: L.append((np.array([0.45, 0.7, 1.95]), _t("YAY")))
        return L
    def particles(self, t):                                 # akan rüzgâr çizgileri: kabin yol alıyor
        r = np.random.default_rng(3); n = 60; P = np.stack([(r.uniform(-14, 14, n) - 9*t) % 28 - 14, r.uniform(-4, 5, n), r.uniform(-9, -3, n)], 1)
        Q = np.concatenate([P + [q*0.35, 0, 0] for q in range(4)]); return [(Q, np.full(len(Q), ord('-')), np.array([0.45, 0.60, 0.85]))]
    def extra(self, t, ch, col, dist): daglar(ch, col, dist, t*1.2, 0.72, 0.16)

class S3(Scene):  # istasyon girişi: makara kola basar, çene açılır, halat akar gider
    dur = 11.0; maxd = 40.0; k = 0.72
    ACI = 0.36
    def _a(self, t): return self.ACI*ease((t/self.dur-0.20)/0.20)
    def _kay(self, t):                                      # halatın kıskaca göre kayması
        u = max(0.0, t-self.dur*0.40); return 1.1*u*min(1.0, u/2.0) if u < 2 else 1.1*(u-1.0)*1.0+1.1*1.0
    def sdf(self, x, y, z, t):
        a = self._a(t); d, m = kiskac(x, y, z, a, self._kay(t)*2.2)
        # tavandaki baskı makarası (mavi): kol tekerinin üstünde, aşağı iner
        yk = PV[1] + (KOLU[1]-PV[1])*math.cos(a) - (KOLU[0]-PV[0])*math.sin(a)
        zk = PV[0] + (KOLU[0]-PV[0])*math.cos(a) + (KOLU[1]-PV[1])*math.sin(a) + 0.42
        ym = yk + TEK + 0.75 + 1.7*(1-ease((t/self.dur-0.04)/0.17))
        d, m = U(d, m, cyl_z(x, y-ym, z-zk, 0.75, 0.26), np.where((np.sin(np.arctan2(y-ym, x)*3 - t*5) > 0.6) & (np.abs(x) + np.abs(y-ym) > 0.3), 5, 22).astype(np.int32))
        d, m = U(d, m, cyl_z(x, y-ym, z-zk, 0.16, 0.5), full(x, 29))
        return U(d, m, box(x, y-ym-1.4, z-zk-0.42, 0.2, 1.5, 0.08), full(x, 13))
    def hud(self, t):
        return _t("çene: {d}").format(d=_t("AÇIK") if self._a(t) > 0.2 else _t("KAPALI"))
    def cam(self, t):
        a = -0.66 + 0.10*ease(t/self.dur)
        return camera((9.8*math.cos(a), 2.0, 1.0+9.8*math.sin(a)), (0, -0.25, 1.15), 1.5)
    def labels(self, t):
        k = t/self.dur; L = []
        if k < 0.42: L.append((np.array([0.5, PV[1]+2.2-2.2*ease((k-0.04)/0.36), 3.6]), _t("MAKARA")))
        if k > 0.36: L.append((np.array([0.7, -0.1, -1.4]), _t("ÇENE AÇILDI")))
        if k > 0.55: L.append((np.array([2.8, 0.42, -0.25]), _t("HALAT AKIYOR")))
        return L
    def particles(self, t):
        if t < self.dur*0.42: return []
        P = []; s = (t*7) % 1.6
        for i in range(-4, 6):
            for q in range(3): P.append((i*1.6+s-q*0.22, -0.72, -0.1))
        return [(np.array(P), np.full(len(P), ord('>')), np.array([0.90, 0.35, 0.15]))]
    def extra(self, t, ch, col, dist): pass

# ---------- istasyon
def hiz(xx):
    """istasyon boyunca yerel teker hızı: girişte VH, FR metre sonra VY, çıkışta yeniden VH"""
    if xx < 0: return VH
    if xx < FR: return math.sqrt(max(VY*VY, VH*VH-2*IV*xx))
    if xx < FR+BEK: return VY
    return min(VH, math.sqrt(VY*VY+2*IV*(xx-FR-BEK)))
BEK = 12.0; SON = 2*FR+BEK               # düşük hız bölgesi, istasyonun çıkış ucu
def halat_z(x): u = np.clip(np.minimum(x+1.0, SON+1.0-x)/3.0, 0, 1); return -0.95*u*u*(3-2*u)
class Ist(Scene):
    maxd = 70.0; k = 0.78; steps = 170; egm = False
    def kx(self, t): return 0.0
    def kapi(self, t): return 0.0
    def yol(self, x): return egim(x, SON+7.0)
    def yolcu(self, t): return []
    def sdf(self, x, y, z, t):
        d, m = y+4.95, np.where(x < SON+3, 26, 4).astype(np.int32); yy = y
        if self.egm:
            yy = y - self.yol(x); d = np.where(x < SON+3, y+4.95, np.maximum(y+4.95+np.clip(x-SON-3, 0, 5)*1.1, yy+9.8))*0.8
        rz = halat_z(x); rd = np.sqrt((yy-0.0)**2 + (z-rz)**2)*0.9-0.09
        d, m = U(d, m, rd, halat_mat(x, yy, z-rz, VH*t, 0.09, 5.0))
        # lastik tekerler: merkez 1,1 m aralık; hızları konuma bağlı
        ic = (x > -1.5) & (x < SON+1.5); p = 1.12; i = np.clip(np.round(x/p), 0, round(SON/p)); X = x-i*p
        c0 = i*p; v = np.where(c0 < FR, np.sqrt(np.maximum(VY*VY, VH*VH-2*IV*c0)), np.where(c0 < FR+BEK, VY, np.sqrt(np.minimum(VH*VH, VY*VY+2*IV*np.maximum(c0-FR-BEK, 0)))))
        tk = cyl_z(X, y-1.0, z-0.1, 0.46, 0.13); an = np.arctan2(X, y-1.0) - v*t/0.46
        mt = np.where((np.cos(an*3) > 0.45) & (X*X+(y-1.0)**2 > 0.012) & (X*X+(y-1.0)**2 < 0.115), 21, 25)
        d, m = U(d, m, np.where(ic, tk, np.maximum(tk, 0.3)), mt.astype(np.int32))
        d, m = U(d, m, box(x-SON/2, y-1.55, z+0.35, SON/2+1.2, 0.14, 0.12), full(x, 13))
        d, m = U(d, m, box(x-SON/2, y-2.6, z+1.2, SON/2+2.0, 0.22, 2.6), full(x, 20))     # çatı
        q = 9.0; j = np.clip(np.round((x-4)/q), 0, 4)
        d, m = U(d, m, box(x-4-j*q, y+1.2, z+3.2, 0.25, 3.8, 0.25), full(x, 12))
        dk, mk = tasiyici(x-self.kx(t), y-(float(self.yol(np.array(self.kx(t)))) if self.egm else 0.0), z, self.kapi(t), 23)
        d, m = U(d, m, dk, mk)
        for (px, pz, r) in self.yolcu(t):
            d, m = U(d, m, capsule(x, y, z, (px, -4.6, pz), (px, -3.75, pz), 0.24), full(x, r))
            d, m = U(d, m, np.sqrt((x-px)**2+(y+3.2)**2+(z-pz)**2)-0.2, full(x, 28))
        return d, m
    def extra(self, t, ch, col, dist): daglar(ch, col, dist, 0.0, 0.70, 0.18)

class S4(Ist):  # lastik tekerler yavaşlatır, kapı açılır, yolcular biner
    dur = 14.0
    def _t0(self): return self.dur*0.52 - TF                # yavaşlama biter: metindeki "yürüme hızı"
    def kx(self, t):
        u = t-self._t0()
        if u < 0: return VH*u
        if u < TF: return VH*u - 0.5*IV*u*u
        return FR + VY*(u-TF)
    def _v(self, t):
        u = t-self._t0(); return VH if u < 0 else max(VY, VH-IV*u)
    def kapi(self, t): return ease((t/self.dur-0.66)/0.09)
    def yolcu(self, t):
        L = []; kx = self.kx(t)
        for i, r in enumerate((21, 22)):
            b = 0.74+i*0.09; u = ease((t/self.dur-b)/0.11)
            hz = 4.4 - 3.75*u; xk = kx + (1.5-1.35*i)*(1-u) if t/self.dur > 0.60 else 40+i
            if u < 0.97: L.append((xk, hz, r))
        return L
    def hud(self, t): return _t("halat: {h} km/sa   kabin: {k} km/sa").format(h=KMH(VH), k=KMH(self._v(t)))
    def cam(self, t):
        kx = self.kx(t); u = ease((t/self.dur-0.45)/0.3)
        return camera((kx+4.2-1.7*u, -0.6-1.0*u, 11.8-1.2*u), (kx+0.4, -1.75-0.35*u, 0), 1.42)
    def labels(self, t):
        k = t/self.dur; kx = self.kx(t); L = []
        if 0.03 < k < 0.60: L.append((np.array([max(0.0, round(kx/1.12+1))*1.12, 1.0, 0.25]), _t("LASTİK TEKERLEK")))
        if k > 0.5: L.append((np.array([kx+0.9, -4.4, 1.0]), _t("{k} KM/SA").format(k=KMH(self._v(t)))))
        return L

class S5(Ist):  # çıkış: hızlanır, çene kapanır, yola çıkar + kapanış
    dur = 13.0; egm = True; maxd = 110.0
    def _t1(self): return self.dur*0.44                     # halat hızına ulaşma anı
    def kx(self, t):
        x1 = SON; u = t-self._t1()
        if u >= 0: return x1 + VH*u*0.85
        w = -u
        if w < TF: return x1 - VH*w + 0.5*IV*w*w
        return FR+BEK - VY*(w-TF)
    def _v(self, t):
        w = self._t1()-t; return VH if w < 0 else max(VY, VH-IV*w)
    def hud(self, t): return _t("halat: {h} km/sa   kabin: {k} km/sa").format(h=KMH(VH), k=KMH(self._v(t)))
    def cam(self, t):
        kx = self.kx(t); u = ease((t-self._t1()-0.6)/3.2); yk = float(self.yol(np.array(kx)))
        a = np.array([kx+4.4, -0.2, 11.5]); b = np.array([kx+7, yk+3.0, 22.0]); ta = np.array([kx+0.3, -1.6, 0.0]); tb = np.array([kx+0.8, yk-1.2, 0.0])
        return camera(a*(1-u)+b*u, ta*(1-u)+tb*u, 1.5)
    def labels(self, t):
        k = t/self.dur; kx = self.kx(t)
        if k < 0.36: return [(np.array([round(kx/1.12+1)*1.12, 1.0, 0.25]), _t("HER TEKERLEK DAHA HIZLI"))]
        if 0.45 < k < 0.66: return [(np.array([kx+0.3, 0.3+float(self.yol(np.array(kx))), 0.4]), _t("ÇENE KAPANDI"))]
        return []
    def extra(self, t, ch, col, dist):
        daglar(ch, col, dist, 0.0, 0.66, 0.18)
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
