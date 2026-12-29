"""Makinenin İçinde 17 · Mutfak tartısı. Kaynak: Wikipedia 'Load cell' (dört gerinim teli, Wheatstone köprüsü, çekmede direnç artar, basmada azalır, aşırı yükte kalıcı bozulma), SparkFun 'Strain Gauge Basics', Rice Lake Load Cell Handbook (T1-T2 çekme, C1-C2 basma), Loadstar RRP1 veri sayfası (tam yükte sehim en çok 0,4 mm; aşırı yük sınırı %150). Hesap: 0,4 mm / 5.000 g = 0,00008 mm; saç teli ≈0,08 mm → binde bir. Bükülme görünsün diye büyütülmüştür. Çubuk x boyunca: sol uç gövdeye, sağ uç tabağa bağlı; kamera -y."""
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
MZ, MS = 19., .42; Z = 26.; ZB = 36.; SB = 1.72
q1 = Q(1, 'aslında'); q4 = Q(4, 'koyunca'); q5 = Q(5, 'bükülen'); q9 = .46; q10a = Q(10, 'sıfırla'); q10b = Q(10, 'geriye', 0, -1)
if q10b < 0: q10b = Q(10, 'ekranda', 0, .7)
q11 = Q(11, 'çubuk')
def ham(t):
    """set 0 mutfak · 1 açık tartı · 2 büyük çubuk · 3 iki tel · 4 saç teli | dl: bükülme 0-1 · ac: tabak kalkışı · gr: ekrandaki sayı · tz: tuz yığını · un"""
    i, u, s = seg(t); d = dict(i=i, u=u, s=s, set=1, dl=0., ac=0., gr=0., tz=0., tkap=0, el=0., yay=0, kes=1, elma=0., un=0., kase=0, hata=0., pat=0., sars=0., tel=0.)
    if i == 0: d.update(set=0, kes=0, tkap=1, tz=sm(.10, .5, u), gr=1. if u > .30 else 0., el=1.)
    elif i == 1: d.update(set=0, kes=1, yay=1 if u < q1 - .02 else 0, dl=.5 - .5 * math.cos(s * 3.2), gr=1., tz=1.)
    elif i == 2: d.update(kes=0 if u < .42 else 1, tkap=1, ac=eo(.52, .95, u))
    elif i == 3: d.update(ac=.45)
    elif i == 4: e = sm(q4, q4 + .10, u); b = sm(q4 + .09, q4 + .24, u); d.update(elma=e, dl=b * (1 + .10 * math.exp(-max(0, u - q4 - .24) * 22) * math.sin((u - q4) * 70)), gr=round(150 * b))
    elif i == 5: d.update(set=2, dl=sm(q5, q5 + .20, u) * (.86 + .14 * math.cos(max(0, u - q5 - .2) * D[5] * 2.4)))
    elif i == 6: d.update(set=3, tel=1.)
    elif i == 7: d.update(set=2, dl=.55 + .45 * math.sin(s * 1.9 - .9))
    elif i == 8: d.update(elma=1., dl=1., gr=round(150 * sm(.42, .80, u)))
    elif i == 9: d.update(set=1 if u < q9 else 4, tz=1., gr=1., dl=.06)
    elif i == 10: f = sm(q10b - .06, .96, u); d.update(set=0, kes=0, kase=1, gr=350. if u < q10a + .04 else round(250 * f), un=f, el=2.)
    elif i == 11: b = sm(.16, .34, u); d.update(set=0 if u < q11 - .02 else 1, kes=0 if u < q11 - .02 else 1, hata=b, el=3., dl=1.9 if u >= q11 - .02 else b, sars=.10 * b * (u < q11), gr=-1.)
    elif i == 12: q = .5 - .5 * math.cos(s * 2 * PI / max(2., D[i])); d.update(pat=q, ac=q, dl=.5 * (1 - q), gr=0.)
    return d
S = [ham(f / FPS) for f in range(NF)]
def saydam(ad, c, al, em=0., ro=.08):
    m, b = mat(ad, c, 0, ro, .5, em); b.inputs['Alpha'].default_value = al; return m
