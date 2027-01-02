"""Yolu Seç · 'Tavşan annesi yavrularını neden yalnız bırakır?'  Blender Cycles, ücretsiz.
1 birim = 10 cm. Kamera -y'den +y'ye bakar; toprak kesit yüzü y=0 düzleminde.
kullanım: python3 tavsan.py <zaman.json> <ilk> <son> <klasör> [genislik] [ornek]
zaman.json: {"segs": [[a,b] x 8]}  (kanca, göz, uzakta, koku, gelir-emzirir, kapatır, tilki, bulamadı)
"""
import bpy, math, json, sys, os
import numpy as np
from mathutils import Vector, Euler

A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
TJ = json.load(open(A[0])); F0, F1 = int(A[1]), int(A[2]); OUT = A[3]
RW = int(A[4]) if len(A) > 4 else 270; SAMP = int(A[5]) if len(A) > 5 else 16
FPS = 24
SG = TJ['segs']; T_END = SG[-1][1] + 1.6
R = np.random.default_rng(11)

def cl(x, a=0., b=1.): return min(b, max(a, x))
def sm(a, b, x): t = cl((x - a) / max(b - a, 1e-3)); return t * t * (3 - 2 * t)
def lerp(a, b, t): return a + (b - a) * t
def lerpv(a, b, t): return tuple(lerp(x, y, t) for x, y in zip(a, b))

# ------------------------------------------------------------------ sahne
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; COL = sc.collection
sc.render.engine = 'CYCLES'; cy = sc.cycles; cy.device = 'CPU'; cy.samples = SAMP; cy.use_denoising = True
cy.max_bounces = 6; cy.diffuse_bounces = 3; cy.glossy_bounces = 2; cy.transparent_max_bounces = 8
cy.use_adaptive_sampling = True; cy.adaptive_threshold = .04; cy.sample_clamp_indirect = 5
sc.render.use_persistent_data = True
sc.view_settings.exposure = -0.4
sc.render.resolution_x = RW; sc.render.resolution_y = RW * 16 // 9; sc.render.fps = FPS
sc.render.image_settings.file_format = 'PNG'
sc.view_settings.view_transform = 'AgX'
try: sc.view_settings.look = 'AgX - Punchy'
except Exception: pass
sc.render.hair_type = 'STRIP'; sc.render.hair_subdiv = 1

# ------------------------------------------------------------------ malzeme yardımcıları
def mat(name):
    m = bpy.data.materials.new(name); m.use_nodes = True; return m, m.node_tree
def principled(name, col, rough=.6, sss=0., spec=.4):
    m, nt = mat(name); b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough
    if sss: b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Radius'].default_value = (.4, .15, .1)
    b.inputs['Specular IOR Level'].default_value = spec
    return m
def hair_mat(name, root, tip, rough=.45, mel=None):
    """mel=(kök melanin, uç melanin, kızıllık, renk tonu) verilirse melanin modeli; yoksa doğrudan renk"""
    m, nt = mat(name); N = nt.nodes; L = nt.links; N.clear()
    out = N.new('ShaderNodeOutputMaterial'); h = N.new('ShaderNodeBsdfHairPrincipled')
    info = N.new('ShaderNodeHairInfo')
    if mel:
        h.parametrization = 'MELANIN'
        mr = N.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value = mel[0]; mr.inputs['To Max'].default_value = mel[1]
        L.new(info.outputs['Intercept'], mr.inputs['Value']); L.new(mr.outputs[0], h.inputs['Melanin'])
        h.inputs['Melanin Redness'].default_value = mel[2]; h.inputs['Tint'].default_value = (*mel[3], 1)
        h.inputs['Random Color'].default_value = .12
    else:
        h.parametrization = 'COLOR'
        rp = N.new('ShaderNodeValToRGB'); e = rp.color_ramp.elements
        e[0].position = 0; e[0].color = (*root, 1); e[1].position = 1; e[1].color = (*tip, 1)
        L.new(info.outputs['Intercept'], rp.inputs[0]); L.new(rp.outputs[0], h.inputs['Color'])
    h.inputs['Roughness'].default_value = rough; h.inputs['Radial Roughness'].default_value = .6; h.inputs['Coat'].default_value = .05
    L.new(h.outputs[0], out.inputs[0]); return m

