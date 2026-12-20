"""Kozmos Lab - Dogalgaz kokusu: tamamen kodla (Blender/Cycles) gercekci 3D sahne.
Kullanim: python3 sahne.py <kare: dis|kesit|dudu> <cikti.png> [olcek=1.0] [ornek=128]
"""
import sys, math
import bpy, bmesh
from mathutils import Vector

import os
ARG = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]   # blender -b -P sahne.py -- ...
KARE = ARG[0] if len(ARG) > 0 else "dis"
CIKTI = ARG[1] if len(ARG) > 1 else "/tmp/test.png"
OLCEK = float(ARG[2]) if len(ARG) > 2 else 1.0
ORNEK = int(ARG[3]) if len(ARG) > 3 else 128
HDRI = os.path.join(bpy.utils.system_resource("DATAFILES"), "studiolights", "world") + os.sep

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

# ---------------- malzemeler ----------------
def mat(name, base=(0.8, 0.8, 0.8), metal=0.0, rough=0.5, **kw):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*base, 1)
    b.inputs["Metallic"].default_value = metal
    b.inputs["Roughness"].default_value = rough
    for k, v in kw.items():
        b.inputs[k].default_value = v
    return m

def celik_mat():
    m = mat("celik", (0.80, 0.80, 0.80), 1.0, 0.18)
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    # firca izi: yonlu gurultu ile puruzluluk ve hafif anizotropi
    b.inputs["Anisotropic"].default_value = 0.6
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1, 1, 400)
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 6; nz.inputs["Detail"].default_value = 4
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs["To Min"].default_value = 0.12; mr.inputs["To Max"].default_value = 0.26
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    nt.links.new(mp.outputs["Vector"], nz.inputs["Vector"])
    nt.links.new(nz.outputs["Fac"], mr.inputs["Value"])
    nt.links.new(mr.outputs["Result"], b.inputs["Roughness"])
    return m

CELIK = celik_mat()
CELIK_PARLAK = mat("celik_parlak", (0.85, 0.85, 0.85), 1.0, 0.07)
BAKALIT = mat("bakalit", (0.012, 0.012, 0.013), 0.0, 0.35, **{"Coat Weight": 0.3})
LASTIK = mat("lastik", (0.02, 0.02, 0.02), 0.0, 0.75)
KIRMIZI = mat("silikon_kirmizi", (0.6, 0.03, 0.02), 0.0, 0.45)
DOKME = mat("dokme_demir", (0.02, 0.02, 0.02), 0.6, 0.55)
PIRINC = mat("pirinc", (0.75, 0.55, 0.25), 1.0, 0.3)
SU = mat("su", (0.9, 0.85, 0.7), 0.0, 0.02, **{"Transmission Weight": 1.0, "IOR": 1.333})
NOHUT = mat("nohut", (0.62, 0.40, 0.16), 0.0, 0.55, **{"Subsurface Weight": 0.3})
NOHUT.node_tree.nodes["Principled BSDF"].inputs["Subsurface Radius"].default_value = (0.5, 0.3, 0.15)
KESIT = mat("kesit_yuzu", (0.85, 0.85, 0.86), 1.0, 0.35)

def alev_mat():
    """Gaz alevi: tabanda parlak mavi-beyaz, uca dogru soner ve saydamlasir."""
    m = bpy.data.materials.new("alev"); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear(); L = nt.links.new
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    em = nt.nodes.new("ShaderNodeEmission")
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    mix = nt.nodes.new("ShaderNodeMixShader")
    tc = nt.nodes.new("ShaderNodeTexCoord"); sp = nt.nodes.new("ShaderNodeSeparateXYZ")
    rg = nt.nodes.new("ShaderNodeMapRange"); rg.inputs["From Min"].default_value = -0.015; rg.inputs["From Max"].default_value = 0.015
    rg.inputs["To Min"].default_value = 0.0; rg.inputs["To Max"].default_value = 1.0
    cr = nt.nodes.new("ShaderNodeValToRGB")
    cr.color_ramp.elements[0].position = 0.0; cr.color_ramp.elements[0].color = (0.55, 0.75, 1.0, 1)
    cr.color_ramp.elements[1].position = 0.75; cr.color_ramp.elements[1].color = (0.02, 0.12, 1.0, 1)
    st = nt.nodes.new("ShaderNodeMapRange"); st.inputs["From Min"].default_value = 0; st.inputs["From Max"].default_value = 1
    st.inputs["To Min"].default_value = 14; st.inputs["To Max"].default_value = 3.0
    sm = nt.nodes.new("ShaderNodeMapRange"); sm.inputs["From Min"].default_value = 0.2; sm.inputs["From Max"].default_value = 1.0
    sm.inputs["To Min"].default_value = 0.0; sm.inputs["To Max"].default_value = 1.0
    L(tc.outputs["Object"], sp.inputs[0]); L(sp.outputs["Z"], rg.inputs["Value"])
    L(rg.outputs["Result"], cr.inputs["Fac"]); L(cr.outputs["Color"], em.inputs["Color"])
    L(rg.outputs["Result"], st.inputs["Value"]); L(st.outputs["Result"], em.inputs["Strength"])
    L(rg.outputs["Result"], sm.inputs["Value"]); L(sm.outputs["Result"], mix.inputs["Fac"])
    L(em.outputs[0], mix.inputs[1]); L(tr.outputs[0], mix.inputs[2]); L(mix.outputs[0], out.inputs["Surface"])
    return m
