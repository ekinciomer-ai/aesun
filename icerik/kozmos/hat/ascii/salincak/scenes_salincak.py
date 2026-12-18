import sys as _sy, os as _oo; _sy.path.insert(0, _oo.path.join(_oo.path.dirname(_oo.path.abspath(__file__)), '..', 'ortak'))
from dil import t as _t, yukle; t = _t; yukle(_oo.path.join(_oo.path.dirname(_oo.path.abspath(__file__)), 'ceviri_en.json'))
# Kozmos Lab ASCII (açık tema): "Salıncaklı kule dönünce koltuklar neden dışarı açılır?"
import numpy as np, math
from engine import *

def full(x, m): return np.full(x.shape, m, np.int32)
def frac(v): return v - np.floor(v)

NC = 12           # koltuk sayısı
RC = 2.3          # taç kenarındaki askı yarıçapı
LC = 3.3          # zincir boyu
YT = 8.4          # askı yüksekliği
GY = -0.05        # zemin
G = 9.81
W0 = 1.25         # tam hız (rad/sn)

def omega(t, ramp=None):
    if ramp is None: return W0
    return W0 * min(1.0, max(0.0, t / ramp))

def theta_of(w):
    # tan(th) = w^2 (RC + LC sin th) / g  -> sabit nokta
    th = 0.3
    for _ in range(40): th = math.atan(w*w*(RC + LC*math.sin(th)) / G)
    return th

TH0 = theta_of(W0)

class Ride:
    """Dönüş açısı ve hızı; sahneler kendi ramp/ölçek değerlerini verir."""
    def __init__(self, ramp=None, wmul=1.0): self.ramp, self.wmul = ramp, wmul
    def w(self, t): return omega(t, self.ramp) * self.wmul
    def ang(self, t):
        if self.ramp is None: return self.w(t) * t
        r = self.ramp
        if t < r: return W0 * self.wmul * t * t / (2*r)
        return W0 * self.wmul * (r/2 + (t - r))
    def th(self, t): return theta_of(self.w(t))

def sky(t):
    k = (ROW / ROWS)[:, None]
    top = np.array([0.80, 0.89, 0.97]); bot = np.array([0.99, 0.95, 0.87])
    return top[None] * (1 - k) + bot[None] * k

def seat_world(k, t, ride, dy=0.0):
    a = ride.ang(t) + k * 2*np.pi/NC
    th = ride.th(t)
    r = RC + LC*math.sin(th)
    return np.array([r*math.cos(a), YT - LC*math.cos(th) + dy, r*math.sin(a)])

def ride_sdf(x, y, z, t, ride, riders=True, roof=True):
    a0 = ride.ang(t); th = ride.th(t)
    lr = np.sqrt(x*x + z*z)
    a = np.arctan2(z, x) - a0
    sec = 2*np.pi/NC
    k = np.floor((a + sec/2) / sec)
    al = a - k*sec
    kk = np.mod(k, NC)
    ca, sa = np.cos(al), np.sin(al)
    lx = lr*ca - RC; lt = lr*sa
    # zemin + platform + çit
    d, m = y - GY, full(x, 27)
    d, m = U(d, m, cyl_y(x, y - 0.12, z, 7.2, 0.12), full(x, 26))
    fence = np.maximum(np.abs(lr - 7.0) - 0.04, np.abs(y - 0.55) - 0.32)
    d, m = U(d, m, fence, full(x, 12))
    # kule gövdesi
    d, m = U(d, m, cyl_y(x, y - 4.6, z, 0.42, 4.6), full(x, 24))
    d, m = U(d, m, cyl_y(x, y - 0.35, z, 0.9, 0.35), full(x, 13))
    # motor kutusu (tepede, sabit)
    d, m = U(d, m, cyl_y(x, y - 9.55, z, 0.55, 0.35), full(x, 13))
    # dönen taç: disk + kollar
    d, m = U(d, m, cyl_y(x, y - YT - 0.05, z, RC + 0.15, 0.09), full(x, 29))
    arm = np.maximum(np.abs(lt) - 0.06, np.maximum(np.abs(y - YT - 0.25) - 0.06, lr - RC - 0.1))
    d, m = U(d, m, arm, full(x, 12))
    if roof:
        cone = (lr/(RC + 0.35) + (y - (YT + 0.25))/1.1 - 1) * 0.75
        rf = np.maximum(cone, (YT + 0.25) - y)
        d, m = U(d, m, rf, full(x, 30))
    # zincirler (iki kol, koltuk genişliği kadar aralık)
    ex, ey = LC*math.sin(th), -LC*math.cos(th)
    py = y - YT
    for side in (-0.28, 0.28):
        q = lt - side
        hh = np.clip((lx*ex + py*ey) / (LC*LC), 0, 1)
        ch = np.sqrt((lx - ex*hh)**2 + (py - ey*hh)**2 + q*q) - 0.035
        d, m = U(d, m, ch, full(x, 12))
    # koltuk: zincir ucunda, zincire dik oturan küçük kova
    sx, sy = lx - ex, py - ey
    cs, sn = math.cos(th), math.sin(th)
    ux = sx*cs + sy*sn; uy = -sx*sn + sy*cs   # koltuk yerel ekseni (zincire göre)
    seat = box(lt, uy + 0.05, ux, 0.34, 0.07, 0.26)
    back = box(lt, uy - 0.25, ux + 0.24, 0.34, 0.3, 0.05)
    sm = (20 + np.mod(kk, 4)).astype(np.int32)
    sb = np.minimum(seat, back)
    s = sb < d; d = np.where(s, sb, d); m = np.where(s, sm, m)
    if riders:
        occ = np.mod(kk * 7, 3) != 0           # bazı koltuklar boş
        head = np.sqrt(lt*lt + (uy + 0.62)**2 + (ux - 0.05)**2) - 0.15
        body = capsule(lt, uy, ux, (0, -0.15, 0.08), (0, -0.45, 0.08), 0.14)
        pb = np.where(occ, np.minimum(head, body), 1e3)
        d, m = U(d, m, pb, full(x, 23))
    return d, m

