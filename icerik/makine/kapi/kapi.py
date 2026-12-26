"""Makinenin İçinde 11 · Hidrolik kapı kapatıcı. Kaynak: Locksmith Ledger 'Door Closers 101' (kol dişli mili çevirir, dişli pistonu iter, ana yay sıkışır; açılırken tek yönlü supap yağı kolay geçirir; kapanırken yağ hız ve kilit kanallarından zorla geçer), ADA 404.2.8.1 (90°→12° en az 5 sn), UL FSRI 'Close Before You Doze' (kapalı oda <100°F, açık oda >1000°F). Ölçüler temsilî; gövde önden kesit. Kamera -y, z yukarı; kesit düzlemi y=0."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ortak3b import *
import ortak3b as O
from gunluk3b import *
from yuzey import *
Z = 25.; STR = 7.; RP = 2.45          # kesit merkezi, strok, dişli yarıçapı
def kapan(q, A=90.): return A * (1 - q) if q < 1 else 0.
def ham(t):
    """set 0 koridor · 1 kesit · 2 yangın | aci: kapı açısı (0-90) · xp 0..1 piston (yay sıkışması) · chk tek yönlü kapak · ak yağ akışı (+ açılış, - kapanış) · v1,v2 ayar vidası açıklığı"""
    i, u, s = seg(t); T = D[i]; d = dict(i=i, u=u, s=s, set=1, kap=0., aci=0., chk=0., v1=.7, v2=.6, adam=0., sars=0., torn=0., ates=0., takoz=0., sizi=0., son=0.)
    if i == 0: a = 88 - 70 * sm(.08, .40, u) - 18 * sm(.36, .90, u); d.update(set=0, aci=a, adam=1.)
    elif i == 1: d.update(set=0, aci=6 + 74 * sm(.45, .95, u), adam=2. if u > .4 else 0.)
    elif i == 2: d.update(kap=1. if u < .42 else 0.)
    elif i == 3: d.update(aci=14.)
    elif i == 4: q = sm(.14, .92, u); d.update(aci=90 * q, chk=1. if .14 < u < .92 else 0.)
    elif i == 5: q = sm(.05, .95, u); d.update(aci=10 + 78 * q, chk=eo(.05, .13, u))
    elif i == 6: d.update(aci=88 - 60 * sm(.35, 1., u), chk=1 - eo(.36, .42, u) if u < .42 else 0.)
    elif i == 7: k = sm(.18, .42, u); d.update(aci=80 - 34 * (u / .4 if u < .4 else 1) - 14 * max(0, u - .4) / .6, v1=lerp(1., .12, k), v2=.5, torn=1.)
    elif i == 8: d.update(aci=lerp(70, 22, u / .55) if u < .55 else lerp(16, 0, (u - .55) / .45), v1=.5 + .3 * math.sin(s * 2.2) if .28 < u < .55 else .5, v2=.5 + .3 * math.sin(s * 2.2) if u > .62 else .5, torn=2. if u < .55 else 3.)
    elif i == 9: d.update(set=0, aci=max(0., 90 - 78 * cl((s - .35) / 5.)), adam=3.)
    elif i == 10: d.update(set=2, ates=sm(.02, .5, u))
    elif i == 11: k = u < .58; d.update(set=0 if k else 1, kap=0. if k else 1., aci=62. if k else 0., takoz=1. if k else 0., sizi=0. if k else sm(.60, .95, u), adam=0.)
    elif i == 12: d.update(aci=45 + 43 * math.cos(s * 1.7), chk=1. if math.sin(s * 1.7) < 0 else 0.)
    d['xp'] = d['aci'] / 90.; return d
S = [ham(f / FPS) for f in range(NF)]
_x = np.array([d['xp'] for d in S]); _h = np.r_[0, np.diff(_x)]; _h[np.abs(_h) > .2] = 0; FA = np.cumsum(np.maximum(0, _h)) * 3.2; FK = np.cumsum(np.maximum(0, -_h)) * 3.4
for d, h in zip(S, _h): d['ak'] = float(np.sign(h)) if abs(h) > 2e-4 else 0.
def saydam(ad, c, al, em=0.):
    m, b = mat(ad, c, 0, .08, .5, em); b.inputs['Alpha'].default_value = al; return m
YAG = saydam('yag', (1., .52, .04), .42); YAGK = mat('yagk', (.95, .42, .03), 0, .2, .6)[0]; TANE = mat('tane', (1., .88, .45), 0, .3, 0, 2.6)[0]; GOV = mat('govdem', (.32, .36, .42), .6, .34, .3)[0]; KPL = mat('kapl', (.52, .56, .62), .5, .30, .9)[0]; PIS_ = mat('piston', (.03, .30, .62), .2, .3, .5)[0]; KIRM = mat('kirm', (.80, .03, .02), .1, .3, .5)[0]; YSL = mat('yesil', (.05, .50, .16), .1, .3, .5)[0]; YAYM = mat('yaym', (.80, .86, .95), 1, .22)[0]
GOM = mat('gomlek', (.80, .36, .05), 0, .7, bump=.2, bs=4)[0]; DUVR = mat('duvarb', (.44, .52, .54), 0, .8, bump=.2, bs=2)[0]; KPI = mat('kapim', (.10, .32, .36), 0, .38, .35)[0]; KASA = mat('kasa', (.72, .70, .64), 0, .4, .2)[0]; PRK = mat('parke', (.40, .24, .12), 0, .42, .2, bump=.15, bs=2, var=.1, aniso=(.3, 4, 4))[0]; DUVI = mat('duvari', (.75, .56, .30), 0, .8)[0]; TKZ = mat('takoz', (.62, .36, .10), 0, .6, bump=.3, bs=4)[0]
ALEV = saydam('alev', (1, .13, .0), .80, .30); ALEV2 = mat('alev2', (1, .42, .0), 0, .5, 0, .60)[0]; DUM = saydam('duman', (.05, .05, .055), .42)
def dik(o):
    import bmesh; bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
def torx(ad, prof, mt, g, kesm=None, r=.08):
    """x ekseni çevresinde yarım torna (y>=0): prof = (yarıçap, x)"""
    o = torna(ad, prof, mt, g, True, kesm, r=r); 
    for v in o.data.vertices: a, b, c = v.co; v.co = (c, b, a)
    return dik(o)
# ---- KESİT ---- iç çap 4.4; x -15.5 .. 24
k_ = []; X0, X1, RB = -15.5, 24., 4.4; DEL = -7.4
KG = kesit_malz(GOV)
k_ += [torx('gvd', [(RB, X0), (RB, X1), (5.6, X1), (5.6, X0)], GOV, 'k'), torx('kpl', [(0, X0 - 2.6), (6.3, X0 - 2.6), (6.3, X0), (0, X0)], GOV, 'k', r=.25), torx('kpr', [(0, X1), (6.3, X1), (6.3, X1 + 2.6), (0, X1 + 2.6)], GOV, 'k', r=.25)]
PORT = (-14.6, -10.6, 13.5); gr = .62   # A (kilit), B (hız), dönüş
def blok(x0, x1, z0, z1): o = kutu('blk', (x0, 0, z0), (x1, 5.4, z1), KG, 'k', 0); k_.append(o)
xs = [X0 - 2.6] + [q for p in PORT for q in (p - gr, p + gr)] + [X1 + 2.6]
for a, b in zip(xs[::2], xs[1::2]): blok(a, b, DEL + gr, -RB - .02)
blok(X0 - 2.6, X1 + 2.6, -10.6, DEL - gr); blok(X0 - 2.6, PORT[0] - gr, DEL - gr, DEL + gr); blok(PORT[2] + gr, X1 + 2.6, DEL - gr, DEL + gr); arka = kutu('ark', (X0 - 2.6, 2.2, -10.6), (X1 + 2.6, 5.4, -4), GOV, 'k', 0); k_.append(arka)
k_ += [kutu('kny', (PORT[0] - gr, .02, DEL - gr), (PORT[2] + gr, 2.2, DEL + gr), YAGK, 'k', 0)] + [kutu('kn2', (p - gr + .01, .06, DEL + gr - .02), (p + gr - .01, 2.1, -RB + .3), YAGK, 'k', 0) for p in PORT]
VD = []
for p, m in ((PORT[0], KIRM), (PORT[1], YSL)):
    e = ebeveyn('VD', torna('vgov', [(0, -3.4), (1.15, -3.4), (1.15, 0), (.62, .5), (.12, 2.0), (0, 2.0)], m, 'k', r=.05), silx('vbas', -4.9, -3.4, 1.6, 0, m, 'k', x=0, eks='Z'), kutu('vyar', (-1.7, -.25, -5.0), (1.7, .25, -4.3), KOYU, 'k', 0)); e.location = (p, -.35, DEL - .6); VD.append(e); k_.append(e)
def oil(ad): o = torx(ad, [(0, 0), (RB - .03, 0), (RB - .03, 1), (0, 1)], YAG, 'k', YAG, r=0); k_.append(o); return o
OL, OR_ = oil('ol'), oil('or'); OM = kutu('om', (-8.6, .3, -3.6), (2.9, 3.4, 3.5), YAG, 'k', 0)
# piston: yerel x -12..6.5; pencere -8.8..3
p_ = [torx('pl', [(0, -12), (4.32, -12), (4.32, -8.8), (0, -8.8)], PIS_, 'k', r=.12), torx('pr', [(1.0, 3.0), (4.32, 3.0), (4.32, 6.5), (1.7, 6.5), (1.7, 5.4), (1.0, 4.7)], PIS_, 'k', r=.06)]
DS = 2 * PI * RP / 12; tp = [(-8.9, 4.25), (3.1, 4.25), (3.1, 3.05)]
for n in range(8, -1, -1): x = -8.6 + n * DS; tp += [(x + .72 * DS, 3.05), (x + .55 * DS, 2.35), (x + .25 * DS, 2.35), (x + .08 * DS, 3.05)]
tp += [(-8.9, 3.05)]; p_ += [ekst('krem', tp, .0, 2.4, kesit_malz(PIS_), 'k', .04), ekst('palt', [(-8.9, -4.25), (3.1, -4.25), (3.1, -3.5), (-8.9, -3.5)], 0, 2.4, kesit_malz(PIS_), 'k', .04), kutu('pyag', (3.0, .05, -1.0), (6.5, 1., 1.0), YAGK, 'k', 0)]
BL = kure('bl', 1.05, KROM, 'k', 40); p_.append(BL); p_ += [boru('blt', [(6.6, -.1, sz * 1.5), (6.6, .4, 0), (6.6, -.1, -sz * 1.5)][:2], .16, KROM, 'k') for sz in (1, -1)]
PIS = ebeveyn('PIS', *p_); k_ += [PIS, OM]; OM.parent = PIS
dp = []
for n in range(12):
    for q, rr in ((-.30, RP - .5), (-.15, RP + .42), (.15, RP + .42), (.30, RP - .5)): a = 2 * PI * (n + q) / 12; dp.append((rr * math.cos(a), rr * math.sin(a)))
DSL = ebeveyn('DSL', ekst('dis', dp, -.6, 2.6, PIRINC, 'k', .06), silx('dmil', -1.8, 3.4, 1.15, 0, KROM, 'k', x=0, eks='Y'), kutu('dkr', (-.62, -2.4, -.62), (.62, -1.7, .62), KOYU, 'k', .08), silx('dis2', -.75, -.55, .28, RP * .72, KIRM, 'k', x=0, eks='Y', n=20)); k_.append(DSL)
NY_, NS = 7, 13; yc = bpy.data.curves.new('yay', 'CURVE'); yc.dimensions = '3D'; yc.bevel_depth = .46; yc.bevel_resolution = 4; yc.use_fill_caps = True
for _ in range(NY_): sp = yc.splines.new('POLY'); sp.points.add(NS - 1)
yc.materials.append(YAYM); YAY = ekle(bpy.data.objects.new('yay', yc), 'k'); k_.append(YAY); KES = ebeveyn('KESIT', *k_); KES.location = (-4, 0, Z)
TOR = ebeveyn('TOR', silx('tu', -9, 0, .55, 0, KROM, 'torn', x=0, eks='Z'), silx('tg', -19, -9, 1.9, 0, KRMZ, 'torn', x=0, eks='Z'), silx('tg2', -20, -18.4, 2.1, 0, KOYU, 'torn', x=0, eks='Z')); TOR.parent = KES
TN1 = [kure(f'ta{k}', .30, TANE, 'tan1', 12) for k in range(26)]; TN2 = [kure(f'tb{k}', .30, TANE, 'tan2', 12) for k in range(34)]; rg = np.random.default_rng(6); TF = rg.random((60, 3)); [setattr(o, 'parent', KES) for o in TN1 + TN2]
kutu('ayk1', (-22, 1, 0), (-19, 5, Z - 10.4), KOYU, 'ayak', .4); kutu('ayk2', (15, 1, 0), (18, 5, Z - 10.4), KOYU, 'ayak', .4)
# ---- KAPALI KUTU (kesitle aynı ölçü) ----
def kutumuz(g): return [kutu('kk', (X0 - 2.6, -5.5, -10.6), (X1 + 2.6, 5.5, 5.8), KPL, g, .9), kutu('kk2', (X0 - 1.4, -5.8, -9.4), (X1 + 1.4, -5.3, 4.6), KPL, g, .4), silx('kmil', -8.4, -5, 1.5, 0, KROM, g, x=0, eks='Y'), *[silx('kv', -11.6, -10.4, 1.3, 0, m, g, x=x, y=0, eks='Z') for x, m in ((PORT[0], KIRM), (PORT[1], YSL))]]
DIS = ebeveyn('DIS', *kutumuz('d')); DIS.location = (-4, 0, Z)
YG = [elips(YAGK, 'sizi', (1, 1, 1), (0, 0, -99), 24) for _ in range(6)]; GOL = torna('gol', [(0, 0), (6, 0), (5.4, .3), (0, .3)], YAGK, 'sizi', r=.05)
# ---- KORİDOR ----
W2, HK = 12.5, 47.; kutu('zem', (-90, -120, -1), (90, 60, 0), PRK, 'kor', 0); kutu('dv1', (-90, 0, 0), (-W2 - 1.6, 4, HK + 2), DUVR, 'kor', 0); kutu('dv2', (W2 + 1.6, 0, 0), (90, 4, HK + 2), DUVR, 'kor', 0); kutu('brd', (-90, -.5, HK + 1.4), (90, .3, HK + 2.8), KASA, 'kor', .2); kutu('dv3', (-90, 0, HK + 2), (90, 4, 100), DUVR, 'kor', 0)
kutu('ks1', (-W2 - 2.4, -.7, 0), (-W2, 4.4, HK + 2.4), KASA, 'kor', .3); kutu('ks2', (W2, -.7, 0), (W2 + 2.4, 4.4, HK + 2.4), KASA, 'kor', .3); kutu('ks3', (-W2 - 2.9, -1.0, HK), (W2 + 2.9, 4.5, HK + 5.4), KASA, 'kor', .3)
kutu('spr1', (-90, -.6, 0), (-W2 - 2.5, .2, 3.4), KASA, 'kor', .2); kutu('spr2', (W2 + 2.5, -.6, 0), (90, .2, 3.4), KASA, 'kor', .2)
kutu('oda', (-60, 56, 0), (60, 58, 90), DUVI, 'kor', 0); kutu('pen', (-9, 55, 24), (13, 56.2, 48), mat('gok', (.30, .62, .95), 0, .4, 0, .8)[0], 'kor', 0); [kutu('pnc', a, b, KASA, 'kor', .2) for a, b in (((-10, 54.4, 23), (14, 56, 24.4)), ((-10, 54.4, 47.6), (14, 56, 49)), ((-10, 54.7, 24.3), (-8.6, 56, 47.7)), ((12.6, 54.7, 24.3), (14, 56, 47.7)), ((1.4, 54.7, 24.3), (2.6, 56, 47.7)))]
kutu('sak', (38, -11, 0), (48, -2, 11), BEYAZP, 'kor', 1.); YP = [elips(YSL, 'kor', (2.3, 1.0, 10), (43 + 4.4 * math.cos(k * 1.3), -6.5 + 3 * math.sin(k * 1.9), 20 + 2 * (k % 3)), 20) for k in range(7)]
for k, o in enumerate(YP): o.rotation_euler = (.35 * math.sin(k * 2.1), .5 * math.cos(k * 1.3), 0)
kutu('tbl', (-38, -.9, 28), (-22, 0, 48), KASA, 'kor', .3); kutu('tbl2', (-36.6, -1.2, 29.4), (-23.4, -.8, 46.6), mat('resim', (.85, .30, .12), 0, .6)[0], 'kor', .1); elips(SARI, 'kor', (3.4, .3, 3.4), (-30, -1.2, 40), 32)
def kapi_(g, al=1.):
    """yerel: menteşe x=0, kapı +x yönünde, ön yüz y=-1,2"""
    q = [kutu('kp', (.15, -1.2, .5), (2 * W2 - .2, 1.2, HK - .3), KPI, g, .3)] + [kutu('kpn', (3, -1.5, a), (2 * W2 - 3, -1.1, b), KPI, g, .3) for a, b in ((5, 18), (24, 39))]
    q += [silx('kg', -3.6, -1.2, .6, 21, KROM, g, x=2 * W2 - 2.6, eks='Y'), boru('kgk', [(2 * W2 - 2.6, -3.4, 21), (2 * W2 - 7.4, -3.4, 21)], .55, KROM, g), silx('kgr', -1.5, -1.2, 1.5, 21, KROM, g, x=2 * W2 - 2.6, eks='Y')]; return q
KB = 0.36; kb = kutumuz('kor'); KBE = ebeveyn('KBE', *kb); KBE.scale = (.30, .42, .26); KBE.rotation_euler = (0, 0, 0); KBE.location = (9.5, -3.4, HK - 3.6)
KAPI = ebeveyn('KAPI', *kapi_('kor'), KBE); KAPI.location = (-W2, -1.0, 0); KMIL = silx('mily', HK - 2.4, HK + .5, .55, 0, KROM, 'kor', x=9.5, y=-3.4, eks='Z'); KMIL.parent = KAPI
K1 = kutu('kol1', (-.6, -.55, -.25), (10.6, .55, .25), KROM, 'kor', .15); K2 = kutu('kol2', (-.6, -.5, -.25), (10.6, .5, .25), CELIK, 'kor', .15); KM_ = silx('kmaf', HK - .1, HK + 1.6, .7, 0, KOYU, 'kor', x=0, eks='Z'); BRK = kutu('brk', (2, -2.6, HK + .3), (5.4, -.5, HK + 1.6), KOYU, 'kor', .2); LK = 10.
ADM, KFM = adam3('adam', GOM); ADM.scale = (3.1,) * 3; KL = [kol3('adam', GOM, 1.6, 2.1) for _ in range(2)]
TK = ekst('tkz', [(0, 0), (8, 0), (0, 3.2)], -1.8, 1.8, TKZ, 'takoz', .15)
# ---- YANGIN: iki oda ----
kutu('yz', (-60, -80, -1), (60, 40, 0), PRK, 'yan', 0); kutu('yor', (-1, -14, 0), (1, 20, 46), KASA, 'yan', .2)
ODA = []
for sx in (-1, 1):
    c = sx * 15.5; kutu('yark', (c - 14.5, 18, 0), (c + 14.5, 20, 46), mat(f'yd{sx}', (.16, .30, .42) if sx < 0 else (.40, .22, .16), 0, .8)[0], 'yan', 0); kutu('yyan', (c + sx * 14.5 - .6, -14, 0), (c + sx * 14.5 + .6, 20, 46), KASA, 'yan', .2); kutu('ytav', (c - 14.5, -14, 45), (c + 14.5, 20, 46.5), KASA, 'yan', .2)
    kutu('yyt', (c - 11, 6, 2), (c + 11, 17, 6), KPI if sx < 0 else KOYU, 'yan', .8); kutu('yys', (c - 10, 13, 6), (c - 2, 16.6, 8), BEYAZP, 'yan', .9); kutu('yba', (c - 12, 16.6, 0), (c + 12, 17.8, 12), TKZ, 'yan', .4)
YK = kutu('ykp', (-23, 17.2, 13), (-23, 17.4, 13), KASA, 'yan', 0); YKP = [kutu('yk1', (-22.5, 16.8, 14), (-8.5, 18.2, 41), KPI, 'yan', .3), silx('yk2', 15.8, 17, .9, 27, KROM, 'yan', x=-10.6, eks='Y')]; kutu('yk3', (8.5, 17.4, 14), (22.5, 18.3, 41), mat('yb', (.02, .015, .01), 0, .8)[0], 'yan', 0)
AL = []
for n in range(11):
    x = 5 + 21 * (n + .5) / 11 + rg.random() - .5; y = 3 + 12 * rg.random(); b = 1.4 + 1.3 * rg.random(); e = ebeveyn('AL', torna('al', [(0, 0), (1.5, 1.8), (1.3, 5), (.5, 8.6), (0, 11)], ALEV, 'ates', r=.5, n=20), torna('al2', [(0, .2), (.95, 1.6), (.7, 4), (0, 6.6)], ALEV2, 'ates', r=.3, n=16)); e.location = (x, y, 0 if n % 2 else 6); AL.append((e, b, rg.random() * 6))
DM = [elips(DUM, 'ates', (4.5, 4, 2.6), (4.5 + 22 * rg.random(), 2 + 12 * rg.random(), 41 - 4 * rg.random()), 20) for _ in range(9)]
isik3('kor', (30, -74, 70), (0, 0, 26), 40, 26000); isik3('kor', (-44, -60, 60), (0, 0, 26), 40, 15000); isik3('kor', (0, 30, 80), (0, 40, 10), 30, 26000, (1, .92, .78)); isik3('yan', (-20, -70, 60), (-12, 0, 22), 40, 22000); isik3('yan', (20, -40, 44), (15, 6, 18), 30, 7000); isik3('ates', (15.5, -6, 20), (15.5, 14, 14), 12, 3500, (1, .45, .10)); isik3('k', (4, -60, 34), (0, 0, 24), 26, 9000)
ortam(); yuzey_uygula(haric=('zemin', 'duvar', 'ten', 'sac', 'beyaz', 'cizgi', 'parke', 'duvarb', 'duvari', 'resim', 'yb', 'yd-1', 'yd1'))
KAM[:] = [(0, 0, .5, (-22, -122, 44), (7, -6, 27), (-20, -96, 41), (2, -4, 31), 46, 45, 12), (0, .5, 1, (-20, -96, 41), (2, -4, 31), (-10, -68, 41), (-2, -3, 37), 45, 43, 12), (1, 0, .4, (10, -48, 44), (-2, -4, 43), (4, -42, 45), (-2, -4, 44), 45, 44, 10), (1, .4, 1, (-34, -92, 44), (-1, -8, 29), (-42, -96, 46), (-2, -9, 28), 46, 46, 12),
 (2, 0, 1, (-22, -114, 42), (0, 0, 27), (-6, -108, 34), (0, 0, 27), 46, 46, 11), (3, 0, 1, (-8, -112, 36), (0, 0, 28), (4, -108, 32), (0, 0, 28), 46, 46, 11), (4, 0, 1, (6, -110, 34), (0, 0, 32), (0, -106, 34), (0, 0, 32), 46, 46, 11), (5, 0, 1, (8, -50, 32), (2, 0, 26), (10, -44, 30), (5, 0, 25.4), 46, 46, 10),
 (6, 0, .4, (12, -46, 30), (6, 0, 25.4), (6, -60, 28), (0, 0, 24), 46, 46, 10), (6, .4, 1, (6, -60, 28), (0, 0, 24), (-4, -104, 28), (0, 0, 25), 46, 46, 10), (7, 0, 1, (-14, -46, 20), (-12, 0, 20), (-10, -42, 21), (-12, 0, 20.5), 46, 46, 10), (8, 0, 1, (-20, -54, 18), (-12, 0, 20), (-14, -48, 18), (-13, 0, 19), 46, 46, 10),
 (9, 0, 1, (-24, -122, 44), (7, -8, 28), (-20, -114, 42), (7, -8, 29), 46, 46, 12), (10, 0, 1, (0, -138, 30), (0, 0, 26), (0, -128, 29), (0, 0, 26), 46, 46, 12), (11, 0, .58, (62, -78, 32), (2, -8, 22), (50, -58, 22), (3, -14, 11), 46, 45, 11), (11, .58, 1, (-16, -112, 34), (0, 0, 24), (-8, -106, 30), (0, 0, 24), 46, 46, 11), (12, 0, 1, (-16, -112, 38), (0, 0, 28), (8, -106, 32), (0, 0, 28), 46, 46, 11)]
grup('ortam', True)
KY = Yol([(PORT[1], -4.2), (PORT[1], DEL), (PORT[2], DEL), (PORT[2], -4.2)]); KY2 = Yol([(PORT[0], -4.2), (PORT[0], DEL), (PORT[2], DEL), (PORT[2], -4.2)])
def kur(f):
    d = S[f]; i, u, s = d['i'], d['u'], d['s']; se = d['set']; k = se == 1 and not d['kap']; t = f / FPS; xp = d['xp'] * STR
    for g, v in dict(k=k, tan1=k and d['ak'] > 0, tan2=k and d['ak'] < 0, torn=k and d['torn'] > 0, ayak=se == 1, d=se == 1 and d['kap'] > 0, sizi=se == 1 and d['sizi'] > .02, kor=se == 0, adam=se == 0 and d['adam'] > 0, takoz=d['takoz'] > 0, yan=se == 2, ates=se == 2 and d['ates'] > .02, ortam=se == 1).items(): grup(g, bool(v))
    if k:
        PIS.location.x = xp; DSL.rotation_euler = (0, xp / RP, 0); BL.location = (5.45 + 1.0 * d['chk'] * (1 + .1 * math.sin(t * 21)), -.05, 0)
        a, b = X0 + .02, -12 + xp - .02; OL.location.x = a; OL.scale.x = max(.05, b - a); a, b = 6.5 + xp + .02, X1 - .02; OR_.location.x = a; OR_.scale.x = b - a
        z0, z1 = 6.5 + xp + .5, X1 - .5; H_ = z1 - z0
        for n, sp in enumerate(yc.splines):
            for j, p in enumerate(sp.points): a = PI * j / (NS - 1); p.co = (z0 + H_ * (n + .5 * j / (NS - 1)) / (NY_ - .5), 3.5 * math.sin(a), 3.5 * math.cos(a), 1)
        for e, p, v in zip(VD, PORT, (d['v2'], d['v1'])): e.location.z = DEL + .55 - 2.0 * v; e.rotation_euler = (0, 0, v * 14)
        if d['torn']: n = 1 if d['torn'] < 2.5 else 0; e = VD[n]; TOR.location = (e.location.x, -.35, e.location.z - 4.6); TOR.rotation_euler = (0, 0, e.rotation_euler.z)
        for n, o in enumerate(TN1):   # açılış: sağdan kapaktan sola
            q = (n / 26 + FA[f]) % 1; r1, r2, _ = TF[n]; zz = (r1 - .5) * 5.4; ag = 1 if n % 2 else -1
            if q < .35: w = q / .35; o.location = (lerp(X1 - 2, 8.2 + xp, w), -.4, lerp(zz, ag * 1.3, w ** 2))
            elif q < .55: w = (q - .35) / .2; o.location = (lerp(8.2, 3.0, w) + xp, -.4 - .9 * math.sin(PI * w), lerp(ag * 1.3, ag * .5, w))
            else: w = (q - .55) / .45; o.location = (lerp(3.0 + xp, X0 + 1, w), -.4 - (2.4 if .1 < w < .55 else .0), lerp(ag * .5, zz * .8, w) - (3.0 * math.sin(PI * min(1, w * 1.4)) if w < .72 else 0))
        ka = -12 + xp > PORT[1] + .4
        for n, o in enumerate(TN2):
            q = (n / 34 + FK[f]) % 1; r1, r2, _ = TF[n + 20]; Y_ = KY2 if (n % 4 == 0 or not ka) else KY; px = PORT[0] if Y_ is KY2 else PORT[1]
            if q < .18: w = q / .18; o.location = (lerp(lerp(X0 + 1, max(X0 + 1.2, -12.6 + xp), r1), px, w), -.4, lerp((r2 - .5) * 6, -4.2, w))
            elif q < .82: x, z = Y_((q - .18) / .64 * .999); o.location = (x, -.45, z)
            else: w = (q - .82) / .18; o.location = (lerp(PORT[2], PORT[2] + 7 * r1, w), -.4, lerp(-4.2, (r2 - .5) * 6, w))
    if se == 0:
        a = math.radians(d['aci']); KAPI.rotation_euler = (0, 0, -a); bpy.context.view_layer.update(); m = KAPI.matrix_world @ Vector((9.5, -3.4, 0)); b = Vector((3.7, -1.6, 0)); v = b - m; v.z = 0; L_ = min(2 * LK - .01, v.length); h = math.sqrt(LK * LK - L_ * L_ / 4); n_ = Vector((v.y, -v.x, 0)).normalized(); e = m + v * .5 + n_ * h * (1 if n_.y < 0 or n_.x > 0 else -1)
        for o, p, q, z in ((K1, m, e, HK + .1), (K2, e, b, HK + .75)): r = q - p; o.location = (p.x, p.y, z); o.rotation_euler = (0, 0, math.atan2(r.y, r.x))
        KM_.location = (e.x, e.y, 0); kg = KAPI.matrix_world @ Vector((2 * W2 - 6, -3.8, 21)); w_ = 1
        if d['adam']:
            if d['adam'] == 1.: ADM.location = (-34 + 6 * 0, -26, 0); ADM.location = (27, -17, 0); ADM.rotation_euler = (0, 0, -.75); KFM.rotation_euler = (-.05, 0, -.5 + .1 * math.sin(s * 2)); h1 = Vector((17, -22, 17)); h2 = Vector((34, -27, 17))
            elif d['adam'] == 2.: ADM.location = (kg.x - 12, kg.y - 7, 0); ADM.rotation_euler = (0, 0, 1.15); KFM.rotation_euler = (0, 0, -.1); h2 = kg; h1 = ADM.location + Vector((9, -9, 15))
            else: ADM.location = (25, -20, 0); ADM.rotation_euler = (0, 0, -.6); KFM.rotation_euler = (0, 0, -.35); h1 = Vector((17, -29, 25 + .6 * math.sin(s * 6.28))); h2 = Vector((32, -30, 17))
            w = ADM.location; r = ADM.rotation_euler.z; c_, s_ = math.cos(r), math.sin(r); kol_ayar(KL[0], w + Vector((-7 * c_, -7 * s_, 18)), h1, (0, 0, -2)); kol_ayar(KL[1], w + Vector((7 * c_, 7 * s_, 18)), h2, (0, 0, -2))
        if d['takoz']: p = KAPI.matrix_world @ Vector((2 * W2 - 3.4, 6.6, 0)); TK.location = p; TK.rotation_euler = (0, 0, -a - PI / 2)
    if se == 1 and d['sizi'] > .02:
        for n, o in enumerate(YG): q = (t * .55 + n / 6) % 1; x = -4 + (-13 + 3.1 * (n % 3)); r = .75 * min(1, q * 4); o.location = (x, -4.6, max(.4, Z - 11.4 - max(0, q - .25) ** 2 * 46)); o.scale = (r * .8, r * .8, r * 1.15)
        g_ = d['sizi']; GOL.location = (-14, -4.6, .02); GOL.scale = (1.5 * g_, 1.0 * g_, 1)
    if se == 2:
        q = d['ates']
        for e, b, h in AL: fl = 1 + .16 * math.sin(t * 13 + h) + .1 * math.sin(t * 29 + h * 3); e.scale = (b * q, b * q, b * q * fl * .95); e.rotation_euler = (.0, .10 * math.sin(t * 7 + h), h)
        for n, o in enumerate(DM): o.scale = tuple(x * max(.01, sm(.2, 1, q)) * (1 + .08 * math.sin(t * 2 + n)) for x in (5.5, 4.4, 3.0))
    O.kamera(d, .97, d['sars']); bpy.context.view_layer.update(); W = lambda x, y, z: (-4 + x, y, Z + z); kw = KAPI.matrix_world
    ANK.clear(); ANK.update(disli=W(0, -1, 0), piston=W(-10.4 + xp, 0, 1), pison2=W(4.5 + xp, 0, 3), yay=W(16 + xp * .5, 0, 3.6), yag=W(X1 - 2.4, 0, -1), yagl=W(X0 + 1.4, 0, 1.6), kapak=W(BL.location.x + xp, -1, 0), kanal=W(4, 0, DEL), v1=W(PORT[1], -1.6, DEL - 4), v2=W(PORT[0], -1.6, DEL - 4), ig1=W(PORT[1], 0, DEL + 1.2), kutu=tuple(kw @ Vector((9.5, -6, HK - 4))) if se == 0 else W(0, -6, 0), kolu=(e.x, e.y, HK + .5) if se == 0 else (0, 0, 0), kapi=tuple(kw @ Vector((18, -1.5, 30))), takoz=tuple(TK.matrix_world @ Vector((3, 0, 1.4))), sol=(-15.5, 10, 28), sag=(15.5, 10, 28), siz=(-14, -4.6, 5))
    return d
def stilli(d):
    i, s, dd = d['i'], d['s'], D[d['i']]
    return (i == 3 and s > 1.5) or (i == 4 and 1.5 < s < dd - .8) or (i == 5 and s > 1.4) or (i == 7 and s > 1.4) or (i == 9 and s > 1.1) or (i == 10 and s > .5 * dd + .6) or (i == 12 and s < 1.9)
if __name__ == '__main__': calistir(kur, stilli, ('aci', 'xp', 'chk', 'v1', 'v2', 'ak', 'ates'))