def bs(m): return next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs
GOV = mat('govde', (.90, .91, .90), 0, .32, .5)[0]; GOVK = mat('govk', (.03, .30, .38), 0, .4, .4)[0]; TBK = mat('tabak', (.72, .75, .78), 1, .20, var=.04, bs=5)[0]; ALU = mat('alu', (.60, .64, .70), 1, .34)[0]
FILM = [mat(f'film{k}', (.92, .62, .16), 0, .35, .4, .0)[0] for k in range(4)]; TELM = mat('telm', (.55, .16, .05), 1, .25)[0]; PCB = mat('pcb', (.01, .24, .10), 0, .4, .5)[0]; CIPM = mat('cipm', (.015, .016, .02), 0, .3, .5)[0]; LCD = mat('lcd', (.30, .62, .42), 0, .3, .3, .55)[0]; LCDY = mat('lcdy', (.01, .03, .02), 0, .5)[0]; VIDA = mat('vida', (.45, .47, .50), 1, .25)[0]; YAYT = mat('yayt', (.96, .50, .04), .2, .32, .5)[0]; BLOK = mat('blok', (.05, .22, .55), .2, .36, .4)[0]
FAY = mat('fayans', (.50, .68, .70), 0, .22, .5)[0]; DERZ = mat('derz', (.34, .40, .42), 0, .8)[0]; DOLAP = mat('dolap', (.10, .26, .30), 0, .45, .2)[0]; TEZ = mat('tezgah', (.55, .36, .20), 0, .35, .3, bump=.1, bs=4, var=.1)[0]; GOM = mat('gomlek', (.86, .34, .05), 0, .7, bump=.2, bs=4)[0]; TUZ = mat('tuz', (.95, .96, 1), 0, .5, 0, .25)[0]; UNM = mat('unm', (.96, .93, .85), 0, .9, 0, .12)[0]; KASM = mat('kase', (.05, .40, .62), 0, .22, .8)[0]
ELM = mat('elma', (.70, .02, .02), 0, .22, .8, var=.05)[0]; YAPR = mat('yaprak', (.07, .40, .08), 0, .6)[0]; SAP = mat('sap', (.16, .08, .03), 0, .8)[0]; SACM = mat('sactel', (.16, .07, .03), 0, .42, .3, bump=.5, bs=1.2, aniso=(3.2, .25, .25))[0]; SACI = mat('sacic', (.42, .20, .09), 0, .6, bump=.3, bs=2)[0]; BAKC = saydam('bakc', (1, .42, .12), .34); ELK = mat('elek', (.25, .75, 1), 0, .3, 0, 3.2)[0]; ISRT = mat('isrt', (1, .80, .10), 0, .4, 0, .8)[0]; DUG = mat('dug', (.85, .05, .03), 0, .3, .6)[0]; KBL = [mat(f'kbl{k}', c, 0, .4, .3)[0] for k, c in enumerate(((.8, .03, .02), (.02, .02, .025), (.85, .85, .82), (.02, .45, .12)))]
# ---- ÇUBUK (ortası delikli, S biçiminde bükülür) ----
XA, XB, HH, YA, YB = -17., 9., 2.3, .4, 5.4; DLM = 1.35; GX = (-8.2, .2)       # iki ince bölge
def delik(x):
    v = 0.
    for c in GX: v = max(v, math.sqrt(max(0, 1.85 ** 2 - (x - c) ** 2)))
    if GX[0] < x < GX[1]: v = max(v, .62)
    return v
class Cubuk:
    """dl: 0 düz, 1 tam yük. Sol uç sabit, sağ uç iner; ince yerlerde üst-sol uzar, üst-sağ kısalır (altta tersi)"""
    def __init__(s, g, ofs=0):
        xs = sorted(set([round(x, 3) for x in np.linspace(XA, XB, 105)] + [round(c + q * 1.85, 3) for c in GX for q in np.sin(np.linspace(-PI / 2, PI / 2, 17))])); s.n = len(xs); V = []; F = []
        for x in xs:
            h = delik(x)
            for y in (YA, YB): V += [(x, y, HH), (x, y, h), (x, y, -h), (x, y, -HH)]
        for k in range(s.n - 1):
            a, b = 8 * k, 8 * k + 8; F += [(a, b, b + 1, a + 1), (a + 2, b + 2, b + 3, a + 3), (a + 4, a + 5, b + 5, b + 4), (a + 6, a + 7, b + 7, b + 6), (a, a + 4, b + 4, b), (a + 3, b + 3, b + 7, a + 7)]
            if delik(xs[k]) + delik(xs[k + 1]) > 1e-4: F += [(a + 1, b + 1, b + 5, a + 5), (a + 2, a + 6, b + 6, b + 2)]
        e = 8 * (s.n - 1); F += [(0, 1, 5, 4), (2, 3, 7, 6), (e, e + 4, e + 5, e + 1), (e + 2, e + 6, e + 7, e + 3)]
        s.o = nesne('cubuk', V, F, [ALU], None, True); import bmesh; bm = bmesh.new(); bm.from_mesh(s.o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(s.o.data); bm.free(); ekle(s.o, g); s.v = np.array([tuple(v.co) for v in s.o.data.vertices])
        s.film = []; s.tel = []; s.kab = []; L = 1.75
        for k, (c, yon) in enumerate(((GX[0], 1), (GX[1], 1), (GX[0], -1), (GX[1], -1))):
            xx = np.linspace(c - L, c + L, 13); W = []; F2 = []
            for x in xx: W += [(x, YA - .10, yon * (HH + .02)), (x, YA - .10, yon * (HH + .30)), (x, YB - .5, yon * (HH + .30)), (x, YB - .5, yon * (HH + .02))]
            for j in range(12):
                a, b = 4 * j, 4 * j + 4; F2 += [(a + q, a + (q + 1) % 4, b + (q + 1) % 4, b + q) for q in range(4)]
            F2 += [(0, 1, 2, 3), (48, 49, 50, 51)]; o = nesne('film', W, F2, [FILM[k + 0]], None, False); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); ekle(o, g); s.film.append((o, np.array([tuple(v.co) for v in o.data.vertices])))
            p = []; ys = np.linspace(YA + .5, YB - 1.1, 7)
            for j, y in enumerate(ys):
                r = np.linspace(-1, 1, 7) * (L - .35); p += [(c + q, y, yon * (HH + .36)) for q in (r if j % 2 == 0 else r[::-1])]
            o = boru('ztel', p, .115, TELM, g); s.tel.append((o, np.array(p)))
        s.kup = ebeveyn('CB', s.o, *[q[0] for q in s.film + s.tel]); s.son = None
    def esle(s, P, dl):
        t = np.clip((P[:, 0] + 10.6) / 13.2, 0, 1); w = -DLM * dl * t * t * (3 - 2 * t); dw = -DLM * dl * 6 * t * (1 - t) / 13.2; Q_ = P.copy(); Q_[:, 0] -= P[:, 2] * dw; Q_[:, 2] += w; return Q_
    def kur(s, dl):
        if s.son == dl: return
        s.son = dl; s.o.data.vertices.foreach_set('co', s.esle(s.v, dl).astype(np.float32).ravel()); s.o.data.update()
        for o, v in s.film: o.data.vertices.foreach_set('co', s.esle(v, dl).astype(np.float32).ravel()); o.data.update()
        for o, v in s.tel:
            for p, q in zip(o.data.splines[0].points, s.esle(v, dl)): p.co = (*q, 1)
            o.data.update_tag()
