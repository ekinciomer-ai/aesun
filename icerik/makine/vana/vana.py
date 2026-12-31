"""Makinenin İçinde 21 · Termostatik radyatör vanası. Kaynak: Danfoss 'How does a thermostatic radiator valve work' ve Randall RAS-D veri sayfası (mum, sıvı ya da gaz dolu kapsül ve körük, yay geri iter, perdeyle örtme), Honeywell T3019 ve IMI Heimeier D-U (sıvı dolu eleman, 0,22 mm/K, 2 K üstünde tam kapanır, donma koruma işareti ≈6 °C), British Gas (3 ≈ 20 °C). Hareketler görünsün diye büyütülmüştür; ölçüler temsilî. Vana ekseni z, kamera -y; su alttan girer, sola (radyatöre) çıkar."""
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
q0 = Q(0, '5', 0, .3); q1 = Q(1, 'aslında'); q4a = Q(4, 'kapsül', 0, .3); q4b = Q(4, 'çubuğu', 0, .7); q6a = Q(6, 'sıvı', 0, .3); q6b = Q(6, 'yay', 0, .45); q7a = Q(7, 'kapsül', 0, .3); q8b = Q(8, 'soğuk', 0, .4); q8c = Q(8, 'kapat', 0, .85); q9 = Q(9, 'milimetrenin', 0, .4); q10a = Q(10, 'sıcak', 0, .35); q10b = Q(10, 'erken', 0, .85); q11 = Q(11, 'kar', 0, .6)
def ham(t):
    """set 0 oda · 1 kesit · 3 kapalı vana | w: kapsül sıcaklığı 0-1 · kd: kapsül yüksekliği (ayar) · v: başlıktaki sayı · per: perde 0 açık-1 örtülü"""
    i, u, s = seg(t); d = dict(i=i, u=u, s=s, set=1, w=0., kd=0., v=3., per=0., don=0., adam=1, sars=0., bavul=0)
    if i == 0: d.update(set=0, v=lerp(2, 5, sm(q0 - .16, q0 + .10, u)))
    elif i == 1:
        if u < q1 - .02: d.update(set=0, v=5.)
        else: d.update(w=.5 - .5 * math.cos((u - q1) * D[1] * 1.7))
    elif i == 2: d.update(set=3 if u < .42 else 1, don=.5 - .9 * u, w=.3)
    elif i == 3: d.update(w=.35)
    elif i == 4: d.update(w=.10 + .22 * sm(.05, q4a, u) + .43 * sm(q4b - .12, .97, u))
    elif i == 5: d.update(w=.55 + .33 * sm(.05, .6, u) + .06 * sm(.7, .95, u))
    elif i == 6: d.update(w=1. - .30 * sm(q6a - .05, q6a + .14, u) - .65 * sm(q6b, q6b + .28, u))
    elif i == 7: k = sm(q7a - .06, q7a + .10, u) - 2 * sm(q7a + .13, q7a + .30, u) + sm(q7a + .34, q7a + .5, u); d.update(set=3 if u < q7a - .10 else 1, v=3 + 2 * sm(.05, .2, u), w=.55, kd=1.1 * k)
    elif i == 8: d.update(w=.0 if u < q8c - .25 else .5 * sm(q8c - .25, .98, u), kd=1.0)
    elif i == 9: d.update(w=.42 + .10 * sm(q9 - .02, q9 + .22, u))
    elif i == 10: d.update(set=0, adam=0, per=sm(.02, .24, u), v=3.)
    elif i == 11: d.update(set=0, adam=0, bavul=1, v=3 - 2 * sm(.3, .42, u) - sm(q11 - .06, q11 + .10, u))
    elif i == 12: d.update(w=.5 - .5 * math.cos(s * 2 * PI / max(2., D[i])))
    return d
