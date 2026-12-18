import sys as _sy, os as _oo; _sy.path.insert(0, _oo.path.join(_oo.path.dirname(_oo.path.abspath(__file__)), '..', 'ortak'))
from dil import t as _t, yukle; t = _t; yukle(_oo.path.join(_oo.path.dirname(_oo.path.abspath(__file__)), 'ceviri_en.json'))
# Kozmos Lab ASCII (açık tema): "Dönme dolap nasıl döner?"
import numpy as np, math
from engine import *

def full(x, m): return np.full(x.shape, m, np.int32)
def frac(v): return v - np.floor(v)

R = 6.0          # çember yarıçapı
NG = 16          # kabin sayısı
NS = 16          # tel sayısı (her yüzde)
ZR = 0.6         # iki çember arası yarı mesafe
GY = -7.6        # zemin
WSPD = 0.14      # dönüş hızı rad/sn

def wang(t): return t * WSPD

def sky(t):
    k = (ROW / ROWS)[:, None]
    top = np.array([0.80, 0.89, 0.97]); bot = np.array([0.99, 0.95, 0.87])
    return top[None] * (1 - k) + bot[None] * k

def gondola_pos(k, t):
    th = k * 2*np.pi/NG + wang(t)
    return R*math.cos(th), R*math.sin(th), th

def wheel_sdf(x, y, z, t, with_gondolas=True):
    w = wang(t)
    rr = np.sqrt(x*x + y*y)
    # iki çember
    rim = np.sqrt((rr - R)**2 + (np.abs(z) - ZR)**2) - 0.13
    d, m = rim, full(x, 24)
    # çemberler arası çapraz bağlar
    a = np.arctan2(y, x) - w
    sec = 2*np.pi / NS
    al = np.mod(a + sec/2, sec) - sec/2
    lx, ly = rr*np.cos(al), rr*np.sin(al)
    cross = box(lx - R, ly, z, 0.07, 0.07, ZR)
    d, m = U(d, m, cross, full(x, 24))
    # teller (her yüzde, göbekten çembere)
    sp = np.maximum(box(lx - R/2, ly, np.abs(z) - ZR*0.9, R/2 - 0.2, 0.035, 0.035), 0)
    spoke = box(lx - R/2 - 0.1, ly, np.abs(z) - 0.45 - 0.15*(lx/R), R/2, 0.04, 0.04)
    d, m = U(d, m, spoke, full(x, 13))
    # göbek ve mil
    hub = np.maximum(np.sqrt(x*x + y*y) - 0.55, np.abs(z) - 0.75)
    d, m = U(d, m, hub, full(x, 24))
    axle = np.maximum(np.sqrt(x*x + y*y) - 0.22, np.abs(z) - 2.3)
    d, m = U(d, m, axle, full(x, 25))
    # A ayaklar
    for sz in (-1, 1):
        for sx in (-1, 1):
            leg = capsule(x, y, z, (sx*3.6, GY, sz*2.4), (sx*0.15, 0.0, sz*2.1), 0.16)
            d, m = U(d, m, leg, full(x, 24))
        br = capsule(x, y, z, (-2.1, -4.0, sz*2.3), (2.1, -4.0, sz*2.3), 0.09)
        d, m = U(d, m, br, full(x, 24))
    # zemin, platform
    d, m = U(d, m, y - GY, full(x, 27))
    d, m = U(d, m, box(x, y - GY - 0.25, z, 4.5, 0.25, 3.2), full(x, 26))
    # tahrik: lastik tekerler + motor kutusu
    for s in (-1, 1):
        ang = -np.pi/2 + s*0.17
        cx, cy = (R + 0.13 + 0.42)*math.cos(ang), (R + 0.13 + 0.42)*math.sin(ang)
        for zz in (-ZR, ZR):
            tire = np.maximum(np.sqrt((x - cx)**2 + (y - cy)**2) - 0.42, np.abs(z - zz) - 0.16)
            d, m = U(d, m, tire, full(x, 25))
    motor = box(x, y - (-R - 1.35), z, 1.6, 0.45, 1.0)
    d, m = U(d, m, motor, full(x, 26))
    # kabinler
    if with_gondolas:
        for k in range(NG):
            gx, gy, th = gondola_pos(k, t)
            sw = 0.10 * math.sin(t * 1.3 + k * 1.7)
            qx, qy = x - gx, y - gy
            c, s_ = math.cos(-sw), math.sin(-sw)
            qx, qy = c*qx - s_*qy, s_*qx + c*qy
            if abs(gx) > 0: pass
            body = box(qx, qy + 1.15, z, 0.55, 0.42, 0.45) - 0.08
            roof = box(qx, qy + 0.62, z, 0.62, 0.06, 0.52) - 0.03
            rod = capsule(qx, qy, z, (0, 0, 0), (0, -0.6, 0), 0.04)
            pin = np.maximum(np.sqrt(qx*qx + qy*qy) - 0.09, np.abs(z) - ZR)
            g = np.minimum(body, roof)
            d, m = U(d, m, g, full(x, 20 + k % 4))
            d, m = U(d, m, np.minimum(rod, pin), full(x, 13))
    return d, m