ALEV = alev_mat()

def buhar_mat(yogunluk=6.0):
    m = bpy.data.materials.new("buhar"); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    pv = nt.nodes.new("ShaderNodeVolumePrincipled")
    pv.inputs["Color"].default_value = (0.95, 0.95, 0.97, 1)
    tc = nt.nodes.new("ShaderNodeTexCoord")
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 7.0; nz.inputs["Detail"].default_value = 10; nz.inputs["Distortion"].default_value = 0.8; nz.inputs["Roughness"].default_value = 0.6
    cr = nt.nodes.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].position = 0.30; cr.color_ramp.elements[1].position = 0.62
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    # Generated coords: 0..1; z yukari dogru seyrelir
    grad = nt.nodes.new("ShaderNodeMapRange"); grad.inputs["From Min"].default_value = 0; grad.inputs["From Max"].default_value = 1
    grad.inputs["To Min"].default_value = 1; grad.inputs["To Max"].default_value = 0.0
    m1 = nt.nodes.new("ShaderNodeMath"); m1.operation = "MULTIPLY"
    m2 = nt.nodes.new("ShaderNodeMath"); m2.operation = "MULTIPLY"; m2.inputs[1].default_value = yogunluk
    # radyal maske: merkeze uzaklik
    vm = nt.nodes.new("ShaderNodeVectorMath"); vm.operation = "SUBTRACT"; vm.inputs[1].default_value = (0.5, 0.5, 0)
    mul = nt.nodes.new("ShaderNodeVectorMath"); mul.operation = "MULTIPLY"; mul.inputs[1].default_value = (1, 1, 0)
    ln = nt.nodes.new("ShaderNodeVectorMath"); ln.operation = "LENGTH"
    rm = nt.nodes.new("ShaderNodeMapRange"); rm.inputs["From Min"].default_value = 0.0; rm.inputs["From Max"].default_value = 0.5
    rm.inputs["To Min"].default_value = 1; rm.inputs["To Max"].default_value = 0
    m3 = nt.nodes.new("ShaderNodeMath"); m3.operation = "MULTIPLY"
    L = nt.links.new
    # akan buhar: 4B gurultu, zamanla yukari kayar (kare surucusu)
    nz.noise_dimensions = "4D"
    mpb = nt.nodes.new("ShaderNodeMapping"); mpb.inputs["Scale"].default_value = (1.0, 1.0, 0.45)
    L(tc.outputs["Generated"], mpb.inputs["Vector"]); L(mpb.outputs[0], nz.inputs["Vector"])
    L(nz.outputs["Fac"], cr.inputs["Fac"])
    d = mpb.inputs["Location"].driver_add("default_value", 2).driver; d.expression = "-frame/24*0.9"
    d = nz.inputs["W"].driver_add("default_value").driver; d.expression = "frame/24*0.5"
    L(tc.outputs["Generated"], sep.inputs[0]); L(sep.outputs["Z"], grad.inputs["Value"])
    L(tc.outputs["Generated"], vm.inputs[0]); L(vm.outputs[0], mul.inputs[0]); L(mul.outputs[0], ln.inputs[0])
    # koni: izin verilen yaricap yukseldikce buyur
    rad = nt.nodes.new("ShaderNodeMath"); rad.operation = "MULTIPLY_ADD"; rad.inputs[1].default_value = 0.32; rad.inputs[2].default_value = 0.03
    L(sep.outputs["Z"], rad.inputs[0])
    dv = nt.nodes.new("ShaderNodeMath"); dv.operation = "DIVIDE"
    L(ln.outputs["Value"], dv.inputs[0]); L(rad.outputs[0], dv.inputs[1])
    rm.inputs["From Max"].default_value = 1.0
    pw = nt.nodes.new("ShaderNodeMath"); pw.operation = "POWER"; pw.inputs[1].default_value = 2.0
    L(dv.outputs[0], rm.inputs["Value"]); L(rm.outputs["Result"], pw.inputs[0])
    rm = pw
    L(cr.outputs["Color"], m1.inputs[0]); L(grad.outputs["Result"], m1.inputs[1])
    L(m1.outputs[0], m3.inputs[0]); L(rm.outputs[0], m3.inputs[1])
    L(m3.outputs[0], m2.inputs[0]); L(m2.outputs[0], pv.inputs["Density"])
    L(pv.outputs[0], out.inputs["Volume"])
    return m