S = [ham(f / FPS) for f in range(NF)]; LK = 3.; ZR = 16.95; GM = 2.4
def bosluk(d): return cl(ZR + GM + LK + .8 + d['kd'] - LK - 2.4 * d['w'] - .8 - ZR, 0, GM)
FZ = np.cumsum([(bosluk(d) / GM) ** .8 / FPS for d in S])
def saydam(ad, c, al, em=0., ro=.08):
    m, b = mat(ad, c, 0, ro, .5, em); b.inputs['Alpha'].default_value = al; return m
def bs(m): return next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs
PIR = mat('pir', (.78, .50, .17), 1, .26)[0]; PIRA = mat('pira', (.30, .17, .05), .8, .5)[0]; NIK = mat('nik', (.72, .74, .77), 1, .22)[0]; PLS = mat('pls', (.90, .91, .92), 0, .32, .5)[0]; PLSK = mat('plsk', (.10, .42, .62), 0, .4, .4)[0]; TAPA = mat('tapa', (.05, .55, .30), 0, .42, .3)[0]; CUB = mat('cub', (.82, .85, .90), 1, .18)[0]; YAYT = mat('yayt', (.20, .80, .32), .2, .32, .5)[0]; KRK = mat('krk', (.86, .62, .26), 1, .28)[0]; KAPS = mat('kaps', (.60, .64, .70), 1, .28)[0]
SIV = mat('siv', (.10, .35, .95), 0, .3, .4, .25)[0]; SUH = saydam('suh', (.98, .26, .05), .22, .35); DML = mat('dml', (1, .30, .04), 0, .3, 0, 1.5)[0]; YZM = mat('yzm', (.03, .05, .08), 0, .5)[0]; ISR = mat('isr', (.90, .06, .03), 0, .4, .4, .15)[0]; KARM = mat('karm', (.02, .30, .80), 0, .4)[0]
RAD = mat('rad', (.88, .88, .86), 0, .3, .6)[0]; DUVR = mat('duvr', (.52, .44, .34), 0, .8, bump=.05, bs=2)[0]; PARK = mat('park', (.40, .23, .11), 0, .4, .3, bump=.08, bs=3, var=.1)[0]; CER = mat('cer', (.86, .86, .84), 0, .4, .3)[0]; GOK = mat('gok', (.30, .44, .66), 0, .9, 0, .55)[0]; KARY = mat('kary', (.90, .94, 1), 0, .8, 0, .35)[0]; PRD = mat('prd', (.72, .20, .10), 0, .85, bump=.15, bs=6)[0]; PRD2, _b = mat('prd2', (.78, .26, .12), 0, .85, bump=.15, bs=6); _b.inputs['Alpha'].default_value = .45; GOM = mat('gomlek', (.12, .34, .60), 0, .75, bump=.3, bs=4)[0]; ATK = mat('atk', (.82, .10, .05), 0, .85, bump=.4, bs=5)[0]; CAMO = mat('camo', (.04, .22, .10), 0, .7, bump=.3, bs=2)[0]; BVL = mat('bvl', (.90, .50, .06), 0, .35, .5)[0]; TRMK = mat('trmk', (.93, .92, .88), 0, .4, .3)[0]
def _duz(o):
    import bmesh; bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
def dilim(ad, prof, a0, a1, mt, g, n=40):
    """torna'nın a0-a1 açı dilimi (yan çıkışa yer açmak için); uç yüzleri kesit renginde"""
    M = len(prof); V = []; F = []; ix = []
    for k in range(n + 1): a = lerp(a0, a1, k / n); V += [(q * math.cos(a), q * math.sin(a), z) for q, z in prof]
    for k in range(n): F += [(k * M + j, (k + 1) * M + j, (k + 1) * M + (j + 1) % M, k * M + (j + 1) % M) for j in range(M)]; ix += [0] * M
    F += [tuple(range(M)), tuple(n * M + j for j in range(M))]; ix += [1, 1]; return ekle(_duz(nesne(ad, V, F, [mt, KESIT], ix)), g)
