# Hayatta Kalma · Murat (ref2): MPFB 2.0.8 + MakeHuman CC0 varlıkları, Blender 4.5 Cycles.
# Elektriksiz kış gecesi, varil ateşinin başında. Çıktı: PNG (+ GLB).
import bpy, os, sys, glob, math, importlib, traceback, random
OUT = sys.argv[sys.argv.index('--') + 1]
def N(*a): print("NOT:", *a, flush=True)
import addon_utils
MOD = [m.__name__ for m in addon_utils.modules() if m.__name__.endswith('mpfb')][0]
addon_utils.enable(MOD, default_set=True)
imp = lambda p: importlib.import_module(MOD + '.' + p)
HS = imp('services.humanservice').HumanService
TS = imp('services.targetservice').TargetService
LS = imp('services.locationservice').LocationService
ROOTS = [LS.get_user_data(), LS.get_mpfb_data()]
def asset(sub, name):
    for r in ROOTS:
        for p in glob.glob(os.path.join(r, sub, '**', name), recursive=True): return p
    N("YOK", sub, name); return None
def tryit(lbl, f):
    try: r = f(); N("ok", lbl); return r
    except Exception as e: N("HATA", lbl, repr(e)[:220]); traceback.print_exc()

# boş sahne
for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)

# Murat: 38 yaş, Anadolulu, iri yapılı, yorgun
macro = TS.get_default_macro_info_dict()
macro.update({'gender': 1.0, 'age': 0.68, 'muscle': 0.6, 'weight': 0.6, 'height': 0.55, 'proportions': 0.55})
macro['race'] = {'african': 0.05, 'asian': 0.15, 'caucasian': 0.80}
bm = HS.create_human(mask_helpers=True, detailed_helpers=False, extra_vertex_groups=True, feet_on_ground=True, scale=0.1, macro_detail_dict=macro)
N("insan", bm.name)
sk = asset('skins', 'middleage_caucasian_male.mhmat')
if sk: tryit('ten', lambda: HS.set_character_skin(sk, bm, skin_type="ENHANCED_SSS"))
rig = tryit('iskelet', lambda: HS.add_builtin_rig(bm, "default"))
rig = rig if hasattr(rig, 'pose') else next((o for o in bpy.data.objects if o.type == 'ARMATURE'), None)
for sub, name, typ in [('eyes','high-poly.mhclo','Eyes'), ('eyebrows','eyebrow004.mhclo','Eyebrows'), ('eyelashes','eyelashes02.mhclo','Eyelashes'),
                       ('hair','short02.mhclo','Hair'), ('clothes',os.environ.get('KIYAFET','male_casualsuit05.mhclo'),'Clothes'), ('clothes','shoes02.mhclo','Clothes')]:
    p = asset(sub, name)
    if p: tryit(typ + ' ' + name, lambda p=p, typ=typ: HS.add_mhclo_asset(p, bm, asset_type=typ, subdiv_levels=0, material_type="MAKESKIN"))
FX, FY = -1.05, -0.35   # varil: Murat'ın sağ önünde (kameradan solda)
if rig:
    # Ters kinematik: eller ateşin üstünde ısınma noktasına konur, kollar kendiliğinden bükülür
    def el_hedef(side, loc):
        bpy.ops.object.empty_add(location=loc); t = bpy.context.object; t.name = 'el_' + side
        for nm in ('lowerarm02.' + side, 'lowerarm01.' + side):
            pb = rig.pose.bones.get(nm)
            if pb:
                c = pb.constraints.new('IK'); c.target = t; c.chain_count = 4 if nm.startswith('lowerarm02') else 3
                N("IK", nm); return
        N("YOK IK kemiği", side)
    el_hedef('L', (FX * 0.45 + 0.12, -0.42, 1.02))
    el_hedef('R', (FX * 0.55 - 0.05, -0.38, 0.98))
    hd = rig.pose.bones.get('head')
    if hd:
        c = hd.constraints.new('DAMPED_TRACK'); bpy.ops.object.empty_add(location=(FX, FY, 0.7)); c.target = bpy.context.object; c.track_axis = 'TRACK_Z'; c.influence = 0.25
    bpy.context.view_layer.update()
    for h in ('wrist.L', 'wrist.R'):
        pb = rig.pose.bones.get(h)
        if pb: N("el", h, tuple(round(v, 2) for v in (rig.matrix_world @ pb.head)))
    N("duruş tamam")

