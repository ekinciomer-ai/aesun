# Kil (hamur) görünüşlü 3B karakter ve dükkân kiti, Blender/bpy. Tamamı kodla, özgün tasarım.
import bpy, math, random
from mathutils import Vector as V, Euler
D = bpy.data; C = bpy.context; PI = math.pi
def sifirla():
    bpy.ops.wm.read_factory_settings(use_empty=True)
def renk(h, k=1): h = h.lstrip('#'); return tuple(((int(h[i:i + 2], 16) / 255) ** 2.2) * k for i in (0, 2, 4)) + (1,)
_m = {}
def mat(h, tur='kil', puruz=.62):
    a = f'{h}{tur}{puruz}'
    if a in _m: return _m[a]
    m = D.materials.new(a); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links; b = N['Principled BSDF']; b.inputs['Base Color'].default_value = renk(h); b.inputs['Roughness'].default_value = puruz
    if tur in ('kil', 'ten', 'kumas', 'ahsap'):
        tc = N.new('ShaderNodeTexCoord'); n1 = N.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value = 3.2; n1.inputs['Detail'].default_value = 3; mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; c = renk(h); mx.inputs[6].default_value = tuple(x * .80 for x in c[:3]) + (1,) if tur != 'ten' else tuple(x * .93 for x in c[:3]) + (1,); mx.inputs[7].default_value = tuple(min(1, x * 1.14) for x in c[:3]) + (1,)
        L.new(tc.outputs['Object'], n1.inputs['Vector']); L.new(n1.outputs['Fac'], mx.inputs[0]); L.new(mx.outputs[2], b.inputs['Base Color'])
        # parmak izi: eğri çizgiler + yumuşak ezikler
        w = N.new('ShaderNodeTexWave'); w.inputs['Scale'].default_value = 9 if tur != 'ahsap' else 2.4; w.inputs['Distortion'].default_value = 7; w.inputs['Detail'].default_value = 1.5; n2 = N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = 7; ad = N.new('ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; ad.inputs[1].default_value = {'kil': .05, 'ten': .02, 'kumas': .07, 'ahsap': .5}[tur]
        bu = N.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = .30 if tur != 'ten' else .16; bu.inputs['Distance'].default_value = .05; L.new(tc.outputs['Object'], w.inputs['Vector']); L.new(tc.outputs['Object'], n2.inputs['Vector']); L.new(w.outputs['Fac'], ad.inputs[0]); L.new(n2.outputs['Fac'], ad.inputs[2]); L.new(ad.outputs[0], bu.inputs['Height']); L.new(bu.outputs['Normal'], b.inputs['Normal'])
        if tur == 'ten': b.inputs['Subsurface Weight'].default_value = .18; b.inputs['Subsurface Radius'].default_value = (.12, .05, .03); b.inputs['Roughness'].default_value = .5
        if tur == 'ahsap': n1.inputs['Scale'].default_value = 1.4
    if tur == 'metal': b.inputs['Metallic'].default_value = 1; b.inputs['Roughness'].default_value = .32
    if tur == 'goz': b.inputs['Roughness'].default_value = .08; b.inputs['Coat Weight'].default_value = 1
    if tur == 'isik': b.inputs['Emission Color'].default_value = renk(h); b.inputs['Emission Strength'].default_value = puruz
    if tur == 'cam': b.inputs['Transmission Weight'].default_value = 1; b.inputs['Roughness'].default_value = .03; b.inputs['IOR'].default_value = 1.12
    _m[a] = m; return m
def _bag(o, u):
    if u: o.parent = u
    return o
def yum(o):
    for p in o.data.polygons: p.use_smooth = True
    return o
def top(p, r, m=None, u=None, d=(0, 0, 0), seg=32):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, location=p, rotation=d); o = C.object; o.scale = r if hasattr(r, '__len__') else (r,) * 3
    if m: o.data.materials.append(m)
    return _bag(yum(o), u)
def kutu(p, s, m, u=None, d=(0, 0, 0), yv=.03):
    bpy.ops.mesh.primitive_cube_add(size=1, location=p, rotation=d); o = C.object; o.scale = s; bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); b = o.modifiers.new('b', 'BEVEL'); b.width = min(yv, min(s) * .45); b.segments = 3; o.data.materials.append(m); return _bag(yum(o), u)
def silindir(p, r, h, m, u=None, d=(0, 0, 0), yv=.02, r2=None):
    bpy.ops.mesh.primitive_cone_add(vertices=40, radius1=r, radius2=r if r2 is None else r2, depth=h, location=p, rotation=d); o = C.object; b = o.modifiers.new('b', 'BEVEL'); b.width = yv; b.segments = 3; b.limit_method = 'ANGLE'; b.angle_limit = .7; o.data.materials.append(m); return _bag(yum(o), u)
