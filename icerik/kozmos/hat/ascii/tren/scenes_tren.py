import sys as _sy, os as _oo; _sy.path.insert(0, _oo.path.join(_oo.path.dirname(_oo.path.abspath(__file__)), '..', 'ortak'))
from dil import t as _t, yukle; t = _t; yukle(_oo.path.join(_oo.path.dirname(_oo.path.abspath(__file__)), 'ceviri_en.json'))
# Kozmos Lab ASCII (açık tema): "Hız treni nasıl çalışır?"
import numpy as np, math
from engine import *

def full(x, m): return np.full(x.shape, m, np.int32)
def frac(v): return v - np.floor(v)
G = 9.81; M_PER_U = 2.5   # 1 birim = 2,5 m

# ---------------- ray eğrisi ----------------
def _ctrl():
    P = [(-34, 1.2, 0), (-28, 1.2, 0), (-24, 1.4, 0), (-21, 2.4, 0)]
    for k in np.linspace(0, 1, 6)[1:]:                  # zincirli yokuş
        P.append((-21 + 10*k, 2.4 + 11.4*k, 0))
    P += [(-9.6, 14.3, 0), (-8.0, 14.0, 0), (-6.5, 12.6, 0), (-3.0, 5.0, 0), (-0.5, 1.6, 0), (2.5, 1.2, 0), (5.5, 1.2, 0)]
    # damla (klotoid benzeri) döngü
    for a in np.linspace(-np.pi/2, 1.5*np.pi, 15)[1:-1]:
        u = (a + np.pi/2) / (2*np.pi)
        rx = 3.6 * (1 - 0.25*math.sin(math.pi*u))
        ry = 5.0 + 0.6*math.sin(math.pi*u)
        P.append((8.5 + rx*math.cos(a), 6.2 + ry*math.sin(a) + (1.2 - 6.2 + 5.0) * 0 , 2.6*u))
    P += [(11.5, 1.2, 2.6), (15.0, 1.4, 2.6), (19.0, 6.5, 2.6), (22.0, 7.2, 2.6), (25.0, 5.5, 2.6),
          (29.0, 1.6, 2.6), (34.0, 1.3, 2.6), (42.0, 1.3, 2.6), (48.0, 1.3, 2.6)]
    return np.array(P, float)

def _spline(P, per=24):
    out = []
    Q = np.vstack([P[0], P, P[-1]])
    for i in range(1, len(Q) - 2):
        p0, p1, p2, p3 = Q[i-1], Q[i], Q[i+1], Q[i+2]
        for t in np.linspace(0, 1, per, endpoint=False):
            t2, t3 = t*t, t*t*t
            out.append(0.5*((2*p1) + (-p0 + p2)*t + (2*p0 - 5*p1 + 4*p2 - p3)*t2 + (-p0 + 3*p1 - 3*p2 + p3)*t3))
    out.append(P[-1])
    return np.array(out)

_raw = _spline(_ctrl())
# döngü tabanını düzelt: kontrol noktalarında y = 6.2 + ry*sin(a) → alt ~1.2
_seg = np.linalg.norm(np.diff(_raw, axis=0), axis=1)
_cum = np.concatenate([[0], np.cumsum(_seg)])
LEN = _cum[-1]
DS = 0.05
SS = np.arange(0, LEN, DS)
TRK = np.stack([np.interp(SS, _cum, _raw[:, i]) for i in range(3)], 1)
TAN = np.gradient(TRK, axis=0); TAN /= np.linalg.norm(TAN, axis=1, keepdims=True)
# yan (binormal) vektör: yatay, teğete dik
SIDE = np.tile([0.0, 0.0, 1.0], (len(TAN), 1))
UP = np.cross(SIDE, TAN); UP /= np.linalg.norm(UP, axis=1, keepdims=True)
# döngüde "yukarı" yönü eğrinin merkezine baksın
def at(s):
    i = np.clip((np.asarray(s) / DS).astype(int), 0, len(SS) - 1)
    return TRK[i], TAN[i], SIDE[i], UP[i]

S_LIFT0 = SS[np.argmin(np.abs(TRK[:, 0] + 21) + (TRK[:, 2] != 0) * 99)]
S_CREST = SS[np.argmax(TRK[:, 1])]
H_TOP = TRK[:, 1].max()

def train_s(t, scene):
    """sahneye göre trenin ray üzerindeki konumu"""
    if scene == 'lift':
        return S_LIFT0 + 2.0 + t * 1.1
    if scene == 'drop':
        # tepeden itibaren enerji korunumu ile hız
        s = S_CREST + 1.0; v0 = 1.5; tt = 0.0; dt = 1/60
        while tt < t:
            h = at(s)[0][1]
            v = math.sqrt(v0*v0 + 2*G/M_PER_U*max(H_TOP - h, 0)) * 0.42
            s += v * dt; tt += dt
        return s
    return 0.0

