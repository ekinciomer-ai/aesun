"""Makinenin İçinde 5 · Ofis koltuğunun gazlı silindiri. Düzen: EP0804889B1 (mil kılavuz borunun dibine oturur, gövde yukarı-aşağı kayar; iç/dış silindir arası dar kanal; üstte pimli valf; dolum ≈4 MPa; mil Ø10, iç silindir Ø20). Kuvvet = basınç × mil kesiti (Bansbach): 4 MPa × 78,5 mm² = 314 N ≈ 32 kgf. Birim ≈ 2,2 mm."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ortak3b import *
import ortak3b as O
from gunluk3b import *
PZ = 27.; AL, UST = 5., 19.
def ham(t):
    """zb: gövdenin yüksekliği, v: valf açıklığı 0..1, yon: gaz akış yönü (+1 üstten alta), set 0 ofis 1 kesit 2 bagaj"""
    i, u, s = seg(t); d = dict(i=i, u=u, s=s, zb=16., v=0., yon=0., set=1, kap=1., adam=0., ay=0., sars=0., bag=0., cek=0., kes=0.)
    if i == 0: a = sm(.06, .14, u) * (1 - sm(.46, .52, u)); d.update(set=0, zb=18 - 11 * sm(.14, .48, u), v=a, sars=.12 * math.exp(-max(0, s - .5 * D[0]) * 9) if u > .5 else 0)
    elif i == 1: d.update(set=0, zb=7)
    elif i == 2: d.update(zb=9, kap=sm(.42, .86, u))
    elif i == 3: d.update(zb=9)
    elif i == 4: d.update(zb=11 + .5 * math.sin(s * 5) * sm(.5, .55, u) * (1 - u))
    elif i == 5: q = sm(.22, .36, u); d.update(v=q, zb=16 - 5 * sm(.42, 1, u), yon=float(u > .42))
    elif i == 6: d.update(v=1, adam=1, zb=18.5 - 12 * sm(.1, .95, u), yon=1.)
    elif i == 7: d.update(v=1, adam=1, ay=sm(.0, .20, u), zb=6.5 + 12 * sm(.16, .92, u), yon=-1.)
    elif i == 8: k = .30; d.update(v=1 - eo(k, k + .06, u), zb=18.5 - 5 * sm(-.1, 1, min(u, k) / k * .9), yon=float(u < k), sars=.18 * math.exp(-max(0, s - k * D[8]) * 9) if u > k else 0)
    elif i == 9: d.update(zb=12)
    elif i == 10: d.update(set=2, bag=sm(.12, .78, u))
    elif i == 11: d.update(zb=12, sars=.05 * (u < .3))
    else: d.update(v=1, zb=12 + 5 * math.sin(s * 1.6), yon=-1. if math.cos(s * 1.6) > 0 else 1.)
    return d
S = [ham(f / FPS) for f in range(NF)]
TUR = mat('turuncu', (.95, .22, .02), 0, .35, .6)[0]; GAZU = cam_malz('gazu', (.10, .55, 1.), .20); GAZA = cam_malz('gaza', (.10, .85, .75), .20); GT = mat('gtane', (.35, .75, 1), 0, .3, 0, 2.6)[0]; GA = mat('gakis', (1, .80, .25), 0, .3, 0, 3.2)[0]
KUM = mat('kumas', (.05, .20, .36), 0, .85, bump=.5, bs=6)[0]; GOM = mat('gomlek', (.80, .36, .05), 0, .7, bump=.2, bs=4)[0]; AHS = mat('ahsap', (.36, .19, .07), 0, .5, .2, bump=.2, bs=3, var=.2, aniso=(.6, 6, 6))[0]; EKR = mat('ekran', (.12, .38, .75), 0, .3, 0, 1.3)[0]
# ---- kesit: sabit kısım ----
torna('kilavuz', [(7.2, 1.2), (8.3, 1.2), (8.3, 34), (7.2, 34)], KOYU, 'kesit', True); torna('burc', [(6.75, 30.5), (7.2, 30.5), (7.2, 35), (6.75, 35)], SARI, 'kesit', True); torna('dip', [(0, 0), (9.2, 0), (9.2, 1.2), (8.3, 2.2), (0, 2.2)], KOYU, 'kesit', True)
MIL = [silx('mil', 2.2, PZ - 1.2, 2.3, 0, KROM, 'kesit', x=0, eks='Z', n=64), torna('piston', [(0, PZ - 1.4), (4.55, PZ - 1.4), (4.55, PZ + 1.4), (0, PZ + 1.4)], TUR, 'kesit', r=.2), torna('pcon', [(4.3, PZ - .45), (4.62, PZ - .45), (4.62, PZ + .45), (4.3, PZ + .45)], CONTA, 'kesit')]
# ---- gövde (yukarı-aşağı kayar), yerel z=0 alt uç ----
g_ = [torna('dis', [(6.0, 0), (6.7, 0), (6.7, 34), (6.0, 34)], CELIK, 'kesit', True), torna('ic', [(4.6, 3.8), (5.05, 3.8), (5.05, 28), (4.6, 28)], CELIK, 'kesit', True), torna('alt', [(2.35, 0), (6.0, 0), (6.0, 2.4), (2.35, 2.4)], PIRINC, 'kesit', True), torna('altc', [(2.3, .7), (3.1, .7), (3.1, 1.7), (2.3, 1.7)], CONTA, 'kesit', True),
      torna('yuva', [(1.25, 28), (5.05, 28), (5.05, 29.4), (1.25, 29.4)], PIRINC, 'kesit', True), torna('ust', [(.85, 31.2), (6.0, 31.2), (6.0, 34.6), (.85, 34.6)], PIRINC, 'kesit', True), torna('ustc', [(.8, 32.2), (1.5, 32.2), (1.5, 33.2), (.8, 33.2)], CONTA, 'kesit', True)]
VLF = ebeveyn('VALF', torna('vkon', [(0, 26.6), (1.5, 26.6), (2.1, 27.2), (1.25, 28.3), (.7, 28.8), (0, 28.8)], KRMZ, 'kesit', r=.1), silx('pim', 28.5, 37.4, .72, 0, KROM, 'kesit', x=0, eks='Z', n=32)); g_.append(VLF)
g_ += [torna('tabla', [(6.8, 33), (9.5, 33), (9.5, 35.4), (6.8, 35.4)], KOYU, 'kesit', True), kutu('tab1', (-17, .1, 41), (17, 14, 42.4), KOYU, 'kesit', .2), kutu('tab2', (-9.4, 5, 35), (-7.6, 12, 41), KOYU, 'kesit', .1), kutu('tab3', (11, 5, 35), (12.8, 12, 41), KOYU, 'kesit', .1), kutu('tab4', (-9.4, 5, 34.4), (12.8, 12, 35.4), KOYU, 'kesit', .1), kutu('mind', (-19, .1, 42.4), (19, 15, 49), KUM, 'kesit', 1.6), kutu('mindk', (-17.4, 0, 43.6), (17.4, .12, 47.8), SARI, 'kesit', .02)]
KL = ebeveyn('KOLU', kutu('klc', (-1.6, -.8, -.45), (22, .8, .45), SARI, 'kesit', .2), silx('klm', -1.4, 1.4, .8, 0, KROM, 'kesit', x=4.5, eks='Y'), elips(SARI, 'kesit', (3, 1.6, .9), (22.5, 0, 0), 24)); KL.location = (0, 0, 38.); g_.append(KL); g_.append(kutu('klk', (3.7, .8, 37), (5.3, 5, 41), KOYU, 'kesit', .1))
GOVDE = ebeveyn('GOVDE', *g_)
GU = torna('gazu', [(0, 0), (4.55, 0), (4.55, 1), (0, 1)], GAZU, 'gaz', True, GAZU, r=0); GL_ = torna('gaza', [(2.35, 0), (4.55, 0), (4.55, 1), (2.35, 1)], GAZA, 'gaz', True, GAZA, r=0); GK = torna('gazk', [(5.1, 2.6), (5.95, 2.6), (5.95, 31), (5.1, 31)], GAZA, 'gaz', True, GAZA, r=0); GK.parent = GOVDE
KPK = [torna('kp1', [(0, 1.2), (8.3, 1.2), (8.3, 34), (0, 34)], KOYU, 'kapak', False), torna('kp2', [(0, 0), (6.7, 0), (6.7, 34.6), (0, 34.6)], CELIK, 'kapak', False)]; KPE = ebeveyn('KAPAK', *KPK)
NT = 110; TAN = [kure(f'tn{k}', .30, GT, 'tane', 12) for k in range(NT)]; AK = [kure(f'ak{k}', .40, GA, 'akis', 12) for k in range(40)]
AY = Yol([(2.6, 24), (2.7, 26), (2.2, 27.6), (1.05, 28.6), (1.05, 30.2), (3., 30.4), (5.5, 30.2), (5.52, 20), (5.52, 8), (5.5, 3.1), (3.6, 3.1), (3.4, 5.2), (3.5, 8)])
ADM, KFM = adam3('adamk', GOM, True); ADM.scale = (3.0,) * 3; EL1 = [kol3('adamk', GOM, 1.8, 2.4) for _ in range(2)]
# ---- ofis ----
OF = ebeveyn('KOLTUK', kutu('om', (-13, -13, 0), (13, 11, 4.6), KUM, 'ofis', 1.8), kutu('oa', (-8, -7, -2.2), (8, 7, 0), PLST, 'ofis', .6), kutu('os', (-11.5, 11, 9), (11.5, 14.6, 36), KUM, 'ofis', 1.7), kutu('ob', (-2.4, 11.5, -1.6), (2.4, 14.4, 12), PLST, 'ofis', .6), *[kutu('ok', (sx * 15.4 - 1.6, -8, 11), (sx * 15.4 + 1.6, 7, 13), PLST, 'ofis', .7) for sx in (-1, 1)], *[boru('okk', [(sx * 12, 1, -1), (sx * 15.4, 1, 1), (sx * 15.4, 1, 11.4)], .8, PLST, 'ofis') for sx in (-1, 1)], silx('osil', -15.5, -1.6, 2.0, 0, KROM, 'ofis', x=0, eks='Z', n=48))
OKOL = ebeveyn('OKOL', boru('okol', [(4, -5, 0), (17.5, -7, 0)], .5, KROM, 'ofis'), elips(SARI, 'ofis', (2.2, 1.3, .6), (18.8, -7.2, 0), 24)); OKOL.parent = OF; OKOL.location = (0, 0, -1.4)
silx('obor', 5, 17, 3.1, 0, KOYU, 'ofis', x=0, eks='Z', n=48)
for k in range(5):
    a = 2 * PI * k / 5 + .3; c_, s_ = math.cos(a), math.sin(a); boru('oay', [(c_ * 2, s_ * 2, 6.6), (c_ * 9, s_ * 9, 5.6), (c_ * 16, s_ * 16, 4.2)], 1.3, PLST, 'ofis'); q = silx('otk', -1.4, 1.4, 1.9, 0, LASTIK, 'ofis', x=0, eks='Y', n=32); q.location = (c_ * 16, s_ * 16, 1.9); q.rotation_euler = (0, 0, a)
kutu('masa', (-66, 6, 33), (-20, 34, 35), AHS, 'ofis', .5); [kutu('msb', (x, y, 0), (x + 2, y + 2, 33), PLST, 'ofis', .2) for x in (-64, -24) for y in (8, 30)]; kutu('mon', (-56, 22, 39), (-28, 23.6, 57), PLST, 'ofis', .5); kutu('mone', (-55, 21.7, 40), (-29, 22.1, 56), EKR, 'ofis', .1); kutu('mona', (-43.5, 22.5, 35), (-40.5, 24, 41), PLST, 'ofis', .2); silx('bard', 35, 39, 1.7, 0, KRMZ, 'ofis', x=-25, y=12, eks='Z')
kutu('sak', (26, 40, 0), (38, 52, 12), BEYAZP, 'ofis', 1); [elips(mat(f'yp{k}', (.03, .22 + .03 * k, .07), 0, .5, .2)[0], 'ofis', (2.2, 1.0, 10), (32 + 5 * math.cos(k), 46 + 4 * math.sin(k * 1.7), 20 + 2 * (k % 3)), 20) for k in range(7)]
for k, o in enumerate(G['ofis'][-7:]): o.rotation_euler = (.35 * math.sin(k * 2.1), .5 * math.cos(k), 0)
ADO, KFO = adam3('ofis', GOM, True); ADO.scale = (3.5,) * 3; OK1 = [kol3('ofis', GOM, 2.0, 2.7) for _ in range(2)]
# ---- bagaj ----
AR, PK = araba('bag'); AR.location = (24, 0, 0); AM = [silx('amb', 0, 1, .95, 0, KOYU, 'bag', x=0, eks='Z', n=28) for _ in range(2)]; AMM = [silx('amm', 0, 1, .5, 0, KROM, 'bag', x=0, eks='Z', n=24) for _ in range(2)]
kutu('bv', (-14, 6, 30), (-2, 20, 38), AHS, 'bag', .8); kutu('bv2', (2, 8, 30), (12, 20, 36), KUM, 'bag', .8)
isik3('ofis', (40, -70, 60), (0, 0, 26), 40, 30000); isik3('ofis', (-40, -50, 70), (-10, 0, 26), 40, 26000); isik3('bag', (40, -70, 60), (0, 10, 26), 40, 36000); isik3('bag', (0, -10, 92), (0, 14, 30), 40, 26000)
ortam()
KAM[:] = [(0, 0, .5, (62, -116, 44), (-1, 2, 39), (54, -106, 40), (0, 2, 36), 46, 45, 11), (0, .5, 1, (54, -106, 40), (0, 2, 36), (44, -92, 34), (0, 2, 32), 45, 44, 11), (1, 0, 1, (62, -52, 26), (0, 0, 21), (56, -30, 16), (0, 0, 15), 44, 42, 9),
 (2, 0, 1, (26, -100, 36), (0, 0, 30), (12, -92, 32), (0, 0, 29), 44, 44, 11), (3, 0, 1, (14, -92, 34), (0, 0, 27), (6, -84, 30), (0, 0, 27), 44, 44, 11), (4, 0, 1, (12, -66, 34), (0, 0, 27), (6, -58, 30), (0, 0, 27), 42, 42, 9),
 (5, 0, .44, (12, -40, 58), (2, 0, 50), (8, -38, 54), (1, 0, 48), 42, 42, 9), (5, .44, 1, (8, -38, 54), (1, 0, 48), (8, -64, 34), (0, 0, 28), 42, 44, 10), (6, 0, 1, (36, -158, 64), (0, 0, 57), (28, -146, 56), (0, 0, 50), 46, 46, 12), (7, 0, 1, (28, -150, 56), (0, 0, 52), (14, -166, 62), (0, 0, 61), 46, 46, 12),
 (8, 0, 1, (12, -52, 52), (1, 0, 44), (6, -44, 50), (1, 0, 43), 44, 42, 9), (9, 0, 1, (10, -76, 34), (0, 0, 27), (4, -68, 30), (0, 0, 28), 42, 42, 10), (10, 0, 1, (56, -104, 40), (3, 8, 36), (46, -96, 36), (3, 8, 38), 46, 46, 11), (11, 0, 1, (20, -92, 34), (0, 0, 28), (10, -84, 32), (0, 0, 28), 44, 44, 11), (12, 0, 1, (34, -100, 40), (0, 0, 31), (10, -92, 36), (0, 0, 31), 46, 46, 11)]
grup('ortam', True); RG = np.random.default_rng(5); R1 = RG.random((NT, 3)); FZ = np.cumsum([S[f]['yon'] * S[f]['v'] for f in range(NF)]) / FPS
def cub(o, a, b): a, b = Vector(a), Vector(b); y = b - a; o.location = a; o.rotation_euler = y.to_track_quat('Z', 'Y').to_euler(); o.scale.z = y.length
def kur(f):
    d = S[f]; i, u, s = d['i'], d['u'], d['s']; se = d['set']; k = se == 1; t = f / FPS; zb = d['zb']; v = d['v']
    ac = k and d['kap'] > .02
    grup('kesit', k); grup('gaz', k); grup('kapak', k and d['kap'] < .999); grup('tane', k); grup('akis', k and v > .5 and d['yon'] != 0); grup('ofis', se == 0); grup('bag', se == 2); grup('adamk', k and d['adam'] > 0)
    GOVDE.location = (0, 0, zb); KPE.location = (0, -60 * d['kap'], 0); KPK[1].location.z = zb; VLF.location = (0, 0, -1.3 * v); KL.rotation_euler = (0, -.0 - .29 * v, 0); KL.location = (4.5 - 4.5 * math.cos(.29 * v), 0, 38. - 0 * v)
    if k:   # pim ucuna basan kol: mafsal x=4,5
        a_ = .29 * v; KL.location = (4.5 - 4.5 * math.cos(a_), 0, 37.9 - 4.5 * math.sin(a_))
    z0, z1 = PZ + 1.4, zb + 28; a0, a1 = zb + 2.4, PZ - 1.4; GU.location.z = z0; GU.scale.z = max(.05, z1 - z0); GL_.location.z = a0; GL_.scale.z = max(.05, a1 - a0); VU = (z1 - z0) * 21.2; VA = (a1 - a0) * (21.2 - 5.3); pu = VU / (VU + VA)
    for n, o in enumerate(TAN):
        r = R1[n]; tit = lambda q, h: .5 + .5 * math.sin(t * (2.2 + 3 * R1[(n + q) % NT][0]) + 6.28 * h); q = (n + .5) / NT; x_ = (tit(1, r[0]) * 2 - 1); z_ = tit(7, r[1])
        if q < pu: x = x_ * 4.0; z = lerp(z0 + .4, z1 - .5, z_)
        else: x = (1 if x_ > 0 else -1) * lerp(2.75, 4.1, abs(x_)); z = lerp(a0 + .4, a1 - .4, z_)
        o.location = (x, -.15 - .9 * r[2] * (abs(x) > 2.6), z)
    for n, o in enumerate(AK):
        q = ((n // 2) / 20 + FZ[f] * .42) % 1; x, z = AY(q); sx = 1 if n % 2 else -1; o.location = (sx * x, -.35, zb + min(z, 99) if q < .75 else zb + z)
        if q < .08: o.location.z = zb + z
    if k and d['adam'] > 0:
        top = zb + 49.; ay = d['ay']; ADM.location = (0 - 0 * ay, 3, top + 12 * math.sin(min(1, ay) * PI / 2) + (0)); KFM.rotation_euler = (0, 0, .15 * math.sin(s * 3)); w = ADM.location
        kol_ayar(EL1[0], w + Vector((-6.5, 0, 12)), w + Vector((-11, -7, 6 + 12 * ay)), (-3, 0, -2)); kol_ayar(EL1[1], w + Vector((6.5, 0, 12)), w + Vector((11, -7, 6 + 12 * ay)), (3, 0, -2))
    if se == 0:
        h = lerp(20.5, 31.5, (zb - 7) / 11); OF.location = (0, 0, h); OF.rotation_euler = (0, 0, .12); OKOL.rotation_euler = (0, -.20 * v, 0); ADO.location = (0, 3, h + 4.6); ADO.rotation_euler = (0, 0, .12); KFO.rotation_euler = (0, 0, .25 + .1 * math.sin(s * 2)); w = ADO.location
        bpy.context.view_layer.update(); e = OKOL.matrix_world @ Vector((18.6, -7.2, .6)); kol_ayar(OK1[1], w + Vector((7.4, 0, 13.5)), e if (i == 0 and u < .62) else Vector((15, -7, h + 14.6)), (4, 0, 0)); kol_ayar(OK1[0], w + Vector((-7.4, 0, 13.5)), Vector((-15.4, -7, h + 14.4)), (-3, 0, -1))
    if se == 2:
        q = d['bag']; PK.rotation_euler = (math.radians(lerp(-35, -112, q)), 0, 0); bpy.context.view_layer.update()
        for n, x in enumerate((-5.4, -45.6)): a = AR.matrix_world @ Vector((x, 9, 26)); b = PK.matrix_world @ Vector((x, 1.2, -13)); y = (b - a).normalized(); cub(AMM[n], a, b); cub(AM[n], b, b - y * 9.5)
    O.kamera(d, .97, d['sars'] * 1.0); bpy.context.view_layer.update(); W = lambda x, y, z: (x, y, zb + z)
    ANK.clear(); ANK.update(piston=(3.4, -3.2, PZ), mil=(1.5, -2, max(4, zb - 3)), valf=W(1.2, -1.6, 27.4 - 1.3 * v), ustoda=(-2.5, 0, (z0 + z1) / 2), altoda=(-3.6, 0, (a0 + a1) / 2), kanal=W(5.5, 0, 16), pim=W(.5, -.7, 36 - 1.3 * v), kolk=W(16, -.8, 38 + 3 * v), silindir=(0, -8, 14) if se != 0 else (0, -3, 13), okol=tuple(OKOL.matrix_world @ Vector((18, -7, 0))), mindu=W(0, 0, 46), gbas=(0, -2, PZ + 6), amor=tuple(AM[0].matrix_world @ Vector((0, 0, .6))), bagaj=tuple(PK.matrix_world @ Vector((-25, -1, -22))), gaz=(-2, 0, z0 + 3), dip=(0, -2, 3), depo=(4, -4, zb + 14), kap=(0, -8, 20))
    return d
def stilli(d):
    i, s, dd = d['i'], d['s'], D[d['i']]
    return (i == 3 and s > 1.5) or (i == 4 and 1.4 < s < dd - .8) or (i == 5 and 1.8 < s < dd - .8) or (i == 6 and 1.4 < s < dd - .8) or (i == 9 and s > 1.2) or (i == 10 and s > 1.2) or (i == 12 and s < 1.9)
if __name__ == '__main__': calistir(kur, stilli, ('zb', 'v', 'yon', 'kap', 'adam', 'ay', 'bag'))
