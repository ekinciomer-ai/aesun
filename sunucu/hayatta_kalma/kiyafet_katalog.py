# Hayatta Kalma · kıyafet kataloğu: aynı erkek modele her CC0 kıyafet giydirilip yan yana çekilir (seçim için).
import bpy, os, sys, glob, math, importlib
OUT = sys.argv[sys.argv.index('--') + 1]
def N(*a): print("NOT:", *a, flush=True)
import addon_utils
MOD = [m.__name__ for m in addon_utils.modules() if m.__name__.endswith('mpfb')][0]; addon_utils.enable(MOD, default_set=True)
imp = lambda p: importlib.import_module(MOD + '.' + p)
HS = imp('services.humanservice').HumanService; TS = imp('services.targetservice').TargetService; LS = imp('services.locationservice').LocationService
R = [LS.get_user_data(), LS.get_mpfb_data()]
def asset(sub, name):
    for r in R:
        for p in glob.glob(os.path.join(r, sub, '**', name), recursive=True): return p
for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
cl = sorted({os.path.basename(p) for r in R for p in glob.glob(os.path.join(r, 'clothes', '**', '*.mhclo'), recursive=True)})
outfits = [c for c in cl if c.startswith('male_')] + ['fedora01.mhclo']
N("kıyafetler", outfits)
for i, c in enumerate(outfits):
    m = TS.get_default_macro_info_dict(); m.update({'gender': 1.0, 'age': 0.6, 'muscle': 0.6, 'weight': 0.6})
    bm = HS.create_human(mask_helpers=True, detailed_helpers=False, extra_vertex_groups=True, feet_on_ground=True, scale=0.1, macro_detail_dict=m)
    HS.set_character_skin(asset('skins', 'middleage_caucasian_male.mhmat'), bm, skin_type="ENHANCED_SSS")
    for sub, nm, t in [('hair', 'short02.mhclo', 'Hair'), ('clothes', c, 'Clothes'), ('clothes', 'shoes02.mhclo', 'Clothes')]:
        try: HS.add_mhclo_asset(asset(sub, nm), bm, asset_type=t, subdiv_levels=0, material_type="MAKESKIN")
        except Exception as e: N("HATA", nm, repr(e)[:120])
    for o in bpy.data.objects:
        if o.parent == bm or o == bm: o.location.x += i * 1.1 if o == bm else 0
    bpy.ops.object.text_add(location=(i * 1.1 - 0.3, -0.5, 0.02)); t = bpy.context.object; t.data.body = str(i + 1); t.data.size = 0.25
sc = bpy.context.scene
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (0.6, 0.62, 0.65, 1)
bpy.ops.object.light_add(type='SUN', rotation=(math.radians(50), 0, math.radians(20))); bpy.context.object.data.energy = 3
cx = (len(outfits) - 1) * 0.55
bpy.ops.object.camera_add(location=(cx, -7.5, 1.0), rotation=(math.radians(90), 0, 0)); cam = bpy.context.object; sc.camera = cam
cam.data.type = 'ORTHO'; cam.data.ortho_scale = len(outfits) * 1.15
sc.render.engine = 'CYCLES'; sc.cycles.samples = 48; sc.cycles.use_denoising = True
sc.render.resolution_x = 1920; sc.render.resolution_y = 900; sc.render.filepath = OUT
bpy.ops.render.render(write_still=True); N("render", os.path.exists(OUT))
