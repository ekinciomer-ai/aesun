"""Kozmos Lab - Duduklu tencere: tamamen kodla (Blender/Cycles) gercekci 3D sahne.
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
    m = bpy.data.materials.new("alev"); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    em = nt.nodes.new("ShaderNodeEmission"); em.inputs["Color"].default_value = (0.15, 0.35, 1.0, 1); em.inputs["Strength"].default_value = 25
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    mix = nt.nodes.new("ShaderNodeMixShader")
    lw = nt.nodes.new("ShaderNodeLayerWeight"); lw.inputs["Blend"].default_value = 0.6
    nt.links.new(lw.outputs["Facing"], mix.inputs["Fac"])
    nt.links.new(em.outputs[0], mix.inputs[1]); nt.links.new(tr.outputs[0], mix.inputs[2])
    # kenarda saydam, ortada parlak degil -> tersine: kenar parlak (gaz alevi gibi)
    nt.links.new(mix.outputs[0], out.inputs["Surface"])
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
def tor(name, profil, m, adim=128):
    """(r, z) profilini Z ekseni etrafinda dondurerek kati cisim yapar."""
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    vs = [bm.verts.new((r, 0, z)) for r, z in profil]
    es = [bm.edges.new((vs[i], vs[i + 1])) for i in range(len(vs) - 1)]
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
    bpy.ops.object.transform_apply(scale=True)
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

# ---------------- duduklu tencere ----------------
R, H, T = 0.110, 0.165, 0.0035   # yaricap, yukseklik, et kalinligi (m)
parcalar = []

def tencere():
    gov = tor("govde", [
        (0.0, 0.0), (0.096, 0.0), (0.106, 0.002), (R, 0.010), (R, H - 0.006),
        (R + 0.006, H - 0.002), (R + 0.006, H), (R - T, H), (R - T, 0.012),
        (R - T - 0.008, T), (0.0, T)], CELIK)
    # kalin taban (kapsul taban)
    taban = tor("taban", [(0.0, -0.006), (0.090, -0.006), (0.094, -0.003), (0.094, 0.0), (0.0, 0.0)], CELIK)
    # kapak: kubbe + iceri giren etek
    prof = []
    N = 24
    for i in range(N + 1):
        r = 0.006 + (R - 0.004 - 0.006) * i / N
        prof.append((r, H + 0.004 + 0.024 * (1 - (r / R) ** 2.2)))
    prof += [(R + 0.004, H + 0.003), (R + 0.004, H - 0.001), (R - 0.004 - T, H - 0.002), (R - 0.004 - T, H - 0.012),
             (R - 0.006 - 2 * T, H - 0.012)]
    for i in range(N, -1, -1):
        r = 0.006 + (R - 0.006 - 2 * T - 0.006) * i / N
        prof.append((r, H + 0.004 - T + 0.024 * (1 - (r / R) ** 2.2)))
    prof.append(prof[0])  # profili kapat (kati cisim)
    kapak = tor("kapak", prof, CELIK)
    conta = simit("conta", R - 0.006, 0.0042, (0, 0, H - 0.004), LASTIK)
    # sap: govde uzun sapi + kapak sapi (kilitlenen cift sap)
    sap_kok = kutu("sap_kok", (0.030, 0.026, 0.018), (R + 0.012, 0, H - 0.020), CELIK, 0.003)
    sap = kutu("sap", (0.120, 0.030, 0.022), (R + 0.080, 0, H - 0.018), BAKALIT, 0.008, 5)
    ksap = kutu("kapak_sap", (0.125, 0.026, 0.016), (R + 0.074, 0, H + 0.010), BAKALIT, 0.007, 5)
    kilit = kutu("kilit_dugme", (0.016, 0.012, 0.006), (R + 0.030, 0, H + 0.020), KIRMIZI, 0.0025)
    karsi = kutu("karsi_sap", (0.050, 0.034, 0.018), (-(R + 0.026), 0, H - 0.024), BAKALIT, 0.007, 5)
    ust = H + 0.028
    # dudu (agirlik vana) + mili
    mil = silindir("vana_mili", 0.0045, 0.020, (0, 0, ust + 0.004), CELIK_PARLAK, pah=0.001)
    agirlik = silindir("dudu_agirlik", 0.017, 0.022, (0, 0, ust + 0.020), CELIK_PARLAK, kose=64, pah=0.004)
    topuz = silindir("dudu_topuz", 0.010, 0.014, (0, 0, ust + 0.037), BAKALIT, kose=48, pah=0.003)
    # emniyet subabi
    ex, ey = -0.045, 0.030
    zz = H + 0.004 + 0.024 * (1 - (math.hypot(ex, ey) / R) ** 2.2)
    sb = silindir("emniyet_subabi", 0.0065, 0.014, (ex, ey, zz + 0.006), CELIK_PARLAK, pah=0.0015)
    sbh = simit("subap_halka", 0.0072, 0.0018, (ex, ey, zz + 0.002), KIRMIZI)
    sbu = silindir("subap_uc", 0.0035, 0.006, (ex, ey, zz + 0.015), KIRMIZI, pah=0.001)
    return [gov, taban, kapak, conta, sap_kok, sap, ksap, kilit, karsi, mil, agirlik, topuz, sb, sbh, sbu]

parcalar = tencere()

def dondur(obs, ang):
    from mathutils import Matrix
    M = Matrix.Rotation(ang, 4, "Z")
    for o in obs:
        o.matrix_world = M @ o.matrix_world

# ---------------- ocak / tezgah ----------------
def ocak():
    bpy.ops.mesh.primitive_plane_add(size=3, location=(0, 0, -0.040))
    tez = bpy.context.object; tez.name = "tezgah"
    tm = mat("cam_ocak", (0.005, 0.005, 0.006), 0.0, 0.32, **{"Coat Weight": 1.0})
    tez.data.materials.append(tm)
    simit("izgara_halka", 0.085, 0.004, (0, 0, -0.012), DOKME)
    for a in range(5):
        ang = a * 2 * math.pi / 5
        kol = kutu(f"izgara_kol{a}", (0.11, 0.008, 0.010), (0.06 * math.cos(ang), 0.06 * math.sin(ang), -0.012), DOKME, 0.002)
        kol.rotation_euler = (0, 0, ang)
    silindir("brulor", 0.048, 0.014, (0, 0, -0.032), DOKME, pah=0.002)
    silindir("brulor_kapak", 0.040, 0.006, (0, 0, -0.022), mat("brulor_kapak", (0.03, 0.03, 0.03), 0.8, 0.4), pah=0.002)
    # alev dilleri
    for a in range(28):
        ang = a * 2 * math.pi / 28
        bpy.ops.mesh.primitive_cone_add(vertices=12, radius1=0.0045, radius2=0.0005, depth=0.022,
                                        location=(0.046 * math.cos(ang), 0.046 * math.sin(ang), -0.016))
        c = bpy.context.object
        c.rotation_euler = (math.cos(ang + math.pi / 2) * -0.9, math.sin(ang + math.pi / 2) * 0.9, 0)
        c.rotation_euler = (-math.sin(ang) * 0.9, math.cos(ang) * 0.9, 0)
        bpy.ops.object.shade_smooth(); c.data.materials.append(ALEV)
    # sicak isik (alevin tencere altina vurdugu)
    bpy.ops.object.light_add(type="POINT", location=(0, 0, -0.018)); l = bpy.context.object
    l.data.energy = 6; l.data.color = (0.3, 0.5, 1.0); l.data.shadow_soft_size = 0.05

def mutfak_duvari():
    """Arka planda cini duvar (Iznik esintili, alan derinligiyle bulanik)."""
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0.75, 0.45), rotation=(math.pi / 2, 0, 0))
    w = bpy.context.object; w.scale = (3, 1.5, 1)
    m = bpy.data.materials.new("cini"); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value = 0.15; b.inputs["Coat Weight"].default_value = 0.5
    br = nt.nodes.new("ShaderNodeTexBrick"); br.inputs["Scale"].default_value = 9; br.offset = 0.0
    br.inputs["Color1"].default_value = (0.36, 0.32, 0.27, 1); br.inputs["Color2"].default_value = (0.33, 0.30, 0.26, 1)
    br.inputs["Mortar"].default_value = (0.6, 0.6, 0.6, 1); br.inputs["Mortar Size"].default_value = 0.01
    br.inputs["Brick Width"].default_value = 0.5; br.inputs["Row Height"].default_value = 0.5
    vor = nt.nodes.new("ShaderNodeTexVoronoi"); vor.inputs["Scale"].default_value = 18
    mixc = nt.nodes.new("ShaderNodeMix"); mixc.data_type = "RGBA"
    mixc.inputs["B"].default_value = (0.02, 0.12, 0.35, 1)
    cr = nt.nodes.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].position = 0.0; cr.color_ramp.elements[1].position = 0.22
    nt.links.new(vor.outputs["Distance"], cr.inputs["Fac"])
    inv = nt.nodes.new("ShaderNodeInvert"); nt.links.new(cr.outputs["Color"], inv.inputs["Color"])
    nt.links.new(inv.outputs["Color"], mixc.inputs["Factor"])
    nt.links.new(br.outputs["Color"], mixc.inputs["A"])
    nt.links.new(mixc.outputs["Result"], b.inputs["Base Color"])
    w.data.materials.append(m)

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
    c.data.lens = odak; c.data.sensor_width = 36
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
sc.cycles.volume_biased = True   # buhar: ışın yürütme, yansız yönteme göre ~2,5 kat hızlı, görüntü aynı
sc.render.use_persistent_data = True
sc.cycles.adaptive_threshold = 0.05
sc.render.resolution_x = int(1080 * OLCEK); sc.render.resolution_y = int(1920 * OLCEK)
sc.render.image_settings.file_format = "PNG"
sc.view_settings.view_transform = "AgX"
try:
    sc.view_settings.look = "AgX - Medium High Contrast"
except Exception:
    pass

if KARE == "dis":
    ocak(); mutfak_duvari()
    dondur(parcalar, math.radians(-58))
    dunya("interior.exr", 0.25, 1.2)
    sc.view_settings.exposure = -0.6
    alan_isik((-0.6, -0.5, 0.9), (0, 0, 0.1), 45, 0.8, (1.0, 0.88, 0.75))   # pencere isigi (sicak)
    alan_isik((0.7, -0.2, 0.4), (0, 0, 0.12), 12, 0.5, (0.85, 0.9, 1.0))    # dolgu
    alan_isik((0.2, 0.6, 0.6), (0, 0, 0.15), 35, 0.4)                         # arka kenar isigi
    buhar((0, 0, H + 0.21), 0.30, 0.16, yog=700.0)
    kamera((0.0, -0.95, 0.30), (0.02, 0, 0.15), odak=50, f_stop=4.0, odak_mesafe=0.95)
elif KARE == "kesit":
    # ic: su, nohut, sikismis buhar
    tor("su", [(0.0, 0.004), (R - T - 0.0005, 0.004), (R - T - 0.0005, 0.085), (0.0, 0.085)], SU, 96)
    import random; random.seed(4)
    for i in range(260):
        rr = (R - T - 0.012) * math.sqrt(random.random()); aa = random.uniform(0.05, math.pi - 0.05)
        zz = random.uniform(0.012, 0.078) if i > 60 else random.uniform(0.008, 0.03)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.0055, segments=16, ring_count=10,
                                             location=(rr * math.cos(aa), rr * math.sin(aa), zz))
        n = bpy.context.object; n.scale = (1, 0.92, 0.95); n.rotation_euler = (random.random() * 3, random.random() * 3, 0)
        bpy.ops.object.shade_smooth(); n.data.materials.append(NOHUT)
    bm_ = buhar((0, 0.05, 0.13), 0.08, 0.2, yog=40.0)
    bm_.scale.y = 0.1
    for i in range(40):   # kabarciklar
        rr = (R - 0.02) * math.sqrt(random.random()); aa = random.uniform(0.1, math.pi - 0.1)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=random.uniform(0.0015, 0.004), location=(rr * math.cos(aa), rr * math.sin(aa), random.uniform(0.03, 0.084)))
        bpy.ops.object.shade_smooth(); bpy.context.object.data.materials.append(mat("kabarcik", (1, 1, 1), 0, 0.0, **{"Transmission Weight": 1.0, "IOR": 1.0}))
    dondur(parcalar, math.radians(35))
    kes(parcalar + [o for o in sc.objects if o.name.startswith("su")])
    bpy.ops.mesh.primitive_plane_add(size=6, location=(0, 0, -0.0065)); zemin = bpy.context.object
    zm = mat("studyo", (0.16, 0.17, 0.19), 0, 0.45)
    sc.view_settings.exposure = -0.5; zemin.data.materials.append(zm)
    bpy.ops.mesh.primitive_plane_add(size=6, location=(0, 1.2, 1), rotation=(math.pi / 2, 0, 0)); bpy.context.object.data.materials.append(zm)
    dunya("studio.exr", 0.3)
    alan_isik((-0.5, -0.6, 0.7), (0, 0, 0.1), 45, 0.9)
    alan_isik((0.6, -0.3, 0.3), (0, 0, 0.1), 25, 0.6, (0.9, 0.95, 1.0))
    alan_isik((0, 0.5, 0.6), (0, 0, 0.15), 50, 0.6)
    kamera((0.10, -0.66, 0.27), (0.0, 0, 0.105), odak=45, f_stop=8)
elif KARE == "dudu":
    ocak()
    dunya("night.exr", 0.15)
    alan_isik((-0.35, -0.10, 0.35), (0, 0, H + 0.04), 30, 0.25, (1.0, 0.9, 0.8))   # yan sert isik
    alan_isik((0.15, 0.35, 0.40), (0, 0, H + 0.06), 25, 0.3, (0.8, 0.9, 1.0))       # arka kenar
    # dudu kalkmis: agirlik ve topuz yukari, egik
    for n in ("dudu_agirlik", "dudu_topuz"):
        o = bpy.data.objects[n]; o.location.z += 0.008; o.rotation_euler = (0.12, 0.05, 0)
    buhar((0.0, 0.0, H + 0.205), 0.30, 0.12, egim=(0.05, 0.08, 0), yog=300.0)
    # kapak uzerinde yogusma damlalari
    import random; random.seed(7)
    dm = mat("damla", (1, 1, 1), 0, 0.0, **{"Transmission Weight": 1.0, "IOR": 1.33})
    for i in range(160):
        rr = random.uniform(0.025, R - 0.004); aa = random.uniform(0, 2 * math.pi)
        z = H + 0.004 + 0.024 * (1 - (rr / R) ** 2.2) + 0.0004
        bpy.ops.mesh.primitive_uv_sphere_add(radius=random.uniform(0.0007, 0.0018), segments=12, ring_count=8,
                                             location=(rr * math.cos(aa), rr * math.sin(aa), z))
        d = bpy.context.object; d.scale.z = 0.45; bpy.ops.object.shade_smooth(); d.data.materials.append(dm)
    kamera((0.09, -0.21, H + 0.115), (-0.01, 0, H + 0.04), odak=70, f_stop=4.0)

elif KARE in ("acik", "kilit"):
    ocak(); mutfak_duvari()
    dondur(parcalar, math.radians(-58))
    dunya("interior.exr", 0.25, 1.2)
    sc.view_settings.exposure = -0.6
    alan_isik((-0.6, -0.5, 0.9), (0, 0, 0.1), 45, 0.8, (1.0, 0.88, 0.75))
    alan_isik((0.7, -0.2, 0.4), (0, 0, 0.12), 12, 0.5, (0.85, 0.9, 1.0))
    alan_isik((0.2, 0.6, 0.6), (0, 0, 0.15), 35, 0.4)
    if KARE == "acik":
        # kapak yok: acik tencerede kaynayan su, buhar serbestce kacar
        for n in ("kapak", "conta", "kapak_sap", "kilit_dugme", "vana_mili", "dudu_agirlik", "dudu_topuz",
                  "emniyet_subabi", "subap_halka", "subap_uc"):
            bpy.data.objects[n].hide_render = True
        su = tor("su_yuzey", [(0.0, 0.010), (R - T - 0.0005, 0.010), (R - T - 0.0005, 0.120), (0.0, 0.120)], SU, 96)
        sm = su.modifiers.new("alt", "SUBSURF"); sm.levels = 2; sm.render_levels = 3
        tx = bpy.data.textures.new("kaynama", "CLOUDS"); tx.noise_scale = 0.012
        dp = su.modifiers.new("dalga", "DISPLACE"); dp.texture = tx; dp.strength = 0.004; dp.direction = "Z"
        import random; random.seed(11)
        KABARCIK = mat("kabarcik", (1, 1, 1), 0, 0.0, **{"Transmission Weight": 1.0, "IOR": 1.0})
        for i in range(70):
            rr = (R - 0.015) * math.sqrt(random.random()); aa = random.uniform(0, 2 * math.pi)
            bpy.ops.mesh.primitive_uv_sphere_add(radius=random.uniform(0.002, 0.006), segments=16, ring_count=8,
                                                 location=(rr * math.cos(aa), rr * math.sin(aa), 0.121))
            b = bpy.context.object; b.name = f"kab_{i}"; b.scale.z = 0.6; bpy.ops.object.shade_smooth(); b.data.materials.append(KABARCIK)
            b["faz"] = random.random(); b["z0"] = 0.118
        buhar((0, 0, H + 0.16), 0.36, 0.30, yog=90.0)
        kamera((0.0, -0.62, 0.42), (0.0, 0, 0.12), odak=45, f_stop=4.0)
    else:
        kamera((0.21, -0.27, H + 0.09), (0.07, -0.11, H + 0.012), odak=50, f_stop=4.0)

# ---------------- sahneye ozel hareket (kare isleyicisi) ----------------
def hareket(scene, *a):
    f = scene.frame_current; t = f / 24.0
    for o in scene.objects:
        if o.name.startswith("kab_"):          # acik tencere: yuzeyde kabarcik patlamasi
            p = (t * 1.6 + o["faz"]) % 1.0
            o.location.z = o["z0"] + 0.004 * math.sin(p * math.pi)
            sc_ = 0.3 + 0.9 * math.sin(p * math.pi); o.scale = (sc_, sc_, 0.6 * sc_)
        elif o.name.startswith("kabarcik"):    # kesit: dipten yukari yukselen kabarcik
            if "z0" not in o: o["z0"] = o.location.z; o["faz"] = (hash(o.name) % 1000) / 1000.0
            p = (t * 0.9 + o["faz"]) % 1.0
            o.location.z = 0.008 + p * 0.075
        elif o.name.startswith("nohut"):       # kaynayan suda hafif titresim
            if "x0" not in o: o["x0"] = tuple(o.location); o["faz"] = (hash(o.name) % 997) / 997.0 * 6.28
            x0 = o["x0"]; ph = o["faz"]
            o.location = (x0[0] + 0.0006 * math.sin(t * 9 + ph), x0[1] + 0.0006 * math.cos(t * 7 + ph), x0[2] + 0.0009 * math.sin(t * 11 + ph * 2))
    if KARE == "dudu":                          # dudu agirligi doner ve titrer
        for n in ("dudu_agirlik", "dudu_topuz"):
            o = scene.objects[n]
            if "z0" not in o: o["z0"] = o.location.z
            o.location.z = o["z0"] + 0.0015 * abs(math.sin(t * 14))
            o.rotation_euler = (0.10 + 0.04 * math.sin(t * 13), 0.05 * math.cos(t * 11), t * 4.0)

# nohut nesnelerini adlandir (kesit sahnesi primitifleri 'Sphere' adiyla gelir)
for o in list(sc.objects):
    if o.type == "MESH" and o.data.materials and o.data.materials[0].name.startswith("nohut"):
        o.name = "nohut"
    elif o.type == "MESH" and o.data.materials and o.data.materials[0].name.startswith("kabarcik") and not o.name.startswith("kab_"):
        o.name = "kabarcik"
bpy.app.handlers.frame_change_pre.append(hareket)

import os
ANIM = os.environ.get("KZ_ANIM")   # "bas,son" kare araligi (24 fps zaman tabani)
if ANIM:
    bas, son = map(int, ANIM.split(","))
    sc.render.fps = 24; sc.frame_start = bas; sc.frame_end = son; sc.frame_step = int(os.environ.get("KZ_ADIM", "1"))
    kam = sc.camera
    hedef_son = os.environ.get("KZ_KAM_SON")   # "x,y,z" kamera bitis konumu
    if hedef_son:
        p1 = kam.location.copy(); p2 = Vector(tuple(map(float, hedef_son.split(","))))
        if os.environ.get("KZ_KAM_BAS"): p1 = Vector(tuple(map(float, os.environ["KZ_KAM_BAS"].split(","))))
        tgt = Vector(tuple(map(float, os.environ["KZ_HEDEF"].split(","))))
        top = int(os.environ.get("KZ_TOPLAM", son))
        for f, p in ((1, p1), (top, p2)):
            kam.location = p; kam.rotation_euler = (tgt - p).to_track_quat("-Z", "Y").to_euler()
            kam.keyframe_insert("location", frame=f); kam.keyframe_insert("rotation_euler", frame=f)
            if kam.data.dof.use_dof:
                kam.data.dof.focus_distance = (tgt - p).length; kam.data.dof.keyframe_insert("focus_distance", frame=f)
        for fc in kam.animation_data.action.fcurves if hasattr(kam.animation_data.action, "fcurves") else []:
            for k in fc.keyframe_points: k.interpolation = "SINE"; k.easing = "EASE_IN_OUT"
    sc.render.filepath = CIKTI
    bpy.ops.render.render(animation=True)
    print("ANIM BITTI"); sys.exit()
bpy.context.view_layer.update()
import os
if os.environ.get("KZ_DEBUG"):
    dg=bpy.context.evaluated_depsgraph_get()
    for o in sc.objects:
        if o.type=="MESH" and not o.name.startswith(("nohut","Sphere","kabarcik")):
            e=o.evaluated_get(dg); print("OBJ",o.name,[round(v,3) for v in e.dimensions],[round(v,3) for v in o.location], o.hide_render)
    print("CAM",sc.camera.location, sc.camera.rotation_euler)
    sys.exit()
sc.render.filepath = CIKTI
bpy.ops.render.render(write_still=True)
print("YAZILDI", CIKTI)
