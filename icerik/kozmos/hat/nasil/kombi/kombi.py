"""Kozmos Lab - Kombi: tamamen kodla (Blender/Cycles) gercekci 3D sahne.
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


# ======================= KOMBI =======================
import random
FONT_MONO = "/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-ExtraBold.ttf"
FONT_INTER = "/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf"

EMAYE = mat("emaye_beyaz", (0.86, 0.86, 0.84), 0.0, 0.28, **{"Coat Weight": 0.6, "Coat Roughness": 0.08})
PANEL = mat("panel_koyu", (0.035, 0.037, 0.04), 0.0, 0.4)
GRI = mat("gri_plastik", (0.25, 0.26, 0.27), 0.0, 0.45)
BAKIR = mat("bakir", (0.95, 0.55, 0.38), 1.0, 0.22)
KIRMIZI_BORU = mat("boru_kirmizi", (0.55, 0.035, 0.02), 0.2, 0.3, **{"Coat Weight": 0.5})
MAVI_BORU = mat("boru_mavi", (0.02, 0.12, 0.55), 0.2, 0.3, **{"Coat Weight": 0.5})
ACIKMAVI_BORU = mat("boru_acikmavi", (0.10, 0.45, 0.75), 0.2, 0.3, **{"Coat Weight": 0.5})
TURUNCU_BORU = mat("boru_turuncu", (0.85, 0.28, 0.03), 0.2, 0.3, **{"Coat Weight": 0.5})
SARI_BORU = mat("boru_sari", (0.85, 0.62, 0.05), 0.4, 0.3)
GENLESME = mat("genlesme_kirmizi", (0.45, 0.02, 0.02), 0.0, 0.35, **{"Coat Weight": 0.4})
SEFFAF = mat("seffaf_plastik", (0.92, 0.93, 0.95), 0.0, 0.18, **{"Transmission Weight": 0.55, "IOR": 1.45, "Subsurface Weight": 0.3})
SU_DAMLA = mat("su_damla", (1, 1, 1), 0.0, 0.02, **{"Transmission Weight": 1.0, "IOR": 1.333})
CO2 = mat("co2_gri", (0.18, 0.19, 0.2), 0.0, 0.35)
H2O = mat("h2o_beyaz", (0.95, 0.97, 1.0), 0.0, 0.25, **{"Emission Color": (0.6, 0.8, 1.0, 1), "Emission Strength": 0.6})
YAZI_BEYAZ = mat("yazi_beyaz", (0.9, 0.9, 0.9), 0.0, 0.5)
YAZI_SIYAH = mat("yazi_siyah", (0.01, 0.01, 0.01), 0.0, 0.5)
GOSTERGE_YUZ = mat("gosterge_yuz", (0.92, 0.92, 0.9), 0.0, 0.4)
YESIL = mat("yesil_bolge", (0.05, 0.5, 0.12), 0.0, 0.4)
IBRE = mat("ibre", (0.75, 0.03, 0.02), 0.0, 0.35)
CAM = mat("gosterge_cami", (1, 1, 1), 0.0, 0.0, **{"Transmission Weight": 1.0, "IOR": 1.5})
LCD = mat("lcd", (0.0, 0.0, 0.0), 0.0, 0.3, **{"Emission Color": (0.35, 0.75, 1.0, 1), "Emission Strength": 6.0})
ISI = mat("isi_turuncu", (1, 0.4, 0.05), 0.0, 0.5, **{"Emission Color": (1.0, 0.35, 0.04, 1), "Emission Strength": 4.0})

W, D, H = 0.44, 0.30, 0.72          # kasa (gen, derinlik, yukseklik); duvar y=+0.15
T = 0.008
DUVAR_Y = D / 2 + 0.002

def boru(name, noktalar, r, m, kapali=False):
    cu = bpy.data.curves.new(name, "CURVE"); cu.dimensions = "3D"
    sp = cu.splines.new("POLY"); sp.points.add(len(noktalar) - 1)
    for p, q in zip(sp.points, noktalar): p.co = (*q, 1)
    sp.use_cyclic_u = kapali
    cu.bevel_depth = r; cu.bevel_resolution = 6; cu.use_fill_caps = True
    ob = bpy.data.objects.new(name, cu); sc.collection.objects.link(ob); ob.data.materials.append(m)
    return ob

def dirsekli(pts, yr=0.02, n=6):
    """Kose noktalarini yuvarlatir (dirsek)."""
    out = [Vector(pts[0])]
    for i in range(1, len(pts) - 1):
        a, b, c = Vector(pts[i - 1]), Vector(pts[i]), Vector(pts[i + 1])
        d1 = (a - b); d2 = (c - b)
        r1 = min(yr, d1.length / 2); r2 = min(yr, d2.length / 2)
        p1 = b + d1.normalized() * r1; p2 = b + d2.normalized() * r2
        for k in range(n + 1):
            t = k / n
            out.append((1 - t) ** 2 * p1 + 2 * (1 - t) * t * b + t ** 2 * p2)
    out.append(Vector(pts[-1]))
    return [tuple(v) for v in out]

YARIM = KARE in ("brulor", "yogusma", "xray", "ici")
def sarmal(name, R, r, z0, h, tur, m, merkez=(0, 0)):
    n = int(tur * 48)
    pts = [(merkez[0] + R * math.cos(2 * math.pi * tur * i / n), merkez[1] + R * math.sin(2 * math.pi * tur * i / n), z0 + h * i / n) for i in range(n + 1)]
    if not YARIM:
        return boru(name, pts, r, m)
    # kesit: yalnizca arka yari (y >= merkez) kalir
    parca, son = [], None
    for i, p in enumerate(pts):
        if p[1] >= merkez[1]:
            parca.append(p)
        elif parca:
            son = boru(name, parca, r, m); parca = []
    if len(parca) > 1: son = boru(name, parca, r, m)
    return son

def yazi(metin, konum, boyut, m, font=FONT_INTER, rot=(math.pi / 2, 0, 0), hiza="CENTER", ad="yazi"):
    cu = bpy.data.curves.new(ad, "FONT"); cu.body = metin; cu.size = boyut
    cu.font = bpy.data.fonts.load(font, check_existing=True); cu.align_x = hiza; cu.align_y = "CENTER"; cu.extrude = 0.0004
    ob = bpy.data.objects.new(ad, cu); sc.collection.objects.link(ob)
    ob.location = konum; ob.rotation_euler = rot; ob.data.materials.append(m); return ob

KAPAK = []        # xray'de gizlenecek parcalar
def kasa():
    obs = []
    obs.append(kutu("kasa_arka", (W, T, H), (0, D / 2 - T / 2, H / 2), EMAYE, pah=0.002))
    obs.append(kutu("kasa_sol", (T, D, H), (-W / 2 + T / 2, 0, H / 2), EMAYE, pah=0.003))
    obs.append(kutu("kasa_sag", (T, D, H), (W / 2 - T / 2, 0, H / 2), EMAYE, pah=0.003))
    obs.append(kutu("kasa_ust", (W, D, T), (0, 0, H - T / 2), EMAYE, pah=0.003))
    obs.append(kutu("kasa_alt", (W, D, T), (0, 0, T / 2), EMAYE, pah=0.003))
    on = kutu("on_kapak", (W + 0.004, 0.012, H - 0.115), (0, -D / 2 - 0.004, 0.115 + (H - 0.115) / 2), EMAYE, pah=0.012, seg=6)
    KAPAK.append(on)
    # kontrol paneli (alt on)
    pn = kutu("panel", (W + 0.004, 0.035, 0.105), (0, -D / 2 + 0.006, 0.0525), PANEL, pah=0.008, seg=5)
    lcd = kutu("lcd_cerceve", (0.11, 0.004, 0.045), (-0.03, -D / 2 - 0.013, 0.058), mat("lcd_zemin", (0.01, 0.02, 0.03), 0, 0.1), pah=0.003)
    global LCD_YAZI
    LCD_YAZI = {}
    for deger in ("80°", "55°", "1.5", "E 10"):
        y = yazi(deger, (-0.03, -D / 2 - 0.0156, 0.058), 0.03, LCD, FONT_MONO, ad="lcd_" + deger)
        y.hide_render = deger != "55°"; LCD_YAZI[deger] = y
    dugmeler = []
    for i, x in enumerate((0.07, 0.15)):
        dg = silindir(f"dugme{i}", 0.022, 0.022, (x, -D / 2 - 0.017, 0.055), GRI, kose=48, pah=0.003)
        dg.rotation_euler = (math.pi / 2, 0, 0)
        ck = kutu(f"dugme_cizgi{i}", (0.003, 0.003, 0.014), (x, -D / 2 - 0.0285, 0.055 + 0.008), YAZI_BEYAZ, pah=0.0008)
        ck.parent = dg; ck.matrix_parent_inverse = dg.matrix_world.inverted()
        dugmeler.append(dg)
    # dugme cevresi olcek isaretleri
    for k in range(9):
        a = math.radians(-135 + 270 * k / 8)
        kutu(f"olcek{k}", (0.0015, 0.001, 0.005), (0.07 + 0.029 * math.sin(a), -D / 2 - 0.0125, 0.055 + 0.029 * math.cos(a)), YAZI_BEYAZ, pah=0).rotation_euler = (0, -a, 0)
    # basinc gostergesi
    gosterge((-0.155, -D / 2 - 0.013, 0.055), 0.032)
    # baca (ic ice iki boru)
    silindir("baca_dis", 0.065, 0.26, (0, 0.0, H + 0.13), EMAYE, kose=64, pah=0.002)
    silindir("baca_ic", 0.04, 0.27, (0, 0.0, H + 0.135), GRI, kose=48)
    return obs, dugmeler

def gosterge(c, R):
    global IBRE_OB
    yuz = silindir("gosterge_yuz", R, 0.004, c, GOSTERGE_YUZ, kose=64); yuz.rotation_euler = (math.pi / 2, 0, 0)
    hl = simit("gosterge_halka", R + 0.002, 0.0035, (c[0], c[1] - 0.002, c[2]), CELIK_PARLAK, rot=(math.pi / 2, 0, 0))
    # yesil bolge 1-2 bar
    yay = []
    for k in range(25):
        a = math.radians(-135 + 270 * (1 + k / 24) / 4)
        yay.append((c[0] + 0.80 * R * math.sin(a), c[1] - 0.0024, c[2] + 0.80 * R * math.cos(a)))
    yb = boru("yesil_yay", yay, 0.0024, YESIL); yb.scale = (1, 1, 1)
    for k in range(17):
        a = math.radians(-135 + 270 * k / 16); uz = 0.007 if k % 4 == 0 else 0.0035
        kutu(f"cizgi{k}", (0.0009, 0.0008, uz), (c[0] + (R * 0.92 - uz / 2) * math.sin(a), c[1] - 0.0026, c[2] + (R * 0.92 - uz / 2) * math.cos(a)), YAZI_SIYAH, pah=0).rotation_euler = (0, -a, 0)
        if k % 4 == 0:
            yazi(str(k // 4), (c[0] + R * 0.58 * math.sin(a), c[1] - 0.0026, c[2] + R * 0.58 * math.cos(a)), 0.0085, YAZI_SIYAH, FONT_INTER)
    yazi("bar", (c[0], c[1] - 0.0026, c[2] - R * 0.45), 0.006, YAZI_SIYAH, FONT_INTER)
    # ibre: pivot gostergenin merkezi, y ekseni etrafinda doner
    bpy.ops.object.empty_add(location=(c[0], c[1] - 0.004, c[2])); IBRE_OB = bpy.context.object; IBRE_OB.name = "ibre_pivot"
    ib = kutu("ibre", (0.0022, 0.0012, R * 0.85), (c[0], c[1] - 0.004, c[2] + R * 0.32), IBRE, pah=0.0005)
    ib.parent = IBRE_OB; ib.matrix_parent_inverse = IBRE_OB.matrix_world.inverted()
    silindir("ibre_gobek", 0.0035, 0.003, (c[0], c[1] - 0.0045, c[2]), IBRE).rotation_euler = (math.pi / 2, 0, 0)
    cm = silindir("gosterge_cam", R, 0.002, (c[0], c[1] - 0.007, c[2]), CAM, kose=64); cm.rotation_euler = (math.pi / 2, 0, 0)
    ibre_bar(1.5)

def ibre_bar(bar):
    IBRE_OB.rotation_euler = (0, math.radians(-135 + 270 * bar / 4), 0)

BRULOR_C = Vector((0, -0.01, 0.40))
def ic_aksam():
    """Brulor, ana esanjor, yogusma esanjoru, fan, pompa, plakali esanjor, genlesme tanki, sifon, borular."""
    obs = []
    c = BRULOR_C
    # yanma odasi: paslanmaz sarmal (ana esanjor)
    obs.append(sarmal("ana_esanjor", 0.085, 0.009, c.z - 0.06, 0.15, 6.5, CELIK, (c.x, c.y)))
    # sarmalin tepe ve tabaninda kapak plakalari
    obs.append(tor("yanma_tepe", [(0, 0.0), (0.098, 0.0), (0.098, 0.012), (0, 0.012)], CELIK).__class__ and None)
    tp = bpy.data.objects["yanma_tepe"]; tp.location = (c.x, c.y, c.z + 0.10)
    # brulor: delikli silindir + alev konileri
    br = silindir("brulor", 0.032, 0.10, (c.x, c.y, c.z + 0.035), mat("brulor_celik", (0.6, 0.6, 0.62), 1.0, 0.35), kose=48)
    global ALEVLER
    ALEVLER = []
    for i in range(18):
        for j in range(5):
            a = 2 * math.pi * (i + 0.5 * (j % 2)) / 18
            z = c.z + 0.0 + j * 0.018
            bpy.ops.mesh.primitive_cone_add(vertices=12, radius1=0.0045, radius2=0.0, depth=0.03,
                                            location=(c.x + 0.047 * math.cos(a), c.y + 0.047 * math.sin(a), z))
            co = bpy.context.object; co.name = "alev"; co.rotation_euler = (0, math.pi / 2, a)
            co.data.materials.append(ALEV); bpy.ops.object.shade_smooth(); ALEVLER.append(co)
    bpy.ops.object.light_add(type="POINT", location=(c.x, c.y, c.z + 0.04)); l = bpy.context.object
    l.data.energy = 6; l.data.color = (0.35, 0.55, 1.0); l.data.shadow_soft_size = 0.03; l.name = "alev_isik"
    # gaz hatti: sari boru brulore
    # gaz: sag kenardan yukari, fanin venturisine (on karisimli brulor)
    boru("gaz_boru", dirsekli([(0.15, DUVAR_Y + 0.01, -0.26), (0.15, 0.06, -0.26), (0.15, 0.06, 0.25), (0.175, 0.06, 0.30), (0.175, 0.06, H - 0.07), (0.10, 0.03, H - 0.07)], 0.025), 0.008, SARI_BORU)
    kutu("gaz_vanasi", (0.05, 0.045, 0.06), (0.15, 0.06, 0.22), mat("vana_siyah", (0.02, 0.02, 0.02), 0.3, 0.35), pah=0.004)
    # yogusma esanjoru (altta, ikinci sarmal, soguk donus suyu buradan girer)
    global YOG_Z
    YOG_Z = c.z - 0.16
    obs.append(sarmal("yogusma_esanjor", 0.085, 0.008, YOG_Z, 0.07, 3.5, mat("celik_soguk", (0.62, 0.72, 0.9), 1.0, 0.2), (c.x, c.y)))
    kab = tor("yogusma_tava", [(0, 0), (0.105, 0), (0.105, 0.03), (0.099, 0.03), (0.099, 0.006), (0, 0.006)], CELIK)
    kab.location = (c.x, c.y, YOG_Z - 0.035)
    # fan + karisim kutusu ustte
    fn = silindir("fan", 0.06, 0.05, (0, 0.0, H - 0.07), GRI, kose=48, pah=0.004)
    silindir("fan_motor", 0.03, 0.04, (0.07, 0.0, H - 0.07), PANEL, kose=32).rotation_euler = (0, math.pi / 2, 0)
    boru("fan_kanal", [(0, -0.01, c.z + 0.11), (0, -0.01, H - 0.095)], 0.028, GRI)
    # genlesme tanki (arka, yassi kirmizi silindir)
    gt = silindir("genlesme", 0.14, 0.035, (0, D / 2 - 0.03, 0.42), GENLESME, kose=64, pah=0.008); gt.rotation_euler = (math.pi / 2, 0, 0)
    # pompa
    pm = silindir("pompa", 0.035, 0.06, (0.05, 0.0, 0.135), GRI, kose=48, pah=0.004); pm.rotation_euler = (math.pi / 2, 0, 0)
    silindir("pompa_motor", 0.028, 0.05, (0.05, -0.05, 0.135), PANEL, kose=32, pah=0.003).rotation_euler = (math.pi / 2, 0, 0)
    # plakali esanjor
    global PLAKA_C
    PLAKA_C = Vector((-0.11, 0.0, 0.16))
    for k in range(13):
        m = CELIK if k % 2 == 0 else CELIK_PARLAK
        kutu(f"plaka{k}", (0.004, 0.09, 0.13), (PLAKA_C.x - 0.03 + k * 0.005, PLAKA_C.y, PLAKA_C.z), m, pah=0.0015)
    kutu("plaka_on", (0.006, 0.1, 0.14), (PLAKA_C.x - 0.036, PLAKA_C.y, PLAKA_C.z), CELIK, pah=0.003)
    kutu("plaka_arka", (0.006, 0.1, 0.14), (PLAKA_C.x + 0.036, PLAKA_C.y, PLAKA_C.z), CELIK, pah=0.003)
    for dy, dz in ((-0.032, 0.05), (0.032, 0.05), (-0.032, -0.05), (0.032, -0.05)):
        silindir("plaka_cikis", 0.009, 0.02, (PLAKA_C.x - 0.045, PLAKA_C.y + dy, PLAKA_C.z + dz), CELIK_PARLAK).rotation_euler = (0, math.pi / 2, 0)
    # sifon + yogusma suyu hortumu (seffaf)
    silindir("sifon", 0.022, 0.07, (0.14, 0.04, 0.10), SEFFAF, kose=32, pah=0.004)
    boru("yogusma_hat", dirsekli([(c.x + 0.06, c.y, YOG_Z - 0.035), (0.14, 0.04, YOG_Z - 0.06), (0.14, 0.04, 0.135)], 0.02), 0.006, SEFFAF)
    global DAMLA_UC
    DAMLA_UC = Vector((0.14, 0.04, -0.36))
    boru("tahliye_hortum", dirsekli([(0.14, 0.04, 0.065), (0.14, 0.04, -0.05), (0.14, 0.04, DAMLA_UC.z)], 0.03), 0.008, SEFFAF)
    # tesisat borulari (alttan cikis)
    def cikis(name, x, m, ust):
        return boru(name, dirsekli(ust + [(x, 0.06, 0.06), (x, 0.06, -0.20 - 0.03 * (x > 0)), (x, DUVAR_Y + 0.01, -0.20 - 0.03 * (x > 0))], 0.03), 0.0095, m)
    cikis("petek_gidis", -0.17, KIRMIZI_BORU, [(c.x - 0.05, c.y + 0.04, c.z + 0.08), (-0.17, 0.06, c.z + 0.08)])                  # sicak gidis
    cikis("petek_donus", -0.06, MAVI_BORU, [(c.x - 0.07, c.y + 0.03, YOG_Z + 0.01), (-0.06, 0.06, YOG_Z + 0.01)])                 # soguk donus -> yogusma
    cikis("musluk_soguk", 0.03, ACIKMAVI_BORU, [(PLAKA_C.x - 0.045, PLAKA_C.y - 0.032, PLAKA_C.z - 0.05), (-0.17 + 0.0, -0.045, PLAKA_C.z - 0.05), (0.03, -0.045, 0.06)][0:1] + [(0.03, -0.04, PLAKA_C.z - 0.05)])
    cikis("musluk_sicak", 0.09, TURUNCU_BORU, [(PLAKA_C.x - 0.045, PLAKA_C.y + 0.032, PLAKA_C.z + 0.05), (0.09, 0.03, PLAKA_C.z + 0.05)])
    # petek hatti -> plakali esanjor sicak tarafi
    boru("petek_plaka", dirsekli([(-0.17, 0.06, 0.30), (-0.17, 0.03, 0.30), (PLAKA_C.x - 0.045, 0.03, PLAKA_C.z + 0.05)], 0.02), 0.0075, KIRMIZI_BORU)
    return obs

def duvar():
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, DUVAR_Y, 0.2), rotation=(math.pi / 2, 0, 0))
    w = bpy.context.object; w.scale = (4, 3, 1); w.name = "duvar"
    m = bpy.data.materials.new("siva"); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (0.62, 0.58, 0.52, 1); b.inputs["Roughness"].default_value = 0.85
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 180
    bm_ = nt.nodes.new("ShaderNodeBump"); bm_.inputs["Strength"].default_value = 0.08
    nt.links.new(nz.outputs["Fac"], bm_.inputs["Height"]); nt.links.new(bm_.outputs["Normal"], b.inputs["Normal"])
    w.data.materials.append(m)
    # alt kisimda seramik fayans (mutfak)
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, DUVAR_Y - 0.001, -0.55), rotation=(math.pi / 2, 0, 0))
    f = bpy.context.object; f.scale = (4, 0.9, 1)
    m2 = bpy.data.materials.new("fayans"); m2.use_nodes = True; nt = m2.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Roughness"].default_value = 0.12; b.inputs["Coat Weight"].default_value = 0.5
    br = nt.nodes.new("ShaderNodeTexBrick"); br.inputs["Scale"].default_value = 6; br.offset = 0.5
    br.inputs["Color1"].default_value = (0.05, 0.075, 0.10, 1); br.inputs["Color2"].default_value = (0.045, 0.068, 0.092, 1)
    br.inputs["Mortar"].default_value = (0.35, 0.35, 0.34, 1); br.inputs["Mortar Size"].default_value = 0.008
    nt.links.new(br.outputs["Color"], b.inputs["Base Color"]); f.data.materials.append(m2)

# ---------------- parcaciklar ----------------
PARCA = []
def parcaciklar(n=70):
    random.seed(3)
    for i in range(n):
        tur = "co2" if i % 3 == 0 else "h2o"
        r = 0.0045 if tur == "co2" else 0.0035
        bpy.ops.mesh.primitive_uv_sphere_add(radius=r, segments=16, ring_count=8)
        o = bpy.context.object; o.name = "parca_" + tur; bpy.ops.object.shade_smooth()
        o.data.materials.append(CO2 if tur == "co2" else H2O)
        PARCA.append((o, random.random(), random.uniform(0, 2 * math.pi), random.uniform(0.0, 0.09), random.uniform(0.7, 1.3)))

DAMLALAR = []
def yogusma_damlalari(n=40):
    random.seed(7)
    for i in range(n):
        r = random.uniform(0.0028, 0.0042)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=r, segments=20, ring_count=10)
        o = bpy.context.object; o.name = "damla"; bpy.ops.object.shade_smooth()
        o.data.materials.append(SU_DAMLA)
        DAMLALAR.append((o, random.random(), random.uniform(0.25, 2.9), random.uniform(0.6, 1.0), random.randint(0, 2), r))

def tek_damla():
    global DAMLA1
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.006, segments=24, ring_count=12, location=DAMLA_UC)
    DAMLA1 = bpy.context.object; DAMLA1.name = "damla_tek"; bpy.ops.object.shade_smooth(); DAMLA1.data.materials.append(SU_DAMLA)

def hareket(scene, *a):
    f = scene.frame_current; t = f / 24.0
    c = BRULOR_C
    for o, ph, ang, z0, hz in PARCA:
        u = (t * 0.45 * hz + ph) % 1.0
        rr = 0.05 + u * 0.06
        z = c.z + z0 * 0.5 + u * 0.10 + (0.25 * u * u if u > 0.6 else 0)
        a2 = ang + u * 0.6
        if u > 0.62:   # baca yonune: merkeze dogru toplanip yukari
            k = (u - 0.62) / 0.38; rr = rr * (1 - k) + 0.02 * k; z = c.z + 0.12 + k * 0.22
        o.location = (c.x + rr * math.cos(a2), c.y + rr * math.sin(a2), z)
        s = min(1.0, u * 8) * min(1.0, (1 - u) * 6); o.scale = (s, s, s)
    for o, ph, ang, hz, k, r in DAMLALAR:
        u = (t * 0.22 * hz + ph) % 1.0
        zt = YOG_Z + 0.07 * (ang + 2 * math.pi * k) / (2 * math.pi * 3.5)      # borunun o acidaki yuksekligi
        R = 0.085 - 0.002
        if u < 0.78:                      # boruya asili, buyuyor
            g = u / 0.78; s = 0.25 + 0.75 * g
            z = zt - 0.008 - r * s * (0.8 + 0.5 * g)
            o.scale = (s, s, s * (1 + 0.35 * g))
        else:                             # kopup dusuyor
            g = (u - 0.78) / 0.22; dz = 0.5 * 9.81 * (g * 0.22 / (0.22 * hz)) ** 2
            z = zt - 0.008 - r * 1.3 - dz
            sk = 1.0 if z > YOG_Z - 0.03 else 0.0
            o.scale = (sk * 0.9, sk * 0.9, sk * 1.4)
        o.location = (c.x + R * math.cos(ang), c.y + R * math.sin(ang), z)
    if "DAMLA1" in globals():
        u = (t / 1.6) % 1.0
        if u < 0.7:
            k = u / 0.7; s = 0.35 + 0.65 * k
            DAMLA1.location = (DAMLA_UC.x, DAMLA_UC.y, DAMLA_UC.z - 0.010 - 0.004 * k); DAMLA1.scale = (s, s, s * (1 + 0.4 * k))
        else:
            k = (u - 0.7) / 0.3; dz = 0.5 * 9.81 * (k * 0.48) ** 2
            DAMLA1.location = (DAMLA_UC.x, DAMLA_UC.y, DAMLA_UC.z - 0.014 - dz); DAMLA1.scale = (1, 1, 1.5)
    for i, al in enumerate(ALEVLER):
        k = 0.85 + 0.15 * math.sin(t * 23 + i * 1.7) * math.sin(t * 7.3 + i)
        al.scale = (1, 1, k)
    if KARE == "gosterge":
        top = int(os.environ.get("KZ_TOPLAM", 240))
        u = f / top
        bar = 1.5 if u < 0.35 else (1.5 - 0.9 * min(1, (u - 0.35) / 0.35))
        ibre_bar(bar)
        LCD_YAZI["55°"].hide_render = u >= 0.72; LCD_YAZI["E 10"].hide_render = u < 0.72
    if KARE == "ayar":
        top = int(os.environ.get("KZ_TOPLAM", 240)); u = min(1, max(0, (f / top - 0.15) / 0.5))
        u = u * u * (3 - 2 * u)
        deger = 80 - 25 * u
        DUGMELER[0].rotation_euler = (math.pi / 2, math.radians(-135 + 270 * (deger - 30) / 60), 0)
        LCD_YAZI["80°"].hide_render = u >= 0.5; LCD_YAZI["55°"].hide_render = u < 0.5

# ---------------- kurulum ----------------
duvar()
KASA, DUGMELER = kasa()
IC = ic_aksam()
tek_damla()
dunya("interior.exr", 0.35, 1.2)
sc.view_settings.exposure = -0.3
alan_isik((-0.9, -1.2, 1.2), (0, 0, 0.35), 160, 1.2)
alan_isik((1.0, -0.7, 0.2), (0, 0, 0.3), 50, 0.8, (1.0, 0.92, 0.85))

ICKARE = KARE in ("xray", "brulor", "yogusma", "plaka", "ici")
if ICKARE:
    for o in KAPAK: o.hide_render = True
    # ic yuzey koyu (yalitim)
    for n in ("kasa_arka", "kasa_sol", "kasa_sag", "kasa_ust", "kasa_alt"):
        bpy.data.objects[n].data.materials[0] = mat("yalitim", (0.05, 0.05, 0.055), 0.0, 0.8)
    alan_isik((0.0, -0.8, 0.45), (0, 0, 0.35), 25, 0.6)
if KARE in ("brulor", "yogusma"):
    bpy.data.objects["genlesme"].hide_render = True
    sc.world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.08
    for o in [o for o in sc.objects if o.type == "LIGHT" and o.name.startswith("Area")]: o.data.energy *= 0.25
    alan_isik((-0.25, -0.35, 0.75), (0, 0, 0.35), 8, 0.3)
if YARIM:
    kes([bpy.data.objects[n] for n in ("yogusma_tava", "yanma_tepe")])
if KARE in ("brulor", "xray", "ici"):
    parcaciklar()
if KARE in ("yogusma", "ayar", "xray", "ici"):
    yogusma_damlalari()
if KARE == "plaka":
    bpy.data.objects["kasa_sol"].hide_render = True
if KARE == "ayar":
    LCD_YAZI["55°"].hide_render = True; LCD_YAZI["80°"].hide_render = False

KAMERA = {
    "dis":      ((-0.35, -1.75, 0.25), (0.0, 0.0, 0.22), 50, 5.6),
    "xray":     ((-0.30, -1.05, 0.50), (0.0, 0.0, 0.33), 50, 5.6),
    "ici":      ((-0.30, -1.05, 0.50), (0.0, 0.0, 0.33), 50, 5.6),
    "brulor":   ((-0.07, -0.26, 0.47), (0.0, -0.01, 0.42), 50, 5.6),
    "yogusma":  ((0.02, -0.17, 0.215), (0.0, 0.06, 0.27), 50, 4.0),
    "plaka":    ((-0.40, -0.32, 0.26), (-0.11, 0.0, 0.16), 50, 5.6),
    "gosterge": ((-0.17, -0.27, 0.07), (-0.155, -D / 2 - 0.01, 0.055), 50, 2.8),
    "ayar":     ((0.0, -0.62, 0.11), (0.0, -D / 2, 0.058), 50, 4.0),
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
