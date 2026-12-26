"""Makinenin İçinde 10 · Sabunluk (losyon) pompası. Kaynak: US 5715973 (yaylı piston, bilyeli emme supabı, daldırma borusu: basınca ağızdan çıkar, yay kaldırınca vakum bilyeyi kaldırıp sabunu çeker), CDC Clinical Safety (yarım dolu sabunluğa ekleme yapılmaz), CBS/AP 2013 + The Week (100 milyon pompa siparişi). Ölçüler temsilî. Kamera -y, z yukarı; kesit düzlemi y=0."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ortak3b import *
import ortak3b as O
from gunluk3b import *
from yuzey import *
PU, PD, Z0 = 29., 22.6, 19.6          # piston altı: üstte / basılı · oda tabanı
def pb_(b): return lerp(PU, PD, b)
def ham(t):
    """set 0 banyo · 1 kesit · 2 pompa duvarı · 3 şişeye ekleme | bas 0..1 · alt/ust: kapak açıklığı · dol: odanın doluluğu · tup: boru doluluğu · yuk/cik: akış hızı"""
    i, u, s = seg(t); T = D[i]; d = dict(i=i, u=u, s=s, set=1, kap=0., bas=0., alt=0., ust=0., dol=1., tup=1., yuk=0., cik=0., el=0., dam=0., duv=0., sars=0., dok=0., sev=.62, mik=0.)
    if i == 0: b = sm(.04, .16, u) * (1 - sm(.52, .66, u)); d.update(set=0, kap=1., bas=b, dam=sm(.08, .30, u))
    elif i == 1: b = sm(.08, .28, u) * (1 - sm(.62, .8, u)); d.update(set=0, kap=1., bas=b, dam=sm(.14, .36, u))
    elif i == 2: d.update(kap=1. if u < .42 else 0.)
    elif i == 4: b = sm(.16, .82, u); d.update(bas=b, ust=sm(.14, .2, u), cik=1. if .16 < u < .84 else 0., el=1., dam=sm(.3, .9, u))
    elif i == 5: b = .15 + .75 * sm(.02, .9, u); d.update(bas=b, ust=1., alt=1 - eo(.16, .26, u), cik=.7, el=1., dam=.8, sars=.12 * math.exp(-max(0, s - .2 * T) * 9) if u > .2 else 0)
    elif i == 6: b = 1 - .92 * sm(.40, .92, u); d.update(bas=b, ust=1 - eo(.34, .40, u), dol=(PD - Z0) / (pb_(b) - Z0), el=1. if u < .40 else 0.)
    elif i == 7: q = sm(.34, .92, u); d.update(bas=.08 * (1 - q), ust=1 - eo(.04, .12, u), alt=eo(.28, .38, u), dol=lerp((PD - Z0) / (pb_(.08) - Z0), 1, q), yuk=1. if u > .34 else 0.)
    elif i == 8:
        q = (s / 2.1) % 1; b = sm(.0, .42, q) * (1 - sm(.52, .95, q)); a = q < .47; d.update(bas=b, ust=1. * a, alt=0. if a else 1., cik=1.3 * a * (q < .42), yuk=1.3 * (.52 < q < .95), el=1.)
    elif i == 9: d.update(set=2, duv=cl((u - .02) / .74))
    elif i == 10:
        q = max(0., (u - .06) / .94 * 3.4); n = min(3, int(q)); r = q - int(q); b = sm(0, .4, r) * (1 - sm(.5, .95, r)) if q < 3.4 else 0.; y = sm(.5, .95, r); top = min(3., n + y)
        d.update(bas=b, ust=1. if r < .46 else 0., alt=1. if .5 < r < .96 else 0., tup=cl(.06 + top * .60), dol=cl((top - 1.5) / 1.3), yuk=.9 * (.5 < r < .95), cik=1. * (n >= 3 and r < .4), el=1., dam=cl((q - 3.05) / .35))
    elif i == 11: k = u < .56; d.update(set=3, kap=1., dok=sm(.08, .20, u) * (1 - sm(.46, .54, u)) if k else sm(.82, .86, u) * (1 - sm(.97, 1., u)), sev=lerp(.30, .60, sm(.14, .5, u)) if k else .55 * sm(.84, .99, u), mik=sm(.16, .46, u) if k else 0.)
    elif i == 12: q = (s / 1.6) % 1; b = sm(0, .42, q) * (1 - sm(.52, .95, q)); a = q < .47; d.update(bas=b, ust=1. * a, alt=1. * (not a), cik=1. * a, yuk=1. * (not a))
    return d
S = [ham(f / FPS) for f in range(NF)]
F1 = np.cumsum([d['yuk'] for d in S]) / FPS; F2 = np.cumsum([d['cik'] for d in S]) / FPS
def saydam(ad, c, al, em=0.):
    m, b = mat(ad, c, 0, .08, .5, em); b.inputs['Alpha'].default_value = al; return m
SAB = mat('sabun', (.92, .10, .34), 0, .22, .6)[0]; SABS = saydam('sabuns', (.95, .14, .40), .62); SABO = saydam('sabuno', (.95, .22, .46), .30); SISE = saydam('sise', (.60, .86, 1.), .20); TANE = mat('tane', (1., .80, .88), 0, .3, 0, 2.4)[0]; HAVA = saydam('hava', (.4, .75, 1), .10)
TURK = mat('turkuaz', (.02, .50, .52), 0, .35, .5)[0]; KIRM = mat('kirm', (.80, .03, .02), .1, .3, .5)[0]; BYZ = mat('beyazpl', (.80, .82, .84), 0, .35, .3)[0]; GOM = mat('gomlek', (.80, .36, .05), 0, .7, bump=.2, bs=4)[0]; BLY = mat('bilye', (.86, .88, .92), 1, .12)[0]
FAY = mat('fayans', (.30, .62, .66), 0, .22, .5)[0]; DERZ = mat('derz', (.60, .66, .67), 0, .8)[0]; TEZ = mat('tezgah', (.62, .50, .36), 0, .35, .3, bump=.1, bs=4, var=.1)[0]; DOLAP = mat('dolap', (.12, .20, .34), 0, .45, .2)[0]; POR = mat('porselen', (.90, .91, .92), 0, .15, .6)[0]; HAV = mat('havlu', (.90, .55, .10), 0, .9, bump=.6, bs=5)[0]; MIKR = mat('mikrop', (.25, .85, .10), 0, .4, .3, .5)[0]
# ---- KESİT ----
SP = [(11, 0), (11.4, 1.6), (11.4, 25), (10, 29), (5.7, 31.6), (5.7, 35.4)]; SI = [(5.0, 35.4), (5.0, 31.2), (9.3, 28.3), (10.7, 24.7), (10.7, 2), (10.3, 1.1)]
k_ = [torna('sise', [(0, 0)] + SP + SI + [(0, 1.1)], SISE, 'k', True, SISE, r=.3), torna('siv', [(0, 1.2), (10.2, 1.2), (10.6, 2.1), (10.6, 23), (0, 23)], SABS, 'k', True, SABS, r=.1)]
k_ += [torna('oda', [(1.0, 16.6), (2.2, 16.6), (4.3, 18.6), (4.3, 33), (5.0, 33), (5.0, 34.2), (3.5, 34.2), (3.5, 19.6), (1.0, 17.6)], BYZ, 'k', True, r=.12), torna('boru', [(1.0, 2.4), (1.5, 2.4), (1.5, 16.9), (1.0, 16.9)], TURK, 'k', True, r=.05), torna('kapkk', [(5.75, 31.4), (7.4, 31.4), (7.4, 35.4), (6.8, 36), (2.35, 36), (2.35, 34.9), (5.75, 34.9)], DOLAP, 'k', True, r=.2)]
def disa(o):
    import bmesh; bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
SVT = torna('svt', [(0, 0), (.97, 0), (.97, 1), (0, 1)], SAB, 'k', True, SAB, r=0); SVT.location.z = 2.4; k_.append(SVT)
SVK = torna('svk', [(0, 17.6), (1.0, 17.6), (3.46, 19.6), (0, 19.6)], SAB, 'k', True, SAB, r=0); SVO = torna('svo', [(0, 0), (3.46, 0), (3.46, 1), (0, 1)], SABO, 'k', True, SABO, r=0); SVO.location.z = Z0; k_ += [SVK, SVO]; disa(SVT); disa(SVK); SVT.location.y = SVK.location.y = -.06; k_[2].location.y = -.03; k_[3].location.y = -.05
B1 = kure('b1', 1.35, BLY, 'k', 48); k_.append(B1)
AG = [(0, 13.4), (0, 15.2)] + bez((0, 15.2), (0, 17.2), (1, 17.2), (3, 17.2), 10)[1:] + [(12.4, 17.2)] + bez((12.4, 17.2), (14.6, 17.2), (15.4, 16.4), (15.6, 14.6), 10)[1:]
p_ = [torna('pist', [(.8, 0), (3.42, 0), (3.46, .5), (3.2, 1.2), (3.46, 2.0), (3.42, 2.6), (2.2, 2.8), (2.2, 14), (1.4, 14), (1.4, 2.4), (.8, 1.5)], SARI, 'k', True, r=.1), torna('bas', [(1.95, 14), (5.2, 14), (5.4, 14.7), (5.2, 18), (3.8, 19.8), (0, 20.3), (0, 19.2), (1.95, 19.2)], TURK, 'k', True, r=.2)]
ag = yarimboru('agiz', AG, 1.1, 1.95, TURK, 'k'); ag.location.y = -.04; p_.append(ag)
SVU = yarimboru('svu', [(0, 2.4)] + AG, 0, 1.06, SAB, 'k', kesm=SAB); SVU.location.y = -.03; p_.append(SVU); B2 = kure('b2', 1.08, KIRM, 'k', 40); p_.append(B2)
PIS = ebeveyn('PIS', *p_); k_.append(PIS); KES = ebeveyn('KESIT', *k_)
NY_, NS = 6, 13; yc = bpy.data.curves.new('yay', 'CURVE'); yc.dimensions = '3D'; yc.bevel_depth = .36; yc.bevel_resolution = 4; yc.use_fill_caps = True
for _ in range(NY_): sp = yc.splines.new('POLY'); sp.points.add(NS - 1)
yc.materials.append(mat('yaym', (.80, .86, .95), 1, .22)[0]); YAY = ekle(bpy.data.objects.new('yay', yc), 'k')
TN1 = [kure(f'ta{k}', .26, TANE, 'tane', 12) for k in range(20)]; TN2 = [kure(f'tb{k}', .26, TANE, 'tane2', 12) for k in range(20)]; rg = np.random.default_rng(4); TF = rg.random((40, 3)); YA_ = Yol([(0, 0.)] + [(x, z) for x, z in AG])
EL = [kol3('el', GOM, 1.7, 2.6) for _ in range(2)]; DAM = kure('dam', 1., SAB, 'dam', 32)
# ---- KAPALI SABUNLUK ----
d0 = [torna('dsise', [(0, 0)] + SP + [(0, 35.4)], SISE, 'd', r=.3)]; DSV = torna('dsiv', [(0, 0), (10.4, 0), (10.7, .04), (10.7, 1), (0, 1)], SABS, 'd', r=0); DSV.location.z = .6; d0.append(DSV)
d1 = [torna('dkap', [(0, 31.4), (7.4, 31.4), (7.4, 35.4), (6.8, 36), (0, 36)], DOLAP, 'dk', r=.2), torna('doda', [(0, 16.6), (2.2, 16.6), (4.3, 18.6), (4.3, 32), (0, 32)], BYZ, 'dk', r=.1), silx('dbor', 2.4, 16.8, 1.5, 0, TURK, 'dk', x=0, eks='Z')]
DBAS = ebeveyn('DBAS', silx('dmil', 0, 14, 2.2, 0, SARI, 'dk', x=0, eks='Z'), torna('dbas', [(0, 14), (5.2, 14), (5.4, 14.7), (5.2, 18), (3.8, 19.8), (0, 20.3)], TURK, 'dk', r=.2), boru('dag', [(x, 0, z) for x, z in AG[4:]], 1.95, TURK, 'dk')); d1.append(DBAS)
DIS = ebeveyn('DIS', *d0, *d1); SPD = Vector((15.6, 0, 14.0))
# ---- BANYO ----
kutu('bzem', (-90, -90, -1), (90, 34, 0), DERZ, 'ban', 0); kutu('bduv', (-90, 33, 0), (90, 36, 110), DERZ, 'ban', 0)
for a in range(-8, 8):
    for b in range(0, 9): kutu('fay', (a * 9 + .25, 32.4, b * 9 + .25), (a * 9 + 8.75, 33.2, b * 9 + 8.75), FAY if (a + b) % 5 else POR, 'ban', .25)
kutu('btz', (-46, -16, 18), (46, 3, 20), TEZ, 'ban', .4); kutu('bdl', (-44, -13.6, 0), (44, 2.4, 18), DOLAP, 'ban', .4); [kutu('bkp', (x, -14.6, 1.5), (x + 20.6, -13.4, 16.8), DOLAP, 'ban', .35) for x in (-43, -21, 1, 23)]; [boru('bkl', [(x, -15.3, 13), (x + 5, -15.3, 13)], .35, KROM, 'ban') for x in (-35, -13, 9, 31)]
torna('lav', [(0, 20.1), (4.5, 20.1), (9.6, 24.4), (10.2, 25), (9.7, 25.2), (8.9, 24.6), (4.2, 20.9), (0, 20.8)], POR, 'ban', r=.15).location = (-7, -6, 0)
boru('bmus', [(-21, -4, 20), (-21, -4, 30), *[(-21 + 3 - 3 * math.cos(a), -4, 30 + 3 * math.sin(a)) for a in np.linspace(0, PI * .5, 8)], (-12, -5, 33), (-10.5, -5, 31.6)], .9, KROM, 'ban'); silx('bmt', 20, 21, 1.8, 0, KROM, 'ban', x=-21, y=-4, eks='Z'); silx('bmk', 30, 34.6, 1.2, 0, KROM, 'ban', x=-21, y=-4, eks='Z')
silx('ayn', 31.2, 32.2, 15, 47, KROM, 'ban', x=0, eks='Y', n=96); silx('ayn2', 31.0, 31.3, 14.2, 47, mat('ayna', (.55, .66, .72), 1, .04)[0], 'ban', x=0, eks='Y', n=96)
kutu('raf', (22, 26, 40), (44, 32.6, 41.4), TEZ, 'ban', .3); [kutu('hvl', (25, 26.6, 41.4 + 3 * n), (39, 32, 44.2 + 3 * n), m, 'ban', 1.1) for n, m in enumerate((HAV, POR, HAV))]; boru('asn', [(-40, 32, 42), (-40, 29, 42), (-24, 29, 42), (-24, 32, 42)], .5, KROM, 'ban'); kutu('ash', (-38.6, 28, 22), (-26, 30, 42.6), HAV, 'ban', .6)
ADM, KFM = adam3('ban', GOM); ADM.scale = (3.1,) * 3; ADM.location = (0, 11, 2); KL = [kol3('ban', GOM, 1.6, 2.1) for _ in range(2)]
# ---- POMPA DUVARI ----
mp = [torna('w1', [(0, 31.4), (7.4, 31.4), (7.4, 36), (0, 36)], DOLAP, 'gec', r=.2, n=32), silx('w2', 20, 45, 2.6, 0, SARI, 'gec', x=0, eks='Z', n=20), torna('w3', [(0, 43), (5.4, 43), (5.2, 47), (3.8, 48.8), (0, 49.3)], TURK, 'gec', r=.2, n=32), kure('w5', .1, BYZ, 'gec', 8)]
w4 = boru('w4', [(0, 0, 46), (12.4, 0, 46.2), (15.4, 0, 44)], 1.95, TURK, 'gec'); mp.append(w4); bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); V, F, ix, ms = [], [], [], []
for o in mp:
    me = o.evaluated_get(dg).to_mesh(); n0 = len(V); V += [tuple(o.matrix_world @ v.co - Vector((3, 0, 20))) for v in me.vertices]; F += [tuple(n0 + j for j in p.vertices) for p in me.polygons]; m = o.data.materials[0]; ms += [m] if m not in ms else []; ix += [ms.index(m)] * len(me.polygons)
TPL = nesne('tpl', V, F, ms, ix); TPL.location = (0, 0, -900); sc.collection.objects.link(TPL); grup('gec', False); DU = []
for r in range(8):
    for c in range(8): o = bpy.data.objects.new('du', TPL.data); o.scale = (.225,) * 3; ekle(o, 'duv'); DU.append((o, (-24.5 + c * 7, 6 + .6 * (r % 2), .6 + r * 8.3)))
for r in range(9): kutu('dr', (-29, 2, -.9 + r * 8.3), (29, 12, -.1 + r * 8.3), TEZ, 'duv', .15)
for x in (-30, 29): kutu('drk', (x, 2, 0), (x + 1, 12, 67), TEZ, 'duv', .15)
AD2, KF2 = adam3('duv', GOM); AD2.scale = (1.9,) * 3; AD2.location = (0, -14, 0); KL2 = [kol3('duv', GOM, 1.1, 1.5) for _ in range(2)]
# ---- EKLEME ----
SUR = ebeveyn('SUR', torna('sgov', [(0, 0), (7, 0), (7.4, 1), (7.4, 15), (4, 19), (2.4, 20), (2.4, 24), (1.7, 24), (1.7, 19.6), (3.4, 18.4), (6.7, 14.6), (6.7, 1.2), (0, 1)], mat('bidon', (.05, .28, .62), 0, .35, .5)[0], 'sur', r=.2)); AKS = silx('aks', 0, 1, .9, 0, SAB, 'aks', x=0, eks='Z', n=24)
MKR = []
for k in range(12):
    q = [kure('mg', 1., MIKR, 'mik', 20)] + [boru('mt', [(0, 0, 0), tuple(1.5 * Vector((math.cos(a) * math.cos(b), math.sin(a) * math.cos(b), math.sin(b))))], .16, MIKR, 'mik') for a, b in [(j * 1.05, 0) for j in range(6)] + [(j * 1.57, .9) for j in range(4)] + [(j * 1.57, -.9) for j in range(4)]] + [elips(KOYU, 'mik', (.17, .12, .22), (x, -.95, .2), 10) for x in (-.32, .32)]
    e = ebeveyn('MK', *q); MKR.append((e, rg.random(4)))
isik3('ban', (34, -70, 66), (6, 0, 26), 40, 24000); isik3('ban', (-44, -56, 60), (0, 6, 26), 40, 13000); isik3('duv', (30, -80, 60), (0, 0, 26), 40, 36000); isik3('duv', (-40, -60, 70), (0, 0, 30), 40, 20000); isik3('k', (4, -60, 34), (0, 0, 26), 26, 9000); isik3('mik', (-6, -70, 40), (0, 0, 20), 30, 9000)
ortam(); yuzey_uygula(haric=('zemin', 'duvar', 'ten', 'sac', 'beyaz', 'cizgi', 'derz', 'havlu', 'ayna'))
BX, BY, BS = 14., -5., .36; HX = BX - 15.6 * BS
KAM[:] = [(0, 0, .56, (12, -88, 42), (3, 2, 30), (11, -74, 38), (5, 1, 29.5), 46, 45, 12), (0, .56, 1, (11, -74, 38), (5, 1, 29.5), (12, -58, 36), (9, -2, 28), 45, 42, 11), (1, 0, 1, (22, -56, 34), (10, -3, 28), (18, -48, 33), (11.5, -3, 29.5), 44, 42, 10),
 (2, 0, 1, (-26, -100, 44), (2, 0, 26), (-10, -92, 34), (2, 0, 26), 44, 44, 11), (3, 0, 1, (-12, -94, 38), (2, 0, 25), (4, -88, 32), (2, 0, 25), 44, 44, 11), (4, 0, 1, (12, -78, 44), (3, 0, 33), (6, -70, 40), (3.5, 0, 31.5), 44, 44, 10), (5, 0, 1, (8, -48, 30), (.4, 0, 21.5), (3, -36, 26), (0, 0, 20.6), 44, 42, 9),
 (6, 0, .4, (8, -66, 40), (1, 0, 31), (5, -56, 34), (.5, 0, 27), 44, 43, 10), (6, .4, 1, (5, -56, 34), (.5, 0, 27), (-3, -46, 29), (0, 0, 25), 43, 42, 9), (7, 0, 1, (-10, -62, 28), (0, 0, 20), (3, -56, 24), (0, 0, 19), 44, 44, 10), (8, 0, 1, (6, -84, 36), (2.5, 0, 28), (2, -78, 33), (2.5, 0, 28), 44, 44, 11),
 (9, 0, 1, (4, -70, 14), (0, 0, 16), (-3, -122, 40), (0, 0, 33), 46, 46, 12), (10, 0, 1, (12, -84, 38), (3, 0, 27), (4, -80, 34), (3, 0, 27), 44, 44, 11), (11, 0, .56, (12, -92, 44), (2, 0, 27), (6, -82, 40), (1, 0, 25), 46, 45, 11), (11, .56, 1, (-10, -84, 40), (0, 0, 25), (-4, -80, 36), (0, 0, 25), 45, 45, 11), (12, 0, 1, (-20, -92, 40), (2, 0, 26), (8, -86, 32), (2, 0, 26), 44, 44, 11)]
grup('ortam', True)
def kur(f):
    d = S[f]; i, u, s = d['i'], d['u'], d['s']; se = d['set']; k = se == 1 and not d['kap']; t = f / FPS; pb = pb_(d['bas'])
    for g, v in dict(k=k, tane=k and d['yuk'] > 0, tane2=k and d['cik'] > 0, d=se in (0, 3) or (se == 1 and d['kap'] > 0), dk=se == 0 or (se == 1 and d['kap'] > 0), ban=se == 0, duv=se == 2, el=k and d['el'] > 0, dam=d['dam'] > .02 and (k or se == 0), sur=se == 3 and d['dok'] > .01, aks=se == 3 and d['dok'] > .9, mik=se == 3 and d['mik'] > .01, ortam=se != 0).items(): grup(g, bool(v))
    if k:
        PIS.location.z = pb; B2.location = (0, -.02, 2.27 + 1.3 * d['ust'] * (1 + .12 * math.sin(t * 23))); B1.location = (0, -.02, 18.53 + (1.75 + .15 * math.sin(t * 19)) * d['alt'])
        lev = max(.02, (pb - Z0) * d['dol'] - .02); SVO.scale.z = lev; SVO.hide_render = d['dol'] < .02; SVK.hide_render = d['tup'] < .98; SVT.scale.z = max(.02, min(15.2, 15.2 * d['tup'])); SVU.hide_render = i == 10 and not (d['cik'] > 0 or (u > .9))
        z0, z1 = Z0 + .35, pb - .3; H_ = z1 - z0
        for n, sp in enumerate(yc.splines):
            for j, p in enumerate(sp.points): a = PI * j / (NS - 1); p.co = (3.0 * math.cos(a), 3.0 * math.sin(a), z0 + H_ * (n + .5 * j / (NS - 1)) / (NY_ - .5), 1)
        for n, o in enumerate(TN1):
            q = (n / 20 + F1[f] * .55) % 1; r1, r2, _ = TF[n]
            if q < .72: o.location = ((r1 - .5) * 1.1, -.25, lerp(2.6, 17.4, q / .72))
            else: w = (q - .72) / .28; sx = 1 if n % 2 else -1; o.location = (sx * lerp(.7, 1.6 + 1.6 * r1, min(1, w * 2.2)), -.3, lerp(17.6, min(pb - .6, Z0 + 7), w))
        for n, o in enumerate(TN2):
            q = (n / 20 + F2[f] * .5) % 1; x, z = YA_(q * .999); o.location = (x + (.75 if z < 4 and n % 2 else -.75 if z < 4 else 0) * (z > 1.2), -.3 - .9 * (z < 4), pb + z + (TF[n][0] - .5) * .9)
        if d['el']:
            e = Vector((-1.0, -.6, pb + 22.2)); kol_ayar(EL[0], (-24, -10, 58), e, (0, 0, 6)); w = Vector((16.4, -.5, 26.5)); kol_ayar(EL[1], (32, -12, 6), w, (2, 0, -5)); r = d['dam']; DAM.location = w + Vector((-.6, 0, 2.2 + .6 * r)); DAM.scale = (2.6 * r ** .5, 2.4 * r ** .5, 1.5 * r ** .5)
        else: DAM.location = (15.6, 0, -300)
    if GRY.get('d'):
        DIS.location, DIS.scale, a = ((BX, BY, 20), (BS,) * 3, PI) if se == 0 else ((0, 0, 0), (1.,) * 3, 0.); DIS.rotation_euler = (0, 0, a); DBAS.location.z = pb; DSV.scale.z = max(.01, (23.5 if se != 3 else 31 * d['sev'])); DSV.hide_render = se == 3 and d['sev'] < .02
    if se == 0:
        KFM.rotation_euler = (.22, 0, .10 + .05 * math.sin(s * 2)); w = ADM.location; e = Vector((BX - .2, BY - .2, 20 + (pb + 20.3) * BS + 1.6)); kol_ayar(KL[1], w + Vector((7.0, -1.5, 18.)), e, (3, 0, 0)); p = Vector((HX - .3, BY - .4, 20 + 25.5 * BS)); kol_ayar(KL[0], w + Vector((-7.0, -1.5, 17)), p, (-3, -3, -4)); r = d['dam'] ** .5; DAM.location = p + Vector((0, -.2, 2.0)); DAM.scale = (1.5 * r, 1.4 * r, .9 * r)
    if se == 2:
        for n, (o, p) in enumerate(DU): q = cl((d['duv'] * 74 - n) / 6); o.location = (p[0], p[1] - 46 * (1 - q) ** 2, p[2] + 14 * math.sin(PI * q) * (1 - q)); o.hide_render = q <= 0; o.rotation_euler = (0, 0, .5 * math.sin(n * 2.3) * 1 + 3 * (1 - q))
        w = AD2.location; KF2.rotation_euler = (-.12, 0, .3 * math.sin(s * 3)); [kol_ayar(KL2[n], w + Vector((sx * 4.2, 0, 11.)), w + Vector((sx * 8, -1, 19 + 1.2 * math.sin(s * 8 + n))), (sx * 2, 0, -1)) for n, sx in enumerate((-1, 1))]
    if se == 3:
        q = d['dok']; ya = 1.95 * q; SUR.rotation_euler = (0, -ya, 0); ag_ = Vector((-.7, 0, 41.3)); SUR.location = ag_ - Matrix.Rotation(-ya, 3, 'Y') @ Vector((0, 0, 24)) + Vector((26, 0, 12)) * (1 - q); ys = .6 + 31 * d['sev']; AKS.location = (0, 0, ys); AKS.scale = (1 + .05 * math.sin(t * 30),) * 2 + (max(.1, 40.4 - ys),)
        for n, (e, r) in enumerate(MKR): q = eo(n / 14, n / 14 + .2, d['mik']); a = -PI * (.12 + .76 * r[0]); e.location = ((5 + 3.6 * r[1]) * math.cos(a) * 1.1, -10.4 - .5 * r[1], 2.6 + r[2] * max(3, ys - 5) + .5 * math.sin(t * 3 + n)); e.scale = (max(.001, q * (1.0 + .5 * r[3])),) * 3; e.rotation_euler = (0, .4 * math.sin(t * 2 + n * 2), 0)
    O.kamera(d, .97, d['sars']); bpy.context.view_layer.update(); dw = lambda *v: tuple(DIS.matrix_world @ Vector(v))
    ANK.clear(); ANK.update(boru=(1.2, 0, 8), bilye=(0, -1.3, B1.location.z), yay=(2.9, 0, lerp(Z0, pb, .55)), piston=(2.9, 0, pb + 1.4), oda=(-1.8, -.2, lerp(Z0, pb, .5)), ust=(0, -1, pb + B2.location.z), agz=(15.6, 0, pb + 14.2), basl=(0, -2, pb + 18), siv=(-7.5, 0, 12), bos=(-1.5, 0, pb - 1.6), dsiv=dw(-2, -10, 10) if se else (BX, BY - 4, 24), dbas=dw(0, 0, pb + 19), dagz=dw(15.6, 0, pb + 13), sur=(12, 0, 46), mik=(3, -10.5, 9), tup=(0, -.9, 2.4 + 15 * min(1, d['tup'])))
    return d
def stilli(d):
    i, s, dd = d['i'], d['s'], D[d['i']]
    return (i == 3 and s > 1.5) or (i == 4 and 1.5 < s < dd - .8) or (i == 5 and s > 1.4) or (i == 8 and s > 1.4) or (i == 9 and s > 1.1) or (i == 10 and s > 1.) or (i == 12 and s < 1.9)
if __name__ == '__main__': calistir(kur, stilli, ('kap', 'bas', 'alt', 'ust', 'dol', 'tup', 'duv', 'dok', 'mik'))
