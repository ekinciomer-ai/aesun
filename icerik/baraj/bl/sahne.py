"""Atatürk Barajı · Blender (Cycles) gerçekçi yapım animasyonu.
kullanım: python3 sahne.py <dur.json> <ilk_kare> <son_kare> <cikti_klasoru> [genislik] [ornek]
Kareler 24 fps; çıktı <klasör>/f_00001.png ... Metin katmanı ayrıca (HTML) bindirilir."""
import bpy, math, json, sys, os
import numpy as np

A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
D = json.load(open(A[0])); F0, F1 = int(A[1]), int(A[2]); OUT = A[3]
RW = int(A[4]) if len(A) > 4 else 720; SAMP = int(A[5]) if len(A) > 5 else 24
FPS = 24
SEG = []; _t = 0
for d in D: SEG.append((_t, _t + d)); _t += d
TOTAL = SEG[-1][1] + 1.2; NF = int(round(TOTAL * FPS))

# ---------------- yardımcılar ----------------
def clamp(x, a=0., b=1.): return min(b, max(a, x))
def sm(a, b, x):
    t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t)
def ease(t): return 4 * t ** 3 if t < .5 else 1 - (-2 * t + 2) ** 3 / 2
def lerp(a, b, t): return a + (b - a) * t
def B(x, y, z): return (x, -z, y)            # three.js (x, yukarı, z) → Blender (x, y, z-yukarı)

def hashv(x, z):
    s = np.sin(x * 127.1 + z * 311.7) * 43758.5453; return s - np.floor(s)
def vnoise(x, z):
    xi, zi = np.floor(x), np.floor(z); xf, zf = x - xi, z - zi
    u, v = xf * xf * (3 - 2 * xf), zf * zf * (3 - 2 * zf)
    a, b, c, d = hashv(xi, zi), hashv(xi + 1, zi), hashv(xi, zi + 1), hashv(xi + 1, zi + 1)
    return (a + (b - a) * u) * (1 - v) + (c + (d - c) * u) * v
def fbm(x, z, o=5):
    s = 0; a = .5; f = 1
    for _ in range(o): s = s + a * vnoise(x * f, z * f); f *= 2.03; a *= .5
    return s
