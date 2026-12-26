import sys as _sy, os as _oo; _sy.path.insert(0, _oo.path.join(_oo.path.dirname(_oo.path.abspath(__file__)), '..', 'ortak'))
from dil import t as _t, yukle; t = _t; yukle(_oo.path.join(_oo.path.dirname(_oo.path.abspath(__file__)), 'ceviri_en.json'))
# Kozmos Lab ASCII (açık tema): "Su kaydırağı: bu kadar su ne işe yarar?" — 1 birim = 1 m (2. sahnede yakın çekim)
import numpy as np, math
from engine import *

def full(x, m): return np.full(x.shape, m, np.int32)
def ease(u): u = min(1.0, max(0.0, u)); return u*u*(3-2*u)
def cyl_x(x, y, z, r, h): return cyl_y(y, x, z, r, h)
def cyl_z(x, y, z, r, h): return cyl_y(x, z, y, r, h)
G = 9.81

def binici(x, y, z, renk=20, s=1.0):
    """ayakları önde (+x) kayan kişi; kalça başlangıç noktasında, yüzeye oturur"""
    x, y, z = x/s, y/s, z/s; az = np.abs(z)
    d, m = capsule(x, y, z, (0.0, 0.20, 0.0), (-0.62, 0.52, 0.0), 0.20), full(x, 31)          # gövde
    d, m = U(d, m, np.sqrt((x+0.86)**2 + (y-0.84)**2 + z*z) - 0.19, full(x, 31))               # baş
    d, m = U(d, m, np.maximum(np.sqrt((x+0.90)**2 + (y-0.88)**2 + z*z) - 0.215, 0.86-y-0.35*(x+0.86)), full(x, 25))   # saç
    d, m = U(d, m, capsule(x, y, az, (0.0, 0.17, 0.10), (0.36, 0.17, 0.12), 0.17), full(x, renk))   # şort
    d, m = U(d, m, capsule(x, y, az, (0.36, 0.16, 0.12), (1.05, 0.12, 0.13), 0.10), full(x, 31))
    d, m = U(d, m, capsule(x, y, az, (1.05, 0.12, 0.13), (1.10, 0.32, 0.13), 0.08), full(x, 31))
    d, m = U(d, m, capsule(x, y, az, (-0.50, 0.46, 0.22), (-0.15, 0.30, 0.34), 0.075), full(x, 31))
    d, m = U(d, m, capsule(x, y, az, (-0.15, 0.30, 0.34), (0.22, 0.38, 0.20), 0.07), full(x, 31))
    return d*s, m

def oluk(u, v, r, renk=21, ust=0.0, su=0.16):
    """yarım boru kesiti: u yanal, v düşey (merkez 0); içinde su"""
    q = np.sqrt(u*u + v*v)
    d, m = np.maximum(np.abs(q-r)-0.07, v-ust), full(u, renk)
    d, m = U(d, m, np.sqrt((np.abs(u)-math.sqrt(max(r*r-ust*ust, 0)))**2 + (v-ust)**2) - 0.12, full(u, 20))      # kenar borusu
    return U(d, m, np.maximum(q-r+0.05, v+r-su), full(u, 3))

def gok(t):
    k = (ROW / ROWS)[:, None]
    return np.array([0.80, 0.91, 0.99])[None]*(1-k) + np.array([0.98, 0.98, 0.93])[None]*k

def bulut(ch, col, dist, t, ust=0.17):
    """boş hücrelere süzülen bulutlar + güneş"""
    b = (ch == 32) & ~np.isfinite(dist)
    X = COL*CW/16.0; Y = ROW*1.0
    for cx, cy, w, h in ((18, ust*ROWS+4, 15, 3.6), (66, ust*ROWS+13, 18, 4.2), (40, ust*ROWS+27, 12, 3.0)):
        c = (cx + t*0.8) % 110 - 10
        q = ((X-c)/w)**2 + ((Y-cy-1.2*np.sin((X-c)*0.6))/h)**2
        s = b & (q < 1); g = hash1(ROW[s].astype(float), COL[s].astype(float))
        ch[s] = ords("o=~-")[(np.clip(q[s]*0.75+g*0.25, 0, 0.999)*4).astype(int)]; col[s] = np.array([0.62, 0.74, 0.90])

