import sys as _sy, os as _oo; _sy.path.insert(0, _oo.path.join(_oo.path.dirname(_oo.path.abspath(__file__)), '..', 'ortak'))
from dil import t as _t, yukle; t = _t; DIL = yukle(_oo.path.join(_oo.path.dirname(_oo.path.abspath(__file__)), 'ceviri_en.json'))
# Kozmos Lab ASCII (açık tema): "Bilgisayar karışık listeyi nasıl sıralar?" — sütunlar temsilî, sayaçlar 1000 sütunun gerçek hesabı
import numpy as np, math
from engine import *

def full(x, m): return np.full(x.shape, m, np.int32)
def ease(u): u = min(1.0, max(0.0, u)); return u*u*(3-2*u)
EN = _oo.environ.get('DIL') == 'en'
def say(n): return f"{int(n):,}" if EN else f"{int(n):,}".replace(',', '.')
KABARCIK, BIRLESTIR = 499500, 8977                 # n = 1000: n(n-1)/2 ve n*ceil(log2 n) - 2^ceil(log2 n) + 1

def boylar(n, tohum):
    h = np.arange(1, n+1)/n
    return np.random.default_rng(tohum).permutation(h)
RENK = (22, 24, 23, 20, 21)                        # kısadan uzuna renk: sıralanınca şerit oluşur
def renk(h): return RENK[min(4, int(h*4.999))]

def dizi(x, y, z, X, Y, Z, H, hw):
    """tek tek hareket edebilen sütunlar; H: 0..1 boy oranı listesi, Y: taban yüksekliği"""
    d, m = np.full(x.shape, 99.0), np.zeros(x.shape, np.int32)
    for xx, yy, zz, (h, boy) in zip(X, Y, Z, H):
        d, m = U(d, m, box(x-xx, y-yy-boy/2, z-zz, hw, boy/2, hw), full(x, renk(h)))
    return d, m

def kabarcik_adimlari(h):
    """gerçek kabarcık sıralama: her karşılaştırma için (dizi, j, değişti mi, yerleşen sayısı)"""
    a = list(h); n = len(a); L = []
    for i in range(n-1):
        for j in range(n-1-i):
            b = list(a); deg = a[j] > a[j+1]
            L.append((b, j, deg, i))
            if deg: a[j], a[j+1] = a[j+1], a[j]
    return L, a

def birlestirme(h):
    """her düzeyde sütunların yeri: yer[k][e] = e numaralı sütunun k. düzeydeki sırası"""
    n = len(h); sira = list(range(n)); yer = []
    def kaydet(): y = [0]*n; [y.__setitem__(e, p) for p, e in enumerate(sira)]; yer.append(y)
    kaydet(); g = 1
    while g < n:
        for b in range(0, n, 2*g): sira[b:b+2*g] = sorted(sira[b:b+2*g], key=lambda e: h[e])
        kaydet(); g *= 2
    return yer

def sky(t):
    k = (ROW / ROWS)[:, None]
    top = np.array([0.86, 0.90, 0.97]); bot = np.array([0.99, 0.95, 0.88])
    return top[None] * (1 - k) + bot[None] * k

class Scene:
    maxd = 70.0; steps = 130; k = 0.9; fog = 0.0; amb = 0.35
    light = np.array([0.45, 0.8, 0.6]); light_theme = True
    BOY = 4.6                                      # en uzun sütun (birim)
    def hud(self, t): return _t("karşılaştırma: aynı anda yalnız 2 sütun")
    def zemin(self, x, y, z, w, dz=1.0, y0=0.0):
        return box(x, y-y0+0.16, z, w, 0.14, dz), full(x, 26)
    def background(self, t): return sky(t)
    def post(self, ch, col, ctx): pass
    def particles(self, t): return []
    def labels(self, t): return []
    def extra(self, t, ch, col, dist): pass
    def cerceve(self, x, y, z, xo, w, dz, y0=0.0, m=20):
        """karşılaştırılan çiftin altındaki kırmızı kızak"""
        return box(x-xo, y-y0-0.02, z-dz, w, 0.10, 0.14), full(x, m)

