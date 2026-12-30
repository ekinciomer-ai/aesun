import sys as _sy, os as _oo; _sy.path.insert(0, _oo.path.join(_oo.path.dirname(_oo.path.abspath(__file__)), '..', 'ortak'))
from dil import t as _t, yukle; t = _t; yukle(_oo.path.join(_oo.path.dirname(_oo.path.abspath(__file__)), 'ceviri_en.json'))
# Kozmos Lab ASCII (açık tema): "Pilsiz saati ne çalıştırıyor?" : sarkaçlı saat; çark saat yönünde döner, bekçi (anker) sarkaçla aynı açıyla sallanır, her salınımda çark yarım diş ilerler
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
    maxd = 90.0; steps = 150; k = 0.85; fog = 0.0; amb = 0.12
    light = np.array([0.80, 0.75, 0.12]); light_theme = True
    def hud(self, t): return ""
    def background(self, t): return gok(t)
    def post(self, ch, col, ctx): pass
    def particles(self, t): return []
    def labels(self, t): return []
    def extra(self, t, ch, col, dist): pass

def sar(q, T): return q-T*np.round(q/T)
def rot(u, v, a): c, s = math.cos(a), math.sin(a); return c*u+s*v, -s*u+c*v
def birlestir(*L):
    d, m = L[0]
    for d2, m2 in L[1:]: d, m = U(d, m, d2, m2)
    return d, m

TAU = 2*math.pi
# ---------- eşapman: N dişli çark (yarıçap R), 3,5 diş aralığını kavrayan iki kollu bekçi
N_, R_ = 15, 2.0; ADIM = TAU/N_; FI = 1.75*ADIM; PIV = 2.95; GEN = 0.13
def vurus(t, T=1.0): return t/T                                   # salınım sayacı (tam sayı = orta nokta)
def aci(s): return GEN*math.sin(math.pi*s)                        # sarkaç/bekçi açısı
def cark_aci(s): n = math.floor(s); return (n+ease((s-n)/0.20))*ADIM/2
def halka(x, y, z, r0, r1, h): r = np.hypot(x, y); return np.maximum(np.maximum(r-r1, r0-r), np.abs(z)-h)
def disli(x, y, z, r, n, a, h=0.16, renk=29, kol=5):
    """a: saat yönünde dönüş"""
    q = np.hypot(x, y); an = np.arctan2(y, x)+a; d = np.maximum(q-r-0.075*np.sign(np.sin(an*n)), np.abs(z)-h)*0.7
    if kol: d = np.maximum(d, -np.maximum(np.maximum(q-r+0.32, 0.36-q), 0.13-np.abs(np.sin(an*kol/2))*q))
    m = np.where(q > r-0.15, 21, renk).astype(np.int32); m = np.where(np.abs(np.sin(an*kol/2 if kol else an)) < 0.07, 24, m).astype(np.int32); return U(d, m, cyl_z(x, y, z, 0.17, h+0.12), full(x, 25))
def kacis(x, y, z, a, r=R_):
    """kaçış çarkı: sivri dişler, dik yüz saat yönüne bakar"""
    q = np.hypot(x, y); an = np.arctan2(y, x)+a-(math.pi/2+FI)-ADIM/2; u = np.mod(an, ADIM); tip = r-(0.52)*np.clip(u/(0.62*ADIM), 0, 1); d = np.maximum(q-tip, np.abs(z)-0.15)*0.55
    d = np.maximum(d, -np.maximum(np.maximum(q-r+0.80, 0.40-q), 0.15-np.abs(np.sin(an*2.5))*q)*0.9); m = np.where(q > r-0.52, 21, 29).astype(np.int32); return U(d, m, cyl_z(x, y, z, 0.20, 0.30), full(x, 25))