def smv(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def riverX(z): return np.where(z < -70, 26 * np.sin((z + 70) / 95), 0.0)
VW = 10.
def height(x, z):
    d = np.abs(x - riverX(z)); up = smv(-50, -170, z)
    plateau = (27 + (19 - 27) * up) + 12 * fbm(x * .010 + 3, z * .010 + 7) + 5 * fbm(x * .04, z * .04, 3)
    side = fbm(x * .008 + 11, z * .02 + 5, 3)
    plateau = plateau - smv(.40, .60, side) * up * 16
    vw = VW + (30 - VW) * up; ww = 42 + (95 - 42) * up
    wall = smv(vw, vw + ww - 10 + 10 * fbm(z * .01, np.ones_like(z), 2), d)
    y = -0.6 + (plateau + 0.6) * np.power(wall, .85 + (1.3 - .85) * up)
    step = 3.2; q = y / step; fq = q - np.floor(q)
    y = y + ((np.floor(q) + smv(.35, .65, fq)) * step - y) * .7 * wall
    y = y + (fbm(x * .18, z * .18, 4) - .5) * 3.2 * wall + (fbm(x * .6, z * .6, 2) - .5) * .9 * wall
    near = np.abs(z) < 60
    tgt = y + ((27 + 6 * fbm(x * .05, z * .05, 2)) - y) * smv(44, 60, d) * smv(60, 30, np.abs(z))
    return np.where(near, np.maximum(y, tgt), y)
DEMK = os.environ.get('BARAJ_DEM')
LEN = float(os.environ.get('BARAJ_LEN', '150')); SCL = LEN / 150.
if DEMK:
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from dem_sahne import DEM
    _k = [float(v) for v in os.environ.get('BARAJ_KAYMA', '0,0').split(',')]
    DEMO = DEM(DEMK, float(os.environ.get('BARAJ_KRET', '1800')), float(os.environ.get('BARAJ_GOVDE', '169')), tuple(_k))
    height = lambda x, z: DEMO.height(x, z)
    LTOP = DEMO.lake_level(float(os.environ.get('BARAJ_GOL', '0')) or DEMO.B0 + 160)
    print('NOT: DEM B0', DEMO.B0, 'göl', DEMO.lakeL, 'LTOP', LTOP, flush=True)
else:
    LTOP = 15.6
def h1(x, z): return float(np.asarray(height(np.array([x], float), np.array([z], float))).ravel()[0])

# ---------------- durum ----------------
HD = 17.; CW, SU, SD = 1.6, 2.2, 1.9
TIP = os.environ.get('BARAJ_TIP', 'kil')   # kil: kil çekirdekli kaya dolgu (Atatürk) · karma: kaya dolgu + beton ağırlık (Keban)
KX0, KX1 = -12., 46.
BET = TIP in ('karma', 'agirlik', 'kemer'); TAM = TIP in ('agirlik', 'kemer')   # beton bölüm var / tüm gövde beton
KAL = float(os.environ.get('BARAJ_KALINLIK', '.78')) if TIP == 'kemer' else .78   # mansap yüzü eğimi (ince kemer küçük)
NTU = int(os.environ.get('BARAJ_TURBIN', '0')) or (6 if TIP == 'cfrd' else 8)               # türbin sayısı                          # karma: beton bölüm x aralığı
def state(t):
    t = min(t, SEG[-1][1] - 1e-4)
    i = next((k for k, (a, b) in enumerate(SEG) if t < b), len(SEG) - 1)
    a, b = SEG[i]; u = clamp((t - a) / (b - a))
    HKn = int(os.environ.get('BARAJ_HARITA', '0'))      # açılıştan sonraki harita bölümleri (render edilmez)
    ismap = 1 <= i <= HKn
    i = 0 if (i == 0 or ismap) else i - HKn
    st = dict(map=ismap, i=i, u=u, hs=-2, hc=-2, lake=-1, mid=1, cof=0, tun=0, ph=0, turb=0, roof=0, trucks=0, cranes=0, pow=0, spill=0, gold=0, closed=0)
    def FIN(): st.update(hs=HD, hc=HD + .05, lake=15.6, mid=0, cof=0, ph=1, spill=1)
    if i == 0: FIN()
    elif i == 1: pass
    elif i == 2: st.update(cof=sm(.05, .4, u), tun=sm(.15, .45, u), mid=1 - sm(.55, .85, u))
    elif i == 3: st.update(cof=1, tun=1, mid=0, hc=lerp(-2, 4.5, sm(.25, 1, u)), hs=lerp(-2, 1.2, sm(.4, 1, u)))
    elif i == 4: st.update(cof=1, tun=.6, mid=0, hs=lerp(1.2, 9, ease(u)), hc=lerp(4.5, 10, ease(u)), trucks=1)
    elif i == 5: st.update(cof=1, mid=0, hs=lerp(9, HD, ease(sm(0, .85, u))), hc=lerp(10, HD + .05, ease(sm(0, .8, u))), trucks=1 - sm(.8, 1, u), cranes=sm(.3, 1, u), ph=sm(.4, 1, u))
    elif i == 6: st.update(cof=1, mid=0, hs=HD, hc=HD + .05, cranes=1, ph=1, turb=1, roof=1)
    elif i == 7: st.update(cof=1 - sm(.6, 1, u), tun=1 - sm(.15, .4, u), closed=sm(.1, .3, u), mid=0, hs=HD, hc=HD + .05, ph=1, lake=lerp(.2, 7, sm(.3, 1, u)), spill=1)
    elif i == 8: st.update(hs=HD, hc=HD + .05, mid=0, ph=1, spill=1, lake=lerp(7, 15.6, ease(u)))
    elif i == 9: FIN(); st.update(pow=sm(.05, .35, u), gold=u)
    else: FIN(); st.update(pow=1, gold=1)
    if 6 <= i <= 8: st['spill'] = 1
    return st
S = [state((f - 1) / FPS) for f in range(1, NF + 1)]   # kare 1..NF

# ---------------- sahne ----------------
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'
sc.cycles.samples = SAMP; sc.cycles.use_denoising = True
try: sc.cycles.denoiser = 'OPENIMAGEDENOISE'
except Exception: pass
sc.cycles.max_bounces = 4; sc.cycles.diffuse_bounces = 2; sc.cycles.glossy_bounces = 2; sc.cycles.transmission_bounces = 2
sc.cycles.use_adaptive_sampling = True; sc.cycles.adaptive_threshold = .03
sc.render.use_persistent_data = True
sc.render.resolution_x = RW; sc.render.resolution_y = int(RW * 16 / 9); sc.render.resolution_percentage = 100
sc.render.fps = FPS; sc.frame_start = 1; sc.frame_end = NF
sc.render.image_settings.file_format = 'PNG'
try: sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - High Contrast'; sc.view_settings.exposure = -0.9
except Exception: pass

def mat(name):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial'); bs = nt.nodes.new('ShaderNodeBsdfPrincipled')
    nt.links.new(bs.outputs[0], out.inputs[0]); return m, nt, bs
def N(nt, t, **kw):
    n = nt.nodes.new(t)
    for k, v in kw.items():
        if k in n.inputs: n.inputs[k].default_value = v
        else: setattr(n, k, v)
    return n
def L(nt, a, b): nt.links.new(a, b)
def ramp(nt, stops):
    r = nt.nodes.new('ShaderNodeValToRGB'); e = r.color_ramp.elements
    while len(e) > 1: e.remove(e[-1])
    e[0].position = stops[0][0]; e[0].color = stops[0][1]
    for p, c in stops[1:]: x = e.new(p); x.color = c
    return r
def hexc(h, a=1.):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple((v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4) for v in c) + (a,)
def mixc(nt, fac, a, b, blend='MIX'):
    m = nt.nodes.new('ShaderNodeMix'); m.data_type = 'RGBA'; m.blend_type = blend
    if isinstance(fac, float): m.inputs[0].default_value = fac
    else: L(nt, fac, m.inputs[0])
    for idx, v in ((6, a), (7, b)):
        if isinstance(v, tuple): m.inputs[idx].default_value = v
        else: L(nt, v, m.inputs[idx])
    return m.outputs[2]
def bump(nt, h, strength, dist=1.):
    b = N(nt, 'ShaderNodeBump', Strength=strength, Distance=dist); L(nt, h, b.inputs['Height']); return b.outputs[0]

# ---- dünya: gökyüzü ----
w = bpy.data.worlds.new('W'); sc.world = w; w.use_nodes = True; wn = w.node_tree; wn.nodes.clear()
wo = wn.nodes.new('ShaderNodeOutputWorld'); bg = wn.nodes.new('ShaderNodeBackground'); sky = wn.nodes.new('ShaderNodeTexSky')
for t in ('MULTIPLE_SCATTERING', 'NISHITA', 'HOSEK_WILKIE'):
    try: sky.sky_type = t; break
    except Exception: pass
for k, v in dict(sun_elevation=math.radians(38), sun_rotation=math.radians(215), altitude=300., air_density=1.2, dust_density=2.5, sun_intensity=.6).items():
    try: setattr(sky, k, v)
    except Exception: pass
bg.inputs['Strength'].default_value = .3
L(wn, sky.outputs[0], bg.inputs[0]); L(wn, bg.outputs[0], wo.inputs[0])
sunL = bpy.data.lights.new('Gunes', 'SUN'); sunL.energy = 4.2; sunL.angle = math.radians(1.5); sunL.color = (1, .95, .86)
sunO = bpy.data.objects.new('Gunes', sunL); sc.collection.objects.link(sunO)
def sun_dir(elev, rot):
    sunO.rotation_euler = (0, math.radians(90) - elev, rot)   # yaklaşık
sunO.rotation_euler = (math.radians(50), 0, math.radians(35))

# ---- arazi ----
TX, TZ, NX, NZ = 700., 1150., 420, 690
xs = np.linspace(-TX / 2, TX / 2, NX + 1); zs = np.linspace(-830, 320, NZ + 1)
if DEMK:
    TX = TZ = 2700.; NX = NZ = 540
    xs = np.linspace(-1350, 1350, NX + 1); zs = np.linspace(-1350, 1350, NZ + 1)
XX, ZZ = np.meshgrid(xs, zs); YY = np.asarray(height(XX, ZZ)).reshape(XX.shape)
verts = np.stack([XX.ravel(), -ZZ.ravel(), YY.ravel()], 1).astype(np.float32)
ii = np.arange((NZ + 1) * (NX + 1)).reshape(NZ + 1, NX + 1)
q = np.stack([ii[:-1, :-1], ii[:-1, 1:], ii[1:, 1:], ii[1:, :-1]], -1).reshape(-1, 4)
q = q[:, ::-1]   # normal yukarı
def mesh_from(name, v, faces, smooth=True):
    me = bpy.data.meshes.new(name); me.vertices.add(len(v)); me.vertices.foreach_set('co', v.ravel())
    nl = faces.shape[1]; me.loops.add(faces.size); me.loops.foreach_set('vertex_index', faces.ravel().astype(np.int32))
    me.polygons.add(len(faces)); me.polygons.foreach_set('loop_start', np.arange(0, faces.size, nl, dtype=np.int32))
    try: me.polygons.foreach_set('loop_total', np.full(len(faces), nl, np.int32))
    except Exception: pass
    me.update(calc_edges=True); me.validate()
    if smooth: me.shade_smooth()
    ob = bpy.data.objects.new(name, me); sc.collection.objects.link(ob); return ob
terrain = mesh_from('Arazi', verts, q)

from math import comb
def tun_route(kx, n=80):
    o = kx * 3.2
    if DEMK:
        ab = next((x for x in np.arange(-6, -500, -2.) if h1(x, 0) > 13), -60.)
        TS = (ab - 14) / -58.
    else:
        TS = SCL
    ctrl = [(-8, -78), ((-40 - o) * TS, -55), ((-58 - o) * TS, -20), ((-58 - o) * TS, 20), ((-40 - o) * TS, 55), (-8, 78)]; m = len(ctrl) - 1; out = []
    for j in range(n):
        t = j / (n - 1)
        x = sum(comb(m, i) * (1 - t) ** (m - i) * t ** i * ctrl[i][0] for i in range(m + 1))
        z = sum(comb(m, i) * (1 - t) ** (m - i) * t ** i * ctrl[i][1] for i in range(m + 1))
        out.append((x, z))
    return out
def xr_of(s):
    i, u = s['i'], s['u']
    if i == 2: return sm(.05, .3, u)
    if i == 3: return 1.
    if i == 7: return sm(0, .08, u) * (1 - sm(.3, .45, u))
    return 0.
RP = np.array(tun_route(1, 200))
VX, VZ = XX.ravel(), ZZ.ravel(); dmin = np.full(VX.shape, 1e9)
for k in range(0, len(RP)):
    dmin = np.minimum(dmin, np.hypot(VX - RP[k, 0], VZ - RP[k, 1]))
XM = (smv(34, 10, dmin) * smv(2, 6, YY.ravel())).astype(np.float32)
ca = terrain.data.color_attributes.new('xmask', 'FLOAT_COLOR', 'POINT')
cols = np.zeros((len(XM), 4), np.float32); cols[:, 0] = XM; cols[:, 1] = XM; cols[:, 2] = XM; cols[:, 3] = 1
ca.data.foreach_set('color', cols.ravel())
m, nt, bs = mat('Arazi')
tc = N(nt, 'ShaderNodeTexCoord'); sep = N(nt, 'ShaderNodeSeparateXYZ'); L(nt, tc.outputs['Object'], sep.inputs[0])
n1 = N(nt, 'ShaderNodeTexNoise', Scale=.012, Detail=8., Roughness=.6); L(nt, tc.outputs['Object'], n1.inputs['Vector'])
c1 = ramp(nt, [(0, hexc('#6e4f33')), (.4, hexc('#93714b')), (.65, hexc('#a98a62')), (1, hexc('#7f6142'))]); L(nt, n1.outputs['Fac'], c1.inputs[0])
# tabakalar
wv = N(nt, 'ShaderNodeTexWave', wave_type='BANDS', bands_direction='Z', Scale=.09 if not DEMK else .035, Distortion=3., Detail=4.); L(nt, tc.outputs['Object'], wv.inputs['Vector'])
wr = ramp(nt, [(0, (1, 1, 1, 1)), (.5, hexc('#9c8a72')), (1, (1, 1, 1, 1))]); L(nt, wv.outputs['Fac'], wr.inputs[0])
col = mixc(nt, .55, c1.outputs[0], wr.outputs[0], 'MULTIPLY')
# eğim: dik yerler koyu kaya
geo = N(nt, 'ShaderNodeNewGeometry'); gs = N(nt, 'ShaderNodeSeparateXYZ'); L(nt, geo.outputs['Normal'], gs.inputs[0])
sl = ramp(nt, [(.55, (1, 1, 1, 1)), (.92, (0, 0, 0, 1))]); L(nt, gs.outputs['Z'], sl.inputs[0])
col = mixc(nt, sl.outputs[0], col, hexc('#4a3626'))
# nehir kenarı yeşil + plato bozkır lekeleri
lowr = N(nt, 'ShaderNodeMapRange', **{'From Min': 3.5, 'From Max': .3}); L(nt, sep.outputs['Z'], lowr.inputs[0])
gn = N(nt, 'ShaderNodeTexNoise', Scale=.15, Detail=4.); L(nt, tc.outputs['Object'], gn.inputs['Vector'])
gm = N(nt, 'ShaderNodeMath', operation='MULTIPLY'); L(nt, lowr.outputs[0], gm.inputs[0]); L(nt, gn.outputs['Fac'], gm.inputs[1])
gm2 = N(nt, 'ShaderNodeMath', operation='MULTIPLY', use_clamp=True); L(nt, gm.outputs[0], gm2.inputs[0]); gm2.inputs[1].default_value = 1.8
col = mixc(nt, gm2.outputs[0], col, hexc('#5d6e34'))
pn = N(nt, 'ShaderNodeTexNoise', Scale=.03, Detail=3.); L(nt, tc.outputs['Object'], pn.inputs['Vector'])
pr = ramp(nt, [(.5, (0, 0, 0, 1)), (.62, (.45, .45, .45, 1))]); L(nt, pn.outputs['Fac'], pr.inputs[0])
col = mixc(nt, pr.outputs[0], col, hexc('#8c8a52'))
L(nt, col, bs.inputs['Base Color']); bs.inputs['Roughness'].default_value = .93
# kabartı: kaya + çakıl
v1 = N(nt, 'ShaderNodeTexVoronoi', Scale=.6); L(nt, tc.outputs['Object'], v1.inputs['Vector'])
n2 = N(nt, 'ShaderNodeTexNoise', Scale=1.6, Detail=10., Roughness=.7); L(nt, tc.outputs['Object'], n2.inputs['Vector'])
hs_ = N(nt, 'ShaderNodeMath', operation='ADD'); L(nt, v1.outputs['Distance'], hs_.inputs[0]); L(nt, n2.outputs['Fac'], hs_.inputs[1])
L(nt, bump(nt, hs_.outputs[0], .9, 2.), bs.inputs['Normal'])
outN = [n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL'][0]
at = N(nt, 'ShaderNodeAttribute', attribute_name='xmask'); xv = N(nt, 'ShaderNodeValue')
xv.outputs[0].default_value = 0.
for f in range(1, NF + 1, 2):
    xv.outputs[0].default_value = xr_of(S[f - 1]); xv.outputs[0].keyframe_insert('default_value', frame=f)
fm = N(nt, 'ShaderNodeMath', operation='MULTIPLY', use_clamp=True); L(nt, at.outputs['Fac'], fm.inputs[0]); L(nt, xv.outputs[0], fm.inputs[1])
tr_ = N(nt, 'ShaderNodeBsdfTransparent'); lw = N(nt, 'ShaderNodeLayerWeight', Blend=.35)
em = N(nt, 'ShaderNodeEmission', Strength=1.2); em.inputs['Color'].default_value = hexc('#8fd6ff')
g1 = N(nt, 'ShaderNodeMixShader'); L(nt, lw.outputs['Facing'], g1.inputs[0]); L(nt, tr_.outputs[0], g1.inputs[1]); L(nt, em.outputs[0], g1.inputs[2])
g2 = N(nt, 'ShaderNodeMixShader', Fac=.18); g2.inputs[0].default_value = .18; L(nt, g1.outputs[0], g2.inputs[1]); L(nt, bs.outputs[0], g2.inputs[2])
mx = N(nt, 'ShaderNodeMixShader'); L(nt, fm.outputs[0], mx.inputs[0]); L(nt, bs.outputs[0], mx.inputs[1]); L(nt, g2.outputs[0], mx.inputs[2])
L(nt, mx.outputs[0], outN.inputs[0])
terrain.data.materials.append(m)

# çalılar (nehir kenarı + seyrek plato)
bush_m, bnt, bbs = mat('Cali'); bbs.inputs['Base Color'].default_value = hexc('#4a5a2a'); bbs.inputs['Roughness'].default_value = .9
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=.7, location=(0, 0, -500)); bush = bpy.context.active_object; bush.name = 'cali'
bush.scale = (1, 1, .7); bush.data.materials.append(bush_m)
vg = terrain.vertex_groups.new(name='cali')
Yv = YY.ravel(); dv = np.abs(XX.ravel() - riverX(ZZ.ravel())) if not DEMK else np.zeros_like(Yv)
wgt = np.clip((4 - Yv) / 4, 0, 1) * (dv < 30) * 1.0 + (Yv > 22) * .08 * (hashv(XX.ravel(), ZZ.ravel()) > .5)
for k in np.nonzero(wgt > .01)[0]: vg.add([int(k)], float(wgt[k]), 'REPLACE')
ps = terrain.modifiers.new('cali', 'PARTICLE_SYSTEM').particle_system; pst = ps.settings
pst.type = 'HAIR'; pst.count = 26000; pst.use_advanced_hair = True; pst.render_type = 'OBJECT'; pst.instance_object = bush
pst.particle_size = 1.3; pst.size_random = .6; pst.use_rotations = True; pst.rotation_mode = 'NOR'; pst.phase_factor_random = 2.
pst.hair_length = 1.; ps.vertex_group_density = 'cali'; pst.emit_from = 'FACE'; pst.use_emit_random = True

# ---- su malzemesi ----
def water_mat(name, col='#0d3340'):
    m, nt, bs = mat(name)
    bs.inputs['Base Color'].default_value = hexc(col); bs.inputs['Roughness'].default_value = .04
    try: bs.inputs['IOR'].default_value = 1.33
    except Exception: pass
    tc = N(nt, 'ShaderNodeTexCoord'); mp = N(nt, 'ShaderNodeMapping'); L(nt, tc.outputs['Object'], mp.inputs['Vector'])
    n = N(nt, 'ShaderNodeTexNoise', noise_dimensions='4D', Scale=.35, Detail=6.); L(nt, mp.outputs[0], n.inputs['Vector'])
    n.inputs['W'].default_value = 0; n.inputs['W'].keyframe_insert('default_value', frame=1)
    n.inputs['W'].default_value = TOTAL * .25; n.inputs['W'].keyframe_insert('default_value', frame=NF)
    for fc in nt.animation_data.action.fcurves if nt.animation_data and nt.animation_data.action and hasattr(nt.animation_data.action, 'fcurves') else []:
        for k in fc.keyframe_points: k.interpolation = 'LINEAR'
    L(nt, bump(nt, n.outputs['Fac'], .25, .3), bs.inputs['Normal'])
    return m
WM = water_mat('Su'); WL = water_mat('Gol', '#0a2c38')

def strip(name, z0, z1, y=.15, w=VW + 2):
    n = max(2, int((z1 - z0) / 4)); zz = np.linspace(z0, z1, n + 1); xx = riverX(zz)
    v = np.zeros(((n + 1) * 2, 3), np.float32)
    v[0::2] = np.stack([xx - w, -zz, np.full_like(zz, y)], 1); v[1::2] = np.stack([xx + w, -zz, np.full_like(zz, y)], 1)
    f = np.array([[2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2] for i in range(n)])
    ob = mesh_from(name, v, f); ob.data.materials.append(WM); return ob
def grid_mesh(name, vmask, hgt, fsel, mat_, anyc=False, zmax=None):
    """Arazi ızgarasında maskedeki yüzlerden ağ (anyc: köşelerden biri yeterli)."""
    ok = vmask.reshape(NZ + 1, NX + 1)
    fm = (ok[:-1, :-1] | ok[:-1, 1:] | ok[1:, 1:] | ok[1:, :-1]) if anyc else (ok[:-1, :-1] & ok[:-1, 1:] & ok[1:, 1:] & ok[1:, :-1])
    fm = fm & fsel
    fi = np.nonzero(fm.ravel())[0]
    if len(fi) == 0: fi = np.array([0])
    faces = q[fi]; used = np.unique(faces); remap = np.full(len(verts), -1, np.int64); remap[used] = np.arange(len(used))
    v = verts[used].copy(); v[:, 2] = hgt.ravel()[used]
    if zmax is not None: v[:, 1] = np.maximum(v[:, 1], -zmax.ravel()[used])   # Blender Y = -z: suyu baraj yüzünde kes
    ob = mesh_from(name, v.astype(np.float32), remap[faces]); ob.data.materials.append(mat_); return ob
if not DEMK:
    rUp = strip('NehirUst', -830, -48); rMid = strip('NehirOrta', -48, 48); rDn = strip('NehirAlt', 48, 320)
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 450, 0)); lake = bpy.context.active_object; lake.name = 'Gol'
    lake.scale = (700, 900, 1); lake.data.materials.append(WL)   # y: 0..900 (memba)
