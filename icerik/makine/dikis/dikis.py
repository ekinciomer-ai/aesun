"""Makinenin İçinde 6 · Dikiş makinesi: kilit dikiş (döner çengel). Kaynak: US785168 (çengel her iğne vuruşunda 2 tur; ikinci tur boş, horoz ipi çekerken dişliler kumaşı iter); Firgelli (iğne ~2 mm geri kalkınca ilmek). Önden kesit y=0, kumaş +y yönünde ilerler; yandan kesit x=0. Ölçü abartılıdır."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ortak3b import *
import ortak3b as O
from gunluk3b import *
ZH, RH, RK = 13., 10., 7.9; YC = 3.; KU = 30.4; KA = 28.4; ORT = 29.4; DB = 4.; PC = .55
def ham(t):
    """p: dikiş çevrimi (0 iğne üstte, .5 altta), set 0 makine+terzi 1 kesit 3 elle dikiş 4 gömlek; yan: yandan kesit"""
    i, u, s = seg(t); d = dict(i=i, u=u, s=s, p=0., set=1, kap=1., yan=0, el=0., fl=0., sars=0.)
    if i == 0: d.update(set=0, p=s * 3.1)
    elif i == 1: d.update(set=3, el=sm(.02, .46, u)) if u < .54 else d.update(set=0, p=(s - .54 * D[1]) * 1.3)
    elif i == 2: d.update(p=0., kap=sm(.42, .86, u))
    elif i == 3: d.update(p=.02 + .06 * u)
    elif i == 4: d.update(p=lerp(.08, .50, sm(.0, .60, u)))
    elif i == 5: d.update(p=lerp(.50, .548, sm(.12, .52, u)) + .045 * sm(.68, 1, u))
    elif i == 6: d.update(p=lerp(.593, .90, sm(-.05, .88, u)))
    elif i == 7: d.update(yan=1, p=lerp(.885, 1.0, sm(.10, .80, u)))
    elif i == 8: d.update(yan=1, p=lerp(1.0, 1.52, u))
    elif i == 9: d.update(p=s * (.5 if u < .68 else 0) + (0 if u < .68 else .68 * D[9] * .5 + (s - .68 * D[9]) * 3.3))
    elif i == 10: d.update(set=4, fl=sm(.44, .66, u))
    elif i == 11: d.update(set=0, p=0. if u > .45 else .05)
    else: d.update(p=s * 1.1)
    return d
S = [ham(f / FPS) for f in range(NF)]
UST = mat('ustip', (1., .22, .01), 0, .55, .1, .35)[0]; ALT_ = mat('altip', (.02, .50, 1.), 0, .55, .1, .45)[0]
KM1 = mat('kumas1', (.10, .22, .46), 0, .9, bump=.6, bs=9)[0]; KM2 = mat('kumas2', (.72, .66, .52), 0, .9, bump=.6, bs=9)[0]; MKB = mat('makb', (.72, .74, .72), 0, .30, .8)[0]; MKT = mat('makt', (.03, .38, .36), 0, .32, .8)[0]
GOM = mat('gomlek', (.80, .36, .05), 0, .7, bump=.2, bs=4)[0]; AHS = mat('ahsap', (.36, .19, .07), 0, .5, .2, bump=.2, bs=3, var=.2, aniso=(.6, 6, 6))[0]; CGL = mat('cengel', (.92, .60, .10), 1, .22, var=.05, bs=9)[0]; ISM = mat('ism', (1, .85, .5), 0, .3, 0, 4)[0]; GMK = mat('gmk', (.62, .72, .82), 0, .85, bump=.4, bs=8)[0]
def yat(o, y=YC): o.rotation_euler = (PI / 2, 0, 0); o.location = (0, y, ZH); return o
# ---- önden kesit ----
[kutu(a_, p_, q_, m_, 'kesit', b_) for a_, p_, q_, m_, b_ in (('ysol', (-17, .4, 0), (-14.5, 18.9, KA - 1.75), MKB, .4), ('ysag', (30, .4, 0), (33, 18.9, KA - 1.75), MKB, .4), ('yalt', (-14.6, .45, .05), (30.1, 18.9, 2), MKB, .3), ('yarka', (-17, 19, 0), (33, 20, KA - 1.75), KOYU, .1), ('ysolk', (-16.8, .2, .2), (-14.7, .5, KA - 1.9), KESIT, 0), ('ysagk', (30.2, .2, .2), (32.8, .5, KA - 1.9), KESIT, 0), ('yaltk', (-14.65, .22, .22), (30.15, .5, 1.8), KESIT, 0))]
PLK = [kutu('pl1', (-17, .2, KA - 1.7), (-1.6, 20, KA), CELIK, 'plak', .1), kutu('pl2', (1.6, .2, KA - 1.7), (33, 20, KA), CELIK, 'plak', .1), kutu('pl3', (-1.6, 1.8, KA - 1.7), (1.6, 3, KA), CELIK, 'plak', .05), kutu('pl4', (-1.6, 11, KA - 1.7), (1.6, 20, KA), CELIK, 'plak', .05)]
KMS = {}
for ax, x0, x1 in (('sag', 0, 15), ('sol', -15, 0)):
    for ay, y0, y1 in (('arka', .0, 19), ('on', -16, 0)): KMS[ax + ay] = [kutu('ka', (x0, y0, KA), (x1, y1, ORT), KM1, 'km' + ax + ay, 0), kutu('kb', (x0, y0, ORT), (x1, y1, KU), KM2, 'km' + ax + ay, 0)]
# çengel: sivri uçlu halka (uç açısı 0 = tepe, saat yönü artı)
hk = []; n_ = 60
for q in np.linspace(0, 1, n_): a = -q * math.radians(262); r = lerp(RH - .55, RH, min(1, q * 9)); hk.append((r * math.sin(a), r * math.cos(a)))
for q in np.linspace(1, 0, n_): a = -q * math.radians(262); r = lerp(RH - .75, RK + .55, min(1, q * 7)); hk.append((r * math.sin(a), r * math.cos(a)))
CNG = ebeveyn('CENGEL', ekst('halka', hk, .9, 4.6, CGL, 'kesit', .12), silx('disk', 7.9, 8.7, RH - .1, 0, CGL, 'kesit', x=0, eks='Y', n=72), silx('mil', 8.6, 19, 1.9, 0, CELIK, 'kesit', x=0, eks='Y'), *[silx('dl', 7.6, 8.8, 1.3, 6 * math.sin(a), KOYU, 'kesit', x=6 * math.cos(a), eks='Y', n=24) for a in (0, 2.1, 4.2)]); CNG.location = (0, 0, ZH)
KAS = [yat(torna('kasa', [(6.7, -3.4), (RK, -3.4), (RK, 3.6), (6.7, 3.6)], KROM, 'kesit', r=.15, n=72)), silx('kasarka', 6.0, 6.6, RK, ZH, KROM, 'kesit', x=0, eks='Y', n=72)]
MAS = ebeveyn('MASURA', silx('mas1', .2, .8, 1.6, 0, KROM, 'kesit', x=0, eks='Y', n=40), yat(torna('masip', [(1.7, -2.4), (5.6, -2.4), (5.9, 0), (5.6, 2.4), (1.7, 2.4)], ALT_, 'kesit', r=.4, n=60)), yat(torna('masf', [(1.0, 2.3), (2.1, 2.3), (2.1, 2.9), (1.0, 2.9)], KROM, 'kesit', r=.05, n=60)), *[boru('sar', [(rr * math.cos(b), 0, rr * math.sin(b)) for b in np.linspace(0, 2 * PI, 60)], .16, ALT_, 'kesit') for rr in (2.4, 3.2, 4., 4.8, 5.4)])
MAS.location = (0, 0, 0)
for o in MAS.children:
    if o.name.startswith('sar'): o.location = (0, .55, ZH)
for o in MAS.children:
    if o.name.startswith('mas1'): o.location.z = ZH
# iğne (yerel z=0 uç), mil, ayak, horoz
IGN = ebeveyn('IGNE', torna('ign', [(0, 0), (.30, .7), (.68, 1.6), (.72, 9), (.72, 19), (1.15, 20.4), (1.15, 26), (0, 26)], KROM, 'igne', r=0, n=40), torna('ignb', [(0, 24), (1.9, 24), (1.9, 28), (0, 28)], CELIK, 'igne', r=.2), silx('ignm', 28, 70, 1.35, 0, KROM, 'igne', x=0, eks='Z'), elips(KOYU, 'igne', (.36, .78, .75), (0, 0, 2.5), 20), silx('vid', 1.8, 3.4, .8, 26, PIRINC, 'igne', x=0, eks='X'))
AYK = ebeveyn('AYAK', kutu('ay1', (-4.2, -3, KU + .1), (-1.5, 9, KU + 1.1), KROM, 'ayak', .3), kutu('ay2', (1.5, -3, KU + .1), (4.2, 9, KU + 1.1), KROM, 'ayak', .3), kutu('ay3', (-4.2, 5.5, KU + .2), (4.2, 9, KU + 1.4), KROM, 'ayak', .3), silx('ay4', KU + 1, 78, 1., 0, CELIK, 'ayak', x=0, y=7.2, eks='Z'))
DIS = ebeveyn('DISLI', *[ekst(f'ds{k}', [(x, 0) for x in ()] or [(-.55, -2.2), (.55, -2.2), (.55, 0), (-.55, 0)], 3.2 + 1.25 * k, 4.1 + 1.25 * k, PIRINC, 'dis', .12) for k in range(6)], kutu('dsg', (-.55, 3.2, -3.4), (.55, 10.4, -1.2), PIRINC, 'dis', .1))
HOR = ebeveyn('HOROZ', boru('hor', [(9.5, 3, -6), (7.6, 1.5, -1.5), (4.6, .6, .2)], .75, KROM, 'horoz'), yat(torna('hork', [(.55, -.4), (1.35, -.4), (1.35, .4), (.55, .4)], KROM, 'horoz', r=.1, n=32), 0)); HOR.children[1].location = (3.6, .4, .5)
silx('hmaf', 1.5, 6, 1.6, 60, KOYU, 'horoz', x=10.5, eks='Y'); MKR = ebeveyn('MAKARA', torna('mk', [(0, 0), (3., 0), (3.4, 5), (3., 10), (0, 10)], UST, 'horoz', r=.4), torna('mk1', [(0, -1), (3.9, -1), (3.9, 0), (0, 0)], AHS, 'horoz'), torna('mk2', [(0, 10), (3.9, 10), (3.9, 11), (0, 11)], AHS, 'horoz')); MKR.location = (22, 8, 73)
kutu('kolar', (-8, 11, 60), (33, 20, 72), MKT, 'arkagov', 1.6); kutu('kolay', (22, 11.4, KA), (32.6, 19.6, 66), MKT, 'arkagov', 1.4); kutu('basar', (-8.4, 10.6, 46), (9, 20.4, 72.4), MKB, 'arkagov', 1.6)
NP = 120; IP1 = boru('ip1', [(0, 0, 0)] * NP, .34, UST, 'ip'); IP2 = boru('ip2', [(0, 0, 0)] * NP, .34, ALT_, 'ip')
# dikilmiş kısım: y>=DB (birleşme noktaları kumaşın ortasında)
def dikis_yolu(ust, n=4, x=0.):
    z1 = KU + .30 if ust else KA - .30; L = []
    for k in range(n):
        y0 = DB * (k + 1); L += [(x, y0, ORT + (.12 if ust else -.12)), (x, y0 + .35, (ORT + z1) / 2), (x, y0 + .8, z1), (x, y0 + DB / 2, z1), (x, y0 + DB - .8, z1), (x, y0 + DB - .35, (ORT + z1) / 2)]
    return L
SEAM = ebeveyn('SEAM', boru('sm1', dikis_yolu(True), .34, UST, 'ip'), boru('sm2', dikis_yolu(False), .34, ALT_, 'ip'))
def koy(o, yol, n=NP):
    q = np.array(yol, float)
    for _ in range(2): a, b = q[:-1], q[1:]; m = np.empty((2 * len(a), 3)); m[0::2] = a * .75 + b * .25; m[1::2] = a * .25 + b * .75; q = np.vstack([q[:1], m, q[-1:]])
    u = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]; v = np.linspace(0, u[-1], n); w = np.stack([np.interp(v, u, q[:, j]) for j in range(3)], 1)
    for p_, r in zip(o.data.splines[0].points, w): p_.co = (*r, 1)
def frac(x): return x - math.floor(x)
def igz(p): return 44.4 - 11.1 * (1 - math.cos(2 * PI * p))
def hrz(p): q = frac(p); return 72 - 17 * sm(.30, .80, q) * (1 - sm(.82, .985, q))
def ilmek(p):
    """ilmek ucunun açısı (derece) ve büyüklük: çengel 200 dereceye kadar taşır, sonra bırakır; horoz toplar"""
    q = frac(p); a = (q - PC) * 720
    if q < PC or q > .985: return None
    if a <= 200: return a, RH + .15, 1.
    z = sm(0, 1, (q - (PC + 200 / 720)) / (.93 - PC - 200 / 720)); return lerp(200, 358, z), RH + .15, 1.
def besle(p):   # dişli çenelerin kumaşı ittiği oran
    q = frac(p); return sm(.0, .22, q)
# ---- kapak: makinenin dışı (kesitte öne kayar; atölye sahnesinde arkadan görünür) ----
mk_ = [kutu('mt', (-18, -13, 0), (46, 21, 27.8), MKB, 'mak', 2.2), kutu('mts', (-18.3, -13.3, 9), (46.3, 21.3, 12), MKT, 'mak', .4), kutu('mdr', (30, -11, 26), (46, 19, 80), MKB, 'mak', 3.), kutu('mkl', (-9, -10, 58), (46, 18, 81), MKB, 'mak', 3.6), kutu('mbs', (-9.4, -10.3, 46), (9.4, 18.3, 80), MKT, 'mak', 2.6), silx('mvl', 46, 50, 9, 69, MKT, 'mak', y=4, n=64), silx('mvl2', 49.5, 51.5, 5, 69, KROM, 'mak', y=4), kutu('mpl', (-12, -9, 27.7), (14, 17, 28.3), CELIK, 'mak', .1)]
for yy, sg in ((-10.4, 1), (18.4, -1)): mk_ += [silx('mdg', yy - .7, yy + .7, 4.4, 68, KOYU, 'mak', x=35, eks='Y'), silx('mdg2', yy - .9, yy + .9, 2.4, 68, SARI, 'mak', x=22, eks='Y')]
mk_ += [torna('mmk', [(0, 81), (3.2, 81), (3.2, 91), (0, 91)], UST, 'mak', r=.4)]; mk_[-1].location = (24, 4, 0)
MIG = ebeveyn('MIG', silx('mi', 0, 22, .8, 0, KROM, 'mak', x=0, eks='Z'), silx('mib', 20, 40, 1.8, 0, CELIK, 'mak', x=0, eks='Z')); mk_.append(MIG); mk_ += [kutu('may', (-4, -3, 30.6), (4, 8, 31.8), KROM, 'mak', .4), silx('mayk', 31, 60, 1.2, 0, CELIK, 'mak', x=0, y=7, eks='Z'), boru('mip', [(24, 4, 91), (10, 4, 83), (3, -10.6, 74), (2, -10.8, 50), (0, -1, 46), (0, -1, 34)], .3, UST, 'mak')]
MAK = ebeveyn('MAKINE', *mk_)
# ---- atölye ----
kutu('masa', (-70, -34, 0), (70, 24, 1.2), AHS, 'atl', .4); ADM, KFM = adam3('atl', GOM, True); ADM.scale = (4.4,) * 3; KOL = [kol3('atl', GOM, 2.3, 3.1) for _ in range(2)]
KMA = kutu('kma', (-14, -30, 0), (15, 22, .8), KM1, 'atl', .3); KMA.location = (0, 0, 16.8); KMD = [boru('kmd', [(0, -2 - 3.2 * k, 17.8), (0, -4.2 - 3.2 * k, 17.8)], .30, UST, 'atl') for k in range(9)]
kutu('lmb', (-44, 10, 1), (-34, 20, 3), KOYU, 'atl', .5); boru('lmk', [(-39, 15, 2), (-42, 15, 30), (-30, 10, 62)], .9, KOYU, 'atl'); q = torna('lms', [(2, 6), (7, -2), (6.4, -2), (1.4, 6)], SARI, 'atl', r=0); q.location = (-28, 9, 60); elips(ISM, 'atl', (3, 3, 3), (-28, 9, 59))
for k, m_ in enumerate((UST, ALT_, mat('ip3', (.1, .6, .2), 0, .5)[0])): q = torna('bmk', [(0, 0), (2.4, 0), (2.4, 7), (0, 7)], m_, 'atl', r=.3); q.location = (26 + 7 * k, -14 - 3 * k, 1.2)
# ---- elle dikiş ----
kutu('ek1', (-16, 0, 29), (16, 24, 30.4), KM1, 'elle', .2); EIG = ebeveyn('EIG', torna('eig', [(0, 0), (.5, 2.4), (.62, 12), (.62, 17), (0, 18)], KROM, 'elle', r=0, n=32), elips(KOYU, 'elle', (.3, .7, .9), (0, 0, 15.6), 16)); EIP = boru('eip', [(0, 0, 0)] * NP, .34, UST, 'elle'); EEL = [elips(TEN, 'elle', (4.4, 4.2, 3.6), (0, 0, 0)), *[elips(TEN, 'elle', (1.25, 1.4, 3.2), (0, 0, 0), 24) for _ in range(3)], boru('ekl', [(0, 0, 0)] * 9, 3., GOM, 'elle')]
# ---- gömlek ----
def dikili(yuz, m, g='gom'): return [boru('gd', [(-13.5 + 3.3 * k, 1 * yuz, -12), (-11.2 + 3.3 * k, 1 * yuz, -12)], .42, m, g) for k in range(9)]
g_ = [kutu('gk', (-15.5, -.55, -14), (15.5, .55, 16), GMK, 'gom', .4), kutu('gkv', (-15.6, -.8, -14.2), (15.6, .8, -9.6), GMK, 'gom', .4)] + dikili(-1, UST) + dikili(1, ALT_) + [silx('gdg', -1.4, -.5, 1.5, z, BEYAZP, 'gom', x=0, eks='Y', n=32) for z in (-4, 5, 14)]
GMP = ebeveyn('GOMLEK', *g_); AD2, KF2 = adam3('gom', GMK, False); AD2.scale = (4.6,) * 3; KL2 = [kol3('gom', GMK, 2.3, 3.1) for _ in range(2)]
isik3('kesit', (-10, -60, 8), (0, 0, 14), 30, 9000); isik3('atl', (30, -60, 70), (0, 0, 26), 40, 26000); isik3('gom', (30, -70, 60), (0, 0, 30), 40, 24000)
isik3('yanis', (-60, -20, 60), (0, 8, 30), 30, 16000); isik3('elle', (20, -60, 40), (0, 0, 28), 40, 14000)
ortam()
KAM[:] = [(0, 0, .5, (50, -98, 52), (0, 6, 31), (40, -92, 46), (1, 8, 30), 46, 44, 11), (0, .5, 1, (26, -54, 34), (0, 4, 23), (18, -44, 29), (0, 2, 21), 44, 42, 9), (1, 0, .54, (14, -70, 40), (0, 0, 27), (6, -64, 36), (0, 0, 26), 44, 44, 11), (1, .54, 1, (-24, -46, 32), (0, 2, 22), (-14, -40, 28), (0, 0, 20), 42, 40, 9),
 (2, 0, 1, (-34, -120, 58), (10, 0, 40), (-10, -112, 40), (4, 0, 34), 46, 46, 11), (3, 0, 1, (-8, -100, 36), (2, 0, 34), (0, -88, 28), (1, 0, 26), 46, 44, 11), (4, 0, 1, (-16, -72, 42), (0, 0, 33), (-8, -56, 31), (0, 0, 27), 44, 42, 10), (5, 0, .60, (-18, -40, 30), (0, 0, 25), (-14, -31, 27), (0, 0, 24.5), 40, 38, 8), (5, .60, 1, (-14, -31, 27), (0, 0, 24.5), (-10, -38, 24), (0, 0, 22), 38, 40, 8),
 (6, 0, 1, (-8, -62, 24), (0, 0, 19), (4, -58, 21), (0, 0, 18), 40, 40, 10), (7, 0, 1, (-44, -16, 33), (0, 2.5, 29.5), (-34, -9, 32), (0, 4, 29.4), 34, 32, 8), (8, 0, 1, (-50, -14, 36), (0, 4, 31), (-46, -6, 35), (0, 5, 31), 40, 40, 9), (9, 0, 1, (-14, -92, 34), (0, 0, 33), (4, -84, 28), (0, 0, 31), 46, 45, 11), (10, 0, .5, (26, -94, 42), (0, 0, 29), (16, -84, 38), (0, 0, 27), 46, 46, 10), (10, .5, 1, (16, -84, 38), (0, 0, 27), (8, -78, 32), (0, 0, 24), 46, 44, 10),
 (11, 0, 1, (-30, -70, 42), (0, 4, 24), (-20, -58, 36), (0, 3, 22), 44, 42, 9), (12, 0, 1, (-30, -100, 36), (0, 0, 32), (6, -92, 30), (0, 0, 31), 46, 46, 11)]
grup('ortam', True)
def kur(f):
    d = S[f]; i, u, s = d['i'], d['u'], d['s']; se = d['set']; k = se == 1; p = d['p']; q = frac(p); yan = d['yan']; t = f / FPS
    ac = not k or d['kap'] > .02
    for g in ('kesit', 'plak', 'igne', 'ayak', 'dis', 'horoz', 'arkagov', 'ip'): grup(g, k and ac)
    if yan: grup('arkagov', False); grup('horoz', False)
    grup('kmsagarka', k and ac); grup('kmsolarka', k and ac and not yan); grup('kmsagon', k and ac and yan); grup('kmsolon', False); grup('yanis', bool(yan)); grup('mak', se == 0 or (k and d['kap'] < .999)); grup('atl', se == 0); grup('elle', se == 3); grup('gom', se == 4)
    if se == 0: MAK.rotation_euler = (0, 0, PI); MAK.scale = (.58,) * 3; MAK.location = (0, 0, .8); MIG.location.z = 26 + 11 * (.5 + .5 * math.cos(2 * PI * p))
    else: MAK.rotation_euler = (0, 0, 0); MAK.scale = (1,) * 3; MAK.location = (-105 * d['kap'] ** 1.5, -26 * min(1, d['kap'] * 3), 0); MIG.location.z = 40
    iz = igz(p); hz = hrz(p); IGN.location = (0, 0, iz); HOR.location = (0, 0, hz); HOR.rotation_euler = (0, 0, 0); CNG.rotation_euler = (0, math.radians((q - PC) * 720), 0); b_ = besle(p); kay = DB * (b_ - 1) if q < .5 else 0.
    if q >= .5: kay = 0.
    SEAM.location = (0, kay, 0)
    # dişli çene: ileri iterken yukarıda, dönüşte aşağıda
    DIS.location = (0, 3.2 * (b_ if q < .5 else 1 - sm(.35, .8, q)) - 1.6, KA + (.35 if (q < .24 or q > .985) else -1.5 * sm(.24, .34, q) + .0) if q < .34 or q > .985 else KA - 1.5 + 1.8 * sm(.85, .985, q))
    # üst ip
    eye = (0., -.55, iz + 2.5); son = (0, DB + kay, ORT + .12); ust = [(22, 8, 78), (12, 4, 76), (9, .2, 58), (3.6, .2, 56), (3.6, .0, hz + .5), (1.2, -.6, 54 if iz < 52 else iz + 6), (.0, -1.0, max(iz + 7, 33)), eye]
    IL = ilmek(p)
    if iz + 2.5 > KU: alt = [(0, .7, iz + 2.2), (0, DB + kay - .9, KU + .30), (0, DB + kay - .35, KU - .3), son]
    else:
        se_ = .5 * sm(.50, PC, q); alt = [(3.4 * se_, .8 + 1.6 * se_ * 2, iz + 2.6 + .8 * se_), (4.6 * se_, 1.0 + 1.8 * se_ * 2 * .8, iz + 4.4), (0, .9, KA - 1.2), (0, .9, KU + .2), (0, DB + kay - .9, KU + .30), (0, DB + kay - .35, KU - .3), son]
    if IL:
        a, r, _ = IL; ar = math.radians(a); kc = sm(.93, .985, q); tx, tz = r * math.sin(ar), ZH + r * math.cos(ar); hz0 = KA - .4; hedef = (0, 0, ORT)
        P3 = [(tx, -1.6, tz), (tx * 1.02, 1, tz), (tx * 1.02, 4, tz), (tx, 7.2, tz)]
        if a > 90 and a < 270: ext = []   # düz iner
        on_ = [(0, -.9, KU + .3), (0, -1.0, hz0 - 1)]; ark = [(0, 6.6, hz0 - 2.6), (0, 1.4, hz0 - .2), (0, .9, KU + .2), (0, DB + kay - .9, KU + .30), (0, DB + kay - .35, KU - .3), son]
        g = sm(0, 26, a); P3 = [(x, lerp(1.2 + (.6 if n > 1 else 0), y, g), z) for n, (x, y, z) in enumerate(P3)]
        if kc > 0: P3 = [tuple(np.array(v) * (1 - kc) + np.array((0, .25 * n, ORT - .1)) * kc) for n, v in enumerate(P3)]; ark[0] = tuple(np.array(ark[0]) * (1 - kc) + np.array((0, .9, ORT)) * kc); ark[1] = tuple(np.array(ark[1]) * (1 - kc) + np.array((0, .9, ORT + .4)) * kc); on_[1] = tuple(np.array(on_[1]) * (1 - kc) + np.array((0, -.2, ORT + .3)) * kc); on_[0] = tuple(np.array(on_[0]) * (1 - kc) + np.array((0, -.2, KU + .4)) * kc)
        ust2 = ust + ([(0, -.9, iz + 1.8)] if iz + 2.5 > KU + 1 else []); yol = ust2 + on_ + P3 + ark
    else: yol = ust + alt
    if q > .985: yol = ust + [(0, -.2, KU + .4), (0, 0, ORT + .12), (0, .5, KU - .2), (0, .9, KU + .30), (0, DB + kay - .9, KU + .30), (0, DB + kay - .35, KU - .3), son]
    koy(IP1, yol)
    # alt ip: masuradan kumaşın altına, son birleşme noktasına
    uz = sm(.95, 1., q) if q > .5 else 0; sny = (0, DB + kay, ORT - .12)
    koy(IP2, [(5.2, .4, ZH + 1), (4.4, .6, ZH + 6.6), (1.4, 2.2, ZH + 9), (0, 2.4, ZH + 11.5), (0, lerp(2.0, .3, uz), KA - 1.6), (0, lerp(2.2, .1, uz), lerp(KA - .5, ORT - .5, uz)), (0, lerp(2.6, 1.0, uz), KA - .30), (0, DB + kay - .8, KA - .30), (0, DB + kay - .35, (KA + ORT) / 2 - .15), sny])
    if se == 0:
        ADM.location = (6, 40, 9); KFM.rotation_euler = (.25, 0, .22 + .06 * math.sin(s * 2)); w = ADM.location; y = 1.4 * math.sin(s * 3) if i != 11 else 0; uz_ = sm(.40, .52, u) * 8 if i == 11 else 0
        for n, sx in enumerate((-1, 1)): kol_ayar(KOL[n], w + Vector((sx * 9, -1, 19)), Vector((sx * (10 + uz_) + 1, 13 - y + uz_ * .3, 20.2)), (sx * 5, 0, -3))
        for n, o in enumerate(KMD): o.location.y = -(frac(p) * 3.2) + 1
    if se == 3:
        e = d['el']; z = lerp(38, 2, e); EIG.location = (0, -.9, z); koy(EIP, [(0, 5, 30.7), (0, 2.4, 30.8), (0, 0, 30.7)] + ([(0, -.9, 32), (3, -.9, 47), (4, -.9, 58), (1.5, -.9, max(z + 17, 50)), (0, -.9, z + 15.6)] if z + 15 > 33 else [(0, -.9, 29), (0, -.9, max(z + 20, 26)), (0, -.9, z + 15.6)]))
        ah = z + 14 if e < .45 else lerp(z + 14, z + 5, sm(.45, .55, e)); hx = 5.5; c_ = Vector((hx + (6 * math.sin(PI * sm(.40, .60, e))), -2.5, ah + 1)); EEL[0].location = c_ + Vector((2.6, -.4, 1.5))
        for n in range(3): EEL[1 + n].location = c_ + Vector((-3.4 + .7 * n, -1.6 + 1.5 * n, .3)); EEL[1 + n].rotation_euler = (0, -1.05, 0)
        for q_, p_ in zip(np.linspace(0, 1, 9), EEL[4].data.splines[0].points): p_.co = (*(c_ + Vector((5 + 26 * q_, -1, 2 + 7 * q_ * q_))), 1)
    if se == 4:
        GMP.location = (0, -15, 17); GMP.rotation_euler = (.05, 0, lerp(-.28, PI + .22, d['fl'])); AD2.location = (0, 10, 0); KF2.rotation_euler = (.25, 0, .1 * math.sin(s * 2)); [kol_ayar(KL2[n], Vector((sx * 10, 9, 29)), Vector((sx * 15.5, -14, 28)), (sx * 6, 0, -5)) for n, sx in enumerate((-1, 1))]
    O.kamera(d, .97, d['sars']); bpy.context.view_layer.update(); a_ = math.radians((q - PC) * 720); IU = IL[0] if IL else 0
    ANK.clear(); ANK.update(ustip=(3.6, 0, hz - 6), goz=(0, -.8, iz + 2.5), masura=(-3, .2, ZH - 2.5), altip=(3.4, .2, ZH + 2.4), cengel=(-RH * .72, .8, ZH - RH * .66), uc=((RH) * math.sin(a_), .8, ZH + RH * math.cos(a_)), ilmek=(((RH) * math.sin(math.radians(IU))), -1.6, ZH + RH * math.cos(math.radians(IU))), ilm0=(1.5, 1.8, iz + 4.2), horoz=(4, 0, hz), kilit=(0, 0, ORT), kilit2=(0, DB + kay, ORT), disli=(0, 6, KA), kumasu=(-9, 0, KU), igne=(0, -1, iz + 12), makigne=(0, 0, 30 * .58), gdik=tuple(GMP.matrix_world @ Vector((6, 1 if d['fl'] > .5 else -1, -12))), eign=(0, -1, lerp(38, 2, d['el']) + 6))
    return d
def stilli(d):
    i, s, dd = d['i'], d['s'], D[d['i']]
    return (i == 3 and s > 1.5) or (i == 4 and 1.4 < s < dd - .8) or (i == 6 and 1.4 < s < dd - .8) or (i == 8 and s > 1.4) or (i == 9 and s > 1.3) or (i == 10 and 1.3 < s < dd * .5) or (i == 12 and s < 1.9)
if __name__ == '__main__': calistir(kur, stilli, ('p', 'kap', 'el', 'fl', 'yan'))