def bekci(x, y, z, th, renk=20):
    """çarkın üstünde sallanan iki kollu parça; merkez (0, PIV)"""
    a, b = rot(x, y-PIV, th); X = np.abs(a); tx, ty = (R_-0.06)*math.sin(FI), (R_-0.06)*math.cos(FI)-PIV
    d = np.minimum(capsule(X, b, z*0.7, (0, 0, 0), (tx*1.02, ty+0.74, 0), 0.17), capsule(X, b, z*0.7, (tx*1.02, ty+0.74, 0), (tx+0.02, ty, 0), 0.115)); d, m = d, full(x, renk); return U(d, m, cyl_z(a, b, z, 0.24, 0.34), np.where(np.hypot(a, b) < 0.10, 25, 5).astype(np.int32))
def sarkac(x, y, z, th, py, boy, r=0.62, z0=0.0):
    a, b = rot(x, y-py, th); d, m = capsule(a, b, z-z0, (0, 0, 0), (0, -boy, 0), 0.075), full(x, 5); d2 = cyl_z(a, b+boy, z-z0, r, 0.16); q = np.hypot(a, b+boy); return U(d, m, d2, np.where(q > r-0.10, 21, 29).astype(np.int32))
def agirlik(x, y, z, yt, r=0.42, h=0.85, z0=0.0):
    Y = y-yt+h+0.25; d, m = cyl_z(x*0+np.hypot(x, z-z0), Y, x*0, 1e-9, h)*0+np.maximum(np.hypot(x, z-z0)-r*(1-0.10*np.clip(-Y, 0, 1)), np.abs(Y)-h), np.where(np.abs(np.abs(Y)-h*0.72) < 0.07, 24, 21).astype(np.int32); return U(d, m, capsule(x, y, z-z0, (0, yt, 0), (0, yt-0.3, 0), 0.10), full(x, 25))
def ip(x, y, z, y0, y1, z0=0.0): return np.maximum(np.hypot(x, z-z0)-0.055, np.maximum(y-y0, y1-y)), np.where(np.abs(sar(y, 0.24)) < 0.05, 24, 28).astype(np.int32)

# ---------- açılış: duvardaki saat
class S1(Scene):
    dur = 9.0
    def yw(self, t): return -1.7-1.5*t/self.dur
    def sdf(self, x, y, z, t):
        s = vurus(t); d, m = box(x, y-1.2, z, 1.75, 1.75, 0.75)-0.04, np.where((np.abs(sar(y, 0.6)) < 0.04), 24, 28).astype(np.int32)
        X = np.abs(x); d, m = U(d, m, np.maximum(np.abs(X*0.62+(y-4.35)*0.785)-0.14, np.maximum(np.abs(z)-1.05, X-2.35)), np.where(np.abs(sar(X, 0.55)) < 0.06, 24, 20).astype(np.int32)); d, m = U(d, m, np.maximum(np.maximum(X*0.62+(y-4.35)*0.785, 2.9-y), np.abs(z)-0.7), full(x, 28))
        q = np.hypot(x, y-1.2); an = np.arctan2(x, y-1.2); tk = (np.abs(sar(an, TAU/12))*q < 0.085) & (q > 1.10) & (q < 1.44); d, m = U(d, m, cyl_z(x, y-1.2, z-0.82, 1.68, 0.08), np.where(q > 1.52, 20, np.where(tk, 25, 32)).astype(np.int32))
        for a, L, w in ((-0.98, 0.80, 0.115), (0.95+t*0.012, 1.24, 0.085)): u, v = rot(x, y-1.2, -a); d, m = U(d, m, box(u, v-L/2+0.08, z-0.97, w, L/2+0.08, 0.03), full(x, 25))
        d2, m2 = sarkac(x, y, z, aci(s)*1.35, -0.4, 5.1, 0.72, 0.1); d, m = U(d, m, d2, m2)
        for X0, yt in ((-1.05, self.yw(t)), (1.05, -4.3+0.6*t/self.dur)): d2, m2 = ip(x-X0, y, z, -0.5, yt, 0.35); d, m = U(d, m, d2, m2); d2, m2 = agirlik(x-X0, y, z, yt, 0.36, 0.72, 0.35); d, m = U(d, m, d2, m2)
        return d, m
    def cam(self, t): u = ease(t/self.dur); a = 1.12+0.30*u; R = 16.2-0.8*u; return camera((R*math.cos(a), 1.6, R*math.sin(a)), (0, -2.3, 0), 1.62)
    def hud(self, t): return _t("pil: YOK   priz: YOK")
    def labels(self, t):
        k = t/self.dur
        if k < 0.30: return [(np.array([0.9, 1.9, 0.9]), _t("PİLSİZ SAAT"))]
        if k < 0.68: return [(np.array([-1.05, self.yw(t)-0.9, 0.8]), _t("AĞIRLIK İNER"))]
        return [(np.array([-1.05, self.yw(t)-0.9, 0.8]), _t("NEDEN DÜŞMÜYOR?"))]
    def extra(self, t, ch, col, dist): duvar(ch, col, dist)