# ---------------- geometri yardimcilari ----------------
YARIM = set()   # bu adlardaki cisimler yarim (y>=0) dondurulur: kesit gorunumu, boolean gerekmez
def tor(name, profil, m, adim=128):
    """(r, z) profilini Z ekseni etrafinda dondurerek kati cisim yapar."""
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    vs = [bm.verts.new((r, 0, z)) for r, z in profil]
    es = [bm.edges.new((vs[i], vs[i + 1])) for i in range(len(vs) - 1)]
    if name in YARIM:
        if profil[0] != profil[-1]: es.append(bm.edges.new((vs[-1], vs[0])))
        bmesh.ops.contextual_create(bm, geom=es)
        bmesh.ops.spin(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], cent=(0, 0, 0), axis=(0, 0, 1), angle=math.pi, steps=adim // 2, use_merge=False, use_duplicate=True)
    else:
        bmesh.ops.spin(bm, geom=vs + es, cent=(0, 0, 0), axis=(0, 0, 1), angle=2 * math.pi, steps=adim, use_merge=True)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    for f in bm.faces: f.smooth = True
    bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me); sc.collection.objects.link(ob)
    ob.data.materials.append(m)
    yumusat(ob)
    return ob

def yumusat(ob, aci=40):
    mod = ob.modifiers.new("dz", "WEIGHTED_NORMAL") if False else None
    try:
        ob.data.set_sharp_from_angle(angle=math.radians(aci))
    except Exception:
        pass

def kutu(name, boyut, konum, m, pah=0.004, seg=4):
    bpy.ops.mesh.primitive_cube_add(size=1, location=konum)
    ob = bpy.context.object; ob.name = name; ob.scale = boyut
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    bv = ob.modifiers.new("pah", "BEVEL"); bv.width = pah; bv.segments = seg
    bpy.ops.object.shade_smooth()
    ob.data.materials.append(m); return ob

def silindir(name, r, h, konum, m, kose=32, pah=0.0):
    bpy.ops.mesh.primitive_cylinder_add(vertices=kose, radius=r, depth=h, location=konum)
    ob = bpy.context.object; ob.name = name
    if pah:
        bv = ob.modifiers.new("pah", "BEVEL"); bv.width = pah; bv.segments = 3; bv.limit_method = "ANGLE"
    bpy.ops.object.shade_smooth(); yumusat(ob, 35)
    ob.data.materials.append(m); return ob

def simit(name, R, r, konum, m, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, location=konum, rotation=rot, major_segments=96, minor_segments=16)
    ob = bpy.context.object; ob.name = name; bpy.ops.object.shade_smooth()
    ob.data.materials.append(m); return ob

def dunya(hdri="interior.exr", guc=1.0, dondur=0.0):
    wd = bpy.data.worlds.new("dunya"); sc.world = wd; wd.use_nodes = True
    nt = wd.node_tree
    env = nt.nodes.new("ShaderNodeTexEnvironment"); env.image = bpy.data.images.load(HDRI + hdri)
    mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Rotation"].default_value = (0, 0, dondur)
    tc = nt.nodes.new("ShaderNodeTexCoord")
    nt.links.new(tc.outputs["Generated"], mp.inputs["Vector"]); nt.links.new(mp.outputs[0], env.inputs["Vector"])
    bg = nt.nodes["Background"]; bg.inputs["Strength"].default_value = guc
    nt.links.new(env.outputs["Color"], bg.inputs["Color"])

