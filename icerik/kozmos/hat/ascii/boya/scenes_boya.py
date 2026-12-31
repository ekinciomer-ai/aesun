import sys as _sy, os as _oo; _sy.path.insert(0, _oo.path.join(_oo.path.dirname(_oo.path.abspath(__file__)), '..', 'ortak'))
from dil import t as _t, yukle; t = _t; DIL = yukle(_oo.path.join(_oo.path.dirname(_oo.path.abspath(__file__)), 'ceviri_en.json'))
# Kozmos Lab ASCII (açık tema): "Boya kovası nerede duracağını nasıl bilir?" — gerçek taşma doldurma (BFS, 4 komşu); mayın tarlası da gerçek kurala göre açılır
import numpy as np, math
from collections import deque
from engine import *

def full(x, m): return np.full(x.shape, m, np.int32)
def ease(u): u = min(1.0, max(0.0, u)); return u*u*(3-2*u)
def easeA(u): u = np.clip(u, 0, 1); return u*u*(3-2*u)
EN = _oo.environ.get('DIL') == 'en'
BOYA, CIZGI, BOS, KIRMIZI = 20, 36, 37, 21

# ---- resim: 27 x 27 karelik kedi, yalnız çizgileri var ----
NX, NZ = 27, 27
def _kedi():
    I, J = np.meshgrid(np.arange(NX), np.arange(NZ), indexing='ij')
    ic = ((I-13)/10.6)**2 + ((J-15.6)/9.2)**2 <= 1
    for s in (-1, 1):
        u = (I-13)*s; ic |= (J >= 2) & (J <= 13) & (u <= 9) & (u >= 9-(J-2)*0.85-0.5)
    dis = np.pad(~ic, 1, constant_values=True)
    kom = dis[:-2, 1:-1] | dis[2:, 1:-1] | dis[1:-1, :-2] | dis[1:-1, 2:]
    C = ic & kom
    for s in (-1, 1): C |= (np.abs((I-13)*s-4.5) < 1) & (J >= 13) & (J <= 15)      # gözler
    C |= (np.abs(I-13) <= 1) & (J == 18); C |= (I == 13) & (J == 19)                # burun
    for s in (-1, 1): C |= (((I-13)*s == 1) & (J == 20)) | (((I-13)*s == 2) & (J == 21)) | (((I-13)*s == 3) & (J == 20))
    return C, ic
CIZ, IC = _kedi()
def tasma(dur, bas, n=4):
    """gerçek taşma doldurma: her kare kaçıncı dalgada boyanır (-1: hiç)"""
    D = np.full(dur.shape, -1, int); D[bas] = 0; q = deque([bas]); K = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    while q:
        a, b = q.popleft()
        for da, db in K:
            c, d = a+da, b+db
            if 0 <= c < dur.shape[0] and 0 <= d < dur.shape[1] and D[c, d] < 0 and not dur[c, d]: D[c, d] = D[a, b]+1; q.append((c, d))
    return D
TIK = (13, 10); D0 = tasma(CIZ, TIK); assert not ((D0 >= 0) & ~IC).any()          # çizgi kapalı: dışarı kaçmaz
GAP = (int(np.nonzero(CIZ[:, 16])[0].max()), 16); CB = CIZ.copy(); CB[GAP] = False; D1 = tasma(CB, TIK); assert ((D1 >= 0) & ~IC).any()
DG = np.where((D1 >= 0) & (D0 < 0), D1-D1[GAP], -1); NIC, NDIS = int((D0 >= 0).sum()), int((DG >= 0).sum())

def sky(t):
    k = (ROW / ROWS)[:, None]
    top = np.array([0.86, 0.90, 0.97]); bot = np.array([0.99, 0.95, 0.88])
    return top[None] * (1 - k) + bot[None] * k

class Scene:
    maxd = 60.0; steps = 120; k = 0.9; fog = 0.0; amb = 0.35
    light = np.array([0.45, 0.8, 0.6]); light_theme = True
    def hud(self, t): return ""
    def zemin(self, x, y, z, w, dz=1.0, y0=0.0):
        return box(x, y-y0+0.16, z, w, 0.14, dz), full(x, 26)
    def background(self, t): return sky(t)
    def post(self, ch, col, ctx): pass
    def particles(self, t): return []
    def labels(self, t): return []
    def extra(self, t, ch, col, dist): pass