else:
    from scipy import ndimage as _ndi
    wv = DEMO.mask(DEMO.water, XX.ravel(), ZZ.ravel()).reshape(YY.shape)
    wv = _ndi.binary_dilation(wv, iterations=2)
    wl = _ndi.minimum_filter(np.where(wv, YY, 1e4), size=7) + .3       # düz su yüzü: kıyıyı arazi keser
    wl = np.where(wv, np.minimum(wl, YY + .3), YY - 1)
    fz = (ZZ[:-1, :-1] + ZZ[1:, 1:]) / 2
    rUp = grid_mesh('NehirUst', wv.ravel(), wl, fz < -48, WM, True)
    rMid = grid_mesh('NehirOrta', wv.ravel(), wl, np.abs(fz) <= 48, WM, True)
    rDn = grid_mesh('NehirAlt', wv.ravel(), wl, fz > 48, WM, True)
    from scipy import ndimage as _ndi
    footv = DEMO.mask(DEMO.foot, XX.ravel(), ZZ.ravel()).reshape(YY.shape)
    # göl baraj yüzüne kadar gelsin: yalnız gövdenin memba yüzünden mansaba kalan kısmı engel
    # (eski hâli tüm taban izini dışlıyordu → su setten ~650 m geride kalıyordu)
    _SAG = LEN * .11 if TIP == 'kemer' else 0.
    _xr = np.clip(XX / (LEN / 2 + 3), -1, 1)
    zface = -_SAG * (1 - _xr ** 2)
    engel = footv & (ZZ > zface - .4)
    lm = (YY < LTOP - .03) & ~engel
    lab, _n = _ndi.label(lm)
    si = np.argmin(np.hypot(XX, ZZ + 160)); sid = lab.ravel()[si]
    lmask = (lab == sid) if sid > 0 else lm
    lmask = _ndi.binary_dilation(lmask, iterations=2) & ~engel
    lake = grid_mesh('Gol', lmask.ravel(), np.zeros_like(YY), np.ones((NZ, NX), bool), WL, anyc=True, zmax=zface - .15)