# hafif yıpranmışlık: kıyafet malzemelerini koyulaştır, pürüzlendir
SKIP = ('skin', 'eye', 'brow', 'lash', 'hair', 'teeth', 'tongue', 'human')
for m in list(bpy.data.materials):
    if not m.use_nodes or any(k in m.name.lower() for k in SKIP): continue
    nt = m.node_tree
    for n in list(nt.nodes):
        if n.type != 'BSDF_PRINCIPLED': continue
        n.inputs['Roughness'].default_value = 0.93
        inp = n.inputs['Base Color']; mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'
        mx.inputs['Factor'].default_value = 1.0; mx.inputs[7].default_value = (0.52, 0.47, 0.42, 1)
        if inp.is_linked:
            src = inp.links[0].from_socket; nt.links.new(src, mx.inputs[6])
        else:
            mx.inputs[6].default_value = inp.default_value
        nt.links.new(mx.outputs[2], inp)

sc = bpy.context.scene
def mat(name, col, rough=0.9, metal=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; p = m.node_tree.nodes['Principled BSDF']
    p.inputs['Base Color'].default_value = (*col, 1); p.inputs['Roughness'].default_value = rough; p.inputs['Metallic'].default_value = metal; return m
# karlı zemin (hafif dalgalı)
bpy.ops.mesh.primitive_plane_add(size=60); g = bpy.context.object
g.modifiers.new('d', 'SUBSURF').levels = 3
tx = bpy.data.textures.new('kar', 'CLOUDS'); tx.noise_scale = 1.2
d = g.modifiers.new('dis', 'DISPLACE'); d.texture = tx; d.strength = 0.08
g.data.materials.append(mat('kar', (0.78, 0.8, 0.85), 0.85))
# pas tutmuş varil ve ateş (kameraya göre sol önde, yüzü aydınlatsın)
bpy.ops.mesh.primitive_cylinder_add(radius=0.29, depth=0.85, location=(FX, FY, 0.43)); bar = bpy.context.object
bar.data.materials.append(mat('pas', (0.16, 0.07, 0.035), 0.75, 0.55))
def emis(nm, col, st):
    m = bpy.data.materials.new(nm); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    e = nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = (*col, 1); e.inputs[1].default_value = st
    o = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(e.outputs[0], o.inputs[0]); return m
bpy.ops.mesh.primitive_circle_add(radius=0.27, fill_type='NGON', location=(FX, FY, 0.8)); kor = bpy.context.object
kor.data.materials.append(emis('kor', (1.0, 0.25, 0.04), 3.5))
import random; random.seed(7)
def hacim(nm, ates):
    m = bpy.data.materials.new(nm); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    pv = nt.nodes.new('ShaderNodeVolumePrincipled'); out = nt.nodes.new('ShaderNodeOutputMaterial')
    tc = nt.nodes.new('ShaderNodeTexCoord'); nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 6 if ates else 3; nz.inputs['Detail'].default_value = 8
    sep = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Generated'], sep.inputs[0]); nt.links.new(tc.outputs['Generated'], nz.inputs['Vector'])
    fall = nt.nodes.new('ShaderNodeMath'); fall.operation = 'SUBTRACT'; fall.inputs[0].default_value = 1.0; nt.links.new(sep.outputs['Z'], fall.inputs[1])
    mul = nt.nodes.new('ShaderNodeMath'); mul.operation = 'MULTIPLY'; nt.links.new(nz.outputs['Fac'], mul.inputs[0]); nt.links.new(fall.outputs[0], mul.inputs[1])
    ramp = nt.nodes.new('ShaderNodeMapRange'); ramp.inputs['From Min'].default_value = 0.35; ramp.inputs['From Max'].default_value = 0.7
    nt.links.new(mul.outputs[0], ramp.inputs['Value'])
    if ates:
        pv.inputs['Density'].default_value = 0.0; pv.inputs['Emission Color'].default_value = (1.0, 0.38, 0.06, 1)
        st = nt.nodes.new('ShaderNodeMath'); st.operation = 'MULTIPLY'; st.inputs[1].default_value = 40; nt.links.new(ramp.outputs[0], st.inputs[0])
        nt.links.new(st.outputs[0], pv.inputs['Emission Strength'])
    else:
        pv.inputs['Color'].default_value = (0.08, 0.08, 0.09, 1)
        dn = nt.nodes.new('ShaderNodeMath'); dn.operation = 'MULTIPLY'; dn.inputs[1].default_value = 4; nt.links.new(ramp.outputs[0], dn.inputs[0])
        nt.links.new(dn.outputs[0], pv.inputs['Density'])
    nt.links.new(pv.outputs[0], out.inputs['Volume']); return m
bpy.ops.mesh.primitive_cylinder_add(radius=0.26, depth=0.7, location=(FX, FY, 1.15)); al = bpy.context.object
al.data.materials.append(hacim('alev', True))
bpy.ops.mesh.primitive_cylinder_add(radius=0.35, depth=1.6, location=(FX + 0.1, FY + 0.1, 2.2)); du = bpy.context.object
du.data.materials.append(hacim('duman', False))
bpy.ops.object.light_add(type='POINT', location=(FX, FY, 1.15)); f = bpy.context.object
f.data.energy = 650; f.data.color = (1.0, 0.48, 0.18); f.data.shadow_soft_size = 0.3
# soğuk ay ışığı arkadan (kenar ışığı)
bpy.ops.object.light_add(type='SUN', rotation=(math.radians(60), 0, math.radians(160))); s = bpy.context.object
s.data.energy = 1.6; s.data.color = (0.55, 0.66, 0.95); s.data.angle = math.radians(2)
# arkadan soğuk mavi kenar ışığı (kameraya görünmez)
bpy.ops.object.light_add(type='AREA', location=(0.6, 2.2, 2.6)); rl = bpy.context.object; rl.data.energy = 220; rl.data.size = 2.5
rl.data.color = (0.5, 0.62, 1.0); rl.rotation_euler = (math.radians(-55), 0, math.radians(165)); rl.visible_camera = False
# karanlık gökyüzü
w = bpy.data.worlds.new('gece'); sc.world = w; w.use_nodes = True
bg = w.node_tree.nodes['Background']; bg.inputs[0].default_value = (0.02, 0.03, 0.055, 1); bg.inputs[1].default_value = 1
# uzakta karanlık apartman blokları
for i, (x, h) in enumerate([(-9, 14), (-3, 18), (4, 12), (10, 20)]):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x * 1.4, 22, h / 2)); b = bpy.context.object; b.scale = (6, 6, h)
    b.data.materials.append(mat('blok%d' % i, (0.012, 0.014, 0.018), 1))
    for k in range(2):
        bpy.ops.mesh.primitive_plane_add(size=0.7, location=(x * 1.4 + random.uniform(-2, 2), 18.9, random.uniform(2, h - 2)), rotation=(math.radians(90), 0, 0))
        bpy.context.object.data.materials.append(emis('mum%d%d' % (i, k), (1.0, 0.55, 0.2), 2.5))