def alan_isik(konum, hedef, guc, boyut=0.6, renk=(1, 1, 1)):
    bpy.ops.object.light_add(type="AREA", location=konum); l = bpy.context.object
    l.data.energy = guc; l.data.size = boyut; l.data.color = renk
    d = Vector(hedef) - Vector(konum); l.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    return l

def kamera(konum, hedef, odak=50, f_stop=None, odak_mesafe=None):
    bpy.ops.object.camera_add(location=konum); c = bpy.context.object
    d = Vector(hedef) - Vector(konum); c.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    c.data.lens = odak; c.data.sensor_width = 36; c.data.clip_start = 0.005
    if f_stop:
        c.data.dof.use_dof = True; c.data.dof.aperture_fstop = f_stop
        c.data.dof.focus_distance = odak_mesafe or d.length
    sc.camera = c; return c

def buhar(konum, yukseklik, genislik, egim=(0, 0, 0), yog=6.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=konum, rotation=egim)
    b = bpy.context.object; b.name = "buhar"; b.scale = (genislik, genislik, yukseklik)
    # alt kenari kaynakta olsun
    b.location = Vector(konum) + b.matrix_world.to_3x3() @ Vector((0, 0, yukseklik / 2)) if False else b.location
    b.data.materials.append(buhar_mat(yog)); return b

def kes(obs, kalinlik=0.5):
    """Onden yarisini (y<0) kesip ic gorunumu acar; kesit yuzune ayri malzeme."""
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, -kalinlik / 2 - 0.0, 0.1))
    kesici = bpy.context.object; kesici.scale = (2, kalinlik, 2); kesici.hide_render = True; kesici.display_type = "WIRE"
    for o in obs:
        if o.type != "MESH": continue
        md = o.modifiers.new("kes", "BOOLEAN"); md.operation = "DIFFERENCE"; md.object = kesici; md.solver = "EXACT"
        if KESIT.name not in [s.name for s in o.data.materials if s]:
            pass
    return kesici

# ---------------- kare kurulumlari ----------------
sc.render.engine = "CYCLES"
sc.cycles.device = "CPU"
# ekran karti varsa kullan (OPTIX > CUDA > HIP > METAL > ONEAPI)
try:
    cp = bpy.context.preferences.addons["cycles"].preferences
    for tur in ("OPTIX", "CUDA", "HIP", "METAL", "ONEAPI"):
        try:
            cp.compute_device_type = tur; cp.get_devices()
            gpular = [d for d in cp.devices if d.type == tur]
            if gpular:
                for d in cp.devices: d.use = d.type == tur
                sc.cycles.device = "GPU"; print("GPU:", tur, [d.name for d in gpular]); break
        except Exception:
            pass
except Exception as e:
    print("GPU yok:", e)
sc.cycles.samples = ORNEK
sc.cycles.use_denoising = True
try:
    sc.cycles.denoiser = "OPENIMAGEDENOISE"
except Exception:
    pass
sc.cycles.max_bounces = 6; sc.cycles.transmission_bounces = 6; sc.cycles.volume_bounces = 0; sc.cycles.glossy_bounces = 3; sc.cycles.diffuse_bounces = 2
sc.render.use_persistent_data = True
sc.cycles.adaptive_threshold = 0.05
sc.render.resolution_x = int(1080 * OLCEK); sc.render.resolution_y = int(1920 * OLCEK)
sc.render.image_settings.file_format = "PNG"
sc.view_settings.view_transform = "AgX"
try:
    sc.view_settings.look = "AgX - Medium High Contrast"
except Exception:
    pass