class Scene:
    maxd = 80.0; steps = 120; k = 0.8; fog = 0.0; amb = 0.35
    light = np.array([0.5, 0.75, 0.6])
    light_theme = True
    def sdf(self, x, y, z, t): return wheel_sdf(x, y, z, t)
    def background(self, t): return sky(t)
    def post(self, ch, col, ctx):
        idx, P, m = ctx['idx'], ctx['P'], ctx['mat']
        # kabin pencereleri
        for k in range(NG):
            pass
        s = (m >= 20) & (m <= 23)
        win = (np.abs(frac(P[s, 0]*2.2) - 0.5) < 0.28) & (frac(P[s, 1]*2.2 + 0.1) > 0.35)
        ch[idx[s][win]] = ord('#')
        col[idx[s][win]] = np.array([0.25, 0.35, 0.55])
        # lastikler: dönen dişler
        s = m == 25
        ang = np.arctan2(P[s, 1] + R + 0.55, P[s, 0]) * 6 - ctx['t'] * 8
        ch[idx[s]] = np.where(np.sin(ang) > 0.3, ord('@'), np.where(np.sin(ang) > -0.3, ord('o'), ord('.')))
    def particles(self, t):
        # çember üzerinde kayan ampuller
        n = 96
        a = np.arange(n) * 2*np.pi/n + wang(t)
        P = np.stack([(R + 0.18)*np.cos(a), (R + 0.18)*np.sin(a), np.full(n, ZR + 0.15)], 1)
        on = ((np.arange(n) + int(t * 6)) % 4) == 0
        c = np.where(on, ord('*'), ord('.'))
        k = np.where(on[:, None], np.array([0.95, 0.45, 0.20])[None], np.array([0.85, 0.65, 0.25])[None])
        return [(P, c, k)]
    def labels(self, t): return []
    def extra(self, t, ch, col, dist):
        clouds(t, ch, col, dist)

def clouds(t, ch, col, dist):
    empty = ~np.isfinite(dist) & (ch == 32)
    x = COL / COLS; y = ROW / ROWS
    v = (np.sin((x*3.1 + t*0.02)*6.28 + np.sin(y*9)) * np.sin(y*14 + 0.5) +
         0.6*np.sin((x*7.3 - t*0.03)*6.28 + y*21))
    cl = empty & (v > 0.75) & (y < 0.55)
    h = hash1(ROW.astype(float), COL.astype(float))
    ch[cl] = np.where(h[cl] < 0.5, ord('~'), ord('-'))
    col[cl] = np.array([0.66, 0.74, 0.86])
    # kuşlar
    for i in range(4):
        bx = int((frac(0.2*i + t*0.025*(1 + 0.3*i))) * COLS)
        by = int((14 + 6*i)*ROWS/96 + 1.5*math.sin(t*2 + i))
        cid = by*COLS + bx
        if 0 <= cid < N and ch[cid] == 32 and not np.isfinite(dist[cid]):
            ch[cid] = ord('v' if int(t*4 + i) % 2 else '^') if False else ord('^' if int(t*4 + i) % 2 else '-')
            col[cid] = np.array([0.25, 0.3, 0.4])

class S1(Scene):
    dur = 7.0
    def cam(self, t):
        a = -0.35 + 0.05*t
        dd = 30 - 0.6*t
        return camera((dd*math.sin(a), -2.2 + 0.1*t, dd*math.cos(a)), (0, -3.2, 0), 1.8)

