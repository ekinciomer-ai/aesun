"""Makinenin İçinde 19 · Manuel vites (senkromeç). Kaynak: How a Car Works 'How manual gearboxes work' (geri dışında bütün dişliler hep kavrar; kol çatalı, çatal bileziği iter; konik yüzeyler hızı eşitler; engelleme halkası hız eşitlenene kadar geçişi durdurur; geri çoğu zaman senkronsuz), HowStuffWorks 'Manual transmission synchronizers', Curbside Classic / Wikipedia (Cadillac ve LaSalle, üretim Ağustos 1928, 1929 modelleri), Jalopnik (öncesinde çift debriyaj), RAC ve Car Throttle (el vites kolunda durunca çatal dönen bileziğe bastırır). Ölçüler temsilî, boşluklar büyütülmüştür. Miller x boyunca; kamera -y."""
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
q0 = Q(0, 'içeride'); q1 = Q(1, 'aslında'); q4 = Q(4, 'bir'); q4b = Q(4, 'bilezik', 0, .5); q5 = Q(5, 'hemen'); q6 = Q(6, 'dişliye'); q6b = Q(6, 'hızları'); q7a = Q(7, 'eşitlenince'); q7b = Q(7, 'kayar'); q9 = Q(9, 'ondan'); q10 = Q(10, 'araba'); q11 = Q(11, 'çatal')
Z = 44.; CA = 20.; ZL = Z - CA; ND = 30        # üst mil ekseni, eksen aralığı, kilit dişi sayısı
NA, NAL, NB, NBL = 48, 32, 38, 42               # üst A / alt A / üst B / alt B diş sayısı (modül 0,5)
SK = 2.35                                       # bileziğin kilit yolu
def ham(t):
    """set 0 araba kesiti · 1 vites kutusu · 2 açılmış senkromeç (yakın) · 3 kapalı kutu | sl: bilezik -1 (sol dişli) .. 1 (sağ dişli) · hl: sağ halka 0-1 · ac: parçaların açılması · wl, wo: alt mil ve üst mil hızı · kiv: kıvılcım · kol: vites kolu -1..1"""
    i, u, s = seg(t); d = dict(i=i, u=u, s=s, set=1, sl=0., hl=0., ac=0., wl=1., wo=.62, kiv=0., kol=0., sars=0., isi=0., gor=1., geri=0., ay=0., kl=0.)
    if i == 0: d.update(set=0 if u < q0 - .02 else 1, kol=sm(.10, .22, u) * 2 - 1, sl=-1 + 2 * sm(q0 + .02, q0 + .14, u) if u > q0 - .02 else 0., hl=1. if u > q0 + .02 else 0., wo=lerp(NAL / NA, NBL / NB, sm(q0 + .02, q0 + .12, u)))
    elif i == 1: d.update(set=0 if u < q1 - .02 else 1, kol=math.sin(s * 2.4))
    elif i == 2: d.update(set=3 if u < .42 else 1, wl=.8)
    elif i == 4: b = sm(q4, q4 + .22, u); d.update(sl=b, hl=min(1, b * 3), kol=b, wo=lerp(.62, NBL / NB, sm(q4, q4 + .16, u)))
    elif i == 5: v = sm(q5 + .02, q5 + .14, u); c = v * abs(math.sin(s * 9)) if u > q5 else 0.; d.update(set=2, ac=1 - sm(q5 - .14, q5 + .02, u), sl=.40 * v + .05 * c, kiv=1. if u > q5 + .10 else 0., sars=.10 * v, gor=0., wo=.35, ay=.55 * (1 - sm(q5 - .14, q5 + .02, u)))
    elif i == 6: h = sm(q6 - .04, q6 + .08, u); e = sm(q6b - .10, q6b + .22, u); d.update(set=2, ac=1 - h, hl=h, wo=lerp(.35, NBL / NB * 1., e), isi=h * (1 - e) + .15 * h, gor=1., ay=1.)
    elif i == 7: b = sm(q7b - .06, q7b + .10, u); d.update(set=2, hl=1., ay=1 - sm(0, .13, u), wo=NBL / NB, sl=lerp(.10, 1., b) if u > .12 else .10 * sm(0, .12, u))
    elif i == 8: d.update(sl=1., hl=1., wo=NBL / NB)
    elif i == 9: d.update(set=2 if u < q9 - .02 else 0, ac=1 - .55 * u, wo=.6, ay=1., kol=0.)
    elif i == 10: d.update(set=1, geri=sm(.05, .3, u), wl=.7, wo=-.22, kiv=1. if u > q10 + .22 else 0., sars=.08 * (u > q10 + .22))
    elif i == 11: d.update(set=0 if u < q11 - .02 else 1, kol=0., sl=.10 * sm(q11, q11 + .12, u), isi=sm(q11, .95, u), wl=.8)
    elif i == 12: q = .5 - .5 * math.cos(s * 2 * PI / max(2., D[i])); d.update(set=2, ac=q, wo=.8, ay=q)
    return d
