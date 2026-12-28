"""Makinenin İçinde 15 · Debriyaj. Kaynak: HowStuffWorks 'How Clutches Work' ve Haynes 'Anatomy of your car's clutch' (yay baskı plakasını diske, diski volana bastırır; pedal, çatal ve bilezik yayın ortasını iter, plaka geri çekilir; göbek yayları sarsıntıyı yutar), LuK Clutch Course, ağır araç (bilezik 8 mm ilerleyince plaka 2 mm açılır, oran 4:1), RAC '7 things to avoid when driving a manual' (ışıkta boşa al, yokuşta el freni), Auto Express 'What is riding the clutch?' (yanık kokusu, aşınma). Ölçüler temsilî, boşluklar büyütülmüştür. Mil ekseni x: motor solda, vites kutusu sağda; kamera -y."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ortak3b import *
import ortak3b as O
from gunluk3b import *
from yuzey import *
Z = 40.; RPV, RTI, RDS = 11.2, 3.4, 13.15; KB, KA = .42, -.09      # yay: dayanma, iç uç, dış uç yarıçapı; bağlı/ayrık eğim
def ham(t):
    """set 0 araba kesiti · 1 kesit · 2 dönen tam parçalar · 3 disk karşıdan | ped: pedal 0-1 · ac: parçaların açılması · wm, wd: motor ve disk açısı · egim, isi"""
    i, u, s = seg(t); T = D[i]; w = 2 * PI * .75; d = dict(i=i, u=u, s=s, set=1, ped=0., ac=0., wm=w * s, wd=w * s, hd=1., egim=0., isi=0., yurur=0., sars=0., sal=0., isik=0.)
    if i == 0: p = sm(.10, .20, u); d.update(set=0, ped=p, wd=0., hd=0., yurur=0.)
    elif i == 1: d.update(set=0, ped=.5 - .5 * math.cos(s * 2.6), wd=0., hd=0.)
    elif i == 2: d.update(set=0 if u < .42 else 1, wd=0.)
    elif i == 3: d.update(wm=w * s * .6, wd=w * s * .6)
    elif i == 4: d.update(set=2, ac=1 - eo(.12, .24, u), wd=w * T * _int(u, .16, .26), hd=sm(.16, .26, u))
    elif i == 5: d.update(ped=sm(.22, .62, u), wd=0.)
    elif i == 6: d.update(set=2, ped=1., ac=.62 * eo(.02, .14, u), wd=w * T * (.16 - .0) * (1 - (1 - cl(u / .32)) ** 2), hd=1 - sm(0, .32, u))
    elif i == 7: d.update(set=2, ped=1 - sm(.05, .45, u), ac=.62 * (1 - sm(.05, .42, u)), wd=w * T * _int(u, .34, .82), hd=sm(.34, .82, u), sars=.05 * sm(.36, .5, u) * (1 - sm(.7, .82, u)))
    elif i == 8: d.update(set=3, wd=.55 * s, sal=math.sin(s * 7.) * (.35 + .65 * abs(math.sin(s * 1.3))))
    elif i == 9: q = sm(.16, .40, u) if u < .80 else 1 - .0; d.update(ped=q, wd=0.)
    elif i == 10:
        if u < .48: d.update(set=0, egim=1., ped=.45 + .05 * math.sin(s * 5), wd=0., hd=0.)
        else: d.update(set=2, ped=.45, ac=.16, wd=w * .12 * s, hd=.12, isi=sm(.50, .86, u), sars=.03)
    elif i == 11: d.update(set=0, isik=1., ped=1 - sm(.22, .36, u), wd=0., hd=0., isi=sm(.62, .8, u))
    elif i == 12: q = .5 - .5 * math.cos(s * 2 * PI / max(2., T)); d.update(set=2, ac=q, wm=w * s, wd=w * s)
    return d
def _int(u, a, b): return 0. if u < a else ((u - a) ** 2 / (2 * (b - a)) if u < b else (b - a) / 2 + u - b)   # a..b arasında hızlanan disk
S = [ham(f / FPS) for f in range(NF)]
def saydam(ad, c, al, em=0., ro=.08):
    m, b = mat(ad, c, 0, ro, .5, em); b.inputs['Alpha'].default_value = al; return m
VOLM = mat('volm', (.30, .33, .38), .9, .34)[0]; PLKM = mat('plkm', (.05, .22, .55), .3, .36, .4)[0]; YAYT = mat('yayt', (.96, .50, .04), .2, .32, .5)[0]; BALB = mat('balata', (.42, .16, .07), 0, .62, bump=.35, bs=5); BAL = BALB[0]; DSKM = mat('dskm', (.62, .66, .70), 1, .30)[0]; KPKM = mat('kpkm', (.07, .08, .10), .4, .42, .2)[0]; BLZ = mat('blz', (.85, .88, .92), 1, .16)[0]; CTL = mat('ctl', (.02, .50, .42), .1, .34, .5)[0]; HID = mat('hid', (.95, .20, .30), 0, .3, .4, .25)[0]; SILM = saydam('silm', (.75, .88, 1), .30); ISRT = mat('isrt', (.95, .95, .92), 0, .4)[0]; ISR2 = mat('isr2', (1, .82, .10), 0, .4)[0]; HELM = mat('helm', (.80, .86, .95), 1, .2)[0]; MILM = mat('milm', (.70, .73, .78), 1, .2)[0]
KAPM = mat('kapm', (.50, .03, .02), .3, .28, 1., var=.02)[0]; MOTR = mat('motr', (.26, .28, .32), .7, .42, bump=.2, bs=1.5)[0]; MKAP = mat('mkap', (.02, .16, .42), .2, .35, .5)[0]; GOK = mat('gok', (.36, .62, .90), 0, .7)[0]; CIM = mat('cimen', (.20, .40, .12), 0, .9)[0]; ASF = mat('asf', (.09, .10, .115), 0, .8, bump=.2, bs=2)[0]; GOM = mat('gomlek', (.05, .42, .36), 0, .7, bump=.2, bs=4)[0]; DOS = mat('dosen', (.22, .10, .05), 0, .7, bump=.2, bs=3)[0]; ICM = mat('icm', (.40, .42, .46), 0, .7)[0]; YAPR = mat('yaprak', (.07, .36, .12), 0, .7)[0]; GOVT = mat('govt', (.36, .20, .09), 0, .8)[0]; LK = mat('lk', (1, .06, .03), 0, .4, 0, 3.)[0]; LS = mat('ls', (.12, .10, .03), 0, .4, .3)[0]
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
class Diyafram:
    """parmaklı yay: her karede eğimi değişir. aci: (0, 2π) tam ya da (0, π) yarım"""
    def __init__(s, ad, g, yarim, nf=18):
        s.rs = [RTI, RTI + .5, 6.2, 8.6, 9.4, 11.2, 12.6, RDS]; V = []; F = []; s.yv = []; tm = PI if yarim else 2 * PI; n = nf // 2 if yarim else nf; adm = tm / n
        for k in range(n):
            for iy in (-1, 0, 1):   # her parmak iki yarım dilim: iç kısımda yarık payı
                for ir, r in enumerate(s.rs):
                    dar = .30 if ir < 3 else (.42 if ir == 3 else .5); a = (k + .5) * adm + iy * dar * adm; V += [(q, r * math.cos(a), r * math.sin(a)) for q in (-.22, .22)]; s.yv += [(r, q) for q in (-.22, .22)]
            M = 2 * len(s.rs)
            for c in (0, 1):
                b = (k * 3 + c) * M
                for ir in range(len(s.rs) - 1):
                    p = b + 2 * ir; q = p + M; F += [(p, p + 2, q + 2, q), (p + 1, q + 1, q + 3, p + 3)] + ([(p, p + 1, p + 3, p + 2)] if c == 0 else [(q, q + 2, q + 3, q + 1)])
                F += [(b, b + M, b + M + 1, b + 1), (b + M - 2, b + M - 1, b + 2 * M - 1, b + 2 * M - 2)]
        s.o = nesne(ad, V, F, [YAYT], None, False); 
        if yarim:
            for v in s.o.data.vertices: x, y, z = v.co; v.co = (x, z, y)
        _duzelt(s.o); ekle(s.o, g); s.r = np.array([q[0] for q in s.yv]); s.q = np.array([q[1] for q in s.yv]); s.c = np.empty(len(V) * 3, np.float32); s.o.data.vertices.foreach_get('co', s.c); s.k = None
    def kur(s, k):
        if s.k == k: return
        s.k = k; s.c[0::3] = k * (RPV - s.r) + s.q; s.o.data.vertices.foreach_set('co', s.c); s.o.data.update()
def parcalar(gv, gd, gp, gy, gb, yarim):
    """gv: volan+krank, gd: disk+mil, gp: plaka, gy: yay, gb: bilezik. Eksen x, merkez 0. Döner: ebeveynler"""
    v = [tx('vol', [(0, -3.5), (5.5, -3.5), (6.2, -2.4), (13, -2.4), (13.6, -3.5), (16.8, -3.5), (16.8, 0), (14.4, 0), (14.4, -.02), (7.4, -.02), (7.2, -.9), (0, -.9)], VOLM, gv, yarim), tx('krk', [(0, -9.5), (2.7, -9.5), (2.7, -3.4), (0, -3.4)], MILM, gv, yarim)]; nt = 64; cp = []
    for k in range(nt):
        for q, r in ((-.45, 16.7), (-.2, 17.7), (.2, 17.7), (.45, 16.7)): a = (PI if yarim else 2 * PI) * (k + q) / (nt / 2 if yarim else nt); cp.append((r * (math.sin(a) if yarim else math.cos(a)), r * (math.cos(a) if yarim else math.sin(a))))
        if yarim and k >= nt // 2 - 1: break
    if yarim: cp = [(max(0, a), b) for a, b in cp]
    v.append(ex('dis', cp, -3.1, -1.7, DSKM, gv, .03))
    if not yarim: v += [silx('vc', -4.1, -3.4, .6, 4.3 * math.sin(a), KROM, gv, y=4.3 * math.cos(a), n=6) for a in np.arange(6) * PI / 3] + [silx('vi', -.05, .06, .7, 15.6 * math.sin(a), ISRT, gv, y=15.6 * math.cos(a), n=20) for a in np.arange(3) * 2 * PI / 3] + [silx('vi2', -3.62, -3.4, 1.1, 14.8 * math.sin(a), ISRT, gv, y=14.8 * math.cos(a), n=24) for a in np.arange(3) * 2 * PI / 3]
    V_ = ebeveyn('VOLAN', *v)
    q = [tx('dsc', [(6.9, -.22), (13.2, -.22), (13.2, .22), (6.9, .22)], DSKM, gd, yarim, r=0)]
    if yarim: q += [tx('blt', [(8.4, x0), (13.8, x0), (13.8, x1), (8.4, x1)], BAL, gd, True, r=.05) for x0, x1 in ((-1.3, -.22), (.22, 1.3))] + [tx('dsc2', [(3., -.22), (7, -.22), (7, .22), (3., .22)], DSKM, gd, True, r=0), tx('dsk3', [(3.4, -1.), (7.4, -1.), (7.4, -.6), (3.4, -.6)], DSKM, gd, True, r=0), tx('dsk4', [(3.4, .6), (7.4, .6), (7.4, 1.), (3.4, 1.)], DSKM, gd, True, r=0)] + [silx('gyk', -.95, .95, .95, zz, HELM, gd, y=.2, n=24) for zz in (-5.3, 5.3)]
    else:
        for k in range(16):
            a0, a1 = 2 * PI * (k + .06) / 16, 2 * PI * (k + .94) / 16; p = [(r * math.cos(a), r * math.sin(a)) for r, A in ((8.4, np.linspace(a0, a1, 7)), (13.8, np.linspace(a1, a0, 7))) for a in A]; q += [ex('blp', p, x0, x1, ISR2 if k == 0 else BAL, gd, .06) for x0, x1 in ((-1.3, -.22), (.22, 1.3))]
        p = [((7.4 if j % 2 == 0 else 7.4) * math.cos(a), 7.4 * math.sin(a)) for j, a in enumerate(np.linspace(0, 2 * PI, 72, endpoint=False))]; YP = [ex('yp', p, x0, x1, DSKM, gd, 0) for x0, x1 in ((-1.05, -.65), (.65, 1.05))]; 
        for o in YP:
            kes = []
            for a in np.arange(6) * PI / 3: c = kutu('kes', (-2, -1.75, 4.3), (2, 1.75, 6.5), DSKM, None or 'gecici', 0); c.data.transform(Matrix.Rotation(-a, 4, 'X')); kes.append(c)
            c = silx('kes2', -2, 2, 3.0, 0, DSKM, 'gecici', n=32); kes.append(c); bosalt(o, *kes); G['gecici'] = []
        q += YP + [silx('pr', -1.35, 1.35, .42, 7.05 * math.sin(a), PIRINC, gd, y=7.05 * math.cos(a), n=16) for a in np.arange(6) * PI / 3 + PI / 6]
    D_ = ebeveyn('DISK', *q); sp = []
    for k in range(8): a = 2 * PI * k / 8; sp.append(kutu('spl', (-3.4, -.28, 1.45), (30, .28, 1.95), MILM, gd, .05)); sp[-1].data.transform(Matrix.Rotation(a, 4, 'X'))
    gb_ = [tx('gob', [(1.95, -1.9), (3.1, -1.9), (3.1, 1.9), (1.95, 1.9)], KROM, gd, yarim)]
    if not yarim:
        for a in np.arange(6) * PI / 3 + PI / 6: c = kutu('tirn', (-.5, -.95, 2.8), (.5, .95, 6.4), KROM, gd, .15); c.data.transform(Matrix.Rotation(-a, 4, 'X')); gb_.append(c)
    H_ = ebeveyn('GOBEK', *gb_); M_ = ebeveyn('MIL', silx('mil', -5.4, 26, 1.5, 0, MILM, gd, n=40), *sp)
    pl = [tx('plk', [(7.6, 0), (14.2, 0), (14.2, 2.2), (13.6, 2.6), (13.55, 3.5), (12.75, 3.5), (12.6, 2.6), (8.2, 2.6), (7.6, 2.0)], PLKM, gp, yarim)]
    if not yarim: pl += [silx('pi', 2.5, 2.72, .75, 10.4 * math.sin(a), ISRT, gp, y=10.4 * math.cos(a), n=20) for a in np.arange(3) * 2 * PI / 3 + .5] + [silx('pu', 1.0, 1.3, .1, 0, PLKM, gp, n=6)]
    P_ = ebeveyn('PLAKA', *pl); Y_ = Diyafram('yay', gy, yarim); YE = ebeveyn('YAY', Y_.o)
    B_ = ebeveyn('BILEZIK', tx('blz', [(2.15, 1.0), (3.0, 1.0), (3.0, .5), (3.3, .22), (4.1, .5), (4.5, 1.0), (4.5, 2.6), (2.15, 2.6)], BLZ, gb, yarim), tx('blk', [(2.15, 2.6), (3.6, 2.6), (3.6, 4.4), (2.15, 4.4)], CTL, gb, yarim)); return dict(V=V_, D=D_, H=H_, M=M_, P=P_, Y=Y_, YE=YE, B=B_)
def gyay(g):
    q = []
    for k in range(6): o = yaybir('gy', .86, 3.1, 5, .20, HELM, g); q.append(o)
    return q
KS = parcalar('ks', 'ks', 'ks', 'ks', 'ks', True); TM = parcalar('tv', 'td', 'tp', 'ty', 'tb', False); GY = gyay('td')
# kapak (yalnız kesitte) ve dayanma halkaları
KPK = ebeveyn('KAPAK', tx('kpk', [(14.9, -7.4), (16.8, -7.4), (16.8, -6.8), (15.6, -6.6), (15.6, 1.7), (10.2, 1.7), (10.2, 1.05), (14.9, .95)], KPKM, 'ks', True, r=.05), *[tx('hlk', [(RPV + .32 * math.cos(a), x + .32 * math.sin(a)) for a in np.linspace(0, 2 * PI, 12, endpoint=False)], KROM, 'ks', True, r=0) for x in (-1.12, -.02)]); KPK.location = (0, 0, Z)
# çatal, pedal, hidrolik (kesit seti)
CP = Vector((6.4, 0, Z - 9.5)); CAT = ebeveyn('CATAL', ekst('ct', [(-.8, 10.6), (.5, 10.9), (.9, 0), (.8, -11.6), (-.6, -11.6), (-.9, 0)], -.6, .8, CTL, 'ks', .15), kutu('ctu', (-1.5, -.8, 8.6), (.2, 1.2, 12.2), CTL, 'ks', .3)); CAT.location = CP; kure('ctm', 1.15, KROM, 'ks', 24).location = (CP.x + 1.5, .2, CP.z); kutu('cts', (CP.x + 1.8, -.6, CP.z - .8), (CP.x + 11.4, 1.4, CP.z + .8), KPKM, 'ks', .2)
kutu('vk', (17.6, 0, Z - 13), (32, 9, Z + 13), MOTR, 'ks', .8); kutu('vkk', (17.2, -1.2, Z - 4), (18.4, 9, Z + 4), KPKM, 'ks', .4)
YP_ = Z - 20.4; SLV = [silx('slv', -3.4, 2.0, 1.6, YP_, SILM, 'ks', y=0, n=40), silx('slk', -4.2, -3.3, 1.75, YP_, KPKM, 'ks', y=0, n=40)]; SPI = ebeveyn('SPI', silx('spi', 0, 1.0, 1.45, 0, KOYU, 'ks', n=40), silx('spm', 1., 5.4, .45, 0, KROM, 'ks', n=20)); SPI.location = (5.6, 0, YP_); SSV = silx('ssv', 0, 1, 1.42, 0, HID, 'ks', n=32); SSV.location = (-3.3, 0, YP_)
PP = Vector((-20.5, 0, 20.5)); PED = ebeveyn('PEDAL', ekst('pd', [(-.7, .8), (.7, .8), (.6, -13), (-.6, -13)], -.6, .6, KPKM, 'ks', .15), kutu('pdt', (-1.7, -2.6, -15.4), (-.2, 2.6, -11.6), PLST, 'ks', .4), silx('pdm', -1.2, 1.2, 1.0, 0, KROM, 'ks', x=0, eks='Y')); PED.location = PP; ZM = 14.6; MST = [silx('mst', -14.5, -8.2, 1.7, ZM, SILM, 'ks', y=0, n=40), silx('msk', -8.3, -7.4, 1.85, ZM, KPKM, 'ks', y=0, n=40), kutu('msh', (-12.4, -1.2, ZM + 1.7), (-9.4, 1.2, ZM + 4.4), SILM, 'ks', .3)]; MPI = ebeveyn('MPI', silx('mpi', 0, 1.0, 1.55, 0, KOYU, 'ks', n=40), silx('mpm', -7, 0, .42, 0, KROM, 'ks', n=20)); MPI.location = (-13.6, 0, ZM); MSV = silx('msv', 0, 1, 1.52, 0, HID, 'ks', n=32); boru('hrt', [(-7.5, 0, ZM), (-6.9, 0, ZM), (-6.3, 0, ZM + .3), (-6., 0, ZM + 1.0), (-6., 0, YP_ - 1.0), (-5.7, 0, YP_ - .3), (-5.1, 0, YP_), (-4.2, 0, YP_)], .55, HID, 'ks'); KBC = kol3('ks', PANT, 1.6, .1); AYK = [elips(KOYU, 'ks', (3.6, 1.7, 1.5), (0, 0, 0), 28), elips(KOYU, 'ks', (1.6, 1.6, 2.2), (0, 0, 0), 20)]
kutu('ksz', (-26, -5, 0), (24, 10, 1.6), KPKM, 'ks', .5); kutu('ksd', (-21.5, 2, 1), (-19.5, 5, 22), KPKM, 'ks', .3)
# tam setin tekerleği ve sehpası
TK = ebeveyn('TEK', torna('lst', [(5.6, -2.4), (8.6, -2.4), (9.6, -1.6), (9.6, 1.6), (8.6, 2.4), (5.6, 2.4)], LASTIK, 'tw', r=.5), torna('jnt', [(4.9, -2.1), (5.8, -2.1), (5.8, 2.1), (4.9, 2.1)], KROM, 'tw', r=.1), *[kutu('kl', (-.8, -5.3, -.5), (.8, 5.3, .5), DSKM, 'tw', .2) for _ in range(3)], silx('tgb', -1.2, 1.2, 1.9, 0, KROM, 'tw', x=0, y=0, eks='Z'), kutu('tis', (-.6, 6.2, -2.55), (.6, 8.6, 2.55), ISR2, 'tw', .1))
for k, o in enumerate([o for o in TK.children if o.name.startswith('kl')]): o.data.transform(Matrix.Rotation(k * PI / 3, 4, 'Z'))
for o in TK.children: o.data.transform(Matrix.Rotation(PI / 2, 4, 'Y'))
MTR = [kutu('mb', (-34, -8, Z - 11), (-14.5, 8, Z + 11), MOTR, 'tm', 1.), kutu('mbk', (-33, -6.5, Z + 11), (-15.5, 6.5, Z + 15), MKAP, 'tm', 1.2), *[silx('mbs', Z + 14.6, Z + 16.4, 1.1, 0, KOYU, 'tm', x=x, y=0, eks='Z', n=24) for x in (-30, -25.6, -21.2, -17)], *[kutu('mbf', (-32, -8.6, Z - 8 + 4 * k), (-16.5, -7.6, Z - 6.6 + 4 * k), KPKM, 'tm', .2) for k in range(4)], kutu('mba', (-30, -6, 0), (-18, 6, Z - 11), KPKM, 'tm', .6)]; kutu('tba', (-34, -9, 0), (36, 9, 1.6), KPKM, 'tm', .5); [kutu('tby', (x - 1, -1.5, 1), (x + 1, 1.5, Z - 1.6), KPKM, 'tm', .2) for x in (18.4,)]; silx('tyy', 17.3, 19.5, 2.8, Z, KPKM, 'tm', n=36)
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
VL0 = ebeveyn('VL0', *[silx('v0', -20.2, -18.8, 5.6, 0, VOLM, 'arc', n=56), *[silx('v0i', -20.3, -18.7, .7, 4.6, ISRT, 'arc', n=16)]]); VL0.location = (0, 0, 16.6); DS0 = ebeveyn('DS0', silx('d0', -.5, .5, 5.0, 0, YAYT, 'arc', n=56)); PL0 = ebeveyn('PL0', silx('p0', -.6, .6, 5.3, 0, PLKM, 'arc', n=56)); e_(VL0); e_(DS0); e_(PL0); e_(ekst('vk0', [(-13.6, 11.6), (-13.6, 21.6), (-5, 20), (6, 18), (6, 13.4), (-5, 12)], -4, 4, MOTR, 'arc', .6)); e_(silx('sft', 6, 62, 1.1, 14.6, KROM, 'arc', n=24)); e_(silx('mil0', -19, -13, .8, 16.6, MILM, 'arc', n=20)); e_(boru('vts', [(4, -2, 18), (3, -2, 24), (1.6, -2, 27)], .5, KROM, 'arc')); e_(elips(KOYU, 'arc', (1.3, 1.3, 1.3), (1.5, -2, 28), 20))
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
ISK = ebeveyn('ISIK', silx('id', 0, 47, .9, 0, KPKM, 'isk', x=0, y=0, eks='Z', n=24), kutu('ik', (-3.6, -2.4, 46), (3.6, 2.4, 64), KPKM, 'isk', .8), *[silx('il', -3.0, -2.2, 2.3, z, m, 'isk', x=0, eks='Y', n=36) for z, m in ((60.2, LK), (55, LS), (49.8, LS))]); ISK.location = (-22, 24, 0)
isik3('arc', (-30, -90, 80), (-6, 0, 24), 44, 52000, (1, .95, .88)); isik3('arc', (50, -60, 60), (0, 0, 24), 40, 20000, (.85, .92, 1)); isik3('arc', (0, 40, 110), (0, 100, 40), 60, 30000); isik3('ks', (-2, -70, Z + 22), (0, 0, Z - 6), 30, 7000); isik3('tm', (26, -60, Z + 26), (0, 0, Z), 28, 15000); isik3('td3', (20, -60, Z + 26), (0, 0, Z), 28, 14000)
silx('stb', -1.2, 6, 1.6, Z, MILM, 'td3', x=0, eks='Y', n=40); [kutu('stk', (-.3, -1.25, 1.3), (.3, 6, 2.0), MILM, 'td3', .05).data.transform(Matrix.Translation((0, 0, Z)) @ Matrix.Rotation(k * PI / 4, 4, 'Y')) for k in range(8)]; ortam(); yuzey_uygula(haric=('zemin', 'duvar', 'ten', 'sac', 'beyaz', 'cizgi', 'gok', 'cimen', 'asf', 'yaprak', 'govt', 'icm', 'isrt', 'isr2'))
BI = next(n for n in BAL.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs; BI['Emission Color'].default_value = (1, .16, .02, 1)
KAM[:] = [(0, 0, .30, (-22, -138, 44), (-9, 0, 29), (-16, -118, 40), (-9, 0, 27), 46, 46, 13), (0, .30, 1, (-16, -118, 40), (-9, 0, 27), (-14, -76, 32), (-11, 0, 21.5), 46, 46, 12), (1, 0, 1, (-20, -54, 30), (-10, 0, 17.5), (-14, -60, 27), (-11, 0, 18.5), 46, 46, 10), (2, 0, .42, (-14, -80, 34), (-13, 0, 21), (-17, -46, 24), (-16, 0, 18), 46, 46, 11), (2, .42, 1, (4, -110, Z + 8), (-3, 0, Z - 10), (0, -104, Z + 4), (-3, 0, Z - 9), 46, 46, 12),
 (3, 0, 1, (9, -88, Z + 6), (0, 0, Z - .5), (3, -82, Z + 4), (0, 0, Z - .5), 46, 46, 11), (4, 0, 1, (46, -112, Z + 26), (3, 0, Z - 2), (36, -104, Z + 20), (4, 0, Z - 2), 46, 46, 13), (5, 0, .32, (-6, -104, Z - 2), (-3, 0, Z - 11), (-4, -98, Z - 4), (-3, 0, Z - 11), 46, 46, 12), (5, .32, 1, (-4, -98, Z - 4), (-3, 0, Z - 11), (3, -76, Z + 2), (0, 0, Z - 6), 46, 46, 11),
 (6, 0, 1, (46, -108, Z + 22), (4, 0, Z - 2), (32, -102, Z + 17), (4, 0, Z - 2), 46, 46, 13), (7, 0, 1, (36, -106, Z + 20), (4, 0, Z - 2), (44, -100, Z + 22), (3, 0, Z - 2), 46, 46, 13), (8, 0, 1, (-10, -66, Z + 5), (0, 0, Z - 5.5), (6, -56, Z + 2), (0, 0, Z - 5), 46, 46, 11), (9, 0, 1, (4, -48, Z + 13), (-.6, 0, Z + 6.5), (1, -41, Z + 12), (-.8, 0, Z + 7), 46, 46, 10),
 (10, 0, .48, (-26, -140, 42), (-8, 0, 30), (-20, -120, 40), (-9, 0, 28), 46, 46, 13), (10, .48, 1, (34, -76, Z + 20), (-1, 0, Z - 1), (26, -58, Z + 15), (-2, 0, Z), 46, 46, 11), (11, 0, .5, (-24, -140, 46), (-10, 0, 37), (-18, -120, 42), (-10, 0, 34), 46, 46, 13), (11, .5, 1, (-18, -120, 42), (-10, 0, 34), (-14, -96, 36), (-9, 0, 25), 46, 46, 12), (12, 0, 1, (48, -114, Z + 26), (3, 0, Z - 2), (34, -106, Z + 20), (3, 0, Z - 2), 46, 46, 13)]
def yerles(P, ped, ac, wm, wd, z=Z):
    k = lerp(KB, KA, ped); cek = 1.0 * ped; xv = -7.4 - 5.5 * ac; xd = -6.1 + .5 * ped - .6 * ac; xp = -4.8 + cek + 4. * ac; xy = -.58 + 8. * ac; xb = xy + k * (RPV - RTI - .1) + 1.5 * ac
    P['V'].location = (xv, 0, z); P['D'].location = P['H'].location = (xd, 0, z); P['M'].location = (-.0, 0, z); P['P'].location = (xp, 0, z); P['YE'].location = (xy, 0, z); P['B'].location = (xb, 0, z); P['Y'].kur(round(k, 4)); return xv, xd, xp, xy, xb
def kur(f):
    d = S[f]; i, u, s = d['i'], d['u'], d['s']; se = d['set']; t = f / FPS; p = d['ped']; d['hiz'] = d['hd']
    for g, v in dict(ortam=se != 0, arc=se == 0, isk=se == 0 and i == 11, ks=se == 1, tv=se == 2, tp=se == 2, ty=se == 2, tb=se == 2, tw=se == 2, tm=se == 2, td=se in (2, 3), td3=se == 3).items(): grup(g, bool(v))
    BI['Emission Strength'].default_value = 5.5 * d['isi'] ** 1.6 if se == 2 else 0.; xs = (0,) * 5
    if se == 1:
        xs = yerles(KS, p, 0, 0, 0); KS['M'].rotation_euler = (d['wd'], 0, 0); b = xs[4]; al = math.atan2((b + 4.4 + .9) - CP.x, 9.6); CAT.rotation_euler = (0, al, 0); xl = CP.x - 10.9 * math.sin(al); SPI.location.x = xl - 6.2; SSV.scale.x = max(.05, SPI.location.x + 3.3)
        pa = -.36 * p; PED.rotation_euler = (0, pa, 0); xr = PP.x + 5.9 * math.sin(-pa) ; MPI.location.x = xr + 6.9; MSV.location = (MPI.location.x + 1, 0, ZM); MSV.scale.x = max(.05, -8.3 - MPI.location.x - 1); px, pz = PP.x + 13.6 * math.sin(-pa) - 1.8, PP.z - 13.6 * math.cos(pa); yk = i in (2, 3, 9); AYK[0].location = (px - 1.6, -.4, pz - .6); AYK[0].rotation_euler = (0, -.95, 0); AYK[1].location = (px - 3.6, -.4, pz + .4); kol_ayar(KBC, (px - 13, 0, pz + 15), (px - 3.8, 0, pz + 1.0), (3.5, 0, 2.5))
    if se == 2:
        xs = yerles(TM, p, d['ac'], d['wm'], d['wd']); 
        for k in ('V', 'P', 'YE'): TM[k].rotation_euler = (d['wm'], 0, 0)
        for k in ('D', 'H', 'M'): TM[k].rotation_euler = (d['wd'], 0, 0)
        TK.location = (23.6, 0, Z); TK.rotation_euler = (d['wd'], 0, 0); TM['M'].hide_render = False
        for k, o in enumerate(GY): a = d['wd'] + k * PI / 3; o.location = (xs[1], -5.4 * math.sin(a), Z + 5.4 * math.cos(a)); o.rotation_euler = (a, 0, PI / 2) if False else (Matrix.Rotation(a, 4, 'X') @ Matrix.Rotation(PI / 2, 4, 'Z')).to_euler(); o.scale = (.95, 1, 1)
    for o in TM['M'].children: o.hide_render = se != 2
    if se == 3:
        Rz = Matrix.Rotation(-PI / 2, 4, 'Z'); dl = .13 * d['sal']; TM['D'].location = TM['H'].location = (0, 0, Z); TM['D'].rotation_euler = (d['wd'] + dl * .6, 0, -PI / 2); TM['H'].rotation_euler = (d['wd'] - dl * .6, 0, -PI / 2)
        for k, o in enumerate(GY): a = d['wd'] + dl * .6 + k * PI / 3; o.matrix_world = Matrix.Translation((0, 0, Z)) @ Rz @ Matrix.Rotation(a, 4, 'X') @ Matrix.Translation((0, 0, 5.4)) @ Matrix.Rotation(PI / 2, 4, 'Z') @ Matrix.Translation((.45 * d['sal'], 0, 0)) @ Matrix.Diagonal((.92 - .26 * abs(d['sal']), 1, 1, 1))
    if se == 0:
        eg = -.24 * d['egim']; ti = .05 * math.sin(t * 60); MT0.location = (0, 0, ti); KS0.rotation_euler = (t * 14, 0, 0); VL0.rotation_euler = (t * 14, 0, 0); DS0.location = (-17.9 + .55 * p, 0, 16.6); PL0.location = (-16.7 + 1.5 * p, 0, 16.6); pa = -.30 * p; pb = [pa, 0, 0]
        for o, q in zip(PD0, pb): o.rotation_euler = (0, -q, 0)
        kalk = 1 - sm(.36, .5, u) if False else (sm(.36, .48, u) if i == 11 else 0); px, pz = -6.6 - 8.8 * math.sin(-pa) + 1.0, 23.4 - 8.8 * math.cos(pa); fx, fz = lerp(px + 1.2, 1.5, kalk), lerp(pz - .3, 11.8, kalk); AY0.location = (fx, -4.8, fz); AY0.rotation_euler = (0, lerp(.75, 0, kalk), 0); kol_ayar(BC, (14.6, -4.4, 20.6), (fx + 1.6, -4.8, fz + .9), (-1.2, -.3, 5.2)); [kol_ayar(k, (14.4, y * 1.05, 30), (2.6, y, 31.5), (0, y * .3, -2.4)) for k, y in zip(KL, (-4.6, 4.6))]
        KF.rotation_euler = (.04, 0, .06 * math.sin(s * 2) + (.55 if i == 11 and u < .3 else 0.)); ARB.rotation_euler = (0, -eg, 0); YRD.rotation_euler = (0, -eg, 0); ARB.location = (.35 * math.sin(s * 5) * d['egim'], 0, 0); TK0.rotation_euler = (0, .04 * math.sin(s * 5) * d['egim'], 0)
    O.kamera(d, .97, d['sars']); bpy.context.view_layer.update(); W = lambda x, z, y=-.3: (x, y, Z + z); xv, xd, xp, xy, xb = xs; A_ = lambda x, y, z: tuple(ARB.matrix_world @ Vector((x, y, z))); kk = lerp(KB, KA, p)
    ANK.clear(); ANK.update(volan=W(xv - 1.8, 13.5), disk=W(xd, 11.5), plaka=W(xp + 1.2, 9), yay=W(xy + kk * (RPV - 6), 6), yayalt=W(xy + kk * (RPV - 6), -6), bilezik=W(xb + 2, 3.2), uc=W(xb, 3.4), kenar=W(xy + kk * (RPV - RDS), RDS), dayan=W(xy, RPV), boslukust=W(-7.4 + .5 * max(p, .01), 11), catal=W(CP.x, -14), pedal=(PP.x - 1.5, -2, 8), motor=(-24, -9, Z + 2), teker=(23.6, -9, Z), tdisk=(xd, -13.8, Z), tvolan=(xv - 1.7, -17, Z), tplaka=(xp + 1.2, -14, Z), gobek=(0, -2, Z + 5.4), dskm=(0, -1.5, Z), pedal0=A_(-6, -5, 14.5), deb0=A_(-17, -6, 17), motor0=A_(-27, -6, 18), kafa0=A_(14, -5, 36), tek0=A_(-27, -18, 8), isik=(-22, 21, 60.2), vites0=A_(1.5, -3, 28), silin=(-11, -1, ZM), silin2=(-1, -1, YP_))
    return d
def stilli(d):
    i, s, dd = d['i'], d['s'], D[d['i']]
    return (i == 3 and s > 1.5) or (i == 5 and 1.4 < s < .40 * dd) or (i == 6 and s > .40 * dd + .7) or (i == 8 and s > 1.5) or (i == 10 and 1.2 < s < .48 * dd) or (i == 12 and s < 1.9)
if __name__ == '__main__': calistir(kur, stilli, ('set', 'ped', 'ac', 'hiz', 'isi', 'sal', 'egim'))
