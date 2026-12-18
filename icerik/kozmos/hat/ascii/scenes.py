# Kozmos Lab ASCII: "Bir baraj elektriği nasıl üretir?" sahneleri
import numpy as np, math
from engine import *

def full(x, m): return np.full(x.shape, m, np.int32)
def frac(v): return v - np.floor(v)

class Scene:
    maxd = 60.0; steps = 110; k = 0.85; fog = 0.02; amb = 0.28
    light = np.array([0.5, 0.8, 0.4])
    def background(self, t): return np.zeros((N, 3))
    def post(self, ch, col, ctx): pass
    def particles(self, t): return []
    def labels(self, t): return []
    def extra(self, t, ch, col, dist): pass

# ortak baraj gövdesi (memba yüzü z=0 dik, mansap yüzü eğimli)
DAM_H = 5.2
def dam_sdf(x, y, z):
    return np.maximum.reduce([np.abs(x) - 7.5, -z, y - DAM_H, -(y + 2),
                              (z - (0.7 + (DAM_H - y) * 0.42)) / 1.087])

# ---------------------------------------------------------------- 1. dış görünüş
class S1(Scene):
    dur = 7.0; fog = 0.035; amb = 0.3
    light = np.array([0.6, 0.75, 0.55])
    def sdf(self, x, y, z, t):
        ax = np.abs(x)
        d = y - 0.08*np.sin(x*0.9)*np.sin(z*0.7); m = full(x, 4)
        wall = (7.0 + 0.35*np.sin(z*0.8 + y*1.1) + 0.2*np.sin(y*2.3)) - ax
        wall = np.maximum(wall, y - 8.0 - 0.6*np.sin(z*0.4))
        d, m = U(d, m, wall, full(x, 2))
        d, m = U(d, m, dam_sdf(x, y, z), full(x, 1))
        d, m = U(d, m, np.maximum(y - 4.75, z + 0.02), full(x, 3))
        riv = np.maximum.reduce([y - 0.12, np.abs(x + 1.0) - 2.0, 4.0 - z])
        d, m = U(d, m, riv, full(x, 3))
        d, m = U(d, m, box(x - 4.2, y - 0.75, z - 3.9, 1.7, 0.75, 0.9), full(x, 10))
        return d, m
    def cam(self, t):
        a = 0.22 - 0.035 * t
        rr = 21.0 - 0.6 * t
        return camera((-1 + rr*math.sin(a), 10.5 - 0.3*t, 2 + rr*math.cos(a)), (-1.2, 1.2, 0.5), 1.75)
    def post(self, ch, col, ctx):
        idx, P, m = ctx['idx'], ctx['P'], ctx['mat']
        s = m == 1
        jy = frac(P[s, 1] * 1.6) < 0.12
        jx = frac(P[s, 0] * 0.55 + np.floor(P[s, 1]*1.6)*0.5) < 0.05
        j = jy | jx
        ch[idx[s][j]] = np.where(jy[j], ord('_'), ord('|'))
        col[idx[s][j]] *= 0.55
        s = m == 10
        win = (frac(P[s, 0]*1.2) < 0.4) & (np.abs(P[s, 1] - 0.9) < 0.2)
        ch[idx[s][win]] = ord('#'); col[idx[s][win]] = np.array([1.0, 0.8, 0.4])
    def background(self, t): return sky_bg(t)
    def particles(self, t):
        rng = np.random.default_rng(1)
        n = 1400
        s0 = rng.random(n); xs = rng.uniform(-2.6, 0.6, n); j = rng.random(n)
        u = frac(s0 + t * 0.45)
        y = DAM_H - u * (DAM_H + 0.1)
        z = 0.7 + (DAM_H - y) * 0.42 + 0.12 + 0.12*j
        P1 = np.stack([xs + 0.05*np.sin(t*3 + j*9), y, z], 1)
        c1 = np.where(u > 0.6, ord('|'), np.where(j > 0.5, ord(':'), ord("'")))
        k1 = np.array([0.75, 0.9, 1.0])[None] * (0.6 + 0.4*j[:, None])
        # dipte köpük ve sıçrama
        m = 700
        s1 = rng.random(m); ang = rng.uniform(0, 2*np.pi, m); sp = rng.uniform(0.3, 1.0, m)
        life = frac(s1 + t * 0.9)
        cx = rng.uniform(-2.6, 0.6, m)
        P2 = np.stack([cx + np.cos(ang)*sp*life*1.5,
                       0.1 + 2.2*sp*life - 3.0*life**2,
                       3.0 + np.abs(np.sin(ang))*sp*life*2.5], 1)
        c2 = np.where(life < 0.3, ord('*'), np.where(life < 0.65, ord('o'), ord('.')))
        k2 = np.array([0.92, 0.97, 1.0])[None] * (1.0 - 0.6*life[:, None])
        return [(P1, c1, k1), (P2, c2, k2)]
    def extra(self, t, ch, col, dist): stars(t, ch, col, dist)

