"""Makinenin İçinde 7 · Araba camı mekanizması (makas tipi kol, sonsuz vida). Kaynak: HowStuffWorks 'How Power Windows Work' (sonsuz vida + düz dişliler, kendi kendini kilitleme), Lesics (makas kollar, ortadan mafsal, sürgüler), 49 CFR 571.118 S5.1 (100 N). Geometri: ana kol L, yardımcı kol ana kolun ortasından mafsallı, uçları iki yatay rayda: cam rayı her açıda yatay. x sağ, z yukarı, kamera -y (kapının iç yüzü)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ortak3b import *
import ortak3b as O
from gunluk3b import *
Z0 = 5.; L_ = 30.; XA, ZA = -10., 15.; T1, T2 = math.radians(8), math.radians(55); RS, RP, RW_, FI = 9., 1.8, 4.5, math.radians(211.5); XP, ZP = XA + (RS + RP) * math.cos(FI), ZA + (RS + RP) * math.sin(FI); CH_ = 26.; ESIK, TEPE = 43., 65.6
def aci(h): return math.asin(lerp(math.sin(T1), math.sin(T2), h))     # h: cam yüksekliği 0..1
HM = lambda s, a=1.1, m=.55, g=.42: m - g * math.cos(s * a)
def ham(t):
    """h cam 0..1 · set 0 araç içi 1 mekanizma 2 platform · tek: tek kol (yardımcı kol yok) · eg: camın yatması"""
    i, u, s = seg(t); d = dict(i=i, u=u, s=s, h=0., set=1, kap=1., bas=0., tek=0., eg=0., it=0., top=0., sars=0., vur=0., cck=0.)
    if i == 0: d.update(set=0, kap=0., h=sm(.10, .52, u), bas=1. if .06 < u < .55 else 0.)
    elif i == 1: q = u * D[1]; d.update(set=0, kap=0., h=1 - .55 * sm(.03, .22, u), bas=1. if u < .24 else 0.) if u < .30 else d.update(h=.45 + .4 * sm(.55, 1, u), kap=2)
    elif i == 2: d.update(h=.45, kap=sm(.40, .85, u))
    elif i == 3: d.update(h=.45)
    elif i == 4: d.update(h=lerp(.25, .50, sm(.05, 1, u)))
    elif i == 5: d.update(h=sm(.08, .96, u) * .96 + .02, )
    elif i == 6: e = sm(.38, .72, u); d.update(h=.45 + .22 * sm(.05, .72, u), tek=1, eg=e * 11 + (.7 * math.sin(s * 40) if .72 < u < .92 else 0))
    elif i == 7: d.update(h=.10 + .85 * (.5 - .5 * math.cos(2 * PI * max(0, u - .30) / .70 * 1.)) if u > .30 else .10, tek=1 - sm(.06, .26, u))
    elif i == 8: d.update(h=.80, it=sm(.02, .16, u) * (1 - sm(.44, .50, u)), sars=0.)
    elif i == 9: q = .30 + .47 * sm(.0, .30, u) - .45 * sm(.33, .60, u); d.update(h=q, top=1., sars=.10 * math.exp(-max(0, s - .31 * D[9]) * 8) if u > .31 else 0)
    elif i == 10: d.update(set=2, h=sm(.05, .85, u))
    elif i == 11: d.update(set=0, kap=0., h=.0, cck=1.)
    else: d.update(h=HM(s, 1.5))
    return d
S = [ham(f / FPS) for f in range(NF)]
TUR = mat('turuncu', (.95, .22, .02), 0, .35, .6)[0]; MAV = mat('mavi', (.02, .30, .85), 0, .35, .6)[0]; YSL = mat('yesil', (.04, .55, .22), 0, .35, .6)[0]; CAM = cam_malz('cam', (.45, .80, 1.), .30); CKN = mat('ckenar', (.35, .85, 1), 0, .2, .5, .8)[0]
PNL = mat('panel', (.10, .115, .14), .5, .45, bump=.12, bs=5, var=.1)[0]; GOM = mat('gomlek', (.80, .36, .05), 0, .7, bump=.2, bs=4)[0]; GMC = mat('gomlekc', (.75, .06, .08), 0, .7, bump=.2, bs=4)[0]; DOS = mat('doseme', (.16, .13, .11), 0, .75, bump=.3, bs=6)[0]; DOA = mat('dosemea', (.52, .38, .24), 0, .7, bump=.3, bs=6)[0]; TOPM = mat('topm', (.70, .90, .05), 0, .8, bump=.4, bs=10)[0]
GOK = mat('gok', (.30, .58, .95), 0, .9, 0, .9)[0]; CIM = mat('cim', (.10, .36, .08), 0, .9, bump=.4, bs=1, em=.25)[0]; EVM = [mat(f'ev{k}', c, 0, .8, em=.22)[0] for k, c in enumerate(((.80, .52, .30), (.75, .72, .62), (.55, .22, .16)))]
def disli(ad, n, r, h, y0, y1, m, g, a0=0., a1=2 * PI, gob=0.):
    P_ = []; tam = a1 - a0 > 6.2; N_ = int(round(n * (a1 - a0) / (2 * PI)))
    for k in range(N_):
        a = a0 + (k + .5) * 2 * PI / n
        for q, rr in ((-.5, r - h), (-.30, r - h), (-.13, r + h), (.13, r + h), (.30, r - h)): b = a + q * 2 * PI / n; P_.append((rr * math.cos(b), rr * math.sin(b)))
    if not tam: am = (a0 + a1) / 2; P_ += [(2.6 * math.cos(am + 1.35), 2.6 * math.sin(am + 1.35)), (2.6 * math.cos(am + 2.4), 2.6 * math.sin(am + 2.4)), (2.6 * math.cos(am - 2.4), 2.6 * math.sin(am - 2.4)), (2.6 * math.cos(am - 1.35), 2.6 * math.sin(am - 1.35))]
    return ekst(ad, P_, y0, y1, m, g, .06)
def ypul(ad, r, y0, y1, m, g, x=0., z=0.): return silx(ad, y0, y1, r, z, m, g, x=x, eks='Y', n=36)
# ---- kapı gövdesi (yerel z; KAPI ebeveyni Z0 kaldırır) ----
kp = [kutu('ks1', (-28, 3.4, 0), (28, 6.2, ESIK), PNL, 'kapi', .6), kutu('ks2', (-28, -1.6, 0), (28, 4, 2.2), PNL, 'kapi', .5), kutu('ks3', (-28, -1.6, 2.4), (-25.6, 4, ESIK), PNL, 'kapi', .5), kutu('ks4', (25.6, -1.6, 2.4), (28, 4, ESIK), PNL, 'kapi', .5), kutu('ks5', (-25.4, -1.6, ESIK - 2.4), (25.4, 1.6, ESIK), PNL, 'kapi', .4), kutu('ks6', (-25.4, 3.6, ESIK - .6), (25.4, 6.4, ESIK + 1), CONTA, 'kapi', .3), kutu('ks7', (-25.4, .9, ESIK - .6), (25.4, 1.75, ESIK + .8), CONTA, 'kapi', .2)]
kp += [boru('cer', [(-24.6, 2.7, ESIK - 1), (-24.6, 2.7, TEPE + 1.6), (24.6, 2.7, TEPE + 1.6), (24.6, 2.7, ESIK - 1)], 1.9, PLST, 'kapi'), boru('kay1', [(-23, 2.7, 3), (-23, 2.7, TEPE)], .55, CONTA, 'kapi'), boru('kay2', [(23, 2.7, 3), (23, 2.7, TEPE)], .55, CONTA, 'kapi')]
# ---- mekanizma ----
mk = lambda *o: ebeveyn('E', *o)
CAMO = mk(kutu('cam', (-21.6, 2.4, 0), (21.6, 3.0, CH_), CAM, 'cam', .1), kutu('cust', (-21.6, 2.35, CH_ - .9), (21.6, 3.05, CH_ + .1), CKN, 'cam', .05), kutu('ray1', (-13, 1.2, -1.5), (22.6, 2.2, 1.5), CELIK, 'mek', .15), kutu('ray2', (-13, .75, 1.0), (22.6, 1.4, 1.7), CELIK, 'mek', .1), kutu('ray3', (-13, .75, -1.7), (22.6, 1.4, -1.0), CELIK, 'mek', .1), *[kutu('kelepce', (x - 1.6, 1.3, .8), (x + 1.6, 3.3, 3.2), KOYU, 'mek', .2) for x in (-9, 17)])
ALTR = mk(kutu('alr1', (3, 1.2, -1.4), (23, 2.2, 1.4), CELIK, 'mek', .15), kutu('alr2', (3, .75, .95), (23, 1.4, 1.6), CELIK, 'mek', .1), kutu('alr3', (3, .75, -1.6), (23, 1.4, -.95), CELIK, 'mek', .1), kutu('alr4', (20.6, 2, -1), (22.6, 3.6, 1), CELIK, 'mek', .1), kutu('alr5', (4, 2, -1), (6, 3.6, 1), CELIK, 'mek', .1)); ALTR.location = (0, 0, ZA)
def kolg(ad, L, w, y0, y1, m):
    pts = [(-L / 2 + w * math.cos(a), w * math.sin(a)) for a in np.linspace(PI / 2, 1.5 * PI, 14)] + [(L / 2 + w * math.cos(a), w * math.sin(a)) for a in np.linspace(-PI / 2, PI / 2, 14)]; return ekst(ad, pts, y0, y1, m, 'mek', .12)
ANA = mk(kolg('ana', L_, 1.35, -.45, .35, SARI), ypul('ana_t', 1.0, -.6, 1.9, KROM, 'mek', L_ / 2), ypul('ana_r', .95, .7, 1.25, TUR, 'mek', L_ / 2)); SEK = mk(disli('sek', 50, RS, .42, -.52, .42, SARI, 'mek', PI - .56, PI + .56), ypul('mfa', 1.7, -1.0, 3.5, KROM, 'mek'))
YAR = mk(kolg('yar', L_, 1.15, -1.45, -.65, MAV), *[ypul('yar_t', .9, -1.6, 1.9, KROM, 'mek', x) for x in (-L_ / 2, L_ / 2)], ypul('yar_m', 1.3, -1.9, .5, KROM, 'mek'))
PIN = mk(disli('pin', 10, RP, .42, -.9, .5, PIRINC, 'mek'), ypul('pinm', .8, -1.3, 3.4, KROM, 'mek')); CRK = mk(disli('crk', 30, RW_, .42, 1.0, 2.2, YSL, 'mek'), *[ypul('crkd', .75, .9, 2.3, KOYU, 'mek', 2.7 * math.cos(a), 2.7 * math.sin(a)) for a in (0, 2.1, 4.2)])
for o in (PIN, CRK): o.location = (XP, 0, ZP)
ADM_ = 2 * PI * RW_ / 30; ZV = ZP - RW_ - .85; vh = [(ADM_ * a / (2 * PI) , .95 * math.cos(a), .95 * math.sin(a)) for a in np.linspace(-3.6 * 2 * PI, 3.6 * 2 * PI, 260)]
VID = mk(boru('vidh', vh, .27, TUR, 'mek'), silx('vidc', -4.4, 9, .78, 0, KROM, 'mek'), silx('vidu', 4.2, 4.9, 1.25, 0, KROM, 'mek')); VID.location = (XP, 1.6, ZV); silx('mot', XP + 5.6, XP + 17, 2.6, ZV, KOYU, 'mek', y=1.2, n=48); silx('mot2', XP + 5.0, XP + 6.2, 2.1, ZV, CELIK, 'mek', y=1.2); silx('mot3', XP + 16.6, XP + 17.6, 1.6, ZV, CELIK, 'mek', y=1.2); boru('kab', [(XP + 17, 1, ZV), (XP + 21, 1, ZV + .5), (XP + 26, 1, ZV + 1), (XP + 38, 1.2, ZV + 6), (22, 1, 30)], .4, KRMZ, 'mek')
MOT = [o for o in G['mek'] if o.name.startswith(('mot', 'kab'))]
# ---- kaplama (iç döşeme) ----
KPL = mk(kutu('kpl', (-28.4, -3.2, -.4), (28.4, -1.9, ESIK - .2), DOS, 'kaplama', .9), kutu('kpl2', (-25, -3.9, 23.5), (25, -2.4, 37), DOA, 'kaplama', .9), kutu('kold', (-20, -9, 19), (17, -2.6, 22.6), DOS, 'kaplama', 1.2), kutu('cep', (-22, -6, 2.5), (20, -2.8, 9), DOS, 'kaplama', 1.), boru('kulp', [(-21, -3, 31), (-21, -5.2, 31), (-14, -5.2, 31), (-14, -3, 31)], .7, KROM, 'kaplama'), torna('hop', [(0, 0), (4.4, 0), (4.4, .6), (0, .6)], KOYU, 'kaplama'), kutu('dugp', (3, -7.6, 22.5), (13, -4, 23.1), KOYU, 'kaplama', .2))
KPL.children[5].rotation_euler = (PI / 2, 0, 0); KPL.children[5].location = (19, -3.1, 13); DUG = mk(kutu('dug', (-1.5, -1.5, -.35), (1.5, 1.5, .5), SARI, 'kaplama', .25)); DUG.location = (6, -5.8, 23.5); DUG2 = mk(kutu('dug2', (-1.2, -1.5, -.35), (1.2, 1.5, .5), KRMZ, 'kaplama', .25)); DUG2.location = (10.6, -5.8, 23.5)
KAPI = ebeveyn('KAPI', *kp, CAMO, ALTR, ANA, SEK, YAR, PIN, CRK, VID, KPL, DUG, DUG2, *MOT); KAPI.location = (0, 0, Z0)
VW = [kure('ok', .1, TUR, 'mek', 8)]; VW[0].parent = KAPI
# ---- araç içi ----
kutu('zmn', (-70, -40, 0), (70, 7, 1.), DOS, 'arac', .2); kutu('tvn', (-60, -26, 76), (62, 7, 80), DOA, 'arac', 1.5); kutu('bdr', (-37, 0, 4), (-28.4, 6, 78), DOS, 'arac', 1.4); boru('adr', [(29, 3, 46), (33, 3, 50), (30, 3, 77)], 2.4, DOS, 'arac'); boru('adr2', [(60, 3, 46), (34, 3, 77)], 2.0, DOS, 'arac'); kutu('gos', (29, -40, 4), (66, 6, 47), DOS, 'arac', 3.); kutu('gos2', (28.6, -38, 30), (32, 3, 40), KOYU, 'arac', .8)
kutu('kb1', (-60, 0, 4), (-37, 6, 46), PNL, 'arac', 1.)
def koltuk(x, y): return mk(kutu('kl1', (x - 9, y - 9, 6), (x + 12, y + 9, 15), DOA, 'arac', 2.4), kutu('kl2', (x - 14, y - 9, 10), (x - 7, y + 9, 46), DOA, 'arac', 2.6), kutu('kl3', (x - 14, y - 5, 47), (x - 9, y + 5, 57), DOA, 'arac', 2.))
KLT = koltuk(-22, -20); DIR = torna('dir', [(7.6, -.7), (8.8, -.7), (8.8, .7), (7.6, .7)], KOYU, 'arac', r=.4); DIR.rotation_euler = (0, -1.15, 0); DIR.location = (22, -22, 40); boru('dirm', [(22, -22, 40), (32, -22, 35)], 1.2, KOYU, 'arac'); boru('dirs', [(24.5, -22, 47.6), (19.5, -22, 32.4)], .7, KOYU, 'arac')
ADM, KFM = adam3('adam', GOM, True); ADM.scale = (3.5,) * 3; ADM.location = (-23, -20, 15); ADM.rotation_euler = (0, 0, 1.35); KL = [kol3('adam', GOM, 1.9, 2.5) for _ in range(2)]
kutu('ckol', (-15, -26, 6), (13, -7, 30), DOA, 'cocuk', 2.6); COC, KFC = adam3('cocuk', GMC, True); COC.scale = (2.7,) * 3; COC.rotation_euler = (0, 0, 2.5); KLC = [kol3('cocuk', GMC, 1.4, 1.9) for _ in range(2)]
kutu('gokp', (-190, 84, -4), (190, 85, 170), GOK, 'dis', 0); kutu('cimp', (-160, 8, -3), (160, 84, .2), CIM, 'dis', 0); kutu('yolp', (-160, 14, 0), (160, 40, .5), PNL, 'dis', 0)
for k, (x, w, h) in enumerate(((-44, 26, 58), (-14, 22, 72), (14, 24, 50), (44, 28, 64))):
    kutu('ev', (x - w / 2, 64, 0), (x + w / 2, 78, h), EVM[k % 3], 'dis', .3); [kutu('evp', (x + a - 2.4, 63.6, z), (x + a + 2.4, 64.1, z + 7), CAMK, 'dis', .1) for a in (-6, 6) for z in range(12, h - 8, 14)]
for x in (-30, 1, 30): silx('agg', 0, 30, 1.4, 0, DOS, 'dis', x=x, y=50, eks='Z'); elips(CIM, 'dis', (9, 7, 13), (x, 50, 40), 24)
# ---- iten eller, top ----
EL = [mk(elips(TEN, 'el', (3., 2.4, 2.0), (0, 0, 1.6)), *[elips(TEN, 'el', (.8, 1.0, 2.0), (-1.8 + 1.2 * k, -.9, .2), 18) for k in range(4)], boru('elk', [(0, 0, 3), (sx * 3, -1, 9), (sx * 11, -2, 20)], 2.0, GOM, 'el')) for sx in (-1, 1)]
TOPO = kure('top', 3.0, TOPM, 'top', 40)
# ---- makaslı platform ----
kutu('pt', (-18, -12, 1), (18, 12, 5), SARI, 'plat', .8); [silx('ptk', y - 1.2, y + 1.2, 2.6, 2.6, LASTIK, 'plat', x=x, eks='Y') for x in (-14, 14) for y in (-12.6, 12.6)]
PU = mk(kutu('pu', (-19, -12, 0), (19, 12, 2), SARI, 'plat', .5), *[silx('pk', 2, 15, .6, 0, KRMZ, 'plat', x=x, y=y, eks='Z') for x in (-18, 18) for y in (-11, 11)], *[boru('pr', [(-18, y, z), (18, y, z)], .6, KRMZ, 'plat') for y in (-11, 11) for z in (8.5, 15)], *[boru('pr2', [(x, -11, 15), (x, 11, 15)], .6, KRMZ, 'plat') for x in (-18, 18)])
PKL = [(mk(kutu('pk1', (-14.5, y - .7, -1.1), (14.5, y + .7, 1.1), m, 'plat', .3), silx('pkm', y - 1.1, y + 1.1, 1.3, 0, KROM, 'plat', x=0, eks='Y')), n, sg) for n in range(2) for sg, m, y0 in ((1, MAV, 0), (-1, TUR, 1.5)) for y in (-9.5 + y0, 8 + y0)]
AD2, KF2 = adam3('plat', GOM); AD2.scale = (2.5,) * 3; KL2 = [kol3('plat', GOM, 1.3, 1.8) for _ in range(2)]
kutu('raf', (34, 20, 0), (60, 34, 70), PNL, 'plat', .4); [kutu('kol_', (36 + 8 * (k % 3), 18, 4 + 16 * (k // 3)), (42 + 8 * (k % 3), 26, 14 + 16 * (k // 3)), AHSP, 'plat', .4) for AHSP in (mat('koli', (.45, .28, .13), 0, .8, bump=.2, bs=5)[0],) for k in range(12)]
isik3('arac', (6, -60, 66), (0, 0, 40), 30, 15000); isik3('dis', (0, 10, 120), (0, 60, 20), 80, 60000, (1, .96, .85)); isik3('mek', (10, -60, 14), (0, 0, 24), 30, 9000); isik3('plat', (30, -70, 60), (0, 0, 30), 40, 24000)
ortam()
KAM[:] = [(0, 0, .52, (6, -132, 52), (-5, 0, 45), (4, -124, 50), (-4, 0, 46), 46, 45, 12), (0, .52, 1, (12, -92, 52), (0, 0, 46), (6, -104, 52), (-2, 0, 46), 46, 46, 11), (1, 0, .30, (24, -58, 56), (5, -4, 34), (20, -50, 52), (5, -4, 32), 44, 42, 9), (1, .30, 1, (2, -66, 20), (-8, 0, 16), (-6, -42, 14), (-12, 0, 11), 44, 42, 9),
 (2, 0, 1, (26, -118, 48), (0, 0, 40), (8, -108, 42), (0, 0, 38), 46, 46, 11), (3, 0, 1, (12, -104, 42), (0, 0, 36), (4, -96, 36), (0, 0, 34), 46, 46, 11), (4, 0, 1, (4, -34, 15), (-15, 0, 11.5), (-8, -29, 14), (-15.5, 0, 11.5), 42, 40, 9), (5, 0, 1, (12, -92, 34), (0, 0, 32), (4, -106, 42), (0, 0, 38), 46, 46, 11),
 (6, 0, 1, (8, -104, 40), (0, 0, 37), (2, -100, 42), (0, 0, 39), 46, 46, 11), (7, 0, 1, (-8, -98, 36), (0, 0, 34), (4, -106, 42), (0, 0, 38), 46, 46, 11), (8, 0, .48, (12, -112, 50), (0, 0, 44), (6, -104, 48), (0, 0, 44), 46, 46, 11), (8, .48, 1, (-4, -30, 15), (-15, 0, 11), (-10, -26, 13), (-15.5, 0, 10.6), 40, 40, 9),
 (9, 0, .42, (14, -70, 60), (2, 0, 56), (8, -62, 60), (2, 0, 58), 46, 45, 10), (9, .42, 1, (8, -84, 56), (0, 0, 50), (4, -98, 48), (0, 0, 44), 46, 46, 11), (10, 0, 1, (44, -108, 34), (2, 0, 26), (30, -124, 50), (1, 0, 42), 46, 50, 11), (11, 0, 1, (14, -100, 50), (0, 0, 45), (8, -88, 50), (0, 0, 46), 46, 45, 11), (12, 0, 1, (-18, -104, 40), (0, 0, 37), (6, -100, 38), (0, 0, 37), 46, 46, 11)]
grup('ortam', True)
def yerlestir(o, x, z, a): o.location = (x, o.location.y, z); o.rotation_euler = (0, -a, 0)
def kur(f):
    d = S[f]; i, u, s = d['i'], d['u'], d['s']; se = d['set']; k = se == 1; t = f / FPS; h = d['h']; th = aci(h); arac = se == 0; ac = k and d['kap'] > .02
    grup('kapi', se < 2); grup('cam', se < 2); grup('mek', ac); grup('kaplama', arac or (k and d['kap'] < .999)); grup('arac', arac); grup('dis', arac); grup('ortam', not arac); grup('adam', arac and not d['cck']); grup('cocuk', arac and d['cck'] > 0); grup('el', k and d['it'] > .01); grup('top', d['top'] > 0); grup('plat', se == 2)
    if arac:   # ortam grubunun zemini kapanır; ışık kalır
        for o in G['ortam']: o.hide_render = True
    zr = ZA + L_ * math.sin(th); xe = XA + L_ * math.cos(th); xm, zm = XA + L_ / 2 * math.cos(th), ZA + L_ / 2 * math.sin(th); eg = math.radians(d['eg'])
    if d['eg']: CAMO.location = (xe - xe * math.cos(eg), 0, zr - xe * math.sin(eg)); CAMO.rotation_euler = (0, -eg, 0)
    else: CAMO.location = (0, 0, zr); CAMO.rotation_euler = (0, 0, 0)
    yerlestir(ANA, xm, zm, th); yerlestir(SEK, XA, ZA, th); YAR.location = (xm, -70 * d['tek'] ** 1.6, zm); YAR.rotation_euler = (0, th, 0); ALTR.location.y = 60 * d['tek'] if d['tek'] > .02 else 0
    for o in list(YAR.children) + list(ALTR.children): o.hide_render = not ac or d['tek'] > .985
    ps = -(th - T1) * RS / RP; PIN.rotation_euler = (0, -ps, 0); CRK.rotation_euler = (0, -ps, 0); VID.rotation_euler = (-ps * 30, 0, 0); KPL.location = (-90 * min(1, d['kap']) ** 1.5, -22 * min(1, d['kap'] * 3), 0)
    for n, o in enumerate((DUG, DUG2)): o.location = Vector(((6, -5.8, 23.5), (10.6, -5.8, 23.5))[n]) + KPL.location; o.rotation_euler = (0, 0, 0)
    DUG.rotation_euler = (.30 * d['bas'], 0, 0)
    if arac and not d['cck']:
        bpy.context.view_layer.update(); KFM.rotation_euler = (.0, 0, .55 + .08 * math.sin(s * 2)); el = DUG.matrix_world @ Vector((0, -.6, 2.3 + .8 * (1 - d['bas']))); w = ADM.location; kol_ayar(KL[0], w + Vector((2, 7.5, 13)), el, (0, 1, -2.5)); kol_ayar(KL[1], w + Vector((2, -7.5, 13)), Vector((18.5, -23, 45)) if i == 0 else Vector((-7, -25, 22)), (0, -3, -5))
    if d['cck']:
        COC.location = (-2, -13, 30 + .5 * math.sin(s * 3)); KFC.rotation_euler = (0, 0, .3 * math.sin(s * 1.6)); w = COC.location; [kol_ayar(KLC[n], w + Vector((sx * 5.4, 1, 10.5)), Vector((-2 + sx * 9, 1.4, Z0 + ESIK + 2.0)), (sx * 2.5, -1, 0)) for n, sx in enumerate((-1, 1))]
    ust = Z0 + zr + CH_
    if d['it']:
        for n, sx in enumerate((-1, 1)): EL[n].location = (sx * 9, 2.4, ust + .3 + 14 * (1 - d['it']) + .22 * math.sin(s * 34) * d['it'])
    if d['top']: TOPO.location = (6, 2.7, min(Z0 + TEPE - 3.2, max(ust + 3.0, Z0 + TEPE - 3.2 - 40 * max(0, s - .36 * D[9]) ** 2)))
    if d['top'] and u > .33: TOPO.location.z = max(ust + 3.0, Z0 + TEPE - 3.2 - 60 * (s - .33 * D[9]) ** 2)
    if se == 2:
        a = lerp(.14, .98, h); hh = 28 * math.sin(a); zt = 6 + 2 * hh; PU.location = (0, 0, zt + 1)
        for o, n, sg in PKL: o.location = (0, 0, 6 + hh * (n + .5)); o.rotation_euler = (0, -a * sg, 0)
        AD2.location = (-3, 0, zt + 3); KF2.rotation_euler = (0, 0, .3 + .1 * math.sin(s * 2)); w = AD2.location; kol_ayar(KL2[0], w + Vector((-5.4, 0, 14.5)), w + Vector((-8, -10.5, 12.6)), (-2, 0, -1)); kol_ayar(KL2[1], w + Vector((5.4, 0, 14.5)), w + Vector((11, -9, 21 + 1.5 * math.sin(s * 6))), (3, 0, -2))
    O.kamera(d, .97, d['sars']); bpy.context.view_layer.update(); W = lambda x, y, z: (x, y, Z0 + z)
    ANK.clear(); ANK.update(motor=W(XP + 12, -1.4, ZV), disli=W(XP - 1, 1, ZP + 3.4), sekt=W(XA - 6.5 * math.cos(th), -.5, ZA - 6.5 * math.sin(th)), vida=W(XP - 2.4, .6, ZV), ana=W(XA + .30 * L_ * math.cos(th), -.5, ZA + .30 * L_ * math.sin(th)), yar=W(xm + .28 * L_ * math.cos(th), -1.5, zm - .28 * L_ * math.sin(th)), ray=W(-6, .7, zr), rayu=W(xe, 0, zr), cam=W(-12, 2.4, zr + 15), camu=W(0, 2.4, zr + CH_), mafsal=W(xm, -1.9, zm), dugme=tuple(DUG.matrix_world @ Vector((0, 0, .5))), dug2=tuple(DUG2.matrix_world @ Vector((0, 0, .5))), sol=tuple(CAMO.matrix_world @ Vector((-21.6, 2.4, CH_))), top=tuple(TOPO.location), plat=(12, -12, PU.location.z + 1), pmaf=(0, -10, 6 + 14 * math.sin(lerp(.14, .98, h))), temas=W(XP, 1, ZP - RW_), esik=W(12, 2, ESIK + 1))
    return d
def stilli(d):
    i, s, dd = d['i'], d['s'], D[d['i']]
    return (i == 3 and s > 1.5) or (i == 4 and 1.6 < s < dd - .8) or (i == 5 and 1.4 < s < dd - .8) or (i == 6 and s > 1.2) or (i == 9 and d['u'] > .66) or (i == 10 and s > 1.2) or (i == 12 and s < 1.9)
if __name__ == '__main__': calistir(kur, stilli, ('h', 'kap', 'eg', 'tek', 'it'))