class Tablo(Scene):
    """yatık karo tablosu: kare başına yükseklik + malzeme; j=0 arkada (resmin üstü)"""
    NX, NZ, P, BO = NX, NZ, 0.44, 0.02
    def yer(self, i, j): return (i-(self.NX-1)/2)*self.P, (j-(self.NZ-1)/2)*self.P
    def alan(self, t): return np.full((self.NX, self.NZ), 0.22), np.full((self.NX, self.NZ), BOS)
    def ek(self, x, y, z, t, d, m): return d, m
    light = np.array([0.75, 0.42, 0.65]); IKI = {37: 33, 20: 34, 22: 35}
    def hazirla(self, t):
        if getattr(self, '_t', None) != t:
            B, M = self.alan(t); tek = (np.arange(self.NX)[:, None]+np.arange(self.NZ)[None]) % 2 == 1; M = M.astype(np.int32).copy(); A = M.copy()
            for k, v in self.IKI.items(): M[tek & (A == k)] = v
            self._t = t; self._a = (B, M)
        return self._a
    def sdf(self, x, y, z, t):
        P, A, C = self.P, self.NX, self.NZ; B, M = self.hazirla(t); hw = P/2-self.BO; H = float(B.max()); uz = P*1.05
        gx = x/P+(A-1)/2; gz = z/P+(C-1)/2; bb = box(x, y-H/2, z, A*P/2, H/2, C*P/2); d = np.full(x.shape, uz); m = full(x, CIZGI)
        ix, iz = np.round(gx), np.round(gz); sx = np.where(gx > ix, 1, -1); sz = np.where(gz > iz, 1, -1)
        for ax, az in ((0, 0), (1, 0), (0, 1), (1, 1)):
            i = np.clip(ix+ax*sx, 0, A-1).astype(int); j = np.clip(iz+az*sz, 0, C-1).astype(int); b = np.maximum(B[i, j], 0.02)
            d, m = U(d, m, box(x-(i-(A-1)/2)*P, y-b/2, z-(j-(C-1)/2)*P, hw, b/2, hw), M[i, j])
        d = np.where(bb > uz*0.8, bb, d)
        d2, m2 = self.zemin(x, y, z, A*P/2+0.3, C*P/2+0.3); d, m = U(d, m, d2, m2)
        return self.ek(x, y, z, t, d, m)
    def genis(self, a=0.0, r=1.0): return ((13.0*r*math.sin(a), 16.0*r, 12.0*r*math.cos(a)), (0, 0, 2.5))

def kova(x, y, z, p, eg, d, m, s=1.0, dok=0.0, yh=0.2):
    """eğilen boya kovası; dok: dökülen boyanın boyu (0..1)"""
    c, q = math.cos(eg), math.sin(eg); X, Y, Z = (x-p[0])/s, (y-p[1])/s, (z-p[2])/s; u, v = c*X+q*Y, -q*X+c*Y
    r = 0.62+0.10*np.clip(v, -0.7, 0.7); g = (np.sqrt(u*u+Z*Z)-r)*0.95; dd = np.maximum(g, np.abs(v)-0.72)*s; d, m = U(d, m, dd, full(x, 22))
    for h in (0.5, -0.5): d, m = U(d, m, np.maximum(np.abs(g)-0.05, np.abs(v-h)-0.05)*s, full(x, CIZGI))
    d, m = U(d, m, np.maximum(np.sqrt(u*u+Z*Z)-0.60, np.abs(v-0.74)-0.04)*s, full(x, BOYA))
    if dok > 0.01:
        ax, ay = p[0]+s*(c*(-0.66)-q*0.74), p[1]+s*(q*(-0.66)+c*0.74); by = ay+(yh-ay)*dok
        d, m = U(d, m, capsule(x, y, z, (ax, ay, p[2]), (ax, by, p[2]), 0.13*s), full(x, BOYA))
    return d, m
def kova_yeri(sc, i, j, y, s):
    X, Z = sc.yer(i, j); return X+s*1.07, y, Z                      # eğim 1.0 iken ağız tam karenin üstüne gelir

class Resim(Tablo):
    def boya(self, dalga, D=D0, C=CIZ, kalk=0.5):
        """dalga: kaçıncı halkaya kadar boyandı (kesirli)"""
        B = np.where(C, 0.62, 0.22); M = np.where(C, CIZGI, BOS).astype(np.int32)
        ic = (D >= 0) & (D <= dalga); M[ic] = BOYA; B = B+np.where(ic, kalk*np.exp(-np.maximum(dalga-D, 0)*0.75), 0)
        return B, M