# ---------- ip, makara ve dişliler
class S2(Scene):
    dur = 7.0; k = 0.8
    def a0(self, t): return cark_aci(vurus(t, 0.5))*1.6
    def yw(self, t): return -0.7-0.62*self.a0(t)*0.5
    def sdf(self, x, y, z, t):
        e = self.a0(t); a1 = e*0.42; x1, y1 = -1.25, 1.55
        d, m = disli(x-x1, y-y1, z, 1.75, 36, a1, 0.16, 29, 6); dd = np.maximum(np.hypot(x-x1, y-y1)-0.72-0.05*np.cos(z*22), np.abs(z-0.75)-0.55)*0.8; d, m = U(d, m, dd, np.where(np.abs(sar(z, 0.2)) < 0.035, 24, 28).astype(np.int32)); d, m = U(d, m, cyl_z(x-x1, y-y1, z-1.36, 0.92, 0.07), full(x, 22)); d, m = U(d, m, cyl_z(x-x1, y-y1, z-1.45, 0.18, 0.12), full(x, 25))
        yt = self.yw(t); d2, m2 = ip(x-x1+0.75, y, z, y1, yt, 0.8); d, m = U(d, m, d2, m2); d2, m2 = agirlik(x-x1+0.75, y, z, yt, 0.50, 0.95, 0.8); d, m = U(d, m, d2, m2)
        x2, y2 = x1+2.10*math.cos(0.55), y1+2.10*math.sin(0.55); a2 = -a1*36/8; d2, m2 = disli(x-x2, y-y2, z, 0.38, 8, a2, 0.2, 20, 0); d, m = U(d, m, d2, m2); d2, m2 = disli(x-x2, y-y2, z+0.5, 1.15, 26, a2, 0.14, 22, 5); d, m = U(d, m, d2, m2); d, m = U(d, m, cyl_z(x-x2, y-y2, z+0.25, 0.14, 0.5), full(x, 5))
        x3, y3 = x2-1.5*math.cos(1.25), y2+1.5*math.sin(1.25); d2, m2 = disli(x-x3, y-y3, z+0.5, 0.34, 8, -a2*26/8, 0.2, 20, 0); d, m = U(d, m, d2, m2); sc_ = 0.55; d2, m2 = kacis((x-x3)/sc_, (y-y3)/sc_, z+0.05, e*2, R_); d, m = U(d, m, d2*sc_, m2); d, m = U(d, m, cyl_z(x-x3, y-y3, z+0.2, 0.12, 0.5), full(x, 5)); return d, m
    def cam(self, t): u = ease(t/self.dur); a = 1.02+0.30*u; R = 13.8-0.8*u; return camera((R*math.cos(a), 3.4, R*math.sin(a)), (-0.3, -0.35, 0), 1.62)
    def hud(self, t): return _t("güç: YERÇEKİMİ")
    def labels(self, t):
        k = t/self.dur
        if k < 0.48: return [(np.array([-2.0, (self.yw(t)+1.55)/2, 0.9]), _t("AĞIRLIK İPİ ÇEKER"))]
        return [(np.array([1.0, 2.9, 0.2]), _t("DİŞLİLER DÖNER"))]
    def extra(self, t, ch, col, dist): duvar(ch, col, dist)

