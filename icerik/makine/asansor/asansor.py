"""Makinenin İçinde 3 · Asansör paraşüt freni ve hız regülatörü (maket ölçek, birim ≈ dm). Kaynak: Cal. Title 8 §1604.20 (regülatör anma hızının en az %115'inde), ASME (Otis 1854)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ortak3b import *
import ortak3b as O
XR, RT, KY_, HS, GX, GZ, GR = 14., .7, 26., 77., 24., 74., 4.55; KAL = 1.55; LP = 9.5; PHI = math.asin(KAL / (XR - LP)); RY = (GX - GR - LP) * math.sin(PHI)
def ham(t):
    i, u, s = seg(t); d = dict(i=i, u=u, s=s, z=34., ac=0., kop=0., w=0., k=0., cn=0., otis=0, oz=0., oy=0., kat=0, sars=0., tamp=0., vur=0)
    if i == 0:
        s0 = D[0] * .46; z = 41 - .8 * min(s, s0); a = max(0, s - s0); d.update(z=max(17, z - 11 * a * a * .55 - .4 * a), kop=a, sars=.35 * math.exp(-a * 5) if a else 0)
    elif i == 1: d.update(z=31 - .5 * s)
    elif i == 2: d.update(z=30)
    elif i == 3: d.update(z=36 - .8 * s)
    elif i == 4: h = sm(.42, .62, u); d.update(z=40, ac=1.1 * s + (0 if u < .42 else 4.2 * (s - .42 * D[4]) * h), w=eo(.60, .75, u) * .62)
    elif i == 5:
        sk = D[5] * .50; d.update(z=36, ac=5.2 * min(s, sk), w=lerp(.62, 1, eo(.44, .50, u)), cn=eo(.52, .62, u), sars=.22 * math.exp(-max(0, s - sk) * 9) if s > sk else 0)
    elif i == 6:
        q = sm(.10, .80, u); d.update(z=33 - RY * q, w=1, cn=1, k=q, kop=9)
    elif i == 7:
        q = eo(.0, .42, u); d.update(z=27 - 7 * q, w=1, cn=1, k=1, kop=9, sars=.16 * (1 - q), vur=1 - q)
    elif i == 8: d.update(z=20, w=1, cn=1, k=1, kop=9)
    elif i == 9:
        sk = D[9] * .60; a = max(0, s - sk); y = eo(0, .12, a); d.update(otis=1, oz=-1.6 * min(1, a * a / .035), oy=y, kop=a, sars=.3 * math.exp(-max(0, a - .19) * 7) if a > .19 else 0)
    elif i == 10: q = eo(.08, .42, u); z = 24 - 14.6 * q + .7 * math.exp(-max(0, s - .4 * D[10]) * 3) * math.sin(max(0, s - .4 * D[10]) * 13) * (u > .4); d.update(z=z, kop=9)
    elif i == 11: d.update(z=31, k=1, w=1, cn=1, kat=1)
    else: d.update(z=34 - .8 * s)
    return d
S = [ham(f / FPS) for f in range(NF)]
TUR = mat('turuncu', (.95, .22, .02), 0, .35, .6)[0]; AHS = mat('ahsap', (.30, .15, .055), 0, .6, bump=.5, bs=3, var=.35, aniso=(6, 6, .6))[0]; IPL = mat('ip', (.55, .40, .20), 0, .8, bump=.7, bs=12)[0]
TEN = mat('ten', (.95, .74, .52), 0, .45, .2)[0]; CKT = mat('ceket', (.05, .10, .22), 0, .6)[0]; KIR = mat('kirmizi', (.8, .03, .02), 0, .35, .6)[0]; ISK = mat('isik', (1, .86, .62), 0, .3, 0, 3.2)[0]; ICD = mat('icduvar', (.62, .55, .44), 0, .5, .3, bump=.05, bs=6)[0]
# ---- kuyu: ray, tabliye, kasnak ----
for sx in (-1, 1):
    x = sx * XR; kutu(f'ray{sx}', (x - RT, -1.6, 0), (x + RT, 2.6, 71), CELIK, 'kuyu', .08); kutu(f'rayt{sx}', (x - 2.4, 2.6, 0), (x + 2.4, 3.3, 71), KOYU, 'kuyu', .1)
    for z in range(8, 70, 15): kutu(f'kon{sx}{z}', (x - 3.4, 3.3, z), (x + 3.4, 15, z + 1.6), KOYU, 'kuyu', .15); [silx(f'kc{sx}{z}{q}', 2.3, 2.7, .42, z + .8, PIRINC, 'kuyu', x=x + q, eks='Y', n=6) for q in (-1.7, 1.7)]
kutu('tab1', (-20, -4, 70.5), (17.2, -1.8, 72.6), SARI, 'kuyu', .2); kutu('tab2', (-20, 3.4, 70.5), (31, 5.6, 72.6), SARI, 'kuyu', .2); kutu('cukur', (-19, -14, 0), (31, 17, .8), KOYU, 'kuyu', .2)
KAS = torna('kasnak', [(0, -3.4), (5.2, -3.4), (6.6, -3.2)] + [q for k in range(5) for q in ((6.6, -2.75 + 1.2 * k), (6.1, -2.4 + 1.2 * k), (6.6, -2.05 + 1.2 * k))] + [(6.6, 3.2), (5.2, 3.4), (0, 3.4)], BOYA, 'kuyu', r=.03); KAS.rotation_euler = (0, PI / 2, 0); KAS.location = (0, 6, HS)
kutu('motor', (4.5, 1.5, HS - 4.5), (12.5, 10.5, HS + 4.5), KOYU, 'kuyu', 1.2); silx('mil', -5.5, 5, 1.3, HS, KROM, 'kuyu', y=6); kutu('yatak', (-6.6, 3.5, 72.6), (-4.6, 8.5, HS + 2), KOYU, 'kuyu', .5)
HX = [-2.4 + 1.2 * k for k in range(5)]
HAL = [silx(f'hal{k}', 0, 1, .24, 0, CELIK, 'halat', x=x, y=-.35, eks='Z', n=16) for k, x in enumerate(HX)]; HAR = [silx(f'har{k}', 0, 1, .24, 0, CELIK, 'halat', x=x, y=12.3, eks='Z', n=16) for k, x in enumerate(HX)]
KAR = [kutu('karsi', (-8, 10.4, 0), (8, 14.2, 20), DOKUM, 'kuyu', .4)]; KAR += [kutu(f'kd{k}', (-8.1, 10.3, 3.2 * k + .1), (8.1, 10.5, 3.2 * k + .35), KOYU, 'kuyu', 0) for k in range(1, 6)]
# ---- kabin ----
def eg(a, b, mt, bev=.15): return kutu('kb', a, b, mt, 'kabin', bev)
KB = [eg((-11.6, -8.5, 0), (11.6, 9, .8), KOYU), eg((-11.6, 8.5, .8), (11.6, 9, 23.4), ICD), eg((-11.6, -8.5, .8), (-11.1, 9, 23.4), ICD), eg((11.1, -8.5, .8), (11.6, 9, 23.4), ICD), eg((-11.6, -8.5, 23.4), (11.6, 9, 24.2), KOYU), eg((-6, -4, 23.2), (6, 5, 23.42), ISK, 0),
      eg((-13., -1.5, -1.8), (13., 1.5, 0), BOYA, .2), eg((-13., -1.5, 25.), (13., 1.5, 27.), BOYA, .2), eg((-13., -1.5, -1.8), (-11.7, 1.5, 27), BOYA, .2), eg((11.7, -1.5, -1.8), (13., 1.5, 27), BOYA, .2), eg((-3.4, -1.7, 27), (3.4, 1.7, 28), SARI, .15), eg((-11., 8.2, 10), (11., 8.5, 10.8), KROM, .1)]
KB += [silx(f'hb{k}', 27.6, 29.6, .5, 0, PIRINC, 'kabin', x=x, y=-.35, eks='Z', n=6) for k, x in enumerate(HX)]
KB += [eg((8.8, 8.1, 11.6), (10.4, 8.52, 17), KROM, .1)] + [silx(f'dg{k}', 7.9, 8.15, .32, 12.6 + 1.1 * k, SARI if k else KIR, 'kabin', x=9.6, eks='Y', n=20) for k in range(4)]
def adam(g, sapka):
    b = kure('kafa', 1, TEN, g, 40); b.scale = (2.5, 2.3, 3.1); b.location = (0, 0, 9.2); o = [b]; v = kure('govde', 1, CKT, g, 40); v.scale = (2.5, 2., 3.3); v.location = (0, .1, 4.4); o.append(v)
    for x in (-1, 1): o += [silx('bacak', 0, 2.4, .62, 0, KOYU, g, x=x, eks='Z', n=16)]; e = kure('goz', .34, KOYU, g, 16); e.scale = (1, .6, 1.4); e.location = (x * .85, -2.12, 9.7); o.append(e); k = kure('kol', 1, CKT, g, 20); k.scale = (.65, .65, 2.1); k.location = (x * 2.7, 0, 4.9); k.rotation_euler = (0, -x * .25, 0); o.append(k)
    if sapka: o += [silx('siper', 11.3, 11.65, 3.3, 0, KOYU, g, x=0, eks='Z', n=40), silx('silindir', 11.6, 15.2, 2.1, 0, KOYU, g, x=0, eks='Z', n=40), silx('serit', 11.7, 12.5, 2.16, 0, KIR, g, x=0, eks='Z', n=40)]
    return ebeveyn('adam', *o)
AD = adam('kabin', False); AD.location = (-3, 1.5, .8); KB.append(AD)
# kopan halat uçları (kabin üstünde)
UC = [boru(f'uc{k}', [(x, -.35, 29.4), (x + .1 * (k - 2), -.4, 31), (x + .5 * (k - 2), -.8, 32.6), (x + 1.1 * (k - 2), -1.2 - .3 * k, 33.2 + .3 * (k % 2))], .24, CELIK, 'uc') for k, x in enumerate(HX)]; KB += UC
# paraşüt freni: yuva + kamalar
KAMA = []; ZB, ZT = -8.6, -3.6
for sx in (-1, 1):
    for yn in (-1, 1):
        f_ = lambda q: sx * XR + yn * q; g0 = RT + .28; w0, w1 = 2.0, 1.1; eg_ = (w0 - w1) / (ZT - ZB)
        KAMA.append(ekst('kama', [(f_(g0), ZB), (f_(g0 + w0), ZB), (f_(g0 + w1), ZT), (f_(g0), ZT)], -1.7, 1.7, TUR, 'kabin', .08))
        ic = lambda z: g0 + w0 + .05 - (z - ZB) * eg_; KB.append(ekst('yuva', [(f_(ic(-8.2)), -8.2), (f_(4.3), -8.2), (f_(4.3), -1.8), (f_(ic(-1.8)), -1.8)], -2.1, 2.1, BOYA, 'kabin', .1))
        for z in (-7, -3): KB.append(silx('yc', -2.35, -2.05, .38, z, PIRINC, 'kabin', x=f_(3.6), eks='Y', n=6))
    KB.append(kutu('yust', (sx * XR - 4.3, 1.7, -8.2) if 1 else 0, (sx * XR + 4.3, 2.3, -1.8), KOYU, 'kabin', .1))
KB += KAMA
LV = [kutu('kol1', (0, -3.2, -.4), (GX - GR - LP + .6, -2.5, .4), SARI, 'kabin', .1), silx('kp', -3.5, 0, .55, 0, KROM, 'kabin', x=0, eks='Y')]; KOL = ebeveyn('kol', *LV); KOL.location = (LP, 0, ZB - 1.3); BR = kutu('brk', (LP - 1, -2.4, ZB - 2), (LP + 1, 1.5, -1.8), KOYU, 'kabin', .15); KB += [KOL, BR]
LV2 = [kutu('kol2', (-(XR - LP) - 2.4, -3.2, -.4), (0, -2.5, .4), SARI, 'kabin', .1), silx('kp2', -3.5, 0, .55, 0, KROM, 'kabin', x=0, eks='Y')]; KOL2 = ebeveyn('kol2', *LV2); KOL2.location = (-LP, 0, ZB - 1.3); KB += [KOL2, kutu('brk2', (-LP - 1, -2.4, ZB - 2), (-LP + 1, 1.5, -1.8), KOYU, 'kabin', .15), silx('senk', -LP, LP, .4, ZB - 1.3, KROM, 'kabin', y=-1.2)]
PIM = [kutu(f'pim{sx}', (sx * XR - 3, -2.6, -1.35), (sx * XR + 3, -1.75, .3), KROM, 'kabin', .1) for sx in (-1, 1)]; KB += PIM
KAB = ebeveyn('KABIN', *KB)
# ---- regülatör ----
ih = []
for k in range(24): a0, a1 = 2 * PI * k / 24, 2 * PI * (k + 1) / 24; ih += [(4.05 * math.cos(a0 + .035), 4.05 * math.sin(a0 + .035)), (4.55 * math.cos(a1), 4.55 * math.sin(a1))]
n1 = len(ih); dis = [(5.1 * math.cos(2 * PI * k / n1), 5.1 * math.sin(2 * PI * k / n1)) for k in range(n1)]; V = [(x, y, z) for y in (-1.9, -1.1) for x, z in ih] + [(x, y, z) for y in (-1.9, -1.1) for x, z in dis]; Fh = []
for k in range(n1): k2 = (k + 1) % n1; Fh += [(k, k2, 2 * n1 + k2, 2 * n1 + k), (n1 + k2, n1 + k, 3 * n1 + k, 3 * n1 + k2), (k2, k, n1 + k, n1 + k2), (2 * n1 + k, 2 * n1 + k2, 3 * n1 + k2, 3 * n1 + k)]
HK = ekle(nesne('halka', V, Fh, [CELIK], None, False), 'reg'); DSK = torna('disk', [(0, 1.0), (3.45, 1.0), (3.45, 1.5), (0, 1.5)], BOYA, 'reg'); DSK.rotation_euler = (PI / 2, 0, 0); CRK = torna('regcark', [(0, -.8), (3.75, -.8), (3.75, -.5), (3.4, 0), (3.75, .5), (3.75, .8), (0, .8)], DOKUM, 'reg'); CRK.rotation_euler = (PI / 2, 0, 0)
SAV = []; SPM = []
for k in range(2): SAV.append(ekst(f'sav{k}', [(-.35, -.35), (.35, -.35), (2.4, .05), (3.05, .55), (2.75, .75), (1.8, .62), (-.35, .45)], -1.95, -1.52, TUR, 'reg', .06)); SPM.append(silx(f'spm{k}', -2.1, -1.4, .26, 0, KROM, 'reg', x=0, eks='Y'))
GOB = silx('gob', -2.1, -1.4, .85, 0, PIRINC, 'reg', x=0, eks='Y'); ISR = [ekst(f'isr{k}', [(-.12, 1.1), (.12, 1.1), (.12, 3.2), (-.12, 3.2)], -1.56, -1.49, SARI, 'reg', 0) for k in range(2)]
AYK = kutu('ayak', (-1.4, .9, -2.9 / 1.3), (1.4, 1.6, 0), KOYU, 'reg', .1)
CEN = [kutu('cene1', (-5.6, -.9, -6.2), (-3.75, .9, -4.6), TUR, 'reg', .12), kutu('cene2', (-3.25, -.9, -6.2), (-1.6, .9, -4.6), KIR, 'reg', .12), kutu('cenea', (-5.8, .9, -6.4), (-1.4, 1.3, -4.2), KOYU, 'reg', .1)]
REG = ebeveyn('REG', HK, DSK, CRK, *SAV, *SPM, GOB, *ISR, AYK, *CEN); REG.location = (GX, 0, GZ); REG.scale = (1.3, 1.3, 1.3)
GER = torna('gergi', [(0, -.9), (GR + .25, -.9), (GR + .25, -.6), (GR - .2, 0), (GR + .25, .6), (GR + .25, .9), (0, .9)], DOKUM, 'kuyu'); GER.rotation_euler = (PI / 2, 0, 0); GER.location = (GX, 0, 8); silx('gmil', -1.6, 1.6, .9, 8, KROM, 'kuyu', x=GX, eks='Y')
boru('ince', [(GX + GR * math.cos(a), 0, GZ + GR * math.sin(a)) for a in np.linspace(0, PI, 24)] + [(GX + GR * math.cos(a), 0, 8 + GR * math.sin(a)) for a in np.linspace(PI, 2 * PI, 24)], .17, PIRINC, 'kuyu', True)
KLP = kutu('klips', (GX - GR - .55, -.6, -.9), (GX - GR + .55, .6, .9), KIR, 'kuyu', .12); PER = kutu('perno', (GX - GR - .3, -3.4, -.3), (GX - GR + .3, .2, .3), KROM, 'kuyu', .05)
# ---- tampon ----
TMP = []
for x in (-5, 5): TMP.append(boru(f'yay{x}', [(x + 1.7 * math.cos(q * 2 * PI / 20), 1.7 * math.sin(q * 2 * PI / 20), .4 + 6.6 * q / 110) for q in range(111)], .36, SARI, 'kuyu')); silx(f'yk{x}', .8, 1.5, 2.6, 0, KOYU, 'kuyu', x=x, eks='Z', n=40)
TPL = [silx(f'tp{x}', 0, .7, 2.4, 0, CELIK, 'kuyu', x=x, eks='Z', n=40) for x in (-5, 5)]
# ---- katlar (arada kalma) ----
for z in (12.5, 46.5):
    kutu(f'dos{z}', (-34, -13, z), (-19.5, 14, z + 3), DUV_ if False else DOKUM, 'kat', .15); kutu(f'dos2{z}', (30.5, -13, z), (46, 14, z + 3), DOKUM, 'kat', .15); kutu(f'esik{z}', (-19.5, -14, z), (30.5, -11.4, z + 3), DOKUM, 'kat', .15); kutu(f'serit{z}', (-19.5, -14.1, z + 2.1), (30.5, -13.9, z + 2.7), SARI, 'kat', 0)
# ---- Otis 1854 ----
for sx in (-1, 1):
    x = sx * 15; kutu(f'od{sx}', (x - 1.8, -1.6, 0), (x + 1.8, 1.6, 62), AHS, 'otis', .15)
    pts = [(x - sx * 1.8, 1.5)] + [q for k in range(18) for q in ((x - sx * 1.8, 2 + 3.2 * k), (x - sx * 3.3, 4.9 + 3.2 * k), (x - sx * 1.8, 5.1 + 3.2 * k))]; ekst(f'dis{sx}', pts if sx > 0 else pts, -1.2, 1.2, DOKUM, 'otis', .04)
kutu('ous', (-17, -2, 62), (17, 2, 65.5), AHS, 'otis', .2); kutu('osahne', (-24, -16, 0), (24, 16, 1.4), AHS, 'otis', .2)
OK_ = [kutu('opl', (-11, -8, 0), (11, 8, 1.3), AHS, 'otis', .15), kutu('oy1', (-11, -1, 1.3), (-9.8, 1, 26), AHS, 'otis', .12), kutu('oy2', (9.8, -1, 1.3), (11, 1, 26), AHS, 'otis', .12), kutu('oy3', (-11, -1.2, 24.6), (11, 1.2, 26.4), AHS, 'otis', .15), kutu('sandik', (4, -5, 1.3), (9.4, .5, 6.3), AHS, 'otis', .15), silx('fici', 1.3, 7.6, 2.3, 0, AHS, 'otis', x=-7, y=-2, eks='Z', n=30)] + [silx(f'cem{z}', z, z + .5, 2.42, 0, DOKUM, 'otis', x=-7, y=-2, eks='Z', n=30) for z in (2.2, 6.2)]
ADO = adam('otis', True); ADO.location = (0, -2, 1.3); OK_.append(ADO)
def yayk(q): a = lerp(4.2, .6, q); w = lerp(10.6, 12.6, q); return [(w * k / 14, 0, 27 + a * (1 - (k / 14) ** 2)) for k in range(-14, 15)]
OY = boru('oyay', yayk(0), .55, CELIK, 'otis'); OK_.append(OY); OTI = ebeveyn('OTIS', *OK_); OIP = silx('oip', 0, 1, .42, 0, IPL, 'otis', x=0, eks='Z', n=16); OIP2 = boru('oip2', [(0, 0, 31), (.2, 0, 32.4), (1.2, -.3, 33.2), (2.4, -.6, 32.6)], .42, IPL, 'oip2'); OIP2.parent = OTI
BLT = [kutu('sap', (-.35, -.35, -7), (.35, .35, 1.2), AHS, 'otis', .1), ekst('agiz', [(-.5, -1.2), (-.5, 1.2), (-3, 2.1), (-3.3, 0), (-3, -2.1)], -.3, .3, KROM, 'otis', .05)]; BAL = ebeveyn('balta', *BLT)
ortam()
KAM[:] = [(0, 0, .46, (46, -78, 30), (3, 0, 42), (38, -66, 34), (2, 0, 46), 52, 52, 9), (0, .46, 1, (38, -66, 34), (2, 0, 46), (30, -70, 22), (2, 0, 30), 52, 54, 9),
 (1, 0, 1, (17, -34, 72), (0, 1, 60), (9, -30, 70), (0, 1, 59), 48, 46, 7), (2, 0, .5, (20, -44, 88), (6, 0, 74), (20, -50, 60), (4, 0, 52), 52, 52, 9), (2, .5, 1, (20, -50, 60), (4, 0, 52), (34, -52, 14), (6, 0, 22), 52, 52, 9),
 (3, 0, 1, (40, -106, 34), (5, 0, 37), (30, -100, 40), (5, 0, 37), 50, 50, 11), (4, 0, 1, (30, -40, 76), (23.4, 0, 70), (25, -34, 75), (23.4, 0, 70.4), 42, 42, 9), (5, 0, 1, (24, -41, 74), (23.4, 0, 69.6), (20, -37, 72), (23.2, 0, 69.2), 42, 42, 9),
 (6, 0, 1, (22, -44, 28), (12, 0, 21), (16, -36, 22), (13.5, 0, 17.6), 48, 46, 9), (7, 0, 1, (18, -27, 14), (14, 0, 12.2), (12, -24, 15.5), (14, 0, 12.6), 46, 44, 9), (8, 0, 1, (34, -72, 22), (2, 0, 24), (22, -66, 18), (1, 0, 24), 52, 52, 9),
 (9, 0, 1, (26, -96, 32), (0, 0, 34), (6, -86, 30), (0, 0, 34), 48, 48, 11), (10, 0, 1, (24, -48, 7), (0, 0, 13), (12, -42, 6), (0, 0, 11), 52, 52, 9), (11, 0, 1, (30, -104, 30), (5, 0, 32), (14, -96, 34), (5, 0, 32), 48, 48, 11), (12, 0, 1, (44, -104, 34), (5, 0, 38), (26, -98, 44), (5, 0, 38), 50, 50, 11)]
grup('ortam', True)
def kur(f):
    d = S[f]; i, u, s = d['i'], d['u'], d['s']; o = d['otis'] == 1; Z = d['z']; kp = d['kop'] > 0
    for g in ('kuyu', 'halat', 'kabin', 'reg'): grup(g, not o)
    grup('uc', kp and not o); grup('kat', d['kat'] == 1); grup('otis', o); grup('oip2', o and kp)
    KAB.location = (0, 0, Z); zk = 100 - Z * .9
    for q in KAR: q.location.z = max(2, 70 - Z - 20)
    top = Z + 29.5
    for k, h in enumerate(HAL):
        if kp:   # kopuk üst parça geri fırlar
            zb = min(HS - 3, lerp(66, 73, eo(0, .5, d['kop'])) + k * .7); h.location = (0, 0, zb); h.scale.z = HS - zb; h.rotation_euler = (0, 0, 0)
        else: h.location = (0, 0, top); h.scale.z = HS - top
    for h in HAR: zb = max(2, 50 - Z) + 20; h.location = (0, 0, zb); h.scale.z = max(.1, HS - zb)
    KAS.rotation_euler = (0, PI / 2, 0); k = d['k']; ph = k * PHI
    for n, q in enumerate(KAMA): yn = -1 if n % 2 == 0 else 1; q.location = (-yn * .18 * KAL * k, 0, KAL * k)
    for q in PIM: q.location = (0, 0, ZB + KAL * k)
    KOL.rotation_euler = (0, -ph, 0); KOL2.rotation_euler = (0, ph, 0)
    ku = Z + ZB - 1.3 + (GX - GR - LP) * math.sin(ph); KLP.location = (0, 0, ku); PER.location = (0, 0, ku)
    aci = d['ac'] if i in (4, 5) else (41 - Z) / GR if not (d['cn'] == 1 and i > 5) else 1.0
    for n in range(2):
        an = aci + .4 + n * PI; fa = lerp(-.8, .235, d['w']); px, pz = 1.55 * math.cos(an), 1.55 * math.sin(an); SAV[n].location = (px, 0, pz); SPM[n].location = (px, 0, pz); SAV[n].rotation_euler = (0, -(an - .55) - fa, 0); ISR[n].rotation_euler = (0, -aci - n * PI, 0)
    c = d['cn']; CEN[0].location = (.13 * c, 0, 0); CEN[1].location = (-.13 * c + .35 * (1 - c), 0, 0)
    alt = Z - 1.8; yz = min(7., alt - .7)
    for q in TMP: q.scale.z = (yz) / 7.
    for q in TPL: q.location.z = yz
    AD.rotation_euler = (0, 0, .12 * math.sin(s * 2)); AD.location.z = .8 + (abs(math.sin(d['kop'] * 9)) * .9 if i == 0 and kp else 0)
    oz = 13.55 + d['oz']; OTI.location = (0, 0, oz)
    for p_, q in zip(OY.data.splines[0].points, yayk(d['oy'])): p_.co = (*q, 1)
    ot = oz + 30.9 if not kp else lerp(52, 57, eo(0, .4, d['kop'])); OIP.location = (0, 0, ot); OIP.scale.z = 64 - ot
    sk = D[9] * .60; v = cl((s - sk + .30) / .30); g_ = sm(0, .5, cl((s - sk + 1.1) / .7)); BAL.location = (lerp(14, 6.4, v) + 6 * (1 - g_) + (0 if s < sk + .5 else 14 * eo(.5, 1.2, s - sk)), -1.5, 52); BAL.rotation_euler = (0, lerp(1.1, -.1, v * v), 0)
    O.kamera(d, .97, d['sars'])
    M = lambda x, y, z: (x, y, Z + z)
    ANK.clear(); ANK.update(reg=(GX - 3, -2.6, GZ + 3), agir=(GX + 1.3 * (1.55 * math.cos(aci + .4) + 2.2 * math.cos(aci - .15 + lerp(-.8, .235, d['w']))), -2.6, GZ + 1.3 * (1.55 * math.sin(aci + .4) + 2.2 * math.sin(aci - .15 + lerp(-.8, .235, d['w'])))), cene=(GX - 1.3 * 3.5, -1.3, GZ - 1.3 * 5.4), ince=(GX - GR, -.2, GZ - 13), ray=(-XR, -1.6, Z - 16), rayu=(-XR, -1.6, 60), raya=(XR, -1.6, Z - 11), kama=M(XR + 1.6, -1.8, ZB + 2.2 + KAL * k), kamas=M(-XR - 1.6, -1.8, ZB + 2.2), kol=M(16.5, -3.3, ZB - 1.3 + 7 * math.sin(ph)), klp=(GX - GR, -.6, ku), h0=M(HX[0], -.6, 36), h1=M(HX[1], -.6, 36), h2=M(HX[2], -.6, 36), h3=M(HX[3], -.6, 36), h4=M(HX[4], -.6, 36), kabin=M(0, -8.5, 12), tavan=M(0, -1.5, 27), tab=M(0, -2, -2), tampon=(-5, -1.8, 4), oyay=(6, -.4, oz + 29.4), odis=(14, -1.2, oz + 27.2), oip=(0, -.4, 54), opl=(0, -8, oz), panel=M(9.6, 7.9, 14), esik=(-16, -14, 15), kurt=(GX, -2.7, GZ))
    d['aci'] = aci; return d
def stilli(d):
    i, s, dd = d['i'], d['s'], D[d['i']]
    return (i == 3 and s > 1.5) or (i == 4 and 1.5 < s < dd - .8) or (i == 5 and s > .8 and s < dd * .46) or (i == 6 and 1.4 < s < dd - .8) or (i == 8 and s > 1.2) or (i == 9) or (i == 10 and s > dd * .5) or (i == 12 and s < 1.9)
calistir(kur, stilli, ('z', 'k', 'w', 'cn', 'kop', 'aci', 'oz', 'oy', 'vur'))