class S1(Resim):  # açılış: bir tık, bütün alan
    dur = 9.0; TIKLA, BIT = 0.16, 0.62
    def dalga(self, t): u = (t/self.dur-self.TIKLA)/(self.BIT-self.TIKLA); return -1 if u < 0 else D0.max()*min(1, u)**0.85+(3 if u > 1 else 0)
    def alan(self, t): return self.boya(self.dalga(t))
    def ek(self, x, y, z, t, d, m):
        e = ease((t-self.dur*self.TIKLA+0.7)/0.6); g = ease((t-self.dur*self.BIT)/0.8)
        return kova(x, y, z, kova_yeri(self, *TIK, 2.6+5*g, 1.5), 1.0*e*(1-g), d, m, 1.5, ease((t-self.dur*self.TIKLA+0.3)/0.3)*(1 if g < 0.05 else 0))
    def hud(self, t): return _t("boyanan kare: {n}").format(n=int(((D0 >= 0) & (D0 <= self.dalga(t))).sum()))
    def cam(self, t): return camera(*self.genis(0.34-0.05*t), 1.42)
    def labels(self, t): x, z = self.yer(13, 24); return [(np.array([x, 0.7, z]), _t("TEK TIK, BÜTÜN ALAN"))] if t > self.dur*self.BIT else []

class S2(Resim):  # resim karelerden oluşur; bilgisayar tek kareye bakar
    dur = 10.0; YAK = 0.30; YOL = [(5+k, 12) for k in range(17)]
    def kare(self, t): u = max(0.0, (t/self.dur-self.YAK-0.06)/(0.97-self.YAK-0.06)); return min(len(self.YOL)-1, u*len(self.YOL))
    def alan(self, t):
        B, M = self.boya(-1); g = ease((t/self.dur-self.YAK)/0.14)
        k = self.kare(t); i, j = self.YOL[int(k)]
        if g > 0.3: B[i, j] += 0.55*g; M[i, j] = KIRMIZI
        dl = 0.22*np.exp(-((np.arange(NX)[:, None]+np.arange(NZ)[None]-t*16)/3.0)**2) if g < 0.3 else 0
        return B+dl, M
    def ek(self, x, y, z, t, d, m):
        g = ease((t/self.dur-self.YAK)/0.14)
        if g < 0.02: return d, m
        k = self.kare(t); i, j = self.YOL[int(k)]; X, Z = self.yer(i, j); y0 = 3.4-1.9*g; Z += 0.70*(y0-0.4); a, b = x-X, z-Z                   # büyüteç: halka + sap
        hal = np.sqrt((np.sqrt(a*a+b*b)-0.62)**2+(y-y0)**2)-0.085; d, m = U(d, m, hal*0.95, full(x, BOYA))
        return U(d, m, capsule(x, y, z, (X+0.46, y0, Z+0.46), (X+1.35, y0+0.12, Z+1.5), 0.13), full(x, BOYA))
    def hud(self, t): return _t("resim: {a} × {b} = {n} kare").format(a=NX, b=NZ, n=NX*NZ)
    def cam(self, t):
        u = ease((t/self.dur-self.YAK)/0.22); a, b = self.genis(-0.12+0.02*t); X, Z = self.yer(13, 12); s = 0.10*(t-self.dur*0.6)
        return camera(tuple(np.array(a)*(1-u)+np.array([X+s, 7.4, Z+5.9])*u), tuple(np.array(b)*(1-u)+np.array([X+s, 0, Z+0.7])*u), 1.42)
    def labels(self, t):
        if t/self.dur < self.YAK+0.18: return [(np.array([1.0, 0.5, 4.6]), _t("RESİM = KÜÇÜK KARELER"))] if t > 1 else []
        i, j = self.YOL[int(self.kare(t))]; X, Z = self.yer(i, j); return [(np.array([X, 0.7, Z]), _t("HER SEFERİNDE BİR KARE"))]