class S1(Scene):  # açılış: karışık sütun tarlası, iki tanesi seçilir
    dur = 12.0; NX, NZ, P = 22, 12, 0.5
    HT = np.random.default_rng(3).random((22, 12))*0.92 + 0.08
    def cift(self, t):
        k = int(max(0, t-self.dur*0.62)/0.9); return [4, 13, 8, 16, 2, 11][k % 6] if t > self.dur*0.62 else None
    def sdf(self, x, y, z, t):
        P, NX, NZ = self.P, self.NX, self.NZ; hw = 0.19
        gx = x/P + (NX-1)/2; gz = -z/P
        bb = box(x, y-self.BOY/2, z+(NZ-1)*P/2, NX*P/2, self.BOY/2, NZ*P/2)
        d = np.full(x.shape, 0.55); m = full(x, 24); c = self.cift(t)
        ix, iz = np.round(gx), np.round(gz)
        sx = np.where(gx > ix, 1, -1); sz = np.where(gz > iz, 1, -1)
        for ax, az in ((0, 0), (1, 0), (0, 1), (1, 1)):
            i = np.clip(ix+ax*sx, 0, NX-1).astype(int); j = np.clip(iz+az*sz, 0, NZ-1).astype(int)
            h = self.HT[i, j]; b = h*self.BOY*0.62*(0.35+0.65*np.clip(t*1.6-0.05*(i+j)+0.6, 0, 1))
            ek = np.zeros(x.shape)
            if c is not None: ek = np.where((j == 0) & ((i == c) | (i == c+1)), 0.45, 0.0)
            d2 = box(x-(i-(NX-1)/2)*P, y-ek-b/2, z+j*P, hw, b/2, hw)
            mm = np.array(RENK)[np.minimum(4, (h*4.999).astype(int))].astype(np.int32)
            d, m = U(d, m, d2, mm)
        d = np.where(bb > 0.6, bb, d)
        d2, m2 = self.zemin(x, y, z+(NZ-1)*P/2, NX*P/2+0.3, NZ*P/2+0.3); d, m = U(d, m, d2, m2)
        if c is not None: d2, m2 = self.cerceve(x, y, z, (c+0.5-(NX-1)/2)*P, 0.5, 0.5); d, m = U(d, m, d2, m2)
        return d, m
    def hud(self, t): return _t("1000 sütun · sıra: karışık") if t < self.dur*0.62 else _t("karşılaştırma: aynı anda yalnız 2 sütun")
    def cam(self, t):
        u = ease((t-self.dur*0.5)/2.2)
        a = 0.36 - 0.03*t*(1-u) - 0.30*u
        return camera(((16.5-2.5*u)*math.sin(a), 8.6-2.8*u, -2.5+(16.5-2.5*u)*math.cos(a)), (0, 0.1, -2.4+1.6*u), 1.42)
    def labels(self, t):
        c = self.cift(t)
        return [] if c is None else [(np.array([(c+0.5-(self.NX-1)/2)*self.P, 2.2, 0.2]), _t("BU İKİSİNE BAK"))]

class S2(Scene):  # yan yana iki sütun: bak, gerekirse değiştir, bir yana geç
    dur = 11.0; h = np.array([0.55, 0.95, 0.30, 0.75, 0.15, 0.85, 0.45]); P = 1.15
    ADIM, SON = kabarcik_adimlari(h)
    def durum(self, t):
        b = self.dur*0.16; s = (self.dur-b)/6.0; k = min(5, max(0, int((t-b)/s))); return k, min(1.0, max(0.0, (t-b-k*s)/s))
    def sdf(self, x, y, z, t):
        k, u = self.durum(t); a, j, deg, _ = self.ADIM[k]; n = len(a)
        X = [(i-(n-1)/2)*self.P for i in range(n)]; Z = [0.0]*n
        e = ease((u-0.38)/0.42)
        if deg:
            X[j] += self.P*e; X[j+1] -= self.P*e; Z[j] = 0.95*math.sin(math.pi*e); Z[j+1] = -0.95*math.sin(math.pi*e)
        kal = 0.28*ease(u/0.15)*(1-ease((u-0.84)/0.16)); Y = [kal if i in (j, j+1) else 0.0 for i in range(n)]
        d, m = dizi(x, y, z, X, Y, Z, [(v, v*self.BOY) for v in a], 0.40)
        d2, m2 = self.zemin(x, y, z, n*self.P/2+0.3, 1.5); d, m = U(d, m, d2, m2)
        xo = (j+0.5-(n-1)/2)*self.P - (self.P*(1-ease(u/0.15)) if k else 0)
        d2, m2 = self.cerceve(x, y, z, xo, 1.02, 1.62); return U(d, m, d2, m2)
    def cam(self, t): return camera((2.6-0.15*t, 6.6, 14.6), (0, 0.75, 0), 1.45)
    def labels(self, t):
        k, u = self.durum(t); a, j, deg, _ = self.ADIM[k]; n = len(a)
        if u < 0.12 or u > 0.92: return []
        return [(np.array([(j+0.5-(n-1)/2)*self.P, max(a[j], a[j+1])*self.BOY+0.5, 0]), _t("SOLDAKİ UZUN: DEĞİŞTİR") if deg else _t("SIRA DOĞRU: GEÇ"))]