# ======================= ASANSOR =======================
# Birim: metre. Kuyu tabanı z=0, makine dairesi z=HK. Kuyunun önü açık (kesit görünümü).
HK = 9.0                       # kuyu yüksekliği
KX, KY = 1.1, 0.9              # kuyu yarı genişlik / derinlik
BETON = mat("beton", (0.30, 0.30, 0.29), 0.0, 0.85)
BOYA = mat("kabin_boya", (0.80, 0.78, 0.74), 0.3, 0.35, **{"Coat Weight": 0.5})
KABIN_IC = mat("kabin_ic", (0.55, 0.42, 0.28), 0.0, 0.5)
HALAT = mat("halat", (0.12, 0.12, 0.13), 0.8, 0.5)
SARI = mat("emniyet_sari", (0.85, 0.62, 0.05), 0.2, 0.4)
KIRMIZI_B = mat("kirmizi_boya", (0.55, 0.04, 0.03), 0.2, 0.4)
YESIL = mat("motor_yesil", (0.08, 0.22, 0.18), 0.3, 0.45)
IKAZ = mat("ikaz", (0.2, 0, 0), 0, 0.3, **{"Emission Color": (1, 0.25, 0.05, 1), "Emission Strength": 0.0})
LAMBA = mat("kabin_lamba", (1, 1, 1), 0, 0.3, **{"Emission Color": (1, 0.95, 0.85, 1), "Emission Strength": 8})

# ======================= DOĞALGAZ KOKUSU =======================
# Birim: metre. Sahneler yan yana kurulu; her kare kendi kamerasıyla bakar.
def cubuk(name, a, b, r, m, kose=16):
    a, b = Vector(a), Vector(b); d = b - a
    bpy.ops.mesh.primitive_cylinder_add(vertices=kose, radius=r, depth=d.length, location=(a + b) / 2)
    o = bpy.context.object; o.name = name; o.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
    bpy.ops.object.shade_smooth(); o.data.materials.append(m); return o
def kure(name, r, konum, m, seg=32):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=konum, segments=seg, ring_count=seg//2)
    o = bpy.context.object; o.name = name; bpy.ops.object.shade_smooth(); o.data.materials.append(m); return o
def saydam(name, renk, alfa, em=0.0):
    return mat(name, renk, 0.0, 0.3, **{"Alpha": alfa, "Emission Color": (*renk, 1), "Emission Strength": em})

ZEMIN = mat("studyo", (0.92, 0.92, 0.93), 0.0, 0.6)
TEZGAH = mat("tezgah", (0.85, 0.84, 0.82), 0.0, 0.35)
CAM_SIYAH = mat("ocak_cami", (0.01, 0.01, 0.012), 0.0, 0.08, **{"Coat Weight": 0.6})
GAZ_SARI = mat("gaz_boru_sari", (0.85, 0.62, 0.04), 0.2, 0.35, **{"Coat Weight": 0.3})
KARBON = mat("karbon", (0.05, 0.05, 0.06), 0.0, 0.3, **{"Coat Weight": 0.5})
HIDROJEN = mat("hidrojen", (0.92, 0.92, 0.94), 0.0, 0.25, **{"Coat Weight": 0.5})
KOKU = mat("koku_damla", (0.9, 0.7, 0.05), 0.0, 0.1, **{"Emission Color": (1, 0.75, 0.1, 1), "Emission Strength": 1.5})
KIRMIZI_B = mat("kirmizi_boya", (0.6, 0.05, 0.03), 0.2, 0.4)
LAMBA_S = mat("lamba_sari", (0.3, 0.25, 0.0), 0, 0.3, **{"Emission Color": (1, 0.8, 0.1, 1), "Emission Strength": 0.0})
LAMBA_K = mat("lamba_kirmizi", (0.3, 0.0, 0.0), 0, 0.3, **{"Emission Color": (1, 0.15, 0.05, 1), "Emission Strength": 0.0})
METAN_BULUT = saydam("metan_bulut", (0.25, 0.5, 1.0), 0.42, 0.8)
PROPAN_BULUT = saydam("propan_bulut", (1.0, 0.45, 0.1), 0.45, 0.8)
DUVAR = mat("duvar", (0.86, 0.83, 0.78), 0.0, 0.8)
PARKE = mat("parke", (0.55, 0.38, 0.22), 0.0, 0.5)

kutu("zemin", (80, 20, 0.1), (20, 4, -0.05), ZEMIN, pah=0)
# ---- 1) ocak (x=0)
kutu("tezgah", (1.4, 0.7, 0.9), (0, 0, 0.45), TEZGAH, pah=0.01)
kutu("ocak_cami", (0.62, 0.52, 0.02), (0, -0.02, 0.91), CAM_SIYAH, pah=0.004)
for i, (dx, dy, r) in enumerate([(-0.15, -0.1, 0.05), (0.15, -0.1, 0.04), (-0.15, 0.12, 0.04), (0.15, 0.12, 0.035)]):
    silindir(f"bek{i}", r, 0.02, (dx, dy, 0.93), DOKME)
    simit(f"izgara{i}", r*1.8, 0.004, (dx, dy, 0.955), DOKME)