class Scene:
    maxd = 90.0; steps = 170; k = 0.8; fog = 0.0; amb = 0.35
    light = np.array([0.45, 0.8, 0.6]); light_theme = True
    def hud(self, t): return ""
    def background(self, t): return gok(t)
    def post(self, ch, col, ctx): pass
    def particles(self, t): return []
    def labels(self, t): return []
    def extra(self, t, ch, col, dist): bulut(ch, col, dist, t)

# ---------- sarmal kaydırak
HR, HP, HT, HE, OR = 4.6, 4.4, 12.6, 2.5*2*math.pi, 0.95       # yarıçap, adım, tepe yüksekliği, toplam açı, oluk yarıçapı
def sarmal(th): return np.array([HR*math.cos(th), HT-HP*th/(2*math.pi), HR*math.sin(th)])
class S1(Scene):  # açılış: kule, sarmal kaydırak, havuz, inen kişiler
    dur = 9.0; maxd = 95.0; k = 0.72
    def _th(self, t, i): return ((0.55*t + 0.10*t*t*0.35 + i*HE*0.5 + 1.2) % HE)
    def sdf(self, x, y, z, t):
        r = np.sqrt(x*x+z*z); a = np.arctan2(z, x)
        kk = np.round(((HT-y)/HP) - a/(2*math.pi)); th = a + 2*math.pi*kk
        th = np.where(th < 0, th+2*math.pi, th); th = np.where(th > HE, th-2*math.pi, th)
        yh = HT - HP*th/(2*math.pi)
        d, m = oluk(r-HR, y-yh, OR, 21); d = d*0.93
        dis = np.maximum(-th, th-HE)*np.maximum(r, 0.6); d = np.where(dis > 0, np.sqrt(np.maximum(d, 0)**2+dis*dis)*0.8+0.02, d)
        # düz çıkış oluğu (sarmalın teğeti boyunca) ve havuz
        e = sarmal(HE); tx, tz = -math.sin(HE), math.cos(HE); X = (x-e[0])*tx+(z-e[2])*tz; Z = (x-e[0])*math.cos(HE)+(z-e[2])*math.sin(HE)
        do, mo = oluk(Z, y-e[1]+0.12*np.clip(X, 0, 3.4), OR, 21); d, m = U(d, m, np.maximum(do, np.abs(X-1.7)-1.7), mo)
        zem = y+0.6; hv = box(X-8.0, y+0.45, Z, 4.6, 0.5, 4.4)
        d, m = U(d, m, zem, full(x, 27)); d, m = U(d, m, box(X-8.0, y+0.4, Z, 4.9, 0.42, 4.7)-0.05, full(x, 26)); d, m = U(d, m, hv-0.02, full(x, 3))
        # kule
        for sx in (-1, 1):
            for sz in (-1, 1): d, m = U(d, m, np.maximum(box(x-sx*1.9, y-6.6, z-sz*1.9, 0.16, 7.2, 0.16), -9), full(x, 24))
        for h in (3.4, 7.2, 11.0): d, m = U(d, m, box(x, y-h, z, 2.1, 0.12, 2.1), full(x, 26))
        qy = y-2.0*np.round(np.clip(y, 1, 12)/2.0)
        d, m = U(d, m, np.maximum(box(x, qy, z, 1.5, 0.09, 0.9), np.maximum(y-12.5, -y)), full(x, 28))      # merdiven basamakları
        d, m = U(d, m, box(x-1.6, y-12.35, z, 3.4, 0.14, 2.2), full(x, 28))
        cat = np.maximum(np.abs(y-15.2)-0.9, (np.maximum(np.abs(x), np.abs(z)) - 2.9*np.clip((16.1-y)/1.8, 0, 1))*0.55); d, m = U(d, m, cat, full(x, 20))
        for sx in (-1, 1):
            for sz in (-1, 1): d, m = U(d, m, box(x-sx*1.9, y-13.4, z-sz*1.9, 0.12, 1.2, 0.12), full(x, 24))
        d, m = U(d, m, cyl_y(x+2.5, y-6.4, z-2.5, 0.24, 7.0), full(x, 22))                                 # yukarı giden su borusu
        for i in (0, 1):
            tr = self._th(t, i); P = sarmal(tr); c, s = math.cos(tr), math.sin(tr); dx, dy, dz = x-P[0], y-P[1]+OR-0.10, z-P[2]
            Xr = -s*dx + c*dz; Zr = c*dx + s*dz; eg = HP/(2*math.pi*HR); n = math.hypot(1, eg)
            Xq, Yq = (Xr - eg*dy)/n, (eg*Xr + dy)/n
            db, mb = binici(Xq, Yq, Zr, (20, 23)[i], 1.7); d, m = U(d, m, db, mb)
        return d, m
    def cam(self, t):
        u = ease(t/self.dur); a = 0.62+0.42*u; R = 32-3*u
        return camera((R*math.cos(a), 21-2*u, R*math.sin(a)), (0.6, 4.4, 0.6), 1.75)
    def hud(self, t): return _t("kule: {h} m").format(h=12)
    def labels(self, t):
        k = t/self.dur; L = []
        if 0.08 < k < 0.50: L.append((np.array([2.4, 13.4, 1.9]), _t("YER ÇEKİMİ: AŞAĞI")))
        if k > 0.45: L.append((sarmal(6.9)+np.array([0, -0.6, 0]), _t("SU")))
        return L
    def particles(self, t):
        P = []; r = np.random.default_rng(4)
        for q in r.uniform(0, HE, 190):
            th = (q + 1.1*t) % HE; p = sarmal(th); w = r.uniform(-0.4, 0.4); P.append((p[0]+w*math.cos(th), p[1]-OR+0.24, p[2]+w*math.sin(th)))
        return [(np.array(P), np.full(len(P), ord('~')), np.array([0.05, 0.45, 0.85]))]

