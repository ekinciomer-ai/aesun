"""Makinenin İçinde 9 · Bisiklet vitesi (arka aktarıcı). Kaynak: Park Tool 'How a Rear Derailleur Works' (paralelkenar gövde, tel içeri çeker, yay geri getirir, üst kılavuz ve alt gergi makarası), Cyclingnews (aynı düzen, gergi kafesi), BikeRadar ve BikeRaceInfo (Fransa Bisiklet Turu 1937'ye kadar yasak; öncesinde tekerleği söküp ters takma), Trek/REI (büyük dişli kolay, küçük dişli hızlı; vites için pedal çevrilir). Dişli araları görünsün diye açılmıştır. Bisikletin önü +x, sağ yanı (kamera) -y; dışta küçük, içte büyük dişli."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ortak3b import *
import ortak3b as O
from gunluk3b import *
from yuzey import *
Z = 34.; PT = 1.9; DIS_ = (11, 13, 15, 18, 21, 24, 28); RC = [PT / (2 * math.sin(PI / n)) for n in DIS_]; YA = 1.25; XF, ZF, RF, YF = 44., -1.5, PT / (2 * math.sin(PI / 36)), 3.6; RG = PT / (2 * math.sin(PI / 10)); GX, GZ, LC = 1.5, -13.2, 7.4
def gecis_(s, t0, a, b, sd=.45, sz=1.1):
    """t0 anında aktarıcı a'dan b'ye sd saniyede kayar; zincir sz saniyede dişliye oturur"""
    return dict(kd=lerp(a, b, sm(t0, t0 + sd, s)), ko=a, kn=b, q=cl((s - t0 - sd * .45) / sz), tel=lerp(a, b, sm(t0, t0 + sd, s)))
def ham(t):
    """set 0 bisikletli · 1 aktarıcı · 2 gidon · 3 yokuş · 4 tekerleği ters takma | kd aktarıcı yeri, ko→kn zincirin dişlisi, q geçiş | hiz: zincir (birim/sn)"""
    i, u, s = seg(t); T = D[i]; d = dict(i=i, u=u, s=s, set=1, kd=2., ko=2, kn=2, q=1., tel=2., hiz=16., yol=30., egim=0., kol=0., cek=0., el=0., tk=0., kadro=1, sars=0.)
    if i == 0: d.update(set=0, sars=.10 * math.exp(-max(0, s - .46 * T) * 9) if s > .46 * T else 0)
    elif i == 1: d.update(set=2, kol=sm(.64, .86, u), cek=sm(.66, .88, u))
    elif i == 2: d.update(set=0 if u < .42 else 1)
    elif i == 4: d.update(kadro=0, **gecis_(s, .22 * T, 1, 4, 1.5, 2.2))
    elif i == 5: d.update(kadro=0, hiz=11., **gecis_(s, .16 * T, 3, 4, .7, 2.6))
    elif i == 6: d.update(kadro=0, hiz=13., **gecis_(s, .30 * T, 4, 1, .35, 1.9))
    elif i == 7: d.update(kadro=0, hiz=15., **gecis_(s, .55 * T, 6, 0, 1.3, 1.9))
    elif i == 8: d.update(set=3, egim=.21 if u < .55 else 0., yol=9. if u < .55 else 75.)
    elif i == 9: d.update(set=0, yol=34.)
    elif i == 10: d.update(set=4, yol=0., tk=u)
    elif i == 11: d.update(set=1 if u < .58 else 0, hiz=20., el=sm(.02, .26, u) - .12 * sm(.30, .36, u) if u < .58 else 0.)
    elif i == 12: k = int(s / 1.1) % 2; d.update(**gecis_(s % 1.1, .1, 2 + k, 3 - k, .3, .7))
    return d
S = [ham(f / FPS) for f in range(NF)]
# ---- zincir yolu ----
def teget(c1, k1, c2, k2):
    """yönlü teğet; k = işaretli yarıçap (+ saat yönü tersi)"""
    dx, dz = c2[0] - c1[0], c2[1] - c1[1]; k = k2 - k1; L = math.sqrt(max(1e-6, dx * dx + dz * dz - k * k)); th = math.atan2(dz, dx) - math.atan2(k, L); nx, nz = -math.sin(th), math.cos(th)
    return (c1[0] - k1 * nx, c1[1] - k1 * nz), (c2[0] - k2 * nx, c2[1] - k2 * nz)
def yay_(c, r, a, b, yon, n):
    a0 = math.atan2(a[1] - c[1], a[0] - c[0]); a1 = math.atan2(b[1] - c[1], b[0] - c[0]); da = (a1 - a0) * yon % (2 * PI); da = da if da < 6.1 else 0.
    return [(c[0] + r * math.cos(a0 + yon * da * j / (n - 1)), c[1] + r * math.sin(a0 + yon * da * j / (n - 1))) for j in range(n)]
def yol_(fi, kd, k):
    G_, T_, C_, F_ = (GX, GZ), (GX + LC * math.sin(fi), GZ - LC * math.cos(fi)), (0, 0), (XF, ZF); r = RC[k]; yg = kd * YA; yc = k * YA
    a, b = teget(F_, -RF, T_, -RG); c, e = teget(T_, -RG, G_, RG); g, h = teget(G_, RG, C_, -r); m, n = teget(C_, -r, F_, -RF)
    q = [(x, YF, z) for x, z in yay_(F_, RF, n, a, -1, 16)] + [(x, yg, z) for x, z in yay_(T_, RG, b, c, -1, 10)] + [(x, yg, z) for x, z in yay_(G_, RG, e, g, 1, 10)] + [(x, yc, z) for x, z in yay_(C_, r, h, m, -1, 26)]
    return np.array(q)
def karis(fi, d):
    B = yol_(fi, d['kd'], d['kn'])
    if d['q'] >= 1 or d['ko'] == d['kn']: return B
    A_ = yol_(fi, d['kd'], d['ko']); u = np.r_[np.zeros(16), np.zeros(10), np.zeros(10), np.linspace(0, 1, 26)]; w = np.clip((d['q'] * 1.4 - u) / .4, 0, 1); w = w * w * (3 - 2 * w); w[:26] = np.r_[np.full(1, w[-1]), np.zeros(15), np.zeros(10)]; w[1:26] = 1
    return A_ * (1 - w[:, None]) + B * w[:, None]
def boy(P_): Q = np.vstack([P_, P_[:1]]); return float(np.linalg.norm(np.diff(Q, axis=0), axis=1).sum())
_b = dict(kd=6., ko=6, kn=6, q=1.); NZ = int(round(boy(yol_(.62, 6., 6)) / PT / 2)) * 2; LZ = NZ * PT; _on = {}
def coz(d):
    k = (round(d['kd'], 3), d['ko'], d['kn'], round(d['q'], 3))
    if k not in _on:
        a, b = -1.45, 1.25
        for _ in range(16):
            m = (a + b) / 2
            if boy(karis(m, d)) > LZ: a = m
            else: b = m
        _on[k] = (m, karis(m, d))
    return _on[k]
_t = _r = _y = 0.
for d in S: _t += d['hiz'] / FPS; _r += d['hiz'] / FPS / lerp(RC[d['ko']], RC[d['kn']], d['q']); _y += d['yol'] / FPS; d.update(trav=_t, don=_r, mes=_y)
# ---- malzeme ----
TUR = mat('turuncu', (.95, .22, .02), 0, .35, .6)[0]; YSL = mat('yesil', (.04, .55, .22), 0, .35, .6)[0]; MAV = mat('mavi', (.02, .30, .85), 0, .35, .6)[0]; KDR = mat('kadro', (.02, .20, .55), .1, .3, .7)[0]; GOM = mat('gomlek', (.80, .36, .05), 0, .7, bump=.2, bs=4)[0]; TEL = mat('tel', (1, .62, .10), 0, .3, 0, 1.6)[0]; ZIN = mat('zincir', (1., .56, .06), .55, .30, var=.05)[0]; DS1 = mat('ds1', (.20, .22, .26), 1, .38, var=.06)[0]; DS2 = mat('ds2', (.34, .37, .42), 1, .36, var=.06)[0]; ZIK = mat('zincirk', (.20, .21, .23), 1, .34, var=.05)[0]
GOK = mat('gok', (.32, .60, .95), 0, .9, 0, .8)[0]; CIM = mat('cim', (.12, .36, .08), 0, .9, bump=.4, bs=1, em=.12)[0]; ASF = mat('asfalt', (.10, .105, .115), 0, .8, bump=.3, bs=2)[0]; YAP = mat('yaprak', (.05, .30, .07), 0, .8, bump=.5, bs=1.2)[0]; GVD = mat('govde', (.22, .12, .06), 0, .8, bump=.4, bs=3)[0]; TEPE = mat('tepe', (.16, .38, .20), 0, .9, em=.12)[0]
def carkp(r, n, dip=.50, uc=.40):
    p = []
    for k in range(n):
        for q, rr in ((-.42, r - dip), (-.20, r - dip * .55), (-.09, r + uc), (.09, r + uc), (.20, r - dip * .55)): a = 2 * PI * (k + q) / n; p.append((rr * math.cos(a), rr * math.sin(a)))
    return p
def disk(ad, x, z, r, y0, y1, m, g, n=64): return silx(ad, y0, y1, r, z, m, g, x=x, eks='Y', n=n)
def hiza(o, a, b, L=1.):
    a, b = Vector(a), Vector(b); v = b - a; o.location = a; o.rotation_euler = v.to_track_quat('Z', 'Y').to_euler(); o.scale = (1, 1, v.length / L)
# ---- AKTARICI SAHNESİ (yerel; AK ebeveyni Z kaldırır) ----
KS = []
for k, (r, n) in enumerate(zip(RC, DIS_)):
    m = TUR if k == 6 else YSL if k == 0 else (DS1 if k % 2 else DS2); KS.append(ekst('disli', carkp(r, n), k * YA - .26, k * YA + .26, m, 'ak', .05)); KS.append(disk('halka', 0, 0, r * .72, k * YA - .34, k * YA + .34, KOYU, 'ak'))
KS += [disk('gobek', 0, 0, 2.6, -1.0, 8.6, KOYU, 'ak'), disk('kilit', 0, 0, 2.2, -1.3, -.8, KROM, 'ak'), disk('mil', 0, 0, .8, -4.4, -1, CELIK, 'ak'), disk('gob2', 0, 0, 3.4, 8.8, 9.6, CELIK, 'ak'), disk('gob3', 0, 0, 1.8, 9, 18, KOYU, 'ak')]
WR = 29.; TK = [boru('jant', [(WR * math.cos(a), 13.4, WR * math.sin(a)) for a in np.linspace(0, 2 * PI, 97)[:-1]], 1.15, KOYU, 'ak', True), boru('last', [((WR + 2.3) * math.cos(a), 13.4, (WR + 2.3) * math.sin(a)) for a in np.linspace(0, 2 * PI, 97)[:-1]], 2.0, LASTIK, 'ak', True)]
for k in range(20): a = 2 * PI * k / 20; b = a + (.5 if k % 2 else -.5); TK.append(boru('jtel', [(3 * math.cos(b), 9.4 if k % 4 < 2 else 17, 3 * math.sin(b)), (WR * math.cos(a), 13.4, WR * math.sin(a))], .13, KROM, 'ak'))
RUB = ebeveyn('RUBLE', *KS, *TK)
AYN = ebeveyn('AYNAKOL', ekst('ayna', carkp(RF, 36), -.3, .3, KOYU, 'ak', .05), disk('ayn2', 0, 0, RF * .55, -.5, .5, CELIK, 'ak'), ekst('krank', [(-1.6, -1.6), (17, -1.0), (17, 1.0), (-1.6, 1.6)], -2.6, -1.2, CELIK, 'ak', .3), kutu('pedal', (14, -9, -.9), (20, -2.6, .9), KOYU, 'ak', .3)); AYN.location = (XF, YF, ZF)
KDRO = [boru('kd1', [(0, -2.6, 0), (6, -2.4, -1), (46, 9, -1.6)], 1.0, KDR, 'kadro'), boru('kd2', [(0, -2.6, 0), (4, -2.2, 7), (20, 9, 40)], .85, KDR, 'kadro')]; KLK = [ekst('kulak', [(-2.2, 1.6), (1.8, 2.0), (2.4, -1.8), (-2.8, -8.2), (-5.2, -7.0)], -3.1, -2.3, DS1, 'ak', .1), disk('somun', 0, 0, 1.3, -4.6, -3.1, KROM, 'ak', 6)]
# zincir baklaları
def bakla(y, m, kal):
    p = []; r = .68; hw = .38
    for c0, a0 in ((0, .5 * PI), (PT, -.5 * PI)): p += [(c0 + r * math.cos(a), r * math.sin(a)) for a in np.linspace(a0 + .5, a0 + PI - .5, 9)] + [(PT / 2, (-1 if c0 == 0 else 1) * hw)]
    q = [ekst('bk', p, yy - kal / 2, yy + kal / 2, m, 'gecici', 0) for yy in (-y, y)] + [disk('bp', 0, 0, .34, -y - .1, y + .1, KROM, 'gecici', 14)]
    V = []; F = []; ix = []
    for o in q: n = len(V); V += [tuple(v.co) for v in o.data.vertices]; F += [tuple(n + j for j in f.vertices) for f in o.data.polygons]; ix += [1 if o.name.startswith('bp') else 0] * len(o.data.polygons)
    for o in q: bpy.data.objects.remove(o)
    G.pop('gecici'); o = nesne('bakla', V, F, [m, KROM], ix, False); return o.data
BK = [bakla(.62, ZIN, .16), bakla(.42, ZIK, .16)]; ZL = [ekle(bpy.data.objects.new(f'z{j}', BK[j % 2]), 'ak') for j in range(NZ)]
# aktarıcı
def makara(m): return ebeveyn('MAK', ekst('mak', carkp(RG, 10, .45, .35), -.28, .28, m, 'ak', .05), disk('mak2', 0, 0, 1.1, -.5, .5, KROM, 'ak', 24), *[disk('mak3', 1.75 * math.cos(a), 1.75 * math.sin(a), .34, -.32, .32, KOYU, 'ak', 16) for a in np.linspace(0, 2 * PI, 6)[:-1]])
GM, TM = makara(SARI), makara(MAV)
def kafes(y0, y1):
    p = [(1.5 * math.cos(a), 1.5 * math.sin(a)) for a in np.linspace(0, PI, 12)] + [(1.5 * math.cos(a), -LC + 1.5 * math.sin(a)) for a in np.linspace(PI, 2 * PI, 12)]; return ekst('kafes', p, y0, y1, KOYU, 'ak', .1)
KF = ebeveyn('KAFES', kafes(-1.15, -.85), kafes(.85, 1.15), *[disk('kpim', 0, z, .42, -1.4, 1.4, KROM, 'ak', 20) for z in (0, -LC)])
BKN = Vector((-6.2, -4.4, -7.2)); GVB = [kutu('bkn', (-8.0, -5.8, -9.4), (-4.2, -2.6, -5.2), KOYU, 'ak', .6), disk('bkp', -5.0, -7.6, .8, -6.2, -2.4, KROM, 'ak', 24)]
PKN = ebeveyn('PKN', kutu('pkn', (-1.9, -1.6, -1.9), (1.9, 1.2, 1.9), KOYU, 'ak', .6), disk('pkp', 0, 0, 1.0, -2.0, 3.0, KROM, 'ak', 24))
def link(m): return ebeveyn('LNK', kutu('lnk', (-.42, -1.0, -.6), (.42, 1.0, 1.6), m, 'ak', .1))
LK = []
for n in range(2): e = ebeveyn('LNK', kutu('lnk', (-.38, -.95, -.05), (.38, .95, 1.05), TUR, 'ak', .1)); LK.append(e)
for e in LK: [setattr(q, 'modifiers', q.modifiers) if 0 else None for q in e.children]
PM = [[disk('lpim', 0, 0, .5, -1.25, 1.25, KROM, 'ak', 20) for _ in range(2)] for _ in range(2)]
YP = boru('yay', [(0, 0, 0)] * 90, .22, YSL, 'ak'); TLK = boru('kilif', [(20, -3.3, -1.6), (8, -4.2, 1), (-2, -5.0, 5.5), (-9, -5.2, 5), (-12.5, -5, 0), (-11.5, -4.8, -5), (-8.2, -4.6, -7)], .62, KOYU, 'ak'); TLI = boru('telic', [(0, 0, 0)] * 2, .26, TEL, 'ak'); TLU = boru('telu', [(46, 6.6, 1.2), (20, -3.3, -1.6)], .24, TEL, 'ak')
import mathutils
def yumusat(o, kez=3):
    s = o.data.splines[0]; P_ = [Vector(p.co[:3]) for p in s.points]
    for _ in range(kez): P_ = [P_[0]] + [q for a, b in zip(P_, P_[1:]) for q in (a * .75 + b * .25, a * .25 + b * .75)] + [P_[-1]]
    o.data.splines.remove(s); s = o.data.splines.new('POLY'); s.points.add(len(P_) - 1)
    for p, q in zip(s.points, P_): p.co = (*q, 1)
yumusat(TLK); [yumusat(o) for o in KDRO]
AKT = ebeveyn('AKT', RUB, AYN, *KDRO, *KLK, *ZL, GM, TM, KF, *GVB, PKN, *LK, *PM[0], *PM[1], YP, TLK, TLI, TLU); AKT.location = (0, 0, Z)
ELK = kol3('el', GOM, 2.6, 3.4)
# ---- BİSİKLET (küçük ölçek) ----
R_ = 11.5; RWH, FWH, BB, SEL, BAS = (-17, 0, R_), (18.5, 0, R_), (-3, 0, 10.2), (-8.4, 0, 28.5), (13, 0, 28)
def teker(g, m=KOYU):
    q = [boru('t1', [(R_ * math.cos(a), 0, R_ * math.sin(a)) for a in np.linspace(0, 2 * PI, 65)[:-1]], .85, LASTIK, g, True), boru('t2', [((R_ - 1.2) * math.cos(a), 0, (R_ - 1.2) * math.sin(a)) for a in np.linspace(0, 2 * PI, 65)[:-1]], .42, KROM, g, True), silx('t3', -1.4, 1.4, .8, 0, KROM, g, x=0, eks='Y', n=24)]
    return q + [boru('t4', [(0, .9 * (-1) ** k, 0), ((R_ - 1.4) * math.cos(a), 0, (R_ - 1.4) * math.sin(a))], .07, KROM, g) for k, a in enumerate(np.linspace(0, 2 * PI, 17)[:-1])]
W1 = ebeveyn('W1', *teker('bis'), ekst('bd1', carkp(2.0, 14, .3, .2), -2.0, -1.5, YSL, 'bis', .02), ekst('bd2', carkp(3.2, 20, .3, .2), 1.5, 2.0, TUR, 'bis', .02), ekst('bd3', carkp(2.7, 18, .3, .2), -1.4, -1.0, KROM, 'bis', .02)); W2 = ebeveyn('W2', *teker('bis')); W2.location = FWH
def cb(a, b, r, m=KDR): return boru('kdr', [a, b], r, m, 'bis')
KB = [cb(BB, SEL, .75), cb(BB, (12.4, 0, 24.5), .95), cb((-7.4, 0, 25), (12.8, 0, 26.6), .75), cb((12.2, 0, 23.4), (13.2, 0, 30), .9), *[cb((12.4, y * .4, 23.6), (FWH[0], y, R_), .55, KROM) for y in (-1.6, 1.6)], *[cb((-6.6, y * .3, 25), (RWH[0], y, R_), .45) for y in (-2.4, 2.4)], *[cb((BB[0], y * .5, BB[2]), (RWH[0], y, R_), .55) for y in (-2.4, 2.4)], cb((13.2, 0, 30), (14.6, 0, 31.2), .6, KROM), cb((14.6, -7, 31.6), (14.6, 7, 31.6), .5, KROM), *[cb((14.6, y * 4.6, 31.6), (14.6, y * 7.4, 31.6), .85, KOYU) for y in (-1, 1)], elips(KOYU, 'bis', (4.2, 2.3, 1.0), (-9, 0, 29.4), 24), boru('zn', [(-3, -2.0, 13.6), (-17, -1.8, 13.7), (-19.2, -1.8, 11.5), (-17, -1.8, 9.2), (-15.8, -1.8, 6.4), (-3, -2.0, 6.8), (.4, -2, 10.2)], .24, ZIK, 'bis', True), kutu('akt', (-17.6, -2.6, 5.6), (-15.2, -1.3, 9), KOYU, 'bis', .3)]
KRK = ebeveyn('KRK', ekst('ayk', carkp(3.5, 26, .3, .2), -2.2, -1.8, KROM, 'bis', .02), *[boru('kr', [(0, sy * 2.4, 0), (0, sy * 2.6, -sy * 5.2)], .45, CELIK, 'bis') for sy in (-1, 1)], *[kutu('pd', (-1.5, sy * 4 - 1.4, -sy * 5.2 - .35), (1.5, sy * 4 + 1.4, -sy * 5.2 + .35), KOYU, 'bis', .1) for sy in (-1, 1)]); KRK.location = BB
ADM, KFM = adam3('surucu', GOM, True); ADM.scale = (2.5,) * 3; ADM.location = (-8.6, 0, 30); ADM.rotation_euler = (0, .22, 1.35)
for o in list(ADM.children):
    if o.name.startswith('bac') or (o.type == 'MESH' and o.location.z < -3): G['surucu'].remove(o); bpy.data.objects.remove(o)
KASK = ebeveyn('KASK', elips(KRMZ, 'surucu', (2.85, 2.75, 1.7), (0, .1, 2.35), 40), boru('kby', [(-2.45, .1, 1.7), (-1.9, -.6, -1.6), (0, -1.1, -3.0), (1.9, -.6, -1.6), (2.45, .1, 1.7)], .13, KOYU, 'surucu')); KASK.parent = KFM
BIS = ebeveyn('BIS', *KB, W1, W2, KRK, ADM); KL = [kol3('surucu', GOM, 1.35, 1.8) for _ in range(2)]; BC = [(kol3('surucu', PANT, 1.75, .1), elips(KOYU, 'surucu', (2.6, 1.5, 1.1), (0, 0, 0), 20)) for _ in range(2)]
ZMN = ebeveyn('ZMN', kutu('yolz', (-300, -22, -1), (300, 14, 0), ASF, 'dis', 0), kutu('cimz', (-300, 14, -1.2), (300, 90, -.2), CIM, 'dis', 0), kutu('cimo', (-300, -120, -1.2), (300, -22, -.2), CIM, 'dis', 0), kutu('serit', (-300, 11.4, 0), (300, 12.2, .05), BEYAZP, 'dis', 0))
CZ = [kutu('kes', (-5, -18.6, 0), (5, -17.8, .06), BEYAZP, 'dis', 0) for _ in range(14)]; kutu('gokp', (-400, 200, -120), (400, 202, 300), GOK, 'dis', 0); [elips(TEPE, 'dis', (90, 30, 44 + 16 * (k % 2)), (-170 + 85 * k, 170, -14), 40) for k in range(5)]
AG = [ebeveyn('AGC', silx('agv', 0, 20, 1.5, 0, GVD, 'dis', x=0, eks='Z', n=16), elips(YAP, 'dis', (9, 8, 11), (0, 0, 27), 24), elips(YAP, 'dis', (7, 6, 7), (4, -2, 20), 20)) for _ in range(8)]
AD2, KF2 = adam3('tamir', GOM); AD2.scale = (3.3,) * 3; KL2 = [kol3('tamir', GOM, 1.7, 2.3) for _ in range(2)]
# ---- GİDON ----
gd = [silx('gb', -60, 40, 2.2, 0, KROM, 'gid', eks='X'), silx('gt', -34, -8, 3.5, 0, KOYU, 'gid', eks='X', n=40), *[silx('gh', x, x + .9, 3.8, 0, LASTIK, 'gid', eks='X', n=40) for x in range(-32, -8, 3)], silx('gg', -6, 4, 3.6, 0, PLST, 'gid', eks='X', n=48), kutu('ggv', (-6, -5.6, -9), (4, 3, -1), PLST, 'gid', 1.2), silx('gu', 4, 7, 1.7, -5, KROM, 'gid', eks='X', n=24)]
KLV = ebeveyn('KLV', kutu('klv', (-2, -1.6, -11), (2.2, .2, 0), SARI, 'gid', .7), elips(SARI, 'gid', (3.4, 1.6, 2.6), (0, -1, -11), 28), silx('klm', -1.4, 1.4, 2.4, 0, KROM, 'gid', x=0, eks='Y', n=32)); KLV.location = (-1, -6, -4)
gt_ = [boru('gkl', [(20, 0, -5), (26, 0, -5.5), (32, 0, -9), (36, 0, -17), (37, 0, -30)], 1.5, KOYU, 'gid'), boru('gtl', [(6.5, 0, -5), (20.2, 0, -5)], .55, TEL, 'gid'), silx('guc', 19.2, 21, 1.9, -5, KROM, 'gid', eks='X', n=24)]; yumusat(gt_[0]); BNC = kure('bnc', 1.25, KRMZ, 'gid', 24); GID = ebeveyn('GID', *gd, KLV, *gt_, BNC); GID.location = (0, 0, 34); KL3 = kol3('gid', GOM, 4.2, 5.2)
PRM = boru('prm', [(0, 0, 0)] * 9, 1.7, TEN, 'gid'); kutu('gok2', (-300, 160, -80), (300, 162, 260), GOK, 'gid', 0); kutu('cim2', (-300, -40, -30), (300, 160, -28), CIM, 'gid', 0); [elips(YAP, 'gid', (18, 14, 22), (-70 + 36 * k, 90, 0), 24) for k in range(5)]
isik3('bis', (34, -80, 70), (0, 0, 28), 50, 46000); isik3('bis', (-50, -60, 50), (0, 0, 28), 40, 20000); isik3('gid', (30, -70, 90), (0, 0, 32), 50, 42000); isik3('ak', (-40, -46, 60), (0, 0, Z - 4), 26, 10000); isik3('ak', (24, -56, Z), (0, 0, Z - 8), 26, 6500); isik3('dis', (0, 40, 190), (0, 120, 0), 120, 200000, (1, .97, .9))
ortam(); yuzey_uygula(haric=('zemin', 'duvar', 'ten', 'sac', 'beyaz', 'cizgi', 'cim', 'asfalt', 'yaprak', 'govde', 'gok', 'tepe'))
A_ = (3, 0, Z - 5)
KAM[:] = [(0, 0, .50, (30, -152, 50), (1, 0, 31), (20, -142, 44), (1, 0, 30), 44, 43, 12), (0, .50, 1, (20, -142, 44), (1, 0, 30), (-2, -58, 24), (-13, 0, 14), 43, 38, 11), (1, 0, 1, (2, -112, 52), (-3, 0, 29), (8, -94, 47), (0, 0, 30), 44, 43, 11),
 (2, 0, .42, (-4, -84, 30), (-8, 0, 18), (-10, -46, 20), (-16, 0, 12), 42, 38, 11), (2, .42, 1, (-10, -84, Z + 10), (4, 0, Z - 5), (-22, -74, Z + 6), (3, 0, Z - 6), 44, 44, 11), (3, 0, 1, (-24, -74, Z + 8), (2, 0, Z - 6), (-14, -68, Z + 4), (1, 0, Z - 7), 44, 43, 11), (4, 0, 1, (-54, -34, Z + 4), (0, 2, Z - 8), (-50, -26, Z + 6), (0, 3, Z - 7), 40, 40, 11),
 (5, 0, 1, (-50, -24, Z + 9), (0, 3, Z - 5), (-44, -13, Z + 11), (0, 3.6, Z - 4), 38, 36, 10), (6, 0, 1, (-44, -40, Z + 3), (0, 1, Z - 8), (-52, -30, Z + 3), (0, 2, Z - 7), 41, 41, 11), (7, 0, 1, (-6, -78, Z + 2), (2, 0, Z - 8), (4, -76, Z - 2), (0, 0, Z - 9), 43, 42, 11),
 (8, 0, .55, (22, -152, 42), (1, 0, 33), (12, -144, 40), (1, 0, 32), 44, 44, 12), (8, .55, 1, (36, -148, 38), (1, 0, 30), (24, -144, 36), (1, 0, 30), 44, 43, 12), (9, 0, 1, (-24, -150, 42), (1, 0, 31), (12, -142, 40), (1, 0, 31), 44, 43, 12), (10, 0, 1, (-6, -152, 46), (-13, 0, 26), (-10, -138, 42), (-15, 0, 25), 44, 43, 12),
 (11, 0, .58, (-30, -74, Z + 6), (1, 0, Z - 8), (-24, -64, Z + 2), (1, 0, Z - 9), 43, 42, 11), (11, .58, 1, (34, -150, 42), (1, 0, 30), (22, -140, 40), (1, 0, 30), 44, 43, 12), (12, 0, 1, (-44, -56, Z + 10), (2, 0, Z - 6), (-12, -78, Z + 4), (3, 0, Z - 6), 43, 43, 11)]
grup('ortam', True)
def yaz(o, P_):
    for p, q in zip(o.data.splines[0].points, P_): p.co = (*q, 1)
def kur(f):
    d = S[f]; i, u, s = d['i'], d['u'], d['s']; se = d['set']; t = f / FPS; bis = se in (0, 3, 4)
    grup('ak', se == 1); grup('kadro', se == 1 and d['kadro'] > 0); grup('el', se == 1 and d['el'] > 0); grup('bis', bis); grup('surucu', se in (0, 3)); grup('dis', bis); grup('tamir', se == 4); grup('gid', se == 2); grup('ortam', se == 1)
    if se == 1:
        fi, P_ = coz(d); Q = np.vstack([P_, P_[:1]]); c = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; st = c[-1] / NZ; ss = (np.arange(NZ + 1) * st + d['trav']) % c[-1]; X = np.stack([np.interp(ss, c, Q[:, j]) for j in range(3)], 1)
        for j, o in enumerate(ZL):
            a, b = Vector(X[j]), Vector(X[j + 1]); x = (b - a); L = x.length; x.normalize(); y = Vector((0, 1, 0)) - x * x.y; y.normalize(); z = x.cross(y); o.matrix_basis = Matrix(((x.x * L / PT, y.x, z.x, a.x), (x.y * L / PT, y.y, z.y, a.y), (x.z * L / PT, y.z, z.z, a.z), (0, 0, 0, 1)))
        yg = d['kd'] * YA; RUB.rotation_euler = (0, d['don'], 0); AYN.rotation_euler = (0, d['trav'] / RF, 0); GM.location = (GX, yg, GZ); GM.rotation_euler = (0, -d['trav'] / RG, 0); T_ = (GX + LC * math.sin(fi), yg, GZ - LC * math.cos(fi)); TM.location = T_; TM.rotation_euler = (0, d['trav'] / RG, 0); KF.location = (GX, yg, GZ); KF.rotation_euler = (0, -fi, 0)
        pk = Vector((GX, yg - 3.0, GZ)); PKN.location = pk; nr = Vector((.72, 0, .69)) * 1.35
        for n, sg in enumerate((-1, 1)):
            a = BKN + Vector((1.6, 0, -1.2)) + nr * sg; b = pk + Vector((-1.0, 0, .9)) + nr * sg; hiza(LK[n], a, b); PM[n][0].location = a; PM[n][1].location = b
        a = BKN + Vector((1.6, -.2, -1.2)) - nr * .9; b = pk + Vector((-1., -.2, .9)) + nr * .9; v = b - a; e1 = v.normalized(); e2 = Vector((0, 1, 0)); e3 = e1.cross(e2); yaz(YP, [a + v * w + (e2 * math.cos(w * 9 * 2 * PI) + e3 * math.sin(w * 9 * 2 * PI)) * .85 * min(1, 14 * w, 14 * (1 - w)) for w in np.linspace(0, 1, 90)])
        yaz(TLI, [(-8.2, -4.6, -7), pk + Vector((-1.6, -1.2, 2.4))]); ANK_T = T_
        if d['el']: e = Vector((T_[0] - 6.5 - 16 * (1 - d['el']), yg - 3.5, T_[2] + 2 + Z)); kol_ayar(ELK, (-34, -34, Z - 34), e, (0, 0, -3))
    if bis:
        eg = d['egim']; BIS.rotation_euler = (0, -eg, 0); ZMN.rotation_euler = (0, -eg, 0); BIS.location = (0, 0, .25 * math.sin(t * 9) if se != 4 else 0); don = d['mes'] / R_; tk = d['tk'] if se == 4 else 0
        cik_ = sm(.08, .34, tk) - sm(.78, .95, tk); W1.location = Vector(RWH) + Vector((-5 * cik_, -13 * cik_, 14 * cik_)); W1.rotation_euler = (0, don if se != 4 else 0, PI * sm(.42, .76, tk)); W2.rotation_euler = (0, don, 0)
        pd = d['mes'] / R_ * (.42 if i != 8 or u > .55 else 1.5); KRK.rotation_euler = (0, pd, 0); KFM.rotation_euler = (-.05, 0, -.45 + .10 * math.sin(t * 1.7)); bpy.context.view_layer.update(); M = BIS.matrix_world
        if se != 4:
            for n, sy in enumerate((-1, 1)):
                a = pd + (PI if sy > 0 else 0); fz = Vector(BB) + Vector((5.2 * math.sin(a) * 1, sy * 4, 5.2 * math.cos(a))); kol_ayar(BC[n][0], M @ Vector((-8.4, sy * 3.0, 30.5)), M @ (fz + Vector((-1, 0, 2.2))), (7.5, 0, 2.5)); BC[n][1].location = M @ (fz + Vector((.6, 0, 1.2))); BC[n][1].rotation_euler = (0, -eg, 0)
                kol_ayar(KL[n], M @ Vector((-4.6, sy * 5.6, 42.5)), M @ Vector((14.4, sy * 6.2, 32.8)), (0, sy * 1.5, -3.5))
        else:
            AD2.location = (-40, 2, 0); AD2.rotation_euler = (0, 0, 1.0); KF2.rotation_euler = (.18, 0, .1); w = AD2.location; [kol_ayar(KL2[n], w + Vector((4.5 + sx, sx * 6.2, 18.5)), W1.location + Vector((-R_ * .82, sx * 2.2, 3.5 if cik_ > .02 else 2)), (0, sx, -2)) for n, sx in enumerate((-1, 1))]
        for k, o in enumerate(CZ): x = (k * 24 - d['mes']) % 336 - 168; o.location = (x * math.cos(eg), 0, x * math.sin(eg) + .02); o.rotation_euler = (0, -eg, 0)
        for k, o in enumerate(AG): x = (k * 46 + 11 * (k % 3) - d['mes'] * .9) % 368 - 184; o.location = (x, 40 + 14 * (k % 3), x * math.tan(eg) - .5); o.scale = (1 + .2 * (k % 2),) * 3
    if se == 2:
        a = .62 * d['kol']; KLV.rotation_euler = (0, -a, 0); BNC.location = (17 - 8.5 * d['cek'], 0, -5); bpy.context.view_layer.update(); uc = KLV.matrix_world @ Vector((-1, -2.4, -11)); kol_ayar(KL3, (-58, -34, 2), (-16.5, -1.6, 33.4), (0, 0, -4)); yaz(PRM, [Vector((-15, -5.5, 32)) * (1 - w) ** 2 + (Vector((-10, -12, 30)) * 2 * w * (1 - w)) + uc * w * w for w in np.linspace(0, 1, 9)])
    O.kamera(d, .97, d['sars']); bpy.context.view_layer.update(); W = lambda p: (p[0], p[1], p[2] + Z)
    ANK.clear(); tp = tuple(TM.location); ANK.update(buyuk=W((RC[6] * -.55, 6 * YA, RC[6] * .80)), kucuk=W((-1.5, -.3, RC[0] * .8)), dizi=W((-6.0, 6 * YA, 5.4)), govde=W(tuple((Vector(LK[0].location) + Vector(PM[0][1].location)) / 2)), ust=W((GX, d['kd'] * YA - 1.2, GZ)), alt=W((tp[0], tp[1] - 1.2, tp[2])), yay=W(tuple((Vector(LK[1].location) + Vector(PM[0][1].location)) / 2 + Vector((0, -.8, 0)))), tel=W((-11.9, -5, -2.5)), zust=W((GX + 2, d['kd'] * YA, GZ + 5)), kol=tuple(KLV.matrix_world @ Vector((0, -2, -9))), gtel=tuple(GID.matrix_world @ Vector((13, -.5, -5))), bnc=tuple(BNC.matrix_world.translation), arka=tuple(BIS.matrix_world @ Vector((-17, -2, 10))), elv=tuple(BIS.matrix_world @ Vector((14.6, -6, 32))), aynab=tuple(BIS.matrix_world @ Vector((-17, -2, 12))), tekc=tuple(W1.matrix_world.translation), elu=tuple(ELK[1].matrix_world.translation), alta=W((tp[0] - 3, tp[1], tp[2])))
    return d
def stilli(d):
    i, s, dd = d['i'], d['s'], D[d['i']]
    return (i == 3 and s > 1.5) or (i == 4 and s > 1.5) or (i == 6 and s > .62 * dd + .6) or (i == 7 and s > 1.4) or (i == 8 and s > 1.3) or (i == 9 and s > 1.1) or i == 10 or (i == 12 and s < 1.9)
if __name__ == '__main__': calistir(kur, stilli, ('kd', 'q', 'kol', 'el', 'tk'))
