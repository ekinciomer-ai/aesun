"""Makinenin İçinde · günlük hayat eşyaları (yumurta adam, arabanın arkası, yarım boru). from ortak3b import * sonrası: from gunluk3b import *"""
from ortak3b import *
TEN = mat('ten', (.95, .74, .52), 0, .45, .2)[0]; SAC = mat('sac', (.05, .032, .022), 0, .6)[0]; PANT = mat('pant', (.05, .08, .17), 0, .75)[0]; KRMZ = mat('kirmizi', (.8, .03, .02), 0, .35, .6)[0]
KAPR = mat('kaporta', (.62, .05, .03), .3, .28, 1., var=.02)[0]; LASTIK = mat('lastik', (.012, .012, .013), 0, .75, bump=.3, bs=2)[0]; PLST = mat('plastik', (.03, .034, .042), 0, .5, .15, bump=.1, bs=8)[0]; CAMK = mat('camk', (.02, .03, .045), .3, .07, 1.)[0]; STOP = mat('stop', (.9, .02, .01), 0, .25, .6, 1.2)[0]
def elips(m, g, olc, yer, n=36):
    o = kure('e', 1, m, g, n); o.scale = olc; o.location = yer; return o
def adam3(g, gomlek, oturan=False, bak=0.):
    """yumurta adam (boy ≈12,5 birim, ayak z=0; oturan: kalça z=0). Yüzü -y yönünde; bak: kafa dönüşü (radyan). Döner: (ebeveyn, kafa_ebeveyn)"""
    h = [elips(TEN, g, (2.5, 2.35, 3.1), (0, 0, 0), 48), elips(SAC, g, (2.6, 2.45, 2.0), (0, .28, 1.45), 40)]
    for x in (-1, 1): h += [elips(KOYU, g, (.30, .2, .46), (x * .85, -2.18, .35), 16), boru('kas', [(x * .45, -2.25, 1.12), (x * .9, -2.22, 1.28), (x * 1.35, -2.05, 1.14)], .11, KOYU, g)]
    h.append(boru('agiz', [(.65 * q, -2.24 + .05 * q * q, -1.05 + .16 * q * q) for q in np.linspace(-1, 1, 9)], .12, KOYU, g))
    K = ebeveyn('kafa', *h); z = 9.2 if not oturan else 7.2; K.location = (0, 0, z); K.rotation_euler = (0, 0, bak)
    o = [K, elips(gomlek, g, (2.5, 2.0, 3.2), (0, .1, z - 4.7), 48), silx('boyun', z - 3.4, z - 2.4, .8, 0, TEN, g, x=0, eks='Z', n=24)]
    for x in (-1, 1):
        if oturan: o += [boru('bac', [(x * 1.1, .2, .9), (x * 1.25, -2.6, 1.15), (x * 1.3, -4.4, .9), (x * 1.3, -5.0, -.4), (x * 1.3, -5.0, -3.4)], .85, PANT, g), elips(KOYU, g, (.95, 1.6, .65), (x * 1.3, -5.6, -3.9), 24)]
        else: o += [boru('bac', [(x * 1.05, .1, 3.2), (x * 1.1, 0, .6)], .85, PANT, g), elips(KOYU, g, (.95, 1.6, .65), (x * 1.1, -.5, .55), 24)]
    return ebeveyn('adam', *o), K
def kol3(g, gomlek, r=.62, rel=.85): return boru('kol', [(0, 0, 0)] * 9, r, gomlek, g), elips(TEN, g, (rel,) * 3, (0, 0, 0), 24)
def kol_ayar(k, om, el, sark=(0, 0, -1.5)):
    om, el = Vector(om), Vector(el); m = om.lerp(el, .5) + Vector(sark)
    for q, p in zip(np.linspace(0, 1, 9), k[0].data.splines[0].points): p.co = (*(om * (1 - q) ** 2 + m * 2 * q * (1 - q) + el * q * q), 1)
    k[1].location = el
