"""Makinenin İçinde 4 · Benzin pompası tabancası: depo dolunca kendi kendine durma (mekanik). Şema: US2582195 (venturi, zar, kilit bilyeleri, ana yay); Mental Floss + Hackaday (Corson 1939). Tabanca yerel birimde (x sağ, z yukarı), kesit düzlemi y=0."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ortak3b import *
import ortak3b as O
from gunluk3b import *
YN = 12.; TIP = (-12.7, 7.)
def ham(t):
    i, u, s = seg(t); d = dict(i=i, u=u, s=s, hl=0., dus=0., tet=0., ak=0., hv=0., sev=2.2, kap=0., sars=0., set=1, su=0., em=0., tas=0., fa=0.)
    if i == 0: k = D[0] * .46; a = s - k; d.update(set=0, hl=1, ak=float(a < 0), dus=eo(0, .12, a), sars=.22 * math.exp(-max(0, a) * 7) if a > 0 else 0)
    elif i == 1: d.update(set=0, hl=1 - sm(.1, .3, u), dus=1. if u < .3 else 0.)
    elif i == 2: d.update(kap=sm(.40, .85, u), sev=1.6)
    elif i == 3: d.update(kap=2, sev=1.6)
    elif i == 4: q = sm(.06, .20, u); d.update(kap=2, hl=q, ak=float(u > .16), hv=float(u > .5), sev=1.6 + 1.2 * u)
    elif i == 5: d.update(kap=2, hl=1, ak=1, hv=1, sev=2.8 + 1.8 * u)
    elif i == 6: d.update(kap=2, hl=1, ak=1, hv=float(u < .50), sev=4.6 + 5.4 * sm(.1, 1, u))
    elif i == 7:
        a = s - .70 * D[7]; d.update(kap=2, hl=1, ak=float(a < 0), sev=10.2, tet=.75 * sm(.08, .36, u) + .25 * sm(.42, .56, u), dus=eo(0, .10, a), sars=.30 * math.exp(-max(0, a) * 8) if a > 0 else 0)
    elif i == 8: d.update(kap=2, hl=1 - .35 * max(0, math.sin(s * 7)) * (u < .75), dus=1, tet=1, sev=10.2)
    elif i == 9: d.update(set=2, su=sm(.02, .62, u))
    elif i == 10: d.update(set=3, em=sm(.68, .84, u) * (1 - .12 * math.sin(s * 9)))
    elif i == 11: d.update(set=0, hl=1 if u > .2 else .4, dus=0., ak=0., tas=sm(.34, .95, u), sars=.03)
    else: d.update(kap=2, hl=1, ak=1, hv=1, sev=3.4)
    return d
S = [ham(f / FPS) for f in range(NF)]
GOV = mat('govdey', (.015, .26, .11), 0, .32, .7, bump=.06, bs=10, var=.05)[0]; TUR = mat('turuncu', (.95, .22, .02), 0, .35, .6)[0]; YAK = cam_malz('yakit', (1., .42, .03), .34); SUM = cam_malz('su', (.10, .45, .95), .42); PORS = mat('porselen', (.80, .82, .84), 0, .22, .8)[0]
HAVM = mat('hava', (.45, .85, 1), 0, .3, 0, 4.)[0]; YDM = mat('ydamla', (1, .50, .04), 0, .25, .5, 1.5)[0]; EKR = mat('ekran', (.35, .9, .6), 0, .3, 0, 1.6)[0]; GOM = mat('gomlek', (.80, .36, .05), 0, .7, bump=.2, bs=4)[0]; GOM2 = mat('gomlek2', (.10, .22, .46), 0, .7, bump=.2, bs=4)[0]; TOPR = mat('asfalt', (.07, .072, .08), 0, .8, bump=.4, bs=2)[0]
N = []
def n_(o): N.append(o); return o
def duv(ad, pts, m=GOV, g='kesit'): n_(ekst(ad, pts, .12, 7, m, g, .12)); n_(ekst(ad + 'k', pts, 0, .14, KESIT, g, 0))
def dk(x0, x1, z0, z1): return [(x0, z0), (x1, z0), (x1, z1), (x0, z1)]
# ---- gövde kesiti ----
duv('ust1', dk(6, 20, 40, 42)); duv('ust2', dk(17.8, 20, 37, 40)); duv('ust3', dk(20, 33, 37, 39)); duv('sol', dk(6, 8, 31, 40)); duv('orta1', dk(2.7, 10, 29, 31)); duv('orta2', dk(16, 33, 29, 31)); duv('sag', dk(20, 22, 20, 29)); duv('alt1', dk(-6, -2.8, 20, 22)); duv('alt2', dk(2.8, 12.1, 20, 22)); duv('alt3', dk(13.9, 20, 20, 22))
duv('ztab1', dk(-7, -2.7, 29, 33.4)); duv('ztab2', dk(2.7, 6, 31, 33.4)); duv('zcati', dk(-13, 6, 40, 42)); duv('zsol', dk(-13, -6, 37.6, 40))
duv('bog1', [(-13, 28.6), (-10.3, 27.0), (-10.3, 37.6), (-13, 37.6)]); duv('bog2', [(-8.7, 27.0), (-6, 29), (-6, 36), (-8.7, 36)]); duv('bog3', [(-13, 20), (-6, 20), (-6, 22), (-9.5, 24), (-13, 22.4)])
for sx in (-1, 1): duv(f'kov{sx}', dk(min(sx * 1.75, sx * 2.75), max(sx * 1.75, sx * 2.75), 20, 33.4), CELIK)
n_(kutu('arka', (-13, 7, 20), (22, 7.6, 42), GOV, 'kesit', .1)); n_(kutu('arka2', (22, 7, 29), (33, 7.6, 39), GOV, 'kesit', .1))
SP = bez((-13, 25.5), (-20.5, 25.5), (-20.6, 10.2), (-27, 1.), 40); SPY = [Vector((SP[min(39, k + 1)][0] - SP[max(0, k - 1)][0], 0, SP[min(39, k + 1)][1] - SP[max(0, k - 1)][1])).normalized() for k in range(40)]
def yan(k, r): t = SPY[k]; return (SP[k][0] + t.z * r, SP[k][1] - t.x * r)      # r>0: dış (sol üst) taraf
n_(yarimboru('namlu', SP, 2.9, 3.6, CELIK, 'kesit')); n_(yarimboru('yakitn', SP[:39], 0, 2.85, YAK, 'yakit', kesm=YAK))
TP = [(-9.5, 33), (-14.2, 33), (-15.2, 31.4), (-15.9, 28.6)] + [yan(k, 2.15) for k in range(8, 38)] + [yan(38, 2.6), yan(38, 3.7)]
n_(boru('havab', [(x, -.1, z) for x, z in TP], .62, PIRINC, 'kesit')); dl = kure('delik', .95, KOYU, 'kesit', 24); dl.location = (*yan(38, 3.3), 0)[0:1] + (-.3, yan(38, 3.3)[1]); n_(dl)
def yk(ad, x0, x1, z0, z1): return n_(kutu(ad, (x0, .3, z0), (x1, 6.9, z1), YAK, 'yakit', 0))
yk('y1', 8, 17.8, 31, 37); yk('y2', 17.8, 33, 31, 37); yk('y3', 8, 17.8, 37, 40); YA = [yk('y4', -6, 20, 22, 29), yk('y5', 10, 16, 29, 31), n_(ekst('y6', [(-13, 22.5), (-9.5, 24), (-6, 22), (-6, 29), (-8.7, 27), (-10.3, 27), (-13, 28.5)], .3, 6.9, YAK, 'yakit', 0))]
# ---- hareketli parçalar ----
VLF = [torna('valf', [(0, 31.05), (3.4, 31.05), (4.1, 31.6), (4.1, 32.3), (2, 32.9), (0, 32.9)], BOYA, 'kesit'), silx('vmil', 14.1, 31.2, .75, 0, KROM, 'kesit', x=0, eks='Z', n=28)]; VE = ebeveyn('VALF', *VLF); n_(VE)
YAY = boru('yay', [(3. * math.cos(q * 2 * PI / 21), 3. * math.sin(q * 2 * PI / 21), 7 * q / 96) for q in range(97)], .38, SARI, 'kesit'); n_(YAY); YAY.location = (13, 0, 0)
PIS = [torna('kilitmil', [(0, 14), (1.65, 14), (1.65, 30.6), (1.05, 30.6), (1.05, 24.6), (0, 24.6)], TUR, 'kesit', True, TUR, r=.03), silx('mafsal', -2.2, 2.2, .7, 15, KROM, 'kesit', x=0, eks='Y')]; PE = ebeveyn('PIS', *PIS); n_(PE)
BIL = [n_(kure(f'bil{k}', .82, KROM, 'kesit', 28)) for k in range(2)]
PIM = ebeveyn('PIM', silx('pimm', 27.9, 34.2, .42, 0, PIRINC, 'kesit', x=0, eks='Z', n=24), silx('pimu', 26.3, 28., .92, 0, PIRINC, 'kesit', x=0, eks='Z', n=28), silx('pul', 34.0, 34.6, 2.1, 0, PIRINC, 'kesit', x=0, eks='Z', n=36)); n_(PIM)
zr = np.linspace(0, 6.1, 14); prf = [(r, (1 - (r / 6.1) ** 2) ** 1.3 + .10) for r in zr] + [(r, (1 - (r / 6.1) ** 2) ** 1.3 - .10) for r in zr[::-1]]; ZAR = torna('zar', prf, KRMZ, 'kesit', r=0); n_(ZAR); ZAR.location = (0, 0, 34.2)
KOLB = [kutu('kolb', (-1.2, -1.5, -.6), (31, 1.5, .6), SARI, 'kesit', .3)]; EL3 = [elips(TEN, 'el', (2.6, 3.0, 1.9), (24.5, 1.2, -1.9), 28)] + [elips(TEN, 'el', (.95, 2.6, .95), (21 + 2.2 * k, -1.2, -1.25), 20) for k in range(4)]; KE = ebeveyn('KOL', *KOLB, *EL3); n_(KE)
n_(boru('korkuluk', [(-4.6, 0, 20.5), (-4.6, 0, 9), (-3.4, 0, 7.4), (28, 0, 7.4), (32, 0, 9.5), (32.6, 0, 29.5)], .75, KOYU, 'kesit'))
# ---- kapak (ön yarı) ----
KP = [ekst('kap', [(-13, 20), (22, 20), (22, 29), (33, 29), (33, 39), (20, 39), (20, 42), (-13, 42)], -7, -.02, GOV, 'kapak', 1.6), yarimboru('namluk', SP, 2.9, 3.6, CELIK, 'kapak', -1), kutu('etk', (-9, -7.3, 27), (15, -6.9, 37), BEYAZP, 'kapak', .2), silx('zkap', 41.5, 43.4, 5.4, 0, KOYU, 'kapak', x=0, eks='Z', n=48)]; yz = yazi('95', 9, (3, -7.4, 32), 'kapak', GOV, ex=.1); KP.append(yz); KPE = ebeveyn('KAPAK', *KP); n_(KPE)
n_(torna('tutamak', [(0, 0), (4.9, 0), (5.4, .5), (5.4, 13), (4.4, 14.5), (0, 14.5)], PLST, 'kapak')); N[-1].rotation_euler = (0, PI / 2, 0); N[-1].location = (32.5, 0, 34)
NZ = ebeveyn('TABANCA', *[o for o in N if o.parent is None])
YD = [kure(f'yd{k}', .55, YDM, 'yd', 14) for k in range(46)]; HD = [kure(f'hd{k}', .50, HAVM, 'hd', 14) for k in range(26)]
for o in YD + HD: o.parent = NZ
FY = Yol([(33, 34), (21, 34), (18.3, 33.6), (17.3, 32.4), (15.6, 30.6), (14.9, 27), (11, 25.6), (4, 25.4), (-5, 25.5), (-9.5, 25.5), (-13, 25.5)] + SP[1:] + [(-28.2, -.8), (-29.6, -2.8)]); HY = Yol([yan(38, 4.6)] + TP[::-1] + [(-9.5, 31), (-9.5, 27), (-10, 25.8), (-13, 25.7)] + SP[2:16])
# ---- depo boynu (dünya) ----
torna('depo', [(9.4, 0.4), (10.2, .4), (10.2, 23), (11.4, 23), (11.4, 24.2), (9.4, 24.2)], CELIK, 'depo', True, r=.05).location = (*TIP[:1], 0, 0); torna('depot', [(0, .3), (10.2, .3), (10.2, 1.2), (0, 1.2)], CELIK, 'depo', True, r=.05).location = (TIP[0], 0, 0); SVY = torna('seviye', [(0, 0), (9.35, 0), (9.35, 1), (0, 1)], YAK, 'depo', True, YAK, r=0); SVY.location = (TIP[0], 0, 1.2)
# ---- istasyon ----
AR, PK = araba('ist'); PK.rotation_euler = (-math.radians(31), 0, 0)
silx('agz', .2, 1.1, 4.6, 26, KOYU, 'ist', y=YN); silx('agz2', .3, 1.3, 3.4, 26, CELIK, 'ist', y=YN); kutu('kapakcik', (.6, YN + 5, 21.5), (9.4, YN + 5.6, 30.5), KAPR, 'ist', .25)
kutu('ada', (14, 34, 0), (70, 62, 2.4), DOKUM, 'ist', .5); kutu('pmp', (24, 40, 2.4), (50, 56, 70), GOV, 'ist', 1.4); kutu('pmp2', (26, 39.2, 40), (48, 41, 66), BEYAZP, 'ist', .6); kutu('ekr', (28, 38.8, 54), (46, 39.6, 63), EKR, 'ist', .4); kutu('ekr2', (28, 38.8, 43), (46, 39.6, 51), KOYU, 'ist', .4); yazi('BENZİN', 4.6, (37, 38.6, 47), 'ist', SARI); kutu('direk', (54, 44, 0), (58, 48, 100), BEYAZP, 'ist', .4); kutu('sacak', (-60, 30, 98), (90, 86, 106), GOV, 'ist', .8); kutu('sacakb', (-60, 29.6, 100), (90, 30.2, 103), SARI, 'ist', .1)
AD, KF = adam3('ist', GOM); AD.scale = (3.9,) * 3; AD.location = (25, 25, 0); AD.rotation_euler = (0, 0, -.45); K1 = kol3('ist', GOM, 2.3, 3.0); K2 = kol3('ist', GOM, 2.3, 3.0); HRT = boru('hortum', [(0, 0, 0)] * 24, 1.35, KOYU, 'ist')
DAM = [kure(f'dam{k}', 1, YDM, 'dam', 14) for k in range(34)]; GOL = silx('gol', .02, .10, 1, 0, YAK, 'dam', x=0, eks='Z', n=64)
# ---- 1939: rezervuar ----
for a, b in (((-15, 0, 10), (-13.8, 14, 42)), ((13.8, 0, 10), (15, 14, 42)), ((-15, 0, 9), (15, 14, 10.4)), ((-15, 13, 10), (15, 14, 42)), ((-16.4, -1, 42), (16.4, 15, 43.6))): kutu('rz', a, b, PORS, 'rez', .4)
kutu('sif1', (-3, 2, 0), (3, 10, 9), PORS, 'rez', 1); torna('kls', [(4.5, 0), (6, 0), (12, 9), (12.6, 9.6), (11, 9.8), (4.5, 1.2)], PORS, 'rez').location = (0, -14, 0) ; SUY = kutu('suy', (-13.8, .4, 0), (13.8, 13, 1), SUM, 'rez', 0); SUY.location.z = 10.4
silx('gir', 9, 13.9, 1.1, 37, PIRINC, 'rez', y=4); kutu('gv', (7.6, 2.6, 35.4), (10.4, 5.4, 38.6), PIRINC, 'rez', .3); SMK = boru('smk', [(0, 0, 0), (-16, 0, 0)], .45, PIRINC, 'rez'); SMT = kure('smt', 3.6, SARI, 'rez', 48); SAK = silx('sak', 0, 1, .55, 0, SUM, 'rez', x=8.6, y=4, eks='Z')
AD2, KF2 = adam3('rez', GOM2); AD2.scale = (2.9,) * 3; AD2.location = (-27, 4, 0); AD2.rotation_euler = (0, 0, .75); K3 = kol3('rez', GOM2, 1.75, 2.2); K4 = kol3('rez', GOM2, 1.75, 2.2)
# ---- pipet ----
AD3, KF3 = adam3('pip', GOM); AD3.scale = (5.2,) * 3; AD3.location = (11, 0, -10); AD3.rotation_euler = (0, 0, -.75); YNK = [elips(TEN, 'pip', (.95, .9, .85), (x * 1.45, -1.45, -.75), 28) for x in (-1, 1)]
for o in YNK: o.parent = KF3
CKR = [boru('ckr', [(x * (1.35 + .28 * math.cos(q)), -1.80 + .16 * abs(math.cos(q)), -.75 + .62 * math.sin(q)) for q in np.linspace(-1.2, 1.2, 9)], .07, SAC, 'pip') for x in (-1, 1)]
for o in CKR: o.parent = KF3
PIP = boru('pipet', [(0, 0, 0), (1, 0, 0)], .85, KRMZ, 'pip'); K5 = kol3('pip', GOM, 3.0, 3.6); PRM = elips(TEN, 'pip', (1.3, 1.3, 2.6), (0, 0, 0), 24)
isik3('ist', (40, -70, 60), (5, 10, 24), 40, 36000); isik3('ist', (10, 20, 94), (10, 20, 20), 40, 45000, (.9, .96, 1)); isik3('ist', (-5, -60, 40), (30, 30, 30), 30, 15000); isik3('rez', (-40, -60, 50), (-10, 0, 24), 30, 25000); isik3('pip', (-40, -70, 60), (0, 0, 36), 40, 30000)
ortam()
def Wn(x, z, y=0.): return tuple(NZ.matrix_world @ Vector((x, y, z)))
KAM[:] = [(0, 0, .46, (56, -108, 38), (14, 12, 33), (44, -92, 36), (13, 12, 32), 46, 44, 11), (0, .46, 1, (44, -92, 36), (13, 12, 32), (30, -62, 34), (10, 11, 30), 44, 42, 10), (1, 0, 1, (30, -46, 40), (9, 11, 28), (15, -34, 33), (8, 11, 28), 40, 36, 9),
 (2, 0, 1, (24, -126, 40), (1, 0, 33), (12, -118, 36), (0, 0, 31.5), 46, 46, 11), (3, 0, 1, (14, -124, 36), (0, 0, 31.5), (6, -118, 34), (0, 0, 31.5), 46, 46, 11), (4, 0, .45, (16, -82, 50), (4, 0, 46), (10, -74, 50), (3, 0, 48), 44, 42, 10), (4, .45, 1, (10, -74, 50), (3, 0, 48), (-4, -62, 46), (-8, 0, 44), 42, 40, 10),
 (5, 0, .5, (-20, -66, 22), (-14, 0, 16), (-22, -70, 30), (-15, 0, 26), 40, 42, 9), (5, .5, 1, (-22, -70, 30), (-15, 0, 26), (-20, -66, 48), (-12, 0, 46), 42, 40, 9), (6, 0, 1, (-20, -62, 20), (-13, 0, 14), (-16, -50, 16), (-13.2, 0, 12.5), 42, 40, 9),
 (7, 0, .66, (-14, -56, 58), (-8, 0, 51), (-10, -50, 56), (-6, 0, 50), 42, 40, 9), (7, .66, 1, (-10, -50, 56), (-6, 0, 50), (4, -76, 50), (1, 0, 46), 40, 44, 10), (8, 0, 1, (12, -78, 40), (4, 0, 42), (8, -70, 38), (5, 0, 41), 44, 42, 10),
 (9, 0, 1, (6, -112, 34), (-7, 2, 27), (-2, -102, 30), (-6.5, 2, 27), 46, 44, 11), (10, 0, 1, (-6, -124, 42), (-1, 0, 36), (-3, -112, 40), (-.5, 0, 36), 42, 42, 11), (11, 0, 1, (40, -72, 30), (9, 10, 24), (28, -62, 26), (7, 10, 21), 42, 42, 10), (12, 0, 1, (26, -128, 40), (1, 0, 34), (8, -122, 42), (0, 0, 34), 46, 46, 11)]
grup('ortam', True); RG = np.random.default_rng(4)
def orta(o, z0, z1): o.location.z = z0; o.scale.z = max(.05, z1 - z0)
def egri(o, a, b, sark):
    a, b = Vector(a), Vector(b); m1 = a + Vector((8, 0, -sark * .6)); m2 = b + Vector((-2, -6, -sark)); sp = o.data.splines[0].points
    for q, p in zip(np.linspace(0, 1, len(sp)), sp): p.co = (*(a * (1 - q) ** 3 + m1 * 3 * q * (1 - q) ** 2 + m2 * 3 * q * q * (1 - q) + b * q ** 3), 1)
def kur(f):
    d = S[f]; i, u, s = d['i'], d['u'], d['s']; se = d['set']; b = se == 1; t = f / FPS
    grup('kesit', se < 2); grup('yakit', b); grup('kapak', se == 0 or (b and d['kap'] < .999)); grup('depo', b); grup('ist', se == 0); grup('rez', se == 2); grup('pip', se == 3); grup('el', se == 0 or (b and i not in (2, 3))); grup('yd', b and d['ak'] > 0); grup('hd', b and d['hv'] > 0); grup('dam', se == 0 and d['tas'] > 0)
    if se == 0: NZ.scale = (.36,) * 3; NZ.rotation_euler = (0, math.radians(20), 0); NZ.location = (5.2 + d['fa'], YN, 21.6)
    else: NZ.scale = (1,) * 3; NZ.rotation_euler = (0, -math.radians(35), 0); NZ.location = (10, 0, 22)
    KPE.location = (0, -46 * d['kap'] if b else 0, 0); TUTM.location = (32.5, -46 * d['kap'] if b else 0, 34)
    zh = lerp(12.6, 18.5, d['hl']); zp = 15 - 4.5 * d['dus']; lf = max(0., zp + (zh - zp) * 13 / 30 - 14.1); d['lf'] = lf
    VE.location = (13, 0, lf); YAY.location = (13, 0, 32.9 + lf); YAY.scale.z = (7 - lf) / 7; PE.location = (0, 0, -4.5 * d['dus']); KE.location = (0, 0, zp); KE.rotation_euler = (0, -math.atan2(zh - zp, 30), 0)
    for k, o in enumerate(BIL): o.location = ((1 if k else -1) * (1.80 - .95 * sm(.75, 1, d['tet'])), -.1, 27.2 - 4.5 * d['dus'])
    PIM.location = (0, 0, 2.7 * d['tet']); ZAR.scale.z = .4 + 2.7 * d['tet']
    for o in YA: o.hide_render = not (b and (lf > .05 or i in (7, 8)))
    SVY.scale.z = d['sev']; 
    for k, o in enumerate(YD):
        q = (k / len(YD) + t * .55) % 1; x, z = FY(q); hz = 1 if q < .3 else .85; j = RG2[k]; o.location = (x + j[0] * .9 * (0 if 8 < x < 19 else .5), -.55, z + j[1] * (1.6 if x > 18 else 1.2 if abs(x + 9.5) > 3 else .5)); o.scale = (hz,) * 3
    for k, o in enumerate(HD): q = (k / len(HD) + t * .42) % 1; x, z = HY(q); o.location = (x, -.95, z); o.scale = ((.9 if q < .8 else .6),) * 3
    if se == 0:
        bpy.context.view_layer.update(); el = NZ.matrix_world @ KE.matrix_local @ Vector((25, 3, -1)); kol_ayar(K1, (17.5, 21.5, 27), el + Vector((1, 1.5, 0)), (0, -4, -4)); kol_ayar(K2, (33, 22, 27), (38, 14, 17), (4, -3, -3)); egri(HRT, Wn(46, 34), (37, 39.5, 34), 26); KF.rotation_euler = (.12, 0, -.15 + .05 * math.sin(s * 2))
        ag = Vector((1.4, YN - .5, 25.2)); T = d['tas']; GOL.location = (6, YN - 3, 0); GOL.scale = (7 * T + .01, 5.5 * T + .01, 1)
        for k, o in enumerate(DAM):
            q = (k / 34 + s * 1.3) % 1; w = RG2[k]; v = (2.6 + 4.6 * abs(w[0]), w[1] * 4.5 - 2.); o.location = ag + Vector((v[0] * q, v[1] * q, 3.0 * q * (1 + w[0]) - 27 * q * q)); r = (.28 + .3 * abs(w[1])) * (1 if T > .02 + .5 * (k / 34) else 0) + .001; o.scale = (r, r, r * 1.3)
            if o.location.z < .2: o.location.z = .2
    if se == 2:
        L = lerp(3, 23.5, d['su']); orta(SUY, 10.4, 10.4 + L); fz = 10.4 + L + 1.2; dz = max(-15, min(4, fz - 37)); dx = math.sqrt(max(4, 17 ** 2 - dz ** 2)); P_ = SMK.data.splines[0].points; P_[0].co = (8.4, 4, 37, 1); P_[1].co = (8.4 - dx + 3, 4, 37 + dz, 1); SMT.location = (8.4 - dx, 4, 37 + dz); SAK.hide_render = d['su'] > .985; orta(SAK, 10.4 + L, 35.5)
        kol_ayar(K3, (-21.5, 1, 15.5), (-17.5, -4, 30) if u > .45 else (-20, -5, 10), (-1, -3, -2)); kol_ayar(K4, (-32.5, 5, 15.5), (-34, -2, 9), (-2, -2, 0)); KF2.rotation_euler = (-.05, 0, .1 * math.sin(s * 3))
    if se == 3:
        e = d['em']; bpy.context.view_layer.update(); ag = KF3.matrix_world @ Vector((0, -2.35, -1.05)); uc = Vector((-13.5, -19, 23)); P_ = PIP.data.splines[0].points; P_[0].co = (*ag, 1); P_[1].co = (*uc, 1); yo = (uc - ag).normalized(); PRM.location = uc + yo * (1.6 + 5 * (1 - sm(.42, .56, u))); PRM.rotation_euler = (yo).to_track_quat('Z', 'Y').to_euler(); kol_ayar(K5, (0, -7, 13), PRM.location + yo * 4.4 + Vector((0, 0, -1)), (-6, -3, -8))
        for k, o in enumerate(YNK): x = -1 if k == 0 else 1; o.scale = (lerp(.85, .4, e), lerp(.8, .4, e), .8); o.location = (x * lerp(1.42, .9, e), lerp(-1.32, -1.1, e), -.75); CKR[k].hide_render = e < .3
        for o in KF3.children:
            if o is KAFA3: o.scale = (2.5 - .42 * e, 2.35, 3.1 + .1 * e)
    O.kamera(d, .97, d['sars']); bpy.context.view_layer.update()
    ANK.clear(); ANK.update(delik=Wn(*yan(38, 3.6)), boru=Wn(*yan(20, 2.15)), zar=Wn(3, 35.4 + 2 * d['tet'], -2), valf=Wn(15.5, 32 + lf, -3), bogaz=Wn(-9.5, 25.5), kol=Wn(20, zp + (zh - zp) * 20 / 30, -1.5), bilye=Wn(1.8, 27.2 - 4.5 * d['dus'], -.5), yay=Wn(15.6, 36.4, -2), mafsal=Wn(0, zp, -2), tabanca=Wn(6, 33, -7), namlu=Wn(-16, 25), agiz=(1.5, YN, 26), samandira=tuple(SMT.location), sukes=(9, 3, 37), parmak=tuple(PRM.location), yanak=tuple(KF3.matrix_world @ Vector((-1.3, -1.9, -.75))), depo=(TIP[0], 0, 5), elk=Wn(24, zp + (zh - zp) * .8 - 2, -2), pmil=Wn(1.6, 18 - 4.5 * d['dus'], -1.6))
    return d
TUTM = next(o for o in N if o.name.startswith('tutamak')); RG2 = RG.uniform(-1, 1, (60, 2)); KAFA3 = max((o for o in KF3.children if o.type == 'MESH' and o.data.materials[0] == TEN), key=lambda o: o.scale.z)
def stilli(d):
    i, s, dd = d['i'], d['s'], D[d['i']]
    return (i == 3 and s > 1.5) or (i == 4 and s > 1.6 and s < dd - .8) or (i == 5 and 1.4 < s < dd - .8) or (i == 6 and 1.4 < s < dd * .8 - .5) or (i == 8 and s > 1.2) or i == 9 or (i == 10 and s > 1.2) or (i == 12 and s < 1.9)
if __name__ == '__main__': calistir(kur, stilli, ('hl', 'dus', 'tet', 'ak', 'hv', 'sev', 'lf', 'su', 'em', 'tas'))