Y = lambda ad, p, m, g='ks', r=.08, k=None: _duz(torna(ad, p, m, g, True, k, r=r))
# ---- KESİT ----
Y('alt', [(2.2, -16), (3.1, -16), (3.1, .8), (4.7, 2.0), (4.7, 3.9), (2.35, 3.9), (2.25, 4.35), (1.8, 4.35), (1.7, 3.9), (1.7, 2.6), (2.2, 1.6)], PIR); dilim('oda', [(3.9, 3.86), (4.7, 3.86), (4.7, 10.44), (3.9, 10.44)], 0, 2.35, PIR, 'ks')
Y('ust', [(.45, 10.4), (4.7, 10.4), (4.7, 12), (3.8, 12.6), (3.8, 16.6), (2.6, 16.6), (2.6, 11.6), (.45, 11.6)], PIR); yarimboru('cik', [(-3.1, 7.15), (-6, 7.15), (-17, 7.15)], 2.2, 3.1, PIR, 'ks'); Y('som', [(3.9, 12.9), (5.4, 12.9), (5.4, 16.4), (3.9, 16.4)], NIK, r=.12)
yarimboru('som2', [(-9.4, 7.15), (-12.6, 7.15)], 3.12, 4.1, NIK, 'ks'); Y('som3', [(3.12, -9), (4.1, -9), (4.1, -5.6), (3.12, -5.6)], NIK, r=.1)
Y('kub', [(5.6, 15.2), (7.6, 15.2), (8.0, 17), (8.0, 34.4), (6.8, 37.4), (.0, 38.6), (.0, 37.4), (6.1, 36.4), (7.0, 34), (7.0, 17.4), (5.6, 16.5)], PLS, r=.2); [dilim('dis', [(8.0, 20), (8.45, 20.6), (8.45, 33), (8.0, 33.6)], a - .07, a + .07, PLS, 'ks', 4) for a in np.linspace(.25, PI - .25, 9)]
SU1 = Y('su1', [(0, -15.9), (2.17, -15.9), (2.17, 1.6), (1.68, 2.6), (1.68, 4.0), (0, 4.0)], SUH, r=0, k=SUH); SU2 = yarimboru('su2', [(-3.6, 7.15), (-17, 7.15)], 0, 2.17, SUH, 'ks', kesm=SUH); SU3 = Y('su3', [(0, 4.4), (3.85, 4.4), (3.85, 10.35), (0, 10.35)], SUH, r=0, k=SUH)
for o in (SU1, SU2, SU3): o.location.y = .05
TP = ebeveyn('TAPA', torna('tp', [(0, 0), (2.45, 0), (2.5, .35), (2.4, .95), (0, .95)], TAPA, 'ks', r=.1, n=64), torna('tpu', [(0, .95), (1.9, .95), (1.7, 1.5), (.7, 1.9), (0, 1.9)], PIR, 'ks', r=.08, n=48), silx('cb', 1.5, 12.6, .36, 0, CUB, 'ks', x=0, eks='Z', n=28), torna('bil', [(.3, 9.9), (1.75, 9.9), (1.75, 10.4), (.3, 10.4)], CUB, 'ks', r=.06, n=48))
def yaybir(r, L, tur, tel, m, g): return boru('yay', [(r * math.cos(2 * PI * k / 20), r * math.sin(2 * PI * k / 20), L * k / (20 * tur)) for k in range(20 * tur + 1)], tel, m, g)
YY = yaybir(1.55, 1., 4, .2, YAYT, 'ks'); YY.location = (0, 0, 11.8)
def oluk(L, n=5, r0=2.5, r1=3.4): return [(r1 if k % 2 else r0, -L * k / (2 * n)) for k in range(2 * n + 1)]
_o = oluk(LK); KR = Y('kr', [(a + .16, z) for a, z in _o] + [(a - .10, z) for a, z in _o[::-1]], KRK, r=.12); KRS = Y('krs', [(0, 0)] + [(a - .12, z) for a, z in _o] + [(0, -LK)], SIV, r=0, k=SIV)
KP = ebeveyn('KAPSUL', Y('kp', [(2.5, 0), (5.6, 0), (6.0, .5), (6.0, 8.6), (5.5, 9.1), (0, 9.1), (0, 8.5), (5.3, 8.5), (5.5, 8.2), (5.5, .8), (5.2, .5), (2.5, .5)], KAPS, r=.1), Y('kps', [(0, 0), (2.5, 0), (2.5, .5), (5.2, .5), (5.48, .8), (5.48, 8.2), (5.3, 8.48), (0, 8.48)], SIV, r=0, k=SIV), KR, KRS, *[kutu('tut', (sg * 6.0 - (.0 if sg > 0 else 1.0), .1, 3), (sg * 6.0 + (1.0 if sg > 0 else 0), 2, 4.2), PLSK, 'ks', .1) for sg in (-1, 1)])
PLT = torna('plt', [(0, 0), (2.7, 0), (2.7, -.35), (.9, -.5), (.9, -.8), (0, -.8)], PLSK, 'ks', r=.05, n=48)
YL = [Yol([(0, -16), (0, 3.0), (sx * 1.0, 4.2), (sx * 2.1, 4.62), (sx * 3.1, 5.4), (sx * (3.2 if sx < 0 else 2.6), 7.1)] + ([] if sx < 0 else [(0, 8.6)]) + [(-4.4, 7.2), (-17, 7.15)]) for sx in (-1, -1, 1)]; rg = np.random.default_rng(8); DM = [(kure('dm', .34, DML, 'dam', 12), rg.random(), rg.normal(), rg.random(), n % 3) for n in range(110)]
# ---- KAPALI VANA (oda ve tanıtım) ----
def egri_yazi(t, size, z, m, r=8.08):
    o = yazi(t, size, (0, 0, 0), 'gecici', m, ex=.03); G['gecici'] = []; bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o)
    for v in me.vertices: x, y, q = v.co; a = x / r; v.co = ((r + q) * math.sin(a), -(r + q) * math.cos(a), y + z)
    me.materials.clear(); me.materials.append(m); return ekle(_duz(bpy.data.objects.new('ey', me)), 'd')