# ---------- yakın çekim: ten, su filmi, yüzey (eğik düzlem; x yüzey boyunca aşağı)
EG = 0.36
class S2(Scene):
    dur = 11.0; maxd = 40.0; k = 0.72
    def _su(self, t): return ease((t/self.dur-0.36)/0.20)
    def _v(self, t): k = t/self.dur; return 2.6*(1-ease(k/0.34))+0.25 if k < 0.38 else 0.25+7.5*ease((k-0.42)/0.35)
    def _kay(self, t):
        n = 40; return sum(self._v(t*(i+0.5)/n) for i in range(n))*t/n
    def _dik(self, x, y): c, s = math.cos(EG), math.sin(EG); return c*x - s*y, s*x + c*y
    def _dunya(self, X, Y, Z): c, s = math.cos(EG), math.sin(EG); return np.array([c*X + s*Y, -s*X + c*Y, Z])
    def sdf(self, x, y, z, t):
        X, Y = self._dik(x, y); su = self._su(t); K = X + self._kay(t)
        pur = 0.10*np.sin(K*5.5)*np.cos(z*4.0+np.sin(K*2.0))                      # yüzey pürüzü (abartılı)
        d = np.maximum(np.maximum(np.maximum(Y-pur*0.8, -1.5-Y), np.abs(z)-2.3), np.abs(X)-9.0)*0.75
        m = np.where(Y < -0.45, 26, np.where((K % 3.0) < 0.22, 20, 21)).astype(np.int32)
        if su > 0.01:
            h = 0.36*su; dal = 0.05*np.sin(K*2.2)+0.04*np.sin(K*4.1+z*2)
            w = np.maximum(np.maximum(np.maximum(Y-h-dal*su, -Y-0.2), np.abs(z)-2.25), np.abs(X)-9.0)*0.75
            d, m = U(d, m, w, full(x, 3))
        b, mb = binici(X+0.7, Y-0.02-0.24*su-0.03*math.sin(t*6)*su, z-0.2, 20, 3.0); return U(d, m, b, mb)
    def hud(self, t):
        return _t("sürtünme: {d}   hız: {v}").format(d=_t("AZ") if self._su(t) > 0.5 else _t("ÇOK"), v="="*max(1, int(self._v(t)*1.6))+">")
    def cam(self, t):
        u = ease(t/self.dur); a = 1.30-0.22*u; R = 15.2-2.4*u
        return camera((0.2+R*math.cos(a), 4.0-0.6*u, R*math.sin(a)), (0.1, -0.7, 0), 1.6)
    def labels(self, t):
        k = t/self.dur; L = []
        if k < 0.36: L.append((self._dunya(0.2, 0.05, 1.0), _t("TEN YÜZEYE SÜRTÜNÜR")))
        if k > 0.46: L.append((self._dunya(3.6, 0.5, 1.6), _t("İNCE SU TABAKASI")))
        if k > 0.66: L.append((self._dunya(-3.6, 1.0, 0.9), _t("SU ÜSTÜNDE KAYIYOR")))
        return L
    def particles(self, t):
        su = self._su(t); r = np.random.default_rng(int(max(t, 0)*12)); out = []
        if su < 0.35:
            n = int(46*min(1, self._v(t)/1.6)*(1-su)); q = r.uniform(-1.2, 1.9, n)
            if n: out.append((np.array([self._dunya(a, 0.14+abs(r.normal(0, 0.22)), 0.75+r.uniform(0, 0.6)) for a in q]), np.full(n, ord('*')), np.array([0.92, 0.25, 0.10])))
        else:
            r2 = np.random.default_rng(5); n = 150; K = self._kay(t); X = (r2.uniform(0, 17, n) - K) % 17 - 8.5
            P = np.array([self._dunya(a, 0.46, b) for a, b in zip(X, r2.uniform(-2.1, 2.2, n))]); out.append((P, np.full(n, ord('~')), np.array([0.02, 0.38, 0.80])))
        return out

