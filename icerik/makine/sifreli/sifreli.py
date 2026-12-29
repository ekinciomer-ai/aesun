"""Makinenin İçinde 16 · Şifreli asma kilit. Kaynak: Wikipedia 'Combination lock' (çentikli diskler + dişli çubuk; çentikler dişlerle hizalanınca açılır; bilinen en eskisi Atina Kerameikos'ta Roma dönemi mezarında bulundu), Packaging Panda '4 Digit Combination Padlock' (dört çark, 10.000 şifre, saniyede bir denemeyle üç saatten biraz az, yay baskısı, 0000 fabrika şifresini ilk gün değiştir), Engineer Fix (10.000 şifre; ayar konumunda halkalar şifre belleğinden ayrılır). Gösterim sadeleştirilmiştir. Kesit y=0 düzleminde, halkalar düşey eksende (x=-5); diş +x yönünde; kamera -y."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ortak3b import *
import ortak3b as O
from gunluk3b import *
from yuzey import *
_AL = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'alt.json')))
def Q(i, b, n=0, v=.5):
    z = [w['a'] for g in _AL for w in g['w'] if T0[i] - .02 <= w['a'] < T0[i + 1] and w['t'].lower().replace('i̇', 'i').startswith(b)]
    if len(z) <= n: print('NOT: kelime yok', i, b); return v
    return (z[n] - T0[i]) / D[i]
SIF = (7, 2, 9, 4); LZ = (31.6, 25.4, 19.2, 13.); LX = -5.; KALK = 5.2; ZT = 10.   # doğru şifre, halka merkezleri, kancanın yükselmesi, tezgâh
q1 = Q(1, 'aslında'); q4 = Q(4, 'kilidi', 0, .55); q5 = Q(5, 'doğru'); q6 = Q(6, 'üçü'); q7 = Q(7, 'alttaki'); q8a = Q(8, 'halka'); q8b = Q(8, 'halka', 1, .6); q8c = Q(8, 'disk', 1, .8)
q10 = Q(10, 'en', 0, -1)
if q10 < 0: q10 = Q(10, 'bilinen', 0, .5)
q11 = Q(11, 'kapatınca')
def tak(u, a, n=3, ar=.09): return max([math.sin(PI * cl((u - a - k * ar) / (ar * .8))) for k in range(n)])       # kısa kısa çekme
def ham(t):
    """set 0 dolap · 1 kesit · 2 tek halka · 3 bavul ve bisiklet · 4 eski mezar · 5 kapalı kilit | r: halkaların rakamı · kl: kancanın kalkışı 0-1 · ck: çekme"""
    i, u, s = seg(t); T = D[i]; d = dict(i=i, u=u, s=s, set=1, r=list(SIF), kl=0., ck=0., kes=1, sars=0., ay=0., don=0., hl=0., yk=0., pat=0., say=0.); F = [float(x) for x in SIF]
    if i == 0: q = sm(.02, .24, u); d.update(set=0, kes=0, r=[F[0] - 3 * (1 - q), F[1] + 2 * (1 - q), F[2] - 4 * (1 - q), F[3] + 3 * (1 - q)], kl=eo(.27, .34, u))
    elif i == 1: d.update(set=0, kes=0 if u < q1 else 1, r=[F[0] + 2, F[1], F[2] - 3, F[3] + 1] if u < q1 else [lerp(a + b, a, sm(q1 + .05, .80, u)) for a, b in zip(F, (2, 1, -3, 1))], kl=0.)
    elif i == 2: d.update(kes=0 if u < .42 else 1, set=5 if u < .42 else 1, r=[1., 8., 3., 6.])
    elif i == 3: d.update(r=[1., 2., 3., 4.])
    elif i == 4: c = tak(u, q4 + .02, 3, .12) if u > q4 else 0.; d.update(r=[1., 8., 3., 6.], ck=c, sars=.09 * c)
    elif i == 5: q = sm(q5 - .30, q5 + .16, u); d.update(set=2, don=-3 * (1 - q), kl=sm(q5 + .24, q5 + .34, u) * .9 if u > q5 else 0.)
    elif i == 6: c = tak(u, q6 + .30, 3, .10) if u > q6 + .3 else 0.; d.update(r=[lerp(1, F[0], sm(.05, .20, u)), lerp(4, F[1], sm(.12, .30, u)), lerp(6, F[2], sm(.2, .38, u)), F[3] + 2.], ck=c, sars=.09 * c)
    elif i == 7: d.update(r=[*F[:3], F[3] + 2. * (1 - sm(.06, .26, u))], kl=eo(q7 + .06, q7 + .16, u))
    elif i == 8: a = sm(q8a + .04, q8a + .20, u); b = 1 - sm(min(.88, q8c + .09), .99, u); d.update(set=2, hl=a * b, yk=3 * sm(q8b, q8b + .16, u), don=0.)
    elif i == 9: v = min(9999., 9999 * sm(.08, .92, u)); d.update(set=5, kes=0, say=v, r=[v / 1000, v / 100 % 1000, v / 10 % 1000, v % 100000])
    elif i == 10: d.update(set=3 if u < q10 - .02 else 4, kes=0, r=[3., 1., 4., 1.])
    elif i == 11: k = sm(q11, q11 + .22, u); d.update(set=5, kes=0, r=[0 + 4 * k, 0 + 7 * k, 0 - 2 * k, 0 + 5 * k] if u >= q11 else [0., 0., 0., 0.], kl=1 - eo(q11 - .14, q11 - .06, u))
    elif i == 12: q = .5 - .5 * math.cos(s * 2 * PI / max(2., T)); d.update(pat=q, kl=0., r=[a + 10 * sm(0, 1, u) * (1 if n % 2 else -1) for n, a in enumerate(F)])
    return d
S = [ham(f / FPS) for f in range(NF)]
def saydam(ad, c, al, em=0., ro=.08):
    m, b = mat(ad, c, 0, ro, .5, em); b.inputs['Alpha'].default_value = al; return m
GOV = mat('kgov', (.02, .16, .50), .2, .26, .8, var=.03)[0]; GOVK = mat('kgovk', (.16, .42, .82), 0, .4, .3)[0]; HLK = mat('halka', (.045, .05, .06), .3, .32, .4)[0]; HLKK = mat('halkak', (.30, .33, .38), .2, .4, .2)[0]; DSK = mat('disk', (.86, .52, .10), .85, .28)[0]; DSKK = mat('diskk', (1, .70, .22), .2, .38, .2)[0]; CUB = mat('cubuk', (.74, .77, .82), 1, .16)[0]; DIS_ = mat('dism', (.90, .04, .03), .1, .3, .6)[0]; YAYT = mat('yayt', (.10, .75, .35), .2, .32, .5)[0]; YZB = mat('yzb', (.97, .97, .95), 0, .4, 0, .35)[0]; YZS = mat('yzs', (1, .72, .08), 0, .4, 0, .5)[0]; CIZG = mat('cizg', (1, .20, .08), 0, .4, 0, .6)[0]
DLP = [mat(f'dlp{k}', c, .2, .38, .4)[0] for k, c in enumerate(((.03, .38, .42), (.85, .40, .06), (.03, .38, .42)))]; DLPK = mat('dlpk', (.02, .16, .19), 0, .6)[0]; BET = mat('bet', (.42, .44, .47), 0, .6, .1, bump=.1, bs=1)[0]; DUVM = mat('duvm', (.62, .66, .66), 0, .8)[0]; GOM = mat('gomlek', (.72, .10, .08), 0, .7, bump=.2, bs=4)[0]; BVL = mat('bavul', (.02, .48, .46), 0, .32, .6)[0]; BVLK = mat('bavulk', (.015, .30, .30), 0, .4, .4)[0]; KDR = mat('kdr', (.86, .30, .03), .2, .28, .9)[0]; TAS = mat('tas', (.42, .36, .28), 0, .85, bump=.5, bs=.7, var=.08)[0]; TAS2 = mat('tas2', (.30, .25, .19), 0, .9, bump=.5, bs=.9)[0]; KUM = mat('kum', (.52, .40, .25), 0, .95, bump=.4, bs=1.5)[0]; BRZ = mat('bronz', (.50, .28, .09), .9, .36, var=.05, bs=2)[0]; BRZ2 = mat('bronz2', (.10, .30, .22), .5, .5)[0]; ALV = saydam('alev', (1, .30, .02), .75, 1.6); AHS = mat('ahs', (.20, .10, .04), 0, .8, bump=.3, bs=3)[0]
def duzelt(o):
    import bmesh; bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
def aci(fark): return fark * 2 * PI / 10
class YarimDisk:
    """kesitteki çentikli disk: y>=0 yarısı; çentik açısı her karede değişir (0 = +x, dişin yönü)"""
    def __init__(s, g, n=180):
        s.n = n; s.a = np.linspace(0, PI, n + 1); V = [(0, 0, 0)] * (4 * (n + 1)); F = []; ix = []
        for k in range(n):
            a, b = 4 * k, 4 * k + 4; F += [(a, a + 1, b + 1, b), (a + 3, b + 3, b + 2, a + 2), (a, b, b + 3, a + 3), (a + 1, a + 2, b + 2, b + 1)]; ix += [0] * 4
        F += [(0, 3, 2, 1), (4 * n, 4 * n + 1, 4 * n + 2, 4 * n + 3)]; ix += [1, 1]; s.k = None; s.o = nesne('ydisk', V, F, [DSK, DSKK], ix, False); s.o.data.polygons.foreach_set('use_smooth', [False] * len(F)); s.kur(1.); duzelt(s.o); ekle(s.o, g)
    def kur(s, c):
        c = (c + PI) % (2 * PI) - PI
        if s.k is not None and abs(s.k - c) < 1e-5: return
        s.k = c; f = np.abs((s.a - c + PI) % (2 * PI) - PI); ri = np.where(f < .33, 5.3, 2.55); z = .75; P_ = np.zeros((s.n + 1, 4, 3), np.float32)
        for j, (r, zz) in enumerate(((ri, z), (np.full_like(ri, 7.1), z), (np.full_like(ri, 7.1), -z), (ri, -z))): P_[:, j, 0] = r * np.cos(s.a); P_[:, j, 1] = r * np.sin(s.a); P_[:, j, 2] = zz
        s.o.data.vertices.foreach_set('co', P_.ravel()); s.o.data.update()
def rakamlar(g, r=8.45, b=3.5, z=0., m=YZB, vur=None):
    q = []
    for n in range(10): a = -PI / 2 + aci(n); y = yazi(str(n), b, (r * math.cos(a), r * math.sin(a), z), g, YZS if n == vur else m, ex=.05); y.rotation_euler = (PI / 2, 0, a + PI / 2); q.append(y)
    return q      # rakam n, halka -n*36° dönünce öne gelir
def kanca(g, z0): return boru('kan', [(LX, 0, z0), (LX, 0, 48)] + [(2 + 7 * math.cos(a), 0, 48 + 7 * math.sin(a)) for a in np.linspace(PI, 0, 25)[1:-1]] + [(9, 0, 48), (9, 0, 36.6)], 2.2, CUB, g)
# ---- KESİT ----
k_ = []
def k(o): k_.append(o); return o
def dol(x0, x1, z0, z1, y=7.6): k(kutu('g', (x0, .06, z0), (x1, y, z1), GOV, 'k', 0)); k(kutu('gk', (x0, 0, z0), (x1, .07, z1), GOVK, 'k', 0))
for q in ((-15, -13.7, 0, 40), (-13.7, 15, 0, 2), (-13.7, -8.4, 2, 9.4), (-1.6, 4.1, 2, 9.4), (-13.7, -7.4, 37.4, 40), (-2.6, 4.1, 37.4, 40), (4.1, 6.6, 2, 40), (11.4, 15, 2, 40), (6.6, 11.4, 2, 31)): dol(*q)
k(kutu('ga', (-14.9, 7.5, .1), (14.9, 8.2, 39.9), GOV, 'k', 0))
KN = kanca('k', 8.6); DL = [kutu('dl', (LX + 1.7, -.95, z - 3.3), (LX + 4.9, .95, z - 1.15), DIS_, 'k', .25) for z in LZ]; KNE = ebeveyn('KANCA', KN, *DL, silx('knt', 8.2, 8.9, 2.9, 0, CUB, 'k', x=LX, y=0, eks='Z')); k_.append(KNE)
YY = k(boru('yay', [(2.0 * math.cos(2 * PI * q / 16), 2.0 * math.sin(2 * PI * q / 16), 6.2 * q / 96) for q in range(97)], .42, YAYT, 'k')); YY.location = (LX, 0, 2.1)
YD = [YarimDisk('k') for _ in LZ]; HK = []
for n, z in enumerate(LZ): h = torna('hk', [(7.1, -2.75), (8.5, -2.75), (8.5, 2.75), (7.1, 2.75)], HLK, 'k', True, HLKK, r=.12); HK.append(ebeveyn('HK', h, YD[n].o)); HK[n].location = (LX, 0, z); k_.append(HK[n])
KES = ebeveyn('KESIT', *k_)
# ---- KAPALI KİLİT ----
def kapali(g):
    b = [kutu('dg', (-15, -7.6, 0), (15, 7.6, 40), GOV, g, 2.2), kutu('dgp', (-12.4, -7.9, 8.4), (2.4, -7.2, 36.2), HLKK, g, .5), kutu('dgi', (3.6, -7.95, 7), (12.6, -7.3, 37), GOVK, g, .8), *[torna('hc', [(2.2, 39.6), (3.4, 39.6), (3.2, 40.7), (2.3, 40.7)], CUB, g, r=.1) for _ in (0, 1)]]; b[3].location.x = LX; b[4].location.x = 9
    b += [ekst('ok', [(2.6, z), (4.4, z + 1.1), (4.4, z - 1.1)], -8.3, -7.8, YZS, g, .05) for z in LZ]; dr = []
    for z in LZ: e = ebeveyn('DR', torna('hd', [(0, -2.75), (8.5, -2.75), (8.5, 2.75), (0, 2.75)], HLK, g, r=.25), *[kutu('tir', (8.3, -.35, -2.5), (8.75, .35, 2.5), HLKK, g, .08) for _ in range(10)], *rakamlar(g)); dr.append(e); e.location = (LX, 0, z); [setattr(o, 'rotation_euler', (0, 0, -PI / 2 + aci(n + .5))) for n, o in enumerate([o for o in e.children if o.name.startswith('tir')])]
    kn = ebeveyn('KN', kanca(g, 34)); return ebeveyn('KPL', *b, *dr, kn), dr, kn
KP, DR, KN2 = kapali('d')
# ---- TEK HALKA ---- (eğik bakış; çentik doğru rakamın hizasında)
def daireN(r, n=100): return [(r * math.cos(a), r * math.sin(a)) for a in np.linspace(0, 2 * PI, n, endpoint=False)]
def diskyap(g):
    n = 180; A = np.linspace(-PI, PI, n, endpoint=False); f = np.abs((A - 0 + PI) % (2 * PI) - PI); ri = np.where(f < .33, 5.3, 2.55); V = []; F = []; ix = []
    for a, r in zip(A, ri):
        for q, z in ((r, .75), (7.0, .75), (7.0, -.75), (r, -.75)): V.append((q * math.cos(a), q * math.sin(a), z))
    for k_x in range(n):
        a, b = 4 * k_x, 4 * ((k_x + 1) % n); F += [(a, a + 1, b + 1, b), (a + 3, b + 3, b + 2, a + 2), (a, b, b + 3, a + 3), (a + 1, a + 2, b + 2, b + 1)]
    o = nesne('tdisk', V, F, [DSK], None, False); duzelt(o); ekle(o, g); return o
b_ = [diskyap('b')] + [kutu('cv', (6.7, -.55, -.75), (7.5, .55, .75), DSK, 'b', .1) for _ in range(10)]
for n, o in enumerate(b_[1:]): o.rotation_euler = (0, 0, aci(n + .5))
BDSK = ebeveyn('BDSK', *b_); hr = [torna('bh', [(7.6, -2.75), (8.9, -2.75), (8.9, 2.75), (7.6, 2.75)], HLK, 'b', r=.15), *rakamlar('b', 8.94, 3.6, 0, vur=None), *[kutu('oy', (7.2, -.85, -2.5), (7.7, .85, 2.5), HLKK, 'b', .1) for _ in range(10)]]
for n, o in enumerate(hr[-10:]): o.rotation_euler = (0, 0, aci(n))
BHLK = ebeveyn('BHLK', *hr); BKN = ebeveyn('BKN', silx('bk', -14, 16, 2.2, 0, CUB, 'b', x=0, eks='Z', n=56), kutu('bd', (1.7, -.95, -3.3), (4.9, .95, -1.15), DIS_, 'b', .25)); SBB = 2.3; BUY = ebeveyn('BUY', BDSK, BHLK, BKN, ekst('bok', [(-1.1, -5.6), (1.1, -5.6), (0, -3.6)], -9.6, -8.8, YZS, 'b', .1)); BUY.scale = (SBB,) * 3; BUY.location = (0, 0, 37)
torna('bsh', [(0, 0), (12, 0), (12, 2), (3.4, 3), (3.4, 8), (0, 8)], HLKK, 'b', r=.3)
# ---- DOLAP ----
kutu('szem', (-120, -120, -1), (120, 40, 0), BET, 'dlp', 0); kutu('sduv', (-120, 38, 0), (120, 40, 120), DUVM, 'dlp', 0); DLX = (-37, -7, 23, 53)
for n, x in enumerate(DLX):
    m = DLP[n % 2]; kutu('dk', (x - 14.8, 12, 2), (x + 14.8, 38, 82), DLPK, 'dlp', .4); kutu('dkp', (x - 14, 11, 3), (x + 14, 12.6, 81), m, 'dlp', .5); [kutu('dkz', (x - 7, 10.7, 70 + 2.6 * j), (x + 7, 11.2, 71.2 + 2.6 * j), DLPK, 'dlp', .1) for j in range(3)]; kutu('dkn', (x - 4, 10.6, 62), (x + 4, 11.2, 66), YZB, 'dlp', .2)
kutu('dus', (-53, 11, 81), (69, 38, 84), DLPK, 'dlp', .4); kutu('sira', (30, -22, 9), (70, -8, 11.4), TEZM := mat('sirm', (.45, .27, .12), 0, .5, .3)[0], 'dlp', .4); [kutu('srb', (x, -20, 0), (x + 2, -10, 9), KOYU, 'dlp', .2) for x in (33, 65)]
LKX, LKY, LKZ, LKS = 9., 6.4, 27., .42; kutu('kopca', (LKX - 5, 9.4, 31.6), (LKX + 7, 11.4, 38), CUB, 'dlp', .4); boru('kop2', [(LKX + .8 + 2.4 * math.cos(a), 9.6 - 5.4 * math.sin(a), 34.4) for a in np.linspace(0, PI, 15)], .75, CUB, 'dlp')
ADM, KF = adam3('adam', GOM); ADM.scale = (3.4,) * 3; ADM.location = (-20, -5, 0); KL = [kol3('adam', GOM, 1.8, 2.3) for _ in range(2)]
# ---- BAVUL ve BİSİKLET ----
v_ = [kutu('bv', (-15, -8, 5), (15, 8, 49), BVL, 'bvl', 3.5), *[kutu('bvr', (x - 1, -8.7, 8), (x + 1, 8.7, 46), BVLK, 'bvl', .5) for x in (-10.5, -5.2, 5.2, 10.5)], kutu('bvs', (-15.4, -.7, 5), (15.4, .7, 49.4), KOYU, 'bvl', .5), boru('bvh', [(-5, 0, 48), (-5, 0, 66), (5, 0, 66), (5, 0, 48)], .8, CUB, 'bvl'), kutu('bvh2', (-6, -1.2, 65), (6, 1.2, 67.6), KOYU, 'bvl', .6), *[silx('bvt', x - 1.2, x + 1.2, 2.6, 2.6, KOYU, 'bvl', y=y, n=32) for x in (-11, 11) for y in (-5, 5)], boru('bvk', [(3.4 * math.cos(a) - .4, -9 - 3.2 * math.sin(a), 36.4) for a in np.linspace(0, PI, 13)], .7, CUB, 'bvl')]; BVE = ebeveyn('BAVUL', *v_); BVE.location = (-13, -6, 0); BVE.rotation_euler = (0, 0, .12)
def halka_(r, c, m, tel, g, n=64): return boru('hl', [(c[0] + r * math.cos(a), c[1], c[2] + r * math.sin(a)) for a in np.linspace(0, 2 * PI, n, endpoint=False)], tel, m, g, True)
for x in (22, 66): halka_(15.5, (x, 16, 17), LASTIK, 1.5, 'bvl'); halka_(13.8, (x, 16, 17), CUB, .6, 'bvl'); silx('gb', 14, 18, 1.5, 17, CUB, 'bvl', x=x, eks='Y'); [boru('jt', [(x, 16, 17), (x + 13.6 * math.cos(a), 16, 17 + 13.6 * math.sin(a))], .12, CUB, 'bvl') for a in np.arange(18) * PI / 9]
[boru('kd', [p, q], 1.1, KDR, 'bvl') for p, q in (((22, 16, 17), (29, 16, 44)), ((28, 16, 40), (46, 16, 17)), ((28, 16, 40), (52, 16, 40)), ((46, 16, 17), (53, 16, 44)), ((66, 16, 17), (52, 16, 40)), ((66, 16, 17), (46, 16, 17)))]; boru('gdn', [(29, 16, 44), (29.6, 16, 49), (25, 16, 51), (24, 13, 51)], .8, KOYU, 'bvl'); elips(KOYU, 'bvl', (5, 2.4, 1.3), (54, 16, 46), 24)
boru('kbl', [(9 + 9 * math.cos(a) + 13, 12.6 + 1.4 * math.sin(a * 2), 9 + 8 * math.sin(a)) for a in np.linspace(0, 2 * PI, 60)], 1.0, KRMZ, 'bvl', True)
KP2, DR2, KN3 = kapali('bvl'); KP3, DR3, KN4 = kapali('bvl')
# ---- ESKİ MEZAR ----
kutu('mzz', (-120, -120, -2), (120, 60, 0), KUM, 'mzr', 0); rg = np.random.default_rng(11)
for b in range(9):
    x = -90 + (b % 2) * 9
    while x < 90: w = 17 + 7 * rg.random(); kutu('ts', (x, 40 + rg.random() * 1.5, b * 11 + .2), (x + w - .5, 60, b * 11 + 10.6), TAS if rg.random() < .6 else TAS2, 'mzr', .9); x += w
kutu('khd', (-30, 2, 0), (30, 26, 12), TAS, 'mzr', 1.2); kutu('khd2', (-33, 0, 12), (33, 28, 15), TAS2, 'mzr', .8)
KT = ebeveyn('KUTU', kutu('kt', (-15, 0, 0), (15, 16, 15), BRZ, 'mzr', .8), kutu('ktk', (-16, -.8, 15), (16, 16.8, 18.4), BRZ, 'mzr', 1.), *[kutu('ktb', (x - 1.2, -.7, 0), (x + 1.2, .4, 15), BRZ2, 'mzr', .3) for x in (-13.4, 13.4)]); KT.location = (0, 5, 15); KDL = []
for x in (-7.6, 0, 7.6):
    q = [torna('kd', [(0, 0), (3.2, 0), (3.2, .7), (2.7, 1.1), (0, 1.1)], BRZ2, 'mzr', r=.15, n=56), torna('kdo', [(0, 1), (1.1, 1), (.8, 2.2), (0, 2.2)], BRZ, 'mzr', r=.2, n=32), kutu('kdi', (-.3, .6, 1.0), (.3, 2.9, 1.5), YZS, 'mzr', .08)] + [kutu('kdt', (-.18, 2.3, 1.02), (.18, 2.9, 1.25), BRZ, 'mzr', .03) for _ in range(12)]
    for n, o in enumerate(q[3:]): o.rotation_euler = (0, 0, n * PI / 6)
    e = ebeveyn('KD', *q); e.rotation_euler = (PI / 2, 0, 0); e.location = (x, 4.6, 23); KDL.append(e)
MSL = []
for x in (-21, 21): silx('ms', 0, 38, 1.3, 0, AHS, 'mzr', x=x, y=30, eks='Z'); torna('msk', [(0, 36), (2.2, 36), (3.4, 41), (2.6, 41), (0, 38)], BRZ2, 'mzr', r=.2).location = (x, 30, 0); a = ebeveyn('AL', torna('al', [(0, 0), (2.4, 2), (2.2, 5), (.8, 10), (0, 13)], ALV, 'mzr', r=.6, n=28)); a.location = (x, 30, 40); MSL.append(a)
[elips(TAS2, 'mzr', (3 + 2 * rg.random(), 3, 2), (x, y, .4), 16) for x, y in ((-44, 4), (-39, -8), (42, -4), (47, 8), (-20, -14))]; torna('amf', [(0, 0), (2.6, 0), (6.4, 9), (5.6, 15), (2.6, 19), (3.4, 22), (2.4, 22), (1.6, 19), (0, 17)], mat('kiremit', (.50, .19, .08), 0, .7, bump=.15, bs=2)[0], 'mzr', r=.5).location = (-42, 18, 0)
KEL = kol3('el', GOM, 2.2, 3.0)
kutu('sehp', (-24, -14, ZT - 3), (24, 16, ZT - .2), KOYU, 'sehpa', .6); [kutu('shb', (x - 1.6, 0, 0), (x + 1.6, 5, ZT - 3), KOYU, 'sehpa', .3) for x in (-19, 19)]
isik3('dlp', (-34, -80, 80), (0, 6, 34), 40, 50000); isik3('dlp', (50, -60, 60), (6, 6, 34), 36, 26000, (.86, .93, 1)); isik3('bvl', (-30, -80, 74), (0, 6, 28), 40, 44000); isik3('bvl', (54, -60, 60), (20, 10, 28), 36, 20000, (.85, .92, 1)); isik3('mzr', (-20, 14, 50), (0, 14, 22), 6, 6500, (1, .62, .28)); isik3('mzr', (22, 0, 52), (0, 8, 22), 8, 6500, (1, .66, .34)); isik3('mzr', (0, -70, 60), (0, 10, 26), 40, 4500, (.75, .82, 1)); isik3('k', (6, -56, ZT + 50), (0, 0, ZT + 22), 26, 11000); isik3('b', (10, -60, 84), (0, 0, 40), 28, 20000)
ortam(); yuzey_uygula(haric=('zemin', 'duvar', 'ten', 'sac', 'beyaz', 'cizgi', 'bet', 'duvm', 'kum', 'yzb', 'yzs', 'alev'))
KAM[:] = [(0, 0, .40, (16, -74, 40), (-1, 4, 28), (14, -80, 40), (-3, 4, 28), 46, 46, 11), (0, .40, 1, (14, -80, 40), (-3, 4, 28), (10, -102, 46), (-6, 6, 31), 46, 46, 12), (1, 0, q1, (12, -90, 42), (-3, 6, 30), (16, -66, 36), (5, 6, 27), 46, 46, 12), (1, q1, 1, (15, -58, 32), (7, 6, 25), (11, -46, 29), (8.6, 6, 23.5), 46, 44, 11),
 (2, 0, .42, (-44, -122, ZT + 50), (0, 0, ZT + 25), (-26, -118, ZT + 40), (0, 0, ZT + 26), 46, 46, 12), (2, .42, 1, (-18, -122, ZT + 40), (0, 0, ZT + 26), (0, -114, ZT + 34), (0, 0, ZT + 26), 46, 46, 12), (3, 0, 1, (6, -120, ZT + 36), (0, 0, ZT + 26), (12, -112, ZT + 34), (0, 0, ZT + 26), 46, 46, 12),
 (4, 0, .46, (12, -104, ZT + 40), (-1, 0, ZT + 26), (10, -72, ZT + 34), (-2, 0, ZT + 24), 46, 46, 11), (4, .46, 1, (10, -72, ZT + 34), (-2, 0, ZT + 24), (9, -58, ZT + 31), (-2, 0, ZT + 22.5), 46, 46, 10), (5, 0, 1, (26, -96, 88), (0, 0, 37), (12, -84, 88), (0, 0, 38), 46, 44, 12),
 (6, 0, 1, (-12, -112, ZT + 38), (0, 0, ZT + 25), (10, -92, ZT + 35), (0, 0, ZT + 25), 46, 46, 12), (7, 0, 1, (12, -100, ZT + 32), (0, 0, ZT + 27), (4, -110, ZT + 36), (0, 0, ZT + 29), 46, 46, 12), (8, 0, 1, (-18, -106, 86), (0, 0, 42), (8, -98, 80), (0, 0, 43), 46, 46, 12), (9, 0, 1, (18, -100, ZT + 32), (0, 0, ZT + 26), (-8, -78, ZT + 26), (-2, 0, ZT + 23), 46, 46, 11),
 (10, 0, q10 - .02, (-22, -92, 46), (-12, 0, 32), (18, -84, 34), (17, 6, 20), 46, 46, 12), (10, q10 - .02, 1, (-20, -112, 52), (0, 8, 28), (6, -92, 42), (0, 8, 27), 46, 45, 11), (11, 0, 1, (-16, -104, ZT + 36), (0, 0, ZT + 28), (6, -90, ZT + 32), (0, 0, ZT + 26), 46, 46, 12), (12, 0, 1, (-30, -118, ZT + 46), (0, 0, ZT + 26), (24, -112, ZT + 36), (0, 0, ZT + 26), 46, 46, 12)]
def cevir(dr, r):
    for e, v in zip(dr, r): e.rotation_euler = (0, 0, -aci(v))
def kur(f):
    d = S[f]; i, u, s = d['i'], d['u'], d['s']; se = d['set']; t = f / FPS; kes = se == 1 or (se == 0 and d['kes']); dis = se == 5 or (se == 0 and not d['kes']); el = i in (4, 6) and d['ck'] >= 0 and u > (q4 - .10 if i == 4 else q6 + .14)
    for g, v in dict(ortam=se in (1, 2, 3, 5), dlp=se == 0, adam=se == 0, k=kes, d=dis, b=se == 2, bvl=se == 3, mzr=se == 4, sehpa=se in (1, 5), el=(se == 1 and el) or (se == 5 and i == 11 and u > q11 - .30)).items(): grup(g, bool(v))
    yer, ol = ((LKX, LKY, LKZ - 14), LKS) if se == 0 else ((0, 0, ZT), 1.); kz = KALK * d['kl'] + .32 * d['ck']; yer = (yer[0], yer[1], yer[2] - (kz * ol if se == 0 else 0)); KES.location = KP.location = yer; KES.scale = KP.scale = (ol,) * 3
    if kes:
        KNE.location = (0, 0, kz + 14 * d['pat']); YY.scale = (1, 1, (6.1 + min(kz, 4.6)) / 6.6)
        for n, y in enumerate(YD): y.kur(-aci(d['r'][n] - SIF[n]) if se != 1 or True else 0); HK[n].location = (LX - 0 * d['pat'], -9 * d['pat'], LZ[n])
    if dis: r = d['r']; r = [math.floor(v) + sm(.75, 1., v - math.floor(v)) for v in r] if i == 9 else r; cevir(DR, r); KN2.location = (0, 0, kz)
    if se == 0:
        w = ADM.location; m = Vector(yer) + Vector((LX * ol - 1.5, -3.4 - 1.2, 0)); b_ = sm(.24, .30, u) if i == 0 else 0.; ADM.rotation_euler = (0, 0, .95); KF.rotation_euler = (.10, 0, .10 + .1 * math.sin(s * 2)); h1 = m + Vector((-2.6, -1.6, 22 * ol + 1.2 * math.sin(s * 11) * (i == 0 and u < .26))) ; h2 = w + Vector((11, -8, 15 + 1. * math.sin(s * 2)))
        kol_ayar(KL[0], w + Vector((-4.4, -6.5, 17.5)), h2, (0, -3, -3)); kol_ayar(KL[1], w + Vector((4.6, 5.5, 18.5)), h1, (0, -5, -4))
        if b_: h1 += Vector((-3 * b_, -2 * b_, 5 * b_)); KL[1][1].location = h1; kol_ayar(KL[1], w + Vector((4.6, 5.5, 18.5)), h1, (0, -5, -4))
    if se == 2:
        BHLK.rotation_euler = BDSK.rotation_euler = (0, 0, 0); a = aci(d['don']); mr = Matrix.Rotation(-PI / 2 + aci(0) - a, 4, 'Z'); BUY.rotation_euler = (0, 0, 0); BKN.rotation_euler = (0, 0, -PI / 2); BDSK.rotation_euler = (0, 0, -PI / 2 - a); BHLK.rotation_euler = (0, 0, -aci(SIF[0]) - a - aci(d['yk'])); BHLK.location = (0, 0, 7.4 * d['hl']); BKN.location = (0, 0, KALK * d['kl'])
    if se == 3:
        KP2.location = (-14.4, -18.6, 20.6); KP2.scale = (.40,) * 3; KP3.location = (21, 9.4, 2.6); KP3.scale = (.30,) * 3; cevir(DR2, [3, 1, 4, 1]); cevir(DR3, [8, 0, 5, 2]); KP2.rotation_euler = (0, 0, .12)
    if se == 4:
        for n, e in enumerate(KDL): e.rotation_euler = (PI / 2, (-1) ** n * (.6 + .9 * s * (n + 1) * .4), 0)
        for n, a in enumerate(MSL): fl = 1 + .14 * math.sin(t * 31 + n * 2) + .09 * math.sin(t * 53 + n); a.scale = (1.1, 1.1, fl)
    if GRY.get('el'):
        if i == 11: g = sm(q11 - .30, q11 - .16, u); c = sm(q11 - .04, q11 + .03, u); p = Vector((2, -4, ZT + 60 + 16 * (1 - g) - (KALK * (1 - d['kl'])))).lerp(Vector((LX - 7.5 + 1.6 * math.sin(s * 9), -10, ZT + 13 + 18 * abs(math.sin((u - q11) * 9)))), c); kol_ayar(KEL, (-44, -20, ZT + 36), p, (0, -4, 6))
        else: g = eo(q4 - .10, q4, u) if i == 4 else eo(q6 + .14, q6 + .28, u); p = Vector((2, -1.5, ZT + 56.6 + .32 * d['ck'])) + Vector((0, 0, 24 * (1 - g))); kol_ayar(KEL, (40, -18, ZT + 96), p, (0, 0, 4))
    O.kamera(d, .97, d['sars']); bpy.context.view_layer.update(); K_ = (KES if kes else KP).matrix_world; W = lambda x, z, y=-.3: tuple(K_ @ Vector((x, y, z))); B_ = BUY.matrix_world; V = lambda x, y, z: tuple(B_ @ Vector((x, y, z))); ud = -PI / 2 - aci(d['don'])
    ANK.clear(); ANK.update(halka=W(LX - 7.8, LZ[2]), disk=W(LX - 4.8, LZ[1]), cubuk=W(LX, 35), dis=W(LX + 4.2, LZ[0] - 2.2 + kz), dis2=W(LX + 4.2, LZ[1] - 2.2 + kz), dolu=W(LX + 5., LZ[1]), yay=W(LX - 1.6, 4.6), tutan=W(LX + 5., LZ[3]), kanca=W(9, 48 + kz), kisa=W(9, 38 + kz), onra=tuple(KP.matrix_world @ Vector((LX, -8.6, LZ[0]))), govde=W(12, 20), cen=V(4.2 * math.cos(ud), 4.2 * math.sin(ud), .8), bdis=V(0, -4.2, -1.4 + KALK * d['kl']), bdisk=V(3.6, -6.2, 0), bhalka=V(-8.4, -3, 1 + 7.4 * d['hl']), eski=(0, 3, 23), bavul=(-14, -18, 30), bis=(22, 7, 9), kilit=W(0, 20, -8), r0=W(LX + 8.4, LZ[0]), r1=W(LX + 8.4, LZ[1]), r2=W(LX + 8.4, LZ[2]), r3=W(LX + 8.4, LZ[3]))
    for n in range(4): d[f'd{n}'] = (round(d['r'][n]) if i != 9 else int(d['say'] // 10 ** (3 - n))) % 10; d[f'o{n}'] = float(abs(d['r'][n] - SIF[n]) < .12)
    return d
def stilli(d):
    i, s, dd = d['i'], d['s'], D[d['i']]
    return (i == 3 and s > 1.5) or (i == 5 and 1.2 < s < (q5 - .02) * dd) or (i == 6 and s > 1.4) or (i == 8 and s > 1.4) or (i == 9 and s > 1.4) or (i == 10 and s > q10 * dd + .8) or (i == 12 and s < 1.9)
if __name__ == '__main__': calistir(kur, stilli, ('set', 'kl', 'ck', 'say', 'don', 'hl', 'yk', 'd0', 'd1', 'd2', 'd3', 'o0', 'o1', 'o2', 'o3'))