class Esap(Scene):
    k = 0.8; VT = 1.0; KAY = 0.55; maxd = 40
    def s(self, t): return vurus(t+self.KAY, self.VT)
    def sdf(self, x, y, z, t): s = self.s(t); return birlestir(kacis(x, y, z, cark_aci(s)), bekci(x, y, z, aci(s)))
    def extra(self, t, ch, col, dist): duvar(ch, col, dist)
def uc_kol(X, th): tx, ty = (R_-0.06)*math.sin(FI)*X, (R_-0.06)*math.cos(FI)-PIV; c, s = math.cos(th), math.sin(th); return np.array([c*tx-s*ty, PIV+s*tx+c*ty, 0.2])

# ---------- bekçi çarkı tutar
class S3(Esap):
    dur = 9.0; VT = 1.5
    def s(self, t): return 0.5 if t < 0.62*self.dur else 0.5+0.02*math.sin(t*3)
    def sdf(self, x, y, z, t):
        s = 0.5; g = 0.10*(1-ease((t-0.30*self.dur)/0.5)); a = cark_aci(s)-g-0.012*abs(math.sin(t*7))*(t > 0.36*self.dur); return birlestir(kacis(x, y, z, a), bekci(x, y, z, aci(s)))
    def cam(self, t): u = ease(t/self.dur); a = 1.20+0.28*u; R = 11.6-1.0*u; return camera((R*math.cos(a), 2.6, R*math.sin(a)), (0, -0.55, 0), 1.62)
    def hud(self, t): return _t("dişli: DURUYOR")
    def labels(self, t):
        if t/self.dur < 0.50: return [(np.array([0.0, PIV, 0.35]), _t("BEKÇİ"))]
        return [(uc_kol(-1, aci(0.5)), _t("DİŞİN ÖNÜNÜ KESER"))]

