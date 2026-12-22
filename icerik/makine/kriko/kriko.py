"""Nasıl Yapıldı · Makinenin İçinde: Hidrolik kriko (Blender Cycles, tamamen kod). Birim: 1 = 1 cm.
python3 kriko.py <dur.json> <ilk> <son> <cikti> [genislik] [ornek]     kareler (24 fps)
python3 kriko.py <dur.json> nokta <cikti.json>                        etiket noktalarının ekran konumu
KARELER=10,50 ortamı yalnız o kareleri çizer."""
import bpy, math, json, sys, os
import numpy as np
from mathutils import Vector, noise
from bpy_extras.object_utils import world_to_camera_view as w2c
A = sys.argv[1:]; D = json.load(open(A[0])); NOKTA = A[1] == 'nokta'
RW = int(A[4]) if len(A) > 4 else 1080; SAMP = int(A[5]) if len(A) > 5 else 48
FPS = 24; T0 = np.concatenate([[0], np.cumsum(D)]); NF = int(round(T0[-1] * FPS)); PI = math.pi
# ---- gerçek ölçüler ----
RP, RR = .5, 1.5; STR = 2.; KOL = 2.5; KOLU = 40.; ORAN = (RR / RP) ** 2; Z0 = 11.5; XP = 7.; XF = 4.5; BETA = math.radians(14)
def cl(x, a=0., b=1.): return min(b, max(a, x))
def sm(a, b, x): t = cl((x - a) / (b - a)); return t * t * (3 - 2 * t)
def eo(a, b, x): t = cl((x - a) / (b - a)); return 1 - (1 - t) ** 4
def lerp(a, b, t): return a + (b - a) * t
def seg(t):
    i = min(len(D) - 1, int(np.searchsorted(T0, t + 1e-6, 'right') - 1)); return i, cl((t - T0[i]) / D[i]), t - T0[i]
# ---- durum ----
def ham(t):
    i, u, s = seg(t)
    d = dict(i=i, u=u, s=s, p=.5, kes=0, e=0., P=0., vida=0., yuk=0, sehpa=0., dus=0., kon='', h=None)
    if i == 0: d.update(p=.5 + .5 * math.cos(2 * PI * s * 1.05), yuk=1, P=1, h=2.5)
    elif i == 1: d.update(p=.5 + .5 * math.cos(2 * PI * s * .62), yuk=1, P=1, h=3.6)
    elif i == 2: d.update(p=.5, h=2.5, e=eo(.52, 1.0, u), kon='patla')
    elif i == 3: d.update(p=.5, h=2.5, e=1., kon='patla')
    elif i == 4: d.update(kes=1, p=sm(.12, .92, u), h=2.2)
    elif i == 5: d.update(kes=1, p=1 - sm(.16, .95, u), h=2.2, P=.35 * sm(.2, .5, u))
    elif i == 6: d.update(kes=1, p=1 - .8 * sm(.0, 1, u), h=2.4, P=sm(.02, .42, u))
    elif i == 7: d.update(kes=1, p=1 - ((s / 1.65) % 1.) if (s / 1.65) % 1. < .8 else .2 + .8 * sm(.8, 1, (s / 1.65) % 1.), h=2.6, P=1)
    elif i == 8: d.update(p=.5 + .5 * math.cos(2 * PI * s * .55), yuk=1, P=1, h=4)
    elif i == 9: d.update(p=1 - sm(.24, .86, u), yuk=1, P=1, h=4.2)
    elif i == 10: d.update(kes=1, p=.3, vida=sm(.1, .4, u), P=1 - sm(.18, .4, u), h=5.6)
    elif i == 11:
        d.update(p=.3, yuk=1, P=1, h=6.)
        d['dus'] = 4.2 * min(1, max(0, (u - .2) / .045) ** 2) if u < .46 else 0
        d['sehpa'] = eo(.5, .72, u) if u >= .46 else 0
        if u >= .46: d['h'] = 6.
    else: d.update(p=.5, h=2.5, e=1 - eo(.02, .62, u), kon='patla')
    return d
S = []; pi_ = -1; ac1 = ac2 = 0.
for f in range(NF):
    d = ham(f / FPS); new = d['i'] != pi_
    pr = d['p'] if new else S[-1]['p']; dp = d['p'] - pr
    d['h'] = d['h'] if new else S[-1]['hb'] + max(0, -dp) * STR / ORAN
    if d['i'] == 10: d['h'] = lerp(5.6, 2.0, sm(.24, 1, d['u']))
    d['hb'] = d['h']; d['h'] -= d['dus']
    if new: ac1 = ac2 = 0.
    ac1 += ((1. if dp > 1e-5 else 0.) - ac1) * .3; ac2 += ((1. if dp < -1e-5 else 0.) - ac2) * .3
    d['b1'], d['b2'] = ac1, ac2
    d['yol1'] = (0 if new else S[-1]['yol1']) + max(0, dp); d['yol2'] = (0 if new else S[-1]['yol2']) + max(0, -dp)
    d['it'] = ac2; pi_ = d['i']; S.append(d)

