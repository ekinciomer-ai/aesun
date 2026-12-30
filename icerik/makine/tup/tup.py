"""Makinenin İçinde 18 · Yangın tüpü (basınçlı, kuru kimyevi tozlu, 6 kg). Kaynak: ALBECO Powder 6Pm/6Pd (6 kg ABC toz, azot, 15 bar, en az 12 sn, dalma borulu kollu vana, manometre, emniyet pimi), RS PRO CTX 6 kg (≥15 sn, 14 bar), Amerex el tipi KKT kılavuzu (vana mili, yay, dalma borusu, kuru azot, yeşil bölge, her kullanımdan sonra dolum), Impact Fire (kısmi kullanımda da dolum), PWCS (yakıtı örter, zincir tepkimesini keser), BC Hükûmeti (en az 2 m, kaçış yolu, dibine sık). Ölçüler temsilî. Tüp ekseni z; kamera -y."""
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
q0 = Q(0, 'çünkü'); q1 = Q(1, 'aslında'); q5a = Q(5, 'çekip'); q5b = Q(5, 'sıkınca'); q7a = Q(7, 'örter', 0, .55); q7b = Q(7, 'söner', 0, .9); q8 = Q(8, 'bırakınca'); q8b = Q(8, 'ama'); q9 = Q(9, '6', 1, .6); q10 = Q(10, 'iğne'); q11 = Q(11, 'dibine'); q11b = Q(11, 'yangın', 0, .75)
def ham(t):
    """set 0 oda ve ateş · 1 kesit · 2 su mu toz mu · 3 kapalı tüp · 4 duvardaki tüp | pim 0 takılı-1 çıkmış · bas: kol 0-1 · sev: toz seviyesi · ak: akış · ates · puf: toz bulutu · nis: nişan 0 tepe-1 dip"""
    i, u, s = seg(t); d = dict(i=i, u=u, s=s, set=1, pim=0., bas=0., sev=1., ak=0., ates=0., puf=0., nis=1., don=0., sars=0., ac=0.)
    if i == 0: d.update(set=0, ates=1., bas=.10 * abs(math.sin(s * 7)) * (1 - sm(.62, .75, u)), nis=1.)
    elif i == 1: d.update(set=2)
    elif i == 2: d.update(set=3 if u < .42 else 1, don=.5 - 1.2 * u)
    elif i == 4: b = sm(.30, .36, u) * (1 - sm(.92, 1, u)); d.update(bas=.13 * b * (.6 + .4 * abs(math.sin(s * 8))), sars=.03 * b)
    elif i == 5: d.update(pim=sm(q5a - .08, q5a + .10, u), bas=sm(q5b - .02, q5b + .16, u), ak=sm(q5b + .14, q5b + .22, u))
    elif i == 6: d.update(pim=1., bas=1., ak=1., sev=1 - .22 * u)
    elif i == 7: d.update(set=0, pim=1., bas=1., puf=1., ates=1 - sm(q7a, min(.97, q7b), u), sars=.03)
    elif i == 8: b = 1 - sm(q8 - .02, q8 + .10, u); d.update(pim=1., bas=b, ak=1. if b > .25 else 0., sev=.55)
    elif i == 9: b = sm(q9 - .03, q9 + .03, u); d.update(pim=1., bas=b, ak=1. if b > .5 else 0., sev=1 - .96 * sm(q9, .97, u))
    elif i == 10: d.update(set=4)
    elif i == 11: d.update(set=0, pim=1., bas=1. if u > .14 else 0., puf=sm(.14, .2, u), nis=sm(q11 - .06, q11 + .05, u), ates=1. - .45 * sm(q11 + .08, .8, u))
    elif i == 12: d.update(set=3, don=.6 - 1.2 * u)
    return d
S = [ham(f / FPS) for f in range(NF)]
def saydam(ad, c, al, em=0., ro=.08):
    m, b = mat(ad, c, 0, ro, .5, em); b.inputs['Alpha'].default_value = al; return m