ALEVLER = []
for k in range(18):
    a = k/18*2*math.pi
    bpy.ops.mesh.primitive_cone_add(vertices=10, radius1=0.006, radius2=0.0, depth=0.03, location=(-0.15 + 0.05*math.cos(a), -0.1 + 0.05*math.sin(a), 0.955))
    o = bpy.context.object; o.rotation_euler = (-0.35*math.sin(a), 0.35*math.cos(a), 0); o.data.materials.append(ALEV); ALEVLER.append(o)
kutu("duvar_ocak", (3, 0.1, 2.4), (0, 0.4, 1.2), DUVAR, pah=0)
cubuk("gaz_boru1", (0.55, 0.33, 2.2), (0.55, 0.33, 0.7), 0.014, GAZ_SARI)
cubuk("gaz_boru2", (0.55, 0.33, 0.7), (0.2, 0.33, 0.7), 0.014, GAZ_SARI)
silindir("vana_govde", 0.024, 0.06, (0.55, 0.33, 1.1), PIRINC)
VANA_KOL = kutu("vana_kol", (0.012, 0.012, 0.11), (0.55, 0.30, 1.1), GAZ_SARI, pah=0.003)
# ---- 2) metan molekülleri (x=6)
MOLEKUL = []
TETRA = [Vector(v).normalized() for v in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))]
for i, (px, py, pz) in enumerate([(6.0, 0, 1.0), (5.6, 0.4, 1.45), (6.45, 0.3, 1.55), (6.3, -0.1, 0.55), (5.55, -0.1, 0.6), (5.9, 0.6, 1.9)]):
    bpy.ops.object.empty_add(location=(px, py, pz)); e = bpy.context.object; e.name = f"mol{i}"
    c = kure(f"C{i}", 0.09, (px, py, pz), KARBON); c.parent = e; c.location = (0, 0, 0)
    for j, v in enumerate(TETRA):
        h = kure(f"H{i}_{j}", 0.055, (0, 0, 0), HIDROJEN, 24); h.parent = e; h.location = v*0.15
        b = cubuk(f"bag{i}_{j}", (0, 0, 0), v*0.12, 0.015, CELIK); b.parent = e
    MOLEKUL.append((e, Vector((px, py, pz)), i))
