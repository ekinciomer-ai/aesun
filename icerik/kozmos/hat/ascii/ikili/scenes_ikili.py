import sys as _sy, os as _oo; _sy.path.insert(0, _oo.path.join(_oo.path.dirname(_oo.path.abspath(__file__)), '..', 'ortak'))
from dil import t as _t, yukle; t = _t; DIL = yukle(_oo.path.join(_oo.path.dirname(_oo.path.abspath(__file__)), 'ceviri_en.json'))
# Kozmos Lab ASCII (açık tema): "Tuttuğun sayıyı 10 soruda nasıl bulur?" — 1000 sütun = 1000 sayı, sorular 687 için gerçek ikili arama
import numpy as np, math
from engine import *

def full(x, m): return np.full(x.shape, m, np.int32)
def ease(u): u = min(1.0, max(0.0, u)); return u*u*(3-2*u)
EN = _oo.environ.get('DIL') == 'en'
def say(n): return f"{int(n):,}" if EN else f"{int(n):,}".replace(',', '.')
GIZLI = 687                                       # tutulan sayı
def ikili(n, gizli):
    """gerçek ikili arama: her soru için (ortadaki sayı, kalan alt, kalan üst)"""
    lo, hi, L = 1, n, []
    while lo < hi:
        m = (lo+hi)//2
        if gizli > m: lo = m+1
        else: hi = m
        L.append((m, lo, hi))
    return L
SORU = ikili(1000, GIZLI); assert len(SORU) == 10 and SORU[-1][1] == GIZLI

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

def sky(t):
    k = (ROW / ROWS)[:, None]
    top = np.array([0.86, 0.90, 0.97]); bot = np.array([0.99, 0.95, 0.88])
    return top[None] * (1 - k) + bot[None] * k

class Scene:
    maxd = 70.0; steps = 130; k = 0.9; fog = 0.0; amb = 0.35
    light = np.array([0.45, 0.8, 0.6]); light_theme = True
    BOY = 4.6                                      # en uzun sütun (birim)
    def hud(self, t): return ""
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