KIRM = mat('kirm', (.62, .012, .012), .1, .26, 1., var=.02)[0]; VAN = mat('vana', (.78, .52, .16), 1, .26)[0]; VANA2 = mat('vana2', (.34, .20, .06), .8, .5)[0]; KOLM = mat('kolm', (.05, .055, .065), .3, .35, .5)[0]; PIMM = mat('pimm', (1, .78, .05), .2, .28, .6, .15)[0]; TIPA = mat('tipa', (.02, .42, .62), 0, .4, .4)[0]; MILM = mat('milm', (.72, .75, .80), 1, .2)[0]; YAYT = mat('yayt', (.25, .85, .35), .2, .32, .5)[0]
TOZM = mat('tozm', (.93, .80, .46), 0, .95, bump=.5, bs=3)[0]; TOZK = mat('tozk', (.93, .84, .56), 0, .9, 0, .06)[0]; BORM = mat('borm', (.82, .86, .90), 0, .35, .4)[0]; GAZM = mat('gazm', (.25, .65, 1), 0, .3, .3, .9)[0]; GAZH = saydam('gazh', (.10, .40, .95), .14); HORM = mat('horm', (.025, .026, .03), 0, .5, .2)[0]; ETK = mat('etk', (.93, .93, .90), 0, .45, .2)[0]; ETY = mat('ety', (.05, .05, .06), 0, .5)[0]; IC = mat('icbo', (.72, .74, .76), .2, .4)[0]
YSL = mat('ysl', (.03, .55, .12), 0, .4, .3)[0]; KZL = mat('kzl', (.70, .015, .01), 0, .4, .3)[0]; IBR = mat('ibr', (.02, .02, .02), 0, .4)[0]; ALV, _b = mat('alv', (.25, .02, 0), 0, .9, 0, .75, (1, .11, .002)); _b.inputs['Alpha'].default_value = .78; ALI = mat('ali', (.35, .12, 0), 0, .9, 0, 1.15, (1, .36, .008))[0]; PUF = saydam('puf', (.97, .93, .80), .30, .10, .95); SU = saydam('su', (.10, .50, .95), .55); CAMB = cam_malz('camb', (.8, .92, 1), .20)
DUVR = mat('duvr', (.30, .47, .52), 0, .75, bump=.05, bs=2)[0]; DUVA = mat('duva', (.04, .17, .22), 0, .5, .2)[0]; YER = mat('yer', (.33, .30, .26), 0, .4, .2, bump=.05, bs=1)[0]; KAPIM = mat('kapim', (.45, .24, .10), 0, .45, .3, bump=.1, bs=3)[0]; GOM = mat('gomlek', (.10, .30, .62), 0, .7, bump=.2, bs=4)[0]; KOVA = mat('kova', (.42, .45, .50), 1, .32)[0]; CIKM = mat('cikm', (.01, .40, .16), 0, .4, 0, .35)[0]; TEZ = mat('tezgah', (.50, .32, .18), 0, .35, .3, bump=.1, bs=4, var=.1)[0]
def _duz(o):
    import bmesh; bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
def yaybir(r, L, tur, tel, m, g): return boru('yay', [(r * math.cos(2 * PI * k / 16), r * math.sin(2 * PI * k / 16), L * k / (16 * tur)) for k in range(16 * tur + 1)], tel, m, g)
# kol: mafsal (2.3, 0, 41.2); eğim .45 -> .04
PV = Vector((2.3, 0, 41.2)); EG0, EG1 = .45, .045
def kollar(g, sirala=False):
    """üst kol (hareketli), alt tutamak, pim, kulak. Döner: (kol ebeveyni, pim ebeveyni, liste)"""
    ust = ekst('ust', [(1.0, .75), (1.0, -.45), (-13.6, -.45), (-15.2, -.9), (-15.6, -.1), (-14.2, .75)], -.95, .95, KOLM, g, .22); K = ebeveyn('KOL', ust, silx('mf', -1.5, 1.5, .55, 0, MILM, g, x=0, eks='Y', n=28)); K.location = PV; K.rotation_euler = (0, EG0, 0)
    alt = ekst('alt', [(-2.4, 39.3), (-2.4, 37.6), (-12.6, 36.6), (-14.2, 35.6), (-14.8, 36.6), (-13., 38.0)], -.95, .95, KOLM, g, .22)
    ku = [ekst('kulak', [(-4.4, 38.6), (-4.2, 43.6), (-2.7, 43.6), (-2.3, 38.6)], y, y + .45, VAN, g, .12) for y in ((1.05,) if sirala else (-1.5, 1.05))] + [ekst('kulak2', [(1.3, 39.4), (1.5, 42.3), (3.1, 42.3), (3.4, 39.4)], y, y + .45, VAN, g, .12) for y in (1.05, -1.5)]
    pr = boru('halka', [(1.7 * math.cos(a), 0, -1.9 + 1.7 * math.sin(a)) for a in np.linspace(0, 2 * PI, 33)[:-1]], .27, PIMM, g, True); pr.location = (0, -2.9, 0); P_ = ebeveyn('PIM', silx('pm', -2.9, 2.2, .42, 0, PIMM, g, x=0, eks='Y', n=24), kure('pmb', .62, PIMM, g, 20), pr); P_.children[1].location = (0, -2.9, 0); P_.location = (-3.4, 0, 42.75); return K, P_, [K, P_, alt] + ku