S = [ham(f / FPS) for f in range(NF)]
# açılar: hızların toplamı; kilitlenen anda bilezik dişi yuvaya denk gelsin diye üst mile küçük düzeltme
W0 = 2 * PI * .42; aL = np.cumsum([d['wl'] for d in S]) * W0 / FPS; aO = np.cumsum([-d['wo'] for d in S]) * W0 / FPS; PT = 2 * PI / ND
def _denk(f0, f1, fk, yon=1):
    """f0..f1 arasında üst milin açısını, fk anında sağ (yon=1) ya da sol dişliyle diş dişe gelecek kadar kaydırır"""
    gb = -aL[fk] * (NBL / NB if yon > 0 else NAL / NA) + PI / (NB if yon > 0 else NA); e = (gb - aO[fk]) % PT; e = e - PT if e > PT / 2 else e
    for f in range(f0, NF): aO[f] += e * sm(0, 1, (f - f0) / max(1, f1 - f0))
for i_, qk in ((0, min(.98, q0 + .16)), (4, min(.96, q4 + .24)), (6, .98)): f0 = int(T0[i_] * FPS); _denk(f0, f0 + int(.5 * D[i_] * FPS), int((T0[i_] + qk * D[i_]) * FPS))
def saydam(ad, c, al, em=0., ro=.08):
    m, b = mat(ad, c, 0, ro, .5, em); b.inputs['Alpha'].default_value = al; return m
VOLM = mat('volm', (.30, .33, .38), .9, .34)[0]; PLKM = mat('plkm', (.05, .22, .55), .3, .36, .4)[0]; YAYT = mat('yayt', (.96, .50, .04), .2, .32, .5)[0]; BALB = mat('balata', (.42, .16, .07), 0, .62, bump=.35, bs=5); BAL = BALB[0]; DSKM = mat('dskm', (.62, .66, .70), 1, .30)[0]; KPKM = mat('kpkm', (.07, .08, .10), .4, .42, .2)[0]; BLZ = mat('blz', (.85, .88, .92), 1, .16)[0]; CTL = mat('ctl', (.02, .50, .42), .1, .34, .5)[0]; HID = mat('hid', (.95, .20, .30), 0, .3, .4, .25)[0]; SILM = saydam('silm', (.75, .88, 1), .30); ISRT = mat('isrt', (.95, .95, .92), 0, .4)[0]; ISR2 = mat('isr2', (1, .82, .10), 0, .4)[0]; HELM = mat('helm', (.80, .86, .95), 1, .2)[0]; MILM = mat('milm', (.70, .73, .78), 1, .2)[0]
KAPM = mat('kapm', (.50, .03, .02), .3, .28, 1., var=.02)[0]; MOTR = mat('motr', (.26, .28, .32), .7, .42, bump=.2, bs=1.5)[0]; MKAP = mat('mkap', (.02, .16, .42), .2, .35, .5)[0]; GOK = mat('gok', (.36, .62, .90), 0, .7)[0]; CIM = mat('cimen', (.20, .40, .12), 0, .9)[0]; ASF = mat('asf', (.09, .10, .115), 0, .8, bump=.2, bs=2)[0]; GOM = mat('gomlek', (.05, .42, .36), 0, .7, bump=.2, bs=4)[0]; DOS = mat('dosen', (.22, .10, .05), 0, .7, bump=.2, bs=3)[0]; ICM = mat('icm', (.40, .42, .46), 0, .7)[0]; YAPR = mat('yaprak', (.07, .36, .12), 0, .7)[0]; GOVT = mat('govt', (.36, .20, .09), 0, .8)[0]; LK = mat('lk', (1, .06, .03), 0, .4, 0, 3.)[0]; LS = mat('ls', (.12, .10, .03), 0, .4, .3)[0]
DISA = mat('disa', (.10, .30, .62), .75, .30)[0]; DISB = mat('disb', (.72, .20, .05), .75, .30)[0]; DISL = mat('disl', (.38, .41, .46), .95, .30)[0]; BILM = mat('bilm', (.05, .50, .44), .55, .28)[0]; HALB = mat('halk', (.88, .58, .14), .9, .24); HALM = HALB[0]; KONM = mat('konm', (.78, .81, .86), 1, .16)[0]; CTM = mat('ctm', (.95, .52, .04), .2, .32, .5)[0]; KVM = mat('kvm', (1, .60, .15), 0, .3, 0, 7.)[0]; GOVM = mat('govm', (.42, .45, .49), .75, .42, bump=.25, bs=1.4)[0]; OKM = mat('okm', (.12, .75, .40), .1, .4, .3)[0]
def _duzelt(o):
    import bmesh; bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
def tx(ad, prof, m, g, yarim=False, r=.10, n=96):
    """(yarıçap, x) profilini x ekseni çevresinde döndürür; yarim: arka yarı + kesit yüzü (y=0)"""
    o = torna(ad, prof, m, g, yarim, kesit_malz(m) if yarim else None, r=r, n=n)
    for v in o.data.vertices: x, y, z = v.co; v.co = (z, y, -x)
    return _duzelt(o)
def ex(ad, pts, x0, x1, m, g, bev=.05):
    """y-z çokgenini x boyunca kalınlaştırır"""
    o = ekst(ad, pts, x0, x1, m, g, bev)
    for v in o.data.vertices: x, y, z = v.co; v.co = (y, x, z)
    return _duzelt(o)