# ---- malzemeler: kaya dolgu, kil, beton, asfalt, çelik ----
def rock_mat(name, c0, c1, scale=1.4, bstr=.8):
    m, nt, bs = mat(name); tc = N(nt, 'ShaderNodeTexCoord')
    v = N(nt, 'ShaderNodeTexVoronoi', Scale=scale); L(nt, tc.outputs['Object'], v.inputs['Vector'])
    n = N(nt, 'ShaderNodeTexNoise', Scale=6., Detail=8.); L(nt, tc.outputs['Object'], n.inputs['Vector'])
    r = ramp(nt, [(0, hexc(c0)), (1, hexc(c1))]); L(nt, v.outputs['Color'], r.inputs[0])
    col = mixc(nt, .35, r.outputs[0], n.outputs['Color'], 'OVERLAY')
    L(nt, col, bs.inputs['Base Color']); bs.inputs['Roughness'].default_value = .95
    hh = N(nt, 'ShaderNodeMath', operation='ADD'); L(nt, v.outputs['Distance'], hh.inputs[0]); L(nt, n.outputs['Fac'], hh.inputs[1])
    L(nt, bump(nt, hh.outputs[0], bstr, .6), bs.inputs['Normal']); return m
M_ROCK = rock_mat('KayaDolgu', '#5f5b55', '#a49d92')
M_CLAY = rock_mat('Kil', '#4e3522', '#7b5538', 3., .3)
M_FRESH = rock_mat('TazeDolgu', '#8b7f6c', '#b8ab95', 2., .4)
def plain(name, c, r=.7, met=0., em=None, es=0.):
    m, nt, bs = mat(name); bs.inputs['Base Color'].default_value = hexc(c); bs.inputs['Roughness'].default_value = r; bs.inputs['Metallic'].default_value = met
    if em: bs.inputs['Emission Color'].default_value = hexc(em); bs.inputs['Emission Strength'].default_value = es
    return m
M_CONC = rock_mat('Beton', '#8e8a83', '#aaa59c', 8., .08)
M_ASPH = plain('Asfalt', '#2f2f31', .85)
M_STEEL = plain('Celik', '#59606a', .35, .9)
M_YEL = plain('Sari', '#e0a100', .45, .1)
M_ROOF = plain('Cati', '#8a3324', .6)
M_GLASS = plain('Cam', '#2a3e4f', .1, .5)
M_TURB = plain('Turbin', '#e8b21a', .3, .7)
M_GEN = plain('Jen', '#2d62b8', .35, .6)
M_RED = plain('Kirmizi', '#b52a1c', .5)