# ---- sahne ----
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = SAMP; sc.cycles.use_denoising = True
sc.cycles.denoiser = 'OPENIMAGEDENOISE'; sc.cycles.max_bounces = 3; sc.cycles.diffuse_bounces = 1; sc.cycles.glossy_bounces = 3
sc.cycles.transmission_bounces = 2; sc.cycles.use_adaptive_sampling = True; sc.cycles.adaptive_threshold = .06
sc.cycles.sample_clamp_indirect = 4; sc.cycles.caustics_reflective = False; sc.cycles.caustics_refractive = False
sc.render.use_persistent_data = True; sc.render.resolution_x = RW; sc.render.resolution_y = RW * 16 // 9
sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.compression = 15; sc.render.fps = FPS
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.view_settings.exposure = float(os.environ.get('POZ', '0'))

def mat(ad, c, met=0., ro=.4, coat=0., em=0., emc=None, bump=0., bs=8., var=0., aniso=None):
    m = bpy.data.materials.new(ad); m.use_nodes = True; nt = m.node_tree
    b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); I = b.inputs
    I['Base Color'].default_value = (*c, 1); I['Metallic'].default_value = met; I['Roughness'].default_value = ro
    I['Coat Weight'].default_value = coat; I['Coat Roughness'].default_value = .08
    m.cycles.emission_sampling = 'NONE'; I['Emission Color'].default_value = (*(emc or c), 1); I['Emission Strength'].default_value = em
    if bump or var:
        tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); n = nt.nodes.new('ShaderNodeTexNoise')
        mp.inputs['Scale'].default_value = aniso or (1, 1, 1); n.inputs['Scale'].default_value = bs; n.inputs['Detail'].default_value = 5
        nt.links.new(tc.outputs['Object'], mp.inputs[0]); nt.links.new(mp.outputs[0], n.inputs['Vector']); fac = n.outputs[0]
        if bump:
            bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = .05
            nt.links.new(fac, bp.inputs['Height']); nt.links.new(bp.outputs[0], I['Normal'])
        if var:
            r = nt.nodes.new('ShaderNodeMapRange'); r.inputs[3].default_value = max(.03, ro - var); r.inputs[4].default_value = ro + var
            nt.links.new(fac, r.inputs[0]); nt.links.new(r.outputs[0], I['Roughness'])
    return m, b
BOYA = mat('boya', (.012, .12, .36), 0, .34, .8, bump=.12, bs=14, var=.06)[0]
KESIT = mat('kesit', (.80, .78, .72), 0, .55, bump=.05, bs=30)[0]
CELIK = mat('celik', (.55, .57, .60), 1, .28, bump=.05, bs=6, var=.1, aniso=(1, 1, 14))[0]
KROM = mat('krom', (.80, .82, .85), 1, .10, bump=.01, bs=5, var=.04, aniso=(1, 1, 10))[0]
KOYU = mat('koyu', (.035, .038, .045), .2, .45, bump=.1, bs=12, var=.08)[0]
PIRINC = mat('pirinc', (.80, .50, .16), 1, .24, var=.06, bs=9)[0]
SARI = mat('sari', (.95, .46, .015), 0, .38, .5, bump=.05, bs=10, var=.05)[0]
CONTA = mat('conta', (.015, .015, .016), 0, .6)[0]
DOKUM = mat('dokum', (.16, .175, .20), .75, .42, bump=.35, bs=1.1, var=.14)[0]
BEYAZ = mat('beyaz', (.95, .60, .03), 0, .5)[0]
CIZ = mat('cizgi', (.02, .02, .02), 0, .6)[0]
AMB, KIZ = np.array([.90, .33, .012]), np.array([.80, .012, .004])
yag = [mat(f'yag{k}', tuple(AMB), 0, .12, 1, .35) for k in range(5)]   # 0 hazne 1 emme kanalı 2 pompa+basınç kanalı 3 basınç kanalı sol 4 büyük piston altı
AKIS = mat('akis', (1, .85, .45), 0, .3, 0, 5.)[0]
def yagrenk(k, P):
    c = AMB * (1 - P) + KIZ * P; b = yag[k][1].inputs
    b['Base Color'].default_value = (*c, 1); b['Emission Color'].default_value = (*c, 1); b['Emission Strength'].default_value = .35 + .18 * P

G = {}                                    # görünürlük grupları
def ekle(ob, g, sh=40):
    if ob.name not in sc.collection.objects: sc.collection.objects.link(ob)
    G.setdefault(g, []).append(ob); return ob
def nesne(ad, V, F, ms, idx=None, smooth=True):
    me = bpy.data.meshes.new(ad); me.from_pydata(V, [], F); 
    for m in ms: me.materials.append(m)
    if idx: me.polygons.foreach_set('material_index', idx)
    me.update(); o = bpy.data.objects.new(ad, me)
    if smooth: me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(35))
    return o
def pah(pts, r=.06, n=3):                  # profil köşelerini yuvarla
    out = []; N = len(pts)
    for k in range(N):
        p0, p, p1 = (Vector(pts[(k + j) % N]) for j in (-1, 0, 1)); a, b = p0 - p, p1 - p
        q = min(r, a.length * .45, b.length * .45); s, e = p + a.normalized() * q, p + b.normalized() * q
        for j in range(n + 1):
            t = j / n; out.append(tuple(s * (1 - t) ** 2 + p * 2 * t * (1 - t) + e * t * t))
    return out