KES = ebeveyn('KES', KP, TP, *[o for q in ('ks', 'dam') for o in G[q] if o.parent is None]); KES.location = (0, 0, 18.)
AC = PI / 4; hd = [torna('kub', [(0, 15.2), (7.6, 15.2), (8.0, 17), (8.0, 34.4), (6.8, 37.4), (0, 38.6)], PLS, 'd', r=.4)]
for n in range(6):
    if n: o = egri_yazi(str(n), 3.6, 19.4, YZM); o.rotation_euler = (0, 0, n * AC); hd.append(o)
    else:
        for a in (0, PI / 3, 2 * PI / 3): hd.append(boru('kar', [(8.12 * math.sin(q * 1.6 * math.cos(a) / 8), -8.12 * math.cos(q * 1.6 * math.cos(a) / 8), 19.4 + q * 1.6 * math.sin(a)) for q in np.linspace(-1, 1, 7)], .2, KARM, 'd'))
for a in np.linspace(0, 2 * PI, 25)[:-1]: o = kutu('dis', (-.55, -8.5, 23.2), (.55, -7.6, 33.6), PLS, 'd', .25); o.rotation_euler = (0, 0, a); hd.append(o)
HED = ebeveyn('BASLIK', *hd); gv = [torna('dgv', [(0, -16), (3.1, -16), (3.1, .8), (4.7, 2.0), (4.7, 12), (0, 12)], NIK, 'd', r=.15), torna('ds', [(0, 12), (5.4, 12), (5.4, 15.4), (0, 15.4)], NIK, 'd', r=.2), torna('ds3', [(3, -9), (4.1, -9), (4.1, -5.6), (3, -5.6)], NIK, 'd', r=.1), silx('dc', -17, -2, 3.1, 7.15, NIK, 'd', n=48), silx('dc2', -12.6, -9.4, 4.1, 7.15, NIK, 'd', n=6), ekst('isr', [(-.9, 12.6), (.9, 12.6), (0, 15.0)], -6.2, -5.3, ISR, 'd', .05)]; DIS = ebeveyn('DIS', HED, *gv)
# ---- ODA ----
MS = .62; VX, VY, VZ = 4., 9.6, 9.9
kutu('zem', (-120, -120, -1), (120, 16, 0), PARK, 'od', 0); [kutu('zc', (-120, y, -.02), (120, y + .3, .03), YZM, 'od', 0) for y in range(-100, 14, 9)]
for a, b in (((-120, 14, 0), (-47, 17, 110)), ((-9, 14, 0), (120, 17, 110)), ((-47, 14, 0), (-9, 17, 48)), ((-47, 14, 88), (-9, 17, 110))): kutu('dv', a, b, DUVR, 'od', 0)
kutu('sup', (-120, 13, 0), (120, 14, 4), CER, 'od', .2); kutu('gok', (-60, 24, 40), (4, 25, 96), GOK, 'od', 0); [elips(KARY, 'od', (12 + 3 * (n % 2), 2, 7), (-52 + n * 13, 23, 47), 24) for n in range(5)]
for x in (-40, -30, -17): o = torna('cam_', [(0, 0), (4.4, 0), (1.8, 5), (3.4, 5), (1.2, 10), (2.3, 10), (0, 15)], CAMO, 'od', r=.2, n=24); o.location = (x, 21.4, 52 + (x % 4)); o2 = torna('camk', [(0, 10.2), (1.9, 10.2), (0, 15.3)], KARY, 'od', r=.2, n=24); o2.location = o.location
for a, b in (((-48, 12.6, 46.6), (-8, 15, 49)), ((-48, 12.6, 87), (-8, 15, 89)), ((-48, 12.6, 47), (-46, 15, 89)), ((-10, 12.6, 47), (-8, 15, 89)), ((-29, 13, 47), (-27.4, 15, 89))): kutu('cer', a, b, CER, 'od', .3)
kutu('mrm', (-50, 7, 45.6), (-6, 15, 47.4), CER, 'od', .4); KRT = [(kure('krt', .34 + .16 * (n % 3), KARY, 'od', 8), rg.random(), rg.random(), rg.random()) for n in range(60)]
kutu('rd', (-45, 8.6, 9.4), (-6.4, 11.6, 41), RAD, 'od', .8)
for k in range(12): kutu('rdk', (-44.2 + k * 3.16, 7.4, 11.4), (-41.9 + k * 3.16, 9, 39), RAD, 'od', .7)
kutu('rdu', (-45.4, 7.8, 40.4), (-6, 12.4, 41.8), RAD, 'od', .4); [kutu('rda', (x, 9, 0), (x + 1.4, 11, 10), NIK, 'od', .2) for x in (-39, -14)]
def perde(m, g, x0, x1, y, z0, z1, gen=.9, n=90):
    xs = np.linspace(x0, x1, n); V = [(x, y + gen * math.sin(x * 1.25) + .4 * math.sin(x * .5 + 1), z) for z in (z0, z1) for x in xs]; o = nesne('prd', V, [(j, j + 1, n + j + 1, n + j) for j in range(n - 1)], [m], None); return ekle(o, g)
