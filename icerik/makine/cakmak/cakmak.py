"""Makinenin İçinde 13 · Taşlı çakmak. Kaynak: C. Auer von Welsbach, US 837.017 'Pyrophoric alloy' (başvuru 27.11.1903; törpü değince yoğun kıvılcım), Sciencemadness 'Ferrocerium' (kıvılcım 3.000 °C'ye çıkabilir), Sciencing ve ScienceInsights (basınç altında sıvı bütan, kapak açılınca gaza dönüşür; kristalli ocak çakmağı), BIC güvenlik sayfası ve güvenlik bilgi formu (50 °C üstü ve güneş yasak, çocuklardan uzak). Ölçüler temsilî. Kamera -y, z yukarı; kesit düzlemi y=0."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ortak3b import *
import ortak3b as O
from gunluk3b import *
from yuzey import *
Z = 24.; XM = -3.1; XC = 2.5; ZC = 16.6; RC = 3.5; ZT = ZC - RC      # meme x'i, çark merkezi, taşın üst ucu
def ham(t):
    """set 0 pasta masası · 1 kesit · 2 taş mı metal mi · 3 atölye 1903 · 4 ocak çakmağı · 5 araba | don: çark açısı (rad) · kiv: kıvılcım gücü · bas: kola basış 0-1 · alev 0-1"""
    i, u, s = seg(t); T = D[i]; d = dict(i=i, u=u, s=s, set=1, kap=0., don=0., kiv=0., bas=0., alev=0., par=0., isi=0., tor=0., sars=0., cek=0.)
    if i == 0: q = eo(.10, .20, u); d.update(set=0, don=5 * q, kiv=1. if .10 < u < .22 else 0., bas=sm(.15, .19, u), alev=eo(.18, .26, u))
    elif i == 1: d.update(set=2)
    elif i == 2: d.update(kap=1. if u < .42 else 0.)
    elif i == 4: d.update(don=3.6 * sm(.05, .95, u), kiv=.55 if .08 < u < .95 else 0., par=1.)
    elif i == 5: q = (s % 1.7) / 1.7; d.update(don=4.5 * (int(s / 1.7) + eo(0, .5, q)), kiv=1. if q < .74 else 0., par=1.)
    elif i == 6: d.update(don=2.2 * eo(.0, .12, u), par=1., bas=sm(.22, .44, u))
    elif i == 7: d.update(par=1., bas=sm(.40, .50, u))
    elif i == 8: d.update(par=1. if u < .62 else 0., don=5 * eo(.04, .14, u), kiv=1. if .04 < u < .17 else 0., bas=sm(.08, .14, u) * (1 - sm(.56, .62, u)), alev=eo(.13, .22, u) * (1 - sm(.60, .66, u)))
    elif i == 9: d.update(set=3, tor=s, kiv=1.)
    elif i == 10: q = sm(.40, .55, u); d.update(set=4, cek=q if u < .62 else 1., kiv=0.)
    elif i == 11: d.update(set=5, isi=sm(.05, .60, u))
    elif i == 12: q = (s % 1.5) / 1.5; d.update(par=1., don=4.5 * (int(s / 1.5) + eo(0, .3, q)), kiv=1. if q < .3 else 0., bas=sm(.1, .2, q) * (1 - sm(.85, .95, q)), alev=eo(.2, .3, q) * (1 - sm(.85, .95, q)))
    return d
S = [ham(f / FPS) for f in range(NF)]
def saydam(ad, c, al, em=0.):
    m, b = mat(ad, c, 0, .08, .5, em); b.inputs['Alpha'].default_value = al; return m
SIVI = saydam('sivi', (.10, .62, .95), .42); GAZS = saydam('gazs', (.55, .85, 1.), .10); GOVS = saydam('govs', (.02, .62, .42), .34); GOVD = mat('govd', (.02, .50, .36), 0, .30, .6)[0]; UST = mat('ustp', (.05, .07, .09), 0, .4, .3)[0]
TASM = mat('tasm', (.62, .56, .46), .8, .36)[0]; SIPM = mat('sipm', (.20, .22, .26), 1, .42)[0]; CARKM = mat('carkm', (.24, .26, .30), .9, .38)[0]; KOLM = mat('kolm', (.95, .42, .02), 0, .34, .6)[0]; MEME = mat('meme', (.80, .50, .16), 1, .24)[0]; YAYM = mat('yaym', (.80, .86, .95), 1, .22)[0]; HAZ = mat('hazneic', (.03, .40, .30), 0, .4)[0]
KIV = mat('kiv', (1, .72, .25), 0, .3, 0, 9.)[0]; KIVB = mat('kivb', (1, .95, .8), 0, .3, 0, 16.)[0]; ALEV = saydam('alev', (1, .30, .02), .72, .9); ALEVI = mat('alevi', (1, .72, .12), 0, .5, 0, 1.6)[0]; ALEVM = saydam('alevm', (.05, .20, 1.), .75, .8); BAL = saydam('balon', (.85, .96, 1.), .55); GT = mat('gt', (.45, .85, 1), 0, .3, 0, 1.0)[0]
GOM = mat('gomlek', (.62, .07, .12), 0, .7, bump=.2, bs=4)[0]; DUVR = mat('duvarb', (.16, .20, .34), 0, .8, bump=.2, bs=2)[0]; MASA = mat('masa', (.42, .22, .10), 0, .38, .3, bump=.15, bs=2, var=.1, aniso=(.3, 4, 4))[0]; KREM = mat('krem', (.94, .84, .74), 0, .5, .2)[0]; PEMBE = mat('pembe', (.90, .30, .42), 0, .4, .4)[0]; MUMM = mat('mumm', (.20, .52, .90), 0, .4, .3)[0]; KAYA = mat('kaya', (.20, .19, .18), 0, .85, bump=1., bs=.8)[0]; YSL = mat('yesil', (.05, .50, .16), .1, .3, .5)[0]
KRS = saydam('kristal', (.62, .30, 1.), .80, .15); BAKIR = mat('bakir', (.80, .32, .12), 1, .28)[0]; TORPU = mat('torpu', (.38, .40, .43), 1, .4, bump=.6, bs=3)[0]; TAHTA_ = mat('sap', (.55, .28, .10), 0, .5, .2)[0]; GUN = mat('gunes', (1, .75, .15), 0, .5, 0, 5.)[0]; GOK = mat('gok', (.25, .60, 1.), 0, .4, 0, .75)[0]; PLS2 = mat('gosterge', (.10, .11, .13), 0, .55, .1, bump=.15, bs=6)[0]; ARK = mat('ark', (.45, .65, 1), 0, .3, 0, 14.)[0]; KIRM = mat('kirm', (.80, .03, .02), .1, .3, .5)[0]
def dik(o):
    import bmesh; bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
def tz(ad, prof, m, g, x=0., kesm=None, r=.08, yarim=True): o = torna(ad, prof, m, g, yarim, kesm or (kesit_malz(m) if yarim else None), r=r); o.location.x = x; return dik(o) if yarim else o
def cark(g, y0=-1.5, y1=1.5, gb=True):
    n = 26; p = []
    for k in range(n):
        for q, rr in ((-.42, RC - .62), (.16, RC + .04), (.30, RC - .02)): a = 2 * PI * (k + q) / n; p.append((rr * math.cos(a), rr * math.sin(a)))
    q = [ekst('crk', p, y0, y1, CARKM, g, .02), silx('crm', y0 - .6, y1 + .6, .8, 0, KROM, g, x=0, eks='Y')]
    q += [silx('cry', y - .22, y + .22, RC + .18, 0, CELIK, g, x=0, eks='Y', n=64) for y in ((y0 - .3, y1 + .3) if gb else (y1 + .3,))]
    q.append(silx('cri', y0 - .62, y0 - .5, .35, 0, KIRM, g, x=1.9, eks='Y', n=20)); return ebeveyn('CARK', *q)
# ---- KESİT ---- gövde x -7..7, y yarıçapı 4.5; hazne z -20..8
def oval(z0, z1, rx, ry, m, g, n=40, yarim=True, ad='ov', kesm=None):
    a = np.linspace(0, PI, n + 1) if yarim else np.linspace(0, 2 * PI, 2 * n, endpoint=False); M = len(a); V = [(rx * math.copysign(abs(math.cos(q)) ** .7, math.cos(q)), ry * math.copysign(abs(math.sin(q)) ** .8, math.sin(q)), z) for z in (z0, z1) for q in a]
    F = [(j, (j + 1) % M, (j + 1) % M + M, j + M) for j in range(M - (1 if yarim else 0))]; ix = [0] * len(F)
    if yarim: F.append((M - 1, 0, M, 2 * M - 1)); ix.append(1)
    F += [tuple(range(M))[::-1], tuple(range(M, 2 * M))]; ix += [0, 0]; o = nesne(ad, V, F, [m, kesm or m], ix); ekle(o, g); return dik(o)
k_ = []; KG = kesit_malz(GOVD)
k_ += [oval(-19, 5.4, 6.1, 3.9, SIVI, 'k', ad='sivi'), oval(5.42, 8., 6.1, 3.9, GAZS, 'k', ad='gazb')]
for x0, x1, z0, z1 in ((-7, -6.1, -19, 8), (6.1, 7, -19, 8), (-7, 7, -20.6, -19), (-7, XM - 1.7, 8, 10), (XM + 1.7, XC - 1.35, 8, 10), (XC + 1.35, 7, 8, 10)): k_.append(kutu('kbl', (x0, 0, z0), (x1, .5, z1), KG, 'k', 0))
k_ += [oval(-20.6, 10, 7, 4.6, HAZ, 'k', ad='arka')]; k_[-1].location.y = .55
k_.append(oval(-15, -14.9, .1, .1, HAZ, 'k'))
# taş yolu: borunun içinde yay ve taş
k_ += [yarimboru('tyol', [(XC, -9), (XC, ZT - 1.6)], .92, 1.35, UST, 'k'), kutu('ttap', (XC - 1.35, 0, -10), (XC + 1.35, 1.3, -9), UST, 'k', .1)]
TAS = silx('tas', -5.2, 0, .82, 0, TASM, 'k', x=0, eks='Z'); TAS.location = (XC, .1, ZT); k_.append(TAS)
yc = bpy.data.curves.new('yay', 'CURVE'); yc.dimensions = '3D'; yc.bevel_depth = .16; yc.bevel_resolution = 3; sp = yc.splines.new('POLY'); sp.points.add(219); ZB, ZU = -9., ZT - 5.2
for j, p in enumerate(sp.points): a = 2 * PI * 13 * j / 219; p.co = (XC + .66 * math.cos(a), .1 + .66 * math.sin(a), ZB + (ZU - ZB) * j / 219, 1)
yc.materials.append(YAYM); k_.append(ekle(bpy.data.objects.new('yay', yc), 'k'))
CRK = cark('k', gb=False); CRK.location = (XC, .8, ZC); k_.append(CRK)
# meme ve kapak: MEM yukarı kalkınca yol açılır
k_ += [yarimboru('mgo', [(XM, 3.6), (XM, 10.6)], 1.15, 1.7, MEME, 'k'), kutu('mtb', (XM - 1.7, 0, 2.9), (XM - .38, 1.6, 3.7), MEME, 'k', 0), kutu('mtb2', (XM + .38, 0, 2.9), (XM + 1.7, 1.6, 3.7), MEME, 'k', 0), yarimboru('fit', [(XM, 2.9), (XM, -16)], .22, .55, BEYAZP, 'k')]
MEM = ebeveyn('MEM', yarimboru('mm', [(0, 4.9), (0, 13.6)], .32, .85, MEME, 'k'), silx('mlst', 3.75, 4.85, .95, 0, KIRM, 'k', x=0, y=.1, eks='Z'), tz('mbil', [(.85, 11.1), (1.5, 11.1), (1.5, 12.0), (.85, 12.0)], MEME, 'k')); MEM.location = (XM, 0, 0); k_.append(MEM)
GZI = yarimboru('gzi', [(XM, 4.4), (XM, 13.4)], 0, .30, GT, 'k', kesm=GT); k_.append(GZI); GZI.location.y = -.05
KOL = ebeveyn('KOL', ekst('kol', [(-6.6, -.45), (-.8, -.6), (4.4, -.6), (5.2, .4), (8.6, .6), (8.9, 1.6), (4.6, 1.5), (3.2, .35), (-.8, .5), (-6.6, .35)], 1.7, 3.0, KOLM, 'k', .12), silx('klm', 1.4, 3.3, .55, 0, KROM, 'k', x=0, eks='Y'), kutu('kpd', (4.8, -1.6, .5), (8.9, 3, 1.7), KOLM, 'k', .3), kutu('kct', (-4.6, .9, -.35), (-2.5, 2, .35), KOLM, 'k', .1)); KOL.location = (.35, 0, 11.6); k_.append(KOL)
k_ += [kutu('syn', (-1.2, 2.4, 10), (6.4, 3.4, ZC + 1.4), UST, 'k', .3)]
SIP = [ekst('sip', [(-7.1, 9.6), (-6.7, 9.6), (-6.7, 19.6), (-6.2, 20.6), (-1.6, 20.6), (-1.6, 21.0), (-6.4, 21.0), (-7.1, 19.8)], 0, 4.2, SIPM, 'k', .05), kutu('sip2', (-7, 3.8, 9.6), (-1.0, 4.3, 20.8), SIPM, 'k', .1)]; SIP[0].hide_render = False; k_ += [SIP[1], SIP[0]]
KES = ebeveyn('KESIT', *k_); KES.location = (0, 0, Z)
kutu('altk', (-9, -5, 0), (9, 7, Z - 20.7), KOYU, 'altlik', .6)
PAR = ebeveyn('PAR', elips(TEN, 'par', (2.0, 1.9, 2.5), (0, 0, 0), 32), boru('prm', [(0, 0, 0), (3.4, .4, 3.0), (9, 1, 6.6), (22, 3, 12), (40, 6, 17)], 1.95, TEN, 'par'), elips(mat('tirnak', (1, .84, .74), 0, .25, .5)[0], 'par', (1.1, .5, 1.3), (-.8, -1.6, .9), 20))
rg = np.random.default_rng(9); NK_ = 90; KV = [boru('kv', [(0, 0, 0), (1, 0, 0)], .09 if n % 3 else .13, KIV if n % 3 else KIVB, 'kiv') for n in range(NK_)]; KF = rg.random((NK_, 5))
TOZ = [kure(f'toz{n}', .16, TASM, 'toz', 8) for n in range(26)]; BL = [kure(f'bl{n}', .34, BAL, 'balon', 14) for n in range(34)]; GZ = [kure(f'gz{n}', .17, GT, 'gazt', 8) for n in range(46)]
for o in KV: o.data.bevel_factor_mapping_end = 'SPLINE'
AL = ebeveyn('ALEV', torna('al1', [(0, -.4), (.9, .5), (1.55, 2.4), (1.5, 4.4), (.9, 7.4), (.3, 9.6), (0, 11)], ALEV, 'alev', r=.5, n=28), torna('al2', [(0, .8), (.7, 1.8), (.9, 3.4), (.5, 5.8), (0, 8)], ALEVI, 'alev', r=.3, n=20), torna('al3', [(0, -.6), (1.0, .0), (1.2, 1.2), (0, 2.2)], ALEVM, 'alev', r=.3, n=20))
def kucuk_alev(g): return ebeveyn('KA', torna('al1', [(0, -.4), (.9, .5), (1.55, 2.4), (1.5, 4.4), (.9, 7.4), (.3, 9.6), (0, 11)], ALEV, g, r=.5, n=20), torna('al2', [(0, .8), (.7, 1.8), (.9, 3.4), (.5, 5.8), (0, 8)], ALEVI, g, r=.3, n=16))
MA = [kucuk_alev('muma')]; MA[0].location = (-1.4, -3, 46)
# ---- KAPALI ÇAKMAK ----
def kapali(g):
    q = [oval(-20.6, 10, 7, 4.6, GOVD, g, yarim=False, ad='kgo'), oval(9.4, 12, 6.6, 4.3, UST, g, yarim=False, ad='kus')]
    q += [ekst('ksp', [(-7.1, 9.6), (-1.0, 9.6), (-1.0, 18), (-1.6, 21), (-6.4, 21), (-7.1, 19.8)], y, y + .5, CELIK, g, .05) for y in (-4.4, 3.9)] + [kutu('ksa', (-7.2, -4.4, 9.6), (-6.7, 4.4, 20), CELIK, g, .1), silx('kme', 10, 13.6, .85, 0, MEME, g, x=XM, eks='Z'), kutu('kpd', (4.8, -3, 11.6), (9, 3, 13.2), KOLM, g, .4), kutu('ky1', (-.6, -4.2, 10), (5, -3.2, ZC + 1), UST, g, .4), kutu('ky2', (-.6, 3.2, 10), (5, 4.2, ZC + 1), UST, g, .4)]
    c = cark(g, -2.4, 2.4); c.location = (XC, 0, ZC); return ebeveyn('KAPALI', *q, c), c
KP1, KC1 = kapali('d'); KP1.location = (0, 0, Z)
# ---- PASTA MASASI ---- masa üstü z=26
kutu('pzm', (-110, -110, -1), (110, 60, 0), MASA, 'pas', 0); kutu('pdv', (-110, 44, 0), (110, 46, 120), DUVR, 'pas', 0); kutu('pms', (-44, -16, 24), (44, 16, 26), MASA, 'pas', .6); [kutu('pay', (x - 1.6, -12, 0), (x + 1.6, -9, 24), MASA, 'pas', .4) for x in (-38, 38)]
torna('tbk', [(0, 26), (13, 26), (14.5, 27), (13.6, 27), (0, 26.8)], BEYAZP, 'pas', r=.1).location = (-7, -2, 0); torna('pst', [(0, 26.9), (11.4, 26.9), (11.6, 27.4), (11.6, 34), (11, 34.8), (0, 34.8)], PEMBE, 'pas', r=.4).location = (-7, -2, 0); torna('pkr', [(0, 34.4), (11.9, 34.4), (12.1, 35.4), (11.2, 36.2), (0, 36.2)], KREM, 'pas', r=.4).location = (-7, -2, 0)
[elips(KREM, 'pas', (1.5, 1.5, 2.6 + .8 * math.sin(k * 2.4)), (-7 + 11.4 * math.cos(k * PI / 8), -2 + 11.4 * math.sin(k * PI / 8), 34.2), 16) for k in range(16)]; [elips(KRMZ, 'pas', (1.25,) * 3, (-7 + 9 * math.cos(k * PI / 4 + .3), -2 + 9 * math.sin(k * PI / 4 + .3), 37), 18) for k in range(8)]
MUM = [(-12.5, -3), (-7, -5), (-1.5, -3)]
for x, y in MUM: silx('mum', 36, 45, .8, 0, MUMM, 'pas', x=x, y=y, eks='Z'); boru('ftl', [(x, y, 45), (x + .1, y, 46.4)], .16, KOYU, 'pas')
[elips(m, 'pas', (5.4, 5.4, 6.6), l, 32) for m, l in ((KRMZ, (-34, 36, 84)), (SARI, (-24, 38, 94)), (YSL, (30, 36, 88)), (MUMM, (20, 38, 97)))]; [boru('bip', [l, (l[0] + 2, 40, 40)], .12, BEYAZP, 'pas') for l in ((-34, 36, 77.6), (-24, 38, 87.6), (30, 36, 81.6), (20, 38, 90.6))]
bnt = [boru('bnt', [(-60 + 6 * k, 43, 104 - 10 * math.sin(PI * k / 20)) for k in range(21)], .25, BEYAZP, 'pas')] + [ekst('byr', [(-2.4, 0), (2.4, 0), (0, -6)], -.1, .1, (KRMZ, SARI, YSL, MUMM, PEMBE)[k % 5], 'pas', 0) for k in range(17)]
for k, o in enumerate(bnt[1:]): q = (k + 1.5) / 20; o.location = (-60 + 120 * q, 42.6, 104 - 10 * math.sin(PI * q))
KP0, KC0 = kapali('pas'); S0 = .34; KP0.scale = (S0,) * 3
ADM, KFM = adam3('pas', GOM); ADM.scale = (3.1,) * 3; ADM.location = (13, 26, 22); KL = [kol3('pas', GOM, 1.7, 2.3) for _ in range(2)]
# ---- TAŞ MI METAL Mİ ----
kutu('tms', (-60, -26, 14), (60, 26, 16), MASA, 'tas2', .5); KY = kure('kaya', 7, KAYA, 'tas2', 24); KY.location = (-8.2, 0, 21.2); KY.scale = (.80, .7, .76)
for v in KY.data.vertices: v.co *= 1 + .32 * noise.noise(v.co * .30) + .10 * noise.noise(v.co * .9)
for p in KY.data.polygons: p.use_smooth = False
FT = ebeveyn('FT', silx('fta', -6, 6, 3.6, 0, TASM, 'tas2', y=0, n=64)); FT.location = (8.2, 0, 19.7); KP2, KC2 = kapali('tas2'); KP2.scale = (.42,) * 3; KP2.location = (0, 14, 16 + 20.6 * .42)
# ---- ATÖLYE 1903 ----
kutu('azm', (-110, -110, -1), (110, 60, 0), MASA, 'atl', 0); kutu('adv', (-110, 40, 0), (110, 42, 120), mat('duvara', (.30, .24, .16), 0, .8, bump=.2, bs=2)[0], 'atl', 0); kutu('ams', (-46, -14, 22), (46, 14, 25), TAHTA_, 'atl', .5); [kutu('aay', (x - 2, -11, 0), (x + 2, -7, 22), TAHTA_, 'atl', .4) for x in (-38, 38)]
for z in (62, 80): kutu('arf', (-46, 30, z), (46, 40, z + 1.6), TAHTA_, 'atl', .3)
SE = [KRMZ, YSL, MUMM, SARI, PEMBE]
for k in range(13): x = -41 + 6.8 * k; z = 63.6 if k % 2 else 81.6; m = SE[k % 5]; o = torna('sise', [(0, 0), (2.6, 0), (2.8, 1), (2.8, 6), (1.1, 8.4), (1.1, 11), (1.5, 11.6), (0, 11.6)], m, 'atl', r=.3, n=32); o.location = (x, 35, z)
torna('blb', [(0, 25), (5, 25), (5.4, 26), (4.6, 30), (1.4, 35), (1.4, 40), (1.9, 40.6), (0, 40.6)], saydam('cama', (.4, .8, .7), .45), 'atl', r=.3).location = (-26, 2, 0); kutu('mng', (13, -4, 25), (22, 4, 31), DOKUM, 'atl', .5); kutu('mng2', (14, -5, 31), (21, -1.6, 36), DOKUM, 'atl', .4); kutu('mng3', (14, 1.6, 31), (21, 5, 36), DOKUM, 'atl', .4)
CUB = silx('cbk', 2, 17, 1.6, 34.4, TASM, 'atl', y=0, n=40); TRP = ebeveyn('TRP', kutu('trp', (-1.4, -9, -.45), (1.4, 9, .45), TORPU, 'atl', .1), silx('trs', -17, -9, 1.3, 0, TAHTA_, 'atl', x=0, eks='Y')); AD3, KF3 = adam3('atl', BEYAZP); AD3.scale = (3.1,) * 3; AD3.location = (-9, 17, 8); KL3 = [kol3('atl', BEYAZP, 1.7, 2.3) for _ in range(2)]
G3 = ebeveyn('G3', *[boru('gzl', [(1.02 * x + .62 * math.cos(a), -2.45, .35 + .62 * math.sin(a)) for a in np.linspace(0, 2 * PI, 25)], .10, PIRINC, 'atl') for x in (-1, 1)], boru('gzk', [(-.4, -2.5, .4), (.4, -2.5, .4)], .09, PIRINC, 'atl')); G3.parent = KF3
# ---- OCAK ÇAKMAĞI (kristalli) ---- yatay kesit, uç solda
o_ = [ekst('ogv', [(-4, -4), (30, -5.4), (31, -4), (31, 3.6), (30, 4.6), (-4, 3.6)], 2.6, 5, mat('ogov', (.75, .12, .08), 0, .34, .5)[0], 'och', .3)]
OG = kesit_malz(KRMZ); o_ += [kutu('ob', a, b, OG, 'och', 0) for a, b in (((-4, 0, 3), (31, 2.6, 4.2)), ((-4, 0, -5), (12.6, 2.6, -3.8)), ((19.4, 0, -5), (31, 2.6, -3.8)), ((29.8, 0, -3.8), (31, 2.6, 3)), ((-4, 0, -3.8), (-2.8, 2.6, -1.4)), ((-4, 0, 1.4), (-2.8, 2.6, 3)))]
o_ += [yarimboru('oun', [(-30, 0), (-3, 0)], 1.0, 1.5, CELIK, 'och'), silx('okr', 2.2, 6.6, 1.7, 0, KRS, 'och', y=.3, n=6), silx('okm', 6.6, 7.4, 1.9, 0, PIRINC, 'och', y=.3), silx('okn', 1.4, 2.2, 1.9, 0, PIRINC, 'och', y=.3), boru('otl', [(1.4, -.1, 0), (-4, -.3, 0), (-26.4, -.3, 0)], .26, BAKIR, 'och'), kutu('ody', (26.6, 0, -2.6), (27.6, 2.4, 2.6), OG, 'och', 0)]
CEK = ebeveyn('CEK', silx('ock', 0, 3.4, 1.7, 0, CELIK, 'och', y=.3), silx('ocs', 3.4, 6, .7, 0, CELIK, 'och', y=.3)); o_.append(CEK); DGM = kutu('dgm', (13, .1, -7.6), (19, 2.5, -3), KOLM, 'och', .4); o_.append(DGM)
oy = bpy.data.curves.new('oyay', 'CURVE'); oy.dimensions = '3D'; oy.bevel_depth = .22; oy.bevel_resolution = 3; os_ = oy.splines.new('POLY'); os_.points.add(119); oy.materials.append(YAYM); o_.append(ekle(bpy.data.objects.new('oyay', oy), 'och'))
OCK = ebeveyn('OCK', *o_); OCK.location = (4, 0, 42); OCK.scale = (.84,) * 3; OCK.rotation_euler = (0, -.92, 0); AR = [boru('ark', [(0, 0, 0)] * 9, .16 if n else .26, ARK, 'arkg') for n in range(3)]; SM = [silx('sem', 0, 1, .22, 0, ARK, 'arkg2', y=-.5)]; SM[0].parent = OCK
OX, OZ = -12.8, 15.5; kutu('ocg', (-34, -14, 0), (34, 22, 11), KOYU, 'och', .8); kutu('ocu', (-34, -14, 11), (34, 22, 12.2), CELIK, 'och', .3); silx('ogz', 12.2, 14.6, 5.2, 0, KOYU, 'och', x=OX, y=3, eks='Z', n=64); silx('ogb', 14.6, 15.5, 4.2, 0, DOKUM, 'och', x=OX, y=3, eks='Z', n=64); [boru('ozg', [(OX + 9 * math.cos(a), 3 + 9 * math.sin(a), 12.2), (OX + 9 * math.cos(a), 3 + 9 * math.sin(a), 17.6), (OX + 3 * math.cos(a), 3 + 3 * math.sin(a), 17.6)], .4, KOYU, 'och') for a in (.5, 2.6, 3.7, 5.6)]
OA = []
for n in range(20):
    a = 2 * PI * n / 20; e = ebeveyn('OA', torna('oa1', [(0, 0), (.7, 1), (.5, 2.8), (0, 4.6)], ALEVM, 'oca', r=.3, n=14), torna('oa2', [(0, .2), (.32, .8), (.2, 1.8), (0, 2.6)], mat(f'oai{n}', (.35, .7, 1), 0, .5, 0, 1.)[0], 'oca', r=.1, n=10)); e.location = (OX + 4.5 * math.cos(a), 3 + 4.5 * math.sin(a), 14.9); e.rotation_euler = (-.45 * math.sin(a), .45 * math.cos(a), 0); OA.append(e)
# ---- ARABA ---- göğüs üstü z=20
kutu('gogs', (-70, -6, 0), (70, 34, 18), PLS2, 'arb', 3.); kutu('gog2', (-70, -10, 0), (70, 0, 13), PLS2, 'arb', 3.); kutu('ggk', (-120, 90, -20), (120, 92, 140), GOK, 'arb', 0); elips(GUN, 'arb', (9, 1, 9), (16, 86, 60), 40); kutu('yol', (-120, 40, 8), (120, 90, 10), mat('cimen', (.22, .34, .10), 0, .9)[0], 'arb', 0)
kutu('agc', (-34, 70, 8), (-31, 73, 30), TAHTA_, 'arb', .5); [elips(YSL, 'arb', (10, 6, 9), (-32 + 7 * x, 71, 36 + 6 * z), 24) for x, z in ((-1, 0), (1, 0), (0, 1.2))]
boru('dir1', [(-46, 34, 16), (-36, 10, 70)], 2.4, PLS2, 'arb'); boru('dir2', [(46, 34, 16), (36, 10, 70)], 2.4, PLS2, 'arb'); kutu('tav', (-60, 0, 69), (60, 20, 74), KREM, 'arb', 1.5); kutu('ayn', (-9, 6, 58), (9, 8, 65), PLS2, 'arb', 1.); kutu('ayc', (-8, 5.6, 59), (8, 6.2, 64), mat('ayna', (.8, .85, .9), 1, .06)[0], 'arb', .3)
DRK_ = ebeveyn('DIREK', boru('dk', [(15 * math.cos(a), 0, 15 * math.sin(a)) for a in np.linspace(0, 2 * PI, 60)][:-1], 1.5, KOYU, 'arb', True), *[boru('dkk', [(0, 1, 0), (14 * math.cos(a), 0, 14 * math.sin(a))], 1.3, KOYU, 'arb') for a in (0, PI, 1.5 * PI)], silx('dkg', -1, 2, 4.4, 0, PLS2, 'arb', x=0, eks='Y')); DRK_.location = (-19, -18, 15); DRK_.rotation_euler = (-.35, 0, 0)
KP5, KC5 = kapali('arb'); KP5.scale = (.55,) * 3; KP5.rotation_euler = (PI / 2 * .0, PI / 2, 0); KP5.location = (7, 4, 18 + 4.0); ISI = [boru('isi', [(0, 0, 0)] * 12, .22, saydam(f'isi{n}', (1, .35, .05), .55, 1.2), 'isig') for n in range(5)]
isik3('pas', (34, -80, 80), (0, 6, 40), 44, 52000, (1, .93, .84)); isik3('pas', (-46, -54, 64), (0, 6, 40), 40, 26000, (.8, .88, 1)); isik3('pas', (0, 20, 110), (0, 40, 70), 40, 24000); isik3('atl', (30, -80, 80), (0, 6, 36), 40, 46000, (1, .86, .62)); isik3('atl', (-46, -54, 64), (0, 6, 40), 40, 20000); isik3('arb', (24, -30, 90), (0, 10, 20), 20, 42000, (1, .88, .62)); isik3('arb', (-30, -80, 40), (0, 0, 24), 40, 20000); isik3('k', (4, -60, 46), (0, 0, Z + 6), 26, 7000); isik3('tas2', (10, -50, 60), (0, 0, 20), 24, 14000); isik3('alev', (XM, -8, Z + 20), (XM, 0, Z + 16), 4, 500, (1, .6, .2))
ortam(); yuzey_uygula(haric=('zemin', 'duvar', 'ten', 'sac', 'beyaz', 'cizgi', 'duvarb', 'duvara', 'masa', 'gok', 'cimen', 'tirnak', 'kaya'))
KAM[:] = [(0, 0, .42, (4, -92, 60), (-2, -2, 49), (3, -84, 58), (-2, -2, 49), 44, 44, 12), (0, .42, 1, (3, -84, 58), (-2, -2, 49), (5, -46, 53), (0, -4, 49), 44, 42, 12), (1, 0, 1, (-6, -84, 42), (0, 2, 24), (6, -74, 36), (0, 2, 23.6), 44, 44, 11),
 (2, 0, 1, (-24, -96, Z + 24), (0, 0, Z - .5), (-10, -90, Z + 14), (0, 0, Z - .5), 46, 46, 11), (3, 0, 1, (-10, -80, Z + 12), (0, 0, Z + .2), (4, -72, Z + 8), (0, 0, Z + .2), 46, 46, 11), (4, 0, 1, (0, -44, Z + 16), (1, 0, Z + 13), (3, -32, Z + 15), (1.6, 0, Z + 13), 46, 46, 9), (5, 0, 1, (-2, -40, Z + 18), (-1, 0, Z + 14.6), (1, -36, Z + 16), (-1, 0, Z + 14.6), 46, 46, 9),
 (6, 0, 1, (2, -44, Z + 16), (1.4, 0, Z + 11), (-1, -38, Z + 13), (.6, 0, Z + 10.6), 46, 46, 10), (7, 0, 1, (-8, -66, Z + 6), (-1, 0, Z + 1), (-6, -50, Z + 8), (-2, 0, Z + 5), 46, 46, 10), (8, 0, 1, (2, -62, Z + 22), (0, 0, Z + 14), (-3, -56, Z + 19), (0, 0, Z + 14.6), 46, 46, 11),
 (9, 0, 1, (8, -96, 52), (-1, 4, 33), (4, -80, 46), (0, 2, 32), 46, 46, 12), (10, 0, .36, (-8, -98, 46), (2, 0, 36), (2, -84, 46), (4, 0, 38), 46, 46, 11), (10, .36, .58, (10, -50, 52), (9, 0, 47), (8, -44, 51), (8, 0, 46.4), 46, 46, 10), (10, .58, 1, (4, -78, 44), (0, 0, 34), (-8, -70, 36), (-6, 0, 25), 46, 46, 11),
 (11, 0, .55, (6, -98, 52), (0, 8, 44), (6, -86, 48), (1, 8, 38), 46, 46, 12), (11, .55, 1, (6, -86, 48), (1, 8, 38), (8, -60, 36), (6, 6, 23.5), 46, 46, 12), (12, 0, 1, (-12, -88, Z + 16), (0, 0, Z + 3), (6, -82, Z + 12), (0, 0, Z + 3), 46, 46, 11)]
grup('ortam', True)
def kivilcim(d, t, kok, yon, boy, yay_, yer=None):
    """kıvılcımlar: kok noktasından yon açısına (derece) saçılır, ışıklı kısa izler"""
    g = d['kiv']
    for n, o in enumerate(KV):
        r1, r2, r3, r4, r5 = KF[n]; om = .16 + .22 * r1; q = ((t + r2 * om) / om) % 1.; a = math.radians(yon + (r3 - .5) * yay_ + 11 * math.sin(int((t + r2 * om) / om) * 7.3 + n)); L_ = boy * (.35 + .9 * r4)
        if r5 > g: o.scale = (0, 0, 0); continue
        dx, dz = math.cos(a), math.sin(a); z = lambda w: Vector((kok[0] + dx * L_ * w, kok[1] - .6 - 2.4 * r5 * w, kok[2] + dz * L_ * w - .20 * boy * w * w)); b, e = z(q), z(min(1, q + .20)); v = e - b; o.location = b; k = (1 - q) ** .5 * boy / 9; o.scale = (max(.01, v.length), k, k); o.rotation_euler = v.to_track_quat('X', 'Z').to_euler()
def alev_kur(b, t, yer, olc):
    b = max(.01, b); fl = 1 + .10 * math.sin(t * 23) + .06 * math.sin(t * 41); AL.location = yer; AL.scale = (olc * b * (2 - fl), olc * b * (2 - fl), olc * b * fl); AL.rotation_euler = (0, .07 * math.sin(t * 9), 0)
def kur(f):
    d = S[f]; i, u, s = d['i'], d['u'], d['s']; se = d['set']; k = se == 1 and not d['kap']; t = f / FPS; bas = d['bas']
    for g, v in dict(k=k, altlik=se == 1, par=k and d['par'] > 0, kiv=d['kiv'] > 0 and se != 1 or (k and d['kiv'] > 0), toz=k and i == 4, balon=k and bas > .1 and i in (6, 7, 8, 12), gazt=k and bas > .3, alev=d['alev'] > .02, d=se == 1 and d['kap'] > 0, pas=se == 0, muma=se == 0 and u > .44, oca=se == 4 and u > .70, tas2=se == 2, atl=se == 3, och=se == 4, arkg=se == 4 and .55 < u, arkg2=se == 4 and .55 < u < .66, arb=se == 5, isig=se == 5 and u > .12, ortam=se in (1, 2, 4)).items(): grup(g, bool(v))
    if k:
        CRK.rotation_euler = (0, d['don'], 0); KOL.rotation_euler = (0, .12 * bas, 0); MEM.location.z = .62 * bas; GZI.hide_render = bas < .5
        if i in (4, 5, 6, 8, 12) or True:
            # başparmak: çarkın sağ üstünden aşağı, kola
            q = {4: u, 5: eo(0, .5, (s % 1.7) / 1.7) * .8, 6: .55 + .45 * bas, 7: .72 + .28 * bas, 12: bas}.get(i, bas); a = math.radians(lerp(72, -12, q)); rr_ = RC + 1.8; PAR.location = (XC + rr_ * math.cos(a) + .9 * q, -.2, Z + ZC + rr_ * math.sin(a)); PAR.rotation_euler = (0, .25 * q, 0)
        kok = (XC - .9, 0, Z + ZT + .2); kivilcim(d, t, kok, 158, 9.5 if i != 4 else 6., 62); alev_kur(d['alev'], t, (XM, 0, Z + 14.6), 1.)
        if i == 4:
            for n, o in enumerate(TOZ): r1, r2, r3, _, _ = KF[n]; q = (t * 1.3 + r1) % 1; o.location = (XC - .6 - 5.5 * q * (.4 + r2), -.6 - r3, Z + ZT + .1 + 2.2 * q * (r3 - .2) - 1.5 * q * q); b = 1 - q; o.scale = (b, b, b)
        for n, o in enumerate(BL): r1, r2, r3, _, _ = KF[n + 30]; q = (t * (.35 + .3 * r1) + r2) % 1; o.location = (XM + (r1 - .5) * 9 if r3 > .4 else XM + (r2 - .5) * 3, -.25, Z + lerp(-15 + 14 * r3, 5.2, q)); o.location.x = max(-5.6, min(5.6, o.location.x)); b = (.35 + .8 * q) * bas; o.scale = (b, b, b)
        for n, o in enumerate(GZ): r1, r2, r3, _, _ = KF[n + 10]; q = (t * (1.1 + .5 * r1) + r2) % 1; z = 6 + 17 * q; w = max(0, z - 14.2) * .16; o.location = (XM + (r3 - .5) * (.4 + w * 2.4), -.5, Z + z); b = bas * (1.0 if i != 8 or d['alev'] < .3 else (1 if z < 14 else 0)); o.scale = (b, b, b)
    if se == 0:
        g_ = sm(.27, .42, u); ANC = Vector((lerp(9.5, 2.7, g_), lerp(-6, -4, g_), lerp(37.5, 41.0, g_))); KP0.location = ANC; KP0.rotation_euler = (0, -.42, 0); KC0.rotation_euler = (0, d['don'], 0); bpy.context.view_layer.update(); W0 = lambda x, z: tuple(KP0.matrix_world @ Vector((x, -.5, z)))
        for e in MA: b = max(.01, sm(.44, .50, u)); e.scale = (.30 * b, .30 * b, .30 * b * (1 + .10 * math.sin(t * 19)))
        kivilcim(d, t, W0(XC - 1, ZT), 150, 6.5, 100); alev_kur(d['alev'], t, W0(XM, 15.5), .36); AL.rotation_euler = (0, -.12, 0)
        ADM.rotation_euler = (0, 0, -.1); KFM.rotation_euler = (.12, 0, -.35 + .06 * math.sin(s * 2)); h = KP0.matrix_world @ Vector((3.5, -1, -8)); kol_ayar(KL[0], (20, 24, 40), h, (3, -4, -3)); kol_ayar(KL[1], (6, 24, 40), (-20, 8, 30), (-4, -4, -2))
    if se == 2: FT.rotation_euler = (0, 0, .35 + .25 * math.sin(s * .9)); KY.rotation_euler = (0, 0, s * .25)
    if se == 3:
        y = -1 + 6.5 * math.sin(d['tor'] * 9); TRP.location = (3.2, y, 36.6); d['kiv'] = .55 + .45 * abs(math.cos(d['tor'] * 9)); kivilcim(d, t, (3, -1.5, 36), -120, 12, 120)
        KF3.rotation_euler = (.22, 0, .30 + .05 * math.sin(s * 3)); kol_ayar(KL3[0], (-2, 15, 27), (3.2, y - 13, 37), (2, -8, -6)); kol_ayar(KL3[1], (-16, 15, 27), (-2, -4, 35.4), (-3, -8, -2))
    if se == 4:
        c = d['cek']; ger = sm(.10, .38, u) if u < .40 else 1 - c if u < .62 else 0; x0 = 7.5 + 6.5 * ger if u < .40 else 7.5 + 6.5 * (1 - eo(.44, .50, u)); CEK.location.x = x0; DGM.location.z = 2.0 * sm(.08, .36, u) * (1 - .0)
        for j, p in enumerate(os_.points): a = 2 * PI * 8 * j / 119; p.co = (lerp(x0 + 3.6, 26.5, j / 119), .3 + 1.25 * math.cos(a), 1.25 * math.sin(a), 1)
        bpy.context.view_layer.update(); uc = OCK.matrix_world @ Vector((-26.6, -.5, 0)); u2 = OCK.matrix_world @ Vector((-30.2, -.5, 1.2)); r_ = np.random.default_rng(f // 2)
        for n, o in enumerate(AR):
            for q, p in zip(np.linspace(0, 1, 9), o.data.splines[0].points): j = (r_.random(3) - .5) * (1.7 if 0 < q < 1 else 0) * (1 + n * .5); v = uc.lerp(u2, q); p.co = (v.x + j[0], v.y - .4, v.z + j[2] * 1.0, 1)
            o.hide_render = GRY.get('arkg') is not True or (r_.random() < .25)
        for n, e in enumerate(OA): b = max(.01, sm(.70, .76, u)); e.scale = (b, b, b * (1 + .13 * math.sin(t * 29 + n * 2)))
        q = sm(.55, .64, u); SM[0].scale.x = 2.4; SM[0].location.x = lerp(0, -26, q); 
    if se == 5:
        w = d['isi']; KP5.location.x = 7 + (.10 * math.sin(t * 60) if w > .9 else 0); KP5.scale = (.55 * (1 + .05 * w * (1 + math.sin(t * 6)) / 2),) * 3
        for n, o in enumerate(ISI):
            for j, p in enumerate(o.data.splines[0].points): q = j / 11; p.co = (-3 + 5 * n + 1.2 * math.sin(q * 7 - t * 5 + n * 1.3), 3, 25.5 + 9 * q * w, 1)
    O.kamera(d, .97, d['sars']); bpy.context.view_layer.update(); W = lambda x, y, z: (x, y, Z + z); oc = lambda x, z: tuple(OCK.matrix_world @ Vector((x, -.4, z)))
    ANK.clear(); ANK.update(cark=W(XC + 1.4, -1, ZC + 1.8), tas=W(XC, -.8, ZT - 2.6), yay=W(XC, -.6, -2), sivi=W(-4.6, 0, -8), temas=W(XC - .6, -.6, ZT + .1), kiv=W(XM + 1, -1, ZT + 2), kol=W(8.6, -1.6, 12.8 - .9 * bas), kapak=W(XM, -.6, 4.3 + .6 * bas), meme=W(XM, -.6, 13.4), gaz=W(XM, 0, 19), gazb=W(-4.8, 0, 6.8), alev=W(XM, 0, 22), kaya=(-8.2, -5, 22), metal=(8.2, -3.6, 21), cub=(6, -1.6, 34.4), kcek=oc(CEK.location.x + 1.6, 1), kris=oc(4.4, 1), uc=oc(-28, 0), kyay=oc(20, 1), dugme=oc(16, -7), cak=(8, 0, 23), cakm=tuple(KP0.location) if se == 0 else (0, 0, 0), gunes=(16, 85, 60))
    return d
def stilli(d):
    i, s, dd = d['i'], d['s'], D[d['i']]
    return (i == 3 and s > 1.5) or (i == 4 and 1.5 < s < dd - .8) or (i == 6 and s > 1.4) or (i == 7 and s > 1.4) or (i == 9 and s > 1.1) or (i == 10 and s > .60 * dd + .8) or (i == 12 and s < 1.9)
if __name__ == '__main__': calistir(kur, stilli, ('set', 'don', 'kiv', 'bas', 'alev', 'isi', 'cek'))