# ---------------------------------------------------------------- 2. kesit
PA = (0.0, 3.5, -0.05); PB = (0.0, 0.55, 3.55)
class S2(Scene):
    dur = 8.0; fog = 0.012; amb = 0.3
    light = np.array([0.9, 0.5, 0.25])
    def sdf(self, x, y, z, t):
        d = y + 0.0; m = full(x, 11)                       # zemin (kesitte toprak)
        dam = dam_sdf(x, y, z)
        pipe = capsule(x, y, z, PA, PB, 0.32)
        ph = box(x, y - 0.95, z - 4.3, 3.0, 0.95, 1.1)
        dam_ph = np.minimum(dam, ph)
        cav = -pipe
        dd = np.maximum(dam_ph, cav)
        mm = np.where(cav > dam_ph, 9, np.where(ph < dam, 10, 1))
        d, m = U(d, m, dd, mm)
        d, m = U(d, m, np.maximum(y - 4.75, z + 0.02), full(x, 3))
        d, m = U(d, m, np.maximum(y - 0.3, 5.4 - z), full(x, 3))
        d, m = U(d, m, cyl_y(x, y - 0.55, z - 3.85, 0.5, 0.25), full(x, 5))          # türbin
        d, m = U(d, m, cyl_y(x, y - 1.35, z - 3.85, 0.6, 0.3), full(x, 6))           # jeneratör
        d, m = U(d, m, cyl_y(x, y - 0.95, z - 3.85, 0.1, 0.2), full(x, 5))
        d = np.maximum(d, x)                                                          # kesit düzlemi
        return d, m
    def cam(self, t):
        return camera((12.5, 3.2 + 0.05*t, 1.6 - 0.06*t), (0, 0.8, 1.45), 1.85)
    def background(self, t): return sky_bg(t, (0.02, 0.03, 0.10), (0.10, 0.06, 0.16))
    def post(self, ch, col, ctx):
        idx, P, m = ctx['idx'], ctx['P'], ctx['mat']
        sec = P[:, 0] > -0.02
        r, c = ROW[idx], COL[idx]
        # beton kesiti: teknik çizim taraması
        s = sec & (m == 1)
        hk = (r[s] + c[s]) % 4 == 0
        ch[idx[s]] = np.where(hk, ord('\\'), ord('.'))
        col[idx[s]] = np.array([0.82, 0.82, 0.78])[None] * np.where(hk[:, None], 0.75, 0.4)
        s = sec & (m == 11)
        h = hash1(r[s].astype(float), c[s].astype(float))
        ch[idx[s]] = ords(".,:;%")[(h*5).astype(int)]
        col[idx[s]] = np.array([0.55, 0.42, 0.30])[None] * (0.5 + 0.5*h[:, None])
        s = sec & (m == 3)
        wv = 0.5 + 0.5*np.sin(c[s]*0.6 + r[s]*0.25 - ctx['t']*3)
        ch[idx[s]] = np.where(wv > 0.7, ord('~'), np.where(wv > 0.35, ord('-'), ord('.')))
        col[idx[s]] = np.array([0.30, 0.62, 1.0])[None] * (0.45 + 0.55*wv[:, None])
        s = sec & (m == 10)
        ch[idx[s]] = np.where((r[s] + 2*c[s]) % 4 == 0, ord('\\'), ord('.'))
        col[idx[s]] = np.array([0.6, 0.65, 0.8])[None] * 0.7
    def particles(self, t):
        rng = np.random.default_rng(2)
        n = 900
        s0 = rng.random(n); j1 = rng.uniform(-1, 1, n)
        u = frac(s0 + t * 0.32)
        s = u ** 1.6                                  # aşağı indikçe hızlanır
        A, B = np.array(PA), np.array(PB)
        dirv = (B - A) / np.linalg.norm(B - A); perp = np.array([0, dirv[2], -dirv[1]])
        P1 = A[None] + (B - A)[None] * s[:, None] + perp[None] * (j1 * 0.24)[:, None]
        P1[:, 0] = 0.08
        c1 = np.where(s > 0.55, ord('/'), np.where(s > 0.25, ord('~'), ord('o')))
        k1 = np.array([0.6, 0.9, 1.0])[None] * (0.75 + 0.25*s[:, None])
        # türbinden çıkış, nehre
        m = 400
        u2 = frac(rng.random(m) + t * 0.6)
        P2 = np.stack([np.full(m, 0.08), 0.3 + rng.uniform(-0.12, 0.12, m) + 0.05*np.sin(u2*20), 3.9 + u2 * 4.0], 1)
        c2 = np.where(rng.random(m) > 0.5, ord('-'), ord('~'))
        k2 = np.array([0.5, 0.8, 1.0])[None] * (1 - 0.5*u2[:, None])
        # türbinde dönen işaret
        a = t * 9
        P3 = np.array([[0.1, 0.55, 3.85]])
        c3 = np.array([ords("|/-\\")[int(a) % 4]])
        k3 = np.array([[1.0, 0.95, 0.6]])
        # kıvılcım: jeneratörden yukarı
        q = 60
        u4 = frac(rng.random(q) + t * 0.8)
        P4 = np.stack([np.full(q, 0.1), 1.6 + u4 * 2.6, 3.85 + rng.uniform(-0.4, 0.4, q) * (1 - u4)], 1)
        c4 = np.where(rng.random(q) > 0.5, ord('+'), ord('*'))
        k4 = np.array([1.0, 0.85, 0.3])[None] * (1 - 0.7*u4[:, None])
        return [(P1, c1, k1), (P2, c2, k2), (P3, c3, k3), (P4, c4, k4)]
    def labels(self, t):
        return [((0.1, 3.6, -1.6), "REZERVUAR"), ((0.1, 2.1, 1.55), "CEBRİ BORU"),
                ((0.1, 0.55, 3.85), "TÜRBİN"), ((0.1, 1.45, 3.85), "JENERATÖR")]