def renk(dl):
    """uzayan kırmızı, kısalan mavi"""
    a = min(1., abs(dl))
    for k, m in enumerate(FILM):
        uz = k in (0, 3); c = (.98, .10, .04) if uz else (.06, .32, 1); b = bs(m); I = b['Base Color']
        for l in list(I.links): m.node_tree.links.remove(l)
        I.default_value = (*[lerp(x, y, a) for x, y in zip((.92, .62, .16), c)], 1); b['Emission Color'].default_value = (*c, 1); b['Emission Strength'].default_value = .45 * a
# ---- AÇIK TARTI ---- taban z=0
KZ = 5.2; k_ = []
def k(o): k_.append(o); return o
for ad, a, b in (('tb', (-27, 0, 0), (31, 15, 1.1)), ('sol', (-27, 0, 1), (-25.8, 15, 8)), ('sag', (29.8, 0, 1), (31, 15, 8)), ('ust', (16.6, 0, 7.4), (31, 15, 8.4)), ('ara', (15.6, 0, 6.2), (16.8, 15, 8.4))): k(kutu(ad, a, b, GOV, 'k', .12))
k(kutu('arka', (-26, 13.6, 1), (30, 15, 8), GOVK, 'k', .05))
for ad, a, b in (('tbk', (-27, -.06, 0), (31, .02, 1.1)), ('solk', (-27, -.06, 1.1), (-25.8, .02, 8)), ('sagk', (29.8, -.06, 1.1), (31, .02, 7.4)), ('ustk', (16.6, -.06, 7.4), (31, .02, 8.4))): k(kutu(ad, a, b, GOVK, 'k', 0))
[k(silx('ayak', -1.2, .05, 1.7, 0, KOYU, 'k', x=x, y=4, eks='Z', n=32)) for x in (-22, 26)]
k(kutu('blok1', (-17, .4, 1.1), (-11.2, 5.4, KZ - HH), BLOK, 'k', .15)); CB1 = Cubuk('k'); CB1.kup.location = (0, 0, KZ); k_.append(CB1.kup)
[k(silx('vd', KZ + HH, KZ + HH + .7, .95, 0, VIDA, 'k', x=x, y=2.9, eks='Z', n=6)) for x in (-15.6, -12.8)]
TB = [kutu('tabak', (-25, -.1, 10.6), (15.4, 14.4, 11.9), TBK, 'kt', .4), kutu('tabk', (4.2, .5, KZ + HH), (8.8, 5.3, 10.6), BLOK, 'kt', .15), kutu('tabb', (-19, .8, 9.8), (11, 13, 10.6), GOVK, 'kt', .2), *[silx('vd2', KZ - HH - .7, KZ - HH, .95, 0, VIDA, 'kt', x=x, y=2.9, eks='Z', n=6) for x in (5.2, 7.8)]]; TBE = ebeveyn('TABAK', *TB); k_.append(TBE)
k(kutu('pcb', (17.4, 7, 1.5), (29.2, 7.5, 7.1), PCB, 'k', .05)); CIP = k(kutu('cip', (20.6, 6.1, 2.7), (25, 7, 6.1), CIPM, 'k', .12)); [k(kutu('bck', (x, 6.5, z), (x + .3, 6.9, z + .7), PIRINC, 'k', 0)) for z in (2.1, 6.0) for x in np.arange(20.9, 24.8, .62)]; [k(kutu('dir', (x, 6.4, z), (x + .9, 7, z + .5), PIRINC, 'k', .05)) for x, z in ((18, 2.4), (18, 4), (18, 5.6), (26.4, 2.4), (27.6, 4.4), (26.4, 5.8))]
KY = []
for n, (x, zz) in enumerate(((GX[0] + 1.7, HH + .3), (GX[1] + 1.7, HH + .3), (GX[0] + 1.7, -HH - .3), (GX[1] + 1.7, -HH - .3))):
    p = [(x, 5.2, KZ + zz), (x + 1, 6.4, KZ + zz * 1.15), (9.6, 6.8, KZ + zz * .75), (13.4, 6.4, KZ - .4 + .5 * n - .8), (17.6, 6.4, 2.6 + 1.05 * n)]; o = boru('kbl', [tuple(np.array(p[0]) * 0 + np.array([np.interp(q, np.linspace(0, 1, 5), [w[c] for w in p]) for c in range(3)])) for q in np.linspace(0, 1, 33)], .2, KBL[n], 'k'); k(o); KY.append([tuple(q.co)[:3] for q in o.data.splines[0].points])