def yaybir(ad, r, L, tur, tel, m, g, eks='X'): return boru(ad, [((L * (k / (14 * tur) - .5), r * math.cos(2 * PI * k / 14), r * math.sin(2 * PI * k / 14))) for k in range(14 * tur + 1)], tel, m, g)
TK = ebeveyn('TEK', torna('lst', [(5.6, -2.4), (8.6, -2.4), (9.6, -1.6), (9.6, 1.6), (8.6, 2.4), (5.6, 2.4)], LASTIK, 'tw', r=.5), torna('jnt', [(4.9, -2.1), (5.8, -2.1), (5.8, 2.1), (4.9, 2.1)], KROM, 'tw', r=.1), *[kutu('kl', (-.8, -5.3, -.5), (.8, 5.3, .5), DSKM, 'tw', .2) for _ in range(3)], silx('tgb', -1.2, 1.2, 1.9, 0, KROM, 'tw', x=0, y=0, eks='Z'), kutu('tis', (-.6, 6.2, -2.55), (.6, 8.6, 2.55), ISR2, 'tw', .1))
for k, o in enumerate([o for o in TK.children if o.name.startswith('kl')]): o.data.transform(Matrix.Rotation(k * PI / 3, 4, 'Z'))
for o in TK.children: o.data.transform(Matrix.Rotation(PI / 2, 4, 'Y'))
def cark(N, m=.5, ad=1.0):
    """N dişli çark profili (y-z): düz dişli, evolvent benzeri yamuk diş"""
    R = N * m / 2; p = []; a1 = 2 * PI / N
    for k in range(N):
        for q, r in ((-.29, R - .58 * ad), (-.13, R + .50 * ad), (.13, R + .50 * ad), (.29, R - .58 * ad)): a = (k + q) * a1; p.append((r * math.cos(a), r * math.sin(a)))
    return p
def kilitdis(ad, r0, r1, x0, x1, sol, sag, w, m, g):
    """kilit dişleri: x0..x1 boyunca ND adet; sol/sag: uçların sivrilme boyu; w: diş genişlik oranı"""
    V = []; F = []
    for k in range(ND):
        a = PT * k; h = PT * w / 2; P_ = [(x0, 0), (x0 + sol, h), (x1 - sag, h), (x1, 0), (x1 - sag, -h), (x0 + sol, -h)]; b = len(V)
        for r in (r0, r1): V += [(x, r * math.cos(a + q), r * math.sin(a + q)) for x, q in P_]
        F += [tuple(b + j for j in range(6)), tuple(b + 6 + j for j in range(5, -1, -1))] + [(b + j, b + (j + 1) % 6, b + 6 + (j + 1) % 6, b + 6 + j) for j in range(6)]
    return ekle(_duzelt(nesne(ad, V, F, [m], None, False)), g)
def isaret(x, r, m, g, n=3, b=.75): return [silx('is', x - .06, x + .06, b, r * math.sin(a), m, g, y=r * math.cos(a), n=20) for a in np.arange(n) * 2 * PI / n]
def ustdisli(yon, N, m, g):
    """üstteki boşta dönen dişli: yon 1 sağ, -1 sol. Kendi ekseninde; kilit dişi ve konisi bileziğe bakar"""
    a, b = (4.2, 8.6) if yon > 0 else (-8.6, -4.2); s = lambda x: yon * x; R = N * .25; o = [ex('ud', cark(N), a, b, m, g, .05)]
    o += [tx('ug', [(1.75, s(3.4)), (R - 2.2, s(3.4)), (R - 2.2, s(4.25)), (1.75, s(4.25))][::yon], KONM, g, r=.05), tx('uk', [(1.8, s(1.55)), (5.05, s(1.55)), (5.5, s(3.0)), (5.5, s(3.45)), (1.8, s(3.45))][::yon], KONM, g, r=.03), kilitdis('ukd', 5.4, 6.62, *((2.75, 3.65) if yon > 0 else (-3.65, -2.75)), .32 if yon > 0 else 0, 0 if yon > 0 else .32, .46, KONM, g)] + isaret(s(8.64), R - 2.6, ISRT, g) + isaret(s(4.16), R - 1.6, ISRT, g)
    return ebeveyn('UD', *o)
def halka(yon, g):
    s = lambda x: yon * x; return ebeveyn('HL', tx('hk', [(5.15, s(1.35)), (5.9, s(1.35)), (5.95, s(2.45)), (5.55, s(2.45))][::yon], HALM, g, r=.03), kilitdis('hkd', 5.8, 6.62, *((1.62, 2.3) if yon > 0 else (-2.3, -1.62)), .30 if yon > 0 else .0, .0 if yon > 0 else .30, .46, HALM, g))