boru('kor', [(-62, 6.5, 95), (46, 6.5, 95)], .8, PIR, 'od'); perde(PRD, 'od', -62, -49, 6.4, 6, 94.6); PR = perde(PRD2, 'prd', -13, 15, 1.5, 4, 94.6); PR2 = perde(PRD, 'prdk', 26, 40, 5.6, 6, 94.6)
kutu('sp', (24, 8, 0), (44, 13, 1), PARK, 'od', 0); tk = torna('trm', [(0, 0), (6, 0), (6.4, .6), (6, 1.2), (0, 1.2)], TRMK, 'od', r=.2); tk.rotation_euler = (PI / 2, 0, 0); tk.location = (18, 14, 66); TIB = ebeveyn('TIB', kutu('tib', (-.3, 0, -1), (.3, .3, 4.6), ISR, 'od', .05)); TIB.location = (18, 12.3, 66); [kutu('tic', (18 + 5 * math.cos(a) - .2, 12.5, 66 + 5 * math.sin(a) - .2), (18 + 5 * math.cos(a) + .2, 12.8, 66 + 5 * math.sin(a) + .2), YZM, 'od', 0) for a in np.linspace(-.5, PI + .5, 9)]
ADM, KF = adam3('adam', GOM); ADM.scale = (3.1,) * 3; ADM.location = (21, 0, 0); ADM.rotation_euler = (0, 0, -1.15); KL = [kol3('adam', GOM, 1.7, 2.1) for _ in range(2)]; at = boru('atk', [(1.75 * math.cos(a), 1.65 * math.sin(a), 5.75 + .12 * math.sin(3 * a)) for a in np.linspace(0, 2 * PI, 33)[:-1]], .62, ATK, 'adam', True); at.parent = ADM; at2 = boru('atk2', [(1.0, -1.9, 5.7), (1.2, -2.4, 4.4), (1.1, -2.4, 3.0)], .5, ATK, 'adam'); at2.parent = ADM; br = [torna('ber', [(2.55, .9), (2.75, 1.0), (2.7, 1.9), (2.0, 3.2), (0, 3.7), (0, .9)], ATK, 'adam', r=.15, n=48), elips(KARY, 'adam', (.75,) * 3, (0, 0, 3.9), 20)]
for o in br: o.parent = KF
bv = [kutu('bv', (22, -4, 2), (40, 5, 27), BVL, 'bav', 1.6), *[kutu('bvc', (x, -4.3, 4), (x + 1, 5.3, 25), YZM, 'bav', .3) for x in (26, 35)], boru('bvk', [(28, .5, 27), (28, .5, 32), (34, .5, 32), (34, .5, 27)], .6, KOYU, 'bav'), *[silx('bvt', -3.4, -1.6, 1.4, 1.4, KOYU, 'bav', x=x, eks='Y', n=24) for x in (25, 37)]]
isik3('od', (34, -70, 78), (-4, 8, 28), 40, 40000); isik3('od', (-46, -50, 60), (-6, 8, 28), 34, 20000, (.80, .90, 1)); isik3('od', (-28, 19, 84), (-10, -20, 10), 20, 9000, (.75, .86, 1)); isik3('ks', (-20, -60, 50), (0, 0, 16), 28, 12000)
ortam(); yuzey_uygula(haric=('zemin', 'duvar', 'ten', 'sac', 'beyaz', 'cizgi', 'duvr', 'prd', 'prd2', 'siv', 'gok', 'kary', 'yzm', 'cer', 'rad'))
KZ = 18.
KAM[:] = [(0, 0, .5, (30, -92, 46), (6, 6, 32), (24, -66, 42), (6, 7, 30), 46, 46, 11), (0, .5, 1, (24, -66, 42), (6, 7, 30), (12, -44, 34), (4, 8, 25), 46, 44, 11), (1, 0, q1 - .02, (12, -44, 34), (4, 8, 25), (8, -34, 30), (4, 8, 25), 44, 42, 11), (1, q1 - .02, 1, (-16, -78, KZ + 24), (-1, 0, KZ + 15), (-10, -70, KZ + 19), (-1, 0, KZ + 15), 44, 44, 11),
 (2, 0, .42, (24, -94, KZ + 30), (-1, 0, KZ + 12), (14, -86, KZ + 24), (-1, 0, KZ + 12), 44, 44, 12), (2, .42, 1, (10, -86, KZ + 20), (-1, 0, KZ + 12), (-6, -84, KZ + 18), (-1, 0, KZ + 12), 44, 44, 12), (3, 0, 1, (-6, -86, KZ + 18), (-1, 0, KZ + 12), (-2, -86, KZ + 16), (-1, 0, KZ + 12), 44, 44, 12),
 (4, 0, 1, (-14, -62, KZ + 34), (0, 0, KZ + 23), (-6, -56, KZ + 26), (0, 0, KZ + 21), 42, 40, 11), (5, 0, 1, (-16, -56, KZ + 14), (-2, 0, KZ + 7), (-10, -50, KZ + 11), (-2, 0, KZ + 7), 42, 42, 11), (6, 0, 1, (-14, -76, KZ + 18), (-1.5, 0, KZ + 12), (-6, -70, KZ + 15), (-1.5, 0, KZ + 11), 44, 44, 11),
 (7, 0, q7a - .10, (14, -66, KZ + 32), (0, 0, KZ + 22), (6, -56, KZ + 28), (0, 0, KZ + 22), 44, 42, 11), (7, q7a - .10, 1, (-12, -72, KZ + 26), (0, 0, KZ + 18), (-6, -68, KZ + 22), (0, 0, KZ + 18), 42, 42, 11), (8, 0, 1, (-12, -94, KZ + 18), (-1, 0, KZ + 19), (-4, -92, KZ + 17), (-1, 0, KZ + 19), 44, 44, 12), (9, 0, 1, (-10, -46, KZ + 26), (0, 0, KZ + 18), (-6, -38, KZ + 22), (0, 0, KZ + 17), 42, 40, 11),
 (10, 0, q10a - .05, (26, -84, 46), (2, 8, 32), (16, -62, 38), (3, 8, 28), 46, 46, 11), (10, q10a - .05, 1, (16, -62, 38), (3, 8, 28), (8, -48, 32), (3, 8, 25), 46, 44, 11), (11, 0, .28, (28, -98, 52), (0, 8, 40), (20, -70, 44), (4, 8, 32), 48, 46, 11), (11, .28, 1, (20, -70, 44), (4, 8, 32), (6, -28, 29), (4, 8, 25.5), 46, 42, 10), (12, 0, 1, (-22, -92, KZ + 24), (-1, 0, KZ + 13), (12, -90, KZ + 18), (-1, 0, KZ + 13), 44, 44, 12)]
