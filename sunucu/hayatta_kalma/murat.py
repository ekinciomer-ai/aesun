# Hayatta Kalma · Murat (ref2): MPFB 2.0.8 + MakeHuman CC0 varlıkları, Blender 4.5 Cycles.
# Elektriksiz kış gecesi, varil ateşinin başında. Çıktı: PNG (+ GLB).
import bpy, os, sys, glob, math, importlib, traceback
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
macro.update({'gender': 1.0, 'age': 0.6, 'muscle': 0.6, 'weight': 0.6, 'height': 0.55, 'proportions': 0.55})
macro['race'] = {'african': 0.05, 'asian': 0.15, 'caucasian': 0.80}
bm = HS.create_human(mask_helpers=True, detailed_helpers=False, extra_vertex_groups=True, feet_on_ground=True, scale=0.1, macro_detail_dict=macro)
N("insan", bm.name)
sk = asset('skins', 'middleage_caucasian_male.mhmat')
if sk: tryit('ten', lambda: HS.set_character_skin(sk, bm, skin_type="ENHANCED_SSS"))
for sub, name, typ in [('eyes','high-poly.mhclo','Eyes'), ('eyebrows','eyebrow004.mhclo','Eyebrows'), ('eyelashes','eyelashes02.mhclo','Eyelashes'),
                       ('hair','short02.mhclo','Hair'), ('clothes','male_worksuit01.mhclo','Clothes'), ('clothes','shoes02.mhclo','Clothes')]:
    p = asset(sub, name)
    if p: tryit(typ + ' ' + name, lambda p=p, typ=typ: HS.add_mhclo_asset(p, bm, asset_type=typ, subdiv_levels=0, material_type="MAKESKIN"))
rig = tryit('iskelet', lambda: HS.add_builtin_rig(bm, "default"))
rig = rig if hasattr(rig, 'pose') else next((o for o in bpy.data.objects if o.type == 'ARMATURE'), None)
FX, FY = -1.05, -0.35   # varil: Murat'ın sağ önünde (kameradan solda)
if rig:
    from mathutils import Vector, Matrix
    def aim(name, d):
        pb = rig.pose.bones.get(name)
        if not pb: N("YOK kemik", name); return
        bpy.context.view_layer.update()
        mw = rig.matrix_world.to_3x3()
        cur = (pb.matrix.to_3x3() @ Vector((0, 1, 0))).normalized()
        tgt = (mw.inverted() @ Vector(d)).normalized()
        q = cur.rotation_difference(tgt)
        m = pb.matrix.copy(); loc = m.to_translation()
        pb.matrix = Matrix.Translation(loc) @ (q.to_matrix() @ m.to_3x3()).to_4x4()
        bpy.context.view_layer.update()
    # ısınma duruşu: üst kollar aşağı-öne, ön kollar ateşe doğru uzanır
    aim('upperarm01.L', (0.05, -0.55, -0.83)); aim('upperarm02.L', (0.05, -0.55, -0.83))
    aim('upperarm01.R', (-0.25, -0.55, -0.80)); aim('upperarm02.R', (-0.25, -0.55, -0.80))
    aim('lowerarm01.L', (-0.55, -0.80, 0.15)); aim('lowerarm02.L', (-0.55, -0.80, 0.15))
    aim('lowerarm01.R', (-0.70, -0.70, 0.12)); aim('lowerarm02.R', (-0.70, -0.70, 0.12))
    N("duruş tamam")

# hafif yıpranmışlık: kıyafet malzemelerini koyulaştır, pürüzlendir
for m in bpy.data.materials:
    if not m.use_nodes or 'worksuit' not in m.name.lower(): continue
    for n in m.node_tree.nodes:
        if n.type == 'BSDF_PRINCIPLED':
            n.inputs['Roughness'].default_value = 0.92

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
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.13, location=(FX, FY, 0.95)); fl = bpy.context.object; fl.scale = (1, 1, 1.9)
em = bpy.data.materials.new('alev'); em.use_nodes = True; nt = em.node_tree; nt.nodes.clear()
e = nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = (1.0, 0.42, 0.1, 1); e.inputs[1].default_value = 9
o = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(e.outputs[0], o.inputs[0]); fl.data.materials.append(em)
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
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x, 14, h / 2)); b = bpy.context.object; b.scale = (5, 5, h)
    b.data.materials.append(mat('blok%d' % i, (0.03, 0.035, 0.045), 1))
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
sc.cycles.use_denoising = True; sc.cycles.volume_bounces = 1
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