def soil_mat():
    m, nt = mat('toprak'); N = nt.nodes; L = nt.links; b = N['Principled BSDF']
    geo = N.new('ShaderNodeNewGeometry'); sep = N.new('ShaderNodeSeparateXYZ'); L.new(geo.outputs['Position'], sep.inputs[0])
    nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = .22; nz.inputs['Detail'].default_value = 6
    L.new(geo.outputs['Position'], nz.inputs['Vector'])
    # derinlik + dalgalı katman bantları
    add = N.new('ShaderNodeMath'); add.operation = 'MULTIPLY_ADD'; L.new(nz.outputs[0], add.inputs[0]); add.inputs[1].default_value = 2.2
    L.new(sep.outputs['Z'], add.inputs[2])
    rp = N.new('ShaderNodeValToRGB'); e = rp.color_ramp.elements
    st = [(0.0, (.16, .085, .04)), (.35, (.30, .17, .085)), (.5, (.42, .26, .13)), (.62, (.36, .21, .10)), (.78, (.50, .33, .17)), (.9, (.40, .25, .12)), (1.0, (.22, .13, .06))]
    while len(e) < len(st): e.new(.5)
    for x, (p, c) in zip(e, st): x.position = p; x.color = (*c, 1)
    mp = N.new('ShaderNodeMapRange'); mp.inputs['From Min'].default_value = -16; mp.inputs['From Max'].default_value = 1
    L.new(add.outputs[0], mp.inputs['Value']); L.new(mp.outputs[0], rp.inputs[0])
    # ince tane + çakıl lekeleri
    vo = N.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = .9; L.new(geo.outputs['Position'], vo.inputs['Vector'])
    vr = N.new('ShaderNodeMapRange'); vr.inputs['From Min'].default_value = .0; vr.inputs['From Max'].default_value = .09
    vr.inputs['To Min'].default_value = 1; vr.inputs['To Max'].default_value = 0; L.new(vo.outputs['Distance'], vr.inputs['Value'])
    fine = N.new('ShaderNodeTexNoise'); fine.inputs['Scale'].default_value = 1.6; fine.inputs['Detail'].default_value = 8
    L.new(geo.outputs['Position'], fine.inputs['Vector'])
    mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; L.new(fine.outputs[0], mx.inputs[0])
    L.new(rp.outputs[0], mx.inputs[6]); mx.inputs[7].default_value = (.45, .38, .32, 1)
    mx2 = N.new('ShaderNodeMix'); mx2.data_type = 'RGBA'; L.new(vr.outputs[0], mx2.inputs[0])
    L.new(mx.outputs[2], mx2.inputs[6]); mx2.inputs[7].default_value = (.55, .45, .35, 1)
    gr = N.new('ShaderNodeTexVoronoi'); gr.inputs['Scale'].default_value = 7; L.new(geo.outputs['Position'], gr.inputs['Vector'])
    gm = N.new('ShaderNodeMapRange'); gm.inputs['From Min'].default_value = .0; gm.inputs['From Max'].default_value = .25
    gm.inputs['To Min'].default_value = .8; gm.inputs['To Max'].default_value = 1.0; L.new(gr.outputs['Distance'], gm.inputs['Value'])
    mx3 = N.new('ShaderNodeMix'); mx3.data_type = 'RGBA'; mx3.blend_type = 'MULTIPLY'; mx3.inputs[0].default_value = 1
    L.new(mx2.outputs[2], mx3.inputs[6]); L.new(gm.outputs[0], mx3.inputs[7])
    ao = N.new('ShaderNodeAmbientOcclusion'); ao.inputs['Distance'].default_value = 3.0; ao.samples = 8
    aor = N.new('ShaderNodeMapRange'); aor.inputs['To Min'].default_value = .28; aor.inputs['To Max'].default_value = 1.0
    L.new(ao.outputs['AO'], aor.inputs['Value'])
    mx4 = N.new('ShaderNodeMix'); mx4.data_type = 'RGBA'; mx4.blend_type = 'MULTIPLY'; mx4.inputs[0].default_value = 1
    L.new(mx3.outputs[2], mx4.inputs[6]); L.new(aor.outputs[0], mx4.inputs[7])
    L.new(mx4.outputs[2], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .92
    bm = N.new('ShaderNodeBump'); bm.inputs['Strength'].default_value = .8; bm.inputs['Distance'].default_value = .25
    hsum = N.new('ShaderNodeMath'); hsum.operation = 'ADD'; L.new(fine.outputs[0], hsum.inputs[0]); L.new(vr.outputs[0], hsum.inputs[1])
    L.new(hsum.outputs[0], bm.inputs['Height']); L.new(bm.outputs[0], b.inputs['Normal'])
    return m

def link(o):
    COL.objects.link(o); return o
def ellipsoid(name, loc, size, m, rot=(0, 0, 0), seg=24, sub=1, parent=None):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, radius=1, location=loc)
    o = bpy.context.object; o.name = name; o.scale = size; o.rotation_euler = rot
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    for p in o.data.polygons: p.use_smooth = True
    if sub: s = o.modifiers.new('s', 'SUBSURF'); s.levels = sub; s.render_levels = sub
    o.data.materials.append(m)
    if parent: o.parent = parent
    return o
def fur(o, hm, count, length, rough=.025, child=10, clump=.35, radius=.007):
    count = int(count * (2.5 if length < .5 else 1))
    o.data.materials.append(hm)
    md = o.modifiers.new('fur', 'PARTICLE_SYSTEM'); ps = o.particle_systems[-1].settings
    ps.type = 'HAIR'; ps.count = count; ps.hair_length = length; ps.use_advanced_hair = False
    ps.material = len(o.data.materials); ps.child_type = 'INTERPOLATED'
    ps.rendered_child_count = child; ps.child_percent = 1
    ps.roughness_1 = rough; ps.roughness_2 = rough * .6; ps.clump_factor = clump
    ps.root_radius = 1.0; ps.tip_radius = 0.0; ps.radius_scale = radius
    ps.emit_from = 'FACE'; ps.use_even_distribution = True
    ps.display_step = 2; ps.render_step = 3
    o.particle_systems[-1].seed = int(R.integers(0, 9999))
    ps.hair_length = length
    return o
