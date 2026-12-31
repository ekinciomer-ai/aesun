"""Makinenin İçinde 20 · Para çekme makinesi. Kaynak: US6073837 (kalınlık algılayıcı: iki silindir, çift para ayrı kutuya, alınmayan deste geri çekilir), IEEE Technology Navigator 'Automated teller machine' (lastik silindir ya da vakumla tek para ayırma, ayıklama kutusu), Guinness World Records ve Barclays arşivi (27.06.1967 Enfield/Londra, kâğıt çek, 10 sterlin). Kalınlıklar görünsün diye büyütülmüştür; ölçüler temsilî; paralar hayalîdir. Kesit x-z düzleminde, kamera -y; müşteri tarafı x<0."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ortak3b import *
import ortak3b as O
from gunluk3b import *
from yuzey import *
_AL = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'alt.json')))
def Q(i, b, n=0, v=.5):
    """i. bölümde b ile başlayan kelimenin bölüm içi oranı (0-1)"""
    z = [w['a'] for g in _AL for w in g['w'] if T0[i] - .02 <= w['a'] < T0[i + 1] and w['t'].lower().replace('i̇', 'i').startswith(b)]
    if len(z) <= n: print('NOT: kelime yok', i, b); return v
    return (z[n] - T0[i]) / D[i]
q0 = Q(0, 'yapış', 0, .45) - .10; q1 = Q(1, 'aslında'); q5a = Q(5, 'en', 0, .3); q5b = Q(5, 'geri', 0, .6); q6a = Q(6, 'tek'); q6b = Q(6, 'çift', 0, .7); q7a = Q(7, 'yapışık', 0, .4); q7b = Q(7, 'yenisini', 0, .75); q8a = Q(8, 'sayı', 0, .45); q8b = Q(8, 'kapak', 0, .8); q10a = Q(10, 'birçok', 0, .4); q10b = Q(10, 'içeri', 0, .8); q11 = Q(11, 'tuşların', 0, .3); q11b = Q(11, 'kart', 0, .55)
def ham(t):
    """set 0 sokak · 1 kesit · 2 büyük silindirler · 3 kapalı kasa · 5 1967 | par: [(kutu, tau, adet, ayıkla)] tau: çekme anından beri sn · dst: tepsideki para · cik: deste çıkışı · kpk · mk: makas"""
    i, u, s = seg(t); d = dict(i=i, u=u, s=s, set=1, par=[], dst=0, cik=0., kpk=0., mk=0., don=0., big=[], kalk=0., alarm=0., ayk=0, kol=0., sars=0.); T = D[i]
    if i == 0:
        if u < q0: d.update(set=0, cik=sm(.04, .26, u), kpk=sm(0, .08, u))
        else: d.update(par=[(1, .9 + (u - q0) * T * .28, 2, 0)], alarm=.5)
    elif i == 1:
        if u < q1: d.update(set=0, cik=1., kpk=1.)
        else: d.update(set=2, big=[(lerp(-44, 40, (u - q1) / (1 - q1)), 1)])
    elif i == 2: d.update(set=3 if u < .42 else 1, don=.35 - .5 * u)
    elif i == 3: d.update(dst=3)
    elif i == 4: d.update(par=[(k, s - .25 * T - n * .18 * T, 1, 0) for n, k in enumerate((0, 1, 2, 1))], dst=0)
    elif i == 5: d.update(par=[(1, .5 * sm(q5a - .12, q5a + .06, u) + .4 * sm(q5b - .04, q5b + .16, u) + max(0, u - q5b - .18) * T * .26, 1, 0)])
    elif i == 6: a = q6a - .06; b = q6b - .06; d.update(set=2, big=[(lerp(-44, 44, (u - a) / (b - a - .02)), 1), (lerp(-44, 32, (u - b) / (1 - b)), 2)])
    elif i == 7:
        d.update(par=[(2, .9 + s * .62, 2, 1), (1, (u - q7b + .14) * T, 1, 0)], mk=sm(.01, .09, u) * (1 - sm(q7b - .02, q7b + .06, u)), alarm=1. if .2 < u < q7b else 0.)
    elif i == 8: d.update(par=[(1, s + 1.4 - .42 * n, 1, 0) for n in range(5)], cik=sm(q8a + .08, .97, u) if u > q8a else 0., kpk=sm(q8a, q8a + .12, u))
    elif i == 9: d.update(set=5, kol=sm(.1, .4, u))
    elif i == 10: d.update(set=0, cik=1 - sm(q10b - .08, min(.97, q10b + .12), u), kpk=1 - sm(.93, 1, u))
    elif i == 11: d.update(set=0, kol=sm(q11 - .08, q11 + .08, u), sars=0.)
    elif i == 12: q = (s / max(2., T)) % 1; d.update(par=[(1, s * 1. + 2.6 - .55 * n, 1, 0) for n in range(9)], dst=0)
    return d
S = [ham(f / FPS) for f in range(NF)]
def saydam(ad, c, al, em=0., ro=.08):
    m, b = mat(ad, c, 0, ro, .5, em); b.inputs['Alpha'].default_value = al; return m
def bs(m): return next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs
KAS = mat('kasa', (.07, .20, .34), .2, .34, .6)[0]; KASK = mat('kasak', (.90, .36, .05), .1, .4, .3)[0]; ICK = mat('icd', (.20, .235, .28), .3, .55)[0]; KUTM = [mat(f'kutm{k}', c, .1, .4, .4)[0] for k, c in enumerate(((.02, .30, .28), (.33, .10, .42), (.55, .27, .02)))]
RNK = ((.10, .62, .55), (.62, .30, .78), (.95, .60, .12)); PAR = [[mat(f'par{k}a', tuple(.55 + .45 * x for x in c), 0, .6)[0], mat(f'par{k}b', c, 0, .6)[0], mat(f'par{k}c', tuple(.35 * x for x in c), 0, .6)[0]] for k, c in enumerate(RNK)]
VANT = mat('vant', (.75, .04, .03), 0, .45, .3)[0]; LSTK = mat('lstk', (.03, .032, .036), 0, .6)[0]; KAYS = mat('kays', (.05, .055, .065), 0, .55)[0]; AYKM = mat('aykm', (.62, .03, .02), .1, .38, .5)[0]; TEPM = mat('tepm', (.60, .66, .72), 1, .28)[0]; MAKM = mat('makm', (1, .72, .05), .2, .35, .5, .1)[0]; EKRM = mat('ekrm', (.03, .22, .55), 0, .25, .4, .9, (.08, .40, .95))[0]; EKYM = mat('ekym', (1, 1, 1), 0, .4, 0, 1.4)[0]; TUSM = mat('tusm', (.62, .65, .68), .8, .32)[0]; TUSY = mat('tusy', (.03, .50, .12), 0, .4, .3)[0]; TUSK = mat('tusk', (.75, .03, .02), 0, .4, .3)[0]; CEPH = mat('ceph', (.10, .13, .18), .2, .36, .5)[0]; ISKM = mat('iskm', (.1, .9, .3), 0, .4, 0, 1.6)[0]; KRTM = mat('krtm', (.90, .70, .10), .1, .3, .7)[0]
DUVM = mat('duvm', (.60, .52, .42), 0, .8, bump=.12, bs=3)[0]; KALM = mat('kalm', (.36, .36, .37), 0, .8, bump=.2, bs=1)[0]; TABM = mat('tabm', (.04, .28, .42), 0, .4, .4)[0]; GOM = mat('gomlek', (.12, .48, .30), 0, .7, bump=.2, bs=4)[0]; TUG_ = mat('tugla', (.42, .15, .09), 0, .85, bump=.3, bs=2)[0]; HARC = mat('harc', (.45, .42, .38), 0, .9)[0]; PALT = mat('palt', (.10, .10, .13), 0, .75)[0]; CEKM = mat('cekm', (.93, .90, .80), 0, .6)[0]; BAK = cam_malz('bak', (.7, .85, 1), .22)
def _duz(o):
    import bmesh; bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
# ---- PARA: yol boyunca bükülen kâğıt ----
class Para:
    """n bölmeli kâğıt; koy(noktalar) ile x-z eğrisine oturur. y0-y1: genişlik (uzun kenar), th: kalınlık"""
    def __init__(s, g, k, y0, y1, th, n=12):
        ys = [y0 + (y1 - y0) * q for q in (0, .06, .32, .68, .94, 1)]; s.ys = ys; s.n = n; s.th = th; m = len(ys); V = [(0, y, 0) for _ in range(2 * (n + 1)) for y in ys]; F = []; ix = []
        for a in range(n):
            for sd in (0, 1):
                o = sd * (n + 1) * m
                for b in range(m - 1): F.append((o + a * m + b, o + (a + 1) * m + b, o + (a + 1) * m + b + 1, o + a * m + b + 1)); ken = a in (0, n - 1) or b in (0, m - 2); ix.append(0 if ken else (2 if b == 2 and n * .2 < a < n * .75 else 1))
        o2 = (n + 1) * m
        for a in range(n):
            for b in (0, m - 1): F.append((a * m + b, (a + 1) * m + b, o2 + (a + 1) * m + b, o2 + a * m + b)); ix.append(0)
        for a in (0, n):
            for b in range(m - 1): F.append((a * m + b, a * m + b + 1, o2 + a * m + b + 1, o2 + a * m + b)); ix.append(0)
        s.o = nesne('para', V, F, PAR[k], ix, False); ekle(s.o, g); s.o.data.shade_flat(); s.k = k
    def renk(s, k):
        if k != s.k:
            s.k = k
            for j in range(3): s.o.data.materials[j] = PAR[k][j]
    def koy(s, P_, of=0.):
        P_ = np.asarray(P_, float); T_ = np.gradient(P_, axis=0); T_ /= np.linalg.norm(T_, axis=1)[:, None] + 1e-9; N_ = np.stack([-T_[:, 1], T_[:, 0]], 1); W = []
        for sg in (-.5, .5):
            for p, n in zip(P_, N_): q = p + n * (of + sg * s.th); W += [(q[0], y, q[1]) for y in s.ys]
        s.o.data.vertices.foreach_set('co', np.array(W, np.float32).ravel()); s.o.data.update()
class Hat:
    def __init__(s, P_): s.p = np.array(P_, float); s.u = np.r_[0, np.cumsum(np.hypot(*np.diff(s.p, axis=0).T))]; s.L = s.u[-1]
    def __call__(s, v): v = np.clip(v, 0, s.L); return np.stack([np.interp(v, s.u, s.p[:, 0]), np.interp(v, s.u, s.p[:, 1])], -1)
XP = -2.; BZ = (3., 14., 25.); LN = 7.; PY0, PY1 = 1.6, 12.6; ZS = 39.; TX, TZ = -12., 50.3
ANA = Hat([(XP, 0), (XP, 44)] + bez((XP, 44), (XP, 50.3), (-4.6, 50.6), (-8, 50.6), 20)[1:] + [(TX - 3.5, 50.4)]); RED = Hat([(XP, 0), (XP, 41)] + bez((XP, 41), (XP, 46.6), (1, 47.4), (4, 46.4), 20)[1:] + bez((4, 46.4), (7, 45.4), (9, 43), (11.4, 42.2), 12)[1:])
def para_yol(k, tau, red=0, dv=0.):
    """tau 0-.5 emici uzanır, .5-.9 çeker, sonra yukarı akar. Döner: noktalar, emici x"""
    zc = BZ[k] + 1.2 + LN / 2; e = lerp(-3.4, -.12, sm(0, .5, tau)); c = sm(.5, .9, tau); x = lerp(-.12, XP, c)
    if tau > .5: e = lerp(-.12, XP - .12, c) if tau < .95 else lerp(XP - .12, -3.4, sm(.95, 1.15, tau))
    if tau < .92: z = np.linspace(zc - LN / 2, zc + LN / 2, 13); bk = np.sin(np.linspace(0, PI, 13)) * -.5 * math.sin(PI * c); return np.stack([np.full(13, x) + bk, z], 1), e
    H = RED if red else ANA; v = zc + 24 * max(0, tau - .92) ** 1.15 - dv; v = min(v, H.L - LN / 2 - dv * 1.2); return H(np.linspace(v - LN / 2, v + LN / 2, 13)), e
# ---- KESİT ----
for ad, a, b, m in (('taban', (-20, 0, 0), (15, 15, 1.4), KAS), ('arka', (-20, 14, 0), (15, 15.2, 62), ICK), ('sag', (13.8, 0, 0), (15.2, 15, 62), KAS), ('tavan', (-20, 0, 60.6), (15.2, 15, 62), KAS), ('on1', (-20.6, 0, 0), (-19.2, 15, 48.6), KAS), ('on2', (-20.6, 0, 53), (-19.2, 15, 62), KAS)): kutu(ad, a, b, m, 'ks', .12)
for a, b in (((-20.6, -.08, 0), (15.2, .02, 1.4)), ((13.8, -.08, 1.4), (15.2, .02, 60.6)), ((-20.6, -.08, 60.6), (15.2, .02, 62)), ((-20.6, -.08, 1.4), (-19.2, .02, 48.6)), ((-20.6, -.08, 53), (-19.2, .02, 60.6))): kutu('kes', a, b, KASK, 'ks', 0)
ETKT = ('50', '100', '200')
for k, z in enumerate(BZ):
    m = KUTM[k]
    for a, b in (((-.4, .4, z), (13, 13.8, z + .9)), ((-.4, 13.2, z), (13, 13.8, z + 9.6)), ((12.4, .4, z), (13, 13.8, z + 9.6)), ((-.4, .4, z + 8.9), (13, 13.8, z + 9.7))): kutu('kt', a, b, m, 'ks', .1)
    V = []; F = []; ix = []; X_ = np.linspace(.0, 9.6, 41)[:-1]
    for j, x in enumerate(X_):
        n = len(V); w = .19; dz = .12 * math.sin(j * 7.3); V += [(x + a * w, y, z + 1.2 + c + dz) for a in (0, 1) for y in (PY0, PY1) for c in (0, LN)]; F += [tuple(n + q for q in f) for f in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3))]; ix += [0 if j % 3 else 1] * 6
    o = nesne('dst', V, F, PAR[k], ix, False); ekle(_duz(o), 'ks'); q_ = Para('ks', k, PY0, PY1, .1, 12); q_.koy(np.stack([np.full(13, -.02), np.linspace(z + 1.2, z + 1.2 + LN, 13)], 1))
    kutu('itk', (9.9, 1.2, z + 1.0), (10.5, 13, z + 8.6), TEPM, 'ks', .1); boru('ity', [(10.6 + 1.7 * n / 60, 7 + 1.6 * math.cos(n * .75), z + 4.8 + 1.6 * math.sin(n * .75)) for n in range(61)], .16, CELIK, 'ks')
    kutu('etp', (3.0, .5, z + 2.4), (10.0, 1.3, z + 7.4), m, 'yz', .3); yazi(ETKT[k], 3.7, (6.5, .42, z + 4.9), 'yz', EKYM, ex=.03)
EMC = []
for k, z in enumerate(BZ):
    zc = z + 4.7; e = [kutu('emg', (-2.6, 3.4, zc - 1.6), (-1.5, 10.8, zc + 1.6), KOYU, 'ks', .25)]
    for y in (4.6, 9.6): e += [boru('ekr', [(-2.6, y, zc), (-4.6, y, zc), (-5.4, y, zc - .9)], .28, CELIK, 'ks'), torna('vnt', [(0, 0), (.45, 0), (.5, .5), (1.25, 1.35), (1.15, 1.5), (0, .9)], VANT, 'ks', r=.03, n=32)]; e[-1].rotation_euler = (0, PI / 2, 0); e[-1].location = (-1.55, y, zc)
    EMC.append(ebeveyn('EMC', *e)); kutu('emb', (-7.4, 3.4, zc - 2.2), (-5.2, 10.8, zc + 1.), CEPH, 'ks', .25)
MKR = []
def makara(x, y0, y1, z, r, m, g): o = silx('mk', y0, y1, r, 0, m, g, x=0, eks='Y', n=32); o.location = (x, 0, z); return o
for z in (13.4, 24.4, 35.4):
    for sg in (-1, 1):
        for y in (1.7, 11.3): MKR.append((makara(XP + sg * .95, y, y + 1.1, z, .82, LSTK, 'ks'), sg))
        silx('mil', 1, 14, .24, z, CELIK, 'ks', x=XP + sg * .95, eks='Y', n=16)
SL = makara(XP - 1.75, 1.4, 12.8, ZS, 1.65, KROM, 'ks'); SG = makara(XP + 1.75, 1.4, 12.8, ZS, 1.65, KROM, 'ks'); [silx('sm', .4, 14, .45, ZS, KOYU, 'ks', x=XP + sg * 1.75, eks='Y', n=20) for sg in (-1,)]; SGM = kutu('sgk', (2.4 - 2, 5, ZS - .5), (4.6, 9, ZS + .5), PIRINC, 'ks', .15); ALR = kure('alr', .9, mat('alr', (.9, .05, .02), 0, .3, .3, .3)[0], 'ks', 20); ALR.location = (5.6, 2, ZS)
MAK = ekst('mak', [(-.35, 0), (.35, 0), (.12, 3.6), (-.12, 3.6)], 1.6, 12.4, MAKM, 'ks', .06); MAK.location = (XP + 1.2, 0, 41.4)
for a, b in (((1.6, .4, 39.9 + .8), (13.2, 13.8, 41.6)), ((12.6, .4, 41.6), (13.2, 13.8, 48.6)), ((1.6, .4, 41.6), (2.2, 13.8, 44.0)), ((1.6, 13.2, 41.6), (13.2, 13.8, 48.6))): kutu('ayk', a, b, AYKM, 'ks', .1)
kutu('tep', (TX - 4.4, 1., 48.6), (TX + 4.6, 13.2, 49.2), TEPM, 'ks', .1); kutu('tepa', (TX + 4.2, 1., 48.6), (TX + 4.7, 13.2, 50.0), TEPM, 'ks', .1); boru('klv', [(XP - .7, 7, 44), (XP - .7, 7, 48.6), (-4.4, 7, 49.6)], .2, CELIK, 'ks'); boru('klv', [(XP + .7, 7, 44.6), (XP + .5, 7, 49.6), (-3.8, 7, 51.9), (-7.4, 7, 52.2)], .2, CELIK, 'ks')
KPK = kutu('kpk', (-20.3, .3, 49), (-19.5, 14, 52.8), MAKM, 'ks', .12); kutu('dekr', (-22.4, 1.5, 54.4), (-20.6, 13.5, 61), CEPH, 'ks', .3); kutu('dekr2', (-22.8, 2.5, 55.2), (-22.3, 12.5, 60.2), EKRM, 'ks', .1); kutu('elk', (6, 6, 52), (12.6, 13.6, 59), CEPH, 'ks', .3); [kutu('elk2', (6.6 + 1.5 * n, 5.7, 53), (7.4 + 1.5 * n, 6.1, 58), ISKM if n == 1 else TUSM, 'ks', .05) for n in range(4)]
UCN = {k: [Para('uc', k, PY0, PY1, .2) for _ in range(6)] for k in range(3)}; TPS = [Para('tps', 1, PY0, PY1, .2) for n in range(12)]
# ---- KAPALI KASA ----
kg = [kutu('dg', (-20.6, 0, 0), (15.2, 30, 62), KAS, 'd', 1.2), kutu('dkp', (-16, -.7, 3), (12, .2, 34), CEPH, 'd', .6), kutu('dkp2', (-16, -.7, 37), (12, .2, 59), CEPH, 'd', .6), torna('kul', [(0, 0), (3, 0), (3, .8), (.9, .9), (.9, 2.6), (0, 2.6)], KROM, 'd', r=.1), boru('kulk', [(3.6 * math.cos(a), -2.4, 3.6 * math.sin(a)) for a in np.linspace(0, 2 * PI, 33)[:-1]], .4, KROM, 'd', True), *[boru('kulz', [(0, -2.4, 0), (3.6 * math.cos(a), -2.4, 3.6 * math.sin(a))], .34, KROM, 'd') for a in (.5, 2.6, 4.7)], kutu('dek', (-22.6, 5, 40), (-20.4, 25, 60), CEPH, 'd', .4), kutu('dek2', (-23, 7, 50), (-22.4, 23, 58.6), EKRM, 'd', .1), kutu('dsl', (-23, 8, 45.6), (-22.4, 22, 47.2), KOYU, 'd', .1)]
kg[3].rotation_euler = (PI / 2, 0, 0); kg[3].location = (-2, -.6, 19); [setattr(o, 'location', (-2, 0, 19)) for o in kg[4:8]]; yazi('PARA KASASI', 3.2, (-2, -.8, 48), 'd', EKYM, ex=.05); DIS = ebeveyn('DIS', *kg, G['d'][-1])
# ---- BÜYÜK SİLİNDİRLER ----
BR = 9.; BZ0 = 30.; TH = 1.7
def silindir(z):
    o = [silx('bs', 0, 22, BR, 0, KROM, 'b', x=0, eks='Y', n=96), silx('bsl', 2, 5, BR + .02, 0, LSTK, 'b', x=0, eks='Y', n=96), silx('bsl2', 17, 20, BR + .02, 0, LSTK, 'b', x=0, eks='Y', n=96), silx('bm', -2.2, 24, 1.7, 0, KOYU, 'b', x=0, eks='Y', n=32), *[silx('bd', -.25, 1, 1.5, 0, KOYU, 'b', x=5.6 * math.cos(a), eks='Y', n=24) for a in (0, 2.1, 4.2)]]
    for q, a in zip(o[4:], (0, 2.1, 4.2)): q.location = (0, 0, 5.6 * math.sin(a))
    e = ebeveyn('SLN', *o); e.location = (0, 0, z); return e
SA = silindir(BZ0 - BR); SU_ = silindir(BZ0 + BR); KLB = ebeveyn('KLB', ekst('klb', [(-2.4, -2.4), (2.4, -2.4), (26, -1.3), (26, 1.3), (2.4, 2.4), (-2.4, 2.4)], -2.6, -1.2, KASK, 'b', .2)); kutu('dir', (25, -3.4, 4), (29, 6, 52), CEPH, 'b', .5); silx('dirp', -4, 0, 1.6, BZ0 + BR, KROM, 'b', x=27, eks='Y')
for x in (-22, 21):
    for z in (BZ0 - 2.6, BZ0 + 3.4): silx('kr', 1, 21, 2.2, z, LSTK, 'b', x=x if x < 0 else x - 2, eks='Y', n=40)
kutu('bay', (-3, -2, 0), (3, 8, 13), CEPH, 'b', .4); BP = [Para('b', k, 1., 21., TH, 24) for k in (1, 1, 2)]
# ---- SOKAK ----
kutu('yer', (-120, -120, -1), (120, 60, 0), KALM, 'sk', 0); [kutu('kld', (x, -60, 0), (x + 19.6, 8, .5), DUVA_, 'sk', .1) for DUVA_ in (HARC,) for x in range(-100, 100, 20)]
for a, b in (((-90, 9, 0), (-13, 14, 90)), ((13, 9, 0), (90, 14, 90)), ((-13, 9, 0), (13, 14, 15)), ((-13, 9, 58), (13, 14, 90))): kutu('dv', a, b, DUVM, 'sk', 0)
kutu('sup', (-90, 8, 0), (90, 9.2, 5), CEPH, 'sk', .2); kutu('gf', (-13, 11, 15), (13, 13, 58), CEPH, 'sk', .2)
for a, b in (((-14, 7.4, 14), (-11.6, 11.4, 60)), ((11.6, 7.4, 14), (14, 11.4, 60)), ((-14, 7.4, 13), (14, 11.4, 15.4)), ((-14, 6.4, 51), (14, 11.4, 60))): kutu('cer', a, b, TABM, 'sk', .5)
yazi('PARA ÇEKME', 3.5, (0, 6.3, 55.6), 'sk', EKYM, ex=.05); kutu('ek', (-9.6, 9.6, 35.6), (5.4, 11.2, 48.6), KOYU, 'sk', .4); kutu('ek2', (-8.8, 9.3, 36.4), (4.6, 9.8, 47.8), EKRM, 'sk', .2); EKY = [yazi('500', 4.4, (-2.1, 9.2, 43.6), 'sk', EKYM, ex=.02), yazi('LİRA', 2.6, (-2.1, 9.2, 39.4), 'sk', EKYM, ex=.02)]
kutu('sl', (-9.2, 9.2, 29.6), (5, 11.2, 33.8), TEPM, 'sk', .4); kutu('sl2', (-8.2, 8.9, 30.7), (4, 9.6, 32.7), KOYU, 'sk', .1); SKPK = kutu('skp', (-8.1, 8.7, 30.7), (3.9, 9.1, 32.7), MAKM, 'sk', .1); kutu('sli', (-8.6, 8.9, 33.0), (4.4, 9.3, 33.4), ISKM, 'sk', 0)
ky = [kutu('kky', (6.6, 8.2, 38), (11., 11.2, 44), TUSY, 'sk', .6), kutu('kky2', (7.3, 7.9, 40.6), (10.3, 8.6, 41.3), KOYU, 'sk', .1)]; KYV = ebeveyn('KYV', *ky); yazi('KART', 1.4, (8.8, 9.1, 46.2), 'sk', EKYM, ex=.02)
KRT = ebeveyn('KRT', kutu('krt', (-1.4, -6, -.12), (1.4, 0, .12), KRTM, 'sk', .05)); KRT.location = (8.8, 8, 41); raf = kutu('rf', (-10, 1.6, 21.4), (9.6, 11.4, 23), TEPM, 'sk', .5)
TS = []
for a in range(4):
    for b in range(4): m = TUSM if b < 3 else (TUSK, KRTM, TUSY, TUSM)[a]; TS.append(kutu('ts', (-5.4 + 2.7 * b, 2.4 + 2.05 * (3 - a), 22.9), (-3.2 + 2.7 * b, 4.1 + 2.05 * (3 - a), 23.7), m, 'sk', .2))
for b in range(9): o = yazi(str(b + 1), 1.2, (-4.3 + 2.7 * (b % 3), 3.25 + 2.05 * (3 - b // 3), 23.75), 'sk', KOYU, ex=.02); o.rotation_euler = (0, 0, 0)
SDS = [Para('sds', 1, -7.6, 3.4, .22, 6) for n in range(5)]
for n, o in enumerate(SDS): o.koy(np.stack([np.linspace(-3.4, 3.4, 7), np.full(7, n * .26)], 1)); o.o.rotation_euler = (0, 0, 0)
SDE = ebeveyn('SDE', *[o.o for o in SDS]); SDE.rotation_euler = (0, 0, PI / 2)   # y ekseni -> x
kutu('kpc', (34, 7.6, .5), (60, 9.6, 62), TABM, 'sk', .5); kutu('kpg', (37, 7.2, 6), (57, 8.2, 58), CAMK, 'sk', .2); boru('kpk', [(39.4, 5.6, 26), (39.4, 5.6, 38)], .6, KROM, 'sk'); kutu('ten', (-88, -6, 66), (88, 9, 67.2), TABM, 'sk', .3)
kutu('sks', (-46, -1, .5), (-34, 8, 22), CEPH, 'sk', .8); [elips(mat('yes', (.05, .30, .07), 0, .7)[0], 'sk', (5 + n % 2, 4.4, 5.), (-40 + 3.4 * math.cos(n * 2.1), 3.4 + 1.6 * math.sin(n), 26 + 2.6 * n), 24) for n in range(4)]
ADM, KF = adam3('adam', GOM); ADM.scale = (3.3,) * 3; ADM.location = (-19, -10, .5); ADM.rotation_euler = (0, 0, 2.05); KL = [kol3('adam', GOM, 1.7, 2.1) for _ in range(2)]
# ---- 1967 ----
kutu('eyer', (-90, -90, -1), (90, 60, 0), KALM, 'esk', 0); kutu('ehr', (-70, 10, 0), (70, 12, 86), HARC, 'esk', 0)
for b in range(17):
    for a in range(-6, 7): x = a * 10.4 + (b % 2) * 5.2; (abs(x) < 9.5 and 21 < b * 5 < 50) or kutu('tg', (x - 4.9, 9, b * 5 + .2), (x + 4.9, 11, b * 5 + 4.7), TUG_, 'esk', .25)
kutu('eg', (-10.5, 7.6, 22), (10.5, 12, 53), TEPM, 'esk', .6); kutu('eg2', (-8.6, 7, 24), (8.6, 8.4, 51), CEPH, 'esk', .4); yazi('PARA', 4, (0, 6.8, 47.4), 'esk', EKYM, ex=.05); kutu('egs', (-6.6, 6.6, 39), (6.6, 7.4, 42), KOYU, 'esk', .1); CKC = ebeveyn('CKC', kutu('ck', (-6.4, -5, 0), (6.4, 1, 1.), TEPM, 'esk', .2), kutu('ck2', (-6.4, -5.4, -.6), (6.4, -4.8, 3.6), KROM, 'esk', .2)); CKC.location = (0, 7, 29.4); [silx('etus', 6, 7.4, 1.0, 36.4 - 0, KROM, 'esk', x=x, eks='Y', n=24) for x in (-5, -3, -1, 1, 3, 5)]
CEK = ebeveyn('CEK', kutu('cek', (-4.6, -2.4, 0), (4.6, 2.4, .16), CEKM, 'esk', 0), *[kutu('cks', (-3.6, y, .15), (x, y + .35, .2), KOYU, 'esk', 0) for y, x in ((1, 2), (0, 3.4), (-1.2, .4))])
AD5, KF5 = adam3('esk', PALT); AD5.scale = (3.3,) * 3; AD5.location = (-22, -9, 0); AD5.rotation_euler = (0, 0, 2.15); KL5 = [kol3('esk', PALT, 1.8, 2.1) for _ in range(2)]; sp = [torna('sp', [(0, 1.9), (3.9, 1.9), (4.1, 2.4), (2.6, 2.6), (2.4, 4.4), (1.2, 5.3), (0, 5.4)], KOYU, 'esk', r=.2)]; sp[0].parent = KF5
isik3('sk', (-30, -70, 74), (0, 6, 32), 36, 42000); isik3('sk', (44, -50, 56), (0, 6, 30), 30, 20000, (.86, .93, 1)); isik3('esk', (-24, -70, 76), (0, 6, 34), 34, 46000); isik3('ks', (-44, -60, 50), (0, 6, 30), 34, 22000); isik3('ks', (6, -64, 66), (0, 6, 34), 30, 9000); isik3('b', (-10, -60, 62), (0, 6, 32), 28, 12000)
ortam(); yuzey_uygula(haric=('zemin', 'duvar', 'ten', 'sac', 'beyaz', 'cizgi', 'harc', 'kalm', 'duvm', *[f'par{k}{c}' for k in range(3) for c in 'abc']))
KAM[:] = [(0, 0, q0, (16, -112, 48), (-7, 0, 31), (12, -78, 44), (-6, 4, 32), 46, 44, 11), (0, q0, 1, (-38, -72, 44), (-1, 5, 34), (-32, -62, 46), (-1, 5, 38), 44, 42, 11),
 (1, 0, q1, (12, -76, 43), (-6, 4, 32), (6, -44, 38), (-3, 7, 32), 44, 44, 11), (1, q1, 1, (-26, -80, 44), (1, 6, 31), (-18, -74, 40), (1, 6, 31), 44, 44, 11),
 (2, 0, .42, (-44, -112, 52), (-2, 8, 30), (-34, -106, 46), (-2, 8, 30), 46, 46, 12), (2, .42, 1, (-46, -92, 44), (-2, 6, 31), (-41, -88, 43), (-3, 6, 31), 46, 46, 12), (3, 0, 1, (-41, -88, 43), (-2, 6, 31), (-36, -90, 42), (-3, 6, 31), 46, 46, 12),
 (4, 0, 1, (-44, -66, 34), (3, 6, 21), (-36, -66, 30), (3, 6, 22), 44, 44, 12), (5, 0, 1, (-38, -46, 26), (0, 7, 19), (-30, -40, 25), (-.6, 7, 20), 38, 36, 12), (6, 0, 1, (-24, -78, 44), (1, 6, 31), (-12, -74, 41), (1, 6, 31), 44, 44, 11),
 (7, 0, .3, (-38, -62, 44), (0, 6, 38), (-32, -56, 46), (1, 6, 41), 42, 40, 12), (7, .3, 1, (-32, -56, 46), (1, 6, 41), (-34, -74, 50), (-2, 6, 40), 40, 44, 12), (8, 0, q8a, (-40, -62, 56), (-6, 6, 45), (-44, -58, 58), (-10, 6, 48), 42, 40, 12), (8, q8a, 1, (-44, -58, 58), (-10, 6, 48), (-52, -48, 60), (-16, 6, 49), 40, 42, 12),
 (9, 0, 1, (26, -92, 44), (-7, 0, 31), (18, -78, 42), (-6, 2, 32), 46, 46, 11), (10, 0, q10a, (20, -108, 48), (-8, 0, 31), (14, -74, 43), (-5, 4, 32), 46, 46, 11), (10, q10a, 1, (14, -74, 43), (-5, 4, 32), (6, -42, 38), (-2.5, 7, 32), 46, 44, 11),
 (11, 0, q11b, (14, -80, 52), (-7, 3, 30), (8, -52, 52), (-2, 5, 28), 46, 44, 11), (11, q11b, 1, (20, -44, 48), (3, 8, 38), (17, -32, 45), (6, 8, 40), 44, 42, 11), (12, 0, 1, (-46, -90, 46), (-2, 6, 31), (-36, -90, 42), (-3, 6, 31), 46, 46, 12)]
def kur(f):
    d = S[f]; i, u, s = d['i'], d['u'], d['s']; se = d['set']; t = f / FPS; sok = se == 0
    for g, v in dict(ortam=not (sok or se == 5), ks=se == 1, yz=se == 1 and i in (3, 4, 12), uc=se == 1, tps=se == 1, d=se == 3, b=se == 2, sk=sok, sds=sok and d['cik'] > .02, adam=sok, esk=se == 5).items(): grup(g, bool(v))
    AN = {}
    if se == 3: DIS.rotation_euler = (0, 0, d['don'])
    if se == 1:
        ex = [-3.4] * 3; n = [0, 0, 0]; kal = 0.; ind = 0
        for (k, tau, ad, red) in d['par']:
            if tau <= 0: continue
            P_, e = para_yol(k, tau, red); 
            if tau < 1.2: ex[k] = max(ex[k], e)
            son = tau > 1.0 and float(np.abs(P_[6] - (RED if red else ANA)((RED if red else ANA).L - LN / 2)).sum()) < .02
            if son and not red: ind += 1; continue
            if abs(float(np.interp(ZS, P_[:, 1], P_[:, 0])) - XP) < .05 and P_[0, 1] < ZS < P_[-1, 1]: kal = max(kal, .3 * ad)
            for j in range(ad):
                o = UCN[k][n[k]]; n[k] += 1; o.o.hide_render = False; o.koy(P_ if j == 0 else para_yol(k, tau, red, 1.1)[0], .34 * j); AN['ucan'] = (P_[6, 0], 1, P_[6, 1])
        for k in range(3):
            for o in UCN[k][n[k]:]: o.o.hide_render = True
        for k in range(3): EMC[k].location = (ex[k] + .1, 0, 0)
        nd = max(d['dst'], ind); xk = -10.5 * d['cik']
        for n, o in enumerate(TPS): o.o.hide_render = n >= nd; o.koy(np.stack([np.linspace(TX - 3.5, TX + 3.5, 13), np.full(13, 49.35 + .26 * n)], 1)); o.o.location = (xk, .25 * math.sin(n * 2.3) * (1 - d['cik']), .3 * d['cik'])
        SG.location.x = XP + 1.75 + kal; SGM.location.x = kal; KPK.location.z = 3.9 * d['kpk']; MAK.rotation_euler = (0, lerp(.16, -.62, d['mk']), 0); don = t * 7 if any(p[1] > .5 for p in d['par']) else 0
        for o, sg in MKR: o.rotation_euler = (0, sg * don, 0)
        bs(ALR.data.materials[0])['Emission Strength'].default_value = .2 + (3.2 * (.5 + .5 * math.sin(t * 16)) if d['alarm'] else 0); bs(ALR.data.materials[0])['Base Color'].default_value = (.9, .05, .02, 1)
        AN.update(kutu=(6, .3, BZ[1] + 5), kutu0=(6, .3, BZ[0] + 5), kutu2=(6, .3, BZ[2] + 5), emici=(EMC[1].location.x - 1, 4.6, BZ[1] + 4.7), emici2=(EMC[2].location.x - 1, 4.6, BZ[2] + 4.7), bant=(XP, 1.5, 24.4), tepsi=(TX - 2 + xk, 1, 49.6), silindir=(XP + 1.75, 1.4, ZS), ayik=(8, .4, 41.2), kapak=(-20, .3, 52 + 3 * d['kpk']), makas=(XP + 1, 1.6, 43))
    if se == 2:
        kal = 0.; top = 0; ILK = True
        for o in BP: o.o.hide_render = True
        for (x, ad) in d['big']:
            if not -46 < x < 46: continue
            LB = 15.; r = cl((LB + .5 - abs(x)) / 1.2); r = r * r * (3 - 2 * r); z = np.full(25, BZ0 + TH / 2)
            for j in range(ad):
                o = BP[top]; top += 1; o.o.hide_render = False; o.koy(np.stack([np.linspace(x - LB, x + LB, 25) - 3.2 * j, z + j * (TH + .06)], 1))
            kal = max(kal, r * ad * (TH + .03)); AN['para'] = (x, 1, BZ0 + 1)
        d['kalk'] = kal / TH; SU_.location.z = BZ0 + BR + kal; a = t * 1.4; SU_.rotation_euler = (0, -a, 0); SA.rotation_euler = (0, a, 0); KLB.location = (0, 0, BZ0 + BR + kal); KLB.rotation_euler = (0, math.atan2(kal, 27), 0); AN.update(ust=(0, -2.6, BZ0 + BR + kal), alt=(0, -2.2, BZ0 - BR), ara=(0, 0, BZ0 + .5))
    if sok:
        SKPK.location.z = 2.1 * d['kpk'] if d['kpk'] > .02 else 0; SKPK.hide_render = d['kpk'] > .9; SDE.location = (-4.2 - 0, 16.0 - 9.8 * d['cik'], 31.1); w = ADM.matrix_basis; ADM.location.x = -19 if i != 11 else -20; bpy.context.view_layer.update(); oz = ADM.matrix_world
        KF.rotation_euler = (.12, 0, .08 * math.sin(s * 2.2) + (0 if i != 10 else .9 * sm(.02, .12, u) * (1 - sm(.9, 1, u)))); sg = oz @ Vector((2.3, -.4, 5.4)); sl = oz @ Vector((-2.3, -.4, 5.4)); bk = abs(math.sin(s * 5))
        eR = Vector((-7.6, -4, 24)); eL = min((oz @ Vector((3.3, -.6, 2.6)), oz @ Vector((-3.3, -.6, 2.6))), key=lambda v: v.y); eL0 = eL.copy()
        if i == 0: eR = Vector((-7, lerp(-2, -4, u), 28.5))
        if i == 11: eR = Vector((-1.5 + 2.4 * math.sin(math.floor(s * 2.5) * 2.1), 4.6, 25.0 + .9 * bk)); eL = eL0.lerp(Vector((-3.2, 3.4, 30.2)), d['kol'])
        kol_ayar(KL[1], sg if (sg - eR).length < (sl - eR).length else sl, eR, (0, 0, -3)); kol_ayar(KL[0], sl if (sg - eR).length < (sl - eR).length else sg, eL, (0, -2, -2) if i != 11 else (0, 0, 2))
        KRT.location.y = 8 if i != 11 else 8 - .4; KRT.hide_render = False; cg = i == 11 and u > q11b; KYV.rotation_euler = (0, 0, 0); KYV.location = (0, (-.5 * abs(math.sin(s * 9)) if cg else 0), 0); ky[0].rotation_euler = ky[1].rotation_euler = (0, 0, 0); KYV.location.x = .45 * math.sin(s * 14) if cg else 0; KYV.location.z = .3 * math.sin(s * 11) if cg else 0
        for o in KRT.children: o.hide_render = i in (0, 1, 10) or cg
        EKY[0].data.body = '500' if i != 11 else ('* * * *'); EKY[1].data.body = 'LİRA' if i in (0, 1) else ('PARANI AL' if i == 10 else 'ŞİFRE'); EKY[1].data.size = 2.6 if i != 10 else 2.0
        AN.update(yuva=(-2, 8.9, 31.7), desteS=(-2, 3 + 5 * (1 - d['cik']), 32), ekran=(-2, 9, 44), tus=(-1, 3, 24), kartY=(8.8 + KYV.location.x, 7.9, 41))
    if se == 5:
        CKC.location.y = 7 + 3 * sm(.55, .7, u); oz = AD5.matrix_world; ck = Vector((-9, -8, 33)).lerp(Vector((0, 3.4, 31.4)), d['kol']); CEK.location = ck if u < .55 else Vector((0, 3.4 + 3 * sm(.55, .7, u), 31.0)); CEK.rotation_euler = (.7 * (1 - d['kol']), 0, .2 * (1 - d['kol'])); el = ck + Vector((-5.4, -1.2, .4)) if u < .55 else Vector((-9, -4, 27))
        a, b = oz @ Vector((2.3, -.4, 5.4)), oz @ Vector((-2.3, -.4, 5.4)); yk = a if (a - el).length < (b - el).length else b; kol_ayar(KL5[0], yk, el, (0, 0, -3)); kol_ayar(KL5[1], b if yk is a else a, (oz @ Vector((3.3, -.6, 2.6))) if yk is not a else (oz @ Vector((-3.3, -.6, 2.6))), (0, -2, -1)); KF5.rotation_euler = (.12, 0, .1 * math.sin(s * 2)); AN.update(cek=tuple(CEK.location), eski=(0, 7, 44))
    O.kamera(d, .97, d['sars']); bpy.context.view_layer.update(); yok = (0, 0, 30)
    ANK.clear(); ANK.update({k: tuple(AN.get(k, yok)) for k in ('kutu', 'kutu0', 'kutu2', 'emici', 'emici2', 'bant', 'tepsi', 'silindir', 'ayik', 'kapak', 'makas', 'ucan', 'para', 'ust', 'alt', 'ara', 'yuva', 'desteS', 'ekran', 'tus', 'kartY', 'cek', 'eski')}); d['npar'] = max(d['dst'], 0) if se != 1 else nd
    return d
def stilli(d):
    i, s, dd = d['i'], d['s'], D[d['i']]
    return (i == 3 and s > 1.5) or (i == 4 and s > .55 * dd + .7) or (i == 7 and s > q7b * dd + .4) or (i == 8 and 1.4 < s < q8a * dd - .6) or (i == 9 and s > .7) or (i == 10 and 1.4 < s < q10a * dd - .1) or (i == 11 and s > q11b * dd + .6) or (i == 12 and s < 1.9)
if __name__ == '__main__': calistir(kur, stilli, ('set', 'cik', 'kalk', 'npar', 'mk'))