def box(name, size, loc, m, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = bpy.context.active_object; o.name = name
    o.scale = size; o.data.materials.append(m); return o

def trap_slab(name, y0, y1, halfTop, su, sd, htop, length, m, xoff=0.):
    """y0..y1 arasında baraj kesiti dilimi (x boyunca length)."""
    def ext(y): return (halfTop + su * (htop - y), halfTop + sd * (htop - y))   # memba, mansap yarı genişlik
    u0, d0 = ext(y0); u1, d1 = ext(y1)
    # three z: memba = -z ; Blender Y = -z → memba = +Y
    prof = [(u0, y0), (-d0, y0), (-d1, y1), (u1, y1)]    # (BlenderY, Z)
    L2 = length / 2; v = []
    for X in (-L2 + xoff, L2 + xoff):
        for (Y, Z) in prof: v.append((X, Y, Z))
    f = [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]
    me = bpy.data.meshes.new(name); me.from_pydata(v, [], f); me.update()
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); o.data.materials.append(m)
    o.location.z = 0; return o

# ---------------- anahtar kare yardımcıları ----------------
def key_vis(o, vis):
    """vis: kare başına bool listesi (len NF). Değişimlerde hide_render anahtarları."""
    prev = None
    for f, v in enumerate(vis, 1):
        if v != prev:
            o.hide_render = not v; o.hide_viewport = not v
            o.keyframe_insert('hide_render', frame=f); o.keyframe_insert('hide_viewport', frame=f); prev = v
def key_seq(o, path, vals, idx=-1, step=1):
    for f in range(1, NF + 1, step):
        v = vals(f)
        if idx >= 0: getattr(o, path)[idx] = v; o.keyframe_insert(path, index=idx, frame=f)
        else: setattr(o, path, v); o.keyframe_insert(path, frame=f)
def linear_all():
    for ob in list(bpy.data.objects) + list(bpy.data.materials) + list(bpy.data.lights) + list(bpy.data.worlds):
        ad = getattr(ob, 'animation_data', None)
        trees = [ad] + ([ob.node_tree.animation_data] if getattr(ob, 'node_tree', None) and ob.node_tree.animation_data else [])
        for a in trees:
            if not a or not a.action: continue
            act = a.action
            fcs = list(getattr(act, 'fcurves', []) or [])
            if not fcs:
                try:
                    for lay in act.layers:
                        for strp in lay.strips:
                            for cb in strp.channelbags: fcs += list(cb.fcurves)
                except Exception: pass
            for fc in fcs:
                for k in fc.keyframe_points:
                    k.interpolation = 'CONSTANT' if fc.data_path in ('hide_render', 'hide_viewport') else 'LINEAR'

# ---------------- baraj gövdesi (katman katman) ----------------
NL = 38
KX1 = min(KX1, LEN / 2 + 4) if TIP == 'karma' else KX1
if TAM: KX0, KX1 = -LEN / 2 - 3, LEN / 2 + 3
SAG = LEN * .11 if TIP == 'kemer' else 0.   # kemerin membaya doğru sehimi
RLEN, RX = (LEN, 0.) if TIP != 'karma' else (LEN / 2 + 5 + KX0, (-(LEN / 2 + 5) + KX0) / 2)   # kaya dolgu uzunluğu / merkezi
lay = [(-2 + k * (HD + 2) / NL, -2 + (k + 1) * (HD + 2) / NL) for k in range(NL)]
for k, (y0, y1) in enumerate(lay if not TAM else []):
    o = trap_slab(f'Govde{k:02d}', y0, y1, CW / 2, SU, SD, HD, RLEN, M_ROCK, RX)
    vis = [s['hs'] >= y1 - 1e-3 for s in S]; key_vis(o, vis)
    fresh = next((f for f in range(2, NF + 1) if vis[f - 1] and not vis[f - 2] and S[f - 1]['i'] in (3, 4, 5)), None)
    if fresh:
        o2 = trap_slab(f'Taze{k:02d}', y1 - .02, y1 + .03, CW / 2, SU, SD, HD, RLEN - 2, M_FRESH, RX)
        key_vis(o2, [fresh <= f < fresh + 30 and S[f - 1]['hs'] < y1 + .6 for f in range(1, NF + 1)])
CL = 30 if TIP not in ('cfrd', 'agirlik', 'kemer') else 0
for k in range(CL):
    y0 = -2 + k * (HD + 2.05) / CL; y1 = y0 + (HD + 2.05) / CL
    o = trap_slab(f'Cekirdek{k:02d}', y0, y1 + .01, .5, .33, .33, HD + .05, RLEN - .5, M_CLAY, RX)
    key_vis(o, [s['hc'] >= y1 - 1e-3 for s in S])
crest = box('Kret', (RLEN, CW * .8, .3), (RX, 0, HD + .15 - (500 if TAM else 0)), M_ASPH); key_vis(crest, [s['hs'] >= HD - .01 for s in S])
for sgn in ((-1, 1) if not TAM else ()):
    r = box('Korkuluk', (RLEN, .12, .5), (RX, sgn * CW * .45, HD + .5), M_CONC); key_vis(r, [s['hs'] >= HD - .01 for s in S])
if TIP == 'cfrd':
    # ön yüz beton plakaları: gövde tamamlanınca şerit şerit, aşağıdan yukarı kaplanır
    def u_(y): return CW / 2 + SU * (HD - y)
    def face_piece(name, x0, x1, y0, y1):
        prof = [(u_(y0) + .45, y0), (u_(y0) - .05, y0), (u_(y1) - .05, y1), (u_(y1) + .45, y1)]; v = []
        for X in (x0, x1):
            for (Y, Z) in prof: v.append((X, Y, Z))
        f = [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]
        me = bpy.data.meshes.new(name); me.from_pydata(v, [], f); me.update()
        o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); o.data.materials.append(M_CONC); return o
    def pf_of(s):
        i, u = s['i'], s['u']
        if i == 5: return sm(.35, 1, u) * .75
        if i == 6: return lerp(.75, 1, sm(0, .6, u))
        return 1. if s['hs'] >= HD - .01 and i not in (1, 2, 3, 4, 5) else 0.
    NP, NK = 25, 6; pw = LEN / NP
    for j in range(NP):
        for k in range(NK):
            y0 = -2 + k * (HD + 2) / NK; y1 = y0 + (HD + 2) / NK
            o = face_piece(f'OnYuz{j:02d}_{k}', -LEN / 2 + j * pw + .06, -LEN / 2 + (j + 1) * pw - .06, y0, y1 - .01)
            idx = j * NK + k
            key_vis(o, [pf_of(s) * NP * NK > idx for s in S])
if BET:
    # beton ağırlık bölümü: bloklar (monolit) kademeli yükselir
    def conc_slab(name, y0, y1, x0, x1):
        dn = lambda y: -(1 + KAL * (HD - y))
        prof = [(1., y0), (dn(y0), y0), (dn(y1), y1), (1., y1)]; v = []
        for X in (x0, x1):
            for (Y, Z) in prof: v.append((X, Y, Z))
        if SAG: v = [(X, Y + SAG * (1 - (X / (LEN / 2 + 3)) ** 2), Z) for (X, Y, Z) in v]
        f = [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]
        me = bpy.data.meshes.new(name); me.from_pydata(v, [], f); me.update()
        o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); o.data.materials.append(M_CONC); return o
    NBk = 11 if not TAM else max(11, int((KX1 - KX0) / 6.5)); bw = (KX1 - KX0) / NBk
    for j in range(NBk):
        off = 1.7 * math.sin(j * 1.9 + .7)
        hb = [HD if s['hs'] >= HD - .01 else clamp(s['hs'] * 1.05 + off - .3, -2, HD) for s in S]
        for k in range(19):
            y0, y1 = -2 + k, -1 + k
            o = conc_slab(f'Blok{j:02d}_{k:02d}', y0, y1 - .02, KX0 + j * bw + .08, KX0 + (j + 1) * bw - .08)
            key_vis(o, [h >= y1 - 1e-3 for h in hb])
    cc = box('BetonKret', (KX1 - KX0, 2., .3), ((KX0 + KX1) / 2, 0, HD + .15 - (500 if SAG else 0)), M_ASPH); key_vis(cc, [s['hs'] >= HD - .01 for s in S])