def empty(name, loc=(0, 0, 0), parent=None):
    e = bpy.data.objects.new(name, None); link(e); e.location = loc
    if parent: e.parent = parent
    return e

# ------------------------------------------------------------------ toprak kesiti (metaball boşluk + boolean)
SOIL = soil_mat()
CH = Vector((3.0, 0.0, -8.0))        # yuva odası merkezi
HOLE = Vector((-9.0, 0.0, 0.0))      # yüzeydeki giriş
TUN = [Vector(p) for p in [(-9, 0, .6), (-8.6, 0, -1.6), (-7.6, 0, -3.6), (-5.8, 0, -5.6), (-3.6, 0, -7.0), (-1.2, 0, -7.9), (1.0, 0, -8.0)]]
mb = bpy.data.metaballs.new('bosluk'); mb.resolution = .25; mb.render_resolution = .2
mbo = bpy.data.objects.new('bosluk', mb); link(mbo)
el = mb.elements.new(); el.type = 'ELLIPSOID'; el.co = CH; el.radius = 1; el.size_x, el.size_y, el.size_z = 5.6, 4.2, 2.6; el.stiffness = 2
for a_, b_ in zip(TUN, TUN[1:]):
    for k in range(14):
        e2 = mb.elements.new(); e2.co = a_.lerp(b_, k / 14); e2.radius = 1.25; e2.stiffness = 1.0
bpy.context.view_layer.objects.active = mbo; mbo.select_set(True)
bpy.ops.object.convert(target='MESH'); cut = bpy.context.object; cut.hide_render = True; cut.display_type = 'WIRE'
OYUK = soil_mat(); OYUK.name = 'oyuk'
_b = OYUK.node_tree.nodes['Principled BSDF']; _in = _b.inputs['Base Color'].links[0].from_socket
_dk = OYUK.node_tree.nodes.new('ShaderNodeMix'); _dk.data_type = 'RGBA'; _dk.blend_type = 'MULTIPLY'; _dk.inputs[0].default_value = 1
OYUK.node_tree.links.new(_in, _dk.inputs[6]); _dk.inputs[7].default_value = (.52, .4, .32, 1); OYUK.node_tree.links.new(_dk.outputs[2], _b.inputs['Base Color'])
cut.data.materials.append(OYUK)
# odanın tabanını düzleştir: tabandaki noktaları kes
import bmesh
bm = bmesh.new(); bm.from_mesh(cut.data)
for v in bm.verts:
    if v.co.z < CH.z - 1.6 and abs(v.co.x - CH.x) < 6: v.co.z = CH.z - 1.6 - (v.co.z - (CH.z - 1.6)) * .15
bm.to_mesh(cut.data); bm.free()
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 20, -18)); soil = bpy.context.object; soil.name = 'toprak'
soil.scale = (120, 40, 36); soil.data.materials.append(SOIL); soil.data.materials.append(OYUK)
bo = soil.modifiers.new('b', 'BOOLEAN'); bo.operation = 'DIFFERENCE'; bo.object = cut; bo.solver = 'EXACT'; bo.use_self = False
bpy.context.view_layer.objects.active = soil; bpy.ops.object.modifier_apply(modifier='b')
for p in soil.data.polygons: p.use_smooth = False

# kökler (kesit yüzüne gömülü kıvrık tüpler)
ROOT = principled('kok', (.17, .1, .05), .85)
for i in range(16):
    x0 = R.uniform(-26, 26); z0 = -.2; L_ = R.uniform(4, 12)
    cu = bpy.data.curves.new(f'kok{i}', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = R.uniform(.05, .14); cu.bevel_resolution = 2
    sp = cu.splines.new('BEZIER'); n = 6; sp.bezier_points.add(n - 1)
    for k, bp in enumerate(sp.bezier_points):
        t = k / (n - 1); bp.co = (x0 + R.uniform(-1.2, 1.2) * t * 3, R.uniform(-.05, .05), z0 - L_ * t)
        bp.handle_left_type = bp.handle_right_type = 'AUTO'; bp.radius = 1 - .85 * t
    ob = bpy.data.objects.new(f'kok{i}', cu); link(ob); ob.data.materials.append(ROOT)
    if abs(x0 - HOLE.x) < 3 or abs(x0 - CH.x) < 7 and L_ > 5: ob.hide_render = True
# çakıllar
PEB = [principled(f'cakil{i}', c, .55) for i, c in enumerate([(.55, .5, .44), (.42, .37, .32), (.62, .56, .48), (.35, .30, .26)])]
for i in range(70):
    x = R.uniform(-30, 30); z = R.uniform(-28, -1.5)
    if (Vector((x, 0, z)) - CH).length < 7.5 or any((Vector((x, 0, z)) - p).length < 2.6 for p in TUN): continue
    r = R.uniform(.1, .32)
    ellipsoid(f'c{i}', (x, R.uniform(-.1, .05), z), (r * R.uniform(1, 1.6), r, r * R.uniform(.7, 1)), PEB[i % 4], rot=(0, R.uniform(0, 3), 0), seg=12)

# saman yatak
STRAW = hair_mat('saman', (.62, .45, .17), (.92, .78, .42), .35)
bpy.ops.mesh.primitive_plane_add(size=1, location=(CH.x + .4, 1.2, CH.z - 1.55)); nest = bpy.context.object; nest.scale = (9.4, 2.6, 1); bpy.ops.object.transform_apply(location=False, scale=True)
nest.data.materials.append(principled('yatak', (.4, .28, .1), .9))
ps = fur(nest, STRAW, 2500, .42, rough=.9, child=8, clump=0, radius=.015).particle_systems[0].settings
ps.use_rotations = True; ps.rotation_mode = 'NOR'; ps.phase_factor_random = 2; ps.rotation_factor_random = .9
ps.kink = 'CURL'; ps.kink_amplitude = .2

# yüzey: çayır + giriş tümseği
GRASS = hair_mat('ot', (.05, .12, .02), (.55, .55, .18), .35)
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 15, 0)); gp = bpy.context.object; gp.scale = (120, 30, 1); bpy.ops.object.transform_apply(location=False, scale=True)
gp.data.materials.append(principled('cim_zemin', (.22, .19, .08), .9))
gps = fur(gp, GRASS, 70000, 2.0, rough=.18, child=5, clump=.6, radius=.018).particle_systems[0].settings
gps.length_random = .75; gps.roughness_endpoint = .35; gps.roughness_end_shape = 1.5; gps.kink = 'WAVE'; gps.kink_amplitude = .15; gps.kink_frequency = .6
# giriş çevresinde ot seyrek: delik ağzı görünür kalsın
vg = gp.vertex_groups.new(name='yog')
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.subdivide(number_cuts=60); bpy.ops.object.mode_set(mode='OBJECT')
idx = [v.index for v in gp.data.vertices]; vg.add(idx, 1.0, 'REPLACE')
for v in gp.data.vertices:
    w = gp.matrix_world @ v.co
    if abs(w.x - HOLE.x) < 2.2 and w.y < 3: vg.add([v.index], .0, 'REPLACE')