GU = ['ust']
UA, UB = ustdisli(-1, NA, DISA, 'ust'), ustdisli(1, NB, DISB, 'ust'); HA, HB = halka(-1, 'ust'), halka(1, 'ust')
GB = ebeveyn('GOBEK', tx('gb', [(1.6, -1.15), (5.7, -1.15), (5.7, 1.15), (1.6, 1.15)], KONM, 'ust', r=.06), kilitdis('gbd', 5.6, 6.62, -1.15, 1.15, 0, 0, .46, KONM, 'ust'), *isaret(1.2, 3.9, ISRT, 'ust', 3, .6))
BZ = ebeveyn('BILEZIK', tx('bz', [(6.72, -1.75), (8.9, -1.75), (8.9, -.75), (7.7, -.75), (7.7, .75), (8.9, .75), (8.9, 1.75), (6.72, 1.75)], BILM, 'ust', r=.08), kilitdis('bzg', 8.7, 9.65, .85, 1.7, 0, 0, .44, BILM, 'ust'), kilitdis('bzd', 5.98, 6.8, -1.7, 1.7, .34, .34, .44, BILM, 'ust'), *[kutu('bzi', (-1.8, -.35, 6.9), (1.8, .35, 8.96), ISRT, 'ust', .05) for _ in range(3)])
for k, o in enumerate([o for o in BZ.children if o.name.startswith('bzi')]): o.data.transform(Matrix.Rotation(k * 2 * PI / 3, 4, 'X'))
UM = ebeveyn('UMIL', silx('um', -19, 27, 1.7, 0, MILM, 'ust', n=48), *[kutu('umk', (x, -.3, 1.3), (x + 5, .3, 1.95), ISRT, 'ust', .05) for x in (-17, 11)])
AM = ebeveyn('AMIL', silx('am', -27, 17, 1.9, 0, MILM, 'alt', n=48), ex('a1', cark(NAL), -8.6, -4.2, DISL, 'alt', .05), ex('a2', cark(NBL), 4.2, 8.6, DISL, 'alt', .05), *isaret(-8.7, 5.4, ISRT, 'alt'), *isaret(4.1, 8.0, ISRT, 'alt'), *isaret(8.7, 8.0, ISRT, 'alt'), ex('a3', cark(20), .3, 2.3, DISL, 'alt', .05), tx('ab', [(1.8, -4), (3.0, -4), (3.0, 4), (1.8, 4)], DISL, 'alt', r=.1), silx('ag', -27.6, -24.6, 5.2, 0, YAYT, 'alt', n=48), *isaret(-27.7, 3.6, ISRT, 'alt', 3, .8))
# çatal, çubuk, kol
an_ = np.linspace(-.15 * PI, 1.15 * PI, 28); CT = ebeveyn('CATAL', ex('ct', [(8.0 * math.cos(a), 8.0 * math.sin(a)) for a in an_] + [(10.1 * math.cos(a), 10.1 * math.sin(a)) for a in an_[::-1]], -.55, .55, CTM, 'cat', .12), kutu('ct2', (-1.1, -1.2, 9.6), (1.1, 1.2, 15.4), CTM, 'cat', .25), silx('ct3', -20, 13, .75, 14.2, KROM, 'cat', n=28), kutu('ct4', (-14.6, -1.3, 13), (-11.8, 1.3, 16), CTM, 'cat', .25)); VK = ebeveyn('VKOL', silx('vk', -3.4, 13, .55, 0, KROM, 'cat', x=0, y=0, eks='Z', n=24), kure('vkt', 1.9, KOYU, 'cat', 32), kure('vkm', 1.25, KROM, 'cat', 28)); VK.children[1].location = (0, 0, 13.6); VK.location = (-13.2, 0, Z + 18.4)
kutu('vkp', (-18, -3, Z + 17.4), (-8.4, 3, Z + 18.2), KPKM, 'cat', .3)
# gövde: arka ve yan duvarlar (kesik), yataklar
[kutu('gd', a, b, GOVM, 'gov', .4) for a, b in (((-15, 12.5, 11), (15, 14, Z + 14)), ((-16, -4, 11), (-14, 14, Z + 12)), ((14, -4, 11), (16, 14, Z + 12)), ((-16, -8, 9.6), (16, 14, 11.4)))]; [silx('yt', x0, x1, r, z, KROM, 'gov', n=40) for x0, x1 in ((-16.3, -13.7), (13.7, 16.3)) for r, z in ((3.4, Z), (3.6, ZL))]; kutu('tbn', (-22, -9, 0), (30, 13, 1.6), KPKM, 'gov', .5); [kutu('aya', (x, -5, 1.4), (x + 3, 11, 9.8), KPKM, 'gov', .3) for x in (-13, 10)]
# geri vites ara dişlisi
GR = ebeveyn('GERI', ex('gr', cark(24), -1.1, 1.1, YAYT, 'geri', .05), silx('grm', -4.2, 4.2, 1.2, 0, MILM, 'geri', n=32), *isaret(1.18, 3.8, ISRT, 'geri', 3, .6), *isaret(-1.18, 3.8, ISRT, 'geri', 3, .6))
# kapalı kutu
KP = [kutu('kp', (-16, -14, 9.6), (16, 14, Z + 13), GOVM, 'kap', 1.6), *[kutu('kpr', (x, -14.9, 12), (x + 1.3, -13.6, Z + 11), GOVM, 'kap', .3) for x in (-11.5, -4.2, 3.1, 10.2)], kutu('kpf', (-17, -15, 28), (17, 15, 30.6), GOVM, 'kap', .5), *[silx('kpc', -15.7, -14.8, 1.0, z, KROM, 'kap', x=x, eks='Y', n=6) for x in (-14, -7.4, 0, 6.8, 14) for z in (29.3,)], torna('kpg', [(8, 0), (15.5, 0), (18, -9), (15.5, -9), (13, -1)], GOVM, 'kap', r=.3, n=64), silx('kpm', -30, -15, 1.9, ZL, MILM, 'kap', n=40), silx('kpm2', 15, 27, 1.7, Z, MILM, 'kap', n=40), kutu('kpt', (-22, -10, 0), (30, 13, 1.6), KPKM, 'kap', .5), *[kutu('kpa', (x, -8, 1.4), (x + 3, 11, 9.8), KPKM, 'kap', .3) for x in (-13, 10)], silx('kpv', 0, 13, .55, 0, KROM, 'kap', x=-13.2, y=0, eks='Z', n=24), kure('kpt2', 1.9, KOYU, 'kap', 32)]
for v in KP[-9 if False else [o.name.split('.')[0] for o in KP].index('kpg')].data.vertices: x, y, z = v.co; v.co = (z - 15.5, y * .86, x * .9 + 30)
_duzelt(KP[[o.name.split('.')[0] for o in KP].index('kpg')]); KP[-2].location = (0, 0, Z + 13); KP[-1].location = (-13.2, 0, Z + 26.6)
KRG = np.random.default_rng(5).random((44, 5)); KVC = [kure('kv', .15, KVM, 'kiv', 8) for _ in KRG]
# ---- ARABA KESİTİ (debriyaj bölümündeki araba) ----
# ---- ARABA KESİTİ ---- ön -x; zemin z=0, yakın yan açık
a_ = []
def e_(o): a_.append(o); return o
e_(ekst('kpt', [(-41, 11), (-42, 18), (-39, 24), (-26, 27.4), (-8, 29.6), (-8, 28.4), (-26, 26.2), (-38, 22.9), (-40.4, 17.6), (-40, 11)], -15, 15, KAPM, 'arc', .3)); e_(kutu('yarka', (-41, 14.4, 10), (62, 16, 28), KAPM, 'arc', .4)); e_(kutu('tbn', (-9, -15, 8.4), (62, 15, 10.4), KPKM, 'arc', .3)); e_(kutu('gogs', (-9.2, -2.6, 10), (-8.4, 14, 29), KPKM, 'arc', .2)); e_(ekst('gog', [(-8, 24.6), (-8, 30.2), (-1.6, 30.0), (.6, 27.6), (-1, 24.4)], -14, 14, PLST, 'arc', .5)); e_(kutu('tmp', (-43.4, -15, 9), (-40, 15, 14), PLST, 'arc', .8)); e_(elips(mat('far', (1, .95, .8), 0, .3, 0, 1.8)[0], 'arc', (1.2, 3, 2), (-41.6, -9, 19), 24))
e_(boru('ddr', [(-8, 15, 29), (6, 13.4, 47.6), (14, 13, 49.6), (62, 13, 49.6)], 1.2, KAPM, 'arc')); e_(kutu('tvn', (10, -13.5, 49), (62, 13.5, 51), KAPM, 'arc', .8)); oc = nesne('ocam', [(-7.6, -14, 29.6), (-7.6, 14, 29.6), (6.4, 13, 48.4), (6.4, -13, 48.4)], [(0, 1, 2, 3)], [cam_malz('ocam', (.7, .88, 1), .15)], None, False); ekle(oc, 'arc'); e_(oc)
for x in (-27,):
    for y0, y1 in ((-17, -11), (11, 17)): e_(silx('tek', y0, y1, 8.2, 8.2, LASTIK, 'arc', x=x, eks='Y', n=64)); e_(silx('jnt', y0 - .3, y1, 5.2, 8.2, CELIK, 'arc', x=x, eks='Y', n=48))