# ---------- su çevrimi: havuz -> filtre -> pompa -> boru -> tepe -> kaydırak -> havuz
YOL = [(-6.6, -4.2, 0), (-3.4, -4.2, 0), (-0.6, -4.2, 0), (2.4, -4.2, 0), (5.6, -4.2, 0), (5.6, 6.6, 0), (4.6, 7.3, 0), (3.2, 6.7, 0), (-1.0, 3.2, 0), (-5.0, 0.2, 0), (-7.0, -1.5, 0), (-7.0, -4.0, 0)]
_yp = np.array(YOL, float); _yl = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(_yp, axis=0), axis=1))])
def yol_nok(s): s = np.asarray(s) % _yl[-1]; return np.stack([np.interp(s, _yl, _yp[:, i]) for i in range(3)], -1)
class S3(Scene):
    dur = 11.0; maxd = 60.0; k = 0.78
    KA, KB = np.array([3.2, 6.4]), np.array([-6.2, -0.9])                       # kaydırak uçları (x, y)
    def sdf(self, x, y, z, t):
        d, m = y+6.6, full(x, 27)
        # havuz (kesit: ön yüzü açık)
        d, m = U(d, m, np.maximum(box(x+7.4, y+4.4, z, 3.3, 2.1, 2.6), -box(x+7.4, y+3.9, z-0.4, 3.0, 2.1, 2.7)), full(x, 26))
        d, m = U(d, m, np.maximum(box(x+7.4, y+4.35, z-0.1, 2.98, 1.75, 2.35), y+2.75-0.08*np.sin(x*3-t*4)), full(x, 3))
        # borular
        for a, b in (((-4.6, -5.2, 0), (-2.0, -5.2, 0)), ((-0.6, -5.2, 0), (2.4, -5.2, 0)), ((2.6, -5.2, 0), (6.0, -5.2, 0)), ((6.0, -5.2, 0), (6.0, 7.2, 0)), ((6.0, 7.2, 0), (3.9, 7.2, 0))): d, m = U(d, m, capsule(x, y, z, a, b, 0.36), full(x, 22))
        for q in (-1.5, 2.0, 5.2): d, m = U(d, m, cyl_y(x-6.0, y-q, z, 0.48, 0.12), full(x, 24))
        # filtre tankı
        d, m = U(d, m, cyl_y(x+1.3, y+4.3, z, 0.95, 1.35)-0.12, full(x, 30)); d, m = U(d, m, cyl_y(x+1.3, y+2.75, z, 0.4, 0.22), full(x, 24))
        for q in (-0.7, 0.0, 0.7): d, m = U(d, m, cyl_y(x+1.3, y+4.3-q, z, 1.12, 0.07), full(x, 24))
        # pompa: gövde + dönen çark (ön yüzü açık) + motor
        px, py = x-2.6, y+4.9; g = np.maximum(cyl_z(px, py, z, 1.15, 0.62), -cyl_z(px, py, z-0.45, 0.95, 0.6)); d, m = U(d, m, g, full(x, 20))
        an = np.arctan2(py, px) - 7*t; rr = np.sqrt(px*px+py*py)
        kan = np.maximum(np.maximum(np.abs(np.sin(an*2.5+rr*1.4))*rr*0.4-0.09, rr-0.86), np.abs(z-0.18)-0.26)*0.6; d, m = U(d, m, kan, full(x, 21)); d, m = U(d, m, cyl_z(px, py, z-0.2, 0.24, 0.36), full(x, 25))
        d, m = U(d, m, box(px, py+1.3, z, 1.2, 0.2, 0.8), full(x, 13)); d, m = U(d, m, cyl_z(px, py, z+1.2, 0.75, 0.7), full(x, 24))
        # kule
        for q in (3.5, 5.0): d, m = U(d, m, box(x-q-0.0, y-0.2, z+1.6, 0.14, 6.9, 0.14), full(x, 24))
        for h in (-2.6, 1.0, 4.4): d, m = U(d, m, box(x-4.25, y-h, z+1.6, 0.95, 0.1, 0.5), full(x, 26))
        d, m = U(d, m, box(x-4.2, y-5.9, z, 1.4, 0.13, 1.9), full(x, 28))
        # kaydırak: düz eğik oluk
        A, B = self.KA, self.KB; L = float(np.hypot(*(B-A))); ux, uy = (B-A)/L
        X = (x-A[0])*ux + (y-A[1])*uy; Y = (x-A[0])*uy - (y-A[1])*ux
        do, mo = oluk(z, Y-0.75, 0.95, 21); d, m = U(d, m, np.maximum(np.maximum(do, z-0.30), np.abs(X-L/2)-L/2), mo)      # ön yanı kesik
        for q in (3.2, 7.2): cx, cy = A[0]+ux*q, A[1]+uy*q; d, m = U(d, m, capsule(x, y, z, (cx, cy-0.4, -0.5), (cx, -6.6, -0.5), 0.14), full(x, 24))
        s = (t*3.4) % (L+3.4)
        if s < L: db, mb = binici(X-s, Y+0.05, z, 20, 1.6); d, m = U(d, m, db, mb)
        return d, m
    def hud(self, t): return _t("pompa: ÇALIŞIYOR   su: aynı su, döner durur")
    def cam(self, t):
        u = ease(t/self.dur); a = 1.42-0.20*u
        return camera((-0.6+24.5*math.cos(a), 3.6, 24.5*math.sin(a)), (-0.6, -1.2, 0), 1.52)
    def labels(self, t):
        k = t/self.dur; L = []
        if k < 0.40: L.append((np.array([-8.0, -2.8, 1.8]), _t("HAVUZ")))
        if 0.16 < k < 0.62: L.append((np.array([2.6, -4.3, 0.7]), _t("POMPA")))
        if 0.30 < k < 0.66: L.append((np.array([6.0, 3.6, 0.4]), _t("YUKARI")))
        if k > 0.66: L.append((np.array([-1.3, -3.4, 1.0]), _t("FİLTRE")))
        return L
    def particles(self, t):
        n = 64; s = (np.arange(n)/n*_yl[-1] + 3.6*t); P = yol_nok(s); P[:, 2] = 1.05; k1 = P[:, 1] < -3.4; P[k1, 1] -= 1.0
        ks = (s % _yl[-1]) > _yl[7]; P[ks, 1] += 0.15; k5 = np.abs(P[:, 0]-5.6) < 0.05; P[k5, 0] = 6.0
        Q = np.concatenate([P, P+[0.16, 0.05, 0], P+[-0.10, 0.16, 0]]); return [(Q, np.full(len(Q), ord('o')), np.array([0.0, 0.32, 0.85]))]