gp.particle_systems[0].vertex_group_density = 'yog'
# toprak tıkacı (tünelin üst kısmı) ve tümsek: zamanla büyür
PLUGM = soil
bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=1.15, depth=1, location=(0, 0, 0)); plug = bpy.context.object; plug.name = 'tikac'
plug.data.materials.append(SOIL)
ellipsoid('tumsek', (HOLE.x, 1.2, .05), (1.3, 1.1, .3), SOIL, seg=24)
MOUND = bpy.data.objects['tumsek']

# ------------------------------------------------------------------ karakterler
EYE = principled('goz', (.01, .008, .006), .05, spec=.9)
NOSE_R = principled('burun_t', (.55, .28, .3), .4)
NOSE_F = principled('burun_f', (.02, .015, .012), .2, spec=.7)
SKIN = principled('deri', (.16, .1, .06), .7)
SKIN_F = principled('deri_f', (.35, .1, .02), .7)
SKIN_W = principled('deri_w', (.7, .66, .6), .7)
EARIN = principled('kulak_ic', (.8, .5, .5), .5, sss=.5)

def rabbit(name, s=1.0, kit=False):
    root = empty(name)
    fa = hair_mat(name + '_tuy', 0, 0, .5, mel=(.92, .55, .45, (1, .95, .9))) if not kit else hair_mat(name + '_tuy', 0, 0, .5, mel=(.85, .62, .35, (1, .97, .95)))
    wh = hair_mat(name + '_beyaz', 0, 0, .5, mel=(.12, .03, .2, (1, 1, 1)))
    L = .19 * s if not kit else .26 * s; Cn = 650 if not kit else 200
    body = fur(ellipsoid(name + 'g', (0, 0, 1.3 * s), (2.0 * s, 1.35 * s, 1.35 * s), SKIN, parent=root), fa, int(Cn * 3), L)
    fur(ellipsoid(name + 'k', (-1.3 * s, 0, 1.2 * s), (1.35 * s, 1.35 * s, 1.35 * s), SKIN, parent=root), fa, int(Cn * 2), L)
    head = empty(name + '_bas', (1.75 * s, 0, 2.2 * s), root)
    fur(ellipsoid(name + 'h', (0, 0, 0), (1.0 * s, .85 * s, .9 * s), SKIN, parent=head), fa, int(Cn * 1.5), L * .8)
    fur(ellipsoid(name + 'm', (.75 * s, 0, -.25 * s), (.5 * s, .5 * s, .42 * s), SKIN, parent=head), wh, int(Cn * .6), L * .6)
    if not kit:
        for sd in (-1, 1):
            ellipsoid(name + f'e{sd}', (.35 * s, .62 * s * sd, .22 * s), (.2 * s, .12 * s, .22 * s), EYE, parent=head, seg=16)
    else:
        for sd in (-1, 1):   # kapalı göz: ince koyu çizgi
            ellipsoid(name + f'e{sd}', (.4 * s, .66 * s * sd, .22 * s), (.16 * s, .05 * s, .03 * s), EYE, parent=head, seg=12, sub=0)
    ellipsoid(name + 'n', (1.22 * s, 0, -.2 * s), (.1 * s, .12 * s, .08 * s), NOSE_R, parent=head, seg=12)
    ears = []
    for sd in (-1, 1):
        ep = empty(name + f'_kulak{sd}', (-.25 * s, .35 * s * sd, .6 * s), head)
        el = ellipsoid(name + f'k{sd}', (0, 0, (1.15 if not kit else .5) * s), (.32 * s, .12 * s, (1.15 if not kit else .55) * s), SKIN, parent=ep)
        fur(el, fa, int(Cn * .5), L * .4)
        ellipsoid(name + f'ki{sd}', (.08 * s, 0, (1.2 if not kit else .5) * s), (.2 * s, .08 * s, (.95 if not kit else .45) * s), EARIN, parent=ep)
        ep.rotation_euler = (math.radians(12 * sd), math.radians(-18), 0); ears.append(ep)
    fur(ellipsoid(name + 't', (-2.4 * s, 0, 1.6 * s), (.42 * s, .42 * s, .42 * s), SKIN, parent=root), wh, int(Cn * .4), L * 1.2)
    legs = []
    for sd in (-1, 1):
        fp = empty(name + f'_on{sd}', (1.2 * s, .6 * s * sd, .6 * s), root)
        fur(ellipsoid(name + f'o{sd}', (.15 * s, 0, -.3 * s), (.45 * s, .28 * s, .4 * s), SKIN, parent=fp), fa, int(Cn * .25), L * .5)
        hp = empty(name + f'_arka{sd}', (-1.2 * s, .85 * s * sd, .45 * s), root)
        fur(ellipsoid(name + f'a{sd}', (.35 * s, 0, -.2 * s), (.95 * s, .32 * s, .3 * s), SKIN, parent=hp), fa, int(Cn * .4), L * .5)
        legs += [fp, hp]
    return dict(root=root, head=head, ears=ears, legs=legs, body=body, s=s)