def torna(ad, prof, mt, g, yarim=False, kesm=None, r=.06, n=96, yatay=False):
    """(yarıçap, z) kapalı profili döndürür; yarim=True: y>=0 yarısı + kesit yüzü"""
    pr = pah(prof, r) if r else prof; pr = [(max(a, .0005), z) for a, z in pr]; M = len(pr); K = n // 2 if yarim else n
    V = []; F = []; ix = []
    for k in range(K + (1 if yarim else 0)):
        a = PI * k / K if yarim else 2 * PI * k / K; c, s = math.cos(a), math.sin(a)
        V += [(q * c, q * s, z) for q, z in pr]
    R = K + 1 if yarim else K
    for k in range(K):
        k2 = (k + 1) % R
        for j in range(M):
            j2 = (j + 1) % M; F.append((k * M + j, k2 * M + j, k2 * M + j2, k * M + j2)); ix.append(0)
    if yarim: F += [tuple(range(M))[::-1], tuple(K * M + j for j in range(M))]; ix += [1, 1]
    o = nesne(ad, V, F, [mt, kesm or KESIT], ix); return ekle(o, g)
def kutu(ad, a, b, mt, g, bev=.2):
    x0, y0, z0 = a; x1, y1, z1 = b
    V = [(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]
    F = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    o = nesne(ad, V, F, [mt], None, False); ekle(o, g)
    if bev:
        m = o.modifiers.new('b', 'BEVEL'); m.width = bev; m.segments = 4; m.limit_method = 'ANGLE'
        o.data.shade_smooth(); m.harden_normals = True
    return o
def silx(ad, x0, x1, r, z, mt, g, x=None, y=0, eks='X', n=48):
    bpy.ops.mesh.primitive_cylinder_add(vertices=n, radius=r, depth=1)
    o = bpy.context.object; o.name = ad; me = o.data
    L = x1 - x0; c = (x0 + x1) / 2
    for v in me.vertices:
        a, b, k = v.co
        v.co = {'X': (c + k * L, y + a, z + b), 'Z': ((x or 0) + a, y + b, c + k * L), 'Y': ((x or 0) + a, c + k * L, z + b)}[eks]
    me.materials.append(mt); me.update(); me.shade_smooth(); me.set_sharp_from_angle(angle=.6)
    if eks != 'Z':  # yön tersini düzelt
        import bmesh; bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    if g: sc.collection.objects.unlink(o) if o.name in sc.collection.objects else None; ekle(o, g)
    return o
def kure(ad, r, mt, g, n=32):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=n, ring_count=n // 2, radius=r); o = bpy.context.object; o.name = ad
    o.data.materials.append(mt); o.data.shade_smooth(); G.setdefault(g, []).append(o); return o

# --- gövde (taban) + kanallar ---
ZB = 3.6; ZE, ZL = 2.6, 1.0
delik = [silx('d1', 2.7, 7.0, .22, ZE, CELIK, None), silx('d2', 4.3, 5.5, .45, ZE, CELIK, None), silx('d3', 2.7 - .0, 2.7, .1, 0, CELIK, None)]
bpy.data.objects.remove(delik.pop())
delik += [silx('d4', ZE - .18, 6, .22, 0, CELIK, None, x=2.7, eks='Z'), silx('d5', ZL - .2, 6, .24, 0, CELIK, None, x=XP, eks='Z'),
          silx('d6', 0, XP, .22, ZL, CELIK, None), silx('d7', 3.0, 4.2, .45, ZL, CELIK, None), silx('d8', ZL - .2, 6, .24, 0, CELIK, None, x=0, eks='Z'),
          silx('d9', -1.7, .1, .22, ZL, CELIK, None), silx('d10', -7, -1.7, .47, ZL, CELIK, None), silx('d11', ZL, 6, .22, 0, CELIK, None, x=-2.4, eks='Z')]
for o in delik: o.hide_render = True
P = {}   # parça adı -> nesneler (patlatma)
def par(ad, *os_): P.setdefault(ad, []).extend(os_)
def taban(ad, yarim, g):
    o = kutu(ad, (-5, -4.3, 0), (9.4, 4.3, ZB), BOYA, g, .55)
    if not yarim:
        for x_, r_ in ((2.7, .22), (XP, .5), (0, 1.5), (-2.4, .22)): par('taban', silx('delik', ZB - .1, ZB + .012, r_, 0, CONTA, g, x=x_, eks='Z'))
        return o
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data = me
    if yarim:
        k = kutu('kes', (-20, -20, -20), (20, 0, 20), KESIT, 'gecici', 0); k.hide_render = True
        m = o.modifiers.new('k', 'BOOLEAN'); m.object = k; m.operation = 'DIFFERENCE'; m.solver = 'EXACT'
    for q in delik:
        m = o.modifiers.new(q.name, 'BOOLEAN'); m.object = q; m.operation = 'DIFFERENCE'; m.solver = 'EXACT'
    dg = bpy.context.evaluated_depsgraph_get(); dg.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data = me
    me.materials.clear(); [me.materials.append(x) for x in (BOYA, KESIT, CELIK)]
    for p in me.polygons:
        c = p.center; ic = abs(c.y) < .5 and .5 < c.z < ZB - .02 and -5 < c.x < 9
        p.material_index = 1 if (yarim and abs(c.y) < 1e-3 and p.normal.y < -.99) else (2 if ic else 0)
    me.shade_smooth(); me.set_sharp_from_angle(angle=.6); return o
for y, g in ((False, 'tam'), (True, 'kesit')):
    par('taban', taban('taban' + g, y, g))
    par('silindir', torna('silindir' + g, [(1.5, ZB), (2., ZB), (2., 15.8), (1.5, 15.8)], CELIK, g, y))
    par('hazne', torna('hazne' + g, [(3.3, ZB), (3.65, ZB), (3.65, 15.6), (3.3, 15.6)], BOYA, g, y))
    par('kapak', torna('kapak' + g, [(1.52, 15.6), (3.95, 15.6), (3.95, 16.7), (3.3, 17.4), (2.1, 17.4), (2.1, 17.9), (1.52, 17.9)], KOYU, g, y, r=.12))
    pc = torna('pompasil' + g, [(.5, ZB), (1.25, ZB), (1.25, 8.4), (.5, 8.4)], CELIK, g, y); pc.location.x = XP; par('pompasil', pc)
    gn = torna('rakor' + g, [(.5, 8.4), (1.45, 8.4), (1.45, 9.2), (.5, 9.2)], PIRINC, g, y, n=6 * 16); gn.location.x = XP; par('pompasil', gn)
    fl = torna('flans' + g, [(1.25, ZB), (1.75, ZB), (1.75, ZB + .5), (1.25, ZB + .5)], KOYU, g, y); fl.location.x = XP; par('pompasil', fl)
# hareketli parçalar (hep bütün)
RAM = torna('ram', [(0, 0), (1.48, 0), (1.48, .35), (1.36, .38), (1.36, .72), (1.48, .75), (1.48, 1.1), (1.36, 1.13), (1.36, 1.4), (1.48, 1.43), (1.48, 15), (.0, 15)], KROM, 'hep', r=.02)
CN1 = torna('conta1', [(1.3, .4), (1.5, .4), (1.5, .7), (1.3, .7)], CONTA, 'hep', r=.08); CN2 = torna('conta2', [(1.3, 1.15), (1.5, 1.15), (1.5, 1.38), (1.3, 1.38)], CONTA, 'hep', r=.08)
TAC = torna('tac', [(0, 14.9), (1.0, 14.9), (1.75, 15.3), (1.75, 15.9), (1.4, 15.9), (1.4, 15.75), (0, 15.75)], CELIK, 'hep')
for k in range(12):
    q = kutu(f'dis{k}', (1.05, -.09, 15.75), (1.6, .09, 15.98), CELIK, 'hep', .03); q.rotation_euler.z = k * PI / 6; par('ram', q)
CETVEL = []
for k in range(80):
    w = .035 if k % 10 else .06; z = 9.4 + k * .1
    a = .28 if k % 10 == 0 else (.2 if k % 5 == 0 else .13)
    V = [(1.4835 * math.cos(-PI / 2 + t), 1.4835 * math.sin(-PI / 2 + t), z + q) for q in (-w / 2, w / 2) for t in np.linspace(-a, a, 9)]
    CETVEL.append(ekle(nesne(f'cet{k}', V, [(j, j + 1, j + 10, j + 9) for j in range(8)], [CIZ], None, False), 'cetvel'))
par('ram', RAM, CN1, CN2, TAC, *CETVEL)
PP = torna('ppiston', [(0, 0), (.48, 0), (.48, .25), (.42, .27), (.42, .5), (.48, .52), (.48, 6.0), (.62, 6.05), (.62, 6.95), (0, 6.95)], KROM, 'hep', r=.02); PCN = torna('pconta', [(.38, .28), (.5, .28), (.5, .49), (.38, .49)], CONTA, 'hep', r=.05)
PIM = silx('pim', -.95, .95, .22, 6.5, CELIK, 'hep', x=0, eks='Y'); par('ppiston', PP, PCN, PIM)
# kol: pivot orijinde
KP = []
for s in (-1, 1):
    y0, y1 = (.66, .9) if s > 0 else (-.9, -.66)
    out = pah([(-.6, -.6), (4.0, -.55), (5.2, -.2), (5.2, 1.1), (4.0, .75), (-.6, .6)], .35, 5); n = len(out)
    V = [(x, y0, z) for x, z in out] + [(x, y1, z) for x, z in out]
    F = [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(j, j + n, (j + 1) % n + n, (j + 1) % n) for j in range(n)]
    o = nesne(f'cene{s}', V, F, [KOYU]); m = o.modifiers.new('b', 'BEVEL'); m.width = .05; m.segments = 2; KP.append(ekle(o, 'hep'))
def tup(ad, r, L, mt, g, x0=4.2, z0=.33): 
    o = torna(ad, [(0, 0), (r, 0), (r, L), (0, L)], mt, g, r=.1, n=48); o.rotation_euler = (0, PI / 2 - BETA, 0); o.location = (x0, 0, z0); return o
KT = [tup('soket', .95, 6.5, KOYU, 'hep'), tup('sap', .62, 36.2, CELIK, 'hep')]
g_ = tup('tutma', .95, 11, SARI, 'hep'); g_.location = (4.2 + 25.5 * math.cos(BETA), 0, .33 + 25.5 * math.sin(BETA)); KT.append(g_)
for k in range(9):
    q = tup(f'halka{k}', 1.0, .35, CONTA, 'hep'); a = 26.6 + k * 1.05; q.location = (4.2 + a * math.cos(BETA), 0, .33 + a * math.sin(BETA)); KT.append(q)
KPIM = silx('kpim', -1.15, 1.15, .27, 0, PIRINC, 'hep', x=0, eks='Y')
KOLG = bpy.data.objects.new('kolg', None); sc.collection.objects.link(KOLG)
for o in KP + KT + [KPIM]: o.parent = KOLG
DIR = [kutu('direk', (XF - .34, -.6, ZB), (XF + .34, .6, Z0 + .55), KOYU, 'hep', .12)]; par('direk', *DIR)
# vida (geri dönüş valfi)
VD = torna('vida', [(0, 0), (.24, .5), (.42, .75), (.42, 5.6), (.62, 5.7), (.62, 6.6), (0, 6.6)], PIRINC, 'hep', r=.02, n=48); VD.rotation_euler = (0, -PI / 2, 0)
VK = silx('vidakol', -1.4, 1.4, .16, 6.2, CELIK, 'hep', x=0, eks='Y'); VK.parent = VD
# bilyeler + yaylar
B1 = kure('b1', .36, KROM, 'bilye'); B2 = kure('b2', .36, KROM, 'bilye')
def yay(ad):
    c = bpy.data.curves.new(ad, 'CURVE'); c.dimensions = '3D'; c.bevel_depth = .035; c.bevel_resolution = 3; s = c.splines.new('POLY'); s.points.add(80)
    for k in range(81): a = k / 80 * 5 * 2 * PI; s.points[k].co = (k / 80, .24 * math.cos(a), .24 * math.sin(a), 1)
    o = bpy.data.objects.new(ad, c); c.materials.append(CELIK); return ekle(o, 'kesit')
Y1, Y2 = yay('y1'), yay('y2')
# yağ hacimleri (yarım, y>=0.015)
def yv(ad, r0, r1, k, x=0.):
    o = torna(ad, [(r0, 0), (r1, 0), (r1, 1), (r0, 1)], yag[k][0], 'kesit', True, yag[k][0], r=0, n=64); o.location = (x, .015, 0); return o
YH = yv('yhazne', 2.0, 3.3, 0); YR = yv('yram', 0, 1.5, 4); YPM = yv('ypompa', 0, .5, 2, XP)
def yk(ad, x0, x1, r, z, k, eks='X', x=0):
    pr = [(0, 0), (r, 0), (r, x1 - x0), (0, x1 - x0)]; o = torna(ad, pr, yag[k][0], 'kesit', True, yag[k][0], r=0, n=48)
    if eks == 'X': o.rotation_euler = (0, PI / 2, 0); o.location = (x0, .02, z)
    else: o.location = (x, .025, x0)
    return o
yk('k1', ZE - .18, ZB + .05, .21, 0, 1, 'Z', 2.7); yk('k2', 2.5, 4.3, .21, ZE, 1); yk('k2b', 5.5, 7, .21, ZE, 2); yk('k3', 4.3, 5.5, .44, ZE, 2)
yk('k4', ZL - .2, ZB + .05, .23, 0, 2, 'Z', XP); yk('k5', 4.2, 7, .21, ZL, 2); yk('k6', 3.0, 4.2, .44, ZL, 3); yk('k7', -1.5, 3.0, .21, ZL, 3)
yk('k8', ZL - .2, ZB + .05, .23, 0, 3, 'Z', 0); yk('k9', ZL, ZB + .05, .21, 0, 0, 'Z', -2.4); yk('k10', -3.0, -1.7, .45, ZL, 0)
# akış tanecikleri
NT = 26; TN = [kure(f'a{k}', .085, AKIS, 'akis', 12) for k in range(NT)]
def yolda(yol, q):
    L = [math.dist(yol[k], yol[k + 1]) for k in range(len(yol) - 1)]; q = (q % 1.) * sum(L)
    for k, l in enumerate(L):
        if q <= l: a = q / l; return tuple(lerp(yol[k][j], yol[k + 1][j], a) for j in (0, 1))
        q -= l
    return yol[-1]
# --- yük, ayak, guide kolonlar ---
YUK = []
PED = [torna('ped', [(0, 0), (3.6, 0), (3.6, 1.2), (2.6, 1.6), (2.6, 13.4), (4.6, 13.8), (4.6, 15), (0, 15)], CELIK, 'yuk', r=.12), torna('pedh', [(2.6, 6.2), (2.68, 6.2), (2.68, 8.8), (2.6, 8.8)], SARI, 'yuk', r=.03)]
BLK = kutu('blok', (-31.5, -31.5, 15), (31.5, 31.5, 78), DOKUM, 'yuk', 1.6)
def yazi(t, size, loc, g, mt, font='M900.ttf', ex=.12, off=.0):
    c = bpy.data.curves.new(t, 'FONT'); c.body = t; c.size = size; c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.extrude = ex; c.offset = off * size
    fp = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'font', font)
    if os.path.exists(fp): c.font = bpy.data.fonts.load(fp)
    c.materials.append(mt); o = bpy.data.objects.new(t, c); o.location = loc; o.rotation_euler = (PI / 2, 0, 0); return ekle(o, g)