# ---------- viraj: hız arttıkça duvara tırmanma (tan aci = v^2 / (g R))
class S4(Scene):
    dur = 13.0; maxd = 60.0; k = 0.75
    RV, RO = 7.0, 2.2
    GEC = [(0.02, 0.33, 4.2), (0.35, 0.60, 6.4), (0.62, 0.97, 9.0)]                 # (başla, bitir, hız m/sn)
    def _durum(self, t):
        k = t/self.dur
        for a, b, v in self.GEC:
            if k < b: u = min(1.0, max(0.0, (k-a)/(b-a))); return u, v
        return 1.0, self.GEC[-1][2]
    def _aci(self, t):
        u, v = self._durum(t); hed = math.atan(v*v/(G*self.RV)); return hed*ease(u/0.38)*(1-0.55*ease((u-0.80)/0.2)), v
    def _th(self, t): return -1.12 + 2.24*self._durum(t)[0]
    def _yer(self, th, f, r): return np.array([(self.RV+r*math.sin(f))*math.sin(th), -r*math.cos(f), -(self.RV+r*math.sin(f))*math.cos(th)])
    def sdf(self, x, y, z, t):
        r = np.sqrt(x*x+z*z); th = np.arctan2(x, -z); u = r-self.RV; q = np.sqrt(u*u+y*y); f = np.arctan2(u, -y)    # f: dipten dışa açı
        R = self.RO; ser = np.where(np.cos(f*1.0) < 2, 21, 21)
        kab = np.maximum(np.abs(q-R)-0.07, np.maximum(f-1.62, -0.95-f)*R*0.8); m = np.where(np.abs((f*4) % 1-0.5) < 0.07, 22, 21).astype(np.int32)
        d = np.maximum(kab, (np.abs(th)-1.45)*r)*0.9
        for ff, c in ((1.62, 20), (-0.95, 20)):
            d, m = U(d, m, np.maximum(np.sqrt((u-R*math.sin(ff))**2+(y+R*math.cos(ff))**2)-0.13, (np.abs(th)-1.45)*r)*0.95, full(x, c))
        a, v = self._aci(t); fs = np.clip(f, -0.35, 0.35+0.75*a); d, m = U(d, m, np.maximum(np.maximum(np.maximum(np.abs(q-R+0.12)-0.05, f-0.30-0.55*a), -f-0.35)*0.9, (np.abs(th)-1.45)*r), full(x, 3))
        for j in range(-2, 3):
            tj = j*0.62; cx, cz = (self.RV+0.4)*math.sin(tj), -(self.RV+0.4)*math.cos(tj); d, m = U(d, m, capsule(x, y, z, (cx, -2.2, cz), (cx, -6, cz), 0.16), full(x, 24))
        d, m = U(d, m, y+4.6, full(x, 27))
        # binici: teğet yönünde, duvara yatık
        tr = self._th(t); P = self._yer(tr, a, R-0.16); dx, dy, dz = x-P[0], y-P[1], z-P[2]
        T = np.array([math.cos(tr), 0, math.sin(tr)]); N_ = np.array([-math.sin(a)*math.sin(tr), math.cos(a), math.sin(a)*math.cos(tr)]); B = np.cross(T, N_)
        db, mb = binici(dx*T[0]+dy*T[1]+dz*T[2], dx*N_[0]+dy*N_[1]+dz*N_[2], dx*B[0]+dy*B[1]+dz*B[2], 23, 1.75)
        return U(d, m, db, mb)
    def hud(self, t):
        a, v = self._aci(t); return _t("hız: {v} km/sa   tırmanma: {a} derece").format(v=f"{v*3.6:.0f}", a=f"{math.degrees(a):.0f}")
    def cam(self, t):
        tr = self._th(t)*0.62; u = ease(t/self.dur)
        return camera((1.2*math.sin(tr), 5.2-0.6*u, 3.6-0.8*u), (7.6*math.sin(tr), -2.1, -7.6*math.cos(tr)), 1.42)
    def labels(self, t):
        k = t/self.dur; u, v = self._durum(t); a, _ = self._aci(t); L = []; P = self._yer(self._th(t), a, self.RO-0.6)
        if k < 0.30 and 0.1 < u < 0.85: L.append((P, _t("DÜZ GİTMEK İSTER")))
        if 0.37 < k < 0.58: L.append((self._yer(0.0, 1.5, self.RO), _t("YUKARI KIVRILAN KENAR")))
        if 0.66 < k < 0.93: L.append((P, _t("DUVAR İÇERİ İTER")))
        return L
    def particles(self, t):
        out = []; r = np.random.default_rng(6); n = 170; a, v = self._aci(t); th = (r.uniform(0, 2.9, n) + 0.9*t) % 2.9 - 1.45; f = r.uniform(-0.3, 0.3+0.55*a, n)
        out.append((np.array([self._yer(q, w, self.RO-0.22) for q, w in zip(th, f)]), np.full(n, ord('~')), np.array([0.02, 0.38, 0.80])))
        tr = self._th(t); k = t/self.dur; u = self._durum(t)[0]
        if k < 0.33 and 0.08 < u < 0.9:                                        # düz çizgi: teğet
            P = self._yer(tr, a, self.RO-0.9); T = np.array([math.cos(tr), 0, math.sin(tr)]); q = np.arange(3, 22)[:, None]*0.22; Q = P+T*q; out.append((np.concatenate([Q, Q+[0, 0.1, 0]]), np.full(2*len(Q), ord('>')), np.array([0.90, 0.20, 0.10])))
        if k > 0.64 and 0.1 < u < 0.95:                                        # duvarın itişi: içeri
            P = self._yer(tr, a, self.RO-1.0); D = np.array([-math.sin(tr), 0, math.cos(tr)]); q = (np.arange(2, 13)*0.24 + (t*1.2 % 0.24))[:, None]; Q = P+D*q; out.append((np.concatenate([Q, Q+[0.0, 0.12, 0], Q+[0, -0.12, 0]]), np.full(3*len(Q), ord('#')), np.array([0.90, 0.20, 0.10])))
        return out