kutu("fon_mol", (3, 0.1, 3), (6, 1.4, 1.5), ZEMIN, pah=0)
# ---- 3) kokulandırma istasyonu (x=12): yarım kesit ana boru + koku tankı + damlatıcı
YARIM.add("ana_boru")
boru = tor("ana_boru", [(0.30, -1.4), (0.34, -1.4), (0.34, 1.4), (0.30, 1.4), (0.30, -1.4)], GAZ_SARI)
boru.rotation_euler = (0, math.pi/2, 0); boru.location = (12, 0, 0.6)
silindir("koku_tanki", 0.22, 0.6, (12, 0.1, 1.55), CELIK, pah=0.01)
kutu("tank_etiket", (0.2, 0.01, 0.12), (12, -0.125, 1.6), GAZ_SARI, pah=0.002)
cubuk("damlatici", (12, 0.1, 1.25), (12, 0.1, 0.92), 0.02, CELIK)
kutu("pompa", (0.18, 0.14, 0.14), (12.3, 0.1, 1.12), YESIL, pah=0.01)
for sx in (-1, 1): kutu(f"ayak{sx}", (0.1, 0.4, 0.3), (12 + sx*0.9, 0, 0.15), BETON, pah=0.01)
DAMLA = [kure(f"damla{k}", 0.025, (12, 0.1, 0.9), KOKU, 16) for k in range(6)]
GAZ_OK = [kure(f"gazakis{k}", 0.03, (11, 0.05, 0.6), saydam(f"ga{k}", (0.45, 0.65, 1.0), 0.6, 1.0), 16) for k in range(10)]
kutu("fon_ist", (4, 0.1, 3.5), (12, 1.6, 1.7), ZEMIN, pah=0)
# ---- 4) ölçek (x=18): yüzde 0–10 cetvel, kırmızı yanma bandı (%5–15), sarı koku eşiği (%1)
kutu("cetvel", (0.5, 0.05, 2.2), (18, 0, 1.2), BOYA if False else TEZGAH, pah=0.01)
kutu("yanma_bandi", (0.52, 0.06, 1.1), (18, -0.005, 1.2 + 0.0 + 0.55), KIRMIZI_B, pah=0.004)   # %5–10 görünür kısım
kutu("koku_cizgi", (0.62, 0.07, 0.03), (18, -0.01, 0.1 + 0.22), GAZ_SARI, pah=0.003)            # %1
for k in range(11): kutu(f"centik{k}", (0.12 if k % 5 else 0.22, 0.06, 0.01), (17.85, -0.01, 0.1 + k*0.22), DOKME, pah=0)
GOSTERGE = kutu("gosterge", (0.7, 0.08, 0.05), (18, -0.04, 0.1), CELIK_PARLAK, pah=0.01)
silindir("lamba_koku", 0.07, 0.05, (18.6, -0.03, 0.32), LAMBA_S).rotation_euler = (math.pi/2, 0, 0)
silindir("lamba_yanma", 0.07, 0.05, (18.6, -0.03, 1.2), LAMBA_K).rotation_euler = (math.pi/2, 0, 0)
kutu("fon_olc", (3.5, 0.1, 3.5), (18.2, 1.0, 1.7), ZEMIN, pah=0)
# ---- 5) oda kesiti (x=26): metan tavanda, tüp gazı yerde
kutu("oda_taban", (3.0, 2.4, 0.08), (26, 0.4, 0.04), PARKE, pah=0.004)
kutu("oda_arka", (3.0, 0.1, 2.6), (26, 1.6, 1.3), DUVAR, pah=0)
kutu("oda_sol", (0.1, 2.4, 2.6), (24.5, 0.4, 1.3), DUVAR, pah=0)
kutu("oda_tavan", (3.0, 2.4, 0.08), (26, 0.4, 2.6), DUVAR, pah=0)
kutu("pencere", (0.02, 0.8, 0.8), (24.56, 0.6, 1.5), mat("pencere", (0.7, 0.85, 1.0), 0, 0.05, **{"Emission Color": (0.8, 0.9, 1, 1), "Emission Strength": 1.5}), pah=0)
silindir("tup", 0.15, 0.55, (27.0, 0.9, 0.36), KIRMIZI_B, pah=0.02)
silindir("tup_ust", 0.05, 0.08, (27.0, 0.9, 0.68), PIRINC)
METAN_K = kutu("metan_katman", (2.9, 2.3, 0.4), (26, 0.4, 2.36), METAN_BULUT, pah=0.05)
PROPAN_K = kutu("propan_katman", (2.9, 2.3, 0.25), (26, 0.4, 0.2), PROPAN_BULUT, pah=0.05)
silindir("ocak_oda", 0.0, 0.0, (0, 0, -5), ZEMIN)
kutu("oda_dolap", (0.9, 0.6, 0.9), (25.2, 1.25, 0.45), TEZGAH, pah=0.01)
cubuk("oda_boru", (25.6, 1.5, 2.5), (25.6, 1.5, 0.9), 0.014, GAZ_SARI)