# ---------- sarkaç bekçiyi sallar: tik, tak
class S4(Esap):
    dur = 11.0; VT = 1.0
    def sdf(self, x, y, z, t): s = self.s(t); return birlestir(kacis(x, y, z, cark_aci(s)), bekci(x, y, z, aci(s)), sarkac(x, y, z, aci(s), PIV, 8.6, 0.85, -0.75), (capsule(x, y, z, (0, PIV, -0.75), (0, PIV, 0.3), 0.13), full(x, 5)))
    def cam(self, t): u = ease(t/self.dur); a = 1.24+0.26*u; R = 17.6-0.5*u; return camera((R*math.cos(a), 1.6, R*math.sin(a)), (0, -3.6, 0), 1.62)
    def hud(self, t): return _t("geçen diş: {n}").format(n=int(max(0, math.floor(self.s(t)))//2+1))
    def labels(self, t):
        s = self.s(t); th = aci(s); n = int(math.floor(s)); p = np.array([8.6*math.sin(th), PIV-8.6*math.cos(th), -0.5])
        if t < 0.24*self.dur: return [(p, _t("SARKAÇ"))]
        return [(uc_kol(-1 if n % 2 == 0 else 1, th), _t("TİK") if n % 2 == 0 else _t("TAK"))]

# ---------- çarkın küçük itişi (ağır çekim)
class S5(Esap):
    dur = 8.0; VT = 2.4; KAY = 1.5
    def sdf(self, x, y, z, t): s = self.s(t); return birlestir(kacis(x, y, z, cark_aci(s)), bekci(x, y, z, aci(s)), sarkac(x, y, z, aci(s), PIV, 9, 0.9, -0.75))
    def cam(self, t): u = ease(t/self.dur); return camera((3.2-2.0*u, 3.0, 9.6), (0.0, 0.1, 0), 1.62)
    def particles(self, t):
        s = self.s(t); f = s-math.floor(s); X = -1 if int(math.floor(s)) % 2 else 1
        if f > 0.42: return []
        p = uc_kol(X, aci(s)); rg = np.random.default_rng(3); n = 46; q = (rg.uniform(0, 1, n)+f*3) % 1.0; w = rg.uniform(-0.16, 0.16, n); P = np.stack([p[0]-0.55*X*0+X*0.0+-0.75+0.85*q, p[1]+0.10+w+0.35*q*(1 if X < 0 else -0.6), np.full(n, 0.55)], 1); return [(P, np.full(n, ord('>')), np.array([0.88, 0.22, 0.12]))]
    def hud(self, t): return _t("ağır çekim   her geçişte: BİR İTİŞ")
    def labels(self, t):
        s = self.s(t); X = -1 if int(math.floor(s)) % 2 else 1
        if t/self.dur < 0.55: return [(uc_kol(X, aci(s)), _t("KÜÇÜK İTİŞ"))]
        return [(np.array([0.0, PIV, 0.4]), _t("SARKAÇ DURMAZ"))]

# ---------- boy hızı belirler + kapanış
class S6(Scene):
    dur = 17.0; BM = 5.0                                            # 1 m = 5 birim
    def boy2(self, t): k = t/self.dur; return self.BM*(1-0.50*ease((k-0.50)/0.16))
    def faz2(self, t):
        if not hasattr(self, '_f') or self._d != self.dur: u = np.arange(0, self.dur+0.1, 0.01); self._u = u; self._f = np.cumsum(np.sqrt(self.BM/np.array([self.boy2(q) for q in u])))*0.01; self._d = self.dur
        return float(np.interp(t, self._u, self._f))
    def sdf(self, x, y, z, t):
        py = 3.6; d, m = box(x, y-py-0.32, z+0.1, 3.6, 0.22, 0.5)-0.03, np.where(np.abs(sar(x, 0.9)) < 0.04, 24, 28).astype(np.int32)
        for X0, s, b in ((-1.75, t+0.5, self.BM), (1.75, self.faz2(t)+0.5, self.boy2(t))):
            X = x-X0; th = 0.20*math.sin(math.pi*s); d2, m2 = sarkac(X, y, z, th, py, b, 0.66, 0.0); d, m = U(d, m, d2, m2); a, q = rot(X, y-py, th); d, m = U(d, m, cyl_z(a*0+np.hypot(a, z), q+b+0.86, a*0, 0.0, 0.1)*0+np.maximum(np.hypot(a, z)-0.17, np.abs(q+b+0.84)-0.10), full(x, 20)); d, m = U(d, m, cyl_z(X, y-py, z, 0.16, 0.3), full(x, 25))
        d, m = U(d, m, box(x+3.55, y-py+self.BM/2, z, 0.13, self.BM/2, 0.05), np.where(np.abs(sar(y-py, 0.5)) < 0.06, 25, 21).astype(np.int32)); return d, m
    def cam(self, t): u = ease(t/self.dur); a = 1.26+0.26*u; R = 16.6; return camera((R*math.cos(a), 2.4, R*math.sin(a)), (0, -1.0, 0), 1.62)
    def hud(self, t): k = t/self.dur; return _t("kısa sarkaç  =  HIZLI SAAT") if k > 0.5 else _t("1 metre  =  yaklaşık 1 SANİYE")
    def labels(self, t):
        if t > self.dur-3.6: return []
        k = t/self.dur; b = self.boy2(t)
        if k < 0.50: return [(np.array([-3.5, 1.1, 0.1]), _t("YAKLAŞIK 1 METRE"))]
        return [(np.array([1.75+b*0.20*math.sin(math.pi*(self.faz2(t)+0.5)), 3.6-b*0.98, 0.2]), _t("KISALDI, HIZLANDI"))]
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