# memba yüzü: beton/taş kaplama şeridi (su tarafı)
# batardolar
cofU = trap_slab('BatardoMemba', -1, 3.2, .8, 1.6, 1.6, 3.2, 75 * SCL * 1.3, M_FRESH); cofU.location.y = 50
cofD = trap_slab('BatardoMansap', -1, 2.4, .8, 1.6, 1.6, 2.4, 75 * SCL * 1.3, M_FRESH); cofD.location.y = -50
for o in (cofU, cofD):
    key_vis(o, [s['cof'] > .02 for s in S]); key_seq(o, 'scale', lambda f: max(.02, S[f - 1]['cof']), idx=2, step=2)

# ---------------- derivasyon: tünel ağızları + akış oku ----------------
def tube(name, pts, r, m, res=64):
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 4; cu.resolution_u = 12
    sp = cu.splines.new('POLY' if len(pts) > 6 else 'NURBS'); sp.points.add(len(pts) - 1)
    for p, c in zip(sp.points, pts): p.co = (*c, 1)
    if sp.type == 'NURBS': sp.use_endpoint_u = True; sp.order_u = 4
    o = bpy.data.objects.new(name, cu); sc.collection.objects.link(o); o.data.materials.append(m); return o
# akış oku: tünel güzergâhının arazi üstüne izdüşümü (parlayan, hareketli çizgi)
m, nt, bs = mat('Akis'); bs.inputs['Base Color'].default_value = hexc('#2aa8ff'); bs.inputs['Emission Color'].default_value = hexc('#3ab8ff')
tcA = N(nt, 'ShaderNodeTexCoord'); mpA = N(nt, 'ShaderNodeMapping'); L(nt, tcA.outputs['UV'] if 'UV' in tcA.outputs else tcA.outputs['Generated'], mpA.inputs['Vector'])
wA = N(nt, 'ShaderNodeTexWave', wave_type='BANDS', bands_direction='X', Scale=6.); L(nt, tcA.outputs['Generated'], wA.inputs['Vector'])
wA.inputs['Phase Offset'].default_value = 0; wA.inputs['Phase Offset'].keyframe_insert('default_value', frame=1)
wA.inputs['Phase Offset'].default_value = -TOTAL * 6; wA.inputs['Phase Offset'].keyframe_insert('default_value', frame=NF)
emA = N(nt, 'ShaderNodeMath', operation='MULTIPLY'); L(nt, wA.outputs['Fac'], emA.inputs[0]); emA.inputs[1].default_value = 3.
L(nt, emA.outputs[0], bs.inputs['Emission Strength'])
M_FLOW = m
M_WFLOW = M_FLOW
for kx in range(3):
    rp = tun_route(kx, 70); pts = []
    for j, (x, z) in enumerate(rp):
        yy = 1.4 if 3 < j < len(rp) - 4 else .9
        pts.append(B(x, yy, z))
    tb = tube(f'TunelSu{kx}', pts, 1.05, M_WFLOW)
    key_vis(tb, [s['i'] in (2, 3, 7) and s['tun'] > .3 and s['closed'] < .5 for s in S])
    for j in range(4, len(rp) - 4, 3):     # beton kaplama halkaları
        x, z = rp[j]; x2, z2 = rp[j + 1]; ang = math.atan2(-(z2 - z), x2 - x)
        bpy.ops.mesh.primitive_torus_add(major_radius=1.45, minor_radius=.32, major_segments=20, minor_segments=6, location=B(x, 1.4, z))
        r = bpy.context.active_object; r.rotation_euler = (0, math.radians(90), ang); r.data.materials.append(M_CONC)
        key_vis(r, [s['i'] in (2, 3, 7) and s['tun'] > .05 for s in S])
for zz in (-78, 78):
    p = bpy.ops.mesh.primitive_torus_add(major_radius=3.2, minor_radius=.7, location=B(-12, .3, zz), rotation=(0, math.radians(90), 0))
    po = bpy.context.active_object; po.data.materials.append(M_CONC); po.scale = (1, 1, 1)
    key_vis(po, [s['tun'] > .02 or (s['i'] >= 3 and s['i'] <= 7) for s in S])

# ---------------- santral + cebri borular + türbinler ----------------
PX, PZ = (4., 44.) if not BET else ((17., 22.) if TIP == 'karma' else (-LEN * .12, 7 + KAL * 19 + 4))
PW = max(34., NTU * 4.15 + 4)   # santral genişliği
phc = bpy.data.collections.new('Santral'); sc.collection.children.link(phc)
def link(o, c=phc):
    for cc in o.users_collection: cc.objects.unlink(o)
    c.objects.link(o); return o
walls = []
walls.append(link(box('SantralArka', (PW, .6, 7), B(PX, 3.5, PZ - 5.2), M_CONC)))
walls.append(link(box('SantralSol', (.6, 11, 7), B(PX - PW / 2, 3.5, PZ), M_CONC)))
walls.append(link(box('SantralSag', (.6, 11, 7), B(PX + PW / 2, 3.5, PZ), M_CONC)))
floor = link(box('SantralTaban', (PW, 11, .4), B(PX, .2, PZ), M_CONC))
front = link(box('SantralOn', (PW, .6, 7), B(PX, 3.5, PZ + 5.2), M_CONC))
roof = link(box('SantralCati', (PW + 1, 12, .6), B(PX, 7.3, PZ), M_ROOF))
wins = []
NW = int(PW / 3.4)
for i in range(NW): wins.append(link(box(f'Pencere{i}', (2.2, .2, 2.4), B(PX - (NW - 1) * 3.3 / 2 + i * 3.3, 4.6, PZ + 5.55), M_GLASS)))
tail = strip('Kuyruksuyu', PZ + 6, PZ + 14, .25, PW / 2); tail.location.x = PX
turbs = []
for i in range(NTU):
    x = PX - (NTU - 1) * 4.15 / 2 + i * 4.15
    hub = link(box(f'Turbin{i}', (1, 1, 1), B(x, 1.6, PZ), M_TURB))
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=1.35, depth=1.6, location=B(x, 3.4, PZ)); gen = link(bpy.context.active_object); gen.data.materials.append(M_GEN)
    bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=1.2, depth=.9, location=B(x, 1.6, PZ)); run = link(bpy.context.active_object); run.data.materials.append(M_TURB)
    bpy.data.objects.remove(hub)
    turbs.append((gen, run))
# cebri borular (mansap yüzünde, gerçek barajdaki gibi açıkta)
pens = []
for i in range(NTU):
    x = PX - (NTU - 1) * 4.15 / 2 + i * 4.15; pts = []
    for j in range(21):
        if BET:
            z = lerp(1 + KAL * 5, PZ - 5.5, j / 20) - SAG * (1 - (x / (LEN / 2 + 3)) ** 2) * (1 - j / 20); yy = HD - (z - 1 + SAG * (1 - (x / (LEN / 2 + 3)) ** 2)) / KAL
        else:
            z = lerp(-1.5, PZ - 5.5, j / 20); yy = HD - .2 - (z - CW / 2) / SD if z > CW / 2 else HD - .2
        yy = max(yy, 1.4) + .6
        pts.append(B(x, yy, z))
    pens.append(tube(f'CebriBoru{i}', pts, .6, M_STEEL))
for o in walls + [floor, roof, front] + wins + [tail] + [g for t in turbs for g in t] + pens:
    pass