class Tarla(Scene):
    """1000 sütunluk tarla: 25 yan yana, 40 sıra; sayı öne yakın olandan arkaya doğru artar"""
    NX, NZ, P = 25, 40, 0.42
    NO = np.arange(1000).reshape(40, 25).T + 1                       # [i, j] -> sayı
    TEMEL = 0.45 + 1.15*NO/1000.0; RENKLER = np.where(((NO-1)//100) % 2 == 0, 22, 24).astype(np.int32)
    maxd = 60.0
    def yer(self, n): j, i = divmod(n-1, 25); return (i-12)*self.P, (19.5-j)*self.P
    def alan(self, t): return self.TEMEL, self.RENKLER                # boylar, malzemeler
    def duvar(self, t): return None                                   # (sayı, görünürlük)
    def zem(self, t): return 0.0, 39.0                                # altlığın kapladığı sıralar (elenenlerin altlığı da kalkar)
    def hazirla(self, t):
        if getattr(self, '_t', None) != t: self._t = t; self._a = self.alan(t)
        return self._a
    def sdf(self, x, y, z, t):
        P, NX, NZ = self.P, self.NX, self.NZ; B, M = self.hazirla(t); hw = 0.15; EN_ = float(B.max())
        gx = x/P + 12; gz = 19.5 - z/P
        bb = box(x, y-EN_/2, z, NX*P/2, EN_/2, NZ*P/2); d = np.full(x.shape, 0.45); m = full(x, 24)
        ix, iz = np.round(gx), np.round(gz); sx = np.where(gx > ix, 1, -1); sz = np.where(gz > iz, 1, -1)
        for ax, az in ((0, 0), (1, 0), (0, 1), (1, 1)):
            i = np.clip(ix+ax*sx, 0, NX-1).astype(int); j = np.clip(iz+az*sz, 0, NZ-1).astype(int); b = B[i, j]
            d, m = U(d, m, np.where(b > 0.03, box(x-(i-12)*P, y-b/2, z-(19.5-j)*P, hw, np.maximum(b, 0.02)/2, hw), 0.45), M[i, j])
        d = np.where(bb > 0.6, bb, d)
        r0, r1 = self.zem(t); d2, m2 = self.zemin(x, y, z-(19.5-(r0+r1)/2)*P, NX*P/2+0.3, (r1-r0+1)*P/2+0.3); d, m = U(d, m, d2, m2)
        dv = self.duvar(t)
        if dv and dv[1] > 0.01:
            zz = (19.5-(dv[0]//25)+0.5)*P; h = 1.5*dv[1]; d, m = U(d, m, box(x, y-h, z-zz, NX*P/2+0.45, h, 0.09), full(x, 20))
        return d, m
    def genis(self, a=0.0): return ((9.0*math.sin(a), 17.6, 17.0*math.cos(a)), (0, 0, 3.4))

class S1(Tarla):  # açılış: 1000 sayı, biri seçilir
    dur = 9.0; SEC = 0.31
    def alan(self, t):
        g = np.clip(t*2.2+0.9-0.05*(self.NO-1)/25, 0.12, 1); B = self.TEMEL*g; M = self.RENKLER.copy()
        i, j = (GIZLI-1) % 25, (GIZLI-1)//25; u = ease((t-self.dur*self.SEC)/0.6); B = B.copy(); B[i, j] += 1.9*u
        if u > 0.05: M[i, j] = 21
        return B, M
    def hud(self, t): return _t("1000 sütun = 1000 sayı")
    def cam(self, t): return camera(*self.genis(0.42-0.045*t), 1.42)
    def labels(self, t):
        x, z = self.yer(GIZLI); return [(np.array([x, 3.1, z]), _t("TUTTUĞUN SAYI: 687"))] if t > self.dur*self.SEC+0.3 else []

class S2(Tarla):  # tek tek sormak: kötü şansta 1000 soru
    dur = 12.0; BAS, SON = 0.20, 0.88
    def soru(self, t):
        u = min(1.0, max(0.0, (t/self.dur-self.BAS)/(self.SON-self.BAS)))
        return int(min(1000, 6*u*(1 if u > 0 else 0)/0.4 if u < 0.4 else 6+994*((u-0.4)/0.6)**1.8))
    def alan(self, t):
        q = self.soru(t); B = np.where(self.NO <= q, 0.10, self.TEMEL); M = np.where(self.NO <= q, 26, self.RENKLER).astype(np.int32)
        k = min(1000, q+1); i, j = (k-1) % 25, (k-1)//25; B[i, j] = self.TEMEL[i, j]+1.0; M[i, j] = 20
        B[24, 39] = self.TEMEL[24, 39]+1.9; M[24, 39] = 21
        return B, M
    def hud(self, t): return _t("tek tek · soru: {n}").format(n=say(self.soru(t)))
    def cam(self, t):
        u = ease((t/self.dur-0.40)/0.25); a, b = self.genis(0.10); p = np.array([-3.2, 5.2, 14.6]); q = np.array([-2.6, 0.2, 6.6])
        return camera(tuple(p*(1-u)+np.array(a)*u), tuple(q*(1-u)+np.array(b)*u), 1.42)
    def labels(self, t):
        q = self.soru(t); L = []
        if t/self.dur > 0.62: x, z = self.yer(1000); L.append((np.array([x, 3.4, z]), _t("KÖTÜ ŞANS: EN SONDA")))
        elif t > 0.7: x, z = self.yer(min(1000, q+1)); L.append((np.array([x, 1.5, z]), _t("{n} Mİ?").format(n=q+1)))
        return L

def kalanlar(self, k):
    """k. sorudan sonra elenmeyen aralık"""
    return (1, 1000) if k == 0 else SORU[k-1][1:]

class S3(Tarla):  # ortayı sor: yarısı elenir
    dur = 11.0; SOR, ELE = (0.22, 0.72) if EN else (0.17, 0.76)
    def alan(self, t):
        u = ease((t-self.dur*self.ELE)/0.9); el = self.NO <= 500; B = np.where(el, self.TEMEL*(1-u), self.TEMEL); M = np.where(el & (u > 0.5), 26, self.RENKLER).astype(np.int32)
        i, j = (GIZLI-1) % 25, (GIZLI-1)//25; B[i, j] += 1.9; M[i, j] = 21
        return B, M
    def zem(self, t): return 20.0*ease((t-self.dur*self.ELE-0.4)/0.9), 39.0
    def duvar(self, t): return 500, ease((t-self.dur*self.SOR)/0.6)*(1-ease((t-self.dur*0.93)/0.6))
    def hud(self, t): k = t > self.dur*self.ELE+0.5; return _t("soru: {k} · kalan: {n}").format(k=1, n=say(500 if k else 1000))
    def cam(self, t): return camera(*self.genis(0.10-0.03*t), 1.42)
    def labels(self, t):
        if t < self.dur*self.SOR+0.2: return []
        if t < self.dur*self.ELE: return [(np.array([1.6, 2.9, -0.2]), _t("500'DEN BÜYÜK MÜ?"))]
        return [(np.array([-1.2, 0.1, 2.6]), _t("YARISI ELENDİ"))]

class S4(Tarla):  # yarıla, yarıla: 10. soruda tek sayı
    dur = 14.0; ORAN = (0.44, 0.555, 0.61, 0.64, 0.67, 0.70, 0.73, 0.76, 0.79) if EN else (0.47, 0.62, 0.66, 0.69, 0.715, 0.74, 0.765, 0.79, 0.82)
    def durum(self, t):
        k = 1; u = 1.0
        for i, o in enumerate(self.ORAN):
            if t/self.dur >= o: k = i+2; u = ease((t-self.dur*o)/0.45)
        return k, u
    def alan(self, t):
        k, u = self.durum(t); a0, b0 = kalanlar(self, k-1); a, b = kalanlar(self, k); N_ = self.NO
        ic = (N_ >= a) & (N_ <= b); on = (N_ >= a0) & (N_ <= b0) & ~ic
        B = np.where(ic, self.TEMEL, np.where(on, self.TEMEL*(1-u), 0.0)); M = np.where(ic | (on & (u < 0.5)), self.RENKLER, 26).astype(np.int32)
        s = SORU[k][0] if k < 10 else None
        if s and k >= 3: B[(s-1) % 25, (s-1)//25] += 0.7; M[(s-1) % 25, (s-1)//25] = 20
        i, j = (GIZLI-1) % 25, (GIZLI-1)//25; B[i, j] = self.TEMEL[i, j]+(1.9 if k < 10 else 2.6); M[i, j] = 21
        return B, M
    def zem(self, t):
        k, u = self.durum(t); a0, b0 = kalanlar(self, k-1); a, b = kalanlar(self, k); w = lambda p, q: ((p-1)//25)*(1-u)+((q-1)//25)*u
        return w(a0, a), w(b0, b)
    def duvar(self, t):
        k, u = self.durum(t); f = t/self.dur
        if k == 1: return 750, ease((f-0.10)/0.06)
        if k == 2: return 625, ease((t-self.dur*self.ORAN[0]-0.5)/0.4)
        return None
    def hud(self, t): k, _ = self.durum(t); a, b = kalanlar(self, k); return _t("soru: {k} · kalan: {n}").format(k=k, n=say(b-a+1))
    def cam(self, t):
        u = ease((t/self.dur-0.48)/0.34); a, b = self.genis(-0.23+0.012*t); x, z = self.yer(GIZLI)
        return camera(tuple(np.array(a)*(1-u)+np.array([x-1.6, 6.6, z+8.2])*u), tuple(np.array(b)*(1-u)+np.array([x, 0.1, z+1.2])*u), 1.42)
    def labels(self, t):
        k, _ = self.durum(t)
        if k == 10: x, z = self.yer(GIZLI); return [(np.array([x, 3.6, z]), _t("BULDU: 687"))]
        if k == 1 and t/self.dur > 0.16: return [(np.array([1.6, 2.9, -4.4]), _t("750'DEN BÜYÜK MÜ?"))]
        if k == 2 and t > self.dur*self.ORAN[0]+0.7: return [(np.array([1.6, 2.9, -2.3]), _t("625'TEN BÜYÜK MÜ?"))]
        return []

class S5(Scene):  # şart: sıralı olmalı
    dur = 11.0; BOY = 2.9; YU = 4.3; N_ = 15; P = 0.62; KAR = 0.58 if EN else 0.47
    H = np.arange(1, 16)/15.0; PER = np.array([9, 3, 12, 0, 10, 5, 14, 7, 1, 11, 4, 13, 2, 8, 6])       # sütun e -> karışık sıradaki yeri
    def sdf(self, x, y, z, t):
        n = self.N_; XS = np.array([(i-(n-1)/2)*self.P for i in range(n)]); d, m = np.full(x.shape, 99.0), full(x, 24)
        u = [ease((t-self.dur*self.KAR-0.05*e)/0.9) for e in range(n)]; orta = int(np.nonzero(self.PER == 7)[0][0])
        for sat in (0, 1):
            y0 = self.YU*(1-sat); od = 7 if sat == 0 or u[-1] < 0.5 else orta
            for e in range(n):
                q = 0.0 if sat == 0 else u[e]; xx = XS[e]*(1-q)+XS[self.PER[e]]*q; zz = 0.9*math.sin(math.pi*q)*(1 if e % 2 else -1); h = self.H[e]*self.BOY
                mm = 21 if e == od else 22 if self.H[e] < self.H[od] else 23
                d, m = U(d, m, box(x-xx, y-y0-h/2, z-zz, 0.25, h/2, 0.25), full(x, mm))
            d2, m2 = self.zemin(x, y, z, n*self.P/2+0.3, 0.8, y0); d, m = U(d, m, d2, m2)
            d2, m2 = self.cerceve(x, y, z, 0.0, 0.34, 0.98, y0); d, m = U(d, m, d2, m2)
        return d, m
    def hud(self, t): return _t("sarı: ortadaki · turkuaz: ondan küçük · mor: ondan büyük")
    def cam(self, t): return camera((1.8-0.14*t, 7.6, 17.4), (0, 1.75, 0), 1.45)
    def labels(self, t):
        L = [(np.array([-2.6, self.YU+1.0, 0.3]), _t("SIRALI: SOLDAKİLER HEP KÜÇÜK"))] if t > 1.2 else []
        if t > self.dur*self.KAR+1.8: L.append((np.array([-2.6, 1.6, 0.3]), _t("KARIŞIK: HER YANDA İKİSİ DE VAR")))
        return L

class S6(Scene):  # bir milyon sayı: 20 soru + kapanış
    dur = 12.0; BAS, SON = (0.33, 0.66) if EN else (0.34, 0.64); P = 0.46; BOY = 5.6
    def adim(self, t): return min(20.0, max(0.0, (t/self.dur-self.BAS)/(self.SON-self.BAS)*20))
    def sdf(self, x, y, z, t):
        a = self.adim(t); d, m = np.full(x.shape, 99.0), full(x, 24)
        for k in range(21):
            h = 0.25+self.BOY*(20-k)/20; acik = k <= a; hh = h if acik else 0.12
            if k == int(a)+1 and a < 20: hh = 0.12+(h-0.12)*ease(a-int(a))
            mm = 20 if k == int(a) else (22 if k % 2 else 24) if acik else 26
            d, m = U(d, m, box(x-(k-10)*self.P, y-hh/2, z, 0.18, hh/2, 0.5), full(x, mm))
        d2, m2 = self.zemin(x, y, z, 21*self.P/2+0.3, 1.0); return U(d, m, d2, m2)
    def kalan(self, k): return max(1, math.ceil(1e6/2**k))
    def hud(self, t): k = int(self.adim(t)); return _t("soru: {k} · kalan: {n}").format(k=k, n=say(self.kalan(k)))
    def cam(self, t): return camera((3.0-0.22*t, 7.2, 15.6), (0, 1.3, 0), 1.45)
    def labels(self, t):
        if t > self.dur-3.6: return []
        k = int(self.adim(t)); h = 0.25+self.BOY*(20-k)/20
        return [(np.array([(k-10)*self.P, h, 0.4]), _t("20 SORUDA TEK SAYI") if k == 20 else say(self.kalan(k)))]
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
