"""Makinenin İçinde 2 · Emniyet kemeri makarası. Birim cm. Kaynak: 2000/3/EC Ek (UN R16): 0,45 g'de kilit, 27° eğimde kilit, 12°'ye kadar kilit yok, en çok 50 mm uzama, şerit en az 1470 daN."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ortak3b import *
import ortak3b as O
RW_, RO, RI, ND = 2.6, 3.4, 2.85, 20; EGIM = math.radians(20); BM = 1.0; PX, PZ = 4.4, -4.55; H0 = 15.
def ham(t):
    i, u, s = seg(t); d = dict(i=i, u=u, s=s, L=0., b=0., e=0., kap=0., g=0., fl=0., ic=0, sars=0., yuk=0, kapak=0)
    if i == 0:
        a = 7 * sm(.02, .36, u); d.update(L=2 + a + (1.1 * eo(.47, .52, u)), kapak=1, b=eo(.46, .50, u) * BM, sars=.25 * max(0, 1 - (s - .52 * D[0]) / .35) if u > .52 else 0)
    elif i == 1: d.update(L=5, kapak=1, kap=0)
    elif i == 2: d.update(L=4, kapak=1, kap=sm(.10, .55, u), e=eo(.55, 1, u))
    elif i == 3: d.update(L=4, e=1)
    elif i == 4: d.update(L=1 + 9 * u)
    elif i == 5:
        k = sm(.27, .58, u); d.update(L=2 + 5 * min(u, .58), b=k * BM, sars=.18 * math.exp(-((u - .30) / .08) ** 2) + .15 * math.exp(-((u - .585) / .03) ** 2))
    elif i == 6: k = eo(.05, .25, u); d.update(L=4 + .5 * min(u, .26), b=k * BM)
    elif i == 7: d.update(ic=1, L=1 + 1.6 * min(u, .40) / .40 + 6 * sm(.40, .74, u), fl=eo(.50, .66, u), sars=.2 * math.exp(-((u - .745) / .02) ** 2))
    elif i == 8: d.update(L=3 + 5 * eo(.12, .55, u), b=eo(.42, .54, u) * BM)
    elif i == 9: d.update(yuk=1)
    elif i == 10: g = 26 * sm(.10, .60, u); d.update(L=4, g=g, b=BM * eo(.42, .58, u))
    elif i == 11: d.update(L=6, b=BM, kapak=1)
    else: d.update(L=4, e=1 - eo(.02, .6, u), kapak=0)
    return d
S = [ham(f / FPS) for f in range(NF)]
KUM = mat('kumas', (.95, .33, .02), 0, .6, bump=.5, bs=9, aniso=(1, 6, 6))[0]; DIKIS = mat('dikis', (.99, .78, .35), 0, .6)[0]; PLS = mat('plastik', (.03, .034, .042), 0, .45, .2, bump=.08, bs=20)[0]; TUR = mat('turuncu', (.72, .025, .03), 0, .35, .6)[0]
YES = mat('yesil', (.03, .42, .16), 0, .35, .6)[0]
kutu('ayak', (-6.2, -3.4, 0), (6.8, 7.4, H0 - 7.7), KOYU, 'mak', .5)
def daire(r, a0=0, a1=2 * PI, n=40): return [(r * math.cos(lerp(a0, a1, k / n)), r * math.sin(lerp(a0, a1, k / n))) for k in range(n + (1 if a1 - a0 < 6.2 else 0))]
# sabit gövde
PL = kutu('plaka', (-5.4, .15, -7.4), (6., .5, 5.4), CELIK, 'mak', .12); PL2 = kutu('plaka2', (-5.4, 6.1, -7.4), (6., 6.45, 5.4), CELIK, 'mak', .12); ALT = kutu('taban', (-5.4, .15, -7.7), (6., 6.45, -7.3), CELIK, 'mak', .1)
CIV = [silx(f'civ{k}', -.25, .15, .42, z, PIRINC, 'mak', x=x, eks='Y', n=6) for k, (x, z) in enumerate(((-4.6, 4.6), (5.2, 4.6), (-4.6, -6.6), (5.2, -6.6)))]
# makara + kemer sarımı
MIL = silx('mil', -1.3, 6.9, .55, 0, KROM, 'mak', x=0, eks='Y'); pr = [(0, .8)] + [q for k in range(7) for q in ((1.2 + .2 * k, .8 + .02 * k), (1.38 + .2 * k, .8 + .02 * k))] + [(RW_, .95), (RW_, 5.6), (0, 5.6)]
SAR = torna('sarim', pr, KUM, 'mak', r=0); SAR.rotation_euler = (-PI / 2, 0, 0)
SARC = [torna(f'sarc{k}', [(1.2 + k * .2, .74), (1.24 + k * .2, .74), (1.24 + k * .2, .82), (1.2 + k * .2, .82)], DIKIS if k == 6 else KOYU, 'mak', r=0) for k in range(7)]
for o in SARC: o.rotation_euler = (-PI / 2, 0, 0)
# dişli çark (saat yönünün tersi dönüşte dik yüz önde)
ds = []
for k in range(ND):
    a0, a1 = 2 * PI * k / ND, 2 * PI * (k + 1) / ND
    ds += [(RI * math.cos(a0), RI * math.sin(a0)), (lerp(RI, RO, .55) * math.cos((a0 + a1) / 2), lerp(RI, RO, .55) * math.sin((a0 + a1) / 2)), (RO * math.cos(a1 - .035), RO * math.sin(a1 - .035))]
CARK = ekst('cark', ds, -.75, -.1, BOYA, 'mak', .05); CD = [silx(f'cd{k}', -.80, -.70, .48, 1.75 * math.sin(k * PI / 3), CONTA, 'mak', x=1.75 * math.cos(k * PI / 3), eks='Y') for k in range(6)]; GOB = silx('gobek', -1., -.7, 1.0, 0, PIRINC, 'mak', x=0, eks='Y')
ISR = ekst('isaret', [(-.12, 1.2), (.12, 1.2), (.12, 2.6), (-.12, 2.6)], -.80, -.74, DIKIS, 'mak', 0)
# mandal
MAN = ekst('mandal', [(.62, -.42), (.62, .42), (.1, .62), (-3.5, .38), (-4.0, .55), (-4.42, 1.02), (-4.62, 1.02), (-4.66, .1), (-4.2, -.22), (-.2, -.42)], -.78, -.08, TUR, 'mak', .06); MPIM = silx('mpim', -1.1, .3, .30, 0, KROM, 'mak', x=0, eks='Y')
# bilye + yuva
AP = -5.65 - .75 / math.cos(EGIM); BIL = kure('bilye', .75, KROM, 'mak', 48); YUV = torna('yuva', [(0, -7.15), (2.75, -7.15), (2.75, -5.45), (2.35, -5.45), (2.35, AP + 2.35 * math.tan(EGIM)), (0, AP)], YES, 'mak', True, r=.03)
# hızlı çekme sistemi (iç dişli halka + savrulan mandal)
ih = []
for k in range(24):
    a0, a1 = 2 * PI * k / 24, 2 * PI * (k + 1) / 24; ih += [(4.05 * math.cos(a0 + .035), 4.05 * math.sin(a0 + .035)), (4.55 * math.cos(a1), 4.55 * math.sin(a1))]
n1 = len(ih); dis = [(5.1 * math.cos(2 * PI * k / n1), 5.1 * math.sin(2 * PI * k / n1)) for k in range(n1)]
V = [(x, y, z) for y in (-1.9, -1.15) for x, z in ih] + [(x, y, z) for y in (-1.9, -1.15) for x, z in dis]; Fh = []
for k in range(n1): k2 = (k + 1) % n1; Fh += [(k, k2, 2 * n1 + k2, 2 * n1 + k), (n1 + k2, n1 + k, 3 * n1 + k, 3 * n1 + k2), (k2, k, n1 + k, n1 + k2), (2 * n1 + k, 2 * n1 + k2, 3 * n1 + k2, 3 * n1 + k)]
HAL = ekle(nesne('halka', V, Fh, [CELIK], None, False), 'ic'); DSK = torna('disk', [(0, 1.05), (3.5, 1.05), (3.5, 1.5), (0, 1.5)], BOYA, 'ic'); DSK.rotation_euler = (PI / 2, 0, 0)
SAV = ekst('savrulan', [(-.35, -.35), (.35, -.35), (2.4, .05), (3.05, .55), (2.75, .75), (1.8, .62), (-.35, .45)], -1.95, -1.5, TUR, 'ic', .06); SPIM = silx('spim', -2.1, -1.4, .26, 0, KROM, 'ic', x=0, eks='Y'); GOB2 = silx('gob2', -1.9, -1.4, .9, 0, PIRINC, 'ic', x=0, eks='Y')
ISR2 = ekst('isaret2', [(-.1, 1.2), (.1, 1.2), (.1, 3.2), (-.1, 3.2)], -1.56, -1.49, DIKIS, 'ic', 0)
# kemer şeridi + dil (toka)
SER = kutu('serit', (RW_ - .13, .75, 0), (RW_ + .02, 5.45, 1), KUM, 'kem', 0); DKS = [kutu(f'dk{k}', (RW_ - .16, .75 + q, 0), (RW_ + .05, .87 + q, 1), DIKIS, 'kem', 0) for k, q in enumerate((.35, 4.2))]
IZ = [kutu(f'iz{k}', (RW_ - .15, 1.2, -.09), (RW_ + .04, 5., .09), BEYAZ if k % 5 == 0 else KOYU, 'kem', 0) for k in range(22)]
DIL = [kutu('dil1', (RW_ - .5, -.1, -1.2), (RW_ + .4, 6.3, 1.0), PLS, 'kem', .25), kutu('dil2', (RW_ - .12, 1.4, 1.0), (RW_ + .06, 4.8, 5.2), KROM, 'kem', .05)]
KPK = [kutu('kapak', (-5.6, -3.2, -7.5), (6.2, -.95, 5.6), PLS, 'kap', .7), kutu('kapak2', (-3.6, -3.32, -1.6), (4.2, -3.1, 1.9), KOYU, 'kap', .1)]; KY = yazi('KEMER', 1.9, (.3, -3.36, .15), 'kap', SARI, ex=.03); KPK.append(KY)
# dayanım sahnesi
kutu('ylk', (-16, -16, 8), (16, 16, 44), DOKUM, 'yuk', 1.2); yazi('1,5 TON', 7.4, (0, -16.05, 28), 'yuk', BEYAZ); kutu('yhalka', (-3.6, -1.2, 44), (3.6, 1.2, 47.5), CELIK, 'yuk', .4); kutu('yser', (-2.35, -.08, 47), (2.35, .08, 160), KUM, 'yuk', 0)
for x in (-1.9, 1.9): kutu(f'yd{x}', (x - .07, -.12, 47), (x + .07, .12, 160), DIKIS, 'yuk', 0)
KUT = ebeveyn('kutu', PL, PL2, ALT, *CIV, MIL, SAR, *SARC, CARK, *CD, GOB, ISR, MAN, MPIM, BIL, YUV, HAL, DSK, SAV, SPIM, GOB2, ISR2, SER, *DKS, *IZ, *DIL, *KPK)
ortam()
KAM[:] = [(0, 0, 1, (34, -50, 26), (3, 0, 19), (28, -44, 24), (3.4, 0, 19), 50, 50, 7), (1, 0, 1, (26, -34, 20), (1.5, 0, 14), (16, -34, 18), (1, 0, 13), 48, 46, 7),
 (2, 0, 1, (18, -40, 20), (.5, 0, 14), (30, -46, 26), (1.5, 0, 15.5), 46, 50, 9), (3, 0, 1, (30, -46, 26), (1.5, 0, 15.5), (22, -52, 24), (1.5, 0, 15.5), 50, 48, 9),
 (4, 0, 1, (7, -30, 15), (.6, 0, 12.2), (3, -26, 13.5), (.6, 0, 11.2), 44, 42, 9), (5, 0, 1, (4, -27, 13), (1.0, 0, 11.6), (1, -24, 12), (.8, 0, 11.2), 42, 42, 9),
 (6, 0, 1, (0, -26, 12), (.8, 0, 11.2), (-6, -30, 14), (.8, 0, 11.4), 42, 42, 9), (7, 0, 1, (5, -27, 16), (.4, -1, 13.2), (1, -23, 15), (.2, -1, 13.0), 42, 42, 9),
 (8, 0, 1, (40, -44, 26), (2.5, 2, 20), (34, -42, 25), (2.5, 2, 20), 48, 48, 9), (9, 0, 1, (30, -104, 14), (0, 0, 38), (-20, -100, 18), (0, 0, 40), 46, 46, 9),
 (10, 0, 1, (0, -34, 14), (.6, 0, 11.6), (3, -32, 14), (.6, 0, 11.4), 44, 44, 9), (11, 0, 1, (34, -46, 24), (3, 0, 17), (26, -44, 24), (3, 0, 18), 50, 50, 7), (12, 0, 1, (30, -52, 28), (2, 0, 19), (22, -44, 24), (2, 0, 19.5), 50, 52, 9)]
for ad in ('ortam',): grup(ad, True)
def kur(f):
    d = S[f]; i, u, e = d['i'], d['u'], d['e']; th = -d['L'] / RW_ * 1.0; b = d['b']
    grup('mak', not d['yuk']); grup('kem', not d['yuk']); grup('ic', d['ic'] == 1); grup('kap', d['kapak'] == 1 and d['kap'] < .99); grup('yuk', d['yuk'] == 1)
    for o in (MAN, MPIM): o.hide_render = d['yuk'] == 1 or d['ic'] == 1
    for o in (BIL, YUV): o.hide_render = d['yuk'] == 1 or d['ic'] == 1
    KUT.location = (0, 0, H0 + 1.5 * e); KUT.rotation_euler = (0, -math.radians(d['g']), 0)
    dz, dy = 7.5 * e, 3 * e
    for o in (SAR, *SARC): o.location = (0, dy, dz); o.rotation_euler = (-PI / 2, th, 0) if False else (-PI / 2, 0, 0)
    MIL.location = (0, dy, dz)
    if i in (4, 5, 6, 10, 8) and b > .3:      # diş, mandalın ucuna denk gelsin
        ad = 2 * PI / ND; th = -(round((-th + .02) / ad) * ad) + .065
    for o in (CARK, *CD, GOB, ISR): o.rotation_euler = (0, th, 0); o.location = (0, -5.5 * e, .8 * e)
    ris = b * math.tan(EGIM); tm = max(0, ris - .05) / (3.2 + b) * 1.12
    MAN.location = (PX, -8 * e, PZ - 1.6 * e); MAN.rotation_euler = (0, tm, 0); MPIM.location = (PX, -8 * e, PZ - 1.6 * e)
    BIL.location = (1.2 - b, -.42 - 9 * e, -5.65 + ris - 1.4 * e); YUV.location = (1.2, -.42 - 9 * e, -3.6 * e)
    thi = th; DSK.rotation_euler = (PI / 2, 0, 0); ISR2.rotation_euler = (0, thi, 0); fa = lerp(-.16, .235, d['fl']); an = -thi + .4
    px, pz = 1.55 * math.cos(an), 1.55 * math.sin(an); SAV.location = (px, 0, pz); SPIM.location = (px, 0, pz); SAV.rotation_euler = (0, -(an - .55) - fa, 0)
    zt = 13 + d['L']; SER.scale.z = zt + dz * 0; SER.location = (0, dy, 0 + dz)
    for o in DKS: o.scale.z = zt; o.location = (0, dy, dz)
    for k, o in enumerate(IZ): z = (k * 1.4 + d['L']) % (22 * 1.4); o.location = (0, dy, z + dz); o.hide_render = d['yuk'] == 1 or z > zt - 1.5 or z < .3
    for o in DIL: o.location = (0, dy, zt + dz)
    k = d['kap']
    for q, o in enumerate(KPK): o.location = (-26 * k, -6 * k, 3 * k) if o is not KY else (.3 - 26 * k, -3.36 - 6 * k, .15 + 3 * k)
    O.kamera(d, .97, d['sars'])
    M = KUT.matrix_world; W = lambda x, y, z: tuple(M @ Vector((x, y, z)))
    ANK.clear(); ANK.update(bilye=W(*BIL.location), mandal=W(PX - 2.4, -8 * e - .8, PZ + .3 - 1.6 * e), uc=W(PX - 4.5, -8 * e - .8, PZ + .9 + 4.5 * math.sin(tm) - 1.6 * e), cark=W(-1.8, -5.5 * e - .8, 1.8 + .8 * e), makara=W(-1.6, dy + .7, 1.4 + dz), kemer=W(RW_, dy + 1, 9 + dz), dil=W(RW_, dy + .4, zt + dz), dilu=W(RW_, 3.1, zt + 4.5),
        yuva=W(-.6, -.5 - 9 * e, -6.8 - 3.6 * e), savuc=W(px + 2.6 * math.cos(an - .55 + fa), -2, pz + 2.6 * math.sin(an - .55 + fa)), halka=W(-3.3, -1.95, 3.3), ser0=W(RW_, .6, 16), ser5=W(RW_, .6, 21), merk=W(0, -1, 0), yserit=(2.3, -.2, 58), yblok=(-10, -16, 40), kap=W(0, -3.3, 3))
    d['tm'] = tm; d['th'] = th; return d
def stilli(d):
    i, s, dd = d['i'], d['s'], D[d['i']]
    return (i == 3 and s > 1.7) or (i == 4 and 1.8 < s < dd - .8) or (i == 5 and 1.75 < s < dd - .85) or (i == 7 and 1.5 < s < dd - .6) or (i == 9 and s > 1.2) or (i == 10 and s > 1.2) or (i == 12 and s < 1.9)
calistir(kur, stilli, ('L', 'b', 'e', 'g', 'fl', 'tm', 'kap'), atla=lambda d: d['i'] in (0, 1, 6, 11))   # bu bölümler kemer_arac sahnesinden
