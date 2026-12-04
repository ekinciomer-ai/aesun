# Hayatta Kalma · Murat ilk deneme: MPFB (CC0 varlık) ile gerçekçi insan + gece/ateş sahnesi, Cycles CPU render.
import bpy, os, sys, glob, math, inspect, traceback
OUT = sys.argv[sys.argv.index('--')+1]
def N(*a): print("NOT:", *a, flush=True)
import addon_utils
addon_utils.enable('mpfb', default_set=True)
from mpfb.services.humanservice import HumanService as HS
from mpfb.services.targetservice import TargetService as TS
from mpfb.services.locationservice import LocationService as LS
for n in ['create_human','set_character_skin','add_mhclo_asset','add_builtin_rig','set_eyebrows','set_hair']:
    if hasattr(HS,n):
        try: N("api", n, str(inspect.signature(getattr(HS,n)))[:160])
        except Exception: pass
sysdata = LS.get_mpfb_data() if hasattr(LS,'get_mpfb_data') else ''
user = LS.get_user_data()
roots = [user, sysdata]
def find(sub, *keys, ext):
    out=[]
    for r in roots:
        for p in glob.glob(os.path.join(r, sub, '**', '*'+ext), recursive=True):
            if all(k in p.lower() for k in keys): out.append(p)
    return sorted(out)
for sub,ext in [('skins','.mhmat'),('hair','.mhclo'),('eyebrows','.mhclo'),('eyes','.mhclo'),('eyelashes','.mhclo'),('clothes','.mhclo'),('proxymeshes','.proxy')]:
    N("varlik", sub, len(find(sub, ext=ext)), [os.path.basename(x) for x in find(sub, ext=ext)][:14])

bpy.ops.wm.read_factory_settings(use_empty=True)
addon_utils.enable('mpfb', default_set=True)
macro = TS.get_default_macro_info_dict()
macro.update({'gender':1.0,'age':0.6,'muscle':0.62,'weight':0.55,'height':0.55,'proportions':0.6})
macro['race'] = {'african':0.08,'asian':0.17,'caucasian':0.75}
try:
    bm = HS.create_human(mask_helpers=True, detailed_helpers=False, extra_vertex_groups=True, feet_on_ground=True, scale=0.1, macro_detail_dict=macro)
except TypeError:
    bm = HS.create_human(); TS.reapply_macro_details(bm)
N("insan", bm.name, len(bm.data.vertices))
def tryit(lbl, f):
    try: f(); N("ok", lbl)
    except Exception as e: N("HATA", lbl, repr(e)[:200])
sk = find('skins','middleage','male',ext='.mhmat') or find('skins','young','caucasian','male',ext='.mhmat') or find('skins','male',ext='.mhmat')
if sk: tryit('skin '+os.path.basename(sk[0]), lambda: HS.set_character_skin(sk[0], bm, skin_type="ENHANCED_SSS"))
def add(sub, keys, typ):
    c = find(sub, *keys, ext='.mhclo') or find(sub, ext='.mhclo')
    if c: tryit(typ+' '+os.path.basename(c[0]), lambda: HS.add_mhclo_asset(c[0], bm, asset_type=typ, subdiv_levels=0, material_type="MAKESKIN"))
add('eyes', ['brown'], 'Eyes'); add('eyebrows', ['eyebrow001'], 'Eyebrows'); add('eyelashes', ['eyelashes01'], 'Eyelashes')
add('hair', ['short02'], 'Hair')
add('clothes', ['worksuit'], 'Clothes'); add('clothes', ['shoes02'], 'Clothes')
tryit('rig', lambda: HS.add_builtin_rig(bm, "default"))
rig = next((o for o in bpy.data.objects if o.type=='ARMATURE'), None)
if rig:
    for nm,ang in [('upperarm01.L',(0,0,-62)),('upperarm01.R',(0,0,62)),('upperarm_l',(0,0,-62)),('upperarm_r',(0,0,62)),('lowerarm01.L',(-35,0,0)),('lowerarm01.R',(-35,0,0))]:
        pb = rig.pose.bones.get(nm)
        if pb: pb.rotation_mode='XYZ'; pb.rotation_euler=[math.radians(a) for a in ang]
    N("kemikler", [b.name for b in rig.pose.bones][:12])

sc = bpy.context.scene
# zemin: kar
bpy.ops.mesh.primitive_plane_add(size=40); g = bpy.context.object
gm = bpy.data.materials.new('kar'); gm.use_nodes=True; p=gm.node_tree.nodes['Principled BSDF']
p.inputs['Base Color'].default_value=(0.75,0.78,0.82,1); p.inputs['Roughness'].default_value=0.9; g.data.materials.append(gm)
# varil + ateş ışığı
bpy.ops.mesh.primitive_cylinder_add(radius=0.3, depth=0.85, location=(0.9,0.7,0.43)); bar=bpy.context.object
bm2 = bpy.data.materials.new('pas'); bm2.use_nodes=True; q=bm2.node_tree.nodes['Principled BSDF']; q.inputs['Base Color'].default_value=(0.18,0.08,0.04,1); q.inputs['Metallic'].default_value=0.6; q.inputs['Roughness'].default_value=0.7; bar.data.materials.append(bm2)
bpy.ops.object.light_add(type='POINT', location=(0.9,0.7,1.05)); f=bpy.context.object; f.data.energy=420; f.data.color=(1.0,0.45,0.15); f.data.shadow_soft_size=0.25
bpy.ops.object.light_add(type='SUN', rotation=(math.radians(55),0,math.radians(-140))); s=bpy.context.object; s.data.energy=0.25; s.data.color=(0.55,0.65,0.9)
bpy.ops.object.light_add(type='AREA', location=(-2.5,-1.5,2.4)); r=bpy.context.object; r.data.energy=40; r.data.color=(0.5,0.6,0.9); r.data.size=3
r.rotation_euler=(math.radians(60),0,math.radians(-55))
w = bpy.data.worlds.new('gece'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(0.006,0.009,0.016,1); w.node_tree.nodes['Background'].inputs[1].default_value=1
# kamera: göğüs hizası, 3/4
bpy.ops.object.camera_add(location=(1.9,-3.1,1.45)); cam=bpy.context.object; sc.camera=cam; cam.data.lens=50
cons=cam.constraints.new('TRACK_TO'); bpy.ops.object.empty_add(location=(0.1,0,1.3)); tgt=bpy.context.object; cons.target=tgt; cons.track_axis='TRACK_NEGATIVE_Z'; cons.up_axis='UP_Y'
cam.data.dof.use_dof=True; cam.data.dof.focus_object=tgt; cam.data.dof.aperture_fstop=2.8
sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=int(os.environ.get('ORNEK','160')); sc.cycles.use_denoising=False
sc.render.resolution_x=1280; sc.render.resolution_y=720; sc.render.film_transparent=False
sc.view_settings.view_transform='Filmic'; sc.view_settings.look='Medium High Contrast'
sc.render.filepath=OUT; bpy.ops.render.render(write_still=True); N("render", OUT, os.path.exists(OUT))
bpy.ops.export_scene.gltf(filepath=OUT.replace('.png','.glb'), export_format='GLB', use_selection=False) if os.environ.get('GLB') else None