def fox(name, s=1.0):
    root = empty(name)
    orng = hair_mat(name + '_tuy', 0, 0, .42, mel=(.88, .6, 1.0, (1, .85, .7)))
    whf = hair_mat(name + '_beyaz', 0, 0, .45, mel=(.15, .04, .3, (1, 1, 1)))
    blk = hair_mat(name + '_siyah', 0, 0, .45, mel=(1.0, .95, .2, (1, 1, 1)))
    L = .3 * s; Cn = 300
    fur(ellipsoid(name + 'g', (0, 0, 3.2 * s), (3.1 * s, 1.25 * s, 1.35 * s), SKIN_F, parent=root), orng, Cn * 4, L)
    fur(ellipsoid(name + 'gog', (2.2 * s, 0, 3.0 * s), (1.35 * s, 1.15 * s, 1.35 * s), SKIN_F, parent=root), whf, Cn * 2, L * .9)
    neck = empty(name + '_boyun', (2.8 * s, 0, 3.9 * s), root)
    fur(ellipsoid(name + 'by', (.5 * s, 0, .2 * s), (1.0 * s, .85 * s, .9 * s), SKIN_F, rot=(0, -.6, 0), parent=neck), orng, Cn, L * .8)
    head = empty(name + '_bas', (1.3 * s, 0, .6 * s), neck)
    fur(ellipsoid(name + 'h', (0, 0, 0), (1.0 * s, .85 * s, .82 * s), SKIN_F, parent=head), orng, int(Cn * 1.4), L * .6)
    fur(ellipsoid(name + 'yn', (.2 * s, 0, -.45 * s), (.8 * s, .75 * s, .4 * s), SKIN_F, parent=head), whf, Cn, L * .55)
    fur(ellipsoid(name + 'sn', (1.15 * s, 0, -.32 * s), (.9 * s, .32 * s, .3 * s), SKIN_F, rot=(0, .12, 0), parent=head), orng, int(Cn * .7), L * .35)
    ellipsoid(name + 'n', (2.02 * s, 0, -.38 * s), (.13 * s, .14 * s, .11 * s), NOSE_F, parent=head, seg=12)
    for sd in (-1, 1):
        ellipsoid(name + f'e{sd}', (.62 * s, .55 * s * sd, .18 * s), (.16 * s, .1 * s, .13 * s), EYE, parent=head, seg=16)
        bpy.ops.mesh.primitive_cone_add(vertices=16, radius1=.42 * s, depth=1.15 * s, location=(-.15 * s, .45 * s * sd, .95 * s))
        ear = bpy.context.object; ear.scale = (1, .45, 1); ear.rotation_euler = (math.radians(14 * sd), -.15, 0); bpy.ops.object.transform_apply(location=False, rotation=True, scale=True); ear.parent = head
        for p in ear.data.polygons: p.use_smooth = True
        ear.data.materials.append(principled(name + f'kl{sd}', (.08, .04, .03), .6))
        fur(ear, blk, 120, L * .3)
    legs = []
    for i, (x, sd) in enumerate([(2.2, -1), (2.2, 1), (-2.2, -1), (-2.2, 1)]):
        hp = empty(name + f'_bacak{i}', (x * s, .65 * s * sd, 2.5 * s), root)
        fur(ellipsoid(name + f'u{i}', (0, 0, -.6 * s), (.42 * s, .36 * s, .85 * s), SKIN_F, parent=hp), orng, int(Cn * .5), L * .6)
        fur(ellipsoid(name + f'l{i}', (0, 0, -1.75 * s), (.22 * s, .22 * s, .75 * s), SKIN_F, parent=hp), blk, int(Cn * .35), L * .35)
        ellipsoid(name + f'p{i}', (.15 * s, 0, -2.42 * s), (.32 * s, .24 * s, .14 * s), principled(name + f'pc{i}', (.03, .02, .02), .6), parent=hp, seg=12)
        legs.append(hp)
    tail = empty(name + '_kuyruk', (-3.0 * s, 0, 3.3 * s), root)
    fur(ellipsoid(name + 'k1', (-1.2 * s, 0, -.5 * s), (1.7 * s, .8 * s, .8 * s), SKIN_F, rot=(0, -.35, 0), parent=tail), orng, Cn * 2, L * 1.4)
    fur(ellipsoid(name + 'k2', (-3.0 * s, 0, -1.25 * s), (1.0 * s, .62 * s, .62 * s), SKIN_F, rot=(0, -.2, 0), parent=tail), whf, Cn, L * 1.3)
    return dict(root=root, neck=neck, head=head, legs=legs, tail=tail, s=s)