# ---------- düz kanal: su birikir, hız kesilir + kapanış
class S5(Scene):
    dur = 13.0; maxd = 80.0; k = 0.75
    V0 = 9.0
    def _t1(self): return self.dur*0.10
    def _x(self, t):
        w = t-self._t1(); tau = 1.75
        return self.V0*w if w < 0 else self.V0*tau*(1-math.exp(-w/tau))
    def _v(self, t): w = t-self._t1(); return self.V0 if w < 0 else self.V0*math.exp(-w/1.75)
    def _hav(self, x): return np.where(x < 0, 0.33*(-x) - 0.6*(1-np.exp(np.clip(x, -20, 0)*0.55)), 0.0)
    def _yig(self, x, t):
        X = x-self._x(t); v = self._v(t)/self.V0; b = 0.95*v*ease((t-self._t1()*0.6)/0.5)
        return b*np.exp(-((X-1.9)/0.75)**2) - 0.10*v*np.exp(-((X+1.6)/1.6)**2)
    def sdf(self, x, y, z, t):
        yy = y - self._hav(x); W_ = 1.25
        d = np.maximum(box(np.zeros_like(x), yy-0.55, z, 9.0, 0.95, W_+0.18), -box(np.zeros_like(x), yy-1.2, z, 9.0, 1.2, W_)); d = np.maximum(np.maximum(d, np.abs(x-3)-19.0), np.where(z > W_-0.35, yy-0.10, -9.0)*0.8); m = np.where(np.abs(((x+40) % 4.0)-2.0) < 0.12, 20, 21).astype(np.int32)
        for s in (-1, 1): d, m = U(d, m, np.maximum(np.sqrt((yy-(1.52 if s < 0 else 0.10))**2+(z-s*(W_+0.09))**2)-0.13, np.abs(x-3)-19.0), full(x, 20))
        der = np.where(x < -1.5, 0.14, 0.14+0.34*np.clip((x+1.5)/2.5, 0, 1)) + self._yig(x, t)
        d, m = U(d, m, np.maximum(np.maximum(yy-der-0.03*np.sin(x*4-t*5), np.abs(z)-W_), np.maximum(-yy-0.1, np.abs(x-3)-19.0))*0.62, full(x, 3))
        d, m = U(d, m, y+1.7, full(x, 27))
        for q in (-9.0, -4.5, 0.5, 5.5, 10.5, 15.5): h = float(self._hav(np.array(q))); d, m = U(d, m, capsule(x, y, np.abs(z), (q, h-0.3, 0.8), (q, -1.7, 0.8), 0.14), full(x, 24))
        X = x-self._x(t); h0 = float(self._hav(np.array(self._x(t)))); e = 0.33*(1-ease((self._x(t)+2.5)/3.0)); c, s = math.cos(e), math.sin(e); Yb = y-h0-0.16; db, mb = binici(c*X-s*Yb, s*X+c*Yb, z, 20, 1.6)
        return U(d, m, db, mb)
    def hud(self, t): return _t("hız: {v} km/sa").format(v=f"{self._v(t)*3.6:.0f}")
    def cam(self, t):
        X = self._x(t); u = ease(t/self.dur)
        return camera((X+3.8-1.6*u, 3.9+0.5*u, 8.4-0.6*u), (X+0.6, -0.55, 0), 1.42)
    def labels(self, t):
        k = t/self.dur; X = self._x(t); L = []
        if 0.10 < k < 0.34: L.append((np.array([X+3.6, 0.5, 0.9]), _t("DÜZ KANAL")))
        if 0.34 < k < 0.70: L.append((np.array([X+1.9, 0.5+0.9*self._v(t)/self.V0, 0.6]), _t("SU ÖNDE BİRİKİR")))
        return L
    def particles(self, t):
        v = self._v(t)/self.V0; w = t-self._t1()
        if w < -0.4 or v < 0.05: return []
        X = self._x(t); n = int(320*v); r = np.random.default_rng(9); f = (r.uniform(0, 1, n)+t*1.5) % 1; a = r.uniform(-1.2, 1.2, n); g = r.uniform(0.6, 1.5, n)*math.sqrt(v)
        P = np.stack([X+1.7+f*1.3*np.cos(a)*g, 0.7+3.4*g*f*(1-f)+0.2*v, f*1.9*np.sin(a)*g], 1); return [(P, np.where(r.uniform(0, 1, n) < 0.5, ord('o'), ord("'")), np.array([0.05, 0.45, 0.90]))]
    def extra(self, t, ch, col, dist):
        bulut(ch, col, dist, t)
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
