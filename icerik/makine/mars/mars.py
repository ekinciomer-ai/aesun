"""Makinenin İçinde 22 · Marş motoru. Kaynak: Commercial Motor 27.12.1980 (volan dişlisiyle küçük dişli arası oran ≈15:1), The Engineering Mindset 'Starter Motor Explained' (bobin çubuğu çeker, kol dişliyi iter, sonra kalın uçlar birleşir; tek yönlü kavrama; yay geri çeker), ScienceInsights (100–300 A), Wikipedia 'Starter (engine)' (10–15 sn denemeden sonra en az 10 sn bekle; 1912 Cadillac; kolla çalıştırma yaralanmaları), AA ve Firestone (tık sesi çoğu zaman zayıf akü). Ölçüler temsilî, hareketler yavaşlatılmıştır. Motor ekseni x; kamera -y; volan dişlisi arkada sağda."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ortak3b import *
import ortak3b as O
from araba_kesit import *
from yuzey import *
_AL = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'alt.json')))
def Q(i, b, n=0, v=.5):
    """i. bölümde b ile başlayan kelimenin bölüm içi oranı (0-1); b demet olabilir"""
    b = (b,) if isinstance(b, str) else b
    z = [w['a'] for g in _AL for w in g['w'] if T0[i] - .02 <= w['a'] < T0[i + 1] and w['t'].lower().replace('i̇', 'i').startswith(b)]
    if len(z) <= n: print('NOT: kelime yok', i, b); return v
    return (z[n] - T0[i]) / D[i]
q0 = Q(0, 'peki', 0, .6); q1 = Q(1, ('şimdi', 'bugün'), 0, .6); q4 = Q(4, ('demir', 'çubuğ'), 0, .55); q5 = Q(5, ('küçük', 'iter'), 0, .4); q5b = Q(5, ('büyük', 'sokar', 'geçer'), 0, .7); q6 = Q(6, ('birleştirir', 'birbirine'), 0, .45); q6b = Q(6, 'akım', 0, .55); q8 = Q(8, ('tek', 'dişli'), 0, .4); q10 = Q(10, ('bobin', 'çubuk'), 0, .65); q11 = Q(11, 'yoksa', 0, .7)
def ham(t):
    """set 0 araba · 1 kesit marş motoru · 2 tek yönlü kavrama (önden) · 3 kapalı marş motoru · 4 kollu eski araba | E: çubuk ve dişli yolu 0-1 · wp: küçük dişli devri (tur/sn) · wd: kavramada dış halka devri · ak: akım · an: anahtar 0-1 · mt: motor hâli 0 duruyor 1 dönüyor · isi: aşırı ısınma"""
    i, u, s = seg(t); d = dict(i=i, u=u, s=s, set=1, E=0., wp=0., wd=0., ak=0., an=0., mt=0., isi=0., sars=0., bob=0.)
    if i == 0: d.update(set=0, an=sm(.06, .16, u) * (1 - .5 * sm(.42, .5, u)), mt=.25 * sm(.16, .2, u) + .75 * sm(.36, .46, u), sars=.10 * math.exp(-((u - .42) / .05) ** 2))
    elif i == 1:
        if u < q1 - .02: d.update(set=4)
        else: v = (u - q1 + .02) * D[1]; e = sm(.3, .8, v); d.update(E=e, bob=sm(.1, .3, v), ak=float(v > .8), wp=.8 * sm(.8, 1.3, v))
    elif i == 2: d.update(set=3 if u < .42 else 1)
    elif i == 4: d.update(bob=sm(.12, .3, u), E=sm(q4 - .03, q4 + .14, u))
    elif i == 5: d.update(bob=1., E=.0 + .62 * sm(q5 - .12, q5 + .10, u) + .38 * sm(q5b - .06, q5b + .10, u))
    elif i == 6: d.update(bob=1., E=lerp(.70, 1, sm(q6 - .14, q6 + .02, u)), ak=float(u > q6b - .02), wp=.8 * sm(q6b + .02, q6b + .22, u))
    elif i == 7: d.update(bob=1., E=1., ak=1., wp=.8)
    elif i == 8: k = sm(q8 - .02, q8 + .10, u); d.update(set=2, wd=.30 * (1 - .7 * k), wp=lerp(.30, .95, k), ak=1 - k)
    elif i == 9: d.update(bob=1., E=1., ak=1., wp=.8)
    elif i == 10:
        if u < q10 - .03: d.update(set=0, an=sm(.04, .14, u))
        else: v = (s - (q10 - .03) * D[10]) % 1.15; e = sm(.15, .3, v) * (1 - sm(.85, 1.0, v)); d.update(E=e, bob=e, sars=.10 * math.exp(-((v - .3) / .05) ** 2))
    elif i == 11:
        if u < q11 - .03: d.update(set=0, an=sm(.10, .18, u) * (1 - sm(q11 - .25, q11 - .18, u)), mt=.22 * (.10 < u < q11 - .22))
        else: d.update(E=1., bob=1., ak=1., wp=.8, isi=sm(q11 - .03, .93, u))
    elif i == 12: q = .5 - .5 * math.cos(s * 2 * PI / max(2., D[i])); d.update(E=sm(.1, .6, q), bob=q, ak=float(q > .6), wp=.8 * sm(.6, .8, q))
    return d
S = [ham(f / FPS) for f in range(NF)]; AP_ = np.cumsum([d['wp'] for d in S]) * 2 * PI / FPS; AD_ = np.cumsum([d['wd'] for d in S]) * 2 * PI / FPS
for f in range(1, NF):      # set 1 ve 2 açıları ayrı bölümlerde sıfırdan başlasın
    if S[f]['i'] != S[f - 1]['i']: AP_[f:] -= AP_[f]; AD_[f:] -= AD_[f]
Z = 24.; ZB = Z + 14.5; EY = 6.0; PHI = math.radians(86); C2 = 60.; YC, ZC = C2 * math.cos(PHI), Z + C2 * math.sin(PHI)
GOVD = mat('govd', (.20, .23, .28), .75, .36, .2)[0]; MIK = mat('mik', (.62, .06, .05), .1, .36, .4)[0]; BAK = mat('bak', (.82, .30, .09), 1, .24)[0]; BOB = mat('bob', (.80, .30, .08), .9, .30)[0]; ROT = mat('rot', (.40, .43, .48), .95, .30)[0]; DSL = mat('dsl', (1, .42, .02), .35, .30, .4)[0]; KVR = mat('kvr', (.04, .26, .70), .3, .32, .5)[0]; CUBM = mat('cubm', (.80, .84, .90), 1, .16)[0]; KOLM = mat('kolm', (.10, .68, .34), .1, .34, .5)[0]; VOLN = mat('voln', (.50, .53, .58), .95, .28)[0]; VOLI = mat('voli', (.10, .12, .16), .4, .58)[0]; KAPK = mat('kapk', (.03, .035, .045), 0, .4, .4)[0]; KABL = mat('kabl', (.75, .03, .02), 0, .42, .4)[0]; AKU = mat('aku', (.04, .07, .14), 0, .4, .4)[0]; FIR = mat('fir', (.05, .05, .06), 0, .6)[0]; ELK = mat('elk', (1, .78, .12), 0, .3, 0, 6.)[0]; MAS = mat('mas', (.10, .12, .15), .5, .5)[0]; MILK = mat('milk', (.72, .75, .80), 1, .2)[0]; RUL = mat('rul', (.95, .80, .10), .3, .25, .4)[0]; ANH = mat('anh', (1, .78, .05), .4, .25, .5)[0]; ISK = mat('isk', (.94, .94, .90), 0, .4)[0]
def bs(m): return next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs
def _duz(o):
    import bmesh; bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
def tx(ad, prof, m, g, yarim=False, r=.10, n=96, z=0.):
    """(yarıçap, x) profilini x ekseni çevresinde döndürür; yarim: arka yarı + kesit yüzü (y=0)"""
    o = torna(ad, prof, m, g, yarim, kesit_malz(m) if yarim else None, r=r, n=n)
    for v in o.data.vertices: x, y, w = v.co; v.co = (w, y, -x + z)
    return _duz(o)
def dik(r0, r1, x0, x1): return [(r0, x0), (r1, x0), (r1, x1), (r0, x1)]
def ex(ad, pts, x0, x1, m, g, bev=.05):
    o = ekst(ad, pts, x0, x1, m, g, bev)
    for v in o.data.vertices: x, y, z = v.co; v.co = (y, x, z)
    return _duz(o)
def cark(N, m=.75, ad=1.35):
    R = N * m / 2; p = []; a1 = 2 * PI / N
    for k in range(N):
        for q, r in ((-.28, R - .58 * ad), (-.13, R + .48 * ad), (.13, R + .48 * ad), (.28, R - .58 * ad)): a = (k + q) * a1; p.append((r * math.cos(a), r * math.sin(a)))
    return p
def sarmal(r, x0, x1, tur, tel, m, g, z): return boru('srm', [(lerp(x0, x1, k / (18 * tur)), r * math.cos(2 * PI * k / 18), z + r * math.sin(2 * PI * k / 18)) for k in range(18 * tur + 1)], tel, m, g)
# ---- KESİT MARŞ MOTORU (set 1) ----
K = 'ks'
tx('gv', dik(7.1, 8.2, -23, 1), GOVD, K, True, .15, z=Z); tx('gva', [(1.3, -24), (8.2, -24), (8.2, -22.8), (1.3, -22.8)], GOVD, K, True, .12, z=Z); tx('mk', dik(5.35, 7.05, -15, -1.5), MIK, K, True, .12, z=Z); tx('on', [(7.0, .9), (8.2, .9), (8.2, 4.2), (6.4, 6.0), (5.4, 6.0), (5.4, 5.2), (7.0, 3.4)], GOVD, K, True, .12, z=Z); tx('onb', [(1.3, 17.6), (3.4, 17.6), (5.6, 16.6), (6.4, 19.2), (1.3, 19.2)], GOVD, K, True, .12, z=Z)
ekst('kopru', [(6.0, Z - 5.0), (17.2, Z - 5.0), (19.0, Z - 2), (19.0, Z - 6.8), (4.2, Z - 8.1), (4.2, Z - 6.4)], .3, 3.2, GOVD, K, .15)
RT = ebeveyn('ROTOR', tx('rt', dik(0, 4.9, -14.5, -2), ROT, K, z=0), silx('rm', -23.6, 19.0, 1.05, 0, MILK, K, n=40), *[kutu('rb', (-15.6, -.55, 4.25), (-.9, .55, 5.12), BAK, K, .12) for _ in range(12)], tx('rs1', dik(1.2, 4.7, -16.4, -14.4), BAK, K, r=.5), tx('rs2', dik(1.2, 4.7, -2.1, -.2), BAK, K, r=.5), *[kutu('ko', (-20.6, -.62, 2.0), (-17, .62, 2.95), BAK, K, .08) for _ in range(10)], silx('koy', -20.4, -17.2, 2.3, 0, FIR, K, n=40)); RT.location = (0, 0, Z)
for n_, k_ in (('rb', 12), ('ko', 10)):
    for k, o in enumerate([o for o in RT.children if o.name.split('.')[0] == n_]): o.data.transform(Matrix.Rotation(k * 2 * PI / k_, 4, 'X'))
for sg in (1, -1): kutu('frc', (-20.2, -.9, Z + sg * 3.05 - (0 if sg > 0 else 2.6)), (-17.6, .9, Z + sg * 3.05 + (2.6 if sg > 0 else 0)), FIR, K, .1); kutu('frt', (-20.8, -.2, Z + sg * 5.6 - (0 if sg > 0 else 1.5)), (-17, 1.6, Z + sg * 5.6 + (1.5 if sg > 0 else 0)), BAK, K, .1)
# kayan takım: kavrama + küçük dişli (durgun yeri: dişli x 6.6..10.4)
KV = ebeveyn('KAVR', tx('kv1', dik(1.15, 4.3, 2.9, 6.1), KVR, K, r=.15), tx('kv2', dik(1.15, 2.5, 1.0, 2.9), KVR, K, r=.1), tx('kv3', dik(1.15, 3.3, .6, 1.2), KVR, K, r=.1), *[kutu('kvi', (3.2, -.3, 4.1), (5.8, .3, 4.42), ISK, K, .05) for _ in range(3)])
for k, o in enumerate([o for o in KV.children if o.name.startswith('kvi')]): o.data.transform(Matrix.Rotation(k * 2 * PI / 3, 4, 'X'))
PN = ebeveyn('PINYON', ex('pn', cark(10), 6.7, 10.6, DSL, K, .10), silx('pn2', 6.1, 6.8, 2.6, 0, DSL, K, n=40), silx('pni', 10.55, 10.68, .55, 2.0, ISK, K, n=20)); KT = ebeveyn('KAYAN', KV, PN); KT.location = (0, 0, Z)
# volan dişlisi
VL = ebeveyn('VOLAN', ex('vd', cark(150), 12.9, 16.3, VOLN, K, 0), silx('vi', 12.2, 17.0, 51.5, 0, VOLI, K, n=128), *[silx('vc', 11.9, 12.3, 1.5, 47.5, CUBM, K, n=24) for _ in range(24)], *[kutu('vis', (12.1, -.7, 48.5), (12.22, .7, 53.5), ISK if k else DSL, K, 0) for k in range(8)]); VL.location = (0, YC, ZC)
for n_, k_ in (('vc', 24), ('vis', 8)):
    for k, o in enumerate([o for o in VL.children if o.name.split('.')[0] == n_]): o.data.transform(Matrix.Rotation(k * 2 * PI / k_ + .13 * (n_ == 'vc'), 4, 'X'))
# bobin
tx('bg', [(5.3, -15.4), (6.0, -15.4), (6.0, -1.4), (2.75, -1.4), (2.75, -2.2), (5.3, -2.2)], GOVD, K, True, .1, z=ZB); tx('bs', dik(2.75, 5.25, -14.6, -2.4), BOB, K, True, .15, z=ZB); [ekst('bt', [(-14.2 + .98 * k + .42 * math.cos(a), ZB + sg * (3.15 + .72 * j) + .30 * math.sin(a)) for a in np.linspace(0, 2 * PI, 11)[:-1]], -.07, .05, BAK, K, 0) for k in range(12) for j in range(3) for sg in (1, -1)]
tx('cek', dik(.75, 2.68, -15.4, -11.3), ROT, K, True, .1, z=ZB); tx('tb', [(.0, -24.6), (6.0, -24.6), (6.0, -15.5), (5.2, -15.5), (5.2, -23.8), (.0, -23.8)], KAPK, K, True, .15, z=ZB)
UC = [(silx('uc', -27.6, -22.0, .85, ZB + sg * 2.9, BAK, K, n=28), silx('uck', -22.5, -21.6, 1.5, ZB + sg * 2.9, BAK, K, n=32), silx('ucs', -26.4, -25.0, 1.7, ZB + sg * 2.9, CUBM, K, n=6)) for sg in (1, -1)]
CB = ebeveyn('CUBUK', silx('cb1', -5.0, 6.4, 2.35, 0, CUBM, K, n=48), silx('cb2', 6.4, 9.4, .9, 0, CUBM, K, n=28), silx('cb3', 5.6, 6.4, 3.9, 0, CUBM, K, n=48), silx('cb4', -16.2, -5.0, .5, 0, CUBM, K, n=24)); CB.location = (0, 0, ZB); DK = ebeveyn('DISK', silx('dk', -.45, .45, 4.3, 0, BAK, K, n=56)); DK.location = (-16.2, 0, ZB)
GY = sarmal(3.2, 0, 1, 5, .28, YAYT, K, 0); GYN = [tuple(p.co) for p in GY.data.splines[0].points]
# kol (mafsal x=5.2, iki ucun ortası)
LX, LZ = 5.4, (Z + ZB) / 2 + .6; LU, LA = ZB - LZ, LZ - Z
LV = ebeveyn('KOL', ekst('lv', [(-.75, LU + .9), (.75, LU + .9), (1.15, 0), (.8, -LA + 2.4), (-.8, -LA + 2.4), (-1.15, 0)], -3.3, -2.5, KOLM, K, .2), silx('lvp', -4.0, 1.5, .8, 0, CUBM, K, x=0, eks='Y', n=28), silx('lvu', -3.6, 1.0, .55, LU, CUBM, K, x=0, eks='Y', n=24), kutu('lvc', (-1.35, -3.35, -LA + 1.2), (1.35, -2.45, -LA + 3.3), KOLM, K, .3)); LV.location = (LX, 0, LZ); ekst('lvb', [(4.0, LZ - 1.4), (6.8, LZ - 1.4), (6.2, LZ + 1.6), (4.6, LZ + 1.6)], 1.2, 3.0, GOVD, K, .2)
KBL = [(-27, -.3, ZB - 2.9), (-29, -.4, ZB - 4.5), (-28.6, -.3, Z + 5), (-25.5, 0, Z + 2.5), (-24, 0, Z + 2)]; AKB = [(-27, -.3, ZB + 2.9), (-30, -.5, ZB + 4.2), (-34, 0, ZB + 2), (-36.5, 1.5, ZB - 6), (-37, 2, 17.6)]
def egri(P_, n=40):
    """noktalardan geçen yumuşak eğri (Catmull-Rom)"""
    P_ = np.array(P_, float); Q_ = np.vstack([2 * P_[0] - P_[1], P_, 2 * P_[-1] - P_[-2]]); o = []
    for u in np.linspace(0, len(P_) - 1, n): k = min(int(u), len(P_) - 2); t = u - k; a, b, c, e = Q_[k:k + 4]; o.append(tuple(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - e) * t * t + (3 * b - a - 3 * c + e) * t ** 3)))
    return o
K1, K2 = egri(KBL, 24), egri(AKB, 40); boru('k1', K1, .7, KABL, K); boru('k2', K2, .8, KABL, K); kutu('ak', (-49, -6, .6), (-31.5, 8, 15), AKU, K, .6); kutu('ak2', (-49.4, -6.4, 14.4), (-31.1, 8.4, 16.4), KAPK, K, .4); silx('akp', 16.2, 18.4, 1.0, 2, CUBM, K, x=-37, eks='Z'); silx('akn', 16.2, 18.4, 1.0, 2, CUBM, K, x=-45, eks='Z'); yazi('+', 5, (-37, -6.5, 8.6), K, ISK, ex=.1); yazi('−', 5, (-45, -6.5, 8.6), K, ISK, ex=.1)
kutu('ms', (-24, -6, 0), (8, 9, 1.4), MAS, K, .4); [kutu('ay', (x, .4, 1), (x + 2.6, 7, Z - 7.6), MAS, K, .3) for x in (-20, -5)]; ELT = [kure('el', .62, ELK, 'elk', 12) for _ in range(26)]
# ---- KAVRAMA ÖNDEN (set 2) ---- düzlem x-z
Z2 = 26.; RH, RM = 5.0, 1.5
def halka2(ad, ic, dis, y0, y1, m, g):
    n = len(ic); V = [(x, y, z) for y in (y0, y1) for L in (ic, dis) for x, z in L]; F = []
    for k in range(n): j = (k + 1) % n; F += [(k, j, n + j, n + k), (2 * n + k, 3 * n + k, 3 * n + j, 2 * n + j), (k, 2 * n + k, 2 * n + j, j), (n + k, n + j, 3 * n + j, 3 * n + k)]
    return ekle(_duz(nesne(ad, V, F, [m], None, True)), g)
CP = [k * PI / 2 + .35 for k in range(4)]; WP = .80; ic = []
for c_ in CP: ic += [(5.2, c_ + (PI / 2 - .0) * 0 - .02)] + [(lerp(RH + 2 * RM - .12, RH + 2 * RM + .75, q), c_ + WP * q) for q in np.linspace(0, 1, 14)] + [(5.2, c_ + WP + .02)] + [(5.2, c_ + lerp(WP + .04, PI / 2 - .04, q)) for q in np.linspace(0, 1, 8)]
icp = [(r * math.cos(a), r * math.sin(a)) for r, a in ic]; dsp = [(11.4 * math.cos(a), 11.4 * math.sin(a)) for r, a in ic]
DH = ebeveyn('DISH', halka2('dh', icp, dsp, -2, 2, KVR, 'kv'), *[silx('dhi', -2.2, -1.9, .7, 10 * math.sin(a), ISK, 'kv', x=10 * math.cos(a), eks='Y', n=20) for a in (0.0, PI / 2, PI, 1.5 * PI)]); DH.location = (0, 0, Z2)
IH = ebeveyn('ICH', silx('ih', -2.4, 2.2, RH, 0, CUBM, 'kv', x=0, eks='Y', n=72), ekst('ihp', cark(10, .80, 1.4), -6.2, -2.4, DSL, 'kv', .10), silx('ihm', -6.5, -6.1, 1.2, 0, MILK, 'kv', x=0, eks='Y', n=36), silx('ihi', -6.45, -6.15, .5, 2.3, ISK, 'kv', x=0, eks='Y', n=20)); IH.location = (0, 0, Z2)
RL = [silx('rl', -2.15, 2.0, RM, 0, RUL, 'kv', x=0, eks='Y', n=40) for _ in CP]; RY = [boru('ry', [(0, 0, 0)] * 22, .16, KOLM, 'kv') for _ in CP]
kutu('kva', (-3, 2.4, 0), (3, 6, Z2), MAS, 'kv', .4); silx('kvb', 2.2, 6, 3, Z2, MAS, 'kv', x=0, eks='Y'); kutu('kvt', (-14, -5, 0), (14, 9, 1.6), MAS, 'kv', .5)
# ---- KAPALI (set 3) ----
tx('pg', [(0, -24), (7.6, -24), (8.2, -23), (8.2, 4.2), (6.4, 6.0), (6.4, 9), (0, 9)], GOVD, 'kap', r=.4, z=Z); tx('pb', [(0, -15.4), (6, -15.4), (6, -1.4), (0, -1.4)], GOVD, 'kap', r=.4, z=ZB); tx('pt', [(0, -24.6), (6, -24.6), (6, -15.5), (0, -15.5)], KAPK, 'kap', r=.4, z=ZB); [silx('pu', -27.6, -24, .85, ZB + sg * 2.9, BAK, 'kap', n=24) for sg in (1, -1)]; [silx('pus', -26.4, -25, 1.7, ZB + sg * 2.9, CUBM, 'kap', n=6) for sg in (1, -1)]
kutu('pk', (-1, -4, Z + 6), (8, 4, ZB + 3.6), GOVD, 'kap', 1.2); tx('pp', dik(0, 4.3, 9, 10.5), KVR, 'kap', r=.1, z=Z); PK2 = ex('pd', cark(10), 10.5, 14.4, DSL, 'kap', .1); PK2.location = (0, 0, Z); silx('pm', 14, 19, 1.05, Z, MILK, 'kap', n=32); tx('pn3', [(1.3, 17.0), (5.0, 17.0), (5.0, 19.2), (1.3, 19.2)], GOVD, 'kap', r=.3, z=Z); ekst('pkp', [(6.0, Z - 6.2), (16.8, Z - 5.0), (19.0, Z - 2), (19.0, Z - 6.8), (4.2, Z - 8.1)], -3, 3, GOVD, 'kap', .4); boru('pc', K1, .7, KABL, 'kap'); kutu('pms', (-24, -6, 0), (8, 9, 1.4), MAS, 'kap', .4); [kutu('pay', (x, -4, 1), (x + 2.6, 6, Z - 7.4), MAS, 'kap', .3) for x in (-20, -5)]; kutu('pet', (-16, -8.5, Z - 2.6), (-5, -7.9, Z + 2.6), ISK, 'kap', .2); yazi('12 V', 3.6, (-10.5, -8.6, Z), 'kap', KAPK, ex=.06)
# ---- KOLLU ESKİ ARABA (set 4) ---- ön -x
A4 = 'ant'; KAPA = mat('kapa', (.03, .16, .10), .2, .28, 1., var=.02)[0]; TEKM = mat('tekm', (.86, .80, .66), 0, .6)[0]; PIRA = mat('pirA', (.92, .62, .20), 1, .2)[0]; DERI = mat('deri', (.22, .07, .03), 0, .45, .3)[0]; TOPR = mat('topr', (.42, .32, .20), 0, .9, bump=.3, bs=1)[0]; GOM2 = mat('gom2', (.78, .74, .62), 0, .75, bump=.2, bs=4)[0]
kutu('ayr', (-200, -200, -1), (200, 60, 0), TOPR, A4, 0); kutu('ayc', (-200, 40, -1), (200, 118, .5), CIM, A4, 0); kutu('ayg', (-300, 116, -100), (300, 118, 220), GOK, A4, 0); [elips(CIM, A4, (50, 14, 22 + 7 * (k % 2)), (-100 + 62 * k, 108, -2), 40) for k in range(5)]
for k in range(5): x = -78 + 38 * k; y = 66 + 10 * (k % 2); silx('agv', 0, 15, 1.5, 0, GOVT, A4, x=x, y=y, eks='Z', n=20); [elips(YAPR, A4, r_, (x + a, y, z_), 24) for r_, a, z_ in (((8, 7, 8), 0, 21), ((6, 6, 6), 5, 17), ((6, 6, 6), -5, 17))]
kutu('kaput', (-14, -5.5, 12), (8, 5.5, 25), KAPA, A4, 1.2); kutu('rad4', (-15.4, -6, 10.5), (-13.6, 6, 26.5), PIRA, A4, .6); kutu('rad5', (-15.8, -5, 12), (-15.2, 5, 24.6), FIR, A4, .1); [kutu('rad6', (-16.0, -4.9 + 1.2 * k, 12.1), (-15.7, -4.6 + 1.2 * k, 24.5), PIRA, A4, .05) for k in range(9)]; [kutu('kpy', (x, -5.75, 15), (x + .8, -5.3, 22), FIR, A4, .1) for x in (-10, -7.6, -5.2, -2.8, -.4, 2)]
kutu('sasi', (-15, -6, 8.6), (52, 6, 11), KAPK, A4, .4); kutu('gv4', (8, -9, 11), (50, 9, 21), KAPA, A4, 1.2); kutu('kl4', (18, -8, 20), (28, 8, 24), DERI, A4, 1.2); kutu('kl5', (26, -8, 22), (30, 8, 36), DERI, A4, 1.2); kutu('kl6', (40, -8, 20), (48, 8, 36), DERI, A4, 1.4); kutu('tnt', (8, -9.6, 44), (52, 9.6, 46), KAPK, A4, .8); [boru('tdr', [(x, y, 21), (x, y, 45)], .5, PIRA, A4) for x in (10, 48) for y in (-8.6, 8.6)]; boru('drk', [(9, -3, 22), (17, -3, 31)], .5, KAPK, A4); DRK = boru('drs', [(3.8 * math.cos(a), 3.8 * math.sin(a), 0) for a in np.linspace(0, 2 * PI, 33)[:-1]], .4, KAPK, A4, True); DRK.location = (17, -3, 31); DRK.rotation_euler = (0, .9, 0)
for x in (-9, 42):
    for y in (-10.5, 9): silx('tk4', y, y + 1.8, 9.6, 9.6, LASTIK, A4, x=x, eks='Y', n=64); silx('tk5', y - .1, y + 1.9, 8.4, 9.6, TEKM, A4, x=x, eks='Y', n=64); silx('tk6', y - .3, y + 2.1, 7.4, 9.6, KAPA, A4, x=x, eks='Y', n=64); silx('tk7', y - .7, y + 2.5, 1.5, 9.6, PIRA, A4, x=x, eks='Y', n=32); [boru('tk8', [(x + 1.2 * math.cos(a), y - .5, 9.6 + 1.2 * math.sin(a)), (x + 7.8 * math.cos(a), y - .5, 9.6 + 7.8 * math.sin(a))], .38, TEKM, A4) for a in np.arange(12) * PI / 6]
    for y in (-9.6, 9.9): ekst('cmr', [(x + 11.6 * math.cos(a), 9.6 + 11.6 * math.sin(a)) for a in np.linspace(.15, PI - .15, 20)] + [(x + 10.9 * math.cos(a), 9.6 + 10.9 * math.sin(a)) for a in np.linspace(PI - .15, .15, 20)], y - 1.6, y + 1.6, KAPA, A4, .1)
for y in (-8, 8): silx('fr4', -16.6, -13.4, 2.6, 21, PIRA, A4, y=y, n=40); silx('fr5', -16.9, -16.5, 2.2, 21, mat('fr', (1, .9, .6), 0, .3, .3, .6)[0], A4, y=y, n=40)
KRX, KRZ, KRR = -17.5, 10.4, 4.2; KR = ebeveyn('KRANK', silx('kr1', -2.4, 3, .6, 0, CUBM, A4, n=24), kutu('kr2', (-3.0, -.5, -.5), (-2.0, .5, KRR + .5), CUBM, A4, .2), silx('kr3', -7.2, -2.6, .7, KRR, DERI, A4, n=24)); KR.location = (KRX, 0, KRZ)
AE, KE_ = adam3(A4, GOM2); AE.scale = (2.5,) * 3; AE.location = (-27, 7.5, 0); AE.rotation_euler = (0, 0, .62); KA4 = [kol3(A4, GOM2, 1.5, 1.9) for _ in range(2)]; [setattr(o, 'parent', KE_) for o in (elips(DERI, A4, (2.75, 2.7, 1.3), (0, .1, 2.0), 36), elips(DERI, A4, (2.0, 1.5, .35), (0, -2.3, 1.55), 28))]; [setattr(o, 'parent', AE) for o in (boru('ask', [(x, -1.75, 5.9), (x * 1.1, -2.05, 4.2), (x * 1.1, -1.5, 2.6)], .22, DERI, A4) for x in (-1.1, 1.1))]
# ---- ARABADA anahtar ve marş motoru ----
ANK_ = (1.6, -7.2, 27.2); silx('ans', -.4, 2.0, 1.5, ANK_[2], CUBM, 'arc', y=ANK_[1], n=36); AH = ebeveyn('ANAHTAR', kutu('ah1', (0, -.35, -.35), (2.4, .35, .35), ANH, 'arc', .1), silx('ah2', 2.2, 2.8, 1.5, 0, ANH, 'arc', n=32), kutu('ah3', (2.1, -.5, 1.0), (2.9, .5, 3.0), ANH, 'arc', .2)); AH.location = ANK_
MR0 = ebeveyn('MR0', silx('mr0', -28.6, -21.6, 1.9, 0, DSL, 'arc', n=40), silx('mr1', -27, -23, 1.3, 3.0, KVR, 'arc', n=32), silx('mr2', -21.6, -20.4, .9, 0, CUBM, 'arc', n=24)); MR0.location = (0, -8.4, 17.8)
isik3(K, (-34, -50, 50), (-4, 0, 26), 26, 17000); isik3(K, (20, -60, 20), (0, 0, 26), 24, 8000, (.8, .9, 1)); isik3('kv', (-16, -60, 46), (0, 0, 26), 26, 15000); isik3('kap', (-26, -60, 50), (-4, 0, 26), 30, 18000); isik3(A4, (-50, -80, 80), (-6, 0, 16), 44, 60000, (1, .93, .82)); isik3(A4, (40, -70, 50), (0, 0, 18), 40, 20000, (.85, .92, 1)); isik3(A4, (0, 30, 110), (0, 100, 30), 60, 30000)
ortam(); yuzey_uygula(haric=('zemin', 'duvar', 'ten', 'sac', 'beyaz', 'cizgi', 'gok', 'cimen', 'asf', 'yaprak', 'govt', 'isrt', 'isr2', 'isk', 'elk', 'topr', 'tekm', 'fr', 'voln', 'rul'))
for o in sc.objects:
    if o.name.startswith('serit3'): o.location.x = -18; o.data.size = 22
    if o.name.startswith('bag'): pass
IB, IG, IM = bs(BOB), bs(GOVD), bs(BAK)
for I_ in (IB, IM): I_['Emission Color'].default_value = (1, .28, .03, 1)
IR = bs(ROT); IR['Emission Color'].default_value = (1, .10, .01, 1); IK = bs(MIK); IK['Emission Color'].default_value = (1, .08, .01, 1); IRL = bs(RUL); IRL['Emission Color'].default_value = (1, .06, .01, 1)
W1 = (-6, 0, Z + 7)
KAM[:] = [(0, 0, .34, (21, -62, 41), (4, -3, 29), (15, -50, 36), (3, -4, 28), 44, 44, 11), (0, .34, 1, (6, -84, 42), (-6, 0, 25), (-20, -62, 39), (-22, -6, 18), 46, 40, 11), (1, 0, q1 - .02, (-62, -76, 34), (-14, 0, 19), (-50, -60, 26), (-18, 2, 17), 46, 44, 12), (1, q1 - .02, 1, (-38, -108, Z + 26), W1, (-28, -102, Z + 20), W1, 46, 46, 12),
 (2, 0, .42, (-42, -108, Z + 30), (-6, 0, Z + 6), (-28, -104, Z + 22), (-6, 0, Z + 6), 46, 46, 12), (2, .42, 1, (-34, -106, Z + 22), W1, (-24, -104, Z + 17), W1, 46, 46, 12), (3, 0, 1, (-26, -106, Z + 18), W1, (-20, -104, Z + 15), W1, 46, 46, 12),
 (4, 0, 1, (-22, -60, ZB + 12), (-5, 0, ZB - 1), (-12, -50, ZB + 7), (-5, 0, ZB - 2), 44, 44, 11), (5, 0, 1, (-20, -64, Z + 20), (5, 0, Z + 7), (-12, -50, Z + 15), (6.5, 0, Z + 6), 44, 44, 11), (6, 0, q6b - .02, (-38, -50, ZB + 8), (-15, 0, ZB - 2), (-32, -44, ZB + 5), (-16, 0, ZB - 2), 44, 44, 11), (6, q6b - .02, 1, (-34, -92, Z + 17), (-10, 0, Z + 7), (-26, -86, Z + 14), (-9, 0, Z + 6), 46, 44, 11),
 (7, 0, 1, (-22, -46, Z + 15), (11, 0, Z + 4), (-14, -40, Z + 11), (12, 0, Z + 4.5), 46, 46, 10), (8, 0, 1, (-8, -58, Z2 + 8), (0, 0, Z2 + 1), (5, -54, Z2 + 4), (0, 0, Z2 + 1), 42, 42, 11), (9, 0, 1, (-52, -126, Z + 26), (-19, 0, Z + 4), (-42, -122, Z + 20), (-19, 0, Z + 4), 48, 48, 12),
 (10, 0, q10 - .03, (20, -58, 40), (4, -3, 29), (15, -50, 36), (4, -3, 29), 44, 44, 11), (10, q10 - .03, 1, (-38, -98, Z + 22), (-8, 0, Z + 8), (-30, -92, Z + 17), (-8, 0, Z + 8), 46, 44, 11), (11, 0, q11 - .03, (22, -74, 42), (4, -2, 29), (16, -58, 37), (4, -3, 29), 46, 44, 11), (11, q11 - .03, 1, (-32, -70, Z + 18), (-7, 0, Z + 6), (-20, -60, Z + 12), (-8, 0, Z + 4), 46, 44, 11), (12, 0, 1, (-40, -106, Z + 22), W1, (-18, -106, Z + 16), W1, 46, 46, 12)]
def kur(f):
    d = S[f]; i, u, s = d['i'], d['u'], d['s']; se = d['set']; t = f / FPS
    for g, v in dict(ortam=se in (1, 2, 3), arc=se == 0, ks=se == 1, kv=se == 2, kap=se == 3, ant=se == 4, elk=se == 1 and d['ak'] > 0).items(): grup(g, bool(v))
    AN = {}
    if se == 1:
        e = d['E']; dx = EY * e; ap = AP_[f] + PHI * 0; th = math.atan((EY / 2 - dx) / LU); CB.location = (-dx, 0, ZB); CB.rotation_euler = (0, 0, 0); DK.location = (max(-21.1, -16.2 - dx), 0, ZB); RT.rotation_euler = (ap, 0, 0); KT.location = (dx, 0, Z); KV.rotation_euler = PN.rotation_euler = (ap + PHI, 0, 0)
        VL.rotation_euler = (PHI + PI + PI / 150 - ap / 15 - PI / 2 * 0, 0, 0); CB.location.x = -dx; LV.rotation_euler = (0, th, 0)
        x0, x1 = -1.2, 5.5 - dx
        for p, (a, b, c, _) in zip(GY.data.splines[0].points, GYN): p.co = (lerp(x0, x1, a), b, ZB + c, 1)
        if d['ak'] > 0:
            n = len(ELT); yol = K2[::-1] + [(-22, -.3, ZB + 2.9), (-21.1, -4.2, ZB), (-22, -.3, ZB - 2.9)] + K1; L_ = np.r_[0, np.cumsum([math.dist(a, b) for a, b in zip(yol, yol[1:])])]; Y_ = np.array(yol)
            for k, o in enumerate(ELT): v = ((k / n + t * .55) % 1) * L_[-1]; p = [float(np.interp(v, L_, Y_[:, j])) for j in range(3)]; o.location = (p[0], p[1] - 1.15, p[2])
        IB['Emission Strength'].default_value = .75 * d['bob']; IB['Emission Strength'].default_value *= 1 - d['isi']; h_ = d['isi']; IM['Emission Color'].default_value = (1, lerp(.28, .04, h_), .01, 1); IM['Emission Strength'].default_value = .12 * d['ak'] + .55 * h_; IR['Emission Strength'].default_value = .42 * h_; IK['Emission Strength'].default_value = .25 * h_
        AN = dict(bob=(-8, -.2, ZB + 4.4), cub=(1 - dx, -2.3, ZB + .6), kol=(LX - .2, -3.3, LZ), dis=(8.6 + dx, -3.4, Z + 1), vol=(13, YC - 14, ZC - 50), rot=(-8, -4.9, Z), ucl=(-22, -1, ZB), kav=(4.6 + dx, -4.2, Z - .6), aku=(-40, -6, 12), mot=(-10, -7, Z - 5), kav2=(13.6, 1.4, Z + 3.6), yay=(2.5 - dx * .5, -3.2, ZB + 1.4))
    if se == 2:
        ad, ap = AD_[f], AP_[f]; k = sm(q8 - .02, q8 + .08, u); DH.rotation_euler = (0, -ad, 0); IH.rotation_euler = (0, -ap, 0); aR = lerp(.10, .42, k)
        for c_, o, y in zip(CP, RL, RY):
            a = c_ + aR + ad; R_ = RH + RM + .02; o.location = (R_ * math.cos(a), 0, Z2 + R_ * math.sin(a)); o.rotation_euler = (0, ap * 2 * k, 0); a0, a1 = a + .26, c_ + WP + ad; P0, P1 = (Vector((6.9 * math.cos(q), -1.2, Z2 + 6.9 * math.sin(q))) for q in (a0, a1)); n_ = Vector((math.cos(a), 0, math.sin(a)))
            for j, p in enumerate(y.data.splines[0].points): p.co = (*(P0.lerp(P1, j / 21) + n_ * (.55 * (1 if j % 4 == 1 else -1 if j % 4 == 3 else 0))), 1)
        IRL['Base Color'].default_value = (.95, lerp(.03, .80, k), .03, 1); IRL['Emission Strength'].default_value = .25 * (1 - k); a = CP[1] + aR + ad; AN = dict(rul=(6.5 * math.cos(a), -2.2, Z2 + 6.5 * math.sin(a)), dish=(-9.6, -2, Z2 - 4), ich=(0, -6.4, Z2 - 3.4), ort=(0, -6.4, Z2))
    if se == 3: AN = dict(ort=(0, -8, Z + 6))
    if se == 4:
        w = 2 * PI * (s * .62 + .10 * math.sin(s * 3.9)); KR.rotation_euler = (w, 0, 0); el = Vector((KRX - 5.2, -KRR * math.sin(w), KRZ + KRR * math.cos(w))); dz = .8 * math.cos(w); AE.location = (-27, 8.2 - .6 * math.sin(w), dz * .5 - .4); AE.rotation_euler = (.20 - .07 * math.cos(w), 0, .62); bpy.context.view_layer.update(); oz = AE.matrix_world
        a, b = oz @ Vector((2.3, -.5, 5.2)), oz @ Vector((-2.3, -.5, 5.2)); kol_ayar(KA4[0], a, el + Vector((1.0, 0, 0)), (1, -3, -1)); kol_ayar(KA4[1], b, el + Vector((-1.2, 0, 0)), (-3, -3, -1)); KE_.rotation_euler = (.25, 0, .1 * math.sin(w)); AN = dict(krank=tuple(el), ort=(0, 0, 20))
    if se == 0:
        m = d['mt']; hz = 3.0 if m < .6 else 15.; ti = (.16 * math.sin(t * 26) if m < .6 else .07 * math.sin(t * 60)) * (m > 0); MT0.location = (0, 0, ti); MR0.location = (0, -8.4, 17.8 + ti); don = (t * hz * (.4 + .6 * abs(math.sin(t * 9))) if m < .6 else t * hz) * (m > 0); KS0.rotation_euler = (don, 0, 0); VL0.rotation_euler = (don, 0, 0); DS0.location = (-17.9, 0, 16.6); PL0.location = (-16.7, 0, 16.6); TK0.rotation_euler = (0, .3, 0); YRD.location = (4, 0, 0)
        for o in PD0: o.rotation_euler = (0, 0, 0)
        fx, fz = -4.4, 14.3; AY0.location = (fx, -4.8, fz); AY0.rotation_euler = (0, .75, 0); kol_ayar(BC, (14.6, -4.4, 20.6), (fx + 1.6, -4.8, fz + .9), (-1.2, -.3, 5.2)); VTS.rotation_euler = (0, 0, 0); ag = -.95 * d['an']; AH.rotation_euler = (ag, 0, 0); h = Vector(ANK_) + Vector((3.9, -.6 - 1.2 * math.sin(-ag), .9)); kol_ayar(KL[0], (14.4, -4.8, 30), h, (0, -2.6, -3.0)); kol_ayar(KL[1], (14.4, 4.8, 30), (2.6, 4.6, 31.5), (0, 1.4, -2.4)); KF.rotation_euler = (.10, 0, -.15 + .06 * math.sin(s * 2))
        AN = dict(anh=(ANK_[0] + 2.6, ANK_[1] - .6, ANK_[2] + 1.4), mot=(-27, -6, 20), mrs=(-25, -10.2, 18), ort=(-22, -4, 16))
    O.kamera(d, .97, d['sars']); bpy.context.view_layer.update(); ANK.clear(); ANK.update({k: tuple(AN.get(k, (0, 0, 24))) for k in ('bob', 'cub', 'kol', 'dis', 'vol', 'rot', 'ucl', 'kav', 'aku', 'mot', 'kav2', 'yay', 'rul', 'dish', 'ich', 'ort', 'krank', 'anh', 'mrs')}); d['tur'] = AP_[f] / 2 / PI; return d
def stilli(d):
    i, s, dd = d['i'], d['s'], D[d['i']]
    return (i == 1 and .9 < s < (q1 - .02) * dd - .7) or (i == 3 and s > 1.5) or (i == 4 and .7 * 1 < s < q4 * dd - .6) or (i == 7 and s > .5 * dd + .7) or (i == 9 and s > .48 * dd + .7) or (i == 11 and 1.3 < s < (q11 - .03) * dd - .6) or (i == 12 and s < 1.9)
if __name__ == '__main__': calistir(kur, stilli, ('set', 'E', 'wp', 'ak', 'an', 'mt', 'isi', 'tur', 'bob'))