def speed_kmh(s):
    h = at(s)[0][1]
    return math.sqrt(2*G*max(H_TOP - h, 0)*M_PER_U) * 3.6

def sky(t):
    k = (ROW / ROWS)[:, None]
    top = np.array([0.80, 0.89, 0.97]); bot = np.array([0.99, 0.95, 0.87])
    return top[None] * (1 - k) + bot[None] * k

# --- ray çizgisi glifleri: ekrandaki yöne göre ---
def dir_glyph(dx, dy):
    a = (np.degrees(np.arctan2(-dy, dx)) + 180) % 180
    return np.where((a < 22.5) | (a >= 157.5), ord('-'), np.where(a < 67.5, ord('/'), np.where(a < 112.5, ord('|'), ord('\\'))))

def track_particles(cam, t, chain=False):
    out = []
    step = 2
    P = TRK[::step]; S = SIDE[::step]; U_ = UP[::step]
    for sgn in (-1, 1):
        for off in (0.0, -0.12):
            R = P + S * 0.45 * sgn + U_ * off
            px, py, _, _ = project(cam, R)
            dx = np.gradient(px); dy = np.gradient(py)
            c = dir_glyph(dx, dy) if off == 0 else np.full(len(R), ord('#'))
            out.append((R, c, np.tile([0.10, 0.16, 0.40] if off == 0 else [0.85, 0.30, 0.20], (len(R), 1))))
    # traversler
    tie = TRK[::12]; ts = SIDE[::12]
    for f in np.linspace(-0.45, 0.45, 5):
        out.append((tie + ts*f - UP[::12]*0.05, np.full(len(tie), ord('=')), np.tile([0.55, 0.42, 0.30], (len(tie), 1))))
    # direkler (kafes)
    cols = []
    for i in range(0, len(TRK), 60):
        p = TRK[i]
        if p[1] < 2.2: continue
        # döngü içinde değilse
        if 4.0 < p[0] < 13.0: continue
        for sgn in (-1, 1):
            ys = np.arange(0, p[1] - 0.2, 0.25)
            q = np.stack([np.full_like(ys, p[0]), ys, np.full_like(ys, p[2] + sgn*0.5)], 1)
            cols.append(q)
    if cols:
        Q = np.vstack(cols)
        cc = np.where((np.arange(len(Q)) % 3) == 0, ord('X'), ord('|'))
        out.append((Q, cc, np.tile([0.30, 0.36, 0.52], (len(Q), 1))))
    # döngünün ayakları
    for x0 in (6.0, 11.0):
        ys = np.arange(0, 6, 0.25)
        out.append((np.stack([np.full_like(ys, x0), ys, np.full_like(ys, 1.3)], 1), np.full(len(ys), ord('|')), np.tile([0.45, 0.5, 0.62], (len(ys), 1))))
    if chain:   # zincir: yokuş boyunca kayan halkalar
        m = (SS > S_LIFT0) & (SS < S_CREST)
        idx = np.nonzero(m)[0][::2]
        ph = frac(SS[idx] * 2.0 - t * 2.2)
        Pch = TRK[idx] + UP[idx] * 0.02
        out.append((Pch, np.where(ph < 0.5, ord('o'), ord('-')), np.tile([0.30, 0.30, 0.35], (len(idx), 1))))
    return out

# --- vagonlar (SDF) ---
CAR_COL = [20, 21, 20, 21]
def train_sdf(x, y, z, s_head, d, m):
    for k in range(4):
        p, T, S, U_ = at(s_head - k * 1.7)
        c = p + U_ * 0.55
        qx, qy, qz = x - c[0], y - c[1], z - c[2]
        lt = qx*T[0] + qy*T[1] + qz*T[2]
        lu = qx*U_[0] + qy*U_[1] + qz*U_[2]
        ls = qx*S[0] + qy*S[1] + qz*S[2]
        body = box(lt, lu, ls, 0.72, 0.28, 0.55) - 0.06
        nose = box(lt - 0.55, lu - 0.25, ls, 0.12, 0.25, 0.5) if k == 0 else 1e9
        heads = np.sqrt((np.abs(lt) - 0.3)**2 + (lu - 0.55)**2 + (np.abs(ls) - 0.25)**2) - 0.16
        d, m = U(d, m, np.minimum(body, nose), full(x, CAR_COL[k]))
        d, m = U(d, m, heads, full(x, 23))
    return d, m