def kur(f):
    d = S[f]; i, u, s = d['i'], d['u'], d['s']; se = d['set']; t = f / FPS; oda = se == 0
    for g, v in dict(ortam=not oda, ks=se == 1, dam=se == 1, d=se in (0, 3), od=oda, prd=oda and i == 10, prdk=oda and i != 10, adam=oda and d['adam'], bav=oda and d['bavul']).items(): grup(g, bool(v))
    AN = {}; gp = bosluk(d); d['gp'] = gp / GM; HED.rotation_euler = (0, 0, -d['v'] * AC)
    if oda: DIS.location = (VX, VY, VZ); DIS.scale = (MS,) * 3; DIS.rotation_euler = (0, 0, 0)
    else: DIS.location = (0, 0, KZ); DIS.scale = (1,) * 3; DIS.rotation_euler = (0, 0, d['don'])
    if se == 1:
        L = LK + 2.4 * d['w']; zc = ZR + GM + LK + .8 + d['kd']; zp = zc - L
        if zp - .8 < ZR + gp: zp = ZR + gp + .8; L = zc - zp
        TP.location = (0, .42, 4.37 + gp); YY.location = (0, .42, 11.75); [setattr(p_, 'co', (*tuple(p_.co)[:2], (2.35 + gp) * n_ / (len(YY.data.splines[0].points) - 1), 1)) for n_, p_ in enumerate(YY.data.splines[0].points)]; YY.data.update_tag(); KP.location = (0, 0, zc); KR.scale = KRS.scale = (1, 1, L / LK); PLT.location = (0, .3, zp)
        c = [lerp(a, b, d['w']) for a, b in zip((.05, .28, .95), (1, .22, .02))]; I = bs(SIV); I['Base Color'].default_value = (*c, 1); I['Emission Color'].default_value = (*c, 1)
        for o, a, b, c_, n in DM:
            q = (a + .42 * FZ[f]) % 1.; x, z = YL[n](q); kr = z < 6 and z > 2.8 and x > -3.9; o.location = (x + (.5 * b if z < 2.5 and x > -3 else 0), .3 + .5 * c_, z + (.55 * b if x < -4 else 0)); o.hide_render = gp < .5 and kr or (gp < .06 and x < -2.5 and c_ > .5); e = .75 if kr else 1.; o.scale = (e,) * 3
        for o in (SU1, SU2, SU3): o.location.z = 0
        AN = dict(kapsul=(3.4, 0, zc + 5), koruk=(3.0, 0, zc - L / 2), cubuk=(.3, 0, 16.0 + gp * .6), yay=(1.6, -.6, 12.8), tapa=(2.3, -1.6, 4.9 + gp), delik=(1.75, 0, 3.9), giris=(0, 0, -8), cikis=(-13, 0, 7.2), uc=(0, 0, zp - .8), sol=(-6, 0, zc + 4.5)); AN = {k: (a, b, c_ + KZ) for k, (a, b, c_) in AN.items()}
    if oda:
        for o, a, b, c_ in KRT: o.location = (-46 + 36 * ((a + .03 * math.sin(t + 9 * b)) % 1), 17.5 + 4 * c_, 88 - 40 * ((b + t * (.10 + .05 * c_)) % 1))
        TIB.rotation_euler = (0, -.95 if i != 10 else .15, 0); PR.location.x = 34 * (1 - d['per'])
        if d['adam']:
            bpy.context.view_layer.update(); oz = ADM.matrix_world; a, b = oz @ Vector((2.3, -.5, 5.3)), oz @ Vector((-2.3, -.5, 5.3)); h = Vector((VX, VY, VZ + 27 * MS)); th = -d['v'] * AC * .35 + .1; el = h + Vector((6.2 * math.cos(th), -5.2 + 2.2 * math.sin(th), 0)); yk, uz = (a, b) if (a - el).length < (b - el).length else (b, a)
            tit = .18 * math.sin(s * 34) * (i == 0); ADM.location.x = 21 + tit; kol_ayar(KL[0], yk, el, (0, -2, -2)); kol_ayar(KL[1], uz, oz @ (Vector((.2, -3.5, 3.3)) + Vector((tit * .4, 0, 0))), (3, -2, -3)); KF.rotation_euler = (.22, 0, .1 * math.sin(s * 2))
        AN = dict(bas=(VX, VY - 5, VZ + 27 * MS), bass=(VX - 4.6, VY - 2, VZ + 27 * MS), isr=(VX, VY - 4, VZ + 19.4 * MS), radO=(-24, 7.4, 26), oda=(20, 0, 60), term=(18, 12, 66))
    if se == 3: AN = dict(bas=(0, -8, KZ + 27), isr=(0, -8, KZ + 19.4))
    O.kamera(d, .97, d['sars']); bpy.context.view_layer.update(); ANK.clear(); ANK.update({k: tuple(AN.get(k, (0, 0, 20))) for k in ('kapsul', 'koruk', 'cubuk', 'yay', 'tapa', 'delik', 'giris', 'cikis', 'uc', 'sol', 'bas', 'bass', 'isr', 'radO', 'term')}); return d
def stilli(d):
    i, s, dd = d['i'], d['s'], D[d['i']]
    return (i == 3 and s > 1.5) or (i == 4 and 1.4 < s < q4b * dd - .5) or (i == 5 and s > .5 * dd + .7) or (i == 7 and s > (q7a + .33) * dd + .7) or (i == 8 and s > 1.4) or (i == 9 and s > (q9 + .24) * dd + .6) or (i == 12 and s < 1.9)
if __name__ == '__main__': calistir(kur, stilli, ('set', 'w', 'gp', 'v', 'kd', 'per'))
