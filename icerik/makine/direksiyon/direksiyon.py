"""Makinenin İçinde 25 · Hidrolik direksiyon (kremayer tipi). Kaynak: HowStuffWorks 'How Car Steering Works' (dişli çubuğun üstünde piston, iki yanında iki yağ girişi; burulma çubuğu ve döner vana; düz giderken iki hatta eşit basınç; kayışla dönen paletli pompa), Wikipedia 'Power steering' (1926 Davis; 1951 Chrysler Imperial; arıza hâlinde direksiyon ağırlaşır ama çalışır), Bergische Universität Wuppertal (icattan 25 yıl sonra seri üretim), KBB ve 1A Auto (dönüşte inleme sesi = yağ az olabilir). Ölçüler temsilî; burulma büyütülmüştür. Araba önden görünür: dişli çubuk x boyunca, kamera -y."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ortak3b import *
import ortak3b as O
from araba_kesit import *
from yuzey import *
from yardim3b import *
q0 = Q(0, ('bu', 'sana'), 0, .65); q1 = Q(1, ('bugün', 'şimdi'), 0, .6); q4 = Q(4, 'düz', 0, .4); q5 = Q(5, ('içerideki',), 0, .35); q5b = Q(5, ('yağın', 'yağa'), 0, .8); q6 = Q(6, ('piston', 'basınçlı'), 1 if Q(6, 'piston', 1, 0) else 0, .4); q6b = Q(6, 'tekerlekler', 0, .6); q7 = Q(7, ('bırakınca',), 0, .6); q8 = Q(8, ('direksiyon', 'araba'), 0, .3); q8b = Q(8, ('ama', 'fakat'), 0, .8); q9 = Q(9, ('seri', 'satılan'), 0, .5); q10 = Q(10, 'yağ', 0, .5); q10b = Q(10, ('ustana', 'hemen'), 0, .75); q11 = Q(11, 'pompa', 0, .5)
def ham(t):
    """set 0 araba · 1 düzenek · 2 burulma çubuğu + vana · 3 yağ kabı | tr: dişli çubuğun yolu (-1..1) · bur: burulma (-1..1) · yag: yağ doluluğu 0-1 · pmp: pompa çalışıyor · sev: yağ seviyesi · yol: arabanın hızı · mt: motor"""
    i, u, s = seg(t); d = dict(i=i, u=u, s=s, set=1, tr=0., bur=0., yag=1., pmp=1., sev=.8, yol=0., mt=1., zor=0., kap=0., sars=0., dok=0.); sal = math.sin(s * 1.5)
    if i == 0: d.update(set=0, tr=math.sin(min(s, 4.6) * 1.35))
    elif i == 1:
        if u < q1 - .02: d.update(set=0, mt=0., pmp=0., zor=1., tr=.55 * sm(.1, .9, u / q1) + .05 * math.sin(s * 9))
        else: v = (u - q1) * D[1]; d.update(tr=.9 * math.sin(v * 1.5), bur=.9 * math.cos(v * 1.5))
    elif i == 2: d.update(kap=float(u < .42))
    elif i == 3: d.update(tr=.9 * math.sin(s * 1.1), bur=.8 * math.cos(s * 1.1), yag=1.)
    elif i == 4: d.update()
    elif i == 5: d.update(set=2, bur=sm(.03 if q5 < .1 else q5 - .05, q5b + .02, u))
    elif i == 6: b = sm(.02, .14, u) * (1 - sm(.90, 1, u)); d.update(bur=b, tr=-.85 + 1.75 * sm(q6 - .04, .96, u))
    elif i == 7: a = .35 * sm(.05, .15, u) + .65 * sm(.28, .42, u); d.update(set=2, bur=a * (1 - sm(q7, q7 + .12, u)))
    elif i == 8: k = sm(.08, q8 - .02, u); d.update(yag=1 - k, pmp=1 - k, tr=-.3 * (1 - k) + .9 * sm(q8, .96, u) + .03 * math.sin(s * 17) * (u > q8b), bur=.15, zor=sm(q8b - .05, q8b + .05, u))
    elif i == 9: d.update(tr=.9 * sal, bur=.9 * math.cos(s * 1.5))
    elif i == 10: d.update(set=3, sev=.16 + .60 * sm(q10b + .02, .95, u), dok=sm(q10b - .06, q10b + .02, u))
    elif i == 11: k = sm(q11 - .16, q11, u); d.update(set=0, yol=1., mt=1 - k, pmp=1 - k, zor=k, tr=.30 * math.sin(s * 1.6) * (1 - k) + .08 * math.sin(s * 8) * k)
    elif i == 12: d.update(tr=.9 * math.sin(s * 2 * PI / max(2., D[i])), bur=.9 * math.cos(s * 2 * PI / max(2., D[i])))
    return d
S = [ham(f / FPS) for f in range(NF)]; YOLX = np.cumsum([d['yol'] * 62 for d in S]) / FPS; PMA = np.cumsum([d['pmp'] * 3.4 for d in S]) / FPS; MTA = np.cumsum([d['mt'] * 9. for d in S]) / FPS; AKI = np.cumsum([abs(d['bur']) * .55 * d['pmp'] for d in S]) / FPS
CGB = mat('cgb', (.80, .84, .90), 1, .16)[0]; PIN = mat('pin', (1, .42, .02), .35, .30, .4)[0]; PST = mat('pst', (.05, .62, .30), .2, .30, .5)[0]; GVS = mat('gvs', (.22, .26, .33), .7, .34, .2)[0]; VNG = mat('vng', (.06, .26, .66), .3, .32, .5)[0]; BRM = mat('brm', (.92, .94, 1), 1, .14)[0]; POM = mat('pom', (.16, .19, .24), .6, .4)[0]; RTM = mat('rtm', (.72, .75, .80), .15, .38, .2)[0]; SIY = mat('siy', (.02, .02, .025), 0, .5)[0]; HRT = mat('hrt', (.03, .032, .04), 0, .55)[0]; KAY = mat('kay', (.015, .015, .018), 0, .7)[0]; ROT2 = mat('rot2', (1, .48, .05), .2, .32, .5)[0]
def yagm(ad, c): return mat(ad, c, 0, .30, .3, .62, c)[0]
KIZ, MVI, SRI = (.95, .05, .01), (.02, .22, .85), (.95, .48, .03); YP, YR, YL, YS = yagm('yp', KIZ), yagm('yr', MVI), yagm('yl', SRI), yagm('ys', SRI); TNP, TNR = mat('tnp', (1, .75, .55), 0, .3, 0, 2.2)[0], mat('tnr', (.55, .80, 1), 0, .3, 0, 2.2)[0]; BOS = mat('bos', (.05, .055, .065), 0, .6)[0]
def tx(ad, prof, m, g, yarim=False, r=.10, n=72, z=0.):
    """(yarıçap, x) profilini x ekseni çevresinde döndürür; yarim: arka yarı + kesit yüzü (y=0)"""
    o = torna(ad, prof, m, g, yarim, kesit_malz(m) if yarim else None, r=r, n=n)
    for v in o.data.vertices: x, y, w = v.co; v.co = (w, y, -x + z)
    return duzelt(o)
def dik(r0, r1, x0, x1): return [(r0, x0), (r1, x0), (r1, x1), (r0, x1)]
def cark(N, m, ad=1.2):
    R = N * m / 2; p = []; a1 = 2 * PI / N
    for k in range(N):
        for q, r in ((-.30, R - .58 * ad), (-.12, R + .45 * ad), (.12, R + .45 * ad), (.30, R - .58 * ad)): a = (k + q) * a1; p.append((r * math.cos(a), r * math.sin(a)))
    return p
def dz_(ad, pts, z0, z1, m, g, bev=.05):
    o = ekst(ad, pts, z0, z1, m, g, bev)
    for v in o.data.vertices: x, y, z = v.co; v.co = (x, z, y)
    return duzelt(o)
# ---- DÜZENEK (set 1) ---- çubuk z=ZR, teker mafsalı x=±XM, y=YM
K = 'ks'; ZR, XM, YM, KOLB, TRM = 14., 25.5, 6.5, 6.5, 3.2; XP = -12.5; NP, MP = 12, .55; RP = NP * MP / 2; YP_ = -1.35 - RP - .1
TEK = []
for sg in (-1, 1):
    a = [silx('tk', sg * 1.4, sg * 10.2, 12.6, 0, LASTIK, K, n=80), silx('tkj', sg * 1.2, sg * 10.4, 7.6, 0, CELIK, K, n=64), silx('tkg', sg * 10.2, sg * 10.9, 2, 0, KOYU, K, n=32), *[kutu('dis', (sg * 5.8 - 4.3, -.45, 12.3), (sg * 5.8 + 4.3, .45, 12.95), LASTIK, K, .1) for _ in range(28)], silx('mfs', -3, 3, 1.2, 0, CELIK, K, x=0, y=0, eks='Z', n=28), ekst('kol', [(-1.0, -1.0), (1.0, -1.0), (1.0, 1.0), (-1.0, 1.0)], -KOLB, 0, ROT2, K, .25), kure('kr', 1.35, CGB, K, 24)]; a[-1].location = (0, -KOLB, 0)
    for k, o in enumerate([o for o in a if o.name.split('.')[0] == 'dis']): o.data.transform(Matrix.Rotation(k * 2 * PI / 28, 4, 'X'))
    e = ebeveyn('TEK', *a); e.location = (sg * XM, YM, ZR); TEK.append(e)
# dişli çubuk + piston
ND = 15; AD_ = PI * MP; dp = [(-6.0, .9)]; x0 = XP - ND * AD_ / 2; dp = [(x0 - .6, 1.5), (x0 - .6, -.6)]
for k in range(ND): x = x0 + k * AD_; dp += [(x + .10, -.6), (x + .50, -1.42), (x + AD_ - .68, -1.42), (x + AD_ - .28, -.6)]
dp += [(x0 + ND * AD_ + .6, -.6), (x0 + ND * AD_ + .6, 1.5)]
RK = ebeveyn('CUBUK', dz_('rk', dp, -1.3, 1.3, CGB, K, .04), silx('rk2', x0 - 4, x0 - .4, 1.15, 0, CGB, K, n=36), silx('rk3', x0 + ND * AD_ + .4, 21.6, 1.15, 0, CGB, K, n=36), silx('pst', 5.2, 7.0, 3.45, 0, PST, K, n=56), silx('pst2', 5.75, 6.45, 3.56, 0, SIY, K, n=56), *[kure('kr2', 1.1, ROT2, K, 20) for _ in range(2)]); RK.location = (0, 0, ZR); [setattr(o, 'location', (x, 0, 0)) for o, x in zip([o for o in RK.children if o.name.startswith('kr2')], (x0 - 4, 21.6))]
ROTL = [boru('rot', [(0, 0, 0), (1, 0, 0)], .75, ROT2, K) for _ in range(2)]
# silindir (x -4..16)
XS0, XS1 = -4., 16.; tx('sil', dik(3.5, 4.4, XS0, XS1), GVS, K, True, .1, z=ZR); [tx('silk', dik(1.25, 4.9, a, b), GVS, K, True, .12, z=ZR) for a, b in ((XS0 - 1.6, XS0), (XS1, XS1 + 1.6))]; YGL, YGR = tx('ygl', dik(1.2, 3.46, 0, 1), YL, K, True, 0), tx('ygr', dik(1.2, 3.46, 0, 1), YS, K, True, 0)
for o in (YGL, YGR): o.data.materials[1] = o.data.materials[0]; o.location.z = ZR
[silx('gir', 3.6, 6.2, .95, x, GVS, K, x=x, eks='Z', n=24) if False else silx('gir', ZR + 3.9, ZR + 6.4, .95, 0, PIRINC, K, x=x, y=.6, eks='Z', n=6) for x in (XS0 + 1.6, XS1 - 1.6)]
# küçük dişli, kolon, vana
PNY = ebeveyn('PINYON', dz_('pn', cark(NP, MP), -2.6, 2.6, PIN, K, .05), silx('pnm', -4.0, 20, 1.15, 0, CGB, K, x=0, y=0, eks='Z', n=32), silx('pni', 2.6, 2.75, .45, 0, ISRT, K, x=0, y=-2.0, eks='Z', n=16)); PNY.location = (XP, YP_, ZR); kutu('pnk', (XP - 4.6, YP_ + .9, ZR + 4.2), (XP + 4.6, 5, ZR + 6.0), GVS, K, .4); kutu('pnk2', (XP - 4.6, 1.5, ZR - 5), (XP + 4.6, 4.5, ZR + 5), GVS, K, .5)
ZV0, ZV1 = 31., 47.
def vy(ad, prof, m, yarim, g): o = torna(ad, prof, m, g, yarim, kesit_malz(m) if yarim else None, r=.1, n=72); o.location = (XP, YP_, 0); return o
for g, y in ((K + '2', True), ('kpl', False)): vy('vg', [(4.6, ZV0), (6.0, ZV0), (6.0, ZV1), (4.6, ZV1)] if y else [(0, ZV0), (6.0, ZV0), (6.0, ZV1), (0, ZV1)], VNG, y, g); vy('vg2', [(1.5, ZV0 - 1.4), (6.6, ZV0 - 1.4), (6.6, ZV0), (1.5, ZV0)], VNG, y, g); vy('vg3', [(1.5, ZV1), (6.6, ZV1), (6.6, ZV1 + 1.4), (1.5, ZV1 + 1.4)], VNG, y, g)
tx('silf', dik(0, 4.4, XS0, XS1), GVS, 'kpl', r=.1, z=ZR)
KMN = ebeveyn('KOVAN', torna('kv', [(3.5, 33), (4.5, 33), (4.5, 41), (3.5, 41)], GVS, K + '2', True, None, r=.08, n=72)); KMN.location = (XP, YP_, 0); MIL = ebeveyn('MIL', torna('ml', [(1.5, 35), (3.4, 35), (3.4, 45), (1.5, 45)], CGB, K + '2', True, None, r=.08, n=72)); MIL.location = (XP, YP_, 0); BRC = silx('brc', ZV0 + .5, ZV1, .62, 0, PIN, K + '2', x=XP, y=YP_, eks='Z', n=24)
UST = ebeveyn('UST', silx('us', ZV1, 56, 1.15, 0, CGB, K, x=0, y=0, eks='Z', n=32), kutu('uj', (-1.9, -1.2, 55), (1.9, 1.2, 58.2), CELIK, K, .4)); UST.location = (XP, YP_, 0)
JN = Vector((XP, YP_, 57.5)); EG = Vector((.42, -.34, .84)).normalized(); LU = 27.; DRK = ebeveyn('DIREKSIYON', silx('dm', -LU, -.6, 1.05, 0, CGB, K, x=0, y=0, eks='Z', n=32), boru('dr', [(12.5 * math.cos(a), 12.5 * math.sin(a), 0) for a in np.linspace(0, 2 * PI, 73)[:-1]], 1.35, HRT, K, True), silx('dg', -1.6, 1.0, 3.9, 0, HRT, K, x=0, y=0, eks='Z', n=48), silx('dg2', .9, 1.25, 2.4, 0, CGB, K, x=0, y=0, eks='Z', n=40), *[kutu('dk', (-1.1, 3, -.9), (1.1, 12, .5), HRT, K, .4) for _ in range(3)], kutu('dis', (-1.3, 11.1, .2), (1.3, 13.9, 1.55), PIN, K, .4)); DRK.rotation_mode = 'QUATERNION'; QE = EG.to_track_quat('Z', 'Y'); DRK.location = JN + EG * LU
for k, o in enumerate([o for o in DRK.children if o.name.startswith('dk')]): o.data.transform(Matrix.Rotation(k * 2 * PI / 3, 4, 'Z'))
ELB = kol3(K, GOM, 1.7, 2.5); PRM = boru('prm', [(0, 0, 0), (1, 0, 0)], .85, TEN, K)
# pompa + yağ kabı
PX, PY, PZ_ = 19., 3., 44.; silx('pm', PY - 4, PY + 5, 5.2, PZ_, POM, K, x=PX, eks='Y', n=56); silx('pm2', PY - 5, PY - 4, 3.0, PZ_, CELIK, K, x=PX, eks='Y', n=40); KSN = ebeveyn('KASNAK', silx('ks', -1.4, 1.4, 5.8, 0, CELIK, K, x=0, eks='Y', n=56), silx('ksi', -1.7, 1.7, 2.2, 0, KOYU, K, x=0, eks='Y', n=32), *[silx('ksd', -1.6, 1.6, .85, 3.9 * math.sin(a), KOYU, K, x=3.9 * math.cos(a), eks='Y', n=20) for a in np.arange(5) * 2 * PI / 5]); KSN.location = (PX, PY - 7, PZ_)
kutu('pay', (PX - 2, PY + 5, 0), (PX + 2, PY + 8, PZ_ + 3), POM, K, .5); kutu('vay', (XP - 2, 5, ZR), (XP + 2, 8, ZV1), POM, K, .5); kutu('zay', (-22, 5, 0), (22, 9, 1.6), POM, K, .4); kutu('zay2', (4, 4.6, 1), (8, 8, ZR), POM, K, .4)
KAPC = cam_malz('kapc', (.85, .93, 1), .20); silx('kbc', PZ_ + 7, PZ_ + 19, 4.8, 0, KAPC, K, x=PX, y=PY, eks='Z', n=56); KBY = silx('kby', 0, 1, 4.4, 0, YR, K, x=0, y=0, eks='Z', n=56); KBY.location = (PX, PY, PZ_ + 7.2); silx('kbk', PZ_ + 19, PZ_ + 21, 5.0, 0, SIY, K, x=PX, y=PY, eks='Z', n=56); silx('kbt', PZ_ + 4.6, PZ_ + 7.2, 2.4, 0, SIY, K, x=PX, y=PY, eks='Z', n=32)
HB = egri([(PX - 4.6, PY - 1, PZ_), (PX - 10, PY - 3, PZ_ - 3), (XP + 13, YP_, 40), (XP + 6, YP_, 40)], 40); HD = egri([(XP + 6, YP_, 45), (XP + 13, YP_, 47), (4, 0, 56), (PX - 9, PY - 1, PZ_ + 11), (PX - 4.6, PY - 1, PZ_ + 9)], 46); HL = egri([(XP + 6, YP_, 36), (XP + 11, YP_, 35), (-2.6, -1, 29), (XS0 + 1.6, .6, ZR + 6.2)], 36); HR = egri([(XP + 6, YP_, 33), (XP + 12, YP_ - .4, 31.5), (8, -1.5, 30), (XS1 - 1.8, 0, 26), (XS1 - 1.6, .6, ZR + 6.2)], 42)
[boru('hr', p, .85, m, K) for p, m in ((HB, YP), (HD, YR), (HL, YL), (HR, YS))]; HY = [Yol3([(a, b - .95, c) for a, b, c in p]) for p in (HB, HD, HL, HR)]; HT = [[kure('ht', .42, TNP if j in (0,) else TNR if j == 1 else TNP, K, 10) for _ in range(9)] for j in range(4)]
# ---- BURULMA ÇUBUĞU + VANA (set 2) ----
G2 = 'vn'; ZC, R1, R2, R3, R0 = 25., 9.0, 12.2, 16.5, 5.4; dr_ = math.radians
def yay(r, a0, a1, n=24): return [(r * math.cos(dr_(a)), r * math.sin(dr_(a))) for a in np.linspace(a0, a1, n)]
def dilim(r0, r1, a0, a1): return yay(r0, a0, a1) + yay(r1, a1, a0)
icy = yay(R1, 60, 120) + yay(R2, 120, 160) + yay(R1, 160, 380, 60) + yay(R2, 380, 420); dsy = []
for x, z in icy: a = math.atan2(z, x); dsy.append((R3 * math.cos(a), R3 * math.sin(a)))
KVN = halka2('kvn', icy, dsy, -1, 5, VNG, G2); KVN.location = (0, 0, ZC); RTR = ebeveyn('ROTOR', ekst('rt', yay(R1 - .12, 25, 55, 10) + yay(R0, 55, 125) + yay(R1 - .12, 125, 155, 10) + yay(R0, 155, 385, 60), -1.2, 5, RTM, G2, .12), silx('rtb', -1.6, 5, 1.5, 0, PIN, G2, x=0, eks='Y', n=32), kutu('rti', (-.3, -1.75, 1.8), (.3, -1.2, 5.0), PIN, G2, .05), ekst('yu', dilim(R0, R1 - .1, 55, 125), .2, 4.8, YP, G2, 0), ekst('ya', dilim(R0, R1 - .1, 155, 385), .2, 4.8, YR, G2, 0)); RTR.location = (0, 0, ZC)
VL, VS = ekst('yl', dilim(R1 - .1, R2, 120, 160), .3, 4.8, YL, G2, 0), ekst('ys', dilim(R1 - .1, R2, 20, 60), .3, 4.8, YS, G2, 0); VL.location = VS.location = (0, 0, ZC)
def kanal(a, r0, r1, w, m):
    o = kutu('kn', (r0, -1.25, -w), (r1, 1.5, w), m, G2, .2); o.rotation_euler = (0, -dr_(a), 0); o.location = (0, 0, ZC); return o
kanal(90, R1 - .2, 24, 1.3, YP); kanal(140, R2 - .4, 22, 1.3, YL); kanal(40, R2 - .4, 22, 1.3, YS); kanal(270, R1 - .2, 22.5, 1.5, YR); kutu('vt', (-20, 5, 2), (20, 8, 48), POM, G2, 1.)
pz = lambda r, a: (r * math.cos(dr_(a)), -1.9, ZC + r * math.sin(dr_(a))); VY = {1: (Yol3([pz(24, 90), pz(7.4, 90)] + [pz(7.4, a) for a in range(95, 123, 4)] + [pz(10.6, 128), pz(10.6, 140), pz(22, 140)]), Yol3([pz(22, 40), pz(10.6, 40), pz(10.6, 30)] + [pz(7.4, a) for a in range(22, -91, -8)] + [pz(22, 270)])), -1: (Yol3([pz(24, 90), pz(7.4, 90)] + [pz(7.4, a) for a in range(85, 57, -4)] + [pz(10.6, 52), pz(10.6, 40), pz(22, 40)]), Yol3([pz(22, 140), pz(10.6, 140), pz(10.6, 150)] + [pz(7.4, a) for a in range(158, 271, 8)] + [pz(22, 270)]))}; VT = [[kure('vt', .58, m, G2, 12) for _ in range(12)] for m in (TNP, TNR)]
# üstte burulma çubuğu (dikey)
ZB0, ZB1 = 52., 74.; BRA = ebeveyn('BRALT', silx('ba', ZB0 - 2, ZB0 + 1.5, 6.5, 0, PIN, G2, x=0, y=0, eks='Z', n=64), kutu('bai', (-.45, -6.75, ZB0 - 1.9), (.45, -6.3, ZB0 + 1.4), ISRT, G2, .05)); BRU = ebeveyn('BRUST', silx('bu', ZB1 - 1.5, ZB1 + 2, 6.5, 0, VNG, G2, x=0, y=0, eks='Z', n=64), kutu('bui', (-.45, -6.75, ZB1 - 1.4), (.45, -6.3, ZB1 + 1.9), ISRT, G2, .05), silx('bu2', ZB1 + 2, 92, 1.6, 0, CGB, G2, x=0, y=0, eks='Z', n=32)); NB, NA = 30, 8; BRV = []; BRF = []
for k in range(NB - 1): BRF += [(k * NA + j, k * NA + (j + 1) % NA, (k + 1) * NA + (j + 1) % NA, (k + 1) * NA + j) for j in range(NA)]
BRN = ekle(nesne('brn', [(0, 0, 0)] * (NB * NA), BRF, [BRM], None, False), G2); BRS = boru('brs', [(0, 0, 0)] * NB, .22, PIN, G2)
# ---- YAĞ KABI (set 3) ----
G3 = 'yk'; silx('y3c', 14, 44, 13, 0, KAPC, G3, x=0, y=0, eks='Z', n=72); Y3 = silx('y3', 0, 1, 12.3, 0, YS, G3, x=0, y=0, eks='Z', n=72); Y3.location = (0, 0, 14.4); silx('y3t', 11, 14.4, 13.4, 0, SIY, G3, x=0, y=0, eks='Z', n=72); silx('y3u', 43.6, 46, 13.4, 0, SIY, G3, x=0, y=0, eks='Z', n=72); silx('y3b', 46, 50, 6.0, 0, SIY, G3, x=0, y=0, eks='Z', n=48); kutu('y3z', (-70, -24, 0), (70, 30, 3), POM, G3, .6); kutu('y3a', (-6, -6, 3), (6, 6, 12), POM, G3, .6); [boru('y3h', egri([(sg * 11, 2, 15), (sg * 17, 2, 13), (sg * 24, 6, 8), (sg * 40, 14, 6)], 24), 1.9, KAY, G3) for sg in (-1, 1)]; kutu('y3m', (-64, 20, 3), (64, 34, 46), MOTR, G3, 1.); [kutu('y3n', (x, 18, 10), (x + 3, 20.5, 40), KPKM, G3, .4) for x in range(-60, 60, 9)]
for z, y_ in ((21, 'MIN'), (37, 'MAX')): kutu('y3i', (-5.4, -13.5, z - .22), (5.4, -12.3, z + .22), SIY, G3, 0); o = yazi(y_, 3.0, (0, -13.6, z + 2.3), G3, SIY, ex=.05)
SIS = ebeveyn('SISE', torna('ss', [(0, 0), (1.5, 0), (1.5, 4), (5.5, 9), (5.5, 30), (0, 30)], PLKM, G3, r=.5, n=48), torna('ss2', [(5.55, 13), (5.75, 13), (5.75, 25), (5.55, 25)], ISRT, G3, r=.05, n=48)); AKZ = boru('akz', [(0, 0, 0)] * 12, .8, YS, G3); KPA = silx('kpa', 0, 3, 6.4, 0, SIY, G3, x=0, y=0, eks='Z', n=48)
# ---- ARABA: ön tekerler döner ----
ONT = []
for sg in (-1, 1):
    e = ebeveyn('ONT'); e.location = (-27, sg * 14, 8.2); ONT.append(e)
    for o in list(ARB.children):
        if o.name.split('.')[0] in ('tek', 'jnt'):
            y = sum(v.co.y for v in o.data.vertices) / len(o.data.vertices)
            if y * sg > 5: o.data.transform(Matrix.Translation((27, -sg * 14, -8.2))); o.parent = e
TK0.parent = ONT[0]; TK0.location = (0, 0, 0); TK0.scale = (1, 1, 1)
for o in TK0.children: o.data.transform(Matrix.Translation((0, 14, 0)))
[setattr(o, 'parent', TK0) for o in [kutu('isz', (-.9, -3.4, 5.6), (.9, -2.9, 7.8), ISR2, 'arc', .1)]]
DRG = ebeveyn('DRG', *[kutu('dr2', (-.4, -.7, .6), (.4, .7, 5.0), KOYU, 'arc', .15) for _ in range(3)], silx('dr3', -.9, .9, 1.7, 0, KOYU, 'arc', n=32), kutu('dr4', (-.95, -.9, 4.4), (.95, .9, 6.4), PIN, 'arc', .2)); DRG.location = (1.4, 0, 30.6); DRG.rotation_mode = 'QUATERNION'; QD = Vector((1, 0, -.32)).to_track_quat('X', 'Z')
for k, o in enumerate([o for o in DRG.children if o.name.startswith('dr2')]): o.data.transform(Matrix.Rotation(k * 2 * PI / 3, 4, 'X'))
TER = [elips(mat('terd', (.35, .7, 1), 0, .1, .8, .5)[0], 'ter', (.35, .35, .6), (0, 0, 0), 14) for _ in range(5)]
isik3(K, (-30, -70, 90), (0, 0, 36), 34, 30000); isik3(K, (40, -70, 40), (0, 0, 30), 28, 13000, (.8, .9, 1)); isik3(G2, (-26, -60, 80), (0, 0, 38), 30, 21000); isik3(G3, (-26, -60, 66), (0, 0, 28), 30, 20000); isik3(G3, (30, 20, 60), (0, 0, 28), 20, 9000)
ortam(); yuzey_uygula(haric=('zemin', 'duvar', 'ten', 'sac', 'beyaz', 'cizgi', 'gok', 'cimen', 'asf', 'yaprak', 'govt', 'isrt', 'isr2', 'siy', 'yp', 'yr', 'yl', 'ys', 'tnp', 'tnr', 'terd', 'kay', 'hrt', 'lastik'))
IL, IS_, IP, IRR = bs(YL), bs(YS), bs(YP), bs(YR)
def renk(I_, c, g=.62): I_['Base Color'].default_value = (*c, 1); I_['Emission Color'].default_value = (*c, 1); I_['Emission Strength'].default_value = g
def kar(a, b, q): return tuple(lerp(x, y, q) for x, y in zip(a, b))
W1 = (1, 0, 42)
KAM[:] = [(0, 0, q0 - .03, (-58, -98, 50), (-7, -2, 24), (-48, -84, 42), (-9, -4, 22), 48, 46, 12), (0, q0 - .03, 1, (24, -62, 42), (3, -2, 30), (16, -50, 38), (3, -2, 30), 44, 42, 11), (1, 0, q1 - .02, (-46, -92, 44), (-3, -2, 25), (-36, -78, 40), (-2, -2, 26), 48, 46, 12), (1, q1 - .02, 1, (18, -158, 62), W1, (8, -146, 54), W1, 48, 48, 12),
 (2, 0, .42, (34, -152, 66), W1, (26, -148, 60), W1, 48, 48, 12), (2, .42, 1, (20, -148, 58), W1, (10, -144, 54), W1, 48, 48, 12), (3, 0, 1, (12, -146, 48), (1, 0, 34), (4, -142, 42), (1, 0, 34), 48, 48, 12), (4, 0, q4 - .03, (30, -104, 66), (8, 0, 46), (20, -98, 58), (7, 0, 44), 46, 46, 12), (4, q4 - .03, 1, (16, -84, 38), (4, 0, 24), (8, -74, 30), (5, 0, 19), 46, 44, 12),
 (5, 0, q5b - .08, (14, -74, 76), (0, 0, 62), (6, -64, 70), (0, 0, 60), 46, 46, 11), (5, q5b - .08, 1, (6, -64, 70), (0, 0, 60), (4, -104, 46), (0, 0, 38), 46, 46, 12), (6, 0, q6b - .03, (16, -66, 32), (4, 0, 18), (8, -60, 26), (5, 0, 16), 46, 46, 11), (6, q6b - .03, 1, (12, -124, 46), (0, 0, 24), (4, -118, 38), (0, 0, 22), 46, 46, 12), (7, 0, 1, (10, -96, 46), (0, 0, 34), (-4, -92, 38), (0, 0, 33), 46, 46, 12),
 (8, 0, q8 - .03, (24, -140, 62), W1, (16, -132, 54), (1, 0, 38), 48, 48, 12), (8, q8 - .03, 1, (-22, -62, 34), (-9, 0, 22), (-16, -54, 28), (-9, 0, 19), 46, 46, 11), (9, 0, 1, (-24, -152, 62), W1, (-6, -146, 54), W1, 48, 48, 12), (10, 0, 1, (18, -96, 50), (0, 0, 33), (10, -82, 42), (0, 0, 34), 46, 46, 12),
 (11, 0, q11 - .05, (-58, -104, 46), (0, 0, 25), (-46, -90, 42), (0, 0, 26), 48, 46, 12), (11, q11 - .05, 1, (26, -70, 42), (2, -2, 29), (20, -58, 39), (3, -2, 29), 46, 44, 11), (12, 0, 1, (-26, -148, 60), W1, (24, -148, 54), W1, 48, 48, 12)]
def kur(f):
    d = S[f]; i, u, s = d['i'], d['u'], d['s']; se = d['set']; t = f / FPS
    for g, v in {'ortam': se != 0, 'arc': se == 0, 'ter': se == 0 and d['zor'] > .5, K: se == 1, K + '2': se == 1 and not d['kap'], 'kpl': se == 1 and bool(d['kap']), G2: se == 2, G3: se == 3}.items(): grup(g, bool(v))
    AN = {}; b, y_ = d['bur'], d['yag']; c0 = SRI; L_ = kar(c0, KIZ if b > 0 else MVI, min(1, abs(b) * 1.3)); R_ = kar(c0, MVI if b > 0 else KIZ, min(1, abs(b) * 1.3)); g_ = .62
    renk(IL, kar((.05, .055, .065), L_, y_), g_ * y_); renk(IS_, kar((.05, .055, .065), R_, y_) if se != 3 else SRI, g_ * y_ if se != 3 else .35); renk(IP, kar((.05, .055, .065), KIZ if abs(b) > .05 else kar(SRI, KIZ, .35), y_), g_ * y_); renk(IRR, kar((.05, .055, .065), MVI, y_), g_ * y_)
    if se == 1:
        tr = d['tr'] * TRM; RK.location = (tr, 0, ZR); dl = math.asin(tr / KOLB); al = -tr / RP
        for e in TEK: e.rotation_euler = (0, 0, dl)
        for sg, o, ux in zip((-1, 1), ROTL, (x0 - 4, 21.6)): a = Vector((ux + tr, 0, ZR)); q = Vector((sg * XM + KOLB * math.sin(dl), YM - KOLB * math.cos(dl), ZR)); o.data.splines[0].points[0].co = (*a, 1); o.data.splines[0].points[1].co = (*q, 1)
        px = 6.1 + tr; YGL.location.x = XS0; YGL.scale = (max(.05, px - .9 - XS0), 1, 1); YGR.location.x = px + .9; YGR.scale = (max(.05, XS1 - px - .9), 1, 1); PNY.rotation_euler = (0, 0, al + PI / 2 + PI / NP); aw = al - b * .16; UST.rotation_euler = (0, 0, aw); MIL.rotation_euler = (0, 0, aw - al); KMN.rotation_euler = (0, 0, 0); from mathutils import Quaternion; DRK.rotation_quaternion = QE @ Quaternion((0, 0, 1), aw)
        KSN.rotation_euler = (0, PMA[f] * 2 * PI * .24, 0); KBY.scale = (1, 1, .6 + 8.2 * y_)
        for j, (Y_, w) in enumerate(zip(HY, (1, 1, 1 if b > 0 else -1, -1 if b > 0 else 1))):
            for k, o in enumerate(HT[j]): v = k / 9 + w * ((AKI[f] if j > 1 else AKI[f] * .6 + PMA[f] * .10)); o.location = Y_(v); o.hide_render = y_ < .6 or (j > 1 and abs(b) < .05)
        bpy.context.view_layer.update(); zr = DRK.matrix_world; rim = zr @ Vector((12.5 * math.sin(-aw * 0 + .55), -12.5 * math.cos(.55), 1.2)); rim = zr @ (Quaternion((0, 0, 1), 0) @ Vector((8.0, -9.6, 1.1))); el = rim + Vector((3.0, -3.6, -.6)); kol_ayar(ELB, rim + Vector((26, -14, -26)), el, (3, -2, -5))
        for p, q in zip(PRM.data.splines[0].points, (el + Vector((-.6, .8, .2)), rim)): p.co = (*q, 1)
        AN = dict(pin=(XP, YP_ - RP, ZR), cub=(x0 - 2 + tr, -1.2, ZR), pis=(px, -3.4, ZR), pom=(PX, PY - 8, PZ_), vana=(XP, YP_ - 5, 39), sol=((XS0 + px) / 2, -2, ZR), sag=((XS1 + px) / 2, -2, ZR), kab=(PX, PY - 5, PZ_ + 13), tek=(XM + 5, -5, ZR), ort=(0, 0, 40), dir=tuple(rim), disl=(XP, -1.4, ZR))
    if se == 2:
        fi = b * .175; RTR.rotation_euler = (0, -fi, 0); BRU.rotation_euler = (0, 0, b * .62); BRA.rotation_euler = (0, 0, 0); V = np.zeros((NB, NA, 3)); z = np.linspace(ZB0 + 1, ZB1 - 1, NB); tw = b * .62 * np.linspace(0, 1, NB)
        for j in range(NA): a = 2 * PI * j / NA + tw; r = 1.9 if j % 2 == 0 else 1.55; V[:, j] = np.stack([r * np.cos(a), r * np.sin(a), z], 1)
        BRN.data.vertices.foreach_set('co', V.ravel()); BRN.data.update()
        for k, p in enumerate(BRS.data.splines[0].points): a = -PI / 2 + tw[k]; p.co = (2.0 * math.cos(a), 2.0 * math.sin(a), z[k], 1)
        yo = VY[1 if b >= 0 else -1]
        for j in (0, 1):
            for k, o in enumerate(VT[j]): o.location = yo[j](k / 12 + AKI[f] * 1.1); o.hide_render = abs(b) < .12
        AN = dict(bur=(0, -2, 63), ust=(6 * math.sin(.3), -6, ZB1), alt=(0, -6.6, ZB0), kpi=pz(R1, 122), pgi=pz(21, 90), sol=pz(21, 140), sag=pz(21, 40), don=pz(21, 270), ort=(0, -2, ZC))
    if se == 3:
        h = d['sev'] * 28.5; Y3.scale = (1, 1, h); k = d['dok']; SIS.location = lerp(44, 6.5, k), 0, lerp(74, 58.5, k); SIS.rotation_euler = (0, lerp(.1, 1.12, k), 0); ak = float(u > q10b + .0) * (1 - sm(.93, .97, u)); AKZ.hide_render = ak < .5; bpy.context.view_layer.update(); ag = SIS.matrix_world @ Vector((0, 0, 0)); KPA.location = (lerp(0, -40, sm(q10b - .16, q10b - .07, u)), 0, 50 + 12 * sm(q10b - .18, q10b - .10, u))
        SIS.location = Vector(SIS.location) + (Vector((1.2, 0, 57)) - ag) * k
        for p, q in zip(AKZ.data.splines[0].points, np.linspace(0, 1, 12)): p.co = (1.2 - 1.2 * q ** .5, 0, lerp(57.4, 14.4 + h, q), 1)
        for o in G[G3]:
            if o.name.startswith('SISE'): pass
        for o in SIS.children: o.hide_render = k < .02
        AN = dict(sev=(4, -12.5, 14.4 + h), min=(-6, -13, 21), ort=(0, -13, 30), kap=(0, -6, 50))
    if se == 0:
        m = d['mt']; yx = YOLX[f] % 22.; hi = d['yol']; MT0.location = (0, 0, .05 * math.sin(t * 60) * m); KS0.rotation_euler = (MTA[f], 0, 0); VL0.rotation_euler = (MTA[f], 0, 0); DS0.location = (-17.9, 0, 16.6); PL0.location = (-16.7, 0, 16.6); YRD.location = (4 + YOLX[f] % 34., 0, 0); dl = .58 * d['tr']
        for e in ONT: e.rotation_euler = (0, 0, dl)
        TK0.rotation_euler = (0, -YOLX[f] / 8.2, 0)
        for o in PD0: o.rotation_euler = (0, 0, 0)
        fx, fz = -4.4, 14.3; AY0.location = (fx, -4.8, fz); AY0.rotation_euler = (0, .75, 0); kol_ayar(BC, (14.6, -4.4, 20.6), (fx + 1.6, -4.8, fz + .9), (-1.2, -.3, 5.2)); VTS.rotation_euler = (0, 0, 0); from mathutils import Quaternion; aw = 1.25 * d['tr']; DRG.rotation_quaternion = QD @ Quaternion((1, 0, 0), aw); zo = d['zor']
        rim = lambda a: Vector((1.4 + .32 * 5.0 * math.cos(a), 5.4 * math.sin(a), 30.6 + 5.0 * math.cos(a)))
        if zo > .5: e1, e2 = rim(aw - 1.5) + Vector((.9, 0, 0)), rim(aw + 1.5) + Vector((.9, 0, 0))
        else: e1, e2 = rim(-aw * .9 - .8) + Vector((1.9, 0, .2)), Vector((9.5, 7.0, 21.5))
        tit = .10 * math.sin(t * 50) * zo; kol_ayar(KL[0], (14.4, -4.8, 30), e1 + Vector((tit, 0, tit)), (0, -2.6, -3.0)); kol_ayar(KL[1], (14.4, 4.8, 30), e2, (0, 1.4, -2.4)); KF.rotation_euler = (.10 + .22 * zo, .10 * math.sin(s * 6) * zo, -.15 - .5 * (1 - zo) * float(i == 0) + .06 * math.sin(s * 2)); bpy.context.view_layer.update(); hd = KF.matrix_world
        for k, o in enumerate(TER): v = (t * .9 + k * .2) % 1.; o.location = hd @ Vector((-2.2 + 1.1 * k, -2.0 - .9 * v, 1.9 + 1.3 * v - 3.2 * v * v)); o.scale = [q * (1 - .4 * v) for q in (.35, .35, .6)]
        AN = dict(tek=(-27, -18, 9), dir=tuple(rim(-aw * .9 - .8)), ort=(0, 0, 26), mot=(-27, -6, 20))
    O.kamera(d, .97, d['sars']); bpy.context.view_layer.update(); ANK.clear(); ANK.update({k: tuple(AN.get(k, (0, 0, 24))) for k in ('pin', 'cub', 'pis', 'pom', 'vana', 'sol', 'sag', 'kab', 'tek', 'ort', 'dir', 'disl', 'bur', 'ust', 'alt', 'kpi', 'pgi', 'don', 'sev', 'min', 'kap', 'mot')}); return d
def stilli(d):
    i, s, dd = d['i'], d['s'], D[d['i']]
    return (i == 1 and .9 < s < (q1 - .02) * dd - .7) or (i == 3 and s > 1.5) or (i == 4 and .9 < s < (q4 - .03) * dd - .6) or (i == 7 and s > .55 * dd + .7) or (i == 9 and s > 1.5) or (i == 12 and s < 1.9)
if __name__ == '__main__': calistir(kur, stilli, ('set', 'tr', 'bur', 'yag', 'pmp', 'sev', 'zor', 'mt'))