class S3(Tablo):  # tıklanan kare + dört komşuya aynı soru
    dur = 12.0; NX = NZ = 5; P = 1.7; BO = 0.05; BOYAN = 0.10; SOR = (0.42, 0.52, 0.62, 0.72); KOM = [(2, 1), (3, 2), (2, 3), (1, 2)]
    def alan(self, t):
        f = t/self.dur; B, M = np.full((5, 5), 0.5), np.full((5, 5), BOS, np.int32); u = ease((f-self.BOYAN)/0.05)
        for i in range(5): B[i, 0] = 1.1; M[i, 0] = CIZGI
        if u > 0.3: M[2, 2] = BOYA
        B[2, 2] += 0.7*u
        for (i, j), s in zip(self.KOM, self.SOR):
            g = ease((f-s)/0.03); B[i, j] += 0.35*g
            if g > 0.4: M[i, j] = KIRMIZI
        return B, M
    def ek(self, x, y, z, t, d, m):
        f = t/self.dur
        for (i, j), s in zip(self.KOM, self.SOR):                                      # soru oku
            g = ease((f-s+0.03)/0.05)
            if g > 0.02:
                X, Z = self.yer(i, j); e = 0.30+0.45*g; d, m = U(d, m, capsule(x, y, z, (0, 1.55, 0), (X*e, 1.55, Z*e), 0.13), full(x, BOYA)); d, m = U(d, m, np.sqrt((x-X*e)**2+(y-1.55)**2+(z-Z*e)**2)-0.27, full(x, BOYA))
        g = ease((f-self.BOYAN-0.12)/0.08); e = ease((t-0.2)/0.6)
        if g < 0.98: d, m = kova(x, y, z, kova_yeri(self, 2, 2, 3.4+6*g, 1.35), 1.0*e*(1-g), d, m, 1.35, ease((f-self.BOYAN+0.03)/0.03)*(1 if g < 0.05 else 0), 1.0)
        return d, m
    def sordu(self, t): return sum(t/self.dur > s for s in self.SOR)
    def hud(self, t): return _t("sorulan komşu: {n} / 4").format(n=self.sordu(t))
    def cam(self, t): return camera((3.4-0.22*t, 12.6, 9.6), (0, 0, 0.9), 1.42)
    def labels(self, t):
        n = self.sordu(t)
        if n == 0: return [(np.array([0.3, 1.2, 0.5]), _t("TIKLADIĞIN KARE"))] if t/self.dur > self.BOYAN+0.12 else []
        X, Z = self.yer(*self.KOM[n-1]); return [(np.array([X, 0.9, Z]), _t("ESKİ RENKTE MİSİN?"))]

class S4(Resim):  # dalga dalga yayılma
    dur = 11.0; BAS, SON = 0.10, 0.90
    def dalga(self, t): return max(0.0, min(1.0, (t/self.dur-self.BAS)/(self.SON-self.BAS)))**1.25*(D0.max()+1)
    def alan(self, t): return self.boya(self.dalga(t), kalk=1.15)
    def hud(self, t): w = self.dalga(t); return _t("dalga: {k} · boyanan kare: {n}").format(k=int(w), n=int(((D0 >= 0) & (D0 <= w)).sum()))
    def cam(self, t):
        u = ease((t/self.dur-0.34)/0.34); a, b = self.genis(-0.30+0.035*t); X, Z = self.yer(*TIK)
        return camera(tuple(np.array([X-1.2, 7.2, Z+6.4])*(1-u)+np.array(a)*u), tuple(np.array([X, 0, Z+0.6])*(1-u)+np.array(b)*u), 1.42)
    def labels(self, t):
        f = t/self.dur; w = self.dalga(t)
        if f < 0.40: X, Z = self.yer(13, 10+min(6, int(w))); return [(np.array([X, 1.0, Z]), _t("EVET: BOYA, SONRA KOMŞUNA SOR"))] if f > 0.05 else []
        return [(np.array([-1.6, 0.9, 3.4]), _t("DALGA DALGA"))]

class S5(Resim):  # çizgi durdurur; tek karelik boşluktan kaçar
    dur = 12.0; ACIL, KAC = (0.56, 0.72) if EN else (0.50, 0.72)
    def alan(self, t):
        f = t/self.dur; w = (f/0.20)*D0.max()+4; g = ease((f-self.ACIL)/0.05); B, M = self.boya(w, kalk=0.4); B = np.where(CIZ, 1.0+0.35*math.exp(-((f-0.24)/0.05)**2), B)
        if g > 0: B[GAP] = 1.0-0.78*g; M[GAP] = KIRMIZI if g > 0.4 else CIZGI
        k = max(0.0, (f-self.KAC)/(0.99-self.KAC))
        if f > self.KAC-0.02: M[GAP] = BOYA
        if k > 0:
            q = k**1.1*(DG.max()+1); ic = (DG >= 0) & (DG <= q); M[ic] = BOYA; B = B+np.where(ic, 0.9*np.exp(-np.maximum(q-DG, 0)*0.6), 0)
        return B, M
    def hud(self, t): f = t/self.dur; k = max(0.0, (f-self.KAC)/(0.99-self.KAC)); return _t("dışarı kaçan kare: {n}").format(n=int(((DG >= 0) & (DG <= k**1.1*(DG.max()+1))).sum()) if k > 0 else 0)
    def cam(self, t):
        f = t/self.dur; u = ease((f-self.ACIL+0.10)/0.12)*(1-ease((f-self.KAC-0.02)/0.14)); a, b = self.genis(0.30-0.03*t); X, Z = self.yer(*GAP)
        return camera(tuple(np.array(a)*(1-u)+np.array([X+1.6, 7.0, Z+6.2])*u), tuple(np.array(b)*(1-u)+np.array([X-0.4, 0, Z+0.6])*u), 1.42)
    def labels(self, t):
        f = t/self.dur; X, Z = self.yer(*GAP)
        if f < self.ACIL-0.08: X, Z = self.yer(13, 24); return [(np.array([X, 1.0, Z]), _t("ÇİZGİ: HAYIR"))]
        if f > self.ACIL+0.03: return [(np.array([X, 0.4, Z]), _t("TEK KARELİK BOŞLUK") if f < self.KAC+0.04 else _t("BOYA KAÇTI"))]
        return []