class Scene:
    maxd = 120.0; steps = 120; k = 0.8; fog = 0.0; amb = 0.35
    light = np.array([0.5, 0.75, 0.6]); light_theme = True
    kind = None
    def head(self, t): return train_s(t, self.kind)
    def sdf(self, x, y, z, t):
        d = y.copy(); m = full(x, 27)
        d, m = U(d, m, box(x + 31, y - 0.6, z, 3.0, 0.6, 2.0), full(x, 26))    # istasyon
        d, m = U(d, m, box(x + 31, y - 2.6, z, 3.4, 0.12, 2.3), full(x, 22))
        return train_sdf(x, y, z, self.head(t), d, m)
    def background(self, t): return sky(t)
    def post(self, ch, col, ctx): pass
    def particles(self, t): return track_particles(self._cam, t, chain=False)
    def labels(self, t): return []
    def extra(self, t, ch, col, dist): clouds(t, ch, col, dist)

def clouds(t, ch, col, dist):
    empty = ~np.isfinite(dist) & (ch == 32)
    x = COL / COLS; y = ROW / ROWS
    v = (np.sin((x*3.1 + t*0.02)*6.28 + np.sin(y*9)) * np.sin(y*14 + 0.5) + 0.6*np.sin((x*7.3 - t*0.03)*6.28 + y*21))
    cl = empty & (v > 0.75) & (y < 0.5)
    h = hash1(ROW.astype(float), COL.astype(float))
    ch[cl] = np.where(h[cl] < 0.5, ord('~'), ord('-'))
    col[cl] = np.array([0.66, 0.74, 0.86])

class S1(Scene):     # genel görünüm, tren inişte
    dur = 7.0; kind = 'drop'
    def head(self, t): return train_s(t * 0.75 + 0.5, 'drop')
    def cam(self, t):
        a = 0.30 - 0.03*t
        c = camera((-2 + 40*math.sin(a), 12 - 0.2*t, 1 + 40*math.cos(a)), (-2.5, 5.0, 1), 1.8)
        self._cam = c; return c

class S2(Scene):     # zincirli yokuş
    dur = 7.5; kind = 'lift'
    def cam(self, t):
        p, T, S, U_ = at(self.head(t))
        c = camera((p[0] + 6.0, p[1] + 2.0, p[2] + 11.5), (p[0] + 1.5, p[1] - 1.5, p[2]), 1.8)
        self._cam = c; return c
    def particles(self, t): return track_particles(self._cam, t, chain=True)
    def labels(self, t):
        p, T, S, U_ = at(self.head(t) - 4.0)
        return [((p[0], p[1], p[2] + 0.45), _t("ZİNCİR")), ((-28.0, 2.6, 2.0), _t("İSTASYON"))]

class S3(Scene):     # iniş + döngü
    dur = 8.0; kind = 'drop'
    def cam(self, t):
        p, T, S, U_ = at(self.head(t))
        c = camera((p[0] - 3 + 0.5*t, max(p[1] + 3.0, 3.5), p[2] + 13.0), (p[0] + 1.0, p[1] - 0.5, p[2]), 1.8)
        self._cam = c; return c

# ---- yakın plan: tekerlekler ----
class S4(Scene):
    dur = 7.5
    def sdf(self, x, y, z, t):
        # ray borusu x ekseni boyunca
        rail = np.sqrt(y*y + z*z) - 0.45
        d, m = rail, full(x, 24)
        spine = box(x, y + 1.6, z + 0.0, 40, 0.35, 0.35)
        web = box(frac(x/2.0)*2.0 - 1.0, y + 0.8, z, 0.08, 0.8, 0.08)
        d, m = U(d, m, np.minimum(spine, web), full(x, 24))
        w = t * 6.0
        # üst teker (z ekseni)
        for cx in (-1.1, 1.1):
            up = np.maximum(np.sqrt((x - cx)**2 + (y - 0.95)**2) - 0.5, np.abs(z) - 0.22)
            d, m = U(d, m, up, full(x, 25))
            side = np.maximum(np.sqrt((x - cx)**2 + (z - 0.95)**2) - 0.42, np.abs(y) - 0.18)
            d, m = U(d, m, side, full(x, 25))
            low = np.maximum(np.sqrt((x - cx)**2 + (y + 0.88)**2) - 0.4, np.abs(z) - 0.18)
            d, m = U(d, m, low, full(x, 25))
        # teker taşıyıcı ve vagon
        frame = box(x, y - 0.4, z + 1.2, 1.8, 1.6, 0.18)
        d, m = U(d, m, frame, full(x, 13))
        car = box(x, y - 2.4, z - 0.2, 2.2, 0.5, 1.6) - 0.1
        d, m = U(d, m, car, full(x, 20))
        return d, m
    def cam(self, t):
        a = 0.75 + 0.05*t
        c = camera((7.5*math.sin(a), 1.6, 7.5*math.cos(a) + 0.4), (0, 0.4, 0.4), 1.8); self._cam = c; return c
    def post(self, ch, col, ctx):
        idx, P, m = ctx['idx'], ctx['P'], ctx['mat']
        s = m == 25
        ang = np.arctan2(P[s, 1], P[s, 0] - np.sign(P[s, 0])*1.1) * 5 + ctx['t'] * 12
        ch[idx[s]] = np.where(np.sin(ang) > 0.2, ord('@'), np.where(np.sin(ang) > -0.4, ord('o'), ord('.')))
        # ray boyunca hareket çizgileri
        s = m == 24
        mv = frac(P[s, 0] * 0.6 + ctx['t'] * 2.5) < 0.18
        ch[idx[s][mv]] = ord('=')
    def particles(self, t):
        rng = np.random.default_rng(7)
        n = 90
        u = frac(rng.random(n) + t * 1.2)
        P = np.stack([4 - u * 8, rng.uniform(-2.6, 3.4, n), rng.uniform(-1, 3, n)], 1)
        return [(P, np.full(n, ord('-')), np.tile([0.6, 0.66, 0.78], (n, 1)))]
    def labels(self, t):
        return [((1.1, 1.45, 0.2), _t("ÜST TEKER")), ((1.1, 0.0, 1.2), _t("YAN TEKER")), ((1.1, -1.3, 0.2), _t("ALT TEKER"))]
    def extra(self, t, ch, col, dist): pass