Y_ = [yazi('2 TON', 13, (4, -31.55, 41), 'yuk', BEYAZ), yazi('ÇELİK BLOK', 4.6, (4, -31.55, 31.5), 'yuk', BEYAZ)]
for s in (-1, 1): Y_.append(kutu(f'serit{s}', (-26, -31.62, 24 if s < 0 else 53), (26, -31.4, 25.5 if s < 0 else 54.5), BEYAZ, 'yuk', 0))
YUK = PED + [BLK] + Y_
for sx in (-1, 1):
    k = kutu(f'kolon{sx}', (sx * 38 - 4, 14, 0), (sx * 38 + 4, 22, 150), KOYU, 'yuk', .5)
    kutu(f'kolont{sx}', (sx * 38 - 7, 11, 0), (sx * 38 + 7, 25, 1.5), KOYU, 'yuk', .3)
    r = silx(f'ruloo{sx}', 14, 22, 2.4, 28, SARI, 'yuk', x=sx * 33.4, eks='Y'); YUK.append(r)
# sehpa
SH = []
for sx in (-1, 1):
    e = bpy.data.objects.new(f'sehpa{sx}', None); sc.collection.objects.link(e); L = []
    for ax, ay in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        a, b = Vector((ax * 6.5, ay * 6.5, .6)), Vector((ax * 2, ay * 2, 24)); d = b - a
        q = torna('ayak', [(0, 0), (.8, 0), (.8, d.length), (0, d.length)], SARI, 'sehpa', n=24); q.location = a; q.rotation_mode = 'QUATERNION'; q.rotation_quaternion = d.to_track_quat('Z', 'Y'); L.append(q)
    L.append(kutu('st', (-7.5, -7.5, 0), (7.5, 7.5, .9), SARI, 'sehpa', .3)); L.append(kutu('su', (-2.8, -2.8, 22.5), (2.8, 2.8, 26), SARI, 'sehpa', .3))
    L.append(kutu('sm', (-1.4, -1.4, 24), (1.4, 1.4, 34.0), CELIK, 'sehpa', .2)); L.append(kutu('sb', (-3.6, -2.2, 33.6), (3.6, 2.2, 35.5), CELIK, 'sehpa', .35))
    for q in L: q.parent = e
    SH.append((sx, e))