def araba(g, kapakli=True):
    """arabanın arkası: sağ yan yüz x=0, arka yüz y=0 (kameraya), tavan z=48. Bagaj kapağı ayrı ebeveyn (mafsal üst kenar)."""
    o = []; e = lambda *a, **k: (o.append(ekst(*a, **k)), o[-1])[1]; kt = lambda *a, **k: (o.append(kutu(*a, **k)), o[-1])[1]
    e('govde', [(-49, 7), (-2, 7), (0, 13), (.4, 22), (-.6, 29), (-3, 31.5), (-48, 31.5), (-50.4, 29), (-51.4, 22), (-51, 13)], 5, 112, KAPR, g, 1.4)
    e('arka', [(-49, 7), (-2, 7), (0, 13), (.4, 22), (-51.4, 22), (-51, 13)], 0, 8, KAPR, g, 1.2); kt('tamp', (-50.5, -2.2, 7.5), (-.5, 4, 14), PLST, g, 1.4)
    kt('ic', (-46, 1.5, 21), (-5, 40, 31), KOYU, g, .3)
    for x in (-51, -7.4): kt('yan', (x, .4, 21.5), (x + 7.6, 7, 31.2), KAPR, g, 1.); kt('far', (x + .8, -.6, 22.5), (x + 6.8, 1.4, 30), STOP, g, .8)
    V = [(-47, 7, 31), (-4, 7, 31), (-9, 16, 47), (-42, 16, 47), (-47, 92, 31), (-4, 92, 31), (-9, 72, 47), (-42, 72, 47)]
    c = nesne('kabin', V, [(1, 5, 6, 2), (0, 3, 7, 4), (4, 7, 6, 5)], [CAMK], None, False); ekle(c, g); o.append(c); kt('tavan', (-43, 14, 46.4), (-8, 74, 48.4), KAPR, g, .9)
    for x in ((-4, -9), (-47, -42)): o += [boru('dir', [(x[0], 7, 31), (x[1], 16, 47)], 1.1, KAPR, g), boru('dir', [(x[0], 92, 31), (x[1], 72, 47)], 1.1, KAPR, g), boru('dir', [(x[0], 48, 31), (x[1], 46, 47)], .8, KAPR, g)]
    for y in (24, 90):
        for x in (-51.8, -7.2): o += [silx('tek', x, x + 8, 9, 9, LASTIK, g, y=y, n=64), silx('jant', x - .2, x + 8.3, 5.6, 9, CELIK, g, y=y, n=48), silx('gob', x - .5, x + 8.6, 1.6, 9, KOYU, g, y=y)]
        o.append(silx('cam', -7.6, .6, 10.4, 9.6, KOYU, g, y=y, n=64))
    kp = [ekst('kapak', [(-42.6, 0), (-8.4, 0), (-4, -17.6), (-8, -26), (-43, -26), (-47, -17.6)], -.7, .7, KAPR, g, .5), ekst('kcam', [(-40, -2.6), (-11, -2.6), (-8, -14.6), (-43, -14.6)], -.95, -.6, CAMK, g, .1), kutu('plaka', (-33, -1.1, -23.6), (-18, -.6, -19.6), BEYAZP, g, .2)]
    PK = ebeveyn('BAGAJ', *kp); PK.location = (0, 15.6, 47.4); o.append(PK); return ebeveyn('ARABA', *o), PK
BEYAZP = mat('beyazp', (.85, .85, .83), 0, .4, .3)[0]
def yarimboru(ad, yol, ri, ro, mt, g, yon=1, n=20, kesm=None):
    """x-z düzlemindeki yol boyunca yarım boru; yon=1: y>=0 yarısı, kesit yüzü kameraya; ri=0: dolu yarım çubuk"""
    P_ = [Vector((a, 0, b)) for a, b in yol]; N = len(P_); V = []; F = []; ix = []; M = n + 1; ii = ri > 0
    for k in range(N):
        t = (P_[min(N - 1, k + 1)] - P_[max(0, k - 1)]).normalized(); nr = Vector((-t.z, 0, t.x))
        for r in ((ro, ri) if ii else (ro,)):
            for j in range(M): a = PI * j / n; V.append(P_[k] + nr * r * math.cos(a) + Vector((0, yon * r * math.sin(a), 0)))
    S_ = 2 * M if ii else M
    for k in range(N - 1):
        a, b = k * S_, (k + 1) * S_
        for j in range(n):
            F.append((a + j, a + j + 1, b + j + 1, b + j)); ix.append(0)
            if ii: F.append((a + M + j, b + M + j, b + M + j + 1, a + M + j + 1)); ix.append(0)
        if ii: F += [(a, b, b + M, a + M), (a + n, a + M + n, b + M + n, b + n)]
        else: F.append((a, b, b + n, a + n))
        ix += [1, 1] if ii else [1]
    for a in (0, (N - 1) * S_):
        if ii: F += [(a + j, a + j + 1, a + M + j + 1, a + M + j) for j in range(n)]; ix += [0] * n
        else: F.append(tuple(range(a, a + M))); ix.append(0)
    o = nesne(ad, V, F, [mt, kesm or KESIT], ix); import bmesh; bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); return ekle(o, g)
class Yol:
    """çok noktalı yol: q 0..1 -> (x, z) yay uzunluğuyla"""
    def __init__(s, P_): s.p = np.array(P_, float); s.u = np.r_[0, np.cumsum(np.hypot(*np.diff(s.p, axis=0).T))]; s.L = s.u[-1]
    def __call__(s, q): v = (q % 1.0) * s.L; return float(np.interp(v, s.u, s.p[:, 0])), float(np.interp(v, s.u, s.p[:, 1]))
def bez(a, b, c, d, n=24): return [tuple((1 - t) ** 3 * np.array(a) + 3 * (1 - t) ** 2 * t * np.array(b) + 3 * (1 - t) * t * t * np.array(c) + t ** 3 * np.array(d)) for t in np.linspace(0, 1, n)]
def isik3(g, loc, hed, boy, w, c=(1, .95, .88)):
    """yalnız bir sahne grubunda yanan alan ışığı"""
    l = bpy.data.lights.new('i3', 'AREA'); l.energy = w; l.color = c; l.size = boy; o = bpy.data.objects.new('i3', l); o.location = loc; o.rotation_euler = (Vector(hed) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return ekle(o, g)