# ---------------------------------------------------------------- 3. türbin
class S3(Scene):
    dur = 8.0; fog = 0.03; amb = 0.1; k = 0.6; steps = 130
    light = np.array([0.9, 0.6, 0.2])
    NB = 9
    def sdf(self, x, y, z, t):
        w = t * 2.4
        rx, rz = rot_y(x, z, w)
        r = np.sqrt(rx*rx + rz*rz); a = np.arctan2(rz, rx)
        sec = 2*np.pi / self.NB
        a2 = a - 0.45*(r - 0.5) + 0.35*y
        a2 = np.mod(a2 + sec/2, sec) - sec/2
        qx, qz = r*np.cos(a2), r*np.sin(a2)
        blade = box(qx - 1.2, y, qz, 0.72, 0.55, 0.06)
        d, m = blade, full(x, 5)
        hub = cyl_y(x, y + 0.1*y, z, 0.55 - 0.15*y, 0.62)
        d, m = U(d, m, hub, full(x, 5))
        band = np.maximum(np.abs(np.sqrt(x*x + z*z) - 1.88) - 0.07, np.abs(y + 0.55) - 0.14)
        d, m = U(d, m, band, full(x, 5))
        d, m = U(d, m, cyl_y(x, y - 3.0, z, 0.26, 2.4), full(x, 13))
        # cıvata halkası (dönen işaretler)
        bolt = np.maximum(np.abs(np.sqrt(x*x + z*z) - 0.42) - 0.05, np.abs(y - 0.66) - 0.05)
        d, m = U(d, m, bolt, full(x, 6))
        return d, m
    def cam(self, t):
        a = 0.5 + 0.06 * t
        rr = 9.0 - 0.25*t
        return camera((rr*math.cos(a), 2.0 - 0.05*t, rr*math.sin(a)), (0, -1.6, 0), 1.8)
    def background(self, t):
        bg = np.zeros((N, 3)); bg[:] = np.array([0.0, 0.01, 0.03]); return bg
    def particles(self, t):
        rng = np.random.default_rng(3)
        n = 1800
        s0 = rng.random(n); th0 = rng.uniform(0, 2*np.pi, n); yj = rng.uniform(-0.45, 0.45, n)
        u = frac(s0 + t * 0.28)
        r = np.where(u < 0.7, 3.8 - 2.2*u/0.7, 1.6 - 1.3*(u - 0.7)/0.3)
        th = th0 + u * 6.5 + t * 0.2
        y = np.where(u < 0.7, yj, yj*(1 - (u-0.7)/0.3) - (u - 0.7) * 9)
        P = np.stack([r*np.cos(th), y, r*np.sin(th)], 1)
        c = np.where(u < 0.35, ord('~'), np.where(u < 0.7, ord('-'), ord('.')))
        k = np.array([0.4, 0.78, 1.0])[None] * (0.45 + 0.55*np.sin(np.pi*u)[:, None])
        return [(P, c, k)]