class S2(Scene):  # tahrik
    dur = 7.5
    def cam(self, t):
        a = 0.55 + 0.04*t
        return camera((6.5*math.sin(a), -5.0 + 0.05*t, 6.5*math.cos(a)), (0, -6.6, 0), 1.8)
    def labels(self, t):
        ang = -np.pi/2 + 0.17
        cx, cy = (R + 0.55)*math.cos(ang), (R + 0.55)*math.sin(ang)
        return [((cx, cy, ZR + 0.2), _t("LASTİK TEKER")), ((0.0, -R - 1.35, 1.0), _t("MOTOR")), ((-2.0, -math.sqrt(R*R - 4), ZR), _t("ÇEMBER"))]
    def particles(self, t):
        base = Scene.particles(self, t)
        # sürtünme kıvılcımları (temas noktası)
        rng = np.random.default_rng(int(abs(t)*10) + 5)
        q = 14
        out = []
        for s in (-1, 1):
            ang = -np.pi/2 + s*0.17
            px, py = (R + 0.13)*math.cos(ang), (R + 0.13)*math.sin(ang)
            P = np.stack([px + rng.uniform(-0.25, 0.25, q), py + rng.uniform(-0.2, 0.2, q), np.full(q, ZR + 0.25)], 1)
            out.append((P, np.full(q, ord("'")), np.tile([0.9, 0.4, 0.15], (q, 1))))
        return base + out

class S3(Scene):  # teller
    dur = 7.5
    def cam(self, t):
        return camera((2.5 - 0.3*t, 1.2, 10.5 - 0.2*t), (0.6, 0.6, 0), 1.8)
    def post(self, ch, col, ctx):
        Scene.post(self, ch, col, ctx)
        idx, P, m = ctx['idx'], ctx['P'], ctx['mat']
        s = m == 13
        rr = np.sqrt(P[s, 0]**2 + P[s, 1]**2)
        g = (0.5 + 0.5*np.cos((rr - ctx['t']*3.0) * 2.2)) ** 3        # gerilim dalgası
        col[idx[s]] = np.array([0.25, 0.28, 0.35])[None]*(1 - g[:, None]) + np.array([0.95, 0.42, 0.15])[None]*g[:, None]
        ch[idx[s][g > 0.5]] = ord('=')
    def labels(self, t):
        a = math.pi*0.25 + wang(t)
        return [((0, 0, 0.8), _t("GÖBEK + MİL")), ((3.0*math.cos(a + 0.2), 3.0*math.sin(a + 0.2), ZR), _t("GERGİN TEL"))]

class S4(Scene):  # kabin
    dur = 7.5
    K = 15
    def cam(self, t):
        gx, gy, _ = gondola_pos(self.K, t)
        return camera((gx + 3.4, gy - 0.4, 5.2), (gx - 0.2, gy - 1.0, 0), 1.8)
    def particles(self, t):
        base = Scene.particles(self, t)
        gx, gy, _ = gondola_pos(self.K, t)
        # yerçekimi okları
        ph = frac(t * 0.8)
        ys = gy - 1.9 - (np.arange(6)*0.28 + ph*0.28)
        P = np.stack([np.full(6, gx), ys, np.full(6, 0.6)], 1)
        c = np.array([ord('|')]*5 + [ord('v')])
        k = np.tile([0.85, 0.3, 0.25], (6, 1))
        return base + [(P, c, k)]
    def labels(self, t):
        gx, gy, _ = gondola_pos(self.K, t)
        return [((gx, gy, 0.3), _t("MENTEŞE")), ((gx, gy - 2.0, 0.6), _t("YERÇEKİMİ"))]

class S5(Scene):  # kapanış
    dur = 6.0
    def cam(self, t):
        return camera((-6 + 0.4*t, -6.0, 24), (0, -3.0, 0), 1.75)
    def extra(self, t, ch, col, dist):
        clouds(t, ch, col, dist)
        band = (ROW >= LOGO_R0 - 2) & (ROW <= LOGO_R1 + 2)
        ch[band] = 32
        s = LOGO_MASK & (COL < (t / 1.0) * COLS)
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