# --- ortam ---
ZEM = mat('zemin', (.052, .060, .075), 0, .42, bump=.25, bs=.35, var=.16)[0]; DUV = mat('duvar', (.030, .045, .075), 0, .6, bump=.05, bs=.3)[0]
kutu('zemin', (-400, -400, -4), (400, 200, 0), ZEM, 'ortam', 0)
for k in range(-6, 7): kutu(f'panel{k}', (k * 34 - 16.4, 88, 0), (k * 34 + 16.4, 92, 300), DUV, 'ortam', .8)
kutu('bant', (-260, 87.6, 26), (260, 88.1, 34), SARI, 'ortam', .1)
kutu('cizgi1', (-400, 40, .0), (400, 45, .06), SARI, 'ortam', 0)
def isik(ad, loc, hed, boy, w, c, sek=None):
    l = bpy.data.lights.new(ad, 'AREA'); l.energy = w; l.color = c; l.size = boy
    if sek: l.shape = 'RECTANGLE'; l.size_y = sek
    o = bpy.data.objects.new(ad, l); o.location = loc; o.rotation_euler = (Vector(hed) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); sc.collection.objects.link(o); return o
isik('ana', (-48, -62, 62), (0, 0, 14), 42, 42000, (1, .93, .84)); isik('dolgu', (62, -58, 26), (0, 0, 16), 40, 13000, (.70, .84, 1))
isik('kontur', (46, 48, 44), (0, 0, 14), 12, 34000, (.62, .80, 1), 60); isik('kontur2', (-50, 42, 30), (0, 0, 12), 10, 20000, (1, .72, .42), 60)
isik('duv', (0, 60, 130), (0, 90, 20), 120, 50000, (.45, .62, 1), 20); isik('ust', (0, -85, 120), (0, -10, 45), 60, 60000, (1, .97, .93))
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (.10, .13, .19, 1); bg.inputs[1].default_value = .5
cam = bpy.data.objects.new('kam', bpy.data.cameras.new('kam')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.clip_start = .5; cam.data.clip_end = 2000
cam.data.sensor_fit = 'VERTICAL'; cam.data.sensor_height = 36
# ---- kamera: (bölüm, u0, u1, konum0, hedef0, konum1, hedef1, dikey görüş açısı0, 1, diyafram)
KAM = [
 (0, 0, .5, (24, -122, 20), (5, 0, 32), (20, -62, 13), (4, 0, 17), 51, 50, 6), (0, .5, 1, (17, -34, 26), (3, 0, 9), (8, -30, 21), (2, 0, 9.5), 50, 48, 5),
 (1, 0, 1, (58, -40, 30), (22, 0, 14), (50, -48, 27), (20.5, 0, 13), 46, 46, 5),
 (2, 0, .5, (18, -40, 22), (3, 0, 7.5), (10, -30, 17), (2.5, 0, 6.5), 45, 47, 5), (2, .5, 1, (26, -66, 34), (4, 0, 18), (24, -92, 36), (3.5, 0, 20), 46, 43, 9),
 (3, 0, 1, (24, -92, 36), (3.5, 0, 20), (-14, -95, 32), (3.5, 0, 20), 43, 42, 9),
 (4, 0, 1, (6.5, -31, 9), (5.0, 0, 6.0), (5.6, -21.5, 5.6), (4.9, 0, 4.1), 40, 40, 8),
 (5, 0, 1, (6.6, -22, 6), (5.4, 0, 4.1), (2.2, -24, 5), (2.2, 0, 3.6), 40, 40, 8),
 (6, 0, 1, (0, -27, 5.5), (1.2, 0, 1.3), (7, -46, 13), (2.8, 0, 5.2), 42, 42, 8),
 (7, 0, 1, (3.6, -38, 5), (3.4, 0, 3.6), (3.2, -34, 4), (3.4, 0, 2.6), 40, 40, 8),
 (8, 0, 1, (32, -122, 34), (12, 0, 31), (16, -128, 30), (12, 0, 31), 50, 50, 9),
 (9, 0, 1, (3.5, -17, 21.5), (.9, 0, 18.6), (2, -14, 20.6), (.5, 0, 19.0), 40, 38, 5),
 (10, 0, 1, (-9, -25, 6), (-1.6, 0, 4.0), (-3, -36, 10), (-.2, 0, 6.5), 40, 42, 8),
 (11, 0, .46, (-24, -60, 11), (0, 0, 17), (-20, -56, 10), (0, 0, 16.5), 50, 50, 6), (11, .46, 1, (30, -100, 26), (0, 0, 24), (-22, -104, 24), (0, 0, 24), 48, 48, 9),
 (12, 0, 1, (30, -84, 34), (4, 0, 19), (15, -45, 20), (4.5, 0, 8.4), 48, 47, 8)]
GRY = {}
def grup(ad, v):
    if GRY.get(ad) == v: return
    GRY[ad] = v
    for o in G.get(ad, []): o.hide_render = not v; o.hide_viewport = False
for ad in ('hep', 'bilye', 'ortam'): grup(ad, True)
grup('gecici', False)
PAT = {'taban': (0, 0, 0), 'silindir': (0, 0, 7), 'ram': (0, 0, 17.5), 'hazne': (-10.5, 0, 9), 'kapak': (0, 0, 32), 'pompasil': (4.2, 0, 7), 'ppiston': (4.2, 0, 14.5), 'direk': (.9, 0, 6.2)}
ANK = {}
def kur(f):
    d = S[f]; i, u, e = d['i'], d['u'], d['e']; h, p = d['h'], d['p']
    grup('kesit', d['kes'] == 1); grup('tam', d['kes'] == 0); grup('yuk', d['yuk'] == 1); grup('sehpa', d['sehpa'] > 0); grup('cetvel', i == 9)
    grup('bilye', d['kes'] == 1 or e > .02)
    def of(ad, z=0., x=0.):
        a = PAT[ad]; return Vector((a[0] * e + x, a[1] * e, a[2] * e + z))
    zr = ZB + .15 + h; zp = 4.0 + STR * p
    for ad in ('taban', 'silindir', 'hazne', 'kapak', 'direk'):
        for o in P[ad]: o.location = of(ad)
    for o in P['pompasil']: o.location = of('pompasil', 0, XP)
    for o in P['ram']: o.location = of('ram', zr)
    for o in P['ppiston']: o.location = of('ppiston', zp, XP)
    th = math.atan2(zp + 6.5 - Z0, KOL); KOLG.location = Vector((XF, 0, Z0)) + Vector((4.4, 0, 21)) * e; KOLG.rotation_euler = (0, -th * (1 - e) - .10 * e, 0)
    VD.location = (-1.45 - 1.5 * d['vida'] - 6 * e, 0, ZL); VD.rotation_euler = (0, -PI / 2, 0); VK.rotation_euler = (0, 0, d['vida'] * 5)
    x1, x2 = 4.585 + .42 * d['b1'], 3.915 - .42 * d['b2']
    B1.location = (lerp(x1, 5.6, e), -7.5 * e, ZE + e * 2.4); B2.location = (lerp(x2, 2.6, e), -7.5 * e, ZL + e * 4.0)
    s_ = 1 + 1.1 * e; B1.scale = B2.scale = (s_,) * 3
    Y1.location = (x1 + .3, .05, ZE); Y1.scale = (5.5 - x1 - .3, 1, 1); Y2.location = (3.0, .05, ZL); Y2.scale = (x2 - .3 - 3.0, 1, 1)
    if d['kes']:
        lv = 13.6 - .327 * h; YH.location.z = ZB; YH.scale.z = lv - ZB; YR.location.z = ZB; YR.scale.z = zr - ZB
        YPM.location.z = ZB; YPM.scale.z = zp - ZB
        Pq = d['P']; it = d['it'] if i not in (6, 7) else max(d['it'], 0)
        yagrenk(0, 0); yagrenk(1, 0); yagrenk(2, Pq * it); yagrenk(3, Pq); yagrenk(4, Pq)
        ann, up = [(2.7, 6.4), (2.7, ZE), (XP, ZE), (XP, max(zp - .1, ZE + .1))], [(XP, max(zp - .1, 1.2)), (XP, ZL), (0, ZL), (0, zr - .1)]
        don = [(0, zr - .1), (0, ZL), (-2.4, ZL), (-2.4, 8.)]
        if i == 10: yol, q, ac = don, d['s'] * .55, d['vida'] > .45
        elif d['b1'] > d['b2']: yol, q, ac = ann, d['yol1'] * 1.6, d['b1'] > .1
        else: yol, q, ac = up, d['yol2'] * 1.5, d['b2'] > .1
        grup('akis', ac)
        if ac:
            for k, o in enumerate(TN): x, z = yolda(yol, q + k / NT); o.location = (x, -.10 - .02 * (k % 3), z + .05 * math.sin(k * 2.4))
    else: grup('akis', False)
    if d['yuk']:
        zt = zr + 15.9
        if d['sehpa'] > 0: zt = zr + 15.9
        for o in YUK: o.location.z = zt if o not in Y_ else (zt - 0) + {0: 41, 1: 31.5}.get(Y_.index(o), 0)
        for sx, e_ in SH:
            q = d['sehpa']; e_.location = (sx * lerp(75, 21.5, q), lerp(-22, -10, q), 0); e_.scale = (1, 1, (zt + 15) / 35.5)
    # kamera
    K = next(k for k in KAM if k[0] == i and u <= k[2] + 1e-9)
    a = (u - K[1]) / (K[2] - K[1]); a = a * a * (3 - 2 * a) * .75 + a * .25
    pos = Vector(K[3]).lerp(Vector(K[5]), a); hed = Vector(K[4]).lerp(Vector(K[6]), a)
    if d['dus'] >= 4.19: q = d['s'] - D[11] * .245; k_ = .9 * math.exp(-q * 7); pos += Vector((math.sin(q * 70), 0, math.cos(q * 83))) * k_; hed += Vector((0, 0, math.sin(q * 77))) * k_
    cam.location = pos; cam.rotation_euler = (hed - pos).to_track_quat('-Z', 'Y').to_euler(); cam.data.angle = math.radians(lerp(K[7], K[8], a))
    cam.data.dof.use_dof = True; cam.data.dof.focus_distance = (hed - pos).length * (.94 if d['yuk'] == 0 else .97); cam.data.dof.aperture_fstop = K[9] * .16
    ANK.clear(); O = lambda x, z, y=0: (x, y, z)
    ANK.update(ram=O(0, zr + 12 + PAT['ram'][2] * e, -1.5), ramalt=O(0, zr + PAT['ram'][2] * e), ppiston=O(XP + 4.2 * e, zp + 3 + 14.5 * e, -.5), ppalt=O(XP, zp), b1=tuple(B1.location), b2=tuple(B2.location),
        hazne=O(-10.5 * e - 2.6, 10 + 9 * e, -2.4), yag=O(-2.65, 9.5), yagram=O(0, (ZB + zr) / 2), kapak=O(0, 16.6 + 32 * e, -3.9), silindir=O(0, 9 + 7 * e, -2), taban=O(-3, 1.8, -4.3), kol=O(XF + 24, Z0 + 0), 
        tut=tuple(KOLG.matrix_world @ Vector((4.2 + 31 * math.cos(BETA), 0, .33 + 31 * math.sin(BETA)))), pivot=O(XF, Z0, -1.1), pim=O(XP, zp + 6.5, -.9), vida=O(-6.4 - 1.5 * d['vida'], ZL, -.6), vidauc=O(-1.6 - 1.5 * d['vida'], ZL),
        yukalt=O(0, zr + 15.9 + 15, -31.5), tac=O(1.6, zr + 15.5, -.6), sehpa=O(SH[1][1].location.x, 20, SH[1][1].location.y - 5), kapust=O(1.52, 17.9, -.4))
    return d
if NOKTA:
    R = []
    for f in range(NF):
        d = kur(f); bpy.context.view_layer.update(); d = kur(f); q = {}
        for k, v in ANK.items(): c = w2c(sc, cam, Vector(v)); q[k] = [round(c.x * 1080, 1), round((1 - c.y) * 1920, 1)]
        R.append(dict(i=d['i'], u=round(d['u'], 4), s=round(d['s'], 3), p=round(d['p'], 4), h=round(d['h'], 4), P=round(d['P'], 3), v=round(d['vida'], 3), e=round(d['e'], 3), dus=round(d['dus'], 3), b1=round(d['b1'], 2), b2=round(d['b2'], 2), a=q))
    json.dump(dict(D=D, fps=FPS, K=R), open(A[2], 'w')); print('NOT: nokta', NF); sys.exit()
F0, F1, OUT = int(A[1]), int(A[2]), A[3]; os.makedirs(OUT, exist_ok=True)
KL = [int(x) for x in os.environ['KARELER'].split(',')] if os.environ.get('KARELER') else range(F0, min(F1, NF) + 1)
import time
for f in KL:
    t = time.time(); kur(f - 1); sc.cycles.seed = f; sc.render.filepath = f'{OUT}/f_{f:05d}.png'; bpy.ops.render.render(write_still=True); print('NOT: kare', f, round(time.time() - t, 1), flush=True)
