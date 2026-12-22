"""Makinenin İçinde 2 · araç içi sahneler (kemer bölümünün 0, 1, 6 ve 11. parçaları). Araç cm ölçüsünde kurulur, 0,3 ölçekle stüdyoya konur. Ön taraf -x."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ortak3b import *
import ortak3b as O
OL = .3; SY = -30.
def ham(t):
    i, u, s = seg(t); d = dict(i=i, u=u, s=s, fi=0., yun=0., tek=0., sars=0., v=0.)
    if i == 0:
        k = .52; d['fi'] = 27 * sm(.03, .34, u) - 20 * sm(.36, .455, u) + 8 * eo(.485, k, u); d['sars'] = .35 * math.exp(-max(0, s - k * D[0]) * 9) if u > k else 0
    elif i == 1: d['fi'] = 3 * (1 - sm(0, .3, u))
    elif i == 2:
        T_ = cl((s - .9) / 3.0) if D[2] > 4.4 else cl((s - .7) / max(1, D[2] - 1.6)); a = sm(0, .12, T_) * (1 - sm(.97, 1, T_)); d.update(fi=15 * a, yun=2.2 * a, v=1 - T_, tek=-(s if T_ == 0 else (s - T_ * 3 * .5 * T_)) * 9, sars=.05 * a)
    return d
S = [ham(f / FPS) for f in range(NF)]
DOS = mat('dosen', (.055, .06, .075), 0, .7, .1, bump=.35, bs=1.4, var=.1)[0]; DOS2 = mat('dosen2', (.30, .11, .035), 0, .6, .2, bump=.3, bs=1.4, var=.08)[0]; PLS = mat('plastik', (.03, .034, .042), 0, .5, .15, bump=.1, bs=8)[0]; ACK = mat('acik', (.42, .42, .43), 0, .6, bump=.1, bs=5)[0]
KAP = mat('kaporta', (.012, .13, .42), .3, .28, 1., var=.02)[0]; LAS = mat('lastik', (.012, .012, .013), 0, .75, bump=.3, bs=2)[0]; TEN = mat('ten', (.95, .74, .52), 0, .45, .2)[0]; CKT = mat('gomlek', (.72, .74, .78), 0, .7, bump=.2, bs=4)[0]; PNT = mat('pantolon', (.05, .08, .17), 0, .75)[0]
KEM = mat('kemerk', (.95, .33, .02), 0, .55, .1, bump=.4, bs=3)[0]; KNR = mat('kenar', (.99, .78, .35), 0, .6)[0]; CAM = cam_malz('oncam', (.6, .8, 1), .10); KIR = mat('kirmizi', (.8, .03, .02), 0, .35, .6)[0]; FAR = mat('far', (1, .95, .85), 0, .3, 0, 2.5)[0]
N_ = []
def k(a, b, m, bev=2., g='arac'): o = kutu('k', a, b, m, g, bev); N_.append(o); return o
def dondur(o, y, c): o.data.transform(Matrix.Translation(Vector(c)) @ Matrix.Rotation(math.radians(y), 4, 'Y') @ Matrix.Translation(-Vector(c))); return o
def bor(pts, r, m, kap=False): o = boru('b', pts, r, m, 'arac', kap); N_.append(o); return o
# gövde: taban, eşik, kaput, arka, tekerler (yakın yan açık: kesit araç)
k((-95, -46, 22), (150, 92, 30), KOYU, 2); k((-78, -50, 20), (112, -42, 38), KAP, 3); k((-205, -44, 34), (-92, 90, 78), KAP, 11); k((-214, -40, 30), (-196, 86, 56), PLS, 6); k((-207, -34, 60), (-202, -8, 71), FAR, 2); k((-207, 54, 60), (-202, 80, 71), FAR, 2)
k((112, -44, 34), (205, 90, 92), KAP, 12); k((-90, 84, 30), (112, 92, 88), KAP, 3)
for x in (-150, 150):
    for y0, y1 in ((-52, -30), (76, 98)):
        t = silx('tek', y0, y1, 33, 33, LAS, 'arac', x=x, eks='Y', n=64); j = silx('jant', y0 - .6, y0 + 3, 21, 33, CELIK, 'arac', x=x, eks='Y', n=48); N_ += [t, j]
TEK = []
for x in (-150, 150):
    q = [kutu('kol', (-2.6, -54, -20), (2.6, -51.5, 20), KOYU, 'arac', .8) for _ in range(3)]
    for n, o in enumerate(q): o.data.transform(Matrix.Rotation(n * PI / 3, 4, 'Y'))
    e = ebeveyn('tk', *q, silx('gb', -55, -51, 5, 0, KROM, 'arac', x=0, eks='Y')); e.location = (x, 0, 33); TEK.append(e); N_.append(e)
# ön göğüs, direksiyon, ön cam, tavan
k((-96, -40, 66), (-60, 88, 94), PLS, 8); k((-66, -20, 80), (-57, 22, 97), KOYU, 4); k((-61, 30, 66), (-56.5, 52, 86), KOYU, 2)
DR = [(-44 + 17 * math.sin(math.radians(24)) * math.cos(a), 17 * math.sin(a), 92 + 17 * math.cos(math.radians(24)) * math.cos(a)) for a in np.linspace(0, 2 * PI, 41)[:-1]]; bor(DR, 1.7, KOYU, True); bor([(-47, 0, 90), (-62, 0, 84)], 2.6, KOYU); bor([(-45, -16, 91), (-45, 16, 91)], 1.6, KOYU); bor([(-46, 0, 91), (-51, 0, 76)], 1.6, KOYU)
bor([(-94, 87, 80), (-70, 87, 112), (-42, 87, 143), (-10, 87, 153), (50, 87, 154), (105, 87, 146), (150, 87, 92)], 3.2, KAP); bor([(30, -43, 154), (50, -43, 154), (105, -43, 146), (150, -43, 92)], 3.2, KAP)   # yakın ön direk kesit için çıkarıldı
cm = nesne('cam', [(-92, -40, 82), (-92, 84, 82), (-42, 84, 143), (-42, -40, 143)], [(0, 1, 2, 3)], [CAM], None, False); ekle(cm, 'arac'); N_.append(cm); k((-40, 60, 150), (108, 88, 154), KAP, 1.5); bor([(-60, 22, 128), (-52, 22, 138)], 1, KOYU); k((-63, 8, 121), (-60, 36, 130), KOYU, 2)
# koltuklar
def koltuk(y, x0=0, m=DOS):
    k((x0 - 30, y - 25, 40), (x0 + 28, y + 25, 55), m, 6); k((x0 - 26, y - 21, 30), (x0 + 26, y + 21, 41), KOYU, 2); dondur(k((x0 + 20, y - 24, 50), (x0 + 35, y + 24, 112), m, 6), 12, (x0 + 26, y, 52)); dondur(k((x0 + 24, y - 13, 116), (x0 + 34, y + 13, 134), m, 4), 12, (x0 + 26, y, 52))
    for z in (0, 1): dondur(k((x0 + 17.6, y - 15, 62 + 22 * z), (x0 + 21.5, y + 15, 81 + 22 * z), DOS2, 2.5), 12, (x0 + 26, y, 52))
    k((x0 - 22, y - 15, 53.5), (x0 + 16, y + 15, 57), DOS2, 2)
koltuk(0); koltuk(58); k((82, -36, 40), (130, 84, 56), DOS, 6); dondur(k((118, -36, 52), (132, 84, 112), DOS, 6), 14, (124, 0, 54)); k((-28, 25.5, 40), (30, 33, 60), PLS, 3)
# B direği (makara yuvasıyla), D halkası
k((40, -46, 30), (54, -39, 150), ACK, 2.5); MK = [k((39, -50, 33), (55, -45, 50), PLS, 1.6), k((41.5, -51, 38), (52.5, -49.6, 45), KOYU, .6)]; yz = yazi('KEMER', 2.7, (47, -51.2, 41.4), 'arac', SARI, ex=.1); N_.append(yz)
DH = (45, -49.5, 124); bor([(DH[0] + 4.6 * math.cos(a), DH[1] + .3, DH[2] + 2.6 * math.sin(a)) for a in np.linspace(0, 2 * PI, 25)[:-1]], .8, KROM, True); N_.append(silx('dv', -50.8, -46, 1.6, 129, KROM, 'arac', x=45, eks='Y', n=6))
TKA = k((-3, 23.5, 47), (5, 28.5, 63), KOYU, 1.5); k((-2, 24.4, 62.6), (4, 27.6, 64), KIR, .5)
# sürücü: kalçadan öne eğilen üst gövde
GC = Vector((7, 0, 78)); GR_ = (13., 16.5, 23.); KAL_ = Vector((12, 0, 58)); UST = []
g = kure('govde', 1, CKT, 'arac', 56); g.scale = GR_; g.location = GC; h = kure('kafa', 1, TEN, 'arac', 56); h.scale = (14.5, 14.5, 18.5); h.location = (5, 0, 116); UST += [g, h]
for y in (-1, 1):
    e = kure('goz', 1.7, KOYU, 'arac', 20); e.scale = (.6, 1, 1.4); e.location = (-8.3, y * 5.4, 119); UST.append(e)
sa = kure('sac', 1, KOYU, 'arac', 48); sa.scale = (15.2, 15.2, 12); sa.location = (7.6, 0, 125); UST.append(sa); UST.append(silx('boyun', 94, 102, 5, 0, TEN, 'arac', x=6, eks='Z', n=30))
AG = boru('agiz', [(-8.6 + .10 * abs(q) ** 1.6, q, 110.5 + .06 * q * q) for q in np.linspace(-3.4, 3.4, 9)], .5, KOYU, 'arac'); UST.append(AG)
USTE = bpy.data.objects.new('UST', None); sc.collection.objects.link(USTE); N_.append(USTE)
for o in UST: o.parent = USTE; o.matrix_parent_inverse = Matrix.Identity(4)
for y in (-9, 9): bor([(10, y, 60), (-14, y * 1.1, 63), (-26, y * 1.15, 60), (-38, y * 1.2, 44), (-46, y * 1.2, 35)], 6.2, PNT); a = kure('ayak', 1, KOYU, 'arac', 24); a.scale = (9, 4.6, 4.4); a.location = (-52, y * 1.2, 34); N_.append(a)
KOL_ = [bor([(0, 0, 0)] * 9, 4.0, CKT) for _ in range(2)]; EL = [kure('el', 4.4, TEN, 'arac', 24) for _ in range(2)]; N_ += EL
# kemer şeridi: her karede yeniden örülür
def serit(ad, w, m): me = bpy.data.meshes.new(ad); o = bpy.data.objects.new(ad, me); me.materials.append(m); ekle(o, 'arac'); N_.append(o); return o
SR = [(serit('kem', 3.0, KEM), 3.0, 0), (serit('ken', 3.3, KNR), 3.5, -.12)]; SR2 = [(serit('kem2', 3.0, KEM), 3.0, 0), (serit('ken2', 3.3, KNR), 3.5, -.12)]
def or_(P, Nr, SR=SR):
    P = [Vector(p) for p in P]; n = len(P)
    for o, w, dy in SR:
        V, F = [], []
        for i in range(n):
            t = (P[min(n - 1, i + 1)] - P[max(0, i - 1)]).normalized(); nr = Vector(Nr[i]); yan = t.cross(nr).normalized(); nr = yan.cross(t).normalized(); c = P[i] + nr * dy
            V += [c - yan * w + nr * .25, c + yan * w + nr * .25, c + yan * w - nr * .25, c - yan * w - nr * .25]
        for i in range(n - 1): F += [(4 * i + q, 4 * i + (q + 1) % 4, 4 * i + 4 + (q + 1) % 4, 4 * i + 4 + q) for q in range(4)]
        o.data.clear_geometry(); o.data.from_pydata(V, [], F); o.data.update(); o.data.shade_smooth()
ARB = ebeveyn('ARB', *[o for o in N_ if o.parent is None]); ARB.scale = (OL,) * 3
ortam()
KAM[:] = [(0, 0, .56, (-58, -60, 38), (2, -4, 27), (-52, -54, 37), (3, -4, 27.5), 45, 43, 11), (0, .56, 1, (-52, -54, 37), (3, -4, 27.5), (-44, -52, 36), (4.5, -5, 27.5), 43, 41, 9), (1, 0, 1, (-26, -64, 32), (6, -8, 25), (6, -44, 15), (13.6, -14, 13.6), 44, 40, 9), (2, 0, 1, (-78, -78, 32), (-10, -4, 21), (-66, -76, 34), (-6, -4, 22), 52, 50, 11), (3, 0, 1, (-54, -56, 38), (3, -4, 27), (-46, -50, 36), (3.5, -4, 27.5), 44, 43, 9)]
grup('ortam', True); grup('arac', True)
def elp(d_):   # gövde elipsoidi üstünde yön -> nokta ve normal
    d_ = Vector(d_); q = Vector((d_.x / GR_[0], d_.y / GR_[1], d_.z / GR_[2])); r = 1 / q.length; p = d_ * r; n = Vector((p.x / GR_[0] ** 2, p.y / GR_[1] ** 2, p.z / GR_[2] ** 2)).normalized(); return GC + p + n * 1.0, n
def kur(f):
    d = S[f]; i, u, s = d['i'], d['u'], d['s']; fi = math.radians(d['fi']); R_ = Matrix.Translation(KAL_) @ Matrix.Rotation(-fi, 4, 'Y') @ Matrix.Translation(-KAL_); USTE.matrix_local = R_ if USTE.parent is None else R_
    ARB.rotation_euler = (0, -math.radians(d['yun']) , 0); ARB.location = (0, 0, -.15 * d['yun'])
    for e in TEK: e.rotation_euler = (0, d['tek'], 0)
    r3 = R_.to_3x3(); P, Nr = [(45, -50.2, 48)], [(0, -1, 0)]
    for q in np.linspace(.15, 1, 6): P.append((45, -50.2, lerp(48, 122.5, q))); Nr.append((0, -1, 0))
    om, on = elp((.05, -.62, .80)); om = R_ @ om; on = r3 @ on; b0 = Vector((44.5, -50.3, 126))
    for q in (0, .2, .4, .6, .8): P.append(tuple(b0.lerp(om, q))); Nr.append(tuple(Vector((-.35, -.8, .5)).lerp(on, q)))
    for q in np.linspace(0, 1, 16):
        a = Vector((.05, -.62, .80)).lerp(Vector((-.42, .74, -.66)), q); a.x -= 1.15 * math.sin(PI * q); p, n = elp(a); P.append(tuple(R_ @ p)); Nr.append(tuple(r3 @ n))
    P.append((1, 25, 63)); Nr.append((-.3, .5, .8)); or_(P, Nr)
    KC = [(1, 25, 62), (-2, 20, 68), (-4, 12, 71.5), (-4, 6, 71), (-4, -1, 69.5), (-4, -7, 71), (-3, -14, 71), (2, -20, 67), (14, -27, 58), (28, -36, 48), (41, -44.5, 41)]; or_(KC, [(-.2, .7, .7), (-.1, .5, .9), (0, .2, 1), (0, 0, 1), (0, 0, 1), (0, 0, 1), (0, -.3, .9), (-.1, -.7, .7), (-.2, -.9, .4), (-.2, -.9, .4), (-.2, -.9, .3)], SR2)
    for n, y in enumerate((-1, 1)):
        om_ = R_ @ Vector((4, y * 16, 92)); el = Vector((-44.5 + 1.5, y * 16.5, 94)); di = om_.lerp(el, .5) + Vector((2, y * 5, -9 + .25 * d['fi']))
        for q, pt in zip(np.linspace(0, 1, 9), KOL_[n].data.splines[0].points): pt.co = (*(om_ * (1 - q) ** 2 + di * 2 * q * (1 - q) + el * q * q), 1)
        EL[n].location = el
    O.kamera(d, .97, d['sars'])
    bpy.context.view_layer.update(); M = ARB.matrix_world; W = lambda p: tuple(M @ Vector(p))
    ANK.clear(); ANK.update(omuz=W(P[10]), gogus=W(P[20]), makara=W((42, -51, 36.5)), halka=W(DH), kafa=W(R_ @ Vector((0, -10, 128))), kem=W((45, -51, 90)))
    return d
calistir(kur, None, ('fi', 'v', 'yun'))
