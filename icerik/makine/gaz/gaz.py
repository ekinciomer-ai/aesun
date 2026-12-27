"""Makinenin İçinde 12 · Körüklü (diyaframlı) doğalgaz sayacı. Kaynak: Itron 'Fundamentals of Diaphragm Displacement Meters' ve Sensus A7 (ASGMT): iki diyafram, dört oda, sürgülü kapaklar, kol, sonsuz dişli ve gösterge; itici güç giriş-çıkış basınç farkı; BK-G4 özet sayfası (çevrim hacmi 1,2 L → 1 m³ ≈ 833 tur); GAZBİR 187 kuralları. Ölçüler temsilî. Kamera -y, z yukarı; kesit düzlemi y=0; yerel sıfır körük ekseni."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ortak3b import *
import ortak3b as O
from gunluk3b import *
from yuzey import *
Z = 15.; RB = 8.2; XC = 7.5; STR = 3.5; ZK = 19.6; ZD = 28.4; MX, MY, MZ, MS_ = 23., 15.4, 36., .50
def ham(t):
    """set 0 mutfak · 1 kesit · 2 bir metreküp | th: kol açısı (tur) · ocak, kombi: yanıyor mu · V: litre"""
    i, u, s = seg(t); T = D[i]; d = dict(i=i, u=u, s=s, set=1, kap=0., th=0., ocak=0., kombi=0., koku=0., vana=0., cam=0., dol=0., tur=0., sars=0.)
    if i == 0: d.update(set=0, ocak=sm(.05, .12, u), th=s * .5)
    elif i == 1: d.update(set=0, ocak=1., th=s * .5)
    elif i == 2: d.update(kap=1. if u < .42 else 0., th=.05)
    elif i == 3: d.update(th=.12 + .0 * s)
    elif i == 4: d.update(th=.5 + .5 * sm(.06, .94, u))
    elif i == 5: d.update(th=.0 + .5 * sm(.30, .96, u))
    elif i == 6: d.update(th=.1 + .42 * s)
    elif i == 7: d.update(th=.2 + .34 * s)
    elif i == 8: d.update(th=.1 + .75 * s)
    elif i == 9: q = sm(.40, .96, u); d.update(set=1 if u < .42 else 2, th=.4 * s + (0 if u < .1 else 0), dol=q, tur=833 * q)
    elif i == 10: hz = lambda x: x; k = min(u, .30); d.update(set=0, kombi=sm(.02, .08, u) * (1 - sm(.32, .37, u)), th=1.3 * k * T + (.35 * max(0, u - .56) * T), kap=0.)
    elif i == 11: d.update(set=0, koku=1 - sm(.62, .92, u), vana=sm(.42, .52, u), cam=sm(.54, .68, u), th=0.)
    elif i == 12: d.update(th=.5 * s)
    a = 2 * PI * d['th']; d['xl'] = STR * math.cos(a); d['xr'] = STR * math.sin(a); d['vl'] = -math.sin(a); d['vr'] = math.cos(a); return d
S = [ham(f / FPS) for f in range(NF)]
def saydam(ad, c, al, em=0.):
    m, b = mat(ad, c, 0, .08, .5, em); b.inputs['Alpha'].default_value = al; return m
GAZM = saydam('gazmavi', (.03, .38, 1.), .34); GAZT = saydam('gazturuncu', (1., .36, .02), .34); TM = mat('tm', (.35, .80, 1), 0, .3, 0, 2.4)[0]; TT = mat('tt', (1, .55, .12), 0, .3, 0, 2.2)[0]
GOV = mat('sacgov', (.50, .55, .58), .35, .34, .5)[0]; KPL = mat('kaplama', (.62, .66, .66), .1, .36, .5)[0]; GRI = mat('grip', (.20, .24, .30), .3, .4, .3)[0]; ZAR = mat('zar', (.70, .10, .06), 0, .55, .2)[0]; PLK = mat('plk', (.86, .84, .78), 0, .35, .3)[0]; SURG = mat('surgu', (.04, .48, .42), 0, .34, .5)[0]; SRB = mat('sariboru', (.95, .55, .02), 0, .35, .6)[0]
KRG = mat('kadran', (.92, .92, .88), 0, .45)[0]; SIY = mat('siyah', (.012, .012, .015), 0, .4, .4)[0]; KIRM = mat('kirm', (.78, .03, .02), .1, .35, .5)[0]
GOM = mat('gomlek', (.05, .30, .62), 0, .7, bump=.2, bs=4)[0]; FAY = mat('fayans', (.74, .70, .58), 0, .22, .5)[0]; DERZ = mat('derz', (.40, .38, .33), 0, .8)[0]; DOLAP = mat('dolap', (.36, .10, .07), 0, .42, .25)[0]; TEZ = mat('tezgah', (.70, .66, .58), 0, .35, .3, bump=.1, bs=4, var=.1)[0]; PRK = mat('parke', (.36, .22, .11), 0, .45, .2, bump=.15, bs=2, var=.12, aniso=(.3, 4, 4))[0]
ALEVM = saydam('alevm', (.03, .22, 1.), .75, .9); ALEVI = mat('alevi', (.35, .70, 1), 0, .5, 0, 1.0)[0]; KOKU = saydam('koku', (.62, .72, .05), .20); GOK = mat('gok', (.25, .58, .95), 0, .4, 0, .8)[0]; SUK = saydam('suk', (.03, .36, .92), .62); CAMK2 = cam_malz('camk2', al=.12)
def dik(o):
    import bmesh; bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
def torx(ad, prof, mt, g, kesm=None, r=.08):
    o = torna(ad, prof, mt, g, True, kesm, r=r)
    for v in o.data.vertices: a, b, c = v.co; v.co = (c, b, a)
    return dik(o)
class Donel:
    """x ekseni çevresinde yarım dönel yüzey; profili her karede değişir (zar ve gaz hacmi)"""
    def __init__(s, ad, prof, mt, g, kesm, n=40):
        s.n = n; s.M = len(prof); F = []; ix = []; M = s.M
        for k in range(n):
            for j in range(M): j2 = (j + 1) % M; F.append((k * M + j, (k + 1) * M + j, (k + 1) * M + j2, k * M + j2)); ix.append(0)
        F += [tuple(range(M))[::-1], tuple(n * M + j for j in range(M))]; ix += [1, 1]; s.a = np.linspace(0, PI, n + 1)
        s.o = nesne(ad, s.nok(prof).tolist(), F, [mt, kesm], ix); ekle(s.o, g); dik(s.o)
    def nok(s, prof): p = np.array(prof, float); r = np.maximum(p[:, 0], .0005); return np.stack([np.tile(p[:, 1], (s.n + 1, 1)), np.sin(s.a)[:, None] * r[None], np.cos(s.a)[:, None] * r[None]], -1).reshape(-1, 3)
    def ayar(s, prof): s.o.data.vertices.foreach_set('co', s.nok(prof).ravel()); s.o.data.update()
RR = [8.2, 7.9, 7.55, 7.2, 6.85, 6.5, 6.1, 5.7, 5.3, 4.9, 2.4, 0.]
def zarx(r, d): q = cl((8.2 - r) / 3.3); q = q * q * (3 - 2 * q); return d * q + .55 * math.sin(PI * cl((8.2 - r) / 3.3)) * (1 if d < 0 else -1) * (1 - abs(d) / STR)
def zarp(xc, d, k=.20): return [(r, xc + zarx(r, d) - k) for r in RR] + [(r, xc + zarx(r, d) + k) for r in RR[::-1]]
def gazp(xc, d, xw): e = .22 if xw < xc else -.22; return [(0, xw), (8.15, xw)] + [(min(r, 8.15), xc + zarx(r, d) - e) for r in RR]
# ---- KESİT ----
k_ = []; KG = kesit_malz(GOV); blok = lambda x0, x1, z0, z1, m=KG, y0=0, y1=8.6: k_.append(kutu('blk', (x0, y0, z0), (x1, y1, z1), m, 'k', 0))
for x0, x1 in ((-14, -1), (1, 14)): k_.append(torx('ast', [(RB, x0), (RB, x1), (8.6, x1), (8.6, x0)], GRI, 'k', KG, r=0)); k_[-1].location.y = .06
blok(-15.4, 15.4, -10, -RB); blok(-15.4, -14, -RB, 33); blok(14, 15.4, -RB, 33); blok(-1, 1, -RB, 8.6); blok(-15.4, 15.4, 33, 34.4)
k_ += [kutu('ark', (-15.4, 8.4, -10), (15.4, 9.4, 34.4), GRI, 'k', 0)]
# üst kat: her yanda üç ağız (oda, çıkış, oda); çıkış kanalı arkadan sağa
gr = .85; PT = {}
for sx in (-1, 1): PT[sx] = (sx * XC - 4, sx * XC, sx * XC + 4)
xs = [-14.] + [q for p in sorted(PT[-1] + PT[1]) for q in (p - gr, p + gr)] + [14.]
for a, b in zip(xs[::2], xs[1::2]): blok(a, b, RB, 12.2, KG, 0, 3)
for sx in (-1, 1): blok(sx * XC - gr, sx * XC + gr, RB, 9.2, KG, 0, 3)
k_ += [kutu('arkd', (-14, 3, RB), (14, 8.5, 12.2), GRI, 'k', 0), kutu('kanal', (-XC - gr, -.06, 9.4), (13.2, 1.6, 10.6), GAZT, 'k', 0)]
for x in (PT[-1][2], PT[1][0], PT[1][2]): k_.append(kutu('gecit', (x - gr - .18, -.14, 9.25), (x + gr + .18, -.02, 10.75), KG, 'k', 0)); k_.append(kutu('gecit2', (x - gr, -.18, 9.25), (x + gr, -.13, 10.75), GRI, 'k', 0))
OUTB = silx('cikb', 10.4, 34, 1.75, 0, saydam('cikb', (1., .50, .10), .30), 'k', x=12., y=5.2, eks='Z'); k_.append(OUTB)
k_ += [yarimboru('bg', [(-12, 34.2), (-12, 45)], 1.9, 2.7, SRB, 'k'), yarimboru('bc', [(12, 34.2), (12, 45)], 1.9, 2.7, SRB, 'k'), *[silx('som', 35, 38.4, 3.5, 0, KROM, 'k', x=x, eks='Z', n=6, y=3.4) for x in (-12, 12)]]
for o in k_[-2:]: o.location.y = 1.2
ZL, ZR = (Donel('zar', zarp(sx * XC, 1.), ZAR, 'k', kesit_malz(ZAR)) for sx in (-1, 1)); k_ += [ZL.o, ZR.o]
PL = []
for sx in (-1, 1): e = ebeveyn('PL', torx('plk', [(0, -.75), (4.7, -.75), (4.7, -.28), (0, -.28)], PLK, 'k'), torx('plk2', [(0, .28), (4.7, .28), (4.7, .75), (0, .75)], PLK, 'k'), torx('pgb', [(0, -1.3), (1.1, -1.3), (1.1, 1.3), (0, 1.3)], KROM, 'k')); PL.append(e); k_.append(e)
OD = {}   # dört oda: (yan, taraf) -> (mavi, turuncu)
for sx in (-1, 1):
    for q, xw in ((-1, sx * XC - 6.5), (1, sx * XC + 6.5)): OD[sx, q] = (Donel('odm', gazp(sx * XC, 0, xw), GAZM, 'k', GAZM), Donel('odt', gazp(sx * XC, 0, xw), GAZT, 'k', GAZT), xw); k_ += [OD[sx, q][0].o, OD[sx, q][1].o]
SV = []
for sx in (-1, 1):   # sürgülü kapak: ters çevrilmiş kap, iki ağzı birden örter
    e = ebeveyn('SV', ekst('svg', [(-3.9, 0), (-3.9, 1.9), (-3.0, 3.0), (3.0, 3.0), (3.9, 1.9), (3.9, 0), (2.9, 0), (2.9, 1.3), (2.4, 1.9), (-2.4, 1.9), (-2.9, 1.3), (-2.9, 0)], 0, 2.6, SURG, 'k', .10), kutu('svi', (-2.8, .3, .02), (2.8, 2.5, 1.7), GAZT, 'k', 0), silx('svp', -.3, 2.9, .5, 3.3, KROM, 'k', x=0, eks='Y'), kutu('svk', (-.7, .2, 2.8), (.7, 1.6, 3.9), SURG, 'k', .1)); e.location = (sx * XC, 0, 12.25); SV.append(e); k_.append(e)
ROK = []
for sx in (-1, 1): e = ebeveyn('ROK', kutu('rk1', (-.45, 5.6, -10.6), (.45, 6.3, 0), CELIK, 'k', .15), kutu('rk2', (-.45, 3.2, 0), (.45, 3.8, 7.6), CELIK, 'k', .15), silx('rkm', 3, 6.6, .8, 0, KROM, 'k', x=0, eks='Y'), silx('rkp', 2.6, 4, .55, 7.2, KROM, 'k', x=0, eks='Y')); e.location = (sx * XC, 0, 12.4); ROK.append(e); k_.append(e)
def disliy(r, n, y0, y1, m):
    p = []
    for k in range(n):
        for q, rr in ((-.30, r - .42), (-.15, r + .14), (.15, r + .14), (.30, r - .42)): a = 2 * PI * (k + q) / n; p.append((rr * math.cos(a), rr * math.sin(a)))
    return ekst('dis', p, y0, y1, m, 'k', .04)
KOL = ebeveyn('KOL', silx('kd', 3.9, 4.7, 3.3, 0, PIRINC, 'k', x=0, eks='Y', n=72), silx('km', 1.8, 6.6, .75, 0, KROM, 'k', x=0, eks='Y'), *[silx('kp', 1.5, 4.2, .55, 2.4 * math.sin(a), KIRM if n == 0 else KROM, 'k', x=2.4 * math.cos(a), eks='Y') for n, a in enumerate((PI, PI / 2, 0))], disliy(1.5, 12, 5.0, 5.8, CELIK)); KOL.location = (0, 0, ZK); k_.append(KOL)
G1 = ebeveyn('G1', disliy(2.9, 23, 5.0, 5.8, PIRINC), silx('g1m', 3, 6.6, .5, 0, KROM, 'k', x=0, eks='Y'), silx('g1i', 4.8, 5.05, .45, 1.6, KIRM, 'k', x=0, eks='Y')); G1.location = (0, 0, ZK + 4.35); k_.append(G1)
G2 = ebeveyn('G2', disliy(2.2, 18, 5.0, 5.8, CELIK), silx('g2m', 3, 6.6, .5, 0, KROM, 'k', x=0, eks='Y'), silx('g2i', 4.8, 5.05, .4, 1.1, KIRM, 'k', x=0, eks='Y')); G2.location = (5.0, 0, ZK + 4.9); k_.append(G2)
CB = [kutu('cb', (0, -.3, -.38), (1, .3, .38), m, 'k', 0) for m in (KROM, KROM, SURG, SURG)]; k_ += CB
def davul(g, w=2.5):
    DR = []
    for k in range(7):
        x = (k - 3) * w; q = [silx('davul', -w * .46, w * .46, 2.35, 0, SIY if k < 4 else KIRM, g, y=0, n=80)]
        for n in range(10):
            a = 2 * PI * n / 10; y_ = yazi(str(n), 1.9, (0, -2.36 * math.cos(a), 2.36 * math.sin(a)), g, KRG, ex=.02); y_.rotation_euler = (PI / 2 - a, 0, 0); q.append(y_)
        e = ebeveyn('DR', *q); e.location = (x, 1.6, ZD); DR.append(e)
    return DR
DRK = davul('k'); k_ += DRK + [silx('rmil', -9.6, 9.6, .45, ZD, KROM, 'k', y=1.6), kutu('dt1', (-10.2, .4, ZD - 2.6), (-9.5, 4, ZD + 4.4), KROM, 'k', .1), kutu('dt2', (9.5, .4, ZD - 2.6), (10.2, 4, ZD + 4.4), KROM, 'k', .1)]
KES = ebeveyn('KESIT', *k_); KES.location = (0, 0, Z); rg = np.random.default_rng(6); TF = rg.random((120, 4))
TI = [kure(f'ti{k}', .30, TM, 'tane', 10) for k in range(64)]; TO = [kure(f'to{k}', .30, TT, 'tane', 10) for k in range(56)]
for o in TI + TO: o.parent = KES
for x in (-11, 11): kutu('ayak', (x - 1.6, 1, 0), (x + 1.6, 6, Z - 9.8), KOYU, 'ayak', .4)
# ---- KAPALI SAYAÇ ----
d_ = [kutu('dg1', (-15.6, -9, -10), (15.6, 9, 10.2), KPL, 'd', 3.2), kutu('dg2', (-15.6, -9, 10.8), (15.6, 9, 34.6), KPL, 'd', 3.2), kutu('dgb', (-16.4, -9.8, 9.6), (16.4, 9.8, 11.4), GRI, 'd', .5), kutu('dpn', (-12, -9.7, ZD - 7.6), (12, -8.6, ZD + 4.6), GRI, 'd', .5), kutu('dpc', (-10.6, -9.95, ZD - 2.7), (10.6, -9.5, ZD + 2.7), SIY, 'd', .3)]
d_ += [silx('dbo', 34, 45, 2.7, 0, SRB, 'd', x=x, eks='Z') for x in (-12, 12)] + [silx('dso', 35, 38.4, 3.7, 0, KROM, 'd', x=x, eks='Z', n=6) for x in (-12, 12)]
y_ = yazi('m³', 2.6, (8.4, -9.75, ZD - 5.2), 'd', KRG, ex=.03); d_.append(y_); y_ = yazi('DOĞALGAZ', 2.1, (-3.6, -9.75, ZD - 5.2), 'd', KRG, ex=.03); d_.append(y_)
DRD = davul('d'); d_ += DRD; DIS = ebeveyn('DIS', *d_)
for e in DRD: e.location.y = -8.2
# ---- MUTFAK ---- duvar y=22; ocak x=-10, sayaç x=23, kombi üstte
kutu('mzem', (-110, -110, -1), (110, 24, 0), PRK, 'mut', 0); kutu('mdu1', (-110, 22, 0), (-52, 24, 110), DERZ, 'mut', 0); kutu('mdu2', (-30, 22, 0), (110, 24, 110), DERZ, 'mut', 0); kutu('mdu3', (-52, 22, 0), (-30, 24, 34), DERZ, 'mut', 0); kutu('mdu4', (-52, 22, 64), (-30, 24, 110), DERZ, 'mut', 0)
for a in range(-3, 6):
    for b in range(2, 6): kutu('fay', (a * 9 - 2.75, 21.5, b * 9 + 2.25), (a * 9 + 5.75, 22.2, b * 9 + 10.75), FAY, 'mut', .25)
kutu('gokp', (-60, 40, 20), (-20, 41, 80), GOK, 'mut', 0); [kutu('pnc', a, b, BEYAZP, 'mut', .3) for a, b in (((-53, 20.6, 32.6), (-29, 23.4, 34.4)), ((-53, 20.6, 63.6), (-29, 23.4, 65.4)), ((-53, 20.6, 33), (-51.2, 23.4, 65)), ((-30.8, 20.6, 33), (-29, 23.4, 65)))]
PEN = ebeveyn('PEN', *[kutu('pk', a, b, BEYAZP, 'mut', .25) for a, b in (((0, -.6, 0), (20, .6, 1.6)), ((0, -.6, 27.6), (20, .6, 29.2)), ((0, -.6, 0), (1.6, .6, 29)), ((18.4, -.6, 0), (20, .6, 29)))], kutu('pcam', (1.4, -.1, 1.4), (18.6, .1, 27.8), CAMK2, 'mut', 0), silx('pkl', -1.6, -.4, .6, 14, KROM, 'mut', x=18.9, eks='Y')); PEN.location = (-51, 21.2, 34.4)
kutu('dol', (-29, 3, 0), (12, 21, 18.5), DOLAP, 'mut', .4); [kutu('dkp', (x, 2.2, 1.5), (x + 9.4, 3.2, 17.6), DOLAP, 'mut', .35) for x in (-28.6, 2.2)]; [boru('dkl', [(x, 1.6, 10), (x, 1.6, 14.5)], .3, KROM, 'mut') for x in (-20.6, 3.8)]; kutu('tz', (-30, 1.4, 18.5), (13, 21.6, 20), TEZ, 'mut', .3)
kutu('frn', (-18.6, 1.6, 1), (1.6, 3.4, 17.8), SIY, 'mut', .4); kutu('frc', (-16.6, 1.2, 3.4), (-.4, 2, 12), CAMK, 'mut', .3); silx('frk', -16, -1, .5, 13.6, KROM, 'mut', y=.8); [silx('dgm', .4, 1.8, .95, 16, KROM, 'mut', x=x, eks='Y') for x in (-16, -12.4, -8.6, -4.8, -1)]
kutu('ock', (-18.6, 3, 20), (1.6, 20, 20.8), CELIK, 'mut', .3)
def goz(x, y):
    silx('oc1', 20.8, 21.7, 2.6, 0, SIY, 'mut', x=x, y=y, eks='Z'); [boru('izg', [(x + 4 * math.cos(a), y + 4 * math.sin(a), 20.8), (x + 4 * math.cos(a), y + 4 * math.sin(a), 23), (x + 1.6 * math.cos(a), y + 1.6 * math.sin(a), 23)], .25, SIY, 'mut') for a in (.4, 1.97, 3.54, 5.11)]
goz(-13.6, 8.5); goz(-3.4, 8.5)
AL = []
for k in range(18):
    a = 2 * PI * k / 18; e = ebeveyn('AL', torna('al', [(0, 0), (.42, .6), (.30, 1.5), (0, 2.5)], ALEVM, 'alev', r=.2, n=14), torna('ali', [(0, .1), (.2, .5), (.12, 1.0), (0, 1.5)], ALEVI, 'alev', r=.1, n=10)); e.location = (-13.6 + 2.6 * math.cos(a), 8.5 + 2.6 * math.sin(a), 21.5); e.rotation_euler = (-.35 * math.sin(a), .35 * math.cos(a), 0); AL.append(e)
torna('ten', [(0, 23.3), (4.6, 23.3), (5, 23.8), (5, 30), (4.6, 30), (4.6, 24), (0, 24)], KRMZ, 'mut', r=.15).location = (-13.6, 8.5, 0); torna('tkp', [(0, 30.1), (5.2, 30.1), (4.6, 31.2), (0, 32.2)], KROM, 'mut', r=.2).location = (-13.6, 8.5, 0); silx('tkt', 32, 33.4, .9, 0, SIY, 'mut', x=-13.6, y=8.5, eks='Z'); boru('tkl', [(-18.4, 8.5, 28), (-20.4, 8.5, 28.4)], .5, SIY, 'mut'); boru('tkl', [(-8.8, 8.5, 28), (-6.8, 8.5, 28.4)], .5, SIY, 'mut')
kutu('kmb', (-9, 12, 58), (9, 21.6, 84), BEYAZP, 'mut', 1.); kutu('kmp', (-6, 11.5, 60.5), (6, 12.4, 65), SIY, 'mut', .3); KLED = kutu('kled', (-4.6, 11.2, 61.8), (4.6, 11.8, 63.8), mat('led', (.1, .9, .3), 0, .4, 0, 1.6)[0], 'kled', .2); silx('kbc', 84, 100, 2.6, 0, KROM, 'mut', x=0, y=17, eks='Z'); [boru('kbo', [(x, 18, 58), (x, 18, 48), (x, 21, 48)], .7, KROM, 'mut') for x in (-5, -2)]
XI, XO = MX - 12 * MS_, MX + 12 * MS_; TP = MZ + 45 * MS_ - .4
boru('gg', [(XO, MY, TP), (XO, MY, TP + 5), (XO, 20, TP + 5), (XO + 14, 20, TP + 5), (XO + 14, 20, 110)], 1.35, SRB, 'mut'); boru('gc', [(XI, MY, TP), (XI, MY, TP + 3), (XI, 20, TP + 3), (6, 20, TP + 3), (6, 20, 22), (2, 20, 22)], 1.2, SRB, 'mut'); boru('gk', [(6, 20, 54), (4, 20, 54), (4, 18.6, 58.5)], 1.0, SRB, 'mut')
VAN = ebeveyn('VAN', silx('vm', -3, 0, .9, 0, KROM, 'mut', x=0, eks='Y'), kutu('vk', (-.9, -3.9, -.8), (.9, -2.8, 6.6), KRMZ, 'mut', .35)); VAN.location = (XO + 14, 18.6, 72); silx('vg', 69, 75, 2.2, 0, PIRINC, 'mut', x=XO + 14, y=20, eks='Z')
kutu('raf', (MX - 9, 12, MZ - 6.4), (MX + 9, 21.8, MZ - 5.2), CELIK, 'mut', .2)
kutu('anh', (9.4, 21, 33), (14.4, 22.4, 39), BEYAZP, 'mut', .4); ANH = kutu('anh2', (10.4, 20.5, 34), (13.4, 21.4, 38), KRG, 'mut', .3)
ADM, KFM = adam3('adam', GOM); ADM.scale = (3.1,) * 3; KL = [kol3('adam', GOM, 1.7, 2.3) for _ in range(2)]
KB = [elips(KOKU, 'koku', (6 + 5 * a, 3.5, 2.2 + 2.4 * b), (0, 0, 0), 20) for a, b in rg.random((16, 2))]; KBF = [(-34 + 62 * a, -4 + 20 * b, 24 + 44 * c, 6 * e) for a, b, c, e in rg.random((16, 4))]
# ---- BİR METREKÜP ----
MB = 28.; SUM = kutu('mk', (-MB / 2 + .2, .3, 0), (MB / 2 - .2, MB - .2, 1), SUK, 'mkup', 0); MKE = ebeveyn('MKE', SUM); MKE.location = (3, 2, .2)
for k in range(11):
    q = -MB / 2 + k * MB / 10; r_ = .14 if k % 10 else .42; z = k * MB / 10 + .1; m = BEYAZP
    for o in (boru('ml', [(q, -.06, 0), (q, -.06, MB)], r_, m, 'mkup'), boru('ml', [(-MB / 2, -.06, z), (MB / 2, -.06, z)], r_, m, 'mkup'), boru('ml', [(q, 0, MB + .06), (q, MB, MB + .06)], r_, m, 'mkup'), boru('ml', [(-MB / 2, k * MB / 10, MB + .06), (MB / 2, k * MB / 10, MB + .06)], r_, m, 'mkup')): o.location = (3, 2, .2)
AD3, KF3 = adam3('mkup', GOM); AD3.scale = (3.5,) * 3; AD3.location = (-19, -4, 0); KL3 = [kol3('mkup', GOM, 2.0, 2.7) for _ in range(2)]
isik3('mut', (30, -80, 76), (0, 6, 34), 44, 62000); isik3('mut', (-50, -54, 64), (0, 6, 30), 40, 30000); isik3('mut', (MX, -20, 66), (MX, MY, MZ + 12), 12, 6000); isik3('mkup', (-30, -80, 60), (0, 0, 20), 40, 26000); isik3('k', (4, -60, 40), (0, 0, Z + 12), 26, 9000); isik3('alev', (-13.6, 0, 22), (-13.6, 8.5, 24), 5, 260, (.3, .55, 1))
ortam(); yuzey_uygula(haric=('zemin', 'duvar', 'ten', 'sac', 'beyaz', 'cizgi', 'derz', 'parke', 'gok'))
KAM[:] = [(0, 0, .46, (-10, -118, 46), (-13, 6, 34), (-6, -110, 45), (-10, 6, 35), 45, 45, 12), (0, .46, 1, (-6, -110, 45), (-10, 6, 35), (18, -62, 48), (MX - 1, MY, MZ + 6), 45, 43, 12), (1, 0, 1, (18, -58, 50), (MX, MY, MZ + 6), (26, -48, 47), (MX, MY, MZ + 7), 44, 42, 11),
 (2, 0, 1, (-30, -112, Z + 34), (0, 0, Z + 13), (-12, -106, Z + 24), (0, 0, Z + 13), 46, 46, 11), (3, 0, 1, (-12, -106, Z + 22), (0, 0, Z + 14), (4, -102, Z + 18), (0, 0, Z + 14), 46, 46, 11), (4, 0, 1, (-14, -62, Z + 10), (-7, 0, Z + 4), (-8, -56, Z + 8), (-6.6, 0, Z + 4), 46, 46, 10), (5, 0, 1, (-6, -56, Z + 12), (-6.6, 0, Z + 5), (-10, -58, Z + 8), (-6.6, 0, Z + 4), 46, 46, 10),
 (6, 0, 1, (-20, -106, Z + 20), (0, 0, Z + 15), (6, -92, Z + 18), (0, 0, Z + 13), 46, 46, 11), (7, 0, 1, (12, -84, Z + 12), (0, 0, Z + 7), (-6, -74, Z + 12), (0, 0, Z + 8), 46, 46, 10), (8, 0, 1, (-10, -62, Z + 24), (0, 0, Z + 19), (8, -52, Z + 26), (0, 0, Z + 22.5), 46, 46, 10),
 (9, 0, .42, (8, -56, Z + 18), (0, 0, Z + 15), (-4, -48, Z + 20), (0, 0, Z + 18), 46, 46, 10), (9, .42, 1, (-20, -112, 34), (-3, 4, 24), (-6, -108, 32), (-3, 4, 24), 46, 46, 12), (10, 0, .34, (6, -112, 50), (4, 6, 46), (8, -104, 50), (6, 6, 46), 46, 46, 12), (10, .34, 1, (18, -58, 52), (MX, MY, MZ + 8), (24, -38, 50), (MX, MY, MZ + 11), 44, 42, 10),
 (11, 0, .40, (0, -86, 44), (0, 6, 37), (8, -76, 42), (4, 6, 36), 46, 46, 12), (11, .40, .54, (26, -72, 62), (MX + 9, MY, 62), (30, -64, 62), (MX + 11, MY, 63), 46, 46, 11), (11, .54, 1, (-14, -112, 48), (-22, 6, 42), (-20, -106, 46), (-24, 6, 42), 46, 46, 12), (12, 0, 1, (-20, -108, Z + 22), (0, 0, Z + 13), (10, -102, Z + 18), (0, 0, Z + 13), 46, 46, 11)]
grup('ortam', True)
def yolda(P_, q):
    q = cl(q) * (len(P_) - 1); k = min(len(P_) - 2, int(q)); w = q - k; return tuple(a + (b - a) * w for a, b in zip(P_[k], P_[k + 1]))
def cubuk(o, a, b): v = Vector(b) - Vector(a); o.location = a; o.scale.x = v.length; o.rotation_euler = (0, -math.atan2(v.z, v.x), 0)
_v = 4182706.; VL = []
for f, d in enumerate(S):
    if f and S[f - 1]['i'] == d['i'] and S[f - 1]['set'] == d['set']: _v += max(0, d['th'] - S[f - 1]['th']) * 1.2
    VL.append(_v)
_th = np.array([d['th'] for d in S]); FA = np.cumsum(np.maximum(0, np.r_[0, np.diff(_th)]) * (np.r_[0, np.diff(_th)] < .2)) * .62
def sayac_ayar(DR, v):
    tas = v % 1.
    for k in range(6, -1, -1): n = int(v // 10 ** (6 - k)) % 10; DR[k].rotation_euler = (2 * PI * (n + tas) / 10, 0, 0); tas = tas if n == 9 else 0.
def kur(f):
    d = S[f]; i, u, s = d['i'], d['u'], d['s']; se = d['set']; k = se == 1 and not d['kap']; t = f / FPS; mut = se == 0
    for g, v in dict(k=k, tane=k and i not in (3,), ayak=se == 1, d=(se == 1 and d['kap'] > 0) or mut, mut=mut, adam=mut and i in (0, 1, 11) and not (i == 11 and .40 < u < .54), alev=mut and d['ocak'] > .02, kled=mut and d['kombi'] > .1, koku=mut and d['koku'] > .02, mkup=se == 2, ortam=se != 0).items(): grup(g, bool(v))
    a = 2 * PI * d['th']
    if mut: DIS.location = (MX, MY, MZ); DIS.scale = (MS_,) * 3; sayac_ayar(DRD, VL[f])
    else: DIS.location = (0, 0, Z); DIS.scale = (1,) * 3; sayac_ayar(DRD, VL[f])
    if k:
        for sx, zr, pl, dx, v, sv, rk in ((-1, ZL, PL[0], d['xl'], d['vl'], SV[0], ROK[0]), (1, ZR, PL[1], d['xr'], d['vr'], SV[1], ROK[1])):
            zr.ayar(zarp(sx * XC, dx)); pl.location.x = sx * XC + dx; ofs = 2.0 * max(-1, min(1, v * 1.5)); sv.location.x = sx * XC + ofs; rk.rotation_euler = (0, math.atan2(-dx, 12.4) * 1, 0)
            for q in (-1, 1):
                m, tu, xw = OD[sx, q]; dol = (v > 0) == (q < 0); (m if dol else tu).ayar(gazp(sx * XC, dx, xw)); m.o.hide_render = not dol; tu.o.hide_render = dol
        KOL.rotation_euler = (0, -a, 0); G1.rotation_euler = (0, a * 12 / 23, 0); G2.rotation_euler = (0, -a * 12 / 18, 0); sayac_ayar(DRK, VL[f] if i != 8 else VL[f] + 1.2 * (d['th'] - S[max(0, f - 1)]['th']))
        pin = lambda g: (2.4 * math.cos(a + g), 0, ZK + 2.4 * math.sin(a + g)); top = lambda sx, dx: (sx * XC + dx * -7.2 / 12.9, 2.9, 12.4 + 7.2)
        p1, p2, p0 = pin(PI), pin(PI / 2), pin(0)
        cubuk(CB[0], top(-1, d['xl']), (p1[0], 2.9, p1[2])); cubuk(CB[1], top(1, d['xr']), (p2[0], 2.9, p2[2])); cubuk(CB[2], (SV[0].location.x, 2.2, 15.6), (p2[0], 2.2, p2[2])); cubuk(CB[3], (SV[1].location.x, 2.2, 15.6), (p0[0], 2.2, p0[2]))
        if GRY.get('tane'):
            for n, o in enumerate(TI + TO):
                gir = n < 64; sx = -1 if n % 2 else 1; dx, v = (d['xl'], d['vl']) if sx < 0 else (d['xr'], d['vr']); r1, r2, r3, r4 = TF[n]; q = (r4 + FA[f]) % 1.; c = (-1 if v > 0 else 1) * (1 if gir else -1); px = sx * XC + 4 * c; xw = sx * XC + 6.5 * c; xm = sx * XC + dx; hx = lerp(xw - c * .9, xm + c * 1.6, r1); hz = (r2 - .5) * 13; y = -.25
                if gir: p = yolda([(-12 + r3 * 2 - 1, y, 45), (-12 + r3 * 2 - 1, y, 33), (lerp(-11, px, .6) + r1 * 3 - 1.5, y, 24 + 5 * r2), (px + r1 - .5, y, 15), (px + r1 - .5, y - .1, 8.5), (hx * .5 + px * .5, y, 6.4), (hx, y, hz)], q)
                else: p = yolda([(hx, y, hz), (hx * .5 + px * .5, y, 6.4), (px, y - .1, 8.5), (px, y, 13.1), (sx * XC, y, 13.3), (sx * XC, y, 10), (12, y, 10), (12, 3.2, 12), (12, 3.2, 34), (12, y, 45)], q)
                o.location = p; b = (.35 + .65 * min(1, abs(v) * 3)) * min(1, q * 12, (1 - q) * 12); o.scale = (b,) * 3
    if mut:
        fl = [1 + .14 * math.sin(t * 31 + n * 2.1) + .08 * math.sin(t * 57 + n) for n in range(18)]
        for e, z in zip(AL, fl): b = max(.01, d['ocak']); e.scale = (b, b, b * z)
        VAN.rotation_euler = (0, d['vana'] * PI / 2, 0); PEN.rotation_euler = (0, 0, -1.15 * d['cam'])
        el = Vector((-16, -.4, 16)); w0 = Vector((-30, -6, 0)); r = .62
        if i == 11 and u > .54: w0 = Vector((-20, -8, 0)); r = -.1
        elif i == 11: w0 = Vector((-14, -6, 0)); r = .5
        ADM.location = w0; ADM.rotation_euler = (0, 0, r); KFM.rotation_euler = (.12, 0, .10 * math.sin(s * 2)); c_, s_ = math.cos(r), math.sin(r); om = lambda sx: w0 + Vector((sx * 7 * c_, sx * 7 * s_, 18.4))
        if i == 0: g_ = sm(.0, .06, u); h1 = el
        elif i == 11 and u < .40: h1 = Vector((lerp(2, 7.6, sm(.05, .2, u)), 13, lerp(26, 34, sm(.05, .2, u)))) + Vector((-3.4 * sm(.24, .32, u), -3 * sm(.24, .32, u), 0))
        elif i == 11: h1 = om(1) + Vector((8, -7, 8 + 1.2 * math.sin(s * 7)))
        else: h1 = om(1) + Vector((5, -6, -7))
        kol_ayar(KL[0], om(1), h1, (0, 0, -2)); kol_ayar(KL[1], om(-1), Vector((-34, 13, 46)) if i == 11 and u > .54 else om(-1) + Vector((-4, -6, -9)), (-2, 0, 0))
        for o, (x, y, z, h) in zip(KB, KBF): o.location = (x + 3 * math.sin(t * .7 + h) - 26 * d['cam'] * (1 - d['koku']), y, z + 1.5 * math.sin(t + h)); 
        for o in KB: b = max(.01, d['koku']); o.scale = tuple(v * b for v in o.get('b', (0, 0, 0)))
    if se == 2:
        MKE.scale.z = max(.02, MB * d['dol']); w = AD3.location; KF3.rotation_euler = (-.1, 0, .35 + .1 * math.sin(s * 3)); h = max(4, MB * d['dol']); kol_ayar(KL3[0], w + Vector((7.6, 0, 20.6)), (-10.5, -2, min(38, 12 + h)), (2, -2, -3)); kol_ayar(KL3[1], w + Vector((-7.6, 0, 20.6)), w + Vector((-8.5, -5, 10)), (-3, 0, 0))
    O.kamera(d, .97, d['sars']); bpy.context.view_layer.update(); W = lambda x, y, z: (x, y, Z + z); dm = lambda x, y, z: tuple(DIS.matrix_world @ Vector((x, y, z)))
    ANK.clear(); ANK.update(zarl=W(-XC + d['xl'], 0, -4.2), zarr=W(XC + d['xr'], 0, -4.2), oda1=W(-12.6, 0, 3), oda2=W(-2.4, 0, 3), oda3=W(2.4, 0, 3), oda4=W(12.6, 0, 3), svl=W(SV[0].location.x, 0, 14.4), svr=W(SV[1].location.x, 0, 14.4), kol=W(0, 2, ZK), rakam=W(6, -.8, ZD), rk0=W(-6, -.8, ZD), disli=W(2, 4, ZK + 4.4), giris=W(-12, 0, 41), cikis=W(12, 0, 41), sayac=dm(0, -10, 24), dgos=dm(6, -10, ZD), dsol=dm(-9.4, -10, ZD + 3), dsag=dm(10.4, -10, ZD - 3), ocak=(-13.6, 6, 22), kombi=(0, 11, 72), anah=(11.9, 20, 36), vana=(XO + 14, 15, 72), pen=(-41, 20, 50), kub=(3, 0, 28))
    return d
for o in KB: o['b'] = tuple(o.scale)
def stilli(d):
    i, s, dd = d['i'], d['s'], D[d['i']]
    return (i == 3 and s > 1.5) or (i == 4 and 1.5 < s < dd - .8) or (i == 5 and s > 1.4) or (i == 7 and s > 1.4) or (i == 8 and s > 1.4) or (i == 9 and s > .42 * dd + .8) or (i == 12 and s < 1.9)
if __name__ == '__main__': calistir(kur, stilli, ('set', 'th', 'tur', 'dol', 'vl', 'vr'))