# ---- mıknatıslı fren ----
class S5(Scene):
    dur = 7.5
    def xcar(self, t):
        v = 9.0 * math.exp(-t * 0.45)
        return -8 + 9.0/0.45 * (1 - math.exp(-t*0.45))
    def sdf(self, x, y, z, t):
        d = y + 1.6; m = full(x, 26)
        rail = np.minimum(np.sqrt((y)**2 + (z - 0.7)**2) - 0.12, np.sqrt((y)**2 + (z + 0.7)**2) - 0.12)
        d, m = U(d, m, rail, full(x, 24))
        # mıknatıs çiftleri
        mx = np.mod(x + 0.6, 1.2) - 0.6
        lim = np.abs(x - 2) - 7
        for sz in (-1, 1):
            mag = np.maximum(box(mx, y + 0.75, z - sz*0.22, 0.45, 0.4, 0.1), lim)
            d, m = U(d, m, mag, full(x, 20 if sz > 0 else 22))
        xc = self.xcar(t)
        fin = box(x - xc, y + 0.55, z, 1.6, 0.45, 0.03)
        d, m = U(d, m, fin, full(x, 5))
        car = box(x - xc, y - 0.8, z, 1.9, 0.55, 1.1) - 0.1
        d, m = U(d, m, car, full(x, 21))
        heads = np.sqrt((np.abs(x - xc) - 0.8)**2 + (y - 1.6)**2 + (np.abs(z) - 0.45)**2) - 0.25
        d, m = U(d, m, heads, full(x, 23))
        return d, m
    def cam(self, t):
        xc = self.xcar(t)
        c = camera((xc + 2.5, 3.8, 10.5), (xc + 1.5, -0.6, 0), 1.8); self._cam = c; return c
    def post(self, ch, col, ctx):
        idx, P, m = ctx['idx'], ctx['P'], ctx['mat']
        s = m == 5
        v = math.exp(-ctx['t'] * 0.45)
        sw = np.sin(np.hypot(frac(P[s, 0]*1.2) - 0.5, P[s, 1] + 0.55) * 18 - ctx['t'] * 10 * v)
        ch[idx[s]] = np.where(sw > 0.4, ord('@'), np.where(sw > -0.2, ord('o'), ord('.')))
        col[idx[s]] = np.array([0.93, 0.45, 0.15])[None] * (0.5 + 0.5*v) + np.array([0.4, 0.45, 0.55])[None] * (0.5 - 0.5*v)
    def particles(self, t): return []
    def labels(self, t):
        xc = self.xcar(t)
        return [((xc + 1.4, -0.5, 0.05), _t("METAL KANAT")), ((xc + 3.2, -0.75, 0.32), _t("MIKNATIS"))]
    def extra(self, t, ch, col, dist): pass

class S6(Scene):     # kapanış: döngü + logo
    dur = 7.0; kind = 'drop'
    def head(self, t): return train_s(3.2 + t * 0.6, 'drop')
    def cam(self, t):
        c = camera((8.5 + 2*math.sin(t*0.2), 2.5, 24), (8.5, 7.5, 1.3), 1.8); self._cam = c; return c
    def extra(self, t, ch, col, dist):
        clouds(t, ch, col, dist)
        if t > 8.5:
            tt = t - 8.5
            band = (ROW >= LOGO_R0 - 2) & (ROW <= LOGO_R1 + 2)
            ch[band] = 32
            s = LOGO_MASK & (COL < tt * 1.2 * COLS)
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
_r = ROW[LOGO_MASK]; LOGO_R0, LOGO_R1 = int(_r.min()), int(_r.max())

SCENES = [S1(), S2(), S3(), S4(), S5(), S6()]