MOM = rabbit('anne', 1.0)
KITS = [rabbit(f'yavru{i}', .42, kit=True) for i in range(4)]
FOX = fox('tilki', 1.0)
KIT_POS = [(CH.x - 1.6, -.2), (CH.x + .4, .2), (CH.x + 2.3, -.1), (CH.x + 4.0, .3)]

# ------------------------------------------------------------------ ışık ve dünya
W = bpy.data.worlds.new('dunya'); sc.world = W; W.use_nodes = True; WN = W.node_tree.nodes
sky = WN.new('ShaderNodeTexSky'); sky.sky_type = 'MULTIPLE_SCATTERING'
sky.sun_elevation = math.radians(9); sky.sun_rotation = math.radians(200); sky.air_density = 1.2; sky.aerosol_density = 2.5
bg = WN['Background']; W.node_tree.links.new(sky.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = .35
nbg = WN.new('ShaderNodeBackground'); nbg.inputs[0].default_value = (.018, .03, .075, 1); nbg.inputs[1].default_value = 1
wmix = WN.new('ShaderNodeMixShader'); WO = WN['World Output']
W.node_tree.links.new(bg.outputs[0], wmix.inputs[1]); W.node_tree.links.new(nbg.outputs[0], wmix.inputs[2]); W.node_tree.links.new(wmix.outputs[0], WO.inputs[0])
sun_d = bpy.data.lights.new('gunes', 'SUN'); sun = bpy.data.objects.new('gunes', sun_d); link(sun)
sun.rotation_euler = (math.radians(58), math.radians(-38), math.radians(20)); sun_d.angle = math.radians(3)
fill_d = bpy.data.lights.new('dolgu', 'AREA'); fill = bpy.data.objects.new('dolgu', fill_d); link(fill)
fill.location = (4, -30, 6); fill.rotation_euler = (math.radians(80), 0, 0); fill_d.size = 40; fill_d.shape = 'SQUARE'
glow_d = bpy.data.lights.new('yuva_isik', 'POINT'); glow = bpy.data.objects.new('yuva_isik', glow_d); link(glow)
glow.location = (CH.x, -1.5, CH.z + .8); glow_d.shadow_soft_size = 2.5; glow_d.color = (1, .72, .42)
rim_d = bpy.data.lights.new('kenar', 'AREA'); rim = bpy.data.objects.new('kenar', rim_d); link(rim)
rim.location = (-14, 14, 9); rim.rotation_euler = (math.radians(-60), math.radians(-30), 0); rim_d.size = 10

cam_d = bpy.data.cameras.new('kam'); cam = bpy.data.objects.new('kam', cam_d); link(cam); sc.camera = cam
cam_d.lens = 50; cam_d.sensor_width = 24; cam_d.dof.use_dof = True; cam_d.dof.aperture_fstop = 5.6
cam.rotation_euler = (math.radians(90), 0, 0)

# ------------------------------------------------------------------ zaman çizelgesi
s = [g[0] for g in SG]; e_ = [g[1] for g in SG]
def night(t): return sm(SG[6][0] - .8, SG[6][0] + .3, t)
# kamera anahtarları: (zaman, x, z, uzaklık, odak noktası z-kaydırma)
CK = [
    (0.0, CH.x + 1.2, CH.z - .3, 15, 0), (s[1] - .2, CH.x + 1.0, CH.z - .5, 12, 0),
    (s[1] + .2, CH.x + 1.4, CH.z - .8, 7.5, 0), (s[2] - .2, CH.x + 1.6, CH.z - .8, 6.8, 0),          # yavru yakın
    (s[2] + .3, 16, 1.8, 26, 0), (s[3] - .2, 17, 1.6, 23, 0),                                          # uzakta anne
    (s[3] + .3, -4, -1, 42, 0), (s[4] - .2, -3, -1.5, 40, 0),                                         # geniş: tilki uzakta
    (s[4] + .3, -3, -4, 26, 0), (s[4] + 2.6, -2, -5.5, 24, 0),                                        # anne tünelden iniyor
    (s[4] + 3.4, CH.x - 1, CH.z + .4, 15, 0), (e_[4] - .1, CH.x - .5, CH.z + .4, 14, 0),               # emzirir
    (s[5] + .2, HOLE.x + 2, -1.0, 18, 0), (e_[5], HOLE.x + 2, -0.8, 17, 0),                           # girişi kapatır
    (s[6] + .3, HOLE.x + 1, 2.2, 26, 0), (e_[6], HOLE.x + 1, 1.2, 22, 0),                             # gece, tilki
    (s[7] + .2, HOLE.x + 4, -3.5, 30, 0), (T_END, CH.x - 1, CH.z + .5, 18, 0),                        # bulamadı: aşağı iniş
]
def camera(t):
    for (ta, xa, za, da, _), (tb, xb, zb, db, _) in zip(CK, CK[1:]):
        if ta <= t <= tb:
            u = sm(0, 1, (t - ta) / max(tb - ta, 1e-3)); return lerp(xa, xb, u), lerp(za, zb, u), lerp(da, db, u)
    return CK[-1][1:4]

def mom_state(t):
    """anne konumu (x,z), yön (1 sağ), zıplama fazı, baş eğimi"""
    surf_far = (18.0, 0.0)
    if t < s[4] + .4: return surf_far, -1, 0, .35 * (.5 + .5 * math.sin(t * 3.1)) if t > s[2] else 0   # otluyor
    path = [surf_far, (HOLE.x + 3, 0), (HOLE.x, .1), TUN[2].xz[:] if False else (TUN[2].x, TUN[2].z - 1.3), (TUN[4].x, TUN[4].z - 1.3), (CH.x - 3.2, CH.z - 1.6)]
    t0, t1 = s[4] + .4, s[4] + 3.2
    if t < t1:
        u = cl((t - t0) / (t1 - t0)) * (len(path) - 1); i = min(int(u), len(path) - 2); f = u - i
        p = lerpv(path[i], path[i + 1], sm(0, 1, f)); dirn = -1 if path[i + 1][0] < path[i][0] else 1
        return p, dirn, (t - t0) * 2.6, 0
    t2 = s[5] + .1
    if t < t2: return (CH.x - 3.2, CH.z - 1.6), 1, 0, .15   # emzirme: yavruların yanında
    back = [(CH.x - 3.2, CH.z - 1.6), (TUN[4].x, TUN[4].z - 1.3), (TUN[2].x, TUN[2].z - 1.3), (HOLE.x + .2, -.6), (HOLE.x + 1.2, .05)]
    t3 = t2 + 1.0
    if t < t3:
        u = cl((t - t2) / (t3 - t2)) * (len(back) - 1); i = min(int(u), len(back) - 2); f = u - i
        return lerpv(back[i], back[i + 1], sm(0, 1, f)), -1, (t - t2) * 2.6, 0
    t4 = e_[5] - .2
    if t < t4: return (HOLE.x + 1.6, .05), -1, 0, .5 + .3 * math.sin(t * 14)    # eşeleyip kapatıyor
    u = cl((t - t4) / 1.5); return (lerp(HOLE.x + 1.6, 30, u), 0), 1, (t - t4) * 2.6, 0

def plug_state(t):
    return sm(s[5] + 1.0, e_[5] + .3, t)

def fox_state(t):
    """(x, yön, yürüyüş fazı, baş indirme, eşeleme)"""
    if t < s[3]: return -80, 1, 0, 0, 0
    if t < s[6]:   # uzakta dolaşan siluet
        return lerp(-36, -28, cl((t - s[3]) / 6)), 1, t * 5.5, 0, 0
    a = s[6]; b = a + 2.2
    if t < b: return lerp(-34, HOLE.x - 2.6, sm(0, 1, (t - a) / 2.2)), 1, t * 7, 0, 0
    if t < e_[6] + .2: return HOLE.x - 2.6, 1, 0, sm(b, b + .5, t), sm(b + .9, b + 1.3, t) * (1 - sm(e_[6] - .2, e_[6] + .2, t))
    u = cl((t - e_[6] - .2) / 2.6)
    return lerp(HOLE.x - 2.6, 24, sm(0, 1, u)), 1, t * 7, 1 - sm(0, .2, u), 0

DIRT = []
DM = principled('toprak_parca', (.38, .24, .12), .9)
for i in range(26):
    DIRT.append(ellipsoid(f'parca{i}', (0, -1, -50), (.12, .12, .1), DM, seg=8, sub=0))

def pose(t):
    # --- ışık: gün → gece
    n = night(t)
    bg.inputs[1].default_value = .12; wmix.inputs[0].default_value = n; sky.sun_elevation = math.radians(lerp(9, -4, n))
    sun_d.energy = lerp(3.0, 1.6, n); sun_d.color = lerpv((1, .86, .66), (.55, .68, 1), n)
    fill_d.energy = lerp(180, 90, n); fill_d.color = lerpv((1, .93, .84), (.6, .7, 1), n)
    glow_d.energy = lerp(160, 220, n) * (1 + .04 * math.sin(t * 2.3))
    rim_d.energy = lerp(300, 260, n); rim_d.color = lerpv((1, .8, .6), (.6, .75, 1), n)
    # --- kamera
    cx, cz, dist = camera(t); cx += .08 * math.sin(t * .9); cz += .05 * math.sin(t * 1.3)
    cam.location = (cx, -dist, cz); cam_d.dof.focus_distance = dist
    # --- yavrular: uyku nefesi, emzirmede anneye yaklaşır
    nurse = sm(s[4] + 3.0, s[4] + 3.8, t) * (1 - sm(s[5], s[5] + .8, t))
    for i, (k, (kx, ky)) in enumerate(zip(KITS, KIT_POS)):
        tx = lerp(kx, CH.x - 1.6 + i * .95, nurse)
        k['root'].location = (tx, ky + .8, CH.z - 1.55); k['root'].rotation_euler = (0, 0, math.radians(lerp(15 * (i % 2 * 2 - 1), 180, nurse)))
        br = 1 + .035 * math.sin(t * 4.2 + i * 1.7)
        k['root'].scale = (1, br, br)
        k['head'].rotation_euler = (0, math.radians(8 + 5 * math.sin(t * 1.1 + i)), 0)
        for ep in k['ears']: ep.rotation_euler[1] = math.radians(-70 + (6 * math.sin(t * 9) if (i == 2 and s[1] + .8 < t < s[1] + 1.6) else 0))
    # --- anne
    (mx, mz), dirn, hop, headdn = mom_state(t)
    m = MOM['root']; hz = abs(math.sin(hop * math.pi)) * .9 if hop else 0
    m.location = (mx, .9 if mz < -.5 else 2.5, mz + hz); m.rotation_euler = (0, math.sin(hop * math.pi * 2) * .12 if hop else 0, 0 if dirn > 0 else math.pi)
    if s[4] + 3.2 <= t < s[5] + .1: m.rotation_euler = (0, 0, 0); m.location = (CH.x - 3.6, .9, CH.z - 1.6)   # yavrulara dönük uzanır
    MOM['head'].rotation_euler = (0, math.radians(35 * headdn), 0)
    for i, lg in enumerate(MOM['legs']): lg.rotation_euler = (0, math.radians(30 * math.sin(hop * math.pi * 2 + i % 2 * math.pi)) if hop else 0, 0)
    for j, ep in enumerate(MOM['ears']): ep.rotation_euler[1] = math.radians(-18 - 25 * hz + 4 * math.sin(t * 2 + j))
    m.scale = (1, 1, 1 + .02 * math.sin(t * 3))
    # --- tıkaç ve tümsek
    p = plug_state(t); a_, b_ = Vector((HOLE.x, 0, .2)), TUN[2]
    L_ = (b_ - a_).length * p + 1e-3; d = (b_ - a_).normalized()
    plug.location = a_ + d * (L_ / 2) + Vector((0, 1.2, 0)); plug.scale = (1.0, 1.0, L_)
    plug.rotation_euler = Vector((0, 0, 1)).rotation_difference(d).to_euler(); plug.hide_render = p < .02
    MOUND.scale = (1.3 * (.2 + .8 * p), 1.1 * (.2 + .8 * p), .3 * p + .01); MOUND.hide_render = p < .02
    # --- tilki
    fx, fd, ph, hd, dig = fox_state(t); f = FOX['root']
    f.location = (fx, 3.0 if t >= s[6] else 24, .05 + abs(math.sin(ph)) * .12 if ph else .05)
    f.scale = (1, 1, 1) if t >= s[6] else (.9, .9, .9)
    FOX['neck'].rotation_euler = (0, math.radians(38 * hd + 6 * math.sin(t * 6) * hd), 0)
    FOX['head'].rotation_euler = (0, math.radians(20 * hd), 0)
    for i, lg in enumerate(FOX['legs']):
        sw = 24 * math.sin(ph + (0 if i in (0, 3) else math.pi)) if ph else 0
        if dig and i < 2: sw = -40 * dig - 35 * dig * math.sin(t * 16 + i * math.pi)
        lg.rotation_euler = (0, math.radians(sw), 0)
    FOX['tail'].rotation_euler = (0, math.radians(8 * math.sin(t * 2.1)), math.radians(6 * math.sin(t * 1.3)))
    # --- eşeleme toprak parçaları
    for i, dp in enumerate(DIRT):
        if dig > .2:
            u = ((t * 1.8 + i / len(DIRT)) % 1.0)
            dp.location = (fx + 1.6 - u * 5.5, 2.2 + (i % 5) * .3, .3 + 3.2 * u * (1 - u) * (1 + (i % 3) * .4))
        else: dp.location = (0, -1, -50)

# ------------------------------------------------------------------ render
if os.environ.get('GIZLE'):
    for o in bpy.data.objects:
        if any(o.name.startswith(k) for k in os.environ['GIZLE'].split(',')): o.hide_render = True
os.makedirs(OUT, exist_ok=True)
if os.environ.get('INCELE'):
    pose(40/24); sc.frame_set(40); dg = bpy.context.evaluated_depsgraph_get()
    for o in bpy.data.objects:
        if o.particle_systems:
            oe = o.evaluated_get(dg); p = oe.particle_systems[0].particles
            if len(p):
                hk = p[0].hair_keys; d = (hk[-1].co - hk[0].co).length if len(hk) else -1
                print('HK', o.name, len(p), round(d, 3), o.particle_systems[0].settings.hair_length)
    sys.exit()
FR = [int(x) for x in os.environ['KARELER'].split(',')] if os.environ.get('KARELER') else range(F0, F1 + 1)
for fr in FR:
    t = (fr - 1) / FPS
    pose(t); sc.frame_set(fr)
    sc.render.filepath = os.path.join(OUT, f'f_{fr:05d}.png')
    bpy.ops.render.render(write_still=True)
    print('NOT: kare', fr, flush=True)