def gosterge(g):
    e = [silx('gg', -1.0, 0, 3.0, 0, VAN, g, x=0, eks='Y', n=56), silx('gb', -1.12, -.9, 2.72, 0, ETK, g, x=0, eks='Y', n=56), silx('gc', -1.75, -1.1, .26, 0, KOYU, g, x=0, eks='Y', n=20)]
    for a0, a1, m in ((-40, 38, KZL), (42, 138, YSL), (142, 220, KZL)):
        an = np.radians(np.linspace(180 - a0, 180 - a1, 15)); e.append(ekst('sek', [(2.5 * math.cos(a), 2.5 * math.sin(a)) for a in an] + [(1.55 * math.cos(a), 1.55 * math.sin(a)) for a in an[::-1]], -1.22, -1.08, m, g, 0))
    ib = ekst('ib', [(-.16, -.6), (.16, -.6), (.05, 2.3), (-.05, 2.3)], -1.5, -1.36, IBR, g, 0); e.append(ib); return ebeveyn('GOS', *e), ib
def egri_yazi(t, size, z, g, m, r=7.56):
    o = yazi(t, size, (0, 0, 0), None or 'gecici', m, ex=.02); G['gecici'] = []; bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o)
    for v in me.vertices: x, y, q = v.co; a = x / r; v.co = ((r + q) * math.sin(a), -(r + q) * math.cos(a), y + z)
    me.materials.clear(); me.materials.append(m); n = bpy.data.objects.new('ey', me); return ekle(_duz(n), g)
def tam(g, hortum=True):
    """kapalı (bütün) yangın tüpü; ayak z=0"""
    c = [torna('gv', [(0, 1.0), (6.4, 1.0), (7.4, 2.2), (7.4, 27.4), (6.6, 30.2), (4.6, 32.2), (2.7, 33.0), (2.7, 34), (0, 34)], KIRM, g, r=.8), torna('et', [(7.0, 0), (7.75, 0), (7.75, 3.6), (7.2, 3.6)], KOLM, g, r=.15), torna('bl', [(7.2, 10.2), (7.47, 10.2), (7.47, 24.4), (7.2, 24.4)], ETK, g, r=.05), torna('bl2', [(7.2, 20.8), (7.5, 20.8), (7.5, 23.6), (7.2, 23.6)], KZL, g, r=.03), torna('hl', [(2.2, 33.4), (3.3, 33.4), (3.3, 35.2), (2.2, 35.2)], VAN, g, r=.1), torna('hg', [(0, 35), (2.6, 35), (2.6, 39.6), (0, 39.6)], VAN, g, r=.2), silx('st', 39, 41, .34, 0, MILM, g, x=0, eks='Z', n=20), egri_yazi('YANGIN TÜPÜ', 1.75, 22.2, g, ETK, 7.56), egri_yazi('6 kg', 3.6, 17.4, g, ETY), egri_yazi('KURU TOZ', 1.7, 13.6, g, ETY), silx('ck', 2.2, 5.2, 1.05, 37, VAN, g, n=32)]
    K, P_, l = kollar(g); GG, ib = gosterge(g); GG.location = (0, -2.4, 37.2)
    if hortum: c += [boru('hr', [(4.6, 0, 37), (7, -.2, 37), (9.2, -.6, 36), (10.2, -.8, 33.6), (10.2, -.8, 29), (9.7, -.6, 20), (9.4, -.5, 12)], .85, HORM, g), torna('nz', [(0, 6.4), (1.5, 6.4), (1.05, 11), (1.05, 13), (0, 13)], KOLM, g, r=.15, n=32)]; c[-1].location = (9.4, -.5, 0)
    return dict(P=ebeveyn('TAM', *c, *l, GG), K=K, PM=P_, ib=ib)