RAKAM = {1: "010 110 010 010 111", 2: "111 001 111 100 111", 3: "111 001 111 001 111", 4: "101 101 111 001 001"}
class S6(Tablo):  # mayın tarlası: gerçek açılma kuralı + kapanış
    dur = 11.0; NX, NZ, P, BO = 11, 12, 1.05, 0.05; AC, BIT = 0.10, 0.46
    MAYIN = [(0, 1), (2, 0), (3, 0), (9, 1), (10, 2), (10, 5), (1, 8), (2, 9), (1, 10), (6, 10), (7, 9), (9, 9), (10, 11), (0, 5)]; BAS = (5, 5)
    def __init__(self):
        A = np.zeros((self.NX+2, self.NZ+2), int); self.my = np.zeros((self.NX, self.NZ), bool)
        for i, j in self.MAYIN: A[i:i+3, j:j+3] += 1; self.my[i, j] = True
        self.say = A[1:-1, 1:-1]; D = np.full(self.my.shape, -1); D[self.BAS] = 0; q = deque([self.BAS])   # 0'lar sekiz komşusunu açar
        assert self.say[self.BAS] == 0
        while q:
            a, b = q.popleft()
            if self.say[a, b]: continue
            for c in range(max(0, a-1), min(self.NX, a+2)):
                for d in range(max(0, b-1), min(self.NZ, b+2)):
                    if D[c, d] < 0: D[c, d] = D[a, b]+1; q.append((c, d))
        assert not (self.my & (D >= 0)).any(); self.D = D
    def dalga(self, t): u = (t/self.dur-self.AC)/(self.BIT-self.AC); return -1 if u < 0 else min(1, u)*(self.D.max()+1.0)
    def alan(self, t):
        w = self.dalga(t); u = easeA((w-self.D)/0.9)*(self.D >= 0)*(w >= 0); B = 0.85-0.70*u; M = np.where(u > 0.5, BOS, 22).astype(np.int32)
        if w < 0: B[self.BAS] += 0.25; M[self.BAS] = KIRMIZI
        return B, M
    def hud(self, t): return _t("mayın tarlası · açılan kare: {n}").format(n=int(((self.D >= 0) & (self.D <= self.dalga(t))).sum()))
    def cam(self, t): return camera((2.4-0.2*t, 15.4, 12.0), (0, 0, 2.5), 1.42)
    def labels(self, t):
        if t > self.dur-3.6 or t/self.dur < self.BIT: return []
        X, Z = self.yer(5, 6); return [(np.array([X, 0.2, Z]), _t("BOŞ KARE: KOMŞULARINI AÇ"))]
    def extra(self, t, ch, col, dist):
        w = self.dalga(t); R = {1: (0.10, 0.30, 0.80), 2: (0.05, 0.50, 0.25), 3: (0.85, 0.20, 0.15), 4: (0.35, 0.15, 0.55)}; cam_ = self.cam(t)
        for i in range(self.NX):
            for j in range(self.NZ):
                n = self.say[i, j]
                if n and self.D[i, j] >= 0 and w > self.D[i, j]+0.8:
                    X, Z = self.yer(i, j); px, py, _, ok = project(cam_, np.array([[X, 0.16, Z]])); c0, r0 = int(px[0]//CW), int(py[0]//CH)
                    for a, sat in enumerate(RAKAM[int(n)].split()):
                        for b, v in enumerate(sat):
                            if v == '1' and 0 <= r0-2+a < ROWS and 0 <= c0-3+b*2 < COLS-1:
                                h = (r0-2+a)*COLS+c0-3+b*2; ch[h:h+2] = ord('#'); col[h:h+2] = R[int(n)]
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