class S3(Scene):  # kabarcık sıralama baştan sona, sayaç yarım milyona
    dur = 14.0; h = boylar(20, 5); P = 0.47
    ADIM, SON = kabarcik_adimlari(h)
    def ilerle(self, t): return min(1.0, max(0.0, (t-0.4)/(self.dur-1.6)))**1.35
    def durum(self, t):
        q = self.ilerle(t)*len(self.ADIM); k = int(q)
        return (self.SON, None, False, len(self.h)) if k >= len(self.ADIM) else self.ADIM[k]
    def sdf(self, x, y, z, t):
        a, j, deg, yer = self.durum(t); n = len(a)
        X = [(i-(n-1)/2)*self.P for i in range(n)]
        d, m = dizi(x, y, z, X, [0.0]*n, [0.0]*n, [(v, v*self.BOY) for v in a], 0.18)
        d2, m2 = self.zemin(x, y, z, n*self.P/2+0.3, 0.9); d, m = U(d, m, d2, m2)
        if yer: d2, m2 = self.cerceve(x, y, z, ((n-yer)+(yer-1)/2-(n-1)/2)*self.P, yer*self.P/2, 0.72, 0.0, 22); d, m = U(d, m, d2, m2)
        if j is not None: d2, m2 = self.cerceve(x, y, z, (j+0.5-(n-1)/2)*self.P, self.P, 1.05); d, m = U(d, m, d2, m2)
        return d, m
    def hud(self, t): return _t("1000 sütunda karşılaştırma: {n}").format(n=say(KABARCIK*self.ilerle(t)))
    def cam(self, t): return camera((-2.2+0.2*t, 6.4, 14.4), (0, 0.75, 0), 1.45)
    def labels(self, t):
        a, j, deg, yer = self.durum(t); n = len(a)
        return [(np.array([((n-yer)+(yer-1)/2-(n-1)/2)*self.P, 0.0, 0.85]), _t("YERLEŞENLER"))] if yer else []

class S4(Scene):  # böl: 16 -> 8+8 -> 4'lü -> 2'li -> tek
    dur = 13.0; h = boylar(16, 11); P = 0.44
    ORAN = (0.26, 0.40, 0.54, 0.66)
    def bosluk(self, t): return [g*ease((t/self.dur-o)/0.08) for g, o in zip((1.0, 0.62, 0.34, 0.20), self.ORAN)]
    def xler(self, t):
        G = self.bosluk(t); n = 16; X = [0.0]
        for i in range(1, n):
            g = G[0] if i % 8 == 0 else G[1] if i % 4 == 0 else G[2] if i % 2 == 0 else G[3]
            X.append(X[-1]+self.P+g)
        o = (X[0]+X[-1])/2; return [v-o for v in X]
    def sdf(self, x, y, z, t):
        X = self.xler(t); d, m = dizi(x, y, z, X, [0.0]*16, [0.0]*16, [(v, v*self.BOY) for v in self.h], 0.18)
        G = self.bosluk(t); k = sum(g > 0.02 for g in G); b = 16 >> k          # her parçanın kendi altlığı
        for i in range(0, 16, b):
            o = (X[i]+X[i+b-1])/2; w = (X[i+b-1]-X[i])/2+0.215
            d2, m2 = self.zemin(x-o, y, z, w, 0.55); d, m = U(d, m, d2, m2)
        return d, m
    def hud(self, t):
        k = sum(g > 0.02 for g in self.bosluk(t)); return _t("parça sayısı: {n}").format(n=2**k)
    def cam(self, t):
        u = ease((t/self.dur-0.2)/0.5); return camera((2.4-0.1*t, 6.0+1.6*u, 11.5+7.2*u), (0, 0.9-0.5*u, 0), 1.45)
    def labels(self, t):
        X = self.xler(t); k = t/self.dur
        if k > 0.80: return [(np.array([X[5], self.h[5]*self.BOY, 0.2]), _t("TEK SÜTUN: ZATEN SIRALI"))]
        return []