for o in walls + [floor]: key_vis(o, [s['ph'] > .3 for s in S])
for o in [front, roof] + wins: key_vis(o, [s['ph'] > .3 and not s['roof'] for s in S])
key_vis(tail, [s['ph'] > .9 for s in S])
for o in pens: key_vis(o, [s['hs'] >= HD - .01 and s['ph'] > .5 for s in S])
for k, (gen, run) in enumerate(turbs):
    key_vis(gen, [s['ph'] > .3 for s in S]); key_vis(run, [s['ph'] > .3 for s in S])
    for f in range(1, NF + 1, 6):
        run.rotation_euler[2] = (f / FPS) * 4 + k; run.keyframe_insert('rotation_euler', index=2, frame=f)

# ---------------- dolusavak (sağ yamaç) ----------------
spl = []
if not BET:
    pts = []
    for j in range(26):
        z = lerp(-16, 80, j / 25); pts.append([62 * SCL, max(h1(62 * SCL, z), 0) + .5, z])
    for j in range(1, len(pts)): pts[j][1] = min(pts[j][1], pts[j - 1][1])
    for j in range(len(pts) - 1):
        a, b = np.array(B(*pts[j])), np.array(B(*pts[j + 1])); c = (a + b) / 2; d = b - a; ln = np.linalg.norm(d)
        ang = math.atan2(d[2], -d[1])
        o = box(f'Dolusavak{j}', (14, ln + .2, .5), tuple(c), M_CONC, rot=(ang, 0, 0)); spl.append(o)
        for sx in (-7.2, 7.2): spl.append(box(f'DsDuvar{j}{sx}', (.5, ln + .2, 2.2), (c[0] + sx, c[1], c[2] + .9), M_CONC, rot=(ang, 0, 0)))
    for g in range(6): spl.append(box(f'Kapak{g}', (2., .6, 4.), B(62 * SCL - 5.8 + g * 2.3, pts[0][1] + 2.2, -16), M_STEEL))
else:
    # beton gövde üstünde kapaklı dolusavak + mansap yüzünde oluk
    sx0, sx1 = (34., 45.) if not TAM else (KX1 - 34., KX1 - 20.); ang = math.atan2(1, KAL)
    L_ = math.hypot(KAL * (HD + 1), HD + 1); cz = 1 + KAL * (HD + 1) / 2 - SAG * (1 - ((sx0 + sx1) / 2 / (LEN / 2 + 3)) ** 2); cy = HD - (HD + 1) / 2
    spl.append(box('Oluk', (sx1 - sx0, L_, .5), ((sx0 + sx1) / 2, -cz, cy + .3), M_CONC, rot=(ang, 0, 0)))
    for xx in (sx0, sx1): spl.append(box('OlukDuvar', (.5, L_, 2.2), (xx, -cz, cy + 1.2), M_CONC, rot=(ang, 0, 0)))
    for g in range(5):
        x = sx0 + .9 + g * 2.2; yb = SAG * (1 - (x / (LEN / 2 + 3)) ** 2); spl.append(box(f'Kapak{g}', (1.7, .5, 3.), (x, .2 + yb, HD + 1.6), M_STEEL))
        spl.append(box(f'Ayak{g}', (.5, 2.4, 4.4), (x + 1.1, yb, HD + 2.2), M_CONC))
    spl.append(box('Sicrama', (sx1 - sx0, 3, 1.2), ((sx0 + sx1) / 2, -(1 + KAL * (HD + 2)) - 1 + SAG * (1 - ((sx0 + sx1) / 2 / (LEN / 2 + 3)) ** 2), -.6), M_CONC))
for o in spl: key_vis(o, [s['spill'] > .5 for s in S])

# ---------------- kamyonlar ----------------
def truck(name):
    bpy.ops.object.empty_add(location=(0, 0, -100)); e = bpy.context.active_object; e.name = name
    parts = [box(name + 'k', (1.1, 1.2, 1.0), (1.0, 0, .9), M_YEL), box(name + 'd', (2.2, 1.3, .9), (-.6, 0, 1.0), M_YEL),
             box(name + 'c', (3.4, 1.2, .3), (0, 0, .35), M_STEEL), box(name + 'l', (2.0, 1.1, .25), (-.6, 0, 1.55), M_FRESH)]
    for p in parts: p.parent = e
    return e, parts
NT = 34; trucks = []
hashp = lambda k, j: (math.sin(k * 127.1 + j * 311.7) * 43758.5453) % 1
for k in range(NT):
    e, parts = truck(f'Kamyon{k}'); trucks.append(e)
    vis = [s['trucks'] > .5 for s in S]
    for p in parts: key_vis(p, vis)
    for f in range(1, NF + 1, 2):
        s = S[f - 1]
        if s['trucks'] < .02 and not (f > 1 and S[f - 2]['trucks'] > .02): continue
        t = f / FPS; hs = max(s['hs'], -1.5); wS = CW + (SU + SD) * (HD - hs)
        lane = (k % 4) / 3 - .5; dr = 1 if k % 2 else -1
        x = ((hashp(k, 3) * 120 + dr * t * 7) % 120) - 60 if not BET else ((hashp(k, 3) * 60 + dr * t * 6) % 60) - 78
        zc = ((SD - SU) * (HD - hs)) / 2 + lane * wS * .7
        if TAM:
            x = ((hashp(k, 3) * LEN + dr * t * 6) % LEN) - LEN / 2
            zc = KAL * (HD - hs) / 2 - SAG * (1 - (x / (LEN / 2 + 3)) ** 2) + lane * (1.5 + KAL * (HD - hs)) * .6
        e.location = B(x, hs + .05, zc); e.rotation_euler[2] = 0 if dr > 0 else math.pi
        e.keyframe_insert('location', frame=f); e.keyframe_insert('rotation_euler', index=2, frame=f)
# ekskavatörler (kret üstünde sabit, kol oynar)
# ---------------- vinçler ----------------
CR = ((PX - 6, 36, .6, 18), (PX + 16, 37, -.9, 18)) if not BET else (((2, -9, .6, 28), (22, -9, -.9, 28), (40, -9, 1.4, 28)) if TIP == 'karma' else tuple((x, -9 - SAG, (.6, -.9, 1.4, -.5)[i % 4], 28) for i, x in enumerate(np.linspace(KX0 * .7, KX1 * .7, 4))))
for (x, z, r, hh) in CR:
    bpy.ops.object.empty_add(location=B(x, max(0, h1(x, z)), z)); c = bpy.context.active_object
    ps_ = [box('VincD', (.7, .7, hh), (0, 0, hh / 2), M_YEL), box('VincK', (22, .6, .6), (6, 0, hh), M_YEL), box('VincC', (1.3, 1.3, 1.1), (0, 0, hh - .8), M_STEEL),
           box('VincA', (2.5, 1.5, 1.5), (-5, 0, hh - .2), M_CONC)]
    cv = [s['cranes'] > .5 or (BET and 3 <= s['i'] <= 6) for s in S]
    for p in ps_: p.parent = c; key_vis(p, cv)
    for f in range(1, NF + 1, 8): c.rotation_euler[2] = r + math.sin(f / FPS * .4) * .6; c.keyframe_insert('rotation_euler', index=2, frame=f)

# ---------------- iletim hattı ----------------
tw = []
for i in range(7):
    z = 70 + i * 34; x = 30 + i * 9; y = h1(x, z)
    tw.append((x, y, z))
    o = []
    for sx in (-1, 1):
        for sz in (-1, 1):
            o.append(box('Ayak', (.25, .25, 13), B(x + sx * 1.1, y + 6.4, z + sz * 1.1), M_STEEL, rot=(sz * .09, -sx * .09, 0)))
    o.append(box('Kol', (8, .3, .3), B(x, y + 12.5, z), M_STEEL)); o.append(box('Kol2', (5.5, .3, .3), B(x, y + 10, z), M_STEEL))
    for p in o: key_vis(p, [s['pow'] > .01 for s in S])