YAY = k(boru('yay', [(-4 + 3.6 * math.cos(2 * PI * q / 16), 4.4 + 3.6 * math.sin(2 * PI * q / 16), 1.3 + 8.4 * q / 112) for q in range(113)], .55, YAYT, 'yay'))
def ekran(g):
    e = [kutu('ek', (-7, -.9, -4.4), (7, .9, 4.4), KOYU, g, .7), kutu('elc', (-6, -1.15, -3.2), (6, -.8, 3.2), LCD, g, .25)]; y = yazi('0', 4.6, (0, -1.2, 0), g, LCDY, ex=.02); y.data.align_x = 'RIGHT'; y.location.x = 2.6; b = yazi('g', 3.0, (4.4, -1.2, -.5), g, LCDY, ex=.02); E = ebeveyn('EKR', *e, y, b); E.rotation_euler = (-.42, 0, 0); E.location = (23.4, -2.2, 12.6); a = kutu('eka', (20.6, -1.6, 8), (26.2, 1.6, 10.4), KOYU, g, .3); return E, a, y
EK1, EA1, EY1 = ekran('k'); k_ += [EK1, EA1]
ELMA = ebeveyn('ELMA', *[elips(ELM, 'elma', (5.4, 5.2, 4.9), (0, 0, 4.8), 48)], boru('sp', [(0, 0, 9), (.3, 0, 10.4), (1.0, 0, 11.6)], .3, SAP, 'elma'), elips(YAPR, 'elma', (1.9, .9, .22), (2.6, 0, 11.0), 24)); k_.append(ELMA)
TZY = torna('tuzy', [(0, 0), (3.4, 0), (2.2, .7), (1.0, 1.7), (0, 2.1)], TUZ, 'tuz', r=.2, n=48); k_.append(TZY); KES = ebeveyn('KESIT', *k_)
# ---- KAPALI TARTI ----
d_ = [kutu('dg', (-27, -15, 0), (31, 15, 8.4), GOV, 'd', 1.6), kutu('dgk', (-27.2, -15.2, 1.4), (31.2, 15.2, 3), GOVK, 'd', .5), kutu('dt0', (-19, -12, 8), (11, 12, 10.7), GOVK, 'd', .3)]; DT = kutu('dt', (-25, -14.4, 10.6), (15.4, 14.4, 11.9), TBK, 'd', .5); d_.append(DT); BTN = silx('btn', 8.2, 9.2, 2.0, 0, DUG, 'd', x=23.4, y=-10.4, eks='Z', n=40); d_.append(BTN); EK2, EA2, EY2 = ekran('d'); EK2.location.y += 1.; d_ += [EK2, EA2]; DIS = ebeveyn('DIS', *d_)
# ---- MUTFAK ----
kutu('mzem', (-90, -90, -1), (90, 44, 0), TEZ, 'mut', 0); kutu('mduv', (-90, 42.6, 0), (90, 44, 110), DERZ, 'mut', 0)
for a in range(-7, 7):
    for b in range(1, 10): kutu('fay', (a * 10 + .25, 42, b * 10 + .25), (a * 10 + 9.75, 42.8, b * 10 + 9.75), FAY, 'mut', .25)
