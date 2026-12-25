"""Makinenin İçinde 8 · Mekanik su sayacı (kuru kadranlı, mıknatıslı). Kaynak: WaterWorld 'Understanding Water Service Entries & Water Meters' (çark, mıknatısla kayıt bölümüne aktarım), EPA WaterSense 'Fix a Leak Week' (damlayan musluk >3.000 galon/yıl ≈ 11.356 L; iki saatlik sayaç denemesi), ASKİ don uyarısı (ateş ve sıcak su yasak, vanayı kapat). Ölçüler temsilî. Kamera -y, z yukarı; sayacın yerel sıfırı çark düzlemi."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ortak3b import *
import ortak3b as O
from gunluk3b import *
from yuzey import *
Z = 17.; MX, MY, MZ, MS_ = 40., 9., 25., .52          # evdeki sayacın yeri ve ölçeği
def ham(t):
    """set 0 mutfak · 1 kesit · 2 küpler · 3 bir metreküp · 4 don | hiz: çark dönüşü (tur/sn) · akis: su akıyor mu · V: litre"""
    i, u, s = seg(t); d = dict(i=i, u=u, s=s, set=1, kap=0., hiz=.55, akis=1., mus=0., dam=0., top=0., yer=0., sars=0., alev=0., vana=0., kup=0., V=12345.)
    if i == 0: d.update(set=0, kap=1., mus=sm(.06, .16, u), hiz=.6)
    elif i == 1: d.update(set=0, kap=1., yer=1., mus=1., hiz=.6)
    elif i == 2: d.update(kap=1. if u < .42 else 0.)
    elif i == 4: d.update(hiz=lerp(.35, 1.1, sm(.45, .75, u)))
    elif i == 5: d.update(hiz=.4)
    elif i == 6: d.update(hiz=.45)
    elif i == 7: d.update(hiz=1.0)
    elif i == 8: d.update(set=1 if u < .60 else 3, hiz=.6)
    elif i == 9: d.update(set=0 if u < .44 else 2, kap=1., dam=1., hiz=0., kup=cl((u - .46) / .42), sars=0.)
    elif i == 10: d.update(set=0, kap=1., hiz=0., yer=2., dam=0.)
    elif i == 11: d.update(set=4, kap=1., hiz=0., alev=sm(.06, .20, u) * (1 - sm(.52, .60, u)), vana=sm(.66, .84, u))
    elif i == 12: d.update(hiz=.7)
    return d
S = [ham(f / FPS) for f in range(NF)]
_a = 0.; _v = 12340.
for d in S: _a += d['hiz'] / FPS; _v += d['hiz'] * (.9 if d['i'] != 7 else 2.6) / FPS; d['tur'] = _a; d['V'] = _v
def saydam(ad, c, al, em=0.):
    m, b = mat(ad, c, 0, .08, .5, em); b.inputs['Alpha'].default_value = al; return m
SU = saydam('su', (.05, .42, .95), .36); SUK = saydam('suk', (.04, .36, .92), .78); AKSU = saydam('aksu', (.10, .48, 1.), .85, .35); BUZ = saydam('buz', (.42, .74, 1.), .42)
MAVI = mat('mavi', (.01, .16, .55), 0, .32, .6)[0]; KIRM = mat('miknatis', (.78, .03, .02), .1, .35, .5)[0]; MIKM = mat('miknatism', (.02, .16, .80), .1, .35, .5)[0]; KRG = mat('kadran', (.90, .90, .87), 0, .45)[0]
SIY = mat('siyah', (.012, .012, .015), 0, .4, .4)[0]; TURK = mat('turkuaz', (.02, .50, .52), 0, .35, .5)[0]; GOM = mat('gomlek', (.80, .36, .05), 0, .7, bump=.2, bs=4)[0]; TANE = mat('tane', (.55, .85, 1), 0, .3, 0, 2.6)[0]
FAY = mat('fayans', (.62, .74, .76), 0, .22, .5)[0]; DERZ = mat('derz', (.34, .40, .42), 0, .8)[0]; DOLAP = mat('dolap', (.10, .26, .30), 0, .45, .2)[0]; TEZ = mat('tezgah', (.62, .50, .36), 0, .35, .3, bump=.1, bs=4, var=.1)[0]; PRK = mat('parke', (.36, .20, .09), 0, .45, .2, bump=.15, bs=2, var=.12, aniso=(.3, 4, 4))[0]
KAR = mat('kar', (.86, .91, .97), 0, .8, bump=.5, bs=.5)[0]; TUGLA = mat('tugla', (.42, .15, .08), 0, .8, bump=.4, bs=3)[0]; ALEV = saydam('alev', (1, .16, .0), .62, .9); ALEV2 = mat('alev2', (1, .55, .02), 0, .5, 0, 1.2)[0]
def priz(ad, p, z0, z1, m, g, bev=.05):
    N = len(p); V = [(a, b, z) for z in (z0, z1) for a, b in p]; F = [tuple(range(N))[::-1], tuple(range(N, 2 * N))] + [(j, (j + 1) % N, (j + 1) % N + N, j + N) for j in range(N)]
    o = nesne(ad, V, F, [m], None, False); ekle(o, g); w = o.modifiers.new('b', 'BEVEL'); w.width = bev; w.segments = 2; w.limit_method = 'ANGLE'; w.angle_limit = .6; o.data.shade_smooth(); w.harden_normals = True; return o
def altigen(ad, x0, x1, m, g, r=4.9):
    pts = [(r * math.cos(PI / 3 * k), r * math.sin(PI / 3 * k)) for k in range(6)]; V = [(x, y, z) for x in (x0, x1) for y, z in pts]
    F = [tuple(range(6)), tuple(range(11, 5, -1))] + [(j, j + 6, (j + 1) % 6 + 6, (j + 1) % 6) for j in range(6)]; o = nesne(ad, V, F, [m], None, False); ekle(o, g)
    import bmesh; bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); w = o.modifiers.new('b', 'BEVEL'); w.width = .2; w.segments = 4; w.limit_method = 'ANGLE'; o.data.shade_smooth(); w.harden_normals = True; o.location.z = -1.2; return o
# ---- KESİT ----
k_ = [torna('govde', [(0, -7), (8.6, -7), (10.6, -5), (10.6, 4.6), (11.6, 5.2), (11.6, 7), (9.2, 7), (9.2, -4.2), (7.8, -5.4), (0, -5.4)], PIRINC, 'k', True, r=.35)]
k_ += [yarimboru('boru1', [(-26, -1.2), (-10.2, -1.2)], 2.3, 3.3, PIRINC, 'k'), yarimboru('boru2', [(10.2, -1.2), (26, -1.2)], 2.3, 3.3, PIRINC, 'k'), yarimboru('su1', [(-26, -1.2), (-9.2, -1.2)], 0, 2.25, SU, 'k', kesm=SU), yarimboru('su2', [(9.2, -1.2), (26, -1.2)], 0, 2.25, SU, 'k', kesm=SU)]
k_ += [altigen('som', -20, -14.5, CELIK, 'k'), altigen('som', 14.5, 20, CELIK, 'k'), *[silx('bilezik', x - .7, x + .7, 3.9, -1.2, PIRINC, 'k') for x in (-13.2, 13.2)]]
k_.append(torna('hazne', [(0, -5.3), (7.7, -5.3), (9.1, -4.1), (9.1, 1.35), (0, 1.35)], SU, 'k', True, SU, r=.1))
CARK = [silx('gob', -3.8, 1.2, 1.5, 0, TURK, 'k', x=0, eks='Z')]
for k in range(8):
    o = kutu('kanat', (1.2, -.24, -3.4), (6.8, .24, .8), TURK if k else SARI, 'k', .1); o.rotation_euler = (0, 0, 2 * PI * k / 8); CARK.append(o)
CARK += [silx('taban', -3.8, -3.4, 6.9, 0, TURK, 'k', x=0, eks='Z', n=96), silx('mil', -5.2, 1.6, .42, 0, KROM, 'k', x=0, eks='Z')]
def mikn(z0, z1, r=3.5, faz=0.):
    q = []
    for k in range(4): a0 = k * PI / 2 + faz; q.append(priz('mikn', [(.0, .0)] + [(r * math.cos(a), r * math.sin(a)) for a in np.linspace(a0, a0 + PI / 2, 16)], z0, z1, KIRM if k % 2 else MIKM, 'k', .06))
    return q
CARK += mikn(1.45, 2.55); CARK = ebeveyn('CARK', *CARK); k_.append(CARK)
k_ += [torna('plaka', [(0, 2.8), (9.1, 2.8), (9.1, 3.5), (0, 3.5)], CELIK, 'k', True, r=.08), torna('conta', [(8.2, 3.5), (9.1, 3.5), (9.1, 4.1), (8.2, 4.1)], CONTA, 'k', True, r=.1)]
UST_ = ebeveyn('USTM', *mikn(3.75, 4.85, 3.5), silx('mil2', 4.6, 6.4, .3, 0, KROM, 'k', x=0, eks='Z')); k_.append(UST_)
def disli(ek, r, n, z0, z1, m, faz=0):
    p = []
    for k in range(n):
        for q, rr in ((-.30, r - .42), (-.16, r + .12), (.16, r + .12), (.30, r - .42)): a = 2 * PI * (k + q + faz) / n; p.append((rr * math.cos(a), rr * math.sin(a)))
    ek.append(priz('disli', p, z0, z1, m, 'k'))
def eksen(x, y, *dl, z0=5., z1=8.):
    q = [silx('dmil', z0, z1, .26, 0, KROM, 'k', x=0, eks='Z')]
    for a in dl: disli(q, *a)
    if dl and dl[0][0] > 2: q.append(silx('isaret', dl[0][3] - .02, dl[0][3] + .12, .42, 0, SARI, 'k', x=dl[0][0] * .62, eks='Z', n=20))
    e = ebeveyn('EKS', *q); e.location = (x, y, 0); return e
D0 = eksen(0, 0, (1.2, 10, 5.3, 6.0, PIRINC)); D1 = eksen(-4.1, .3, (3.05, 26, 5.3, 6.0, PIRINC, .3), (1.1, 10, 6.5, 7.1, CELIK)); D2 = eksen(-.65, 2.2, (2.9, 24, 6.5, 7.1, CELIK, .2)); D3 = eksen(4.6, .4, (2.6, 22, 6.5, 7.1, PIRINC, .1)); k_ += [D0, D1, D2, D3]
k_.append(torna('kutu', [(9.2, 7.05), (10.4, 7.05), (10.4, 14.6), (9.6, 15.4), (8.2, 15.4), (8.2, 14.7), (9.2, 14.2)], MAVI, 'k', True, r=.25)); CAMM = cam_malz('cam', al=.13); k_.append(torna('camk', [(0, 14.75), (8.9, 14.75), (8.9, 15.2), (0, 15.2)], CAMM, 'k', True, CAMM, r=.05))
DR = []; ZD, RD = 10.9, 2.85
for k in range(6):
    x = -6.5 + k * 2.6; q = [silx('davul', -1.2, 1.2, RD, 0, SIY if k < 3 else KIRM, 'k', y=0, n=80)]
    for n in range(10):
        a = 2 * PI * n / 10; y_ = yazi(str(n), 1.9, (0, -(RD + .01) * math.cos(a), (RD + .01) * math.sin(a)), 'k', KRG, ex=.02); y_.rotation_euler = (PI / 2 - a, 0, 0); q.append(y_)
    e = ebeveyn('DR', *q); e.location = (x, .3, ZD); DR.append(e); k_.append(e)
k_.append(silx('rmil', -8.4, 8.4, .4, ZD, KROM, 'k', y=.3)); KES = ebeveyn('KESIT', *k_); KES.location = (0, 0, Z)
for x in (-23, 23): kutu('ayak', (x - 2.2, -1, 0), (x + 2.2, 5, Z - 4.4), KOYU, 'ayak', .4)
TN = [kure(f'tn{k}', .32, TANE, 'tane', 12) for k in range(54)]; rg = np.random.default_rng(4); TF = [(rg.random(), rg.random(), rg.random(), k % 2) for k in range(54)]
# ---- DIŞ GÖRÜNÜŞ (kapalı sayaç) ----
d_ = [torna('dgov', [(0, -7), (8.6, -7), (10.6, -5), (10.6, 4.6), (11.6, 5.2), (11.6, 7), (0, 7)], PIRINC, 'd', r=.35), torna('dkut', [(0, 7.05), (10.4, 7.05), (10.4, 14.6), (9.6, 15.4), (8.6, 15.4), (8.6, 14.6), (0, 14.6)], MAVI, 'd', r=.2), torna('dkad', [(0, 14.5), (8.55, 14.5), (8.55, 14.75), (0, 14.75)], KRG, 'd', r=0), silx('dbo', -26, 26, 3.3, -1.2, PIRINC, 'd'), altigen('dso', -20, -14.5, CELIK, 'd'), altigen('dso', 14.5, 20, CELIK, 'd')]
d_ += [silx('dbi', x - .7, x + .7, 3.9, -1.2, PIRINC, 'd') for x in (-13.2, 13.2)]
DY = [[], []]
for k in range(6):
    x = -5.5 + k * 2.2; d_.append(kutu('dpen', (x - 1.0, .4, 14.7), (x + 1.0, 3.8, 14.95), SIY if k < 3 else KIRM, 'd', .05))
    for n, V_ in enumerate(('012345', '012352')):
        y_ = yazi(V_[k], 2.7, (x, 2.1, 14.97), 'd', KRG, ex=.03); y_.rotation_euler = (0, 0, 0); d_.append(y_); DY[n].append(y_)
YLD = priz('yildiz', [((1.5 if j % 2 else .55) * math.cos(j * PI / 6), (1.5 if j % 2 else .55) * math.sin(j * PI / 6)) for j in range(12)], 14.75, 14.95, KIRM, 'd', .02); YLD.location = (0, -3.2, 0); d_.append(YLD); d_ += [yazi('m³', 1.7, (-6.6, -1.6, 14.76), 'd', SIY, ex=.02)]; d_[-1].rotation_euler = (0, 0, 0)
DIS = ebeveyn('DIS', *d_)
# ---- MUTFAK ----
kutu('mzem', (-90, -90, -1), (110, 24, 0), PRK, 'mut', 0); kutu('mduv', (-90, 22, 0), (110, 24, 110), DERZ, 'mut', 0)
for a in range(-7, 9):
    for b in range(0, 8): kutu('fay', (a * 9 + .25, 21.5, b * 9 + .25), (a * 9 + 8.75, 22.2, b * 9 + 8.75), FAY, 'mut', .25)
kutu('dol', (-8, 3, 0), (27, 21, 18.5), DOLAP, 'mut', .4); [kutu('dkp', (x, 2.2, 1.5), (x + 16.4, 3.2, 17.6), DOLAP, 'mut', .35) for x in (-7.4, 10)]; [boru('dkl', [(x, 1.6, 10), (x, 1.6, 14.5)], .3, KROM, 'mut') for x in (7.6, 11.6)]
kutu('tz1', (-9, 1.4, 18.5), (0, 21.5, 20), TEZ, 'mut', .3); kutu('tz2', (20, 1.4, 18.5), (28, 21.5, 20), TEZ, 'mut', .3); kutu('tz3', (0, 1.4, 18.5), (20, 4, 20), TEZ, 'mut', .3); kutu('tz4', (0, 17.6, 18.5), (20, 21.5, 20), TEZ, 'mut', .3); kutu('evye', (0, 4, 14.5), (20, 17.6, 15.2), CELIK, 'mut', .2); kutu('evy2', (-.2, 17, 15), (20.2, 17.8, 20.3), CELIK, 'mut', .1); kutu('evy3', (-.3, 4, 15), (.3, 17.6, 20.3), CELIK, 'mut', .1); kutu('evy4', (19.7, 4, 15), (20.3, 17.6, 20.3), CELIK, 'mut', .1); kutu('evy5', (0, 3.7, 19.8), (20, 4.4, 20.35), CELIK, 'mut', .1)
boru('mus', [(10, 18.6, 20), (10, 18.6, 30), *[(10, 18.6 - 4 + 4 * math.cos(a), 30 + 4 * math.sin(a)) for a in np.linspace(0, PI, 12)], (10, 10.6, 28)], .95, KROM, 'mut'); silx('musd', 20, 21.2, 1.7, 0, KROM, 'mut', x=10, y=18.6, eks='Z'); silx('musa', 27.2, 28.4, 1.15, 0, KROM, 'mut', x=10, y=10.6, eks='Z')
MKL = ebeveyn('MKL', boru('mkl', [(0, 0, 0), (-4.6, -1.4, 1.2)], .55, KROM, 'mut'), elips(SARI, 'mut', (.95, .8, .8), (-4.9, -1.5, 1.3), 20)); MKL.location = (9.4, 18.6, 25)
AKN = silx('aksu', 15.2, 27.3, .85, 0, AKSU, 'aksu', x=10, y=10.6, eks='Z'); AKG = torna('goll', [(0, 0), (4.6, 0), (4.2, .22), (0, .22)], AKSU, 'aksu', r=0); AKG.location = (10, 10.6, 15.2)
DML = [kure(f'dml{k}', .75, AKSU, 'damla', 24) for k in range(3)]
boru('mbo', [(MX - 26 * MS_, MY, MZ - 1.2 * MS_), (MX - 22, MY + 2, MZ - .6), (MX - 22, 20.6, MZ - .6)], 3.3 * MS_ * .8, PIRINC, 'mut'); boru('mbo2', [(MX + 26 * MS_, MY, MZ - .6), (MX + 17, MY, MZ - .6), (MX + 17, MY, 0)], 3.3 * MS_ * .8, PIRINC, 'mut'); kutu('nis', (MX - 17, 20.4, MZ - 14), (MX + 20, 21.6, MZ + 20), BEYAZP, 'mut', .4)
[boru('kel', [(MX + x, MY, MZ - 2.4), (MX + x, 21, MZ - 2.4)], .5, CELIK, 'mut') for x in (-10.6, 10.6)]
kutu('raf', (-9, 14, 46), (28, 21.5, 47.4), TEZ, 'mut', .3); [silx('bar', 47.4, 47.4 + h, r, 0, m, 'mut', x=x, y=17.5, eks='Z') for x, h, r, m in ((-4, 6, 2, KIRM), (2, 8, 2.3, TURK), (9, 5, 1.8, SARI), (15, 7, 2.1, BEYAZP), (22, 9, 2.0, DOLAP))]
ADM, KFM = adam3('adam', GOM); ADM.scale = (3.1,) * 3; KL = [kol3('adam', GOM, 1.7, 2.3) for _ in range(2)]
# ---- KÜPLER (11 m³) ----
AK_ = 11.4; KP = []
for k in range(11):
    kat = 0 if k < 4 else 1 if k < 8 else 2; n = k - (0, 4, 8)[kat]; q = [kutu('kup', (-AK_ / 2 + .15, 0, 0.1), (AK_ / 2 - .15, AK_, AK_ - .1), SUK, 'kup', .3)]
    for x in (-1, 1): q += [boru('kk', [(x * AK_ / 2, -.05, 0), (x * AK_ / 2, -.05, AK_)], .16, BEYAZP, 'kup')]
    for z in (0, AK_): q += [boru('kk', [(-AK_ / 2, -.05, z), (AK_ / 2, -.05, z)], .16, BEYAZP, 'kup')]
    e = ebeveyn('KUP', *q); KP.append((e, (-12.5 + n * (AK_ + .3) + (AK_ / 2 if kat == 2 else 0), 4, kat * (AK_ + .25) + .2)))
AD2, KF2 = adam3('kup', GOM); AD2.scale = (1.6,) * 3; AD2.location = (-1, -11, 0); KL2 = [kol3('kup', GOM, .95, 1.3) for _ in range(2)]
# ---- BİR METREKÜP = 1000 litre ----
MB = 26.; kutu('mk', (-MB / 2, 0, .1), (MB / 2, MB, MB), SUK, 'mkup', .1)
for k in range(11):
    q = -MB / 2 + k * MB / 10; r_ = .16 if k % 10 else .34
    boru('ml', [(q, -.06, 0), (q, -.06, MB)], r_, BEYAZP, 'mkup'); boru('ml', [(-MB / 2, -.06, k * MB / 10 + .05), (MB / 2, -.06, k * MB / 10 + .05)], r_, BEYAZP, 'mkup'); boru('ml', [(q, 0, MB + .06), (q, MB, MB + .06)], r_, BEYAZP, 'mkup'); boru('ml', [(-MB / 2, k * MB / 10, MB + .06), (MB / 2, k * MB / 10, MB + .06)], r_, BEYAZP, 'mkup')
    boru('ml', [(-MB / 2 - .06, k * MB / 10, 0), (-MB / 2 - .06, k * MB / 10, MB)], r_, BEYAZP, 'mkup'); boru('ml', [(-MB / 2 - .06, 0, k * MB / 10 + .05), (-MB / 2 - .06, MB, k * MB / 10 + .05)], r_, BEYAZP, 'mkup')
LT = kutu('litre', (-1.3, -1.3, -1.3), (1.3, 1.3, 1.3), SARI, 'mkup', .15); AD3, KF3 = adam3('mkup', GOM); AD3.scale = (3.64,) * 3; AD3.location = (-25, 8, 0); KL3 = [kol3('mkup', GOM, 2.1, 2.8) for _ in range(2)]
# ---- DON ----
kutu('kzem', (-90, -90, -1), (90, 40, .4), KAR, 'don', 0); kutu('kduv', (-90, 24, 0), (90, 26, 110), TUGLA, 'don', 0)
for b in range(0, 16): boru('derz', [(-90, 23.9, b * 5.5), (90, 23.9, b * 5.5)], .28, DERZ, 'don'); [boru('derz', [(x * 11 + (b % 2) * 5.5, 23.9, b * 5.5), (x * 11 + (b % 2) * 5.5, 23.9, b * 5.5 + 5.5)], .24, DERZ, 'don') for x in range(-5, 6)]
DZ = 24.; [boru('dbk', [(sx * 26, 0, DZ - 1.2), (sx * 40, 0, DZ - 1.2)], 3.0, PIRINC, 'don') for sx in (-1, 1)]; [boru('dst', [(sx * 22, 0, DZ - 4), (sx * 22, 0, 0)], 1.1, KOYU, 'don') for sx in (-1, 1)]
rn = np.random.default_rng(8)
for k in range(22):
    x = -24 + 48 * (k + .5) / 22 + rn.random(); h = 2.5 + 6.5 * rn.random(); y = -2.4 + 3 * rn.random(); zb = DZ - (7. if abs(x) < 9 else 4.2); o = torna('sark', [(0, -h), (.62, .3), (0, .4)], BUZ, 'don', n=16, r=0); o.location = (x, y if abs(x) > 9 else -3.5 - 3 * rn.random(), zb)
elips(BUZ, 'don', (12.6, 12.2, 7.6), (0, 0, DZ - .6), 40); [elips(BUZ, 'don', (6.4, 4.4, 4.5), (sx * 19, 0, DZ - 1.2), 32) for sx in (-1, 1)]; [elips(KAR, 'don', q, l, 28) for q, l in (((6, 3.6, 1.6), (-19, 0, DZ + 2.0)), ((5, 3.4, 1.4), (20, 0, DZ + 1.9)), ((14, 9, 4), (-22, 8, 0)), ((18, 10, 5), (20, 12, 0)), ((4.2, 5, 1.6), (-7.2, 4, DZ + 13.6)))]
VAN = ebeveyn('VAN', silx('vm', 0, 5, .9, 0, KROM, 'don', x=0, eks='Z'), kutu('vk', (-1.1, -9, 4.6), (1.1, 1.4, 5.8), KRMZ, 'don', .4)); VAN.location = (-31.5, 0, DZ + 1); silx('vg', DZ - 6, DZ + 3.6, 4.0, 0, PIRINC, 'don', x=-31.5, eks='Z')
KAR_ = [kure('ktn', .28, KAR, 'don', 8) for _ in range(46)]; KRF = [(rn.random() * 70 - 35, rn.random() * 40 - 30, rn.random(), .6 + rn.random()) for _ in KAR_]
TOR = ebeveyn('TOR', silx('tg', -9, -1, 1.9, 0, SARI, 'alev', x=0, eks='Z'), silx('tu', -1.2, 3, .85, 0, KROM, 'alev', x=0, eks='Z')); AL = [torna('al', [(0, 3), (1.5, 5), (1.2, 8), (0, 13)], ALEV, 'alev', r=.5, n=24), torna('al2', [(0, 2.5), (1.0, 4.4), (.6, 6.5), (0, 8.5)], ALEV2, 'alev', r=.3, n=20)]
for o in AL: o.parent = TOR
KL4 = kol3('alev', GOM, 2.0, 2.7); KL5 = kol3('vel', GOM, 2.0, 2.7)
isik3('mut', (30, -70, 70), (10, 6, 26), 40, 42000); isik3('mut', (-40, -50, 60), (20, 6, 20), 40, 24000); isik3('mut', (MX, -26, 60), (MX, MY, MZ), 14, 9000); isik3('don', (24, -70, 60), (0, 0, 24), 40, 30000, (.85, .93, 1)); isik3('kup', (30, -70, 60), (0, 0, 20), 40, 26000); isik3('mkup', (-30, -80, 60), (0, 0, 20), 40, 26000); isik3('k', (4, -50, 26), (0, 0, Z + 4), 24, 7000)
ortam(); yuzey_uygula(haric=('zemin', 'duvar', 'ten', 'sac', 'beyaz', 'cizgi', 'kar', 'derz', 'parke', 'tugla'))
KAM[:] = [(0, 0, .56, (12, -118, 44), (-4, 6, 30), (16, -98, 40), (-2, 6, 28), 46, 45, 12), (0, .56, 1, (16, -98, 40), (-2, 6, 28), (48, -62, 46), (MX - 2, MY, MZ + 1), 45, 42, 12), (1, 0, 1, (50, -84, 56), (MX + 8, MY, MZ + 3), (43, -44, 60), (MX + 3, MY, MZ + 4), 45, 41, 11),
 (2, 0, 1, (-30, -92, Z + 36), (0, 0, Z + 3), (-14, -84, Z + 22), (0, 0, Z + 3), 44, 44, 11), (3, 0, 1, (-16, -92, Z + 26), (0, 0, Z + 3), (6, -84, Z + 18), (0, 0, Z + 3), 44, 44, 11), (4, 0, 1, (-18, -58, Z + 24), (-3, 0, Z - 1), (-4, -50, Z + 20), (-1, 0, Z - 1), 44, 44, 10), (5, 0, 1, (12, -56, Z + 16), (0, 0, Z + 3), (4, -44, Z + 9), (0, 0, Z + 3.4), 44, 42, 10),
 (6, 0, 1, (-10, -40, Z + 13), (0, 0, Z + 3.2), (4, -32, Z + 8), (0, 0, Z + 1.9), 42, 42, 9), (7, 0, 1, (-14, -40, Z + 22), (-1, 0, Z + 6.4), (8, -42, Z + 20), (0, 0, Z + 8), 42, 42, 10), (8, 0, .60, (-8, -54, Z + 24), (0, 0, Z + 9.6), (2, -45, Z + 18), (0, 0, Z + 10.4), 42, 42, 10), (8, .60, 1, (-36, -108, 42), (-6, 4, 21), (-24, -100, 36), (-6, 4, 21), 46, 46, 12),
 (9, 0, .44, (16, -44, 30), (10, 10, 23), (13, -36, 27), (10, 10, 22.5), 42, 42, 9), (9, .44, 1, (14, -84, 26), (3, 0, 17), (4, -100, 30), (4.5, 0, 20), 46, 46, 12), (10, 0, .46, (16, -104, 42), (-2, 6, 28), (12, -94, 40), (-2, 6, 27), 45, 45, 12), (10, .46, 1, (MX + 6, -24, 62), (MX, MY + .6, MZ + 7), (MX + 1, -14, 60), (MX, MY + .6, MZ + 7), 40, 36, 9),
 (11, 0, .62, (20, -96, 48), (4, 0, DZ + 3), (12, -90, 44), (2, 0, DZ + 3), 46, 46, 12), (11, .62, 1, (-20, -90, 58), (-21, 0, DZ + 2), (-22, -82, 58), (-23, 0, DZ + 2), 46, 45, 12), (12, 0, 1, (-22, -80, Z + 24), (0, 0, Z + 3), (10, -74, Z + 18), (0, 0, Z + 3), 44, 44, 11)]
grup('ortam', True)
def kur(f):
    d = S[f]; i, u, s = d['i'], d['u'], d['s']; se = d['set']; ksk = se == 1 and not d['kap']; mut = se == 0; t = f / FPS
    grup('k', ksk); grup('ayak', se == 1); grup('tane', ksk and i in (3, 4, 5, 7, 12)); grup('d', (se == 1 and d['kap'] > 0) or (mut and i != 9) or se == 4); grup('mut', mut); grup('adam', mut and i in (0, 1, 10) and not (i == 10 and u > .46)); grup('aksu', mut and d['mus'] > .02); grup('damla', mut and d['dam'] > 0); grup('kup', se == 2); grup('mkup', se == 3); grup('don', se == 4); grup('alev', se == 4 and d['alev'] > .02); grup('vel', se == 4 and u > .60); grup('ortam', se in (1, 2, 3))
    dz, ds = {0: ((MX, MY, MZ), MS_), 1: ((0, 0, Z), 1.), 4: ((0, 0, DZ), .92)}.get(se, ((0, 0, -200), 1.)); DIS.location = dz; DIS.scale = (ds,) * 3; YLD.rotation_euler = (0, 0, -t * (5 if d['hiz'] else (1.6 if i == 10 else 0)))
    deg = i == 10 and u > .68
    for n in (0, 1):
        for o in DY[n]: o.hide_render = GRY.get('d') is not True or (n == 1) != deg
    a = -2 * PI * d['tur']; CARK.rotation_euler = (0, 0, a); UST_.rotation_euler = (0, 0, a - .10); D0.rotation_euler = (0, 0, a); D1.rotation_euler = (0, 0, -a * 10 / 26); D2.rotation_euler = (0, 0, a * 10 / 26 * 10 / 24); D3.rotation_euler = (0, 0, -a * 10 / 26 * 10 / 22)
    v = d['V']; tas = v % 1.
    for k in range(5, -1, -1):
        b = 10 ** (5 - k); n = int(v // b) % 10; al = n + tas; DR[k].rotation_euler = (2 * PI * al / 10, 0, 0); tas = max(0., tas) if n == 9 and tas > .0 else 0.
    if GRY.get('tane'):
        for k, o in enumerate(TN):
            f0, r1, r2, tk = TF[k]; q = (f0 + d['tur'] * .42) % 1.; ac = 1.0 + 2 * tk
            if q < .30: w = q / .30; p = (-25.5 + 16.5 * w, 1.5 * r1 - .1, -1.2 + 2.6 * (r2 - .5))
            elif q < .72: w = (q - .30) / .42; an = PI - PI * ac * w; r = 7.9 - .5 * r1; p = (r * math.cos(an), r * math.sin(an), lerp(-1.2 + 2.6 * (r2 - .5), -1.2 + 2.2 * (r1 - .5), w))
            else: w = (q - .72) / .28; p = (9 + 16.5 * w, 1.5 * r1 - .1, -1.2 + 2.6 * (r2 - .5))
            o.location = (p[0], p[1], p[2] + Z)
    if mut:
        AKN.scale = (1 + .05 * math.sin(t * 31), 1 + .05 * math.sin(t * 27), 1); MKL.rotation_euler = (0, 0, -.9 * (1 - d['mus'])); AKG.scale = (d['mus'] * (1 + .06 * math.sin(t * 13)),) * 2 + (1,)
        for k, o in enumerate(DML): q = (s + k * .02) % 1.; o.location = (10, 10.6, 27.0 - .35 * min(1, q / .35) if q < .35 else max(15.3, 26.65 - 60 * (q - .35) ** 2)); r = min(1, q / .35) if q < .8 else 0.; o.scale = (r * .9, r * .9, r * 1.15) if k == 0 else (0, 0, 0)
        if i == 1: ADM.location = (MX + 21, -2, 0); ADM.rotation_euler = (0, 0, -.95); KFM.rotation_euler = (.25, 0, .15 * math.sin(s * 2))
        else: ADM.location = (-20, 4, 0); ADM.rotation_euler = (0, 0, .75); KFM.rotation_euler = (0, 0, .25 + .08 * math.sin(s * 2))
        w = ADM.location; bpy.context.view_layer.update(); el = MKL.matrix_world @ Vector((-5, -1.6, 1.6)); ae = .5 if i == 1 else 0
        if i == 1: kol_ayar(KL[0], w + Vector((-5, -4.5, 18.5)), Vector((MX + 9, MY - 10, MZ + 5 + .8 * math.sin(s * 4))), (0, -2, -1)); kol_ayar(KL[1], w + Vector((4, 5, 18)), w + Vector((9, 0, 9)), (3, 0, 0))
        else: kol_ayar(KL[0], w + Vector((5, 4.5, 18.5)), el if (i == 0 and u < .62) or i == 10 else w + Vector((9, 3, 10)), (0, 1, -2)); kol_ayar(KL[1], w + Vector((-4.5, -5.5, 18.5)), w + Vector((-3, -9, 9)), (-3, 0, 0))
    if se == 2:
        for n, (e, p) in enumerate(KP): q = cl((d['kup'] * 11.6 - n) / 1.4); e.location = (p[0], p[1], p[2] + 60 * (1 - q) ** 2 if q > 0 else 500)
        KF2.rotation_euler = (-.25, 0, .25 * math.sin(s * 3)); w = AD2.location; [kol_ayar(KL2[n], w + Vector((sx * 3.4, 0, 9.2)), w + Vector((sx * 5.4, -1, 15.5 + .8 * math.sin(s * 9 + n))), (sx * 1.6, 0, -1)) for n, sx in enumerate((-1, 1))]
    if se == 3:
        w = AD3.location; KF3.rotation_euler = (0, 0, .4); el = w + Vector((9, -13, 27)); LT.location = el + Vector((0, 0, 3.6)); LT.rotation_euler = (.0, 0, t * 1.2); kol_ayar(KL3[0], w + Vector((7.6, 0, 21)), el, (2, -2, -4)); kol_ayar(KL3[1], w + Vector((-7.6, 0, 21)), w + Vector((-8.5, -5, 10)), (-3, 0, 0))
    if se == 4:
        x = lerp(58, 18, d['alev']); TOR.location = (x, -13, DZ - 1); TOR.rotation_euler = (.1, -1.0, 0); fl = 1 + .16 * math.sin(t * 40) + .1 * math.sin(t * 63); AL[0].scale = (1.35, 1.35, 1.1 * fl); AL[1].scale = (1.3, 1.3, 1.05 * (2 - fl)); kol_ayar(KL4, (x + 26, -20, DZ - 14), (x + 5.5, -14.5, DZ - 5.4), (0, 0, -4))
        va = d['vana'] * PI / 2; VAN.rotation_euler = (0, 0, va); el = Vector((-31.5 + 7.6 * math.sin(va), -7.6 * math.cos(va), DZ + 7.4)); g_ = 1 - sm(.60, .67, u); kol_ayar(KL5, (-50, -36, DZ - 12), el + Vector((-16 * g_, -10 * g_, 0)), (0, 0, 3))
        for o, (a_, b_, c_, h_) in zip(KAR_, KRF): o.location = (a_ + 2 * math.sin(t + c_ * 9), b_, 62 - ((c_ * 62 + t * 9 * h_) % 62))
    O.kamera(d, .97, d['sars']); bpy.context.view_layer.update(); W = lambda x, y, z: (x, y, Z + z)
    ANK.clear(); ANK.update(cark=W(5.2, -2, -1.2), mikalt=W(2.6, -2.4, 2.), mikust=W(-2.6, -2.4, 4.3), miko=W(0, -3.5, 3.2), disli=W(-5.6, -2.0, 5.7), pin=W(.2, -1.2, 5.7), son=W(5.8, -1.6, 6.8), rakam=W(-3.9, -2.6, 11.2), rkir=W(3.9, -2.6, 11.2), giris=W(-18, 0, -1.2), cikis=W(19, 0, -1.2), plaka=W(8.6, 0, 3.15), islak=W(-7.5, 0, -2.5), kuru=W(-8.4, 1, 6.2), sayac=tuple(DIS.matrix_world @ Vector((0, 0, 15))), smuh=tuple(DIS.matrix_world @ Vector((-2, 2.1, 15))), skir=tuple(DIS.matrix_world @ Vector((4.4, 2.1, 15))), yild=tuple(DIS.matrix_world @ Vector((0, -3.2, 15))), musluk=(10, 10.6, 27.5), alev=tuple(TOR.matrix_world @ Vector((0, 0, 7))), vana=(-31.5, 0, DZ + 6), litre=tuple(LT.location), kup=(5, 0, 26), kub=(4, 0, 34))
    return d
def stilli(d):
    i, s, dd = d['i'], d['s'], D[d['i']]
    return (i == 3 and s > 1.5) or (i == 4 and 1.5 < s < dd - .8) or (i == 5 and s > 1.4) or (i == 7 and s > 1.4) or (i == 8 and d['u'] > .60 and s > .60 * dd + .8) or (i == 9 and s > .44 * dd + .8) or (i == 12 and s < 1.9)
if __name__ == '__main__': calistir(kur, stilli, ('kap', 'V', 'kup', 'alev', 'vana'))