TK0 = ebeveyn('TK0', *[kutu('kl0', (-4.9, -17.8, -.7), (4.9, -17.2, .7), KOYU, 'arc', .1) for _ in range(3)], silx('tg0', -18.1, -17.2, 1.4, 0, KROM, 'arc', x=0, eks='Y')); TK0.location = (-27, 0, 8.2); e_(TK0)
for k, o in enumerate([o for o in TK0.children if o.name.startswith('kl0')]): o.data.transform(Matrix.Rotation(k * PI / 3, 4, 'Y'))
MT0 = ebeveyn('MT0', kutu('m0', (-34, -6, 11.6), (-20.6, 6, 22), MOTR, 'arc', .6), kutu('m1', (-33, -5, 22), (-21.6, 5, 24.6), MKAP, 'arc', .7), *[kutu('m2', (-33, -6.5, 13 + 2.6 * k), (-22, -5.8, 14 + 2.6 * k), KPKM, 'arc', .1) for k in range(3)]); e_(MT0); KS0 = ebeveyn('KS0', silx('ks', -36.2, -34.4, 3.0, 0, KPKM, 'arc', n=40), silx('ksb', -36.5, -36.1, .7, 1.9, ISR2, 'arc', n=16)); KS0.location = (0, 0, 16); e_(KS0)
VL0 = ebeveyn('VL0', *[silx('v0', -20.2, -18.8, 5.6, 0, VOLM, 'arc', n=56), *[silx('v0i', -20.3, -18.7, .7, 4.6, ISRT, 'arc', n=16)]]); VL0.location = (0, 0, 16.6); DS0 = ebeveyn('DS0', silx('d0', -.5, .5, 5.0, 0, YAYT, 'arc', n=56)); PL0 = ebeveyn('PL0', silx('p0', -.6, .6, 5.3, 0, PLKM, 'arc', n=56)); e_(VL0); e_(DS0); e_(PL0); e_(ekst('vk0', [(-13.6, 11.6), (-13.6, 21.6), (-5, 20), (6, 18), (6, 13.4), (-5, 12)], -4, 4, MOTR, 'arc', .6)); e_(silx('sft', 6, 62, 1.1, 14.6, KROM, 'arc', n=24)); e_(silx('mil0', -19, -13, .8, 16.6, MILM, 'arc', n=20)); VTS = ebeveyn('VTS', boru('vts', [(0, 0, 0), (0, 0, 13)], .55, KROM, 'arc'), elips(KOYU, 'arc', (1.5, 1.5, 1.6), (0, 0, 13.6), 24)); VTS.location = (6.2, -7.2, 16); e_(VTS); e_(elips(KOYU, 'arc', (2.6, 2.0, 1.4), (6.2, -7.2, 16.4), 24))
e_(kutu('kl1', (10, -8, 13), (24, 8, 18.4), DOS, 'arc', 1.8)); KA_ = kutu('kl2', (20, -8, 16), (25, 8, 39), DOS, 'arc', 1.8); KA_.rotation_euler = (0, .12, 0); KA_.location = (-2.4, 0, 2.9); e_(KA_); KB_ = kutu('kl3', (23.6, -4, 41), (27, 4, 47), DOS, 'arc', 1.2); e_(KB_)
AD, KF = adam3('arc', GOM, True); AD.scale = (1.75,) * 3; AD.location = (15.6, 0, 19.2); AD.rotation_euler = (0, 0, -PI / 2); e_(AD)
for o in list(AD.children):      # yakın (sol) bacak hareketli çizilecek
    if o.name.startswith('bac') and o.type == 'CURVE' and o.data.splines[0].points[0].co.x > 0 or (o.name.startswith('e') and o.location.x > 1 and o.location.z < -3): o.hide_render = True; G['arc'].remove(o); bpy.data.objects.remove(o)