m, nt, bs = mat('Enerji'); bs.inputs['Base Color'].default_value = hexc('#ffb02e'); bs.inputs['Emission Color'].default_value = hexc('#ffa020')
wE = N(nt, 'ShaderNodeTexWave', wave_type='BANDS', bands_direction='X', Scale=4.); tE = N(nt, 'ShaderNodeTexCoord'); L(nt, tE.outputs['Generated'], wE.inputs['Vector'])
wE.inputs['Phase Offset'].default_value = 0; wE.inputs['Phase Offset'].keyframe_insert('default_value', frame=1)
wE.inputs['Phase Offset'].default_value = -TOTAL * 10; wE.inputs['Phase Offset'].keyframe_insert('default_value', frame=NF)
mE = N(nt, 'ShaderNodeMath', operation='MULTIPLY'); L(nt, wE.outputs['Fac'], mE.inputs[0]); mE.inputs[1].default_value = 12.; L(nt, mE.outputs[0], bs.inputs['Emission Strength'])
M_POW = m
for dx in (-3.5, 0, 3.5):
    pts = [B(PX + dx * .6, 7.5, PZ)] + [B(x + dx, y + 12.4, z) for (x, y, z) in tw]
    dense = []
    for a, b in zip(pts[:-1], pts[1:]):
        for j in range(12):
            t = j / 12; p = [lerp(a[q], b[q], t) for q in range(3)]; p[2] -= math.sin(math.pi * t) * 1.2; dense.append(tuple(p))
    dense.append(pts[-1]); cb = tube('Hat', dense, .12, M_POW); key_vis(cb, [s['pow'] > .01 for s in S])

# ---------------- nehir / göl / gün ışığı anahtarları ----------------
key_vis(rMid, [s['mid'] > .5 for s in S])
key_vis(lake, [s['lake'] > .25 for s in S])
key_seq(lake, 'location', lambda f: max(S[f - 1]['lake'] * LTOP / 15.6, .2), idx=2, step=1)
def sun_at(f):
    g = S[f - 1]['gold']; return g
for f in range(1, NF + 1, 4):
    g = S[f - 1]['gold']
    sunO.rotation_euler = (math.radians(lerp(50, 76, g)), 0, math.radians(lerp(35, 70, g))); sunO.keyframe_insert('rotation_euler', frame=f)
    sunL.color = (1, lerp(.95, .72, g), lerp(.86, .48, g)); sunL.keyframe_insert('color', frame=f)
    try:
        sky.sun_elevation = math.radians(lerp(38, 12, g)); sky.keyframe_insert('sun_elevation', frame=f)
    except Exception: pass

# ---------------- kamera ----------------
cam = bpy.data.cameras.new('Kam'); cam.lens_unit = 'FOV'; cam.sensor_fit = 'VERTICAL'; cam.angle = math.radians(55)
cam.clip_start = .5; cam.clip_end = 4000
camO = bpy.data.objects.new('Kam', cam); sc.collection.objects.link(camO); sc.camera = camO
bpy.ops.object.empty_add(location=(0, 0, 0)); tgt = bpy.context.active_object; tgt.name = 'Hedef'
tr = camO.constraints.new('TRACK_TO'); tr.target = tgt; tr.track_axis = 'TRACK_NEGATIVE_Z'; tr.up_axis = 'UP_Y'
V = lambda x, y, z: (x, y, z)
CAM = [
  [V(40, 72, 195), V(0, 8, -60), V(18, 48, 122), V(0, 8, -30)],
  [V(0, 125, 265), V(0, 0, -40), V(15, 55, 140), V(0, 2, 0)],
  [V(-70, 125, 175), V(-30, 0, 0), V(-95, 95, 80), V(-30, 0, -10)],
  [V(26, 30, 96), V(0, 4, 0), V(-20, 32, 86), V(0, 5, 0)],
  [V(32, 38, 82), V(0, 7, 0), V(-26, 40, 72), V(0, 9, 0)],
  [V(0, 72, 172), V(0, 9, 0), V(34, 60, 120), V(0, 13, 0)],
  [V(22, 30, 112), V(4, 3, 44), V(-10, 38, 100), V(4, 3, 44)],
  [V(0, 72, -205), V(0, 6, -40), V(26, 60, -130), V(0, 9, -10)],
  [V(0, 320, 40), V(0, 0, -280), V(120, 210, 140), V(0, 0, -180)],
  [V(50, 40, 172), V(4, 7, 60), V(30, 92, 300), V(10, 10, 80)],
  [V(60, 86, 232), V(0, 10, -90), V(40, 76, 192), V(0, 10, -90)],
]
if TIP == 'karma':
    CAM[6] = [V(36, 30, 88), V(17, 3, 22), V(6, 38, 76), V(17, 3, 22)]
    CAM[9][1] = V(17, 7, 40)
    CAM[4] = [V(40, 40, 80), V(10, 7, 0), V(-30, 42, 72), V(-10, 9, 0)]
if TIP == 'cfrd':
    CAM[5] = [V(45, 50, -150), V(0, 7, -20), V(18, 38, -95), V(0, 9, -8)]
if DEMK:
    CAM[0] = [V(70, 300, 560), V(0, 8, -220), V(28, 70, 190), V(0, 8, -40)]
    CAM[1] = [V(0, 640, 900), V(0, 0, -300), V(40, 150, 300), V(0, 2, 0)]
    CAM[8] = [V(0, 950, 520), V(0, 0, -700), V(260, 520, 460), V(0, 0, -480)]
    CAM[10] = [V(120, 260, 460), V(0, 10, -260), V(90, 200, 380), V(0, 10, -260)]
if DEMK:   # görüş hattı: kamera ile hedef arasında tepe varsa kamerayı yükselt
    def _acik(p, g):
        for q in np.linspace(.08, .92, 24):
            x, y, z = (p[0] + (g[0] - p[0]) * q, p[1] + (g[1] - p[1]) * q, p[2] + (g[2] - p[2]) * q)
            if h1(x, z) > y - 2.5: return False
        return True
    for c in CAM:
        for (pi, gi) in ((0, 1), (2, 3)):
            p = list(c[pi]); p[1] = max(p[1], h1(p[0], p[2]) + 14)
            for _ in range(60):
                if _acik(p, c[gi]): break
                p[1] += 6
            c[pi] = V(*p)
for f in range(1, NF + 1):
    s = S[f - 1]; c = CAM[s['i']]; k = ease(s['u']); t = f / FPS
    p = [lerp(c[0][q], c[2][q], k) for q in range(3)]; p[1] += math.sin(t * .7) * .4
    g = [lerp(c[1][q], c[3][q], k) for q in range(3)]
    if DEMK: p[1] = max(p[1], h1(p[0], p[2]) + 14)
    camO.location = B(*p); camO.keyframe_insert('location', frame=f)
    tgt.location = B(*g); tgt.keyframe_insert('location', frame=f)

linear_all()

# ---------------- işle ----------------
os.makedirs(OUT, exist_ok=True)
F1 = min(F1, NF)
KL = [int(x) for x in os.environ['KARELER'].split(',')] if os.environ.get('KARELER') else range(F0, F1 + 1)
for f in KL:
    if S[f - 1].get('map'):
        from PIL import Image as _I
        _I.new('RGB', (sc.render.resolution_x, sc.render.resolution_y)).save(os.path.join(OUT, f'f_{f:05d}.png')); continue
    sc.frame_set(f); sc.render.filepath = os.path.join(OUT, f'f_{f:05d}.png')
    bpy.ops.render.render(write_still=True)
    print(f'NOT: kare {f}/{NF}', flush=True)
print('NOT: bitti', NF)