# ---- KESİT ---- (y >= 0 yarısı)
torna('kgv', [(0, 1.0), (6.4, 1.0), (7.4, 2.2), (7.4, 27.4), (6.6, 30.2), (4.6, 32.2), (2.7, 33.0), (2.7, 34.0), (2.1, 34.0), (2.1, 32.6), (4.2, 31.6), (6.0, 29.8), (6.75, 27.2), (6.75, 2.5), (6.1, 1.7), (0, 1.7)], KIRM, 'ks', True, r=.12)
torna('ket', [(7.42, 0), (7.95, 0), (7.95, 3.6), (7.45, 3.6)], KOLM, 'ks', True, r=.1); torna('kic', [(0, 1.72), (6.0, 1.72), (6.68, 2.6), (6.68, 27.2), (5.95, 29.7), (4.1, 31.5), (2.2, 32.4), (0, 32.4)], GAZH, 'ks', True, GAZH, r=0)
_duz(torna('dtb', [(.78, 3.4), (1.12, 3.4), (1.12, 31.0), (.78, 31.0)], BORM, 'ks', True, r=0)); TZ = _duz(torna('toz', [(1.13, 0), (6.7, 0), (6.7, 1), (1.13, 1)], TOZM, 'ks', True, TOZM, r=0)); TZ.location = (0, .03, 1.75); TZA = _duz(torna('toza', [(0, 1.75), (1.13, 1.75), (1.13, 3.3), (0, 3.3)], TOZM, 'ks', True, TOZM, r=0)); TZA.location = (0, .03, 0)
UST = _duz(torna('tozu', [(1.13, 0), (6.7, 0), (6.7, .25), (4, .55), (1.13, .3)], TOZM, 'ks', True, TOZM, r=0))
v_ = []   # vana gövdesi: sol, sağ alt, sağ üst, arka plaka
for ad, p in (('vs', [(-2.7, 31.2), (-1.35, 31.2), (-1.35, 35.0), (-.62, 35.5), (-.62, 36.1), (-1.2, 36.4), (-1.2, 38.0), (-.36, 38.2), (-.36, 39.6), (-2.7, 39.6)]), ('va', [(2.7, 31.2), (1.35, 31.2), (1.35, 35.0), (.62, 35.5), (.62, 36.1), (2.7, 36.1)]), ('vu', [(2.7, 38.0), (1.2, 38.0), (.36, 38.2), (.36, 39.6), (2.7, 39.6)]), ('ck1', [(2.7, 36.1), (5.4, 36.1), (5.4, 35.7), (2.7, 35.7)]), ('ck2', [(2.7, 38.0), (5.4, 38.0), (5.4, 38.4), (2.7, 38.4)])): v_.append(ekst(ad, p, -.06, 1.4, kesit_malz(VAN), 'ks', .06))
kutu('vb', (-2.7, 1.35, 31.2), (2.7, 2.7, 39.6), VANA2, 'ks', .1); kutu('vb2', (2.6, 1.35, 35.7), (5.4, 2.0, 38.4), VANA2, 'ks', .1); kutu('ybt', (-1.35, .15, 31.1), (-.72, 1.3, 31.5), VAN, 'ks', .03); kutu('ybt2', (.72, .15, 31.1), (1.35, 1.3, 31.5), VAN, 'ks', .03)
VM = ebeveyn('MIL', silx('vm', 34.6, 41.4, .26, 0, MILM, 'ks', x=0, y=.45, eks='Z', n=24), torna('vt', [(0, 34.0), (1.12, 34.0), (1.12, 34.7), (.60, 35.45), (0, 35.45)], TIPA, 'ks', r=.08, n=40)); VM.children[1].location = (0, .5, 0); VY = yaybir(.92, 1., 5, .13, YAYT, 'ks'); VY.location = (0, .55, 31.4)
KK, PK, _ = kollar('ks', True)
HY = [(5.2, 37.05), (6.6, 37.05)] + bez((6.6, 37.05), (10.2, 37.05), (11., 36), (11., 32), 14)[1:] + [(11., 14)]; yarimboru('kh', HY, .62, 1.05, HORM, 'ks'); _duz(torna('knz', [(.62, 7.4), (1.55, 7.4), (1.1, 12.4), (1.1, 14.4), (.62, 14.4)], KOLM, 'ks', True, r=.06)).location = (11., 0, 0)
AKY = Yol([(0, 2.8), (0, 30.6), (1.12, 32.2), (1.18, 34.6), (.30, 35.6), (.42, 36.9), (2.6, 37.05)] + HY + [(11., 7.4)]); TOPA = [ (lambda o: (setattr(o, 'location', (0, 0, -90)), o)[1])(kure('ak', .22, TOZK, 'akg', 10)) for _ in range(300)]; ALTP = [kure('akp', .26, TOZK, 'akg', 10) for _ in range(80)]
rg = np.random.default_rng(4); GZR = rg.random((54, 5)); GZT = [kure('gz', .24, GAZM, 'ks', 14) for _ in GZR]
# ---- KAPALI TÜP (3), DUVARDAKİ (4), ODADAKİ (0), MASADAKİ (2) ----
T3 = tam('dis'); T4 = tam('dvr'); T4['P'].scale = (.34,) * 3; T4['P'].location = (5, 10.6, 15); TR = tam('r0', False); TR['P'].scale = (.32,) * 3; TR['P'].location = (-6.2, -6.4, 2.6); T2 = tam('mas'); T2['P'].scale = (.62,) * 3; T2['P'].location = (0, 9, 18); T2['P'].rotation_euler = (0, 0, .25)
# oda
kutu('yr', (-140, -90, -2), (140, 14, 0), YER, 'oda', 0); kutu('dv', (-140, 14, -2), (140, 16, 90), DUVR, 'oda', 0); kutu('dva', (-140, 13.5, 0), (140, 14.2, 13), DUVA, 'oda', .1); kutu('dvb', (-140, 13.1, 12.6), (140, 14.2, 13.6), ETK, 'oda', .1); [kutu('drz', (x, -90, 0), (x + .16, 14, .04), DUVA, 'oda', 0) for x in range(-90, 91, 12)]; [kutu('drz', (-140, y, 0), (140, y + .16, .04), DUVA, 'oda', 0) for y in range(-60, 13, 12)]
kutu('kpc', (-34, 12.6, 0), (-13, 14.4, 40), ETK, 'oda', .3); kutu('kp', (-32.4, 12.2, 0), (-14.6, 13.4, 38.6), KAPIM, 'oda', .3); boru('kpk', [(-17.4, 12.2, 18), (-17.4, 11, 18), (-20.4, 11, 18)], .35, KROM, 'oda'); kutu('cks', (-31, 12.4, 42.4), (-16, 13.8, 48), CIKM, 'oda', .4); yazi('ÇIKIŞ', 3.6, (-23.5, 12.3, 45.1), 'oda', ETK, ex=.05)
kutu('lvh', (0.4, 13., 32.6), (9.6, 13.9, 38.4), KZL, 'dvr', .3); yazi('YANGIN', 1.75, (5, 12.9, 36.6), 'dvr', ETK, ex=.05); yazi('TÜPÜ', 1.75, (5, 12.9, 34.4), 'dvr', ETK, ex=.05); kutu('ask', (3.4, 12.6, 24), (6.6, 14, 26), KOLM, 'dvr', .2)
AS = 2.35; AD, KF = adam3('adm', GOM); AD.scale = (AS,) * 3; KL = [kol3('adm', GOM, 1.25, 1.75) for _ in range(2)]
BX, BY = 13.5, -2.; torna('kv', [(0, 0), (4.3, 0), (5.6, 10), (5.2, 10), (4.0, .6), (0, .6)], KOVA, 'ats', r=.1, n=56).location = (BX, BY, 0); torna('kvh', [(5.3, 9.6), (5.95, 9.6), (5.95, 10.3), (5.3, 10.3)], KOVA, 'ats', r=.2, n=56).location = (BX, BY, 0); [elips(ETK, 'ats', (1.6, 1.3, 1.2), (BX + 2.6 * math.cos(a), BY + 2.6 * math.sin(a), 9.6), 12) for a in np.arange(5) * 1.26]
def alev1(g): return ebeveyn('ALEV', torna('al1', [(0, -.4), (.9, .5), (1.55, 2.4), (1.5, 4.4), (.9, 7.4), (.3, 9.6), (0, 11)], ALV, g, r=.5, n=24), torna('al2', [(0, .8), (.7, 1.8), (.9, 3.4), (.5, 5.8), (0, 8)], ALI, g, r=.3, n=16))
AL = [alev1('alv') for _ in range(9)]; HR = boru('hr0', [(0, 0, 0)] * 25, .42, HORM, 'r0'); NZ = ebeveyn('NZ', torna('nz0', [(0, -1.6), (.42, -1.6), (.42, .4), (.62, 2.6), (.0, 2.6)], KOLM, 'r0', r=.08, n=28)); PFR = rg.random((95, 5)); PFT = [kure('pf', 1., PUF, 'puf', 14) for _ in PFR]; AI = isik3('alv', (BX - 2, BY - 16, 22), (BX - 6, 4, 10), 10, 9000, (1, .42, .10))
# masa
kutu('ms', (-26, -8, 15.4), (26, 22, 18), TEZ, 'mas', .5); [kutu('msa', (x, y, 0), (x + 3, y + 3, 15.4), TEZ, 'mas', .3) for x in (-24, 21) for y in (-6, 17)]; torna('brd', [(0, 0), (4.4, 0), (4.8, 12), (4.45, 12), (4.1, .5), (0, .5)], CAMB, 'mas', r=.1, n=56).location = (-11.5, -1, 18); torna('brs', [(0, .55), (4.05, .55), (4.38, 9), (0, 9)], SU, 'mas', r=.05, n=56).location = (-11.5, -1, 18); torna('tby', [(0, 0), (6.2, 0), (6.8, 1), (6.4, 1), (5.9, .4), (0, .4)], ETK, 'mas', r=.1, n=56).location = (11.5, -1, 18); YG = torna('yg', [(0, .3), (5.4, .3), (3.6, 1.7), (1.6, 3.6), (0, 4.6)], TOZM, 'mas', r=.4, n=56); YG.location = (11.5, -1, 18); DKR = rg.random((80, 4)); DK = [kure('dk', .20, TOZK, 'mas', 8) for _ in DKR]
isik3('oda', (-10, -96, 84), (0, 0, 14), 46, 33000, (1, .95, .88)); isik3('oda', (60, -60, 60), (0, 0, 16), 40, 13000, (.75, .88, 1)); isik3('oda', (0, -20, 88), (0, 14, 30), 50, 8000); isik3('ks', (-6, -74, 60), (0, 0, 30), 30, 14000); isik3('mas', (24, -70, 70), (0, 0, 22), 34, 22000, (1, .95, .88)); isik3('dis', (30, -70, 50), (0, 0, 22), 30, 12000)
ortam(); yuzey_uygula(haric=('zemin', 'duvar', 'ten', 'sac', 'beyaz', 'cizgi', 'duvr', 'etk', 'ety', 'tozm', 'tozk', 'ysl', 'kzl', 'ibr', 'yer'))
KAM[:] = [(0, 0, q0 - .02, (3, -104, 29), (-1.5, 0, 16.5), (0, -90, 26), (-1.5, 0, 16), 46, 46, 13), (0, q0 - .02, 1, (-3, -50, 23), (-6, -6, 15), (-4, -29, 19.6), (-6.6, -6, 15.4), 46, 46, 8), (1, 0, 1, (3, -84, 44), (0, 0, 25.5), (-3, -74, 40), (0, 0, 25), 46, 46, 12), (2, 0, .42, (16, -104, 34), (-1, 0, 21), (6, -88, 30), (-1, 0, 21), 46, 46, 12), (2, .42, 1, (3, -100, 28), (0, 0, 20), (0, -90, 26), (0, 0, 20), 46, 46, 12),
 (3, 0, 1, (-4, -96, 27), (-.5, 0, 20.5), (3, -90, 25), (-.5, 0, 20.5), 46, 46, 12), (4, 0, 1, (-10, -46, 45), (-3.4, 0, 38.2), (-4, -37, 43), (-3.2, 0, 38.6), 46, 46, 10), (5, 0, 1, (-3, -40, 42), (-2.0, 0, 37.6), (3, -31, 39), (-.6, 0, 36.6), 46, 46, 10), (6, 0, .55, (4, -92, 25), (1, 0, 20), (1, -76, 20), (1.5, 0, 17), 46, 46, 12), (6, .55, 1, (1, -76, 20), (1.5, 0, 17), (4, -80, 28), (2.5, 0, 23), 46, 46, 12),
 (7, 0, 1, (8, -102, 27), (-1, 0, 16), (2, -88, 24), (0, 0, 15), 46, 46, 13), (8, 0, q8b, (2, -34, 40), (-.6, 0, 36.6), (-2, -40, 41), (-1.6, 0, 37), 46, 46, 10), (8, q8b, 1, (-2, -40, 41), (-1.6, 0, 37), (2, -92, 30), (0, 0, 21), 46, 46, 12), (9, 0, 1, (-3, -100, 30), (0, 0, 19), (3, -90, 25), (0, 0, 19), 46, 46, 12),
 (10, 0, q10 - .08, (-6, -92, 30), (-3.4, 8, 21), (0, -50, 28), (1, 9, 24), 46, 46, 13), (10, q10 - .08, 1, (0, -50, 28), (1, 9, 24), (4.8, -5.5, 28.4), (5, 9.8, 27.4), 46, 46, 8), (11, 0, 1, (6, -100, 27), (-1, 0, 15.5), (1, -90, 25), (-.5, 0, 15), 46, 46, 13), (12, 0, 1, (14, -100, 34), (-1, 0, 20), (-8, -92, 30), (-1, 0, 20), 46, 46, 12)]