# hafif sis
v = bpy.data.materials.new('sis'); v.use_nodes = True; vn = v.node_tree; vn.nodes.clear()
pv = vn.nodes.new('ShaderNodeVolumePrincipled'); pv.inputs['Density'].default_value = 0.012
vo = vn.nodes.new('ShaderNodeOutputMaterial'); vn.links.new(pv.outputs[0], vo.inputs['Volume'])
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 4, 4)); fog = bpy.context.object; fog.scale = (40, 40, 8); fog.data.materials.append(v)
# kamera: göğüs hizası, ön çapraz, 50 mm, alan derinliği
bpy.ops.object.empty_add(location=(-0.35, 0, 1.3)); tgt = bpy.context.object
bpy.ops.object.camera_add(location=(0.6, -3.6, 1.5)); cam = bpy.context.object; sc.camera = cam; cam.data.lens = 55
c = cam.constraints.new('TRACK_TO'); c.target = tgt; c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'
cam.data.dof.use_dof = True; cam.data.dof.focus_object = tgt; cam.data.dof.aperture_fstop = 2.2

sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = int(os.environ.get('ORNEK', '256'))
sc.cycles.use_denoising = True; sc.cycles.volume_bounces = 1; sc.cycles.volume_step_rate = 2.0
sc.render.resolution_x = 1920; sc.render.resolution_y = 1080
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
sc.render.filepath = OUT; bpy.ops.render.render(write_still=True); N("render", os.path.exists(OUT))
try:
    fog.hide_set(True); bpy.ops.object.select_all(action='DESELECT')
    for ob in bpy.data.objects:
        if ob == rig or ob.parent in (bm, rig) or ob == bm: ob.select_set(True)
    bpy.ops.export_scene.gltf(filepath=OUT.replace('.png', '.glb'), export_format='GLB', use_selection=True)
    N("glb", os.path.exists(OUT.replace('.png', '.glb')))
except Exception as e: N("HATA glb", repr(e)[:200])