def halka(p, R, r, m, u=None, d=(0, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(location=p, major_radius=R, minor_radius=r, rotation=d, major_segments=40, minor_segments=14); o = C.object; o.data.materials.append(m); return _bag(yum(o), u)
def sosis(P, m, u=None, kap=True):   # P: [(x,y,z,yarıçap)...]
    c = D.curves.new('s', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = 1; c.bevel_resolution = 6; c.use_fill_caps = True; c.resolution_u = 10; s = c.splines.new('BEZIER'); s.bezier_points.add(len(P) - 1)
    for b, (x, y, z, r) in zip(s.bezier_points, P): b.co = (x, y, z); b.radius = r; b.handle_left_type = b.handle_right_type = 'AUTO'
    o = D.objects.new('s', c); C.collection.objects.link(o); c.materials.append(m); _bag(o, u)
    if kap:
        for q in (P[0], P[-1]): top(q[:3], q[3], m, u, seg=20)
    return o
def birles(L, m, vx=.03, puru=8, u=None):   # parçaları tek hamur kütlesine çevirir
    bpy.ops.object.select_all(action='DESELECT')
    for o in L: o.select_set(True)
    C.view_layer.objects.active = L[0]; bpy.ops.object.convert(target='MESH'); bpy.ops.object.join(); o = C.object; bpy.ops.object.transform_apply(location=True, rotation=True, scale=True); r = o.modifiers.new('r', 'REMESH'); r.mode = 'VOXEL'; r.voxel_size = vx; s = o.modifiers.new('s', 'SMOOTH'); s.iterations = puru; s.factor = .6; bpy.ops.object.convert(target='MESH'); o = C.object; o.data.materials.clear(); o.data.materials.append(m); return _bag(yum(o), u)
def bos(p, u=None, d=(0, 0, 0)): o = D.objects.new('b', None); C.collection.objects.link(o); o.location = p; o.rotation_euler = d; return _bag(o, u)
def yazi(t, p, b, m, u=None, d=(PI / 2, 0, 0), font=None):
    c = D.curves.new('y', 'FONT'); c.body = t; c.size = b; c.extrude = .012; c.bevel_depth = .006; c.align_x = 'CENTER'; c.align_y = 'CENTER'
    if font: c.font = D.fonts.load(font, check_existing=True)
    o = D.objects.new('y', c); C.collection.objects.link(o); c.materials.append(m); o.location = p; o.rotation_euler = d; return _bag(o, u)
def el(p, d, ten, u, k=1, kapali=0):    # d: el dönüşü; parmaklar -Z yönünde
    g = bos(p, u, d); L = [top((0, 0, -.06), (.105, .07, .12), None)]
    for i, x in enumerate((-.075, -.025, .027, .075)): L.append(sosis([(x, 0, -.13, .032), (x * 1.15, -.02 - .05 * kapali, -.2 + .02 * kapali, .031), (x * 1.2, -.04 - .1 * kapali, -.27 + .1 * kapali, .027)], ten))
    L.append(sosis([(.08, -.01, -.03, .034), (.14, -.04, -.08, .033), (.15, -.06, -.14, .028)], ten)); L = [q for q in L] + [q for q in D.objects if q.name.startswith('Sphere') and not q.parent and q not in L and q.select_get()]
    return g, L
def kisi(ad, K, loc, yon=0):
    """Sevimli kil karakter: iri yuvarlak kafa, büyük parlak göz, düğme burun, pembe yanak, minik gövde. agiz: gul/duz/uzgun/acik/o, büyüklük."""
    kok = bos(loc, None, (0, 0, yon)); T = mat(K['ten'], 'ten'); w, dd, h = K['kafa']; bz = K.get('bas_z', 1.98); bas = bos((0, 0, bz), kok, K.get('eg', (0, 0, 0))); R = dict(kok=kok, bas=bas)
    yk = K.get('tombul', .10); L = [top((0, 0, .06), (w, dd, h)), top((0, -.02, -.20), (w * (.90 + yk), dd * .97, h * .66))]
    for s in (-1, 1): L.append(top((s * (w + .02), .06, -.04), (.085 * K.get('kulak', 1), .07, .12 * K.get('kulak', 1))))
    kf = birles(L, T, .03, 14, bas); bpy.context.view_layer.update()
    def yuz(x, z):      # gerçek yüz yüzeyi
        ok, p, n, _ = kf.ray_cast(V((x, -3, z)), V((0, 1, 0))); return p.y if ok else -dd * .6
    b = K.get('burun', .075); nz = K.get('burun_z', -.10); top((0, yuz(0, nz) - b * .45, nz), (b * 1.15, b, b), mat(K.get('burun_r', K['ten']), 'ten'), bas)
    r = K.get('goz_r', .165); gx = K.get('goz_x', .225); gz = K.get('goz_z', .03); ac = K.get('ac', 1); kir = mat(K.get('kirpik', '#2a1a18'), 'kil', .4)
    for s in (-1, 1):
        gy = yuz(gx, gz) + r * .42
        if ac < .2:      # kapalı, gülen göz
            sosis([(s * (gx - .13), gy - r * .62, gz - .01, .014), (s * gx, gy - r * .86, gz + .06, .022), (s * (gx + .13), gy - r * .50, gz - .01, .014)], kir, bas)
        else:
            g = bos((s * gx, gy, gz), bas, (0, 0, s * .22)); top((0, 0, 0), (r, r * .80, r * 1.16 * ac), mat('#fffdf8', 'goz'), g); bx, by = K.get('bx', 0), K.get('by', 0); q = bos((bx * r - s * .012, 0, by * r), g)
            top((0, -r * .47, 0), (r * .70, r * .40, r * .80 * min(1, ac + .1)), mat(K.get('iris', '#6a4426'), 'goz'), q); top((0, -r * .60, -r * .02), (r * .47, r * .32, r * .56 * min(1, ac + .1)), mat('#0c0706', 'goz'), q)
            top((-r * .24, -r * .86, r * .30 * ac), (r * .17, r * .07, r * .19), mat('#ffffff', 'isik', 2.4), q, seg=16); top((r * .22, -r * .86, -r * .26 * ac), (r * .085, r * .05, r * .09), mat('#ffffff', 'isik', 1.6), q, seg=12)
            z1 = r * 1.16 * ac; sosis([(-r * .92, -r * .30, z1 * .42, .012), (0, -r * .52, z1 * .98, .026 if K.get('kiz') else .015), (r * .92, -r * .30, z1 * .42, .012 if K.get('kiz') else .008)], kir, g)
            if K.get('kiz'): sosis([(s * r * .86, -r * .34, z1 * .52, .018), (s * r * 1.08, -r * .34, z1 * .66, .008)], kir, g)
        kz = gz + r * 1.16 + .085 + K.get('kas_y', 0); kd = K.get('kas_d', 0); kk = K.get('kas_k', .026); sosis([(s * (gx - .10), yuz(gx - .1, kz) - .01, kz - kd, kk * .8), (s * gx, yuz(gx, kz) - .02, kz + .022, kk * 1.2), (s * (gx + .11), yuz(gx + .11, kz) - .0, kz - .012 + kd, kk * .7)], mat(K['kas'], 'kil'), bas)
        yx = gx + .115; yz = gz - r * 1.16 - .06; y = top((s * yx, yuz(yx, yz) + .012, yz), (.092, .03, .062), mat(K.get('yanak', '#f08a7a'), 'ten'), bas, (0, 0, s * .62))
    az = K.get('agiz_z', -.255); a, m = K.get('agiz', ('gul', .5)); ay = lambda x, z: yuz(x, z) - .004; dk = mat('#7c1f24', 'kil', .5); ci = mat('#5a2622', 'kil', .5)
    if a in ('acik', 'o'):
        gw = .115 if a == 'acik' else .055; gh = .035 + .06 * m if a == 'acik' else .06; o = top((0, ay(0, az) + .035, az), (gw, .06, gh), dk, bas)
        if a == 'acik': kutu((0, ay(0, az) - .012, az + gh * .62), (gw * 1.15, .03, gh * .42), mat('#fffaf0', 'goz'), bas, yv=.012); top((0, ay(0, az) - .008, az - gh * .55), (gw * .62, .03, gh * .38), mat('#f0817c', 'ten'), bas)
    else:
        e = {'gul': .05, 'duz': .004, 'uzgun': -.038}[a] * (.6 + m); g = .125 if a == 'gul' else .08; sosis([(-g, ay(g, az) + .0, az + e, .009), (-g * .5, ay(g * .5, az), az + e * .05, .015), (g * .5, ay(g * .5, az), az + e * .05, .015), (g, ay(g, az), az + e, .009)], ci, bas)
    # minik gövde
    U = mat(K['ust'], 'kumas'); bw = K.get('govde', .43); L = [top((0, .06, .86), (bw, .36, .50)), top((0, .05, 1.20), (bw * .80, .29, .26))]; birles(L, U, .035, 12, kok); halka((0, .03, 1.40), .19, .06, mat(K.get('yaka', K['ust']), 'kumas'), kok)
    for i, s in enumerate((-1, 1)):
        (ex, ey, ez), (hx, hy, hz), rot = K['kol'][i][:3]; sosis([(s * bw * .72, .04, 1.21, .125), (ex, ey, ez, .118), (hx, hy, hz, .10)], U, kok); gb = bos((hx, hy, hz), kok, rot); halka((0, 0, 0), .088, .034, U, gb)
        LL = [top((0, 0, -.10), (.105, .085, .115)), top((-s * .10, -.03, -.07), (.042, .042, .062))] + [top((x, -.015, -.195), (.038, .042, .05)) for x in (-.062, 0, .062)]; e = birles(LL, T, .016, 6); e.parent = gb; R.setdefault('el', []).append(gb)
    return R
def anahtar(p, k, m, u=None, d=(0, 0, 0)):
    g = bos(p, u, d); g.scale = (k,) * 3; halka((0, 0, 0), .11, .035, m, g, (PI / 2, 0, 0)); kutu((0, 0, -.30), (.055, .04, .40), m, g, yv=.01)
    for z, w in ((-.36, .10), (-.43, .07), (-.485, .11)): kutu((w / 2, 0, z), (w, .035, .04), m, g, yv=.008)
    return g
