"""Makinenin İçinde 14 · Silecek. Kaynak: HowStuffWorks 'How Windshield Wipers Work' (sonsuz vida torku yaklaşık 50 kat artırır, hızı 50 kat düşürür; kısa kol + uzun çubuklar; devre, silecek en alta inene kadar akımı sürdürür), 49 CFR 571.104 (hızlı kademe dakikada en az 45 gidiş-geliş), US 743.801 'Window-cleaning device', Mary Anderson (10.11.1903, elle çevrilen kol), RAC ve AAA (donmuş silecek çalıştırılmaz). 45 × 60 = 2.700. Ölçüler temsilî. Kamera -y, z yukarı; mekanizma x-z düzleminde."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ortak3b import *
import ortak3b as O
from gunluk3b import *
from yuzey import *
P1, P2 = Vector((-18, 0, 0)), Vector((1, 0, 0)); RR = 4.2; RK = 3.0; LR = 13.; FM = math.radians(-120)    # mafsallar, sallanan kol, krank, çubuk
_pm = (P2.x + RR * math.cos(FM), P2.z + RR * math.sin(FM)); CX, CZ = _pm[0] + LR * math.cos(math.radians(-30)), _pm[1] + LR * math.sin(math.radians(-30)); RG = 5.2; ZV = CZ - RG - .95
def bag(k):
    """krank açısı k -> (krank pimi, sallanan kolun açısı)"""
    ax, az = CX + RK * math.cos(k), CZ + RK * math.sin(k); dx, dz = ax - P2.x, az - P2.z; h = math.hypot(dx, dz); q = math.acos(cl((RR * RR + h * h - LR * LR) / (2 * RR * h), -1, 1)); a = math.atan2(dz, dx) - q
    return (ax, az), a
_a = np.array([(bag(k)[1] + 2 * PI) % (2 * PI) for k in np.linspace(0, 2 * PI, 721)]); A0, A1 = _a.min(), _a.max(); K0 = np.linspace(0, 2 * PI, 721)[int(_a.argmin())]     # park: silecek en altta
def sil(don): return (bag(K0 + don)[1] + 2 * PI) % (2 * PI) - A0 + .05     # sileceğin açısı (0 = yatık)
def ham(t):
    """set 0 yağmurda araba · 1 stüdyo · 2 tramvay 1903 | don: krank açısı (rad), 2π = bir gidiş-geliş"""
    i, u, s = seg(t); T = D[i]; w = 2 * PI / 1.333; d = dict(i=i, u=u, s=s, set=1, don=w * s, vid=9., buz=0., kap=0., akim=1., sars=0., bek=1.)
    if i in (0, 1): d.update(set=0)
    elif i == 2: d.update(set=0 if u < .42 else 1, don=0. if u >= .42 else w * (T_[1] + s) * 0, kap=sm(.10, .40, u))
    elif i == 3: d.update(don=.9 + .5 * u)
    elif i == 4: d.update(don=1.2 + 2 * PI * .44 * u, vid=50.)
    elif i == 5: d.update(don=2 * PI / 2.0 * s)
    elif i in (6, 7): d.update(don=2 * PI / 1.8 * s)
    elif i == 8:
        n = 2 * PI; b = .24; h0 = 2 * PI / 1.8; top = h0 * T * .60; hed = math.ceil(top / n) * n; q = min(1, u / .60); d.update(don=hed * q - (hed - top) * 0, akim=1. if u < .60 else 0., bek=1. if u < b else 0.)
    elif i == 9: d.update(set=2, don=2 * PI / 1.9 * s)
    elif i == 10: d.update(set=0)
    elif i == 11: d.update(set=0, buz=1., don=.16 + .05 * math.sin(s * 60) * (.25 < u < .62), sars=.05 if .25 < u < .62 else 0.)
    elif i == 12: d.update(don=w * s)
    return d
T_ = T0; S = [ham(f / FPS) for f in range(NF)]
def saydam(ad, c, al, em=0., ro=.08):
    m, b = mat(ad, c, 0, ro, .5, em); b.inputs['Alpha'].default_value = al; return m
CAMS = saydam('cams', (.45, .75, .95), .13); DAMLA = saydam('damla', (.72, .88, 1.), .46); YAG = saydam('yag', (.80, .90, 1.), .42, .3); KARM = mat('karm', (.93, .95, .98), 0, .7)[0]; BUZM = saydam('buzm', (.78, .90, 1.), .42, 0, .35)
KIRM = mat('kirm', (.85, .04, .02), .1, .3, .6)[0]; TURK = mat('turk', (.02, .55, .60), .1, .32, .6)[0]; SAR2 = mat('sar2', (.95, .55, .02), .1, .32, .6)[0]; LAST = mat('last', (.02, .02, .022), 0, .55)[0]; KOLS = mat('kols', (.10, .11, .13), 0, .35, .5)[0]; DISM = mat('dism', (.85, .56, .20), .85, .30)[0]; MOTM = mat('motm', (.10, .24, .55), .2, .34, .6)[0]; TEPM = mat('tepm', (.06, .075, .10), .1, .5, bump=.1)[0]; BAKR = mat('bakr', (.85, .36, .14), 1, .25)[0]
KAPM = mat('kapm', (.008, .13, .36), .3, .28, 1., var=.02)[0]; GRIM = mat('grim', (.27, .32, .40), 0, .8)[0]; BINA = [mat(f'bina{k}', c, 0, .8)[0] for k, c in enumerate(((.24, .28, .36), (.30, .30, .36), (.20, .26, .34)))]; PENC = mat('penc', (1, .78, .35), 0, .5, 0, .8)[0]; YOLM = mat('yolm', (.07, .08, .10), 0, .22, .3, bump=.15, bs=.6)[0]; FARM = mat('farm', (1, .93, .75), 0, .3, 0, 2.2)[0]; GOM = mat('gomlek', (.95, .52, .05), 0, .7, bump=.2, bs=4)[0]; ICM = mat('icm', (.10, .11, .14), 0, .7)[0]
AHS = mat('ahs', (.40, .17, .06), 0, .45, .3, bump=.2, bs=2, aniso=(4, .4, 4))[0]; TRMV = mat('trmv', (.55, .06, .04), 0, .36, .6)[0]; GEC = mat('gec', (.30, .34, .42), 0, .9)[0]; LACI = mat('laci', (.05, .08, .20), 0, .7)[0]
def ekx(ad, pts, x0, x1, m, g, bev=.6):
    """y-z çokgenini x boyunca uzatır"""
    o = ekst(ad, [(a, b) for a, b in pts], x0, x1, m, g, bev)
    for v in o.data.vertices: x, y, z = v.co; v.co = (y, x, z)
    import bmesh; bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
def cogul(ad, asil, n, g):
    q = [asil]
    for k in range(n - 1): q.append(ekle(bpy.data.objects.new(ad, asil.data), g))
    return q
def cubuk(ad, L, w, m, g, y=0., kal=.7, uc=1.25):
    """iki ucu gözlü düz çubuk: (0,0) -> (L,0); y: orta düzlem"""
    n = 10; p = [(-uc * math.sin(PI * k / n), uc * math.cos(PI * k / n)) for k in range(n + 1)] + [(uc * .9, -w), (L - uc * .9, -w)] + [(L + uc * math.sin(PI * k / n), -uc * math.cos(PI * k / n)) for k in range(n + 1)] + [(L - uc * .9, w), (uc * .9, w)]
    q = [ekst(ad, p, y - kal / 2, y + kal / 2, m, g, .10)] + [silx('gz', y - kal / 2 - .25, y + kal / 2 + .2, .55, 0, KROM, g, x=x, eks='Y', n=28) for x in (0, L)]; return ebeveyn(ad, *q)
def cevir(o, a): o.rotation_euler = (0, -a, 0)      # x-z düzleminde +a (saat yönü tersi, kameradan)
# ---- SİLECEK + CAM (her iki sette) ----
a_ = []
CMG = nesne('cam', [(-23, -2, 1), (24, -2, 1), (22, -2, 25.5), (-21.5, -2, 25.5)], [(0, 1, 2, 3)], [CAMS], None, False); ekle(CMG, 'camg'); a_.append(CMG)
def silecek(g, ad='SIL', L0=4., L1=21., m=KOLS):
    o_ = (L0 + L1) / 2; q = [ekst('sk', [(-1.1, -.9), (1.6, -.95), (o_, -.32), (o_, .32), (1.6, .95), (-1.1, .9)], -4.7, -4.0, m, g, .12), silx('sg', -5.0, -2.2, 1.25, 0, m, g, x=0, eks='Y', n=36), silx('sg2', -5.3, -5.0, .7, 0, KROM, g, x=0, eks='Y', n=6)]
    q += [ekst('sb', [(L0, -.12), (o_ - 1.2, .55), (o_ + 1.2, .55), (L1, -.12), (L1, -.42), (L0, -.42)], -3.6, -3.05, m, g, .06), kutu('sl', (L0 - .3, -3.45, -.95), (L1 + .3, -2.1, -.35), LAST, g, .04), kutu('st', (o_ - .8, -4.5, -.4), (o_ + .8, -3.2, .5), m, g, .1)]
    return ebeveyn(ad, *q)
SL1, SL2 = silecek('sil'), silecek('sil'); SL1.location, SL2.location = P1, P2; a_ += [SL1, SL2]
CER = [boru('cer', [(-23.6, -2, .4), (-22, -2, 26), (22.6, -2, 26), (24.6, -2, .4)], .75, TEPM, 'cerc'), kutu('cera', (-24.4, -2.9, -1.4), (25.4, .6, .9), TEPM, 'cerc', .3)]; a_ += CER
# ---- MEKANİZMA ---- y: çark 0..1.6, krank -.6, çubuk1 -1.5, çubuk2 -.6 (sallanan kollar arada)
m_ = []
nD = 50; cp = []
for k in range(nD):
    for q, r in ((-.46, RG - .42), (-.18, RG + .06), (.18, RG + .06), (.46, RG - .42)): a = 2 * PI * (k + q) / nD; cp.append((r * math.cos(a), r * math.sin(a)))
CARK = ebeveyn('CARK', ekst('crk', cp, 0, 1.7, DISM, 'mek', .03), silx('cg', -.3, 2.0, 1.5, 0, CELIK, 'mek', x=0, eks='Y'), *[silx('cd', -.12, .1, .75, 2.9 * math.sin(a), TEPM, 'mek', x=2.9 * math.cos(a), eks='Y', n=28) for a in np.arange(6) * PI / 3 + .5]); CARK.location = (CX, 0, CZ); m_.append(CARK)
KRNK = cubuk('KRNK', RK, .95, KIRM, 'mek', -.75, .7, 1.2); KRNK.location = (CX, 0, CZ); m_.append(KRNK)
CB1 = cubuk('CB1', LR, .42, SAR2, 'mek', -1.65, .6, 1.05); m_.append(CB1); CB2 = cubuk('CB2', P2.x - P1.x, .42, TURK, 'mek', -2.45, .55, 1.05); m_.append(CB2)
SK1 = cubuk('SK1', RR, .7, CELIK, 'mek', -.85, .7, 1.2); SK1.location = P1; SK2 = cubuk('SK2', RR, .7, CELIK, 'mek', -.85, .7, 1.2); SK2.location = P2; m_ += [SK1, SK2]
for p in (P1, P2): m_ += [silx('mil', -4.2, 2.6, .55, 0, KROM, 'mek', x=p.x, eks='Y', n=28), silx('yat', .4, 2.4, 1.5, 0, TEPM, 'mek', x=p.x, eks='Y', n=36)]
# gövde plakası, vida, motor
m_ += [boru('tasiyici', [(P1.x, 2.2, 0), (P2.x, 2.2, 0), (CX - 1, 2.2, CZ + 1.5)], .85, TEPM, 'mek'), silx('gvd', 1.9, 3.1, RG + 1.9, CZ, TEPM, 'mek', x=CX, eks='Y', n=72)]
VX0, VX1 = CX - 6.2, CX + 5.2; vp = []
for k in range(361): a = 2 * PI * 13 * k / 360; vp.append((lerp(-4.2, 4.2, k / 360), .82 * math.cos(a), .82 * math.sin(a)))
VID = ebeveyn('VID', boru('vh', vp, .21, KROM, 'mek'), silx('vm', -7., 5.6, .74, 0, CELIK, 'mek', n=32), kutu('vi', (-6.6, -.95, -.18), (-5.2, -.6, .18), KIRM, 'mek', 0)); VID.location = (CX, .85, ZV); m_.append(VID)
MX1 = CX - 7.; MX0 = MX1 - 13; m_ += [silx('mt', MX0, MX1, 3.1, ZV, MOTM, 'mek', y=.85, n=64), silx('mt1', MX1, MX1 + .9, 2.2, ZV, KROM, 'mek', y=.85, n=48), silx('mt2', MX0 - .9, MX0, 2.6, ZV, KOYU, 'mek', y=.85, n=48), silx('mt3', MX0 + 2.0, MX0 + 2.6, 3.18, ZV, CELIK, 'mek', y=.85, n=64), silx('mt4', MX1 - 2.6, MX1 - 2.0, 3.18, ZV, CELIK, 'mek', y=.85, n=64), kutu('vyt', (CX + 5.4, -.6, ZV - 1.3), (CX + 6.6, 2.6, ZV + 1.3), TEPM, 'mek', .2)]
KBL = [boru('kbl', [(MX0 - .6, .85 + k, ZV + k * .8), (MX0 - 4, .85, ZV + 1 + k), (MX0 - 6.5, 1, ZV + 6 + k * 1.2), (MX0 - 6.8, 2, ZV + 11 + k)], .3, c, 'mek') for k, c in ((0, KIRM), (.9, KOYU))]; m_ += KBL
# park anahtarı: çarkın önünde bakır halka (bir boşluklu) ve parmak
hal = [(3.95 * math.cos(a), -.16, 3.95 * math.sin(a)) for a in np.linspace(.20, 2 * PI - .20, 90)]; HLK = ebeveyn('HLK', boru('hl', hal, .24, BAKR, 'park')); HLK.location = (CX, 0, CZ); m_.append(HLK)
FA = math.radians(28); FP = (CX + 3.95 * math.cos(FA), CZ + 3.95 * math.sin(FA)); PRM = ebeveyn('PRM', boru('pr', [(0, -.5, 0), (2.6, -.9, 2.2), (4.6, -.4, 3.0)], .26, KROM, 'park'), kure('pru', .5, KROM, 'park', 20), kutu('prk', (3.8, -1.2, 2.0), (6.4, .8, 4.2), KOYU, 'park', .2)); PRM.location = (FP[0], -.35, FP[1]); m_.append(PRM); LMB = kure('lmb', .75, mat('lmb', (.1, 1, .25), 0, .3, 0, 2.5)[0], 'park', 20); LMB.location = (FP[0] + 5.2, -1.4, FP[1] + 5.0); m_.append(LMB); LMK = kure('lmk', .75, mat('lmk', (.35, .02, .01), 0, .3, .4)[0], 'park', 20); LMK.location = LMB.location; m_.append(LMK)
ISZ = boru('isz', [(RK * math.cos(a), -2.3, RK * math.sin(a)) for a in np.linspace(0, 2 * PI, 61)[:-1]], .10, mat('iz', (1, .45, .12), 0, .3, 0, 2.)[0], 'iz', True); ISZ.location = (CX, 0, CZ); m_.append(ISZ)
AS = ebeveyn('AS', *a_, *m_); ZB = 35.
kutu('stt', (-24, -6, 0), (24, 8, 2.4), KOYU, 'stand', .6); [kutu('sta', (x - .8, 2.6, 2), (x + .8, 4.4, ZB - 1), KOYU, 'stand', .3) for x in (-21, 21)]
# ---- YAĞMURDA ARABA ---- cam eğik, tabanı z=35
ekx('kaput', [(-1.5, 34), (-32, 31.5), (-44, 27.5), (-47.5, 21), (-47.5, 11), (-1.5, 9)], -26, 26, KAPM, 'arac', 1.6)
for x in (-1, 1): a, b = sorted((x * 25, x * 29.5)); ekx('camur', [(-1, 33), (-32, 30), (-43, 26), (-46, 20), (-46, 9), (-36, 9), (-34, 14), (-28, 17.5), (-22, 14), (-20, 9), (-1, 9)], a, b, KAPM, 'arac', 1.3); silx('tek', *sorted((x * 23, x * 29)), 7.6, 7.6, LASTIK, 'arac', y=-28, n=64); silx('jnt', *sorted((x * 28.6, x * 29.4)), 4.6, 7.6, CELIK, 'arac', y=-28, n=40); elips(FARM, 'arac', (4.2, 2.2, 2.7), (x * 20, -46.4, 24.2), 32); silx('fcr', -48.2, -45, 3.2, 24.2, KROM, 'arac', x=x * 20, eks='Y', n=40).scale = (1.42, 1, 1); kutu('yan', (min(x * 26, x * 29.5), -1, 9), (max(x * 26, x * 29.5), 70, 34.5), KAPM, 'arac', 1.2); boru('drk', [(x * 26.2, -2, 34), (x * 23.8, 11.4, 60.5)], 1.5, KAPM, 'arac'); boru('drk2', [(x * 26.2, 60, 34), (x * 23.8, 52, 60.5)], 1.6, KAPM, 'arac'); e = elips(KAPM, 'arac', (3.6, 2.2, 2.8), (x * 32, 1, 38.5), 28); boru('ayk', [(x * 27, 1, 36), (x * 30, 1, 37.5)], .8, KOYU, 'arac')
kutu('izg', (-14, -48.4, 15), (14, -46.6, 22), KOYU, 'arac', .8); [kutu('izc', (-13, -48.9, z), (13, -48.2, z + .7), KROM, 'arac', .15) for z in (16.4, 18.4, 20.4)]; kutu('tmp', (-29.5, -50.5, 7), (29.5, -44, 13.5), PLST, 'arac', 1.4); kutu('plk', (-8, -51, 8.4), (8, -50.4, 12.2), BEYAZP, 'arac', .2); kutu('tvn', (-24.6, 10.6, 59.6), (24.6, 56, 62.6), KAPM, 'arac', 1.4); kutu('icz', (-26, 0, 9), (26, 60, 24), ICM, 'arac', .5); kutu('ica', (-26, 57, 24), (26, 60, 60), ICM, 'arac', .5); kutu('gog', (-25, 1.5, 28), (25, 10, 35), PLST, 'arac', 1.6)
KPS = ebeveyn('KPS', kutu('izg2', (-25, -3.6, 32.8), (25.4, 1.4, 34.7), PLST, 'arac', .5), *[kutu('izl', (x, -3.4, 34.6), (x + .5, .4, 34.95), KOYU, 'arac', 0) for x in np.arange(-22, 23, 1.6)])
for x in (-11.5, 11.5): kutu('klt', (x - 7, 36, 22), (x + 7, 42, 48), mat(f'klt{x}', (.26, .10, .05), 0, .7)[0], 'arac', 2.); kutu('kltb', (x - 4, 37, 48.6), (x + 4, 41, 56), ICM, 'arac', 1.5)
ADM, KFM = adam3('arac', GOM, True); ADM.scale = (2.35,) * 3; ADM.location = (11.5, 26, 28.5); DIR = ebeveyn('DIR', boru('dr', [(6.2 * math.cos(a), 0, 6.2 * math.sin(a)) for a in np.linspace(0, 2 * PI, 49)[:-1]], .75, KOYU, 'arac', True), kutu('drg', (-5.8, -.5, -.9), (5.8, .5, .9), KOYU, 'arac', .3)); DIR.location = (11.5, 11.5, 37.5); DIR.rotation_euler = (-.35, 0, 0); KL = [kol3('arac', GOM, 1.35, 1.8) for _ in range(2)]
kutu('gokp', (-160, 118, -10), (160, 120, 190), GRIM, 'dis', 0); kutu('yer', (-160, -140, -1), (160, 118, 0), YOLM, 'dis', 0); [kutu('ser', (-1.2, y, 0), (1.2, y + 14, .06), BEYAZP, 'dis', 0) for y in ()]
rg = np.random.default_rng(4)
for k, (x, w, h) in enumerate(((-62, 24, 82), (-36, 22, 58), (-12, 22, 96), (13, 24, 70), (39, 24, 106), (64, 22, 64))):
    kutu('bin', (x - w / 2, 88 + 3 * (k % 2), 0), (x + w / 2, 110, h), BINA[k % 3], 'dis', .4)
    for zz in np.arange(16, h - 6, 9.):
        for xx in np.arange(x - w / 2 + 3, x + w / 2 - 3, 5.2):
            if rg.random() < .42: kutu('pn', (xx, 87.6 + 3 * (k % 2), zz), (xx + 2.8, 88.2 + 3 * (k % 2), zz + 4.4), PENC, 'dis', 0)
YG = cogul('yg', boru('yg', [(0, 0, 0), (.35, 0, 4.4)], .055, YAG, 'yagmur'), 150, 'yagmur'); YF = rg.random((150, 5)); KRS = cogul('kr', kure('kr', .5, KARM, 'kar', 10), 110, 'kar')
# camdaki damlalar: silecek geçince silinir, sonra yeniden büyür
nD_ = 420; DF = rg.random((nD_, 4)); DX = -22 + 45 * DF[:, 0]; DZ_ = 1.6 + 23.4 * DF[:, 1]; dm = kure('dm', .34, DAMLA, 'damla', 12); dm.scale = (1, .45, 1); DM = cogul('dm', dm, nD_, 'damla'); BU = {}
for o in DM: o.parent = AS
SA = np.array([sil(d['don']) for d in S])
def _boy(P, L0, L1, i0, sa, bk):
    """her kare için damla boyu (0..1)"""
    dx, dz = DX - P.x, DZ_ - P.z; r = np.hypot(dx, dz); a = np.arctan2(dz, dx); ic = (r > L0) & (r < L1); B = np.ones((NF, nD_)) * 1.; son = np.full(nD_, -9.)
    for f in range(NF):
        if f and S[f]['i'] != S[f - 1]['i'] and S[f]['i'] not in (1,): son[:] = np.where((a > .05) & (a < sa.max()), -1.2 + 1.2 * DF[:, 2], -9)
        if f and S[f]['i'] == S[f - 1]['i']: lo, hi = min(sa[f], sa[f - 1]) - .03, max(sa[f], sa[f - 1]) + .03; g = ic & (a > lo) & (a < hi); son[g] = f / FPS
        B[f] = np.where(ic, np.clip((f / FPS - son - .10 - .7 * DF[:, 3]) / bk, 0, 1), 1)
    return B
DB = np.minimum(_boy(P1, 3.9, 21.2, 0, SA, 1.4), _boy(P2, 3.9, 21.2, 0, SA, 1.4))
# buz: camın altında ve sileceklerin üstünde
bz = [elips(BUZM, 'buz', (1.0 + 1.6 * a, .55, .5 + .7 * b), (-22 + 45 * k / 46, -3.2, 1.6 + 1.3 * c), 14) for k, (a, b, c) in enumerate(rg.random((47, 3)))] + [elips(KARM, 'buz', (2.0 + 2.0 * a, 1.1, .9 + .8 * b), (-22 + 45 * k / 14, -3.4, .8), 16) for k, (a, b) in enumerate(rg.random((15, 2)))]
bz += [elips(BUZM, 'buz', (.8 + 1.5 * a, .3, .6 + 1.2 * b), (-21 + 42 * c, -2.3, 3 + 21 * e), 12) for a, b, c, e in rg.random((60, 4))]
bz += [elips(KARM, 'buz', (.25 + .5 * a, .15, .25 + .5 * b), (-21.5 + 44 * c, -2.35, 1.5 + 23 * e ** 1.4), 8) for a, b, c, e in rg.random((190, 4))]
_fr = nesne('frost', [(-23, -2.2, 1), (24, -2.2, 1), (22, -2.2, 25.5), (-21.5, -2.2, 25.5)], [(0, 1, 2, 3)], [saydam('frostm', (.85, .93, 1.), .27, 0, .8)], None, False); ekle(_fr, 'buz'); bz.append(_fr)
for o in bz: o.parent = AS
KRK = [kutu('kmo', (-25, -46, 31.5), (25, -4, 34.2), KARM, 'buz2', 1.3)]; KRK[0].rotation_euler = (.055, 0, 0); KRK[0].location.z = 1.2; kutu('ktv', (-24, 11, 62), (24, 56, 65), KARM, 'buz2', 1.4)
# ---- TRAMVAY 1903 ----
Tz = 40.
for a, b in (((-26, 0, 6), (26, 4, Tz - 3)), ((-26, 0, Tz + 26), (26, 4, Tz + 36)), ((-26, 0, Tz - 3), (-16, 4, Tz + 26)), ((16, 0, Tz - 3), (26, 4, Tz + 26))): kutu('trg', a, b, TRMV, 'trm', .6)
for a, b in (((-17.4, -.8, Tz - 4.4), (17.4, 1, Tz - 2.4)), ((-17.4, -.8, Tz + 25.4), (17.4, 1, Tz + 27.4)), ((-17.2, -.5, Tz - 3), (-15.4, .9, Tz + 26)), ((15.4, -.5, Tz - 3), (17.2, .9, Tz + 26))): kutu('trc', a, b, AHS, 'trm', .3)
tc_ = nesne('tcam', [(-16, .8, Tz - 3), (16, .8, Tz - 3), (16, .8, Tz + 26), (-16, .8, Tz + 26)], [(0, 1, 2, 3)], [CAMS], None, False); ekle(tc_, 'trm'); kutu('trt', (-30, -4, Tz + 36), (30, 40, Tz + 39), AHS, 'trm', 1.); silx('tfr', -3, 0, 4.6, 20, PIRINC, 'trm', x=0, eks='Y', n=48); silx('tf2', -3.3, -2.9, 3.6, 20, FARM, 'trm', x=0, eks='Y', n=48); kutu('trs', (-26, -.5, 28), (26, .1, 29.6), PIRINC, 'trm', .2); kutu('tra', (-27, -5, 4), (27, 4, 9), KOYU, 'trm', .8); kutu('ark', (-26, 38, 6), (26, 40, Tz + 36), mat('arkp', (.30, .20, .12), 0, .8)[0], 'trm', 0)
kutu('tgk', (-160, 88, -10), (160, 90, 190), GEC, 'trm', 0); kutu('tky', (-160, -140, -1), (160, 88, 0), KARM, 'trm', 0); [boru('ray', [(x, -120, .3), (x, 0, .3)], .5, CELIK, 'trm') for x in (-14, 14)]
AD9, KF9 = adam3('trm', LACI); AD9.scale = (2.5,) * 3; AD9.location = (-8, 16, Tz - 12.5); sp = [torna('spk', [(0, 1.5), (2.75, 1.5), (3.2, 2.6), (3.0, 3.4), (0, 3.6)], LACI, 'trm', r=.2, n=40), ekst('sps', [(-2.4, 1.3), (2.4, 1.3), (2.2, 1.7), (-2.2, 1.7)], -3.7, -1.6, KOYU, 'trm', .1)]
for o in sp: o.parent = KF9
KL9 = [kol3('trm', LACI, 1.5, 2.0) for _ in range(2)]; TS = silecek('trm', 'TS', 3.5, 22.5, AHS); TSP = Vector((0, 3.2, Tz - 1.6)); TS.location = TSP; TKL = ebeveyn('TKL', cubuk('tkc', 7.5, .6, PIRINC, 'trm', 0, .8, 1.), silx('tks', -2.6, 1.6, .9, 0, AHS, 'trm', x=7.5, eks='Y', n=28)); TKL.location = (0, 6.5, Tz - 1.6 + 5)
silx('tml', -2, 7, .5, Tz - 1.6, PIRINC, 'trm', x=0, eks='Y', n=20); KD = cogul('kd', kure('kd', .62, KARM, 'trm', 10), 150, 'trm'); KX = rg.random((150, 4))
isik3('dis', (-40, -90, 90), (0, 0, 40), 60, 30000, (.80, .90, 1)); isik3('dis', (40, -60, 40), (0, -10, 34), 30, 7000, (1, .88, .70)); isik3('arac', (0, 4, 57), (8, 30, 40), 16, 2600, (1, .90, .75)); isik3('dis', (0, 40, 130), (0, 100, 40), 60, 20000, (.75, .85, 1)); isik3('trm', (-40, -90, 90), (0, 0, 40), 50, 36000, (.85, .92, 1)); isik3('trm', (0, 14, Tz + 33), (-4, 18, Tz), 16, 2600, (1, .80, .50)); isik3('mek', (6, -60, ZB - 4), (0, 0, ZB - 6), 28, 9000)
ortam(); yuzey_uygula(haric=('zemin', 'duvar', 'ten', 'sac', 'beyaz', 'cizgi', 'grim', 'bina0', 'bina1', 'bina2', 'yolm', 'karm', 'gec', 'arkp', 'icm'))
CW_ = (CX, 0, ZB + CZ)
KAM[:] = [(0, 0, 1, (-22, -150, 62), (0, 0, 38), (-8, -98, 58), (1, 0, 44), 46, 46, 13), (1, 0, 1, (14, -92, 54), (1, 0, 45), (4, -76, 54), (0, 0, 46), 46, 46, 12), (2, 0, .42, (-4, -90, 62), (0, 0, 42), (0, -58, 62), (1, -3, 38), 46, 46, 12), (2, .42, 1, (-8, -112, ZB + 6), (0, 0, ZB + 2), (4, -106, ZB + 4), (0, 0, ZB + 2), 46, 46, 12),
 (3, 0, 1, (-8, -98, ZB + 2), (.6, 0, ZB - 5), (5, -92, ZB), (.6, 0, ZB - 5), 46, 46, 12), (4, 0, 1, (CX - 12, -52, ZB + CZ + 8), (CX - 4, 0, ZB + CZ - 1), (CX - 4, -40, ZB + CZ + 5), (CX - 2.4, 0, ZB + CZ - 2), 46, 46, 9), (5, 0, 1, (CX - 8, -48, ZB + CZ + 8), (CX - 5, 0, ZB + CZ + 3), (CX - 5, -42, ZB + CZ + 7), (CX - 5.4, 0, ZB + CZ + 3.6), 46, 46, 9),
 (6, 0, 1, (-2, -56, ZB + 4), (5, 0, ZB + 1), (6, -72, ZB + 8), (5, 0, ZB + 5), 46, 46, 10), (7, 0, 1, (10, -108, ZB + 8), (.6, 0, ZB + 2), (-6, -100, ZB + 6), (.6, 0, ZB + 2), 46, 46, 12), (8, 0, .5, (4, -92, ZB + 6), (4, 0, ZB + 1), (6, -70, ZB + 4), (6, 0, ZB - 2), 46, 46, 11), (8, .5, 1, (6, -70, ZB + 4), (6, 0, ZB - 2), (5, -78, ZB + 5), (5, 0, ZB + 1), 46, 46, 11),
 (9, 0, 1, (-14, -104, Tz + 14), (0, 4, Tz + 5), (8, -84, Tz + 13), (0, 4, Tz + 8), 46, 46, 13), (10, 0, 1, (18, -88, 50), (1, 0, 45), (0, -78, 54), (1, 0, 45), 46, 46, 12), (11, 0, 1, (-14, -92, 58), (0, 0, 43), (-3, -64, 54), (0, 0, 42), 46, 46, 12), (12, 0, 1, (-10, -112, ZB + 8), (.6, 0, ZB + 2), (8, -104, ZB + 5), (.6, 0, ZB + 2), 46, 46, 12)]
def kur(f):
    d = S[f]; i, u, s = d['i'], d['u'], d['s']; se = d['set']; t = f / FPS; ar = se == 0; st = se == 1; k = K0 + d['don']; (ax, az), a = bag(k); w = sil(d['don']); d['w'] = w; d['tur'] = d['don'] / (2 * PI)
    for g, v in dict(ortam=st, arac=ar, dis=ar, yagmur=ar and not d['buz'], kar=(ar and d['buz'] > 0) or se == 2, damla=ar and not d['buz'], buz=ar and d['buz'] > 0, buz2=ar and d['buz'] > 0, camg=se != 2, sil=se != 2, mek=st, cerc=st, stand=st, park=st and i == 8, iz=st and i == 5, trm=se == 2).items(): grup(g, bool(v))
    AS.location = (0, 0, ZB); AS.rotation_euler = (-.46 if ar else 0, 0, 0); cevir(SL1, w); cevir(SL2, w); KPS.location = (0, -2 * d['kap'], 9 * d['kap'])
    if st:
        cevir(KRNK, k); cevir(CARK, k); cevir(HLK, K0 + d['don'] - K0 + FA); cevir(SK1, a); cevir(SK2, a); px, pz = P2.x + RR * math.cos(a), P2.z + RR * math.sin(a); CB1.location = (px, 0, pz); cevir(CB1, math.atan2(az - pz, ax - px)); CB2.location = (P1.x + RR * math.cos(a), 0, P1.z + RR * math.sin(a))
        VID.rotation_euler = (d['don'] * d['vid'] if d['vid'] == 50. else d['don'] * 9.3, 0, 0); LMB.hide_render = not (i == 8 and d['akim']); LMK.hide_render = not (i == 8 and not d['akim']); b = d['don'] % (2 * PI); bos = min(b, 2 * PI - b) < .16; PRM.location.y = -.35 + (.30 if bos else 0)
    if ar:
        for n, o in enumerate(DM): b = DB[f][n] * (.55 + .9 * DF[n, 3]); y = (DF[n, 2] * 3 + t * .5 * DF[n, 3]) % 3 if DB[f][n] >= 1 and DF[n, 3] > .7 else 0; o.location = (DX[n], -2.15, DZ_[n] - y * .3); o.scale = (b, .45 * b, b * 1.15)
        for n, o in enumerate(YG): r = YF[n]; q = (t * (1.5 + .5 * r[0]) + r[1]) % 1; o.location = (-46 + 92 * r[2] - 7 * q, -62 + 74 * r[3] ** .7 if r[2] < .5 else -60 + 48 * r[3], 88 * (1 - q)); o.scale = (1, 1, 1 + r[4])
        KFM.rotation_euler = (.05, 0, .25 * math.sin(t * .9)); DIR.rotation_euler = (-.35, .06 * math.sin(t * 1.3), 0); [kol_ayar(KL[n], (11.5 + x * 4.6, 24, 39), (11.5 + x * 5.8, 10.6, 38.5), (x * 1.6, 0, -2)) for n, x in enumerate((-1, 1))]
    if ar and d['buz'] or se == 2:
        for n, o in enumerate(KRS): r = YF[n]; q = (t * (.16 + .12 * r[0]) + r[1]) % 1; o.location = (-40 + 80 * r[2] + 3 * math.sin(t * 1.4 + n), -34 + 26 * r[3], 92 * (1 - q)); b = .4 + .8 * r[4]; o.scale = (b, b, b)
    if se == 2:
        w9 = PI / 2 + .86 * math.sin(d['don']); cevir(TS, w9); d['w'] = w9; cevir(TKL, w9); h = Vector((7.5 * math.cos(w9), 0, 7.5 * math.sin(w9))) + TKL.location + Vector((0, -.6, 0)); d['w'] = w9
        for n, o in enumerate(KD):
            x, z = -15 + 30 * KX[n, 0], -1 + 26.5 * KX[n, 1]; r = math.hypot(x, z - 1.4 + 1.4); a_n = math.atan2(z + .2, x); ic = 3.5 < r < 22.6 and abs(a_n - PI / 2) < .86; w0 = 2 * PI / 1.9; ph = math.asin(cl((a_n - PI / 2) / .86, -1, 1)); g = min(((d['don'] - ph) % (2 * PI)), ((d['don'] - (PI - ph)) % (2 * PI))) / w0; b = .95 * (.6 + .8 * KX[n, 2]) * (cl((g - .12) / 1.3) if ic else 1); o.location = (x, .45, Tz - 1.6 + z); o.scale = (b, .5 * b, b)
        AD9.rotation_euler = (0, 0, .05); KF9.rotation_euler = (.04, 0, .20 + .10 * math.sin(d['don'])); kol_ayar(KL9[0], (-3.5, 13, Tz), h, (2, -2, -2)); kol_ayar(KL9[1], (-12, 13, Tz), (-13, 7, Tz - 4), (-2, -2, -1))
    O.kamera(d, .97, d['sars']); bpy.context.view_layer.update(); W = lambda x, z, y=-1.5: tuple(AS.matrix_world @ Vector((x, y, z))); m = .5 * (CB1.location.x + ax); mz = .5 * (CB1.location.z + az)
    ANK.clear(); ANK.update(motor=W(MX0 + 6, ZV, -2.2), vida=W(CX + 2.5, ZV, 0), cark=W(CX + 3.6, CZ - 2.4, 0), kol=W(ax, az), merkez=W(CX, CZ), cub1=W(m, mz), cub2=W(CB2.location.x + 6, CB2.location.z, -2.5), cub2o=W(CB2.location.x + 9.5, CB2.location.z, -2.5), dip=W(CB1.location.x, CB1.location.z), mil=W(P2.x, 0, -5), sil1=W(P1.x + 13 * math.cos(w), 13 * math.sin(w), -4), sil2=W(P2.x + 13 * math.cos(w), 13 * math.sin(w), -4), uc2=W(P2.x + 21 * math.cos(w), 21 * math.sin(w), -4), parmak=W(FP[0], FP[1]), tsil=tuple(TS.matrix_world @ Vector((14, -4, 0))), tkol=tuple(TKL.matrix_world @ Vector((7.5, 0, 0))), lastik=W(P1.x + 16 * math.cos(w), 16 * math.sin(w), -3), cam=W(0, 14), lamba=W(FP[0] + 5.2, FP[1] + 5.))
    return d
def stilli(d):
    i, s, dd = d['i'], d['s'], D[d['i']]
    return (i == 3 and s > 1.5) or (i == 6 and 1.5 < s) or (i == 7 and s > 1.4) or (i == 9 and s > 1.1) or (i == 12 and s < 1.9)
if __name__ == '__main__': calistir(kur, stilli, ('set', 'don', 'w', 'akim', 'bek', 'buz', 'tur'))