class S5(Scene):  # birleştir: iki sıralı grubun başına bak, kısa olanı al
    dur = 12.0; h = S4.h; P = 0.44
    YER = birlestirme(S4.h)
    ORAN = ((0.02, 0.20), (0.22, 0.44), (0.46, 0.68), (0.70, 0.93))
    def yerler(self, t):
        n = 16; k = t/self.dur
        def xk(duz):                                     # düzeydeki sıra -> x (gruplar arası boşluk)
            b = 1 << duz; ara = (0.36, 0.55, 0.8, 1.0, 0)[duz]; X = [p*self.P+(p//b)*ara for p in range(n)]
            o = (X[0]+X[-1])/2; return [v-o for v in X]
        X = [xk(0)[p] for p in self.YER[0]]; Z = [0.0]*n; Y = [0.0]*n; akt = None
        for dz, (a, b) in enumerate(self.ORAN):
            if k < a: break
            x0, x1 = xk(dz), xk(dz+1); B = 2 << dz; u = (k-a)/(b-a); akt = (dz, u)
            for e in range(n):
                p0, p1 = self.YER[dz][e], self.YER[dz+1][e]; r = (p1 % B)/B
                q = ease((u-r*0.72)/0.26); X[e] = x0[p0]*(1-q)+x1[p1]*q; Z[e] = 1.0*math.sin(math.pi*q); Y[e] = 0.35*math.sin(math.pi*q)
        return X, Y, Z, akt
    def sdf(self, x, y, z, t):
        X, Y, Z, akt = self.yerler(t)
        d, m = dizi(x, y, z, X, Y, Z, [(v, v*self.BOY) for v in self.h], 0.18)
        d2, m2 = self.zemin(x, y, z, (max(X)-min(X))/2+0.35, 0.9); return U(d, m, d2, m2)
    def hud(self, t):
        k = t/self.dur; g = 1
        for i, (a, b) in enumerate(self.ORAN):
            if k > b: g = 2 << i
        return _t("sıralı grup boyu: {n}").format(n=g)
    def cam(self, t):
        u = ease(t/self.dur/0.9); return camera((-2.2+0.2*t, 7.6-1.6*u, 18.7-6.2*u), (0, 0.4+0.5*u, 0), 1.45)
    def labels(self, t):
        X, Y, Z, akt = self.yerler(t)
        if t/self.dur > 0.94: return [(np.array([X[int(np.argmax(self.h))], self.BOY, 0]), _t("SIRALANDI"))]
        i = int(np.argmax(Y))
        return [(np.array([X[i], Y[i]+self.h[i]*self.BOY, Z[i]]), _t("KISA OLANI AL"))] if akt and akt[0] in (1, 2, 3) and Y[i] > 0.12 else []

class S6(Scene):  # iki yöntem alt alta, sayaçlar + kapanış
    dur = 14.0; BOY = 2.5; YU = 3.9; h = boylar(16, 11); P = 0.5
    ADIM, SON = kabarcik_adimlari(h); YER = birlestirme(h)
    def qk(self, t): return min(1.0, max(0.0, (t-0.5)/(self.dur-5.2)))**1.3           # kabarcık ilerlemesi
    def qb(self, t): return min(1.0, max(0.0, (t-0.5)/2.4))         # birleştirme çok önce biter
    def sdf(self, x, y, z, t):
        n = 16; XS = [(i-(n-1)/2)*self.P for i in range(n)]
        k = int(self.qk(t)*len(self.ADIM)); a, j = (self.SON, None) if k >= len(self.ADIM) else self.ADIM[k][:2]
        d, m = dizi(x, y-self.YU, z, XS, [0]*n, [0]*n, [(v, v*self.BOY) for v in a], 0.20)
        q = self.qb(t)*4; dz = min(3, int(q)); u = ease(q-dz)
        X = [XS[self.YER[dz][e]]*(1-u)+XS[self.YER[dz+1][e]]*u for e in range(n)]; Z = [0.7*math.sin(math.pi*u)*(X0 != X1) for X0, X1 in zip(self.YER[dz], self.YER[dz+1])]
        d2, m2 = dizi(x, y, z, X, [0]*n, Z, [(v, v*self.BOY) for v in self.h], 0.20); d, m = U(d, m, d2, m2)
        for y0 in (0.0, self.YU): d2, m2 = self.zemin(x, y, z, n*self.P/2+0.3, 0.8, y0); d, m = U(d, m, d2, m2)
        if j is not None: d2, m2 = self.cerceve(x, y, z, (j+0.5-(n-1)/2)*self.P, self.P, 0.95, self.YU); d, m = U(d, m, d2, m2)
        return d, m
    def hud(self, t): return _t("aynı 1000 sütun · iki yöntem")
    def cam(self, t): return camera((1.6-0.12*t, 6.6, 15.4), (0, 1.75, 0), 1.45)
    def labels(self, t):
        if t > self.dur-3.6: return []
        return [(np.array([-3.4, self.YU-0.15, 0.85]), _t("KABARCIK: {n}").format(n=say(KABARCIK*self.qk(t)))),
                (np.array([-3.4, -0.15, 0.85]), _t("BİRLEŞTİRME: {n}").format(n=say(BIRLESTIR*self.qb(t))))]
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