# ---------------------------------------------------------------- 4. jeneratör
class S4(Scene):
    dur = 8.0; fog = 0.03; amb = 0.22; k = 0.7; steps = 120
    light = np.array([0.3, 0.9, 0.6])
    NP = 12; NC = 24
    def w(self, t): return t * 1.6
    def sdf(self, x, y, z, t):
        r = np.sqrt(x*x + z*z); a = np.arctan2(z, x)
        cut = z - 0.5                                     # ön kısım kesik
        stator = np.maximum(np.maximum(np.abs(r - 2.3) - 0.22, np.abs(y) - 0.75), cut)
        d, m = stator, full(x, 13)
        sc = 2*np.pi / self.NC
        ac = np.mod(a + sc/2, sc) - sc/2
        coil = box(r*np.cos(ac) - 1.98, y, r*np.sin(ac), 0.1, 0.62, 0.11)
        coil = np.maximum(coil, cut)
        d, m = U(d, m, coil, full(x, 6))
        w = self.w(t)
        rx, rz = rot_y(x, z, w)
        ra = np.arctan2(rz, rx)
        sp = 2*np.pi / self.NP
        k = np.floor((ra + sp/2) / sp)
        ap = ra - k*sp
        pole = box(r*np.cos(ap) - 1.62, y, r*np.sin(ap), 0.16, 0.58, 0.26)
        d, m = U(d, m, pole, np.where(np.mod(k, 2) == 0, 7, 8).astype(np.int32))
        core = cyl_y(x, y, z, 1.45, 0.6)
        d, m = U(d, m, core, full(x, 13))
        d, m = U(d, m, cyl_y(x, y, z, 0.3, 4.0), full(x, 5))
        # üç faz kablosu
        for i, px in enumerate((-0.7, 0.0, 0.7)):
            cb = capsule(x, y, z, (px, 0.75, -2.3), (px, 3.6, -2.3), 0.07)
            d, m = U(d, m, cb, full(x, 6))
        return d, m
    def cam(self, t):
        a = 1.15 + 0.05*t
        return camera((8.6*math.cos(a), 5.0 - 0.1*t, 8.6*math.sin(a)), (0, 0.6, -0.4), 1.8)
    def background(self, t):
        bg = np.zeros((N, 3)); bg[:] = np.array([0.01, 0.01, 0.03]); return bg
    def post(self, ch, col, ctx):
        idx, P, m = ctx['idx'], ctx['P'], ctx['mat']
        s = m == 6
        a = np.arctan2(P[s, 2], P[s, 0])
        g = (0.5 + 0.5*np.cos(self.NP * (a - self.w(ctx['t'])))) ** 6
        col[idx[s]] = np.clip(col[idx[s]] * (0.6 + 0.4*g[:, None]) + np.array([1.0, 0.9, 0.3])[None] * g[:, None] * 0.8, 0, 1)
        hot = g > 0.6
        ch[idx[s][hot]] = ord('#')
    def particles(self, t):
        rng = np.random.default_rng(4)
        out = []
        for px in (-0.7, 0.0, 0.7):
            n = 40
            u = frac(rng.random(n) + t * 0.7)
            P = np.stack([np.full(n, px) + 0.1, 0.8 + u * 2.8, np.full(n, -2.2)], 1)
            c = np.where(rng.random(n) > 0.5, ord('+'), ord('*'))
            k = np.array([1.0, 0.9, 0.35])[None] * (0.6 + 0.4*rng.random(n)[:, None])
            out.append((P, c, k))
        # sargı aralığında kıvılcımlar
        q = 120
        th = rng.uniform(0, 2*np.pi, q)
        life = frac(rng.random(q) + t * 1.7)
        rr = 1.85 + 0.1*life
        P = np.stack([rr*np.cos(th), rng.uniform(-0.6, 0.6, q), rr*np.sin(th)], 1)
        g = (0.5 + 0.5*np.cos(self.NP*(th - self.w(t)))) ** 6
        keep = (g > 0.5) & (P[:, 2] < 0.5)
        out.append((P[keep], np.full(keep.sum(), ord("'")), np.tile([1.0, 0.95, 0.6], (keep.sum(), 1))))
        return out
    def labels(self, t):
        return [((0.0, 0.0, -1.62), "MIKNATIS (N/S)"), ((2.3, 0.4, -0.6), "BAKIR SARGI")]