def ease(x): x = min(max(x, 0.0), 1.0); return 0.5 - 0.5*math.cos(math.pi*x)
VANA_T = float(os.environ.get("KZ_VANA", "-1"))     # bu saniyede vana kapanır (yalnız 'vana' karesi)
def hareket(scene, *a):
    t = scene.frame_current / 24.0
    kapali = ease((t - VANA_T)/0.8) if VANA_T >= 0 else 0.0
    VANA_KOL.rotation_euler = (0, math.pi/2*kapali, 0)
    for k, o in enumerate(ALEVLER):
        s = (1 - kapali) * (1 + 0.15*math.sin(t*23 + k*1.7))
        o.scale = (1, 1, max(0.001, s))
    for e, p0, i in MOLEKUL:
        e.location = p0 + Vector((0.05*math.sin(t*0.7 + i), 0.04*math.cos(t*0.5 + i*2), 0.06*math.sin(t*0.9 + i*1.3)))
        e.rotation_euler = (t*0.6 + i, t*0.4 + i*0.7, t*0.3)
    for k, d in enumerate(DAMLA):
        u = (t*0.8 + k/6) % 1.0
        d.location = (12, 0.1, 0.9 - u*0.55); d.scale = (1, 1, 1.0 + 0.6*u)
    for k, g in enumerate(GAZ_OK):
        u = (t*0.25 + k/10) % 1.0
        g.location = (12 - 1.3 + 2.6*u, 0.08 + 0.1*math.sin(k*2.1), 0.6 + 0.12*math.cos(k*1.7))
        g.data.materials[0].node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = \
            (1, 0.8, 0.1, 1) if g.location.x > 12 else (0.45, 0.65, 1.0, 1)
    lvl = min(5.0, t*0.55)                          # yüzde
    GOSTERGE.location.z = 0.1 + lvl*0.22
    LAMBA_S.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 6.0 if lvl >= 1.0 else 0.0
    LAMBA_K.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 6.0 if lvl >= 4.95 else 0.0
    b = ease(t/6.0)
    METAN_K.scale.z = 0.15 + 0.85*b; METAN_K.location.z = 2.56 - 0.2*(0.15 + 0.85*b)
    PROPAN_K.scale.z = 0.15 + 0.85*b; PROPAN_K.location.z = 0.08 + 0.125*(0.15 + 0.85*b)

dunya("interior.exr", 0.5, 0.8)
sc.view_settings.exposure = -0.6
for x0 in (0, 6, 12, 18, 26):
    alan_isik((x0 - 2.0, -3.0, 3.0), (x0, 0, 1.0), 500, 2.0)
    alan_isik((x0 + 2.5, -2.0, 1.5), (x0, 0, 1.0), 250, 1.5, (1.0, 0.92, 0.85))
KAMERA = {
    "ocak":    ((0.6, -1.1, 1.45), (-0.05, 0.0, 0.95), 40, None),
    "molekul": ((6.0, -2.6, 1.25), (6.0, 0.2, 1.2), 45, None),
    "istasyon":((13.2, -2.2, 1.6), (12.0, 0.0, 0.9), 35, None),
    "olcek":   ((18.9, -2.4, 1.3), (18.1, 0.0, 1.0), 40, None),
    "oda":     ((27.3, -3.1, 1.6), (25.9, 0.5, 1.3), 32, None),
    "vana":    ((0.75, -0.25, 1.2), (0.55, 0.3, 1.05), 45, None),
}
kp, kh, ko, kf = KAMERA[KARE]
kamera(kp, kh, ko, kf)
bpy.app.handlers.frame_change_pre.append(hareket)
sc.frame_set(int(os.environ.get("KZ_KARE", "30")))
hareket(sc)
ANIM = os.environ.get("KZ_ANIM")
if ANIM:
    bas, son = map(int, ANIM.split(","))
    sc.render.fps = 24; sc.frame_start = bas; sc.frame_end = son; sc.frame_step = int(os.environ.get("KZ_ADIM", "1"))
    kam = sc.camera
    if os.environ.get("KZ_KAM_SON"):
        p1 = kam.location.copy(); p2 = Vector(tuple(map(float, os.environ["KZ_KAM_SON"].split(","))))
        if os.environ.get("KZ_KAM_BAS"): p1 = Vector(tuple(map(float, os.environ["KZ_KAM_BAS"].split(","))))
        t1 = Vector(kh); t2 = Vector(tuple(map(float, os.environ.get("KZ_HEDEF", ",".join(map(str, kh))).split(","))))
        if os.environ.get("KZ_HEDEF_BAS"): t1 = Vector(tuple(map(float, os.environ["KZ_HEDEF_BAS"].split(","))))
        top = int(os.environ.get("KZ_TOPLAM", son))
        for fr, p, tg in ((1, p1, t1), (top, p2, t2)):
            kam.location = p; kam.rotation_euler = (tg - p).to_track_quat("-Z", "Y").to_euler()
            kam.keyframe_insert("location", frame=fr); kam.keyframe_insert("rotation_euler", frame=fr)
    sc.render.filepath = CIKTI
    bpy.ops.render.render(animation=True)
    print("ANIM BITTI"); sys.exit()
sc.render.filepath = CIKTI
bpy.ops.render.render(write_still=True)
print("YAZILDI", CIKTI)