kutu('dol', (-80, -3, 0), (80, 20, MZ - 1.8), DOLAP, 'mut', .3); [kutu('dkp', (x, -4, 1.4), (x + 21, -3, MZ - 3.4), DOLAP, 'mut', .4) for x in (-55, -33, -11, 11, 33)]; [boru('dkl', [(x, -5, 12), (x + 6, -5, 12)], .35, KROM, 'mut') for x in (-47, -25, -3, 19, 41)]; kutu('tzg', (-80, -5, MZ - 1.8), (80, 22, MZ), TEZ, 'mut', .4)
kutu('raf', (-34, 34, 66), (34, 42, 67.4), TEZ, 'mut', .3); [silx('bar', 67.4, 67.4 + h, r, 0, m, 'mut', x=x, y=38, eks='Z') for x, h, r, m in ((-26, 8, 3, KRMZ), (-17, 11, 3.4, GOVK), (15, 7, 2.6, SARI), (24, 10, 3.2, KASM))]
silx('kvn', MZ, MZ + 9, 3.2, 0, KASM, 'mut', x=-19, y=14, eks='Z'); [boru('ksk', [(-19 + a, 14 + b, MZ + 6), (-19 + 2.4 * a, 14 + b, MZ + 19 + c)], .5, m, 'mut') for a, b, c, m in ((-1, .6, 0, TEZ), (.2, -.8, 2, CELIK), (1.2, .5, -1, SAP))]; [elips(TEZ if n == 0 else CELIK, 'mut', (1.8, .7, 2.6), p, 20) for n, p in enumerate(((-21.4, 14.6, MZ + 20), (-18.5, 13.2, MZ + 22)))]
silx('tzk', MZ, MZ + 6, 2.2, 0, BEYAZP, 'mut', x=19, y=11, eks='Z'); silx('tzk2', MZ + 6, MZ + 7.4, 2.3, 0, CELIK, 'mut', x=19, y=11, eks='Z')
ADM, KF = adam3('adam', GOM); ADM.scale = (3.1,) * 3; ADM.location = (0, 29, 9); KL = [kol3('adam', GOM, 1.7, 2.1) for _ in range(2)]; PRM = [elips(TEN, 'adam', (.75, .75, 1.3), (0, 0, 0), 16) for _ in range(3)]
TNE = [kure('tn', .22, TUZ, 'tane', 8) for _ in range(46)]; rg = np.random.default_rng(5); TNR = [(rg.random(), rg.normal(), rg.normal()) for _ in TNE]
KASE = torna('kase', [(0, 0), (4, 0), (4.4, .7), (8.2, 5.2), (9.4, 9.6), (8.8, 9.6), (7.6, 5.6), (4., 1.3), (0, 1.3)], KASM, 'kase', r=.25); UNY = torna('uny', [(0, 0), (6.9, 0), (4.6, 1.2), (2., 2.5), (0, 3.0)], UNM, 'un', r=.4, n=48); UNS = silx('uns', 0, 1, .85, 0, UNM, 'unak', x=0, eks='Z', n=20); UNP = ebeveyn('UNP', kutu('unp', (-5, -3.4, 0), (5, 3.4, 13), BEYAZP, 'unak', 1.), kutu('unp2', (-5.1, -3.5, 4), (5.1, 3.5, 9), GOM, 'unak', .6))
# ---- BÜYÜK ÇUBUK ----
CB2 = Cubuk('b'); BYE = ebeveyn('BYE', CB2.kup, kutu('bdv', (-24, -3, -9), (-17, 9, 9), BLOK, 'b', .6), kutu('bd2', (-17.2, -.4, -HH - 1.6), (-12.4, 6.2, -HH), BLOK, 'b', .2), kutu('bd3', (-17.2, -.4, HH), (-12.4, 6.2, HH + 1.6), BLOK, 'b', .2), *[silx('bvd', HH + 1.6, HH + 2.4, .9, 0, VIDA, 'b', x=-14.8, y=y, eks='Z', n=6) for y in (1.4, 4.4)]); BYE.scale = (SB,) * 3; BYE.location = (5.5, 0, ZB)
AGR = ebeveyn('AGR', kutu('agb', (4.4, -.2, 0), (9.4, 6, 1.), BLOK, 'b', .15), torna('agr', [(0, 1), (4.2, 1), (4.2, 6.6), (3.4, 7.4), (1.3, 7.4), (1.3, 8.6), (1.9, 9.2), (1.9, 10), (0, 10)], PIRINC, 'b', r=.3)); AGR.children[1].location = (6.9, 2.9, 0); AGR.parent = BYE
# ---- İKİ TEL ----
TELS = []
for n, zz in enumerate((52., 27.)):
    tb = silx('tl', -.5, .5, 1, 0, BAKC, 't', n=56); ic = silx('tli', -.5, .5, .06, 0, TELM, 't', n=12); uc = [ebeveyn('UC', kutu('uc', (-3, -5, -5), (3, 5, 5), DUG if n == 0 else BLOK, 't', .8)) for _ in (0, 1)]; el = [kure('elk', .74, ELK, 't', 14) for _ in range(16)]; TELS.append((tb, ic, uc, el, zz))
ER = [(rg.random(), rg.normal() * .30, rg.normal() * .30) for _ in range(16)]
# ---- SAÇ TELİ ----
ST = ebeveyn('SAC', silx('sac', -90, 22, 12, 0, SACM, 's', n=96), silx('saci', 21.9, 22.1, 11.2, 0, SACI, 's', n=96), silx('sacm', 22.05, 22.25, 3.6, 0, SACM, 's', n=48), *[torna('pul', [(11.8, x), (12.5 + .1 * (j % 3), x + .3), (11.8, x + 5.5)], SACM, 's', r=.05, n=72) for j, x in enumerate(np.arange(-88, 16, 5.2))]); ST.location = (-2, 14, 38); ST.rotation_euler = (0, -.16, -.42)
for o in ST.children:
    if o.name.startswith('pul'): o.rotation_euler = (0, PI / 2, 0)