class Scene:
    maxd = 70.0; steps = 110; k = 0.8; fog = 0.0; amb = 0.35
    light = np.array([0.5, 0.8, 0.55])
    light_theme = True
    ride = Ride(); riders = True; roof = True
    def sdf(self, x, y, z, t): return ride_sdf(x, y, z, t, self.ride, self.riders, self.roof)
    def background(self, t): return sky(t)
    def post(self, ch, col, ctx):
        idx, P, m, t = ctx['idx'], ctx['P'], ctx['mat'], ctx['t']
        s = m == 30
        if s.any():
            ang = np.arctan2(P[s, 2], P[s, 0]) - self.ride.ang(t)
            red = np.sin(ang * 12) > 0
            col[idx[s][red]] = np.array([0.88, 0.30, 0.28])
        s = m == 24
        if s.any():
            tw = frac(P[s, 1] * 1.6) < 0.18
            ch[idx[s][tw]] = ord('=')
        s = m == 12
        if s.any():
            lk = frac((P[s, 1]) * 6) < 0.5
            ch[idx[s][lk]] = ord('o')
    def particles(self, t):
        n = 48
        a = np.arange(n) * 2*np.pi/n + self.ride.ang(t)
        P = np.stack([(RC + 0.18)*np.cos(a), np.full(n, YT - 0.02), (RC + 0.18)*np.sin(a)], 1)
        on = ((np.arange(n) + int(t * 6)) % 3) == 0
        c = np.where(on, ord('*'), ord('o'))
        k = np.where(on[:, None], np.array([0.95, 0.45, 0.20])[None], np.array([0.85, 0.65, 0.25])[None])
        return [(P, c, k)]
    def labels(self, t): return []
    def extra(self, t, ch, col, dist): clouds(t, ch, col, dist)

def clouds(t, ch, col, dist):
    empty = ~np.isfinite(dist) & (ch == 32)
    x = COL / COLS; y = ROW / ROWS
    v = (np.sin((x*3.1 + t*0.02)*6.28 + np.sin(y*9)) * np.sin(y*14 + 0.5) +
         0.6*np.sin((x*7.3 - t*0.03)*6.28 + y*21))
    cl = empty & (v > 0.75) & (y < 0.5)
    h = hash1(ROW.astype(float), COL.astype(float))
    ch[cl] = np.where(h[cl] < 0.5, ord('~'), ord('-'))
    col[cl] = np.array([0.66, 0.74, 0.86])

class S1(Scene):  # açılış: kule yavaşça hızlanır, koltuklar açılır
    dur = 8.0
    ride = Ride(ramp=6.0)
    def cam(self, t):
        a = 0.4 + 0.04*t
        dd = 17.5 - 0.3*t
        return camera((dd*math.sin(a), 4.2, dd*math.cos(a)), (0, 5.2, 0), 1.75)

class S2(Scene):  # motor ve taç
    dur = 12.0
    roof = False
    def cam(self, t):
        a = 0.7 + 0.03*t
        return camera((6.4*math.cos(a), YT + 2.2, 6.4*math.sin(a)), (0, YT + 0.2, 0), 1.6)
    def labels(self, t):
        a = self.ride.ang(t) + 0.4
        return [((0.3, 9.7, 0.3), _t("MOTOR")), ((RC*math.cos(a), YT + 0.1, RC*math.sin(a)), _t("DÖNEN TAÇ")),
                ((0.4, YT - 1.6, 0.0), _t("KULE"))]

