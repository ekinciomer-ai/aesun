"""Kozmos Lab - Asansor: tamamen kodla (Blender/Cycles) gercekci 3D sahne.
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

def zk(t):
    """Kabin taban yüksekliği (zamanla): yavaşça iner."""
    return 4.2 - 0.12 * t

def cubuk(name, a, b, r, m, kose=12):
    a, b = Vector(a), Vector(b); d = b - a
    bpy.ops.mesh.primitive_cylinder_add(vertices=kose, radius=r, depth=d.length, location=(a + b) / 2)
    o = bpy.context.object; o.name = name; o.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
    bpy.ops.object.shade_smooth(); o.data.materials.append(m); return o

NH = 6                         # halat sayısı
SHX = 0.0                      # tahrik kasnağı merkezi x
KW = 0.55                      # karşı ağırlık x
def kuyu():
    kutu("arka_duvar", (2*KX + 0.4, 0.2, HK + 1.6), (0, KY + 0.1, (HK + 1.6)/2 - 0.3), BETON, pah=0.01)
    kutu("sol_duvar", (0.2, 2*KY + 0.2, HK + 1.6), (-KX - 0.1, 0.1, (HK + 1.6)/2 - 0.3), BETON, pah=0.01)
    kutu("sag_duvar", (0.2, 2*KY + 0.2, HK + 1.6), (KX + 0.1 + 0.6, 0.1, (HK + 1.6)/2 - 0.3), BETON, pah=0.01)
    kutu("taban", (2*KX + 1.2, 2*KY + 0.4, 0.3), (0.3, 0.1, -0.45), BETON, pah=0.01)
    kutu("makine_doseme", (2*KX + 1.2, 2*KY + 0.4, 0.25), (0.3, 0.1, HK + 0.1), BETON, pah=0.01)
    # kılavuzlar (T profil): kabin için iki yanda, karşı ağırlık için arkada
    for sx in (-1, 1):
        kutu(f"kilavuz{sx}", (0.05, 0.12, HK), (sx*(KX - 0.12), 0.0, HK/2), CELIK, pah=0.003)
        kutu(f"kilavuz_ag{sx}", (0.012, 0.06, HK), (sx*(KX - 0.12) - sx*0.035, 0.0, HK/2), CELIK, pah=0.002)
    for sx in (-1, 1):
        kutu(f"kw_kilavuz{sx}", (0.03, 0.06, HK), (KX + 0.42 + sx*0.22, 0.55, HK/2), CELIK, pah=0.002)
    # kat kapıları izleri
    for k in range(3):
        kutu(f"esik{k}", (1.0, 0.06, 0.04), (0, KY - 0.02, 0.5 + k*3.0), CELIK_PARLAK, pah=0.004)

def kabin():
    obs = []
    obs.append(kutu("kabin_taban", (1.6, 1.4, 0.12), (0, 0, 0.06), BOYA, pah=0.01))
    obs.append(kutu("kabin_tavan", (1.6, 1.4, 0.10), (0, 0, 2.35), BOYA, pah=0.01))
    obs.append(kutu("kabin_arka", (1.6, 0.05, 2.2), (0, 0.68, 1.2), KABIN_IC, pah=0.005))
    obs.append(kutu("kabin_sol", (0.05, 1.4, 2.2), (-0.78, 0, 1.2), KABIN_IC, pah=0.005))
    obs.append(kutu("kabin_sag", (0.05, 1.4, 2.2), (0.78, 0, 1.2), KABIN_IC, pah=0.005))
    obs.append(kutu("lamba", (0.8, 0.3, 0.02), (0, 0, 2.29), LAMBA, pah=0.002))
    # askı çerçevesi (karkas): iki dikme + üst traverse
    for sx in (-1, 1):
        obs.append(kutu(f"dikme{sx}", (0.08, 0.12, 2.9), (sx*0.88, 0, 1.3), SARI, pah=0.004))
        # kılavuz pabuçları
        obs.append(kutu(f"pabuc_ust{sx}", (0.1, 0.16, 0.14), (sx*0.94, 0, 2.6), KIRMIZI_B, pah=0.005))
    obs.append(kutu("traverse", (1.9, 0.14, 0.14), (0, 0, 2.75), SARI, pah=0.005))
    obs.append(kutu("alt_traverse", (1.9, 0.14, 0.14), (0, 0, -0.12), SARI, pah=0.005))
    # fren kutuları (kılavuz başında, kabin altında)
    for sx in (-1, 1):
        obs.append(kutu(f"fren_kutu{sx}", (0.14, 0.22, 0.26), (sx*0.94, 0, -0.12), KIRMIZI_B, pah=0.006))
    # fren kolu (regülatör halatına bağlı)
    obs.append(cubuk("fren_kolu", (-0.94, -0.15, -0.05), (0.94, -0.15, -0.05), 0.02, CELIK))
    return obs

TAKOZ = []
def takozlar():
    for sx in (-1, 1):
        for sy in (-1, 1):
            bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=0.07, radius2=0.025, depth=0.26, location=(0, 0, 0))
            o = bpy.context.object; o.name = f"takoz{sx}{sy}"; o.data.materials.append(CELIK_PARLAK)
            TAKOZ.append((o, sx, sy))

def karsi_agirlik():
    obs = [kutu("kw_cerceve", (0.42, 0.14, 1.8), (0, 0, 0.9), SARI, pah=0.006)]
    for i in range(12):
        obs.append(kutu(f"kw_blok{i}", (0.36, 0.12, 0.13), (0, 0, 0.1 + i*0.135), DOKME, pah=0.006))
    return obs

def makine():
    kutu("motor", (0.5, 0.45, 0.45), (-0.55, 0.2, HK + 0.48), YESIL, pah=0.02)
    silindir("tahrik_mili", 0.05, 0.9, (-0.1, 0.2, HK + 0.55), CELIK).rotation_euler = (0, math.pi/2, 0)
    k = silindir("tahrik_kasnagi", 0.32, 0.22, (0.27, 0.2, HK + 0.55), DOKME, kose=48)
    k.rotation_euler = (0, math.pi/2, 0)
    silindir("saptirma", 0.25, 0.2, (KX + 0.42, 0.55, HK + 0.5), DOKME, kose=48).rotation_euler = (0, math.pi/2, 0)
    # regülatör: küçük kasnak + iki dışa açılan kol (merkezkaç ağırlığı)
    g = silindir("regulator", 0.16, 0.05, (-0.85, -0.55, HK + 0.5), KIRMIZI_B, kose=40); g.rotation_euler = (0, math.pi/2, 0)
    kutu("reg_ayak", (0.1, 0.25, 0.35), (-0.85, -0.55, HK + 0.2), KIRMIZI_B, pah=0.01)
    silindir("gergi_kasnagi", 0.12, 0.05, (-0.85, -0.55, 0.25), KIRMIZI_B, kose=32).rotation_euler = (0, math.pi/2, 0)

REG_KOL = []
def reg_kollar():
    for s in (-1, 1):
        o = kutu(f"reg_kol{s}", (0.03, 0.03, 0.14), (0, 0, 0), SARI, pah=0.004)
        b = silindir(f"reg_agirlik{s}", 0.035, 0.03, (0, 0, 0), CELIK_PARLAK, kose=16)
        REG_KOL.append((o, b, s))

HALATLAR = []
def halatlar():
    # kabin tarafı: makara üstünden aşağı; karşı ağırlık tarafı ayrıca
    for i in range(NH):
        y = 0.0
        dx = 0.028*(i - (NH-1)/2)
        h1 = cubuk(f"halat_k{i}", (0, 0, 0), (0, 0, 1.0), 0.011, HALAT, 8)
        h2 = cubuk(f"halat_w{i}", (0, 0, 0), (0, 0, 1.0), 0.011, HALAT, 8)
        cubuk(f"halat_ust{i}", (0.27 + dx, 0.2, HK + 0.87), (KX + 0.42 + dx, 0.55, HK + 0.75), 0.011, HALAT, 8)
        HALATLAR.append((h1, h2, y, i))
    # regülatör halatı (ince, kırmızı-gri)
    global REG_H1, REG_H2
    REG_H1 = cubuk("reg_halat_1", (-0.85, -0.39, 0.3), (-0.85, -0.39, HK + 0.5), 0.004, HALAT, 6)
    REG_H2 = cubuk("reg_halat_2", (-0.85, -0.71, 0.3), (-0.85, -0.71, HK + 0.5), 0.004, HALAT, 6)

def yerles(o, a, b):
    a, b = Vector(a), Vector(b); d = b - a
    o.location = (a + b)/2; o.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
    o.scale = (1, 1, max(0.001, d.length / o.data.dimensions_z)) if hasattr(o.data, "dimensions_z") else (1, 1, d.length / o["L0"])

KAB = kabin(); KW_OBS = karsi_agirlik()
for o in KAB: o["z0"] = o.location.z
for o in KW_OBS: o["z0"] = o.location.z
kuyu(); makine(); takozlar(); reg_kollar(); halatlar()
for h1, h2, y, i in HALATLAR:
    h1["L0"] = 1.0; h2["L0"] = 1.0

FREN_T = float(os.environ.get("KZ_FREN", "-1"))   # bu saniyeden sonra frenler kapanır (yalnız fren karesi)

def hareket(scene, *a):
    f = scene.frame_current; t = f / 24.0
    z = zk(t) if FREN_T < 0 else zk(min(t, FREN_T + 0.4))
    if KARE == "fren" and FREN_T >= 0 and t > FREN_T: z = zk(FREN_T) - 0.05*min(1, (t - FREN_T)/0.4)
    for o in KAB: o.location.z = o["z0"] + z
    zw = (HK - 2.6) - z          # karşı ağırlık ters yönde
    for o in KW_OBS: o.location = (KX + 0.42, 0.55, o["z0"] + zw)
    for h1, h2, y, i in HALATLAR:
        dx = 0.27 + 0.028*(i - (NH-1)/2)
        yerles(h1, (dx, -0.12, z + 2.82), (dx, -0.12, HK + 0.55))
        yerles(h2, (KX + 0.42 + 0.028*(i - (NH-1)/2), 0.55 - 0.25, zw + 1.8), (KX + 0.42 + 0.028*(i - (NH-1)/2), 0.30, HK + 0.5))
    ac = 2.3 * t * 0.12 / 0.16                          # kasnak açısı
    for nm in ("tahrik_kasnagi", "saptirma", "regulator", "gergi_kasnagi"):
        ob = bpy.data.objects[nm]; ob.rotation_euler = (ac, math.pi/2, 0)
    # regülatör kolları: hız artınca açılır (fren karesinde)
    acil = 0.0
    if FREN_T >= 0: acil = min(1.0, max(0.0, (t - (FREN_T - 1.0)) / 1.0))
    for o, b, s in REG_KOL:
        th = ac + (0 if s > 0 else math.pi)
        r = 0.05 + 0.07*acil
        p = Vector((-0.80, -0.55 + r*math.cos(th), HK + 0.5 + r*math.sin(th)))
        o.location = p; o.rotation_euler = (th, 0, 0)
        b.location = p + Vector((0.0, 0.05*math.cos(th), 0.05*math.sin(th)))
    # takozlar: kılavuzun iki yanında, fren anında yukarı kayıp sıkışır
    kap = 0.0
    if FREN_T >= 0: kap = min(1.0, max(0.0, (t - FREN_T)/0.3))
    for o, sx, sy in TAKOZ:
        o.location = (sx*(KX - 0.12), sy*(0.12 - 0.05*kap), z - 0.42 + 0.12*kap)
        o.rotation_euler = (0, 0, math.pi/4)
    IKAZ.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 8.0*kap

kutu("ikaz_lamba", (0.06, 0.06, 0.06), (-0.85, -0.55, HK + 0.72), IKAZ, pah=0.01)
dunya("interior.exr", 0.35, 0.8)
sc.view_settings.exposure = -0.9
alan_isik((-2.5, -4.0, HK + 2), (0, 0, HK - 2), 900, 2.5)
alan_isik((3.0, -3.5, 3.0), (0, 0, 3.0), 700, 2.5, (1.0, 0.92, 0.85))
alan_isik((0.0, -2.0, 0.6), (0, 0.5, 2.0), 200, 1.5, (0.8, 0.88, 1.0))

KAMERA = {
    "dis":       ((-3.6, -10.5, 6.6), (0.3, 0.2, 4.8), 35, None),
    "ust":       ((1.6, -3.2, HK + 1.1), (0.1, 0.2, HK + 0.3), 35, None),
    "karsi":     ((-2.0, -7.0, 7.4), (0.8, 0.3, 5.6), 35, None),
    "regulator": ((-0.2, -1.9, HK + 0.9), (-0.85, -0.55, HK + 0.45), 40, None),
    "fren":      ((-0.1, -1.6, 3.5), (-0.98, 0.0, 3.85), 32, None),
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
            if kam.data.dof.use_dof:
                kam.data.dof.focus_distance = (tg - p).length; kam.data.dof.keyframe_insert("focus_distance", frame=fr)
    sc.render.filepath = CIKTI
    bpy.ops.render.render(animation=True)
    print("ANIM BITTI"); sys.exit()
sc.render.filepath = CIKTI
bpy.ops.render.render(write_still=True)
print("YAZILDI", CIKTI)