AD4, KF4 = adam3('s', GOM); AD4.scale = (1.5,) * 3; AD4.location = (12, -8, 0); KL4 = [kol3('s', GOM, .85, 1.2) for _ in range(2)]
PUL = [kure('pls', .42, ELK, 'pls', 12) for _ in range(20)]
kutu('sehp', (-32, -8, Z - 4), (36, 19, Z - 1.2), KOYU, 'sehpa', .5); [kutu('sehb', (x - 1.6, 3, 0), (x + 1.6, 8, Z - 4), KOYU, 'sehpa', .4) for x in (-24, 28)]
kutu('bsh', (-39, -1, 0), (-30, 14, ZB - 15), KOYU, 'b', .6)
isik3('mut', (-34, -70, 78), (0, 8, 26), 40, 46000); isik3('mut', (44, -46, 60), (0, 10, 26), 36, 22000, (.86, .93, 1)); isik3('mut', (0, 20, 96), (0, 40, 40), 40, 16000); isik3('k', (4, -50, Z + 26), (0, 0, Z + 5), 24, 8000); isik3('b', (6, -60, ZB + 34), (0, 0, ZB), 26, 14000); isik3('t', (0, -60, 60), (0, 0, 38), 30, 12000); isik3('s', (20, -60, 66), (0, 6, 36), 30, 20000)
ortam(); yuzey_uygula(haric=('zemin', 'duvar', 'ten', 'sac', 'beyaz', 'cizgi', 'derz', 'fayans', 'lcd', 'lcdy', 'tuz', 'unm', 'elek', 'alu', 'film0', 'film1', 'film2', 'film3'))
KAM[:] = [(0, 0, .45, (6, -46, 39), (0, 6, 27), (5, -52, 40), (0, 8, 28), 46, 46, 11), (0, .45, 1, (5, -52, 40), (0, 8, 28), (0, -76, 43), (0, 10, 30.5), 46, 46, 12), (1, 0, 1, (3, -58, 34), (1, 4, 24), (0, -48, 30), (1, 4, 23.4), 44, 42, 11),
 (2, 0, .42, (-30, -146, Z + 46), (2, 0, Z + 3), (-18, -136, Z + 34), (2, 0, Z + 3), 44, 44, 12), (2, .42, 1, (-10, -140, Z + 30), (2, 0, Z + 8), (0, -134, Z + 24), (2, 0, Z + 9), 44, 44, 12), (3, 0, 1, (0, -136, Z + 24), (2, 0, Z + 6), (4, -130, Z + 21), (2, 0, Z + 6), 44, 44, 12),
 (4, 0, .45, (8, -138, Z + 20), (2, 0, Z + 9), (4, -124, Z + 15), (1, 0, Z + 8), 44, 44, 12), (4, .45, 1, (4, -124, Z + 15), (1, 0, Z + 8), (-3, -74, Z + 9), (-4, 0, Z + 6), 44, 44, 11), (5, 0, 1, (14, -124, ZB + 40), (0, 0, ZB - 1), (4, -112, ZB + 30), (0, 0, ZB - 1), 44, 44, 12), (6, 0, 1, (12, -124, 50), (0, 0, 38), (-4, -118, 46), (0, 0, 38), 46, 46, 12),
 (7, 0, 1, (-6, -122, ZB + 28), (0, 0, ZB + 2), (10, -118, ZB + 34), (0, 0, ZB + 2), 46, 46, 12), (8, 0, .40, (4, -70, Z + 14), (11, 2, Z + 5), (17, -54, Z + 9), (19, 2, Z + 6), 44, 44, 10), (8, .40, 1, (17, -54, Z + 9), (19, 2, Z + 6), (21, -60, Z + 14), (21, 0, Z + 8), 44, 44, 10),
 (9, 0, q9, (-20, -72, Z + 26), (-3, 2, Z + 8), (-10, -60, Z + 19), (-3, 2, Z + 8), 44, 44, 10), (9, q9, 1, (30, -128, 54), (0, 4, 27), (16, -118, 48), (0, 4, 27), 46, 46, 12), (10, 0, 1, (8, -66, 46), (1, 8, 29), (2, -62, 43), (1, 8, 28.5), 46, 46, 11),
 (11, 0, q11 - .02, (10, -78, 44), (0, 10, 29), (5, -66, 40), (0, 10, 28), 46, 46, 12), (11, q11 - .02, 1, (-6, -92, Z + 12), (-2, 0, Z + 6), (-4, -72, Z + 9), (-4, 0, Z + 6), 44, 44, 11), (12, 0, 1, (-20, -142, Z + 34), (2, 0, Z + 7), (12, -138, Z + 26), (2, 0, Z + 7), 45, 45, 12)]