DR0 = boru('dr0', [(1.4 + 1.6 * math.cos(a), 5.4 * math.sin(a), 30.6 + 5.0 * math.cos(a)) for a in np.linspace(0, 2 * PI, 49)[:-1]], .62, KOYU, 'arc', True); e_(DR0); e_(boru('dr1', [(1.4, 0, 30.6), (-4, 0, 28)], .9, KOYU, 'arc')); KL = [kol3('arc', GOM, 1.05, 1.4) for _ in range(2)]; BC = kol3('arc', PANT, 1.5, .1); AY0 = elips(KOYU, 'arc', (2.6, 1.5, 1.2), (0, 0, 0), 24); a_ += [q for k in KL for q in k] + list(BC) + [AY0]
PD0 = [ebeveyn('PD0', ekst('p0', [(-.35, 0), (.35, 0), (.35, -8.4), (-.35, -8.4)], y - .35, y + .35, m2, 'arc', .1), kutu('pp0', (-.1, y - 1.7, -10), (.8, y + 1.7, -7.4), m2, 'arc', .25)) for y, m2 in ((-4.6, YAYT), (0, KPKM), (4.6, KPKM))]
for o in PD0: o.location = (-6.6, 0, 23.4); a_.append(o)
ARB = ebeveyn('ARB', *[o for o in a_ if o.parent is None])
YRD = ebeveyn('YRD', kutu('asf', (-260, -26, -1), (260, 34, 0), ASF, 'arc', 0), *[kutu('ser', (x, -20, 0), (x + 9, -18.8, .08), ISRT, 'arc', 0) for x in range(-240, 240, 22)], kutu('cim', (-260, 34, -1), (260, 120, .4), CIM, 'arc', 0), kutu('cim2', (-260, -120, -1), (260, -26, .2), CIM, 'arc', 0)); kutu('gk', (-300, 118, -120), (300, 120, 220), GOK, 'arc', 0)
AGC = [ebeveyn('AG', silx('agv', 0, 14, 1.4, 0, GOVT, 'arc', x=0, y=0, eks='Z', n=20), *[elips(YAPR, 'arc', (7, 6, 7), l, 24) for l in ((0, 0, 20), (-4, 1, 16), (4.4, -1, 16.6))]) for _ in range(5)]
for k, o in enumerate(AGC): o.location = (-70 + 34 * k, 60 + 9 * (k % 2), 0); o.parent = YRD
TPL = [elips(CIM, 'arc', (46, 14, 24 + 6 * (k % 2)), (-90 + 60 * k, 104, -2), 40) for k in range(4)]
for o in TPL: o.parent = YRD
isik3('arc', (-30, -90, 80), (-6, 0, 24), 44, 52000, (1, .95, .88)); isik3('arc', (50, -60, 60), (0, 0, 24), 40, 20000, (.85, .92, 1)); isik3('arc', (0, 40, 110), (0, 100, 40), 60, 30000); isik3('ust', (10, -64, Z + 34), (0, 0, Z - 6), 30, 20000); isik3('ust', (-34, -50, Z + 6), (0, 0, Z - 8), 26, 9000, (.8, .9, 1)); isik3('kap', (10, -80, 74), (0, 0, 30), 34, 26000)
ortam(); yuzey_uygula(haric=('zemin', 'duvar', 'ten', 'sac', 'beyaz', 'cizgi', 'gok', 'cimen', 'asf', 'yaprak', 'govt', 'icm', 'isrt', 'isr2'))
HI = next(n for n in HALM.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs; HI['Emission Color'].default_value = (1, .20, .02, 1); CI = next(n for n in CTM.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs; CI['Emission Color'].default_value = (1, .06, .01, 1)
KAM[:] = [(0, 0, q0 - .02, (-14, -112, 44), (0, 0, 31), (0, -66, 36), (4, 0, 27), 46, 46, 12), (0, q0 - .02, 1, (30, -88, Z + 14), (0, 0, Z - 7), (22, -78, Z + 10), (0, 0, Z - 7), 46, 46, 12), (1, 0, q1 - .02, (-6, -70, 36), (3, 0, 26), (2, -56, 32), (4, 0, 25), 46, 46, 11), (1, q1 - .02, 1, (34, -92, Z + 12), (0, 0, Z - 8), (20, -80, Z + 6), (0, 0, Z - 8), 46, 46, 12),
 (2, 0, .42, (34, -108, 62), (-1, 0, 32), (22, -98, 54), (-1, 0, 33), 46, 46, 13), (2, .42, 1, (26, -104, Z + 14), (0, 0, Z - 9), (20, -98, Z + 10), (0, 0, Z - 9), 46, 46, 13), (3, 0, 1, (24, -100, Z + 12), (0, 0, Z - 8), (14, -96, Z + 9), (0, 0, Z - 8), 46, 46, 13), (4, 0, 1, (22, -88, Z + 16), (-1, 0, Z + 1), (15, -72, Z + 11), (0, 0, Z + 2), 46, 46, 12),
 (5, 0, 1, (-22, -62, Z + 12), (3, 0, Z - 1), (-15, -50, Z + 9), (2.5, 0, Z - 1), 46, 46, 11), (6, 0, 1, (-22, -64, Z + 13), (3, 0, Z - 1), (-12, -54, Z + 10), (1.5, 0, Z - 1), 46, 46, 11), (7, 0, 1, (-14, -56, Z + 11), (1.5, 0, Z + 1), (-8, -48, Z + 12), (2, 0, Z + 1), 46, 46, 11), (8, 0, 1, (30, -98, Z + 14), (2, 0, Z - 8), (20, -90, Z + 10), (2, 0, Z - 8), 46, 46, 13),
 (9, 0, q9 - .02, (-22, -62, Z + 14), (2.5, 0, Z), (-16, -54, Z + 10), (2, 0, Z), 46, 46, 11), (9, q9 - .02, 1, (-18, -84, 36), (-3, 0, 24), (-12, -66, 30), (-4, 0, 21), 46, 46, 11), (10, 0, 1, (28, -92, Z + 14), (0, 0, Z - 10), (14, -74, Z + 2), (0, 0, Z - 11), 46, 46, 12), (11, 0, q11 - .02, (-6, -72, 38), (4, 0, 28), (0, -54, 34), (3, 0, 27), 46, 46, 11), (11, q11 - .02, 1, (20, -74, Z + 16), (-1, 0, Z + 3), (12, -58, Z + 12), (0, 0, Z + 4), 46, 46, 11), (12, 0, 1, (-34, -80, Z + 16), (0, 0, Z), (-20, -76, Z + 14), (0, 0, Z), 46, 46, 12)]
def kur(f):
    d = S[f]; i, u, s = d['i'], d['u'], d['s']; se = d['set']; t = f / FPS; ac = d['ac']; sl = d['sl']; hl = d['hl']; k1 = se == 1
    for g, v in dict(ortam=se != 0, arc=se == 0, ust=se in (1, 2), alt=k1, cat=k1, gov=k1, tw=k1 and i not in (10,), kap=se == 3, geri=k1 and d['geri'] > .02, kiv=d['kiv'] > 0 and se in (1, 2)).items(): grup(g, bool(v))
    if se in (1, 2):
        ga, gb = -aL[f] * NAL / NA + PI / NA, -aL[f] * NBL / NB + PI / NB; ao = aO[f]
        if i in (5,): gb = -aL[f] * NBL / NB
        UA.location = (-(5.2 * ac + 4.6 * d['ay']) * (se == 2), 0, Z); UB.location = (7.5 * ac, 0, Z); UA.rotation_euler = (ga, 0, 0); UB.rotation_euler = (gb if i != 5 else gb, 0, 0)
        kl = 0.; hh = .32 * hl
        if i == 7: kl = PT * .5 * (1 - sm(q7a - .02, q7a + .08, u))      # engelleme: halka yarım diş kaçık durur
        if i == 6: kl = PT * .5
        d['kl'] = kl / PT; HB.location = (3.6 * ac + hh, 0, Z); HB.rotation_euler = (ao + kl, 0, 0); HA.location = (-(2.6 * ac + 4.6 * d['ay']) * (se == 2), 0, Z); HA.rotation_euler = (ao, 0, 0); GB.location = (-4.6 * d['ay'], 0, Z); GB.rotation_euler = (ao, 0, 0)
        BZ.location = (SK * sl - 4.6 * d['ay'], 0, Z); BZ.rotation_euler = (ao + PT / 2, 0, 0); UM.location = (0, 0, Z); UM.rotation_euler = (ao, 0, 0); AM.location = (0, 0, ZL); AM.rotation_euler = (aL[f], 0, 0); CT.location = (SK * sl, 0, Z); VK.rotation_euler = (0, -.16 * (sl if i != 11 else sl * 2.5), 0); TK.location = (24, 0, Z); TK.rotation_euler = (ao, 0, 0)
        for o in (UA, HA):
            for c in o.children: c.hide_render = bool(se == 2 and i != 12)
        for c in HB.children: c.hide_render = i == 5
        gg = d['geri']; GR.location = (1.3, -8.27 - 14 * (1 - gg), Z - 12.75); GR.rotation_euler = (-aL[f] * 20 / 24 + PI / 24, 0, 0)
        if d['kiv'] > 0:
            kx, ky, kz, R_ = (2.6, -4.6, Z + 5, 6.6) if se == 2 else (1.3, -5.4, Z - 7.7, 3)
            for (r1, r2, r3, r4, r5), o in zip(KRG, KVC): q = (r1 + t * 2.6) % 1; a = 2 * PI * r2; o.location = (kx + (r3 - .5) * 9 * q, ky - 5 * q * r4 + R_ * .3 * math.cos(a) * q, kz + (r5 * 11 - 3) * q - 7 * q * q); o.scale = (1 + .8 * (1 - q),) * 3
    HI['Emission Strength'].default_value = 1.6 * d['isi'] if i in (6,) else 0.; CI['Emission Strength'].default_value = 1.8 * d['isi'] if i == 11 and se == 1 else 0.
    if se == 0:
        ti = .05 * math.sin(t * 60); MT0.location = (0, 0, ti); KS0.rotation_euler = (t * 14, 0, 0); VL0.rotation_euler = (t * 14, 0, 0); DS0.location = (-17.9, 0, 16.6); PL0.location = (-16.7, 0, 16.6); yur = 0 if i == 9 else 1; TK0.rotation_euler = (0, -t * 9 * yur, 0); YRD.location = ((t * 46 * yur) % 22 , 0, 0); ped = 0.
        if i in (0,): ped = sm(.02, .10, u) * (1 - sm(.26, .34, u))
        if i == 9: ped = max(sm(q9 + .20, q9 + .26, u) * (1 - sm(q9 + .30, q9 + .36, u)), sm(q9 + .40, q9 + .46, u) * (1 - sm(q9 + .50, q9 + .56, u)))
        pa = -.30 * ped; PD0[0].rotation_euler = (0, -pa, 0); px, pz = -6.6 - 8.8 * math.sin(-pa) + 1.0, 23.4 - 8.8 * math.cos(pa); fx, fz = px + 1.2, pz - .3; AY0.location = (fx, -4.8, fz); AY0.rotation_euler = (0, .75, 0); kol_ayar(BC, (14.6, -4.4, 20.6), (fx + 1.6, -4.8, fz + .9), (-1.2, -.3, 5.2)); vx = 6.2 - 1.8 * d['kol']; VTS.rotation_euler = (0, -.17 * d['kol'], 0); kol_ayar(KL[0], (14.4, -4.8, 30), (vx + .3, -7.2, 29.8), (0, -1.4, -3.0)); kol_ayar(KL[1], (14.4, 4.8, 30), (2.6, 4.6, 31.5), (0, 1.4, -2.4)); KF.rotation_euler = (.04, 0, .06 * math.sin(s * 2)); d['ped'] = ped
    O.kamera(d, .97, d['sars']); bpy.context.view_layer.update(); W = lambda x, y, z: (x, y, Z + z); bx = SK * sl - 4.6 * d['ay']
    ANK.clear(); ANK.update(alt=(-1, -3, ZL), ust=W(-11.6, -1.7, .6), da=W(-6.4, -11, 4), db=W(6.4, -9, 3), bil=W(bx, -8.7, 1), bil2=W(bx, -7.6, 5), cat=W(bx, -4, 9), kol=(-13.2, -1.6, Z + 31), hal=W(3.6 * ac + 2. + .32 * hl, -6., 2.6), kon=W(7.5 * ac + 2.6, -5, 2.4), dis2=W(7.5 * ac + 6.4, -8.8, 3.5), kavA=(-6.4, -3, Z - 12), kavB=(6.4, -3, Z - 9.5), mot=(-26, -4, ZL), tek=(17, -1.7, Z + .3), geri=(1.3, -13, Z - 15), kav=W(0, -7, -9), vk0=(6.2 - 1.8 * d['kol'], -7.2, 30.4), kutu0=(-6, -5, 16), deb0=(-6, -6, 14.5), orta=W(0, -8, 0)); return d
def stilli(d):
    i, s, dd = d['i'], d['s'], D[d['i']]
    return (i == 1 and q1 * dd + 1.2 < s) or (i == 3 and s > 1.5) or (i == 8 and s > 1.5) or (i == 9 and s > q9 * dd + .65) or (i == 11 and 1.2 < s < (q11 - .02) * dd - .3) or (i == 12 and s < 1.9)
if __name__ == '__main__': calistir(kur, stilli, ('set', 'sl', 'hl', 'ac', 'wo', 'wl', 'isi', 'kol', 'geri', 'kl', 'ay'))