class S3(Scene):  # kuvvetler: zincir içeri çeker, koltuk düz gitmek ister
    dur = 13.0
    roof = False
    def cam(self, t):
        a0 = self.ride.ang(t) + 0.55
        return camera((8.6*math.cos(a0), 6.3, 8.6*math.sin(a0)), (RC*math.cos(a0 - 0.5), YT - 2.2, RC*math.sin(a0 - 0.5)), 1.55)
    def labels(self, t):
        p = seat_world(0, t, self.ride)
        a = self.ride.ang(t)
        mid = np.array([(RC + LC*math.sin(TH0)/2)*math.cos(a), YT - LC*math.cos(TH0)/2, (RC + LC*math.sin(TH0)/2)*math.sin(a)])
        return [(p, _t("KOLTUK")), (mid, _t("ZİNCİR")), ((RC*math.cos(a), YT, RC*math.sin(a)), _t("AÇI {d}°").format(d=int(round(math.degrees(TH0)))))]
    def particles(self, t):
        base = Scene.particles(self, t)
        a = self.ride.ang(t); p = seat_world(0, t, self.ride)
        tang = np.array([-math.sin(a), 0, math.cos(a)])
        rad = np.array([math.cos(a), 0, math.sin(a)])
        top = np.array([RC*math.cos(a), YT, RC*math.sin(a)])
        P, C, K = [], [], []
        for j in range(1, 6):   # düz gitme isteği (teğet)
            P.append(p + tang*0.3*j); C.append(ord('>' if j == 5 else '-')); K.append([0.20, 0.40, 0.75])
        for j in range(1, 6):   # zincirin çekişi (askıya doğru)
            v = (top - p); v = v/np.linalg.norm(v)
            P.append(p + v*0.3*j); C.append(ord('^' if j == 5 else '|')); K.append([0.90, 0.35, 0.20])
        return base + [(np.array(P), np.array(C), np.array(K, float))]

class S4(Scene):  # boş ve dolu koltuk aynı açıda
    dur = 12.0
    def cam(self, t):
        return camera((0.5, 6.0, 13.5), (0, 5.4, 0), 1.75)
    def labels(self, t):
        out = []
        for k in range(NC):
            p = seat_world(k, t, self.ride)
            if p[2] < 2.0: continue
            occ = (k*7) % 3 != 0
            out.append((p + np.array([0, -0.4, 0]), _t("DOLU") if occ else _t("BOŞ")))
            if len(out) == 2 and out[0][1] != out[1][1]: break
            if len(out) == 2: out = out[1:]
        return out[:2]
    def particles(self, t):
        base = Scene.particles(self, t)
        # askı noktalarından inen düşey kesik çizgiler: açının eşitliğini göster
        P, C, K = [], [], []
        for k in range(NC):
            p = seat_world(k, t, self.ride)
            if p[2] < 1.5: continue
            a = self.ride.ang(t) + k*2*np.pi/NC
            top = np.array([RC*math.cos(a), YT, RC*math.sin(a)])
            for j in range(1, 10):
                P.append(top + np.array([0, -LC*j/10, 0])); C.append(ord(':')); K.append([0.55, 0.60, 0.75])
        if not P: return base
        return base + [(np.array(P), np.array(C), np.array(K, float))]

class S5(Scene):  # iki kat hız + kapanış
    dur = 12.0
    ride = Ride(ramp=None, wmul=1.0)
    def __init__(self):
        class R2(Ride):
            def w(s, t): return W0 * (1.0 + min(1.0, max(0.0, (t - 1.5) / 4.0)))
            def ang(s, t):
                # w(t) integrali
                if t < 1.5: return W0*t
                u = min(t - 1.5, 4.0)
                a = W0*1.5 + W0*(u + u*u/8.0)
                if t > 5.5: a += 2*W0*(t - 5.5)
                return a
            def th(s, t): return theta_of(s.w(t))
        self.ride = R2()
    def cam(self, t):
        return camera((0.6, 5.0 + 0.25*t, 16.0), (0, 5.6, 0), 1.75)
    def labels(self, t):
        if t > self.dur - 3.6 or t < 1.0: return []
        return [((0, YT + 1.6, 0), _t("AÇI {d}°").format(d=int(round(math.degrees(self.ride.th(t))))))]
    def extra(self, t, ch, col, dist):
        clouds(t, ch, col, dist)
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