# ---------------------------------------------------------------- 5. iletim hattı ve şehir
TS = 16.0
ARMS = [(-2.6, 6.5), (2.6, 6.5), (-1.9, 5.2), (1.9, 5.2)]
class S5(Scene):
    dur = 7.0; fog = 0.022; amb = 0.3; maxd = 120; k = 0.7; steps = 140
    light = np.array([-0.5, 0.6, 0.5])
    def sdf(self, x, y, z, t):
        d = y - 0.06*np.sin(x*1.3 + z*0.4); m = full(x, 4)
        zz = np.mod(z + TS/2, TS) - TS/2
        lim = np.maximum(-z - 52, z - 2)
        tw = 1e9
        for sx in (-1, 1):
            for sz in (-1, 1):
                tw = np.minimum(tw, capsule(x, y, zz, (sx*1.3, 0, sz*1.3), (sx*0.3, 7.0, sz*0.3), 0.17))
        tw = np.minimum(tw, box(x, y - 6.5, zz, 2.7, 0.14, 0.18))
        tw = np.minimum(tw, box(x, y - 5.2, zz, 2.0, 0.14, 0.18))
        tw = np.minimum(tw, capsule(x, y, zz, (-1.0, 2.5, 0), (1.0, 4.5, 0), 0.11))
        tw = np.minimum(tw, capsule(x, y, zz, (1.0, 2.5, 0), (-1.0, 4.5, 0), 0.11))
        tw = np.maximum(tw, lim)
        d, m = U(d, m, tw, full(x, 12))
        # şehir
        cx = np.floor(x / 3.2); cz = np.floor(z / 3.2)
        hh = 1.5 + 7.0 * hash1(cx, cz, 1.0) * np.exp(-np.abs(x)*0.04)
        lx = x - (cx + 0.5)*3.2; lz = z - (cz + 0.5)*3.2
        b = box(lx, y - hh/2, lz, 1.15, hh/2, 1.15)
        b = np.maximum(b, np.maximum(np.maximum(-z - 95, z + 62), np.abs(x) - 28))
        d, m = U(d, m, b * 0.8, full(x, 10))
        return d, m
    def cam(self, t):
        return camera((3.4, 3.0 + 0.15*t, 7.5 - 1.3*t), (-0.5, 4.6, -30), 1.7)
    def background(self, t): return sky_bg(t, (0.02, 0.03, 0.12), (0.32, 0.14, 0.26))
    def post(self, ch, col, ctx):
        idx, P, m = ctx['idx'], ctx['P'], ctx['mat']
        s = m == 10
        r, c = ROW[idx[s]], COL[idx[s]]
        win = hash1(np.floor(P[s, 0]*2.5), np.floor(P[s, 1]*2.2), np.floor(P[s, 2]*2.5)) > 0.55
        lit = win & (hash1(np.floor(P[s, 1]*2.2), np.floor(ctx['t']*1.5)) > 0.15)
        ch[idx[s]] = np.where(lit, ord('#'), np.where(win, ord(':'), ord('.')))
        col[idx[s]] = np.where(lit[:, None], np.array([1.0, 0.82, 0.4])[None], np.array([0.25, 0.3, 0.45])[None])
        s = m == 12
        ch[idx[s]] = np.where((ROW[idx[s]] + COL[idx[s]]) % 2 == 0, ord('X'), ord('+'))
    def particles(self, t):
        out = []
        s = np.linspace(0, 1, 70)
        for k, (ax, ay) in enumerate(ARMS):
            for i in range(4):
                z0 = -i * TS; z1 = z0 - TS
                if i == 3: z1 = -62
                zz = z0 + (z1 - z0) * s
                yy = ay - 0.05 - 1.3 * 4 * s * (1 - s)
                P = np.stack([np.full_like(s, ax), yy, zz], 1)
                ph = frac(t * 0.55 + k * 0.23)
                g = np.exp(-((frac(s*0.25 + i*0.25) - ph) * 30) ** 2)
                c = np.where(g > 0.5, ord('*'), ord('-'))
                kk = np.array([0.55, 0.6, 0.7])[None] * (1 - g[:, None]) + np.array([1.0, 0.9, 0.35])[None] * g[:, None]
                out.append((P, c, kk))
        return out
    def extra(self, t, ch, col, dist): stars(t, ch, col, dist, 0.45)
    def labels(self, t): return [((0.0, 6.6, 0.0), "380 kV HAT")]