def kolkur(K, P_, pim, bas, esc=1.):
    K.rotation_euler = (0, lerp(EG0, EG1, bas), 0); e = pim; P_.location = (-3.4 - 5.5 * max(0, e - .45) * 1.8, -10. * e, 42.75 - 9 * max(0, e - .5) ** 1.5 * 2.4); P_.rotation_euler = (.5 * max(0, e - .5), .9 * e * esc, 0)
def kur(f):
    d = S[f]; i, u, s = d['i'], d['u'], d['s']; se = d['set']; t = f / FPS; b = d['bas']; oda = se in (0, 4); HD = Vector((BX, BY, lerp(20., 9.5, d['nis'])))
    for g, v in dict(ortam=not oda, oda=oda, ks=se == 1, akg=se == 1 and d['ak'] > .05, dis=se == 3, dvr=se == 4, mas=se == 2, r0=se == 0, adm=oda, ats=se == 0, alv=se == 0 and d['ates'] > .04, puf=se == 0 and d['puf'] > .02).items(): grup(g, bool(v))
    pim_gorunur = d['pim'] < .97
    if se == 1:
        kolkur(KK, PK, d['pim'], b); [setattr(o, 'hide_render', not pim_gorunur) for o in PK.children]
        z = 2.3 * (math.tan(EG0) - math.tan(lerp(EG0, EG1, b))); VM.location = (0, 0, -z); VY.scale = (1, 1, 2.55 - z); d['ack'] = z; h = max(.02, 21.5 * d['sev']); TZ.scale = (1, 1, h); UST.location = (0, .03, 1.74 + h)
        ts = 1.75 + h + .7; A3 = 31.2 - ts
        for (a1, a2, a3, a4, a5), o in zip(GZR, GZT):
            z = ts + (A3 * ((a1 + .05 * math.sin(t * (2 + 3 * a4) + 6 * a2)) % 1)); r = max(.4, (6.1 if z < 28.5 else 6.1 - (z - 28.5) * 1.35)); x = (1.5 + (r - 1.5) * a2) * (1 if a3 > .5 else -1) + .35 * math.sin(t * (3 + 2 * a5) + 9 * a1); o.location = (x, .5 + 1.2 * a5, z)
        if d['ak'] > .05:
            for n, o in enumerate(TOPA): q = (n / len(TOPA) + t * .42) % 1; x, z = AKY(q); j = GZR[n % 54]; o.location = (x + .42 * (j[0] - .5) + .1 * math.sin(t * 9 + n), .28 + .3 * j[1], z + .5 * (j[2] - .5)); k = .75 + .7 * j[3]; o.scale = (k,) * 3; o.hide_render = bool(i == 5 and q > max(0, (u - q5b - .14) * 5))
            for n, o in enumerate(ALTP): j = PFR[n]; q = (j[0] + t * 1.5) % 1; o.location = (11 + (j[1] - .5) * 3.4 * (.4 + q), .2 + (j[2] - .5), 7.2 - 8.5 * q); k = .7 + 1.7 * q; o.scale = (k,) * 3; o.hide_render = i == 5
    elif se == 3: T3['P'].rotation_euler = (0, 0, d['don']); kolkur(T3['K'], T3['PM'], 0, 0)
    elif se == 4:
        kolkur(T4['K'], T4['PM'], 0, 0); T4['ib'].rotation_euler = (0, .10 + .05 * math.sin(s * 5), 0); AD.location = (-13.4, 0, 0); AD.rotation_euler = (0, 0, PI / 2 * 1.35); KF.rotation_euler = (.0, 0, -.1 + .06 * math.sin(s * 2)); [kol_ayar(k, p, q, w) for k, p, q, w in zip(KL, ((-12, -4.4, 13.6), (-11, 3.6, 13.6)), ((-10.4, -6.6, 6.4), (-2.2, 6.4, 18)), ((-1, -1, -.5), (0, -1, -3)))]
    elif se == 2:
        for (a1, a2, a3, a4), o in zip(DKR, DK): q = (a1 + t * 1.3) % 1; o.location = (11.5 + (a2 - .5) * 1.5, -1 + (a3 - .5) * 1.5, 46 - 23.6 * q ** 1.3)
        k = .72 + .28 * u; YG.scale = (.8 + .2 * u, .8 + .2 * u, k)
    if se == 0:
        kolkur(TR['K'], TR['PM'], d['pim'], b); [setattr(o, 'hide_render', not pim_gorunur) for o in TR['PM'].children]; AD.location = (-15.5, 1, 0); AD.rotation_euler = (0, 0, PI / 2 * .80); KF.rotation_euler = (.03, 0, .05 * math.sin(s * 2.4)); NB = Vector((1.2, -5.6, 14.6 + .10 * math.sin(s * 9) * d['puf'])); yn = (HD - NB).normalized(); NZ.location = NB; NZ.rotation_euler = yn.to_track_quat('Z', 'Y').to_euler(); W = TR['P'].matrix_world; bpy.context.view_layer.update(); W = TR['P'].matrix_world; h0 = W @ Vector((4.6, 0, 37)); h1 = NB - yn * 1.5; c1 = h0 + Vector((4.4, 0, .4)); c2 = h1 - yn * 5 + Vector((0, 0, -3.4))
        for q, p in zip(np.linspace(0, 1, 25), HR.data.splines[0].points): v = h0 * (1 - q) ** 3 + c1 * 3 * q * (1 - q) ** 2 + c2 * 3 * q * q * (1 - q) + h1 * q ** 3; p.co = (*v, 1)
        el = W @ (TR['K'].matrix_basis @ Vector((-9, 0, .4))); kol_ayar(KL[0], (-13., -4.2, 13.8), el + Vector((0, 0, .2)), (0, -1.4, -2.6)); kol_ayar(KL[1], (-12.4, 4.6, 13.8), NB - yn * .9 + Vector((-.2, .4, -.3)), (0, 1.5, -2.4)); a = d['ates']
        for n, o in enumerate(AL):
            r1, r2, r3 = PFR[n][:3]; w = n * 2.4; k = a * (.75 + .5 * r1) * (1 + .18 * math.sin(t * (9 + 4 * r2) + 6 * r3)); kk = 1.15 if n == 0 else .95; o.location = (BX + (2.9 * math.cos(w) if n else 0), BY + (2.6 * math.sin(w) if n else 0), 9.2); o.scale = (kk * (.35 + .65 * a), kk * (.35 + .65 * a), max(.02, k * (1.25 if n == 0 else .95))); o.rotation_euler = (0, .10 * math.sin(t * 7 + n), 0)
        AI.data.energy = 9000 * a * (1 + .15 * math.sin(t * 21)); L = (HD - NB).length
        for n, (r1, r2, r3, r4, r5) in enumerate(PFR):
            o = PFT[n]; q = (r1 + t * (.75 + .25 * r2)) % 1; bas0 = (s - q / .85) if i == 7 else (u - .14) * D[i] - q / .85; v = d['puf'] if bas0 > 0 else 0
            if q < .55: k = q / .55; p = NB + yn * (3 + (L - 3) * k) + Vector(((r3 - .5), (r4 - .5), (r5 - .5))) * 4.2 * k; r = .35 + 2.0 * k
            else: k = (q - .55) / .45; an = 2 * PI * r3; p = HD + Vector((math.cos(an) * (2 + 9 * k * r4), math.sin(an) * (2 + 6 * k * r4), (r5 - .35) * 9 * k + 1)); r = 2.3 + 2.6 * k
            r *= v * (1 if q < .85 else (1 - q) / .15); o.location = p; o.scale = (max(.001, r),) * 3; o.hide_render = bool(r < .02)
    O.kamera(d, .97, d['sars']); bpy.context.view_layer.update(); W3 = lambda o, v: tuple(o.matrix_world @ Vector(v)); lv = lerp(EG0, EG1, b); lz = -z_ if (z_ := d.get('ack', 0.)) else 0.
    ANK.clear(); ANK.update(pim=(-3.4, -1.2, 42.7), halka=(-3.4, -2.9, 40.9), kol=(2.3 - 11 * math.cos(lv), -1, 41.2 + 11 * math.sin(lv)), kapak=(-.5, -.6, 34.7 + lz), yay=(.8, -.4, 32.6), mil=(.1, -.3, 40.3 + lz), gaz=(-4.2, 0, 27), toz=(-4.4, 0, 9), dip=(0, 0, 3.4), boru=(1., 0, 16), agiz=(11, 0, 9), seviye=(0, 0, 1.75 + 21.5 * d['sev']), pim0=W3(TR['PM'], (0, -2.9, -1)), kol0=W3(TR['K'], (-10, 0, 0)), tepe=(BX, BY, 21), dibi=(BX - 2, BY - 3, 9.8), nz0=tuple(NZ.location), kafa0=(-14, -3, 24), gos=W3(T4['P'], (0, -4.2, 37.2)), dtup=W3(T4['P'], (0, -7, 14)), su=(-11.5, -5, 23), tozy=(11.5, -4, 21.5), cikis=(-23, 12, 42), ayak=(-13, -2, .6), kova=(BX, BY - 4, 3)); d['z_'] = 0
    return d
def stilli(d):
    i, s, dd, u = d['i'], d['s'], D[d['i']], d['u']
    return (i == 3 and s > 1.5) or (i == 4 and 1.4 < s < .55 * dd) or (i == 6 and s > .55 * dd + .7) or (i == 8 and s > q8b * dd + 1.0) or (i == 9 and s > q9 * dd + .7) or (i == 11 and s > q11b * dd + .7) or (i == 12 and s < 1.9)
if __name__ == '__main__': calistir(kur, stilli, ('set', 'pim', 'bas', 'sev', 'ak', 'ates', 'puf', 'nis'))