def kur(f):
    d = S[f]; i, u, s = d['i'], d['u'], d['s']; se = d['set']; t = f / FPS; mut = se == 0; kes = se in (0, 1) and bool(d['kes']); dis = se in (0, 1) and not d['kes']
    for g, v in dict(ortam=not mut, mut=mut, adam=mut, k=kes, kt=kes, yay=kes and d['yay'], d=dis, elma=kes and d['elma'] > .001, tuz=se in (0, 1) and d['tz'] > .01, tane=i == 0 and .08 < u < .55, kase=mut and d['kase'], un=mut and d['un'] > .02, unak=mut and i == 10 and u > q10b - .16, b=se == 2, t=se == 3, s=se == 4, pls=se == 1 and i == 8, sehpa=se == 1).items(): grup(g, bool(v))
    ab = (0, 6, MZ + .5) if mut else (0, 0, Z); sc_ = MS if mut else 1.; KES.location = DIS.location = ab; KES.scale = DIS.scale = (sc_,) * 3; dl = d['dl']
    if kes:
        cb = 0. if d['yay'] else dl; CB1.kur(round(cb, 4)); renk(cb); CB1.kup.location = (0, 0, KZ + 5.5 * d['pat']); ck = d['yay'] and kes
        for o in (CB1.o, *[q[0] for q in CB1.film + CB1.tel]): o.hide_render = bool(ck)
        if d['yay']: YAY.scale = (1, 1, 1 - .16 * dl); YAY.location = (0, 0, .2 * dl)
        TBE.location = (0, 0, 15 * d['ac'] - DLM * (dl if not d['yay'] else dl))
        for o in (TB[1], TB[3], TB[4]): o.hide_render = bool(ck)
    if dis: DT.location.z = 15 * d['ac'] - .5 * d['hata']; BTN.location.z = -.5 * (1 - abs(cl((u - q10a) / .05, -1, 1))) if i == 10 else 0
    ust = 11.95 + (TBE.location.z if kes else DT.location.z); ELMA.location = (-4, 4.5 if not mut else 0, ust + 34 * (1 - d['elma']) ** 1.6); TZY.location = (-4, 4 if se == 1 else 0, ust); q_ = max(.01, d['tz']); TZY.scale = (q_ ** .5 * .8, q_ ** .5 * .8, q_ * .8)
    TZY.parent = KES if kes or not mut else DIS; 
    for y in (EY1, EY2): b = '----' if d['gr'] < 0 else str(int(d['gr'])); y.data.body = b; y.data.size = 4.6
    if mut:
        w = ADM.location; tk = Vector((-4 * MS, 6, MZ + .5 + 12 * MS)); KF.rotation_euler = (.30, 0, .10 * math.sin(s * 2)); el2 = Vector((13, 12, MZ + 2.2))
        if i == 0 or i == 1:
            el = tk + Vector((2.2, 1.0, 6.8 + (3 if i == 1 else 0) + .25 * math.sin(s * 22) * (u < .5 and i == 0))); 
            if i == 1: el = Vector((-13, 12, MZ + 2.2))
        elif i == 10:
            a = sm(0, q10a - .02, u); g = sm(q10a + .06, q10b - .10, u); bt = Vector((23.4 * MS, 6 - 10.4 * MS + 2, MZ + 2.2 + 8.6 * MS)); el2 = Vector((13, 12, MZ + 3)).lerp(bt, a).lerp(Vector((13, 12, MZ + 3)), g); el2.z -= .5 * MS * (1 - abs(cl((u - q10a) / .05, -1, 1))); el = Vector((-13, 12, MZ + 3)).lerp(Vector((-10.5, 9, MZ + 27.5)), g)
        else: b = d['hata']; el = tk + Vector((-3, 1, 1.6 + 9 * (1 - b))); el2 = tk + Vector((4.5, 1, 1.6 + 9 * (1 - b)))
        om = 1.6 * d['hata'] if i == 11 else 0; ADM.location.z = 9 - om; ADM.location.y = 29 - 3 * om
        kol_ayar(KL[0], w + Vector((-7.6, -2, 17)), el, (-4, -3, -2)); kol_ayar(KL[1], w + Vector((7.6, -2, 17)), el2, (4, -3, -2))
        for n, o in enumerate(PRM): o.hide_render = i != 0; o.location = el + Vector((-1.2 + .8 * n, -1.4, -1.7)); o.rotation_euler = (.3, .35 - .3 * n, 0)
        for o, (a, b, c) in zip(TNE, TNR):
            q = (s * 1.5 + a) % 1.; z0 = el.z - 2.6; z1 = tk.z + .3; o.location = (el.x - .6 + (.5 + .7 * q) * b * .6 - 1.4 * q, el.y - 1.4 + .5 * c - .3 * q, lerp(z0, z1, q * q * .7 + q * .3)); o.hide_render = not (i == 0 and .08 < u < .55)
        kz = tk.z; KASE.location = tk; KASE.scale = (.92,) * 3; UNY.location = tk + Vector((0, 0, 1.5 + 5. * d['un'])); us = .55 + .55 * d['un']; UNY.scale = (us, us, .5 + .5 * d['un']); ak = i == 10 and q10b - .06 < u < .95; UNS.hide_render = not ak; UNS.location = (tk.x, tk.y, UNY.location.z + .5); UNS.scale.z = max(.1, kz + 19 - UNY.location.z); UNS.scale.x = UNS.scale.y = 1 + .12 * math.sin(t * 37)
        gg = sm(q10b - .16, q10b - .06, u); UNP.location = (tk.x - 7, tk.y + 1, kz + 17.5 + 14 * (1 - gg)); UNP.rotation_euler = (0, lerp(.3, 1.95, gg), 0); UNP.scale = (.9,) * 3
        if i == 10 and u > q10b - .16: kol_ayar(KL[0], w + Vector((-7.6, -2, 17)), UNP.location + Vector((-5.4, 0, 2)), (-3, -3, -3))
    if se == 2: CB2.kur(round(dl * 1.25, 4)); renk(dl); AGR.location = (0, 0, HH - DLM * 1.25 * dl)
    if se == 3:
        for n, (tb, ic, uc, el, zz) in enumerate(TELS):
            a = sm(.06, .42, u) if n == 0 else sm(.50, .82, u); L = lerp(30, 40, a) if n == 0 else lerp(30, 21, a); r = lerp(3.5, 2.3, a) if n == 0 else lerp(3.5, 4.8, a); tb.scale = (L, r, r); ic.scale = (L, 1, 1); tb.location = ic.location = (0, 0, zz)
            for sx, o in zip((-1, 1), uc): o.location = (sx * (L / 2 + 2.4), 0, zz)
            hz = lerp(.45, .20, a) if n == 0 else lerp(.45, .85, a); T1 = D[6]; a0, a1 = (.06, .42) if n == 0 else (.50, .82); fz = .45 * s if u < a0 else .45 * a0 * T1 + sum(lerp(.45, .20 if n == 0 else .85, sm(a0, a1, a0 + (u - a0) * (z + .5) / 20)) for z in range(20)) * (u - a0) * T1 / 20
            for o, (p, b, c) in zip(el, ER): o.location = (-L / 2 + L * ((p + fz) % 1.), b * r * .8 - .4, zz + c * r * .8); o.scale = (1, 1, 1)
    if se == 4:
        w = AD4.location; KF4.rotation_euler = (-.45, 0, .2 + .15 * math.sin(s * 2)); AD4.rotation_euler = (0, 0, .4); [kol_ayar(kk, w + Vector((sx * 3.4, 0, 8.6)), w + Vector((sx * 5.6, -1.5, 15 + .7 * math.sin(s * 8 + sx))), (sx * 1.6, 0, -1)) for kk, sx in zip(KL4, (-1, 1))]
    if se == 1 and i == 8:
        for n, o in enumerate(PUL): P_ = KY[n % 4]; q = (s * .55 + n / 20) % 1.; j = q * (len(P_) - 1); a = int(j); p = Vector(P_[a]).lerp(Vector(P_[min(a + 1, len(P_) - 1)]), j - a); o.location = Vector((0, 0, Z)) + p + Vector((0, -.35, 0))
    O.kamera(d, .97, d['sars']); bpy.context.view_layer.update(); K_ = KES.matrix_world; W = lambda x, z, y=-.3: tuple(K_ @ Vector((x, y, z))); B_ = BYE.matrix_world; V = lambda x, z, y=0.: tuple(B_ @ Vector((x, y, z))); dz = DLM * 1.25 * dl
    ANK.clear(); ANK.update(cubuk=W(-4, KZ - 1.5), sabit=W(-14.5, 2.2), tabakuc=W(6.5, 8.6 + (TBE.location.z if kes else 0)), tel=W(GX[0], KZ + HH + .3), tabak=W(-14, 11.4 + (TBE.location.z if kes else 0)), cip=W(22.8, 4.4, 6), ekr=W(23.4, 12.6, -3.6), uc=W(8.6, KZ - DLM * dl), govde=W(-26.4, 4), us=V(GX[0], HH + .3), ug=V(GX[1], HH + .3 - dz), as_=V(GX[0], -HH - .3), ag=V(GX[1], -HH - .3 - dz), tel1=(0, -3, 52), tel2=(0, -4, 27), sac=(2, 0, 38), sacust=tuple(ST.matrix_world @ Vector((8, 0, 12.4))), sacalt=tuple(ST.matrix_world @ Vector((8, 0, -12.4))), dtart=tuple(DIS.matrix_world @ Vector((-26, -15, 5))), dekr=tuple(DIS.matrix_world @ Vector((23.4, -3, 12.6))), dbtn=tuple(DIS.matrix_world @ Vector((23.4, -10.4, 9))), tuz=tuple(TZY.matrix_world @ Vector((0, 0, 1))))
    return d
def stilli(d):
    i, s, dd = d['i'], d['s'], D[d['i']]
    return (i == 3 and s > 1.5) or (i == 5 and s > .62 * dd + .7) or (i == 6 and 1.3 < s < .48 * dd) or (i == 7 and s > 1.5) or (i == 8 and s > .42 * dd + .8) or (i == 9 and s > q9 * dd + .9) or (i == 10 and 1.2 < s < q10b * dd - .7) or (i == 12 and s < 1.9)
if __name__ == '__main__': calistir(kur, stilli, ('set', 'dl', 'gr', 'un', 'hata', 'yay', 'tz', 'elma'))