# ---------------------------------------------------------------- 6. kapanış
class S6(Scene):
    dur = 5.0
    def sdf(self, x, y, z, t): return np.full(x.shape, 1e3), full(x, 1)
    def cam(self, t): return camera((0, 0, 10), (0, 0, 0))
    def background(self, t):
        bg = np.zeros((N, 3)); bg[:] = np.array([0.0, 0.01, 0.04]); return bg
    def extra(self, t, ch, col, dist):
        msk = LOGO_MASK
        s = msk
        wv = 0.5 + 0.5*np.sin(COL[s]*0.25 - ROW[s]*0.12 + t*3)
        h = hash1(ROW[s].astype(float), COL[s].astype(float), math.floor(t*6))
        ch[s] = ords("@#%&$8")[(h*6).astype(int)]
        col[s] = np.array([0.3, 0.75, 1.0])[None]*(1 - wv[:, None]) + np.array([0.95, 0.98, 1.0])[None]*wv[:, None]
        # açılış: sütun sütun belir
        reveal = COL > (t / 1.2) * COLS
        ch[s & reveal] = 32
        # su damlaları
        q = hash1(COL.astype(float), 2.0)
        yy = frac(q*7 + t*0.35*(0.5 + q)) * ROWS
        drop = (np.abs(ROW - yy) < 1) & (q > 0.8) & ~msk
        ch[drop] = ord("'"); col[drop] = np.array([0.4, 0.7, 1.0])

def _logo():
    from PIL import Image, ImageDraw, ImageFont
    im = Image.new('L', (COLS, ROWS), 0)
    f = ImageFont.truetype(SANS_B, 200)
    for txt, yy, wcells in (("KOZMOS", 24, 74), ("LAB", 41, 40)):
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

SCENES = [S1(), S2(), S3(), S4(), S5(), S6()]
