"""Kozmos Lab - Termosifon: tamamen kodla (Blender/Cycles) gercekci 3D sahne.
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
sc.render.use_persistent_data = True
sc.cycles.adaptive_threshold = 0.05
sc.render.resolution_x = int(1080 * OLCEK); sc.render.resolution_y = int(1920 * OLCEK)
sc.render.image_settings.file_format = "PNG"
sc.view_settings.view_transform = "AgX"
try:
    sc.view_settings.look = "AgX - Medium High Contrast"
except Exception:
    pass


# ======================= TERMOSIFON =======================
import random
R0, H0 = 0.21, 0.80          # dis govde yaricap / yukseklik (taban z=0)
DUVAR_Y = R0 + 0.03
EMAYE = mat("emaye_beyaz", (0.88, 0.88, 0.86), 0.0, 0.25, **{"Coat Weight": 0.7, "Coat Roughness": 0.06})
KOPUK = mat("poliuretan", (0.85, 0.62, 0.18), 0.0, 0.9)
TANK = mat("tank_celik", (0.35, 0.36, 0.38), 1.0, 0.4)
EMAYE_IC = mat("ic_emaye", (0.10, 0.22, 0.42), 0.0, 0.45)
PANEL = mat("panel_gri", (0.06, 0.065, 0.07), 0.0, 0.4)
GRI = mat("gri_plastik", (0.3, 0.31, 0.32), 0.0, 0.45)
MAVI_BORU = mat("boru_mavi", (0.02, 0.16, 0.6), 0.2, 0.3, **{"Coat Weight": 0.5})
KIRMIZI_BORU = mat("boru_kirmizi", (0.6, 0.04, 0.02), 0.2, 0.3, **{"Coat Weight": 0.5})
SU_DAMLA = mat("su_damla", (1, 1, 1), 0.0, 0.02, **{"Transmission Weight": 1.0, "IOR": 1.333})
LED = mat("led", (0.2, 0, 0), 0, 0.3, **{"Emission Color": (1, 0.05, 0.02, 1), "Emission Strength": 12})
PAS = mat("pas", (0.38, 0.12, 0.03), 0.0, 0.95)
KIREC = mat("kirec", (0.86, 0.84, 0.78), 0.0, 0.95)

def magnezyum_mat():
    m = mat("magnezyum", (0.55, 0.56, 0.58), 0.6, 0.55)
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 260; nz.inputs["Detail"].default_value = 6
    bm_ = nt.nodes.new("ShaderNodeBump"); bm_.inputs["Strength"].default_value = 0.6
    nt.links.new(nz.outputs["Fac"], bm_.inputs["Height"]); nt.links.new(bm_.outputs["Normal"], b.inputs["Normal"])
    global MG_BUMP; MG_BUMP = bm_
    return m
MAGNEZYUM = magnezyum_mat()
MAGNEZYUM.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.42, 0.43, 0.45, 1)

def isi_mat():
    m = mat("rezistans", (0.3, 0.3, 0.3), 1.0, 0.35)
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Emission Color"].default_value = (1.0, 0.32, 0.04, 1); b.inputs["Emission Strength"].default_value = 0.0
    return m
REZ_MAT = isi_mat()

def su_mat():
    """Tabakalasma: altta mavi, ustte kirmizi; saydam renk suzgeci (kirilma yok)."""
    m = bpy.data.materials.new("su_katman"); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); L = nt.links.new
    out = nt.nodes.new("ShaderNodeOutputMaterial"); tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    tc = nt.nodes.new("ShaderNodeTexCoord"); sp = nt.nodes.new("ShaderNodeSeparateXYZ")
    mr = nt.nodes.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = 0.05; mr.inputs["From Max"].default_value = 0.76
    cr = nt.nodes.new("ShaderNodeValToRGB"); e = cr.color_ramp.elements
    e[0].position = 0.3; e[0].color = (0.30, 0.62, 1.0, 1); e[1].position = 0.62; e[1].color = (1.0, 0.42, 0.28, 1)
    global SU_RAMPA; SU_RAMPA = cr
    L(tc.outputs["Object"], sp.inputs[0]); L(sp.outputs["Z"], mr.inputs["Value"]); L(mr.outputs["Result"], cr.inputs["Fac"])
    L(cr.outputs["Color"], tr.inputs["Color"]); L(tr.outputs[0], out.inputs["Surface"])
    return m

def parca_mat():
    m = bpy.data.materials.new("parca"); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    oi = nt.nodes.new("ShaderNodeObjectInfo")
    nt.links.new(oi.outputs["Color"], b.inputs["Base Color"]); nt.links.new(oi.outputs["Color"], b.inputs["Emission Color"])
    b.inputs["Emission Strength"].default_value = 1.6; b.inputs["Roughness"].default_value = 0.3
    return m

def dondur(name, pts, m, adim=128, yarim=False):
    """Kapali (r,z) profilini dondurur. yarim=True: yalniz arka yari (y>=0), kesit yuzleri duz ve kapali."""
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    if pts[0] == pts[-1]: pts = pts[:-1]
    temiz = []
    for p in pts:
        if not temiz or (abs(p[0] - temiz[-1][0]) > 1e-6 or abs(p[1] - temiz[-1][1]) > 1e-6): temiz.append(p)
    vs = [bm.verts.new((max(r, 0.0), 0, z)) for r, z in temiz]
    if yarim:
        yuz = bm.faces.new(vs)
        r = bmesh.ops.spin(bm, geom=[yuz] + vs + list(yuz.edges), cent=(0, 0, 0), axis=(0, 0, 1), angle=math.pi, steps=adim // 2, use_merge=False)
    else:
        es = [bm.edges.new((vs[i], vs[(i + 1) % len(vs)])) for i in range(len(vs))]
        bmesh.ops.spin(bm, geom=vs + es, cent=(0, 0, 0), axis=(0, 0, 1), angle=2 * math.pi, steps=adim, use_merge=True)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    for f in bm.faces:
        f.smooth = abs(f.normal.y) < 0.999
    bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me); sc.collection.objects.link(ob); ob.data.materials.append(m)
    return ob

def kabuk(name, R, H, z0, t, m, kubbe=0.07, adim=128):
    """Iki ucu kubbeli icı bos silindir (kesitte katmanlar gorunur)."""
    def prof(r, h, zb, k):
        p = [(0.0, zb)]
        for i in range(1, 9):
            a = (math.pi / 2) * i / 8
            p.append((r * (1 - (1 - math.sin(a)) * 0.0) * math.sin(a) ** 0.35 if False else r * math.sin(a) ** 0.5, zb + k * (1 - math.cos(a))))
        p.append((r, zb + h - k))
        for i in range(1, 9):
            a = (math.pi / 2) * (1 - i / 8)
            p.append((r * math.sin(a) ** 0.5, zb + h - k * (1 - math.cos(a))))
        p.append((0.0, zb + h))
        return p
    dis = prof(R, H, z0, kubbe)
    ic = prof(R - t, H - 2 * t, z0 + t, kubbe - t * 0.6)[::-1]
    return dondur(name, dis + ic, m, adim, KESITLI)

def dolu(name, R, H, z0, kubbe, m, adim=96):
    p = [(0.0, z0)]
    for i in range(1, 9):
        a = (math.pi / 2) * i / 8; p.append((R * math.sin(a) ** 0.5, z0 + kubbe * (1 - math.cos(a))))
    p.append((R, z0 + H - kubbe))
    for i in range(1, 9):
        a = (math.pi / 2) * (1 - i / 8); p.append((R * math.sin(a) ** 0.5, z0 + H - kubbe * (1 - math.cos(a))))
    p.append((0.0, z0 + H))
    return dondur(name, p, m, adim, KESITLI)

def boru(name, noktalar, r, m):
    cu = bpy.data.curves.new(name, "CURVE"); cu.dimensions = "3D"
    sp = cu.splines.new("POLY"); sp.points.add(len(noktalar) - 1)
    for p, q in zip(sp.points, noktalar): p.co = (*q, 1)
    cu.bevel_depth = r; cu.bevel_resolution = 6; cu.use_fill_caps = True
    ob = bpy.data.objects.new(name, cu); sc.collection.objects.link(ob); ob.data.materials.append(m); return ob

def dirsekli(pts, yr=0.02, n=6):
    out = [Vector(pts[0])]
    for i in range(1, len(pts) - 1):
        a, b, c = Vector(pts[i - 1]), Vector(pts[i]), Vector(pts[i + 1])
        d1 = (a - b); d2 = (c - b); r1 = min(yr, d1.length / 2); r2 = min(yr, d2.length / 2)
        p1 = b + d1.normalized() * r1; p2 = b + d2.normalized() * r2
        for k in range(n + 1):
            t = k / n; out.append((1 - t) ** 2 * p1 + 2 * (1 - t) * t * b + t ** 2 * p2)
    out.append(Vector(pts[-1])); return [tuple(v) for v in out]

KESITLI = KARE in ("kesit", "akis", "omur", "kirec")
TANK_R, TANK_H, TANK_Z = R0 - 0.035, H0 - 0.07, 0.035

def govde():
    obs = []
    obs.append(kabuk("dis_govde", R0, H0, 0.0, 0.004, EMAYE, 0.08))
    if KESITLI:
        obs.append(kabuk("kopuk", R0 - 0.004, H0 - 0.008, 0.004, 0.027, KOPUK, 0.076))
        obs.append(kabuk("tank", TANK_R, TANK_H, TANK_Z, 0.004, TANK, 0.05))
        obs.append(kabuk("ic_emaye", TANK_R - 0.004, TANK_H - 0.008, TANK_Z + 0.004, 0.0015, EMAYE_IC, 0.047))
    # kontrol kapagi (alt, on) + termostat dugmesi + lamba
    kp = dolu("kontrol_kapak", 0.075, 0.05, -0.03, 0.02, PANEL); kp.location = (0, -0.06, 0)
    dg = silindir("termostat_dugme", 0.024, 0.022, (0, -0.06 - 0.075, -0.004), GRI, kose=48, pah=0.003); dg.rotation_euler = (math.pi / 2, 0, 0)
    kutu("dugme_cizgi", (0.003, 0.003, 0.016), (0, -0.06 - 0.087, 0.004), mat("yazi_beyaz", (0.9, 0.9, 0.9), 0, 0.5), pah=0.0008)
    lm = silindir("lamba", 0.006, 0.01, (0.045, -0.06 - 0.06, -0.004), LED, kose=24); lm.rotation_euler = (math.pi / 2, 0, 0)
    return obs

VENTIL_C = Vector((-0.08, -0.02, -0.17))
def tesisat():
    # soguk giris (mavi) + emniyet ventili, sicak cikis (kirmizi)
    boru("soguk_dis", [(-0.08, -0.02, 0.02), (-0.08, -0.02, -0.70)], 0.011, MAVI_BORU)
    boru("sicak_dis", [(0.08, -0.02, 0.02), (0.08, -0.02, -0.70)], 0.011, KIRMIZI_BORU)
    c = VENTIL_C
    kutu("ventil_govde", (0.045, 0.04, 0.06), c, PIRINC, pah=0.006)
    silindir("ventil_cikis", 0.007, 0.035, (c.x - 0.03, c.y - 0.012, c.z - 0.012), PIRINC).rotation_euler = (0, math.pi / 2.6, 0)
    kol = kutu("ventil_kol", (0.008, 0.05, 0.006), (c.x + 0.005, c.y - 0.04, c.z + 0.026), mat("kol_siyah", (0.02, 0.02, 0.02), 0, 0.4), pah=0.002)
    silindir("ventil_kapak", 0.016, 0.012, (c.x, c.y, c.z + 0.035), mat("kol_kirmizi", (0.55, 0.03, 0.02), 0, 0.4), kose=32, pah=0.002)
    global DAMLA_UC
    DAMLA_UC = Vector((c.x - 0.045, c.y - 0.012, c.z - 0.026))
    # elektrik kablosu
    boru("kablo", dirsekli([(0.04, -0.02, -0.03), (0.04, -0.02, -0.10), (0.18, 0.05, -0.22), (0.18, DUVAR_Y, -0.5)], 0.05), 0.0045, mat("kablo", (0.85, 0.85, 0.85), 0, 0.5))

ANOT = REZ = KIREC_OB = None
def ic_aksam():
    global ANOT, REZ, KIREC_OB, ANOT_CEKIRDEK
    yb = 0.02     # parcalar kesit duzleminin arkasinda kalsin
    dondur("flans", [(0, 0), (0.07, 0), (0.07, 0.012), (0, 0.012)], CELIK, 64, KESITLI).location = (0, 0, TANK_Z + 0.002)
    # rezistans: U boru
    u = []
    for i in range(25):
        a = math.pi * i / 24; u.append((0.03 * math.cos(a) + 0.02, yb + 0.03 * math.sin(a) * 0.3, 0.30 + 0.03 * math.sin(a)))
    pts = [(0.05, yb, TANK_Z + 0.01)] + u[:: -1][::-1] + [(-0.01, yb, TANK_Z + 0.01)]
    pts = [(0.05, yb, TANK_Z + 0.01)] + [(0.05, yb, 0.30)] + [(0.02 + 0.03 * math.cos(math.pi * i / 12), yb, 0.30 + 0.03 * math.sin(math.pi * i / 12)) for i in range(13)] + [(-0.01, yb, 0.30), (-0.01, yb, TANK_Z + 0.01)]
    REZ = boru("rezistans", pts, 0.0065, REZ_MAT)
    KIREC_OB = boru("kirec", [(0.05, yb, TANK_Z + 0.03)] + pts[1:-1] + [(-0.01, yb, TANK_Z + 0.03)], 0.0068, KIREC)
    KIREC_OB.hide_render = KARE != "kirec"
    # termostat kilifi
    silindir("termostat_kilif", 0.005, 0.22, (0.03, yb + 0.035, TANK_Z + 0.12), CELIK, kose=24)
    # magnezyum anot (cekirdek celik tel + magnezyum)
    ANOT_CEKIRDEK = silindir("anot_cekirdek", 0.0018, 0.50, (-0.045, yb, TANK_Z + 0.26), CELIK, kose=16)
    ANOT = silindir("anot", 0.011, 0.50, (-0.045, yb, TANK_Z + 0.26), MAGNEZYUM, kose=40, pah=0.004)
    # ic borular: soguk dalma borusu (dibe), sicak cikis borusu (tepeye)
    boru("dalma_borusu", [(-0.08, yb + 0.03, TANK_Z), (-0.08, yb + 0.03, 0.10), (-0.10, yb + 0.03, 0.10)], 0.007, mat("pex_mavi", (0.15, 0.35, 0.8), 0, 0.3))
    boru("sicak_ic", [(0.08, yb + 0.05, TANK_Z), (0.08, yb + 0.05, TANK_Z + TANK_H - 0.05)], 0.007, CELIK)
    if KESITLI:
        su = dolu("su", TANK_R - 0.008, TANK_H - 0.016, TANK_Z + 0.008, 0.044, su_mat())
        return [su]
    return []

def duvar():
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, DUVAR_Y, 0.2), rotation=(math.pi / 2, 0, 0))
    w = bpy.context.object; w.scale = (4, 3, 1); w.name = "duvar"
    m = bpy.data.materials.new("fayans"); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Roughness"].default_value = 0.1; b.inputs["Coat Weight"].default_value = 0.6
    br = nt.nodes.new("ShaderNodeTexBrick"); br.inputs["Scale"].default_value = 9; br.offset = 0.5
    br.inputs["Color1"].default_value = (0.035, 0.06, 0.09, 1); br.inputs["Color2"].default_value = (0.03, 0.052, 0.08, 1)
    br.inputs["Mortar"].default_value = (0.25, 0.26, 0.26, 1); br.inputs["Mortar Size"].default_value = 0.01
    br.inputs["Row Height"].default_value = 0.25; br.inputs["Brick Width"].default_value = 0.5
    nt.links.new(br.outputs["Color"], b.inputs["Base Color"]); w.data.materials.append(m)
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, -0.62)); f = bpy.context.object; f.scale = (4, 4, 1)
    f.data.materials.append(mat("zemin", (0.25, 0.24, 0.23), 0, 0.3))

# ---------------- cidar makro (kaplama, catlak, pas, anot) ----------------
def cidar():
    global PAS_OB, ANOT, CIDAR_ISIK, CIDAR_PARCA
    kutu("celik_levha", (0.30, 0.10, 0.03), (0, 0, -0.015), TANK, pah=0.001)
    kutu("emaye_sol", (0.1485, 0.10, 0.006), (-0.07575, 0, 0.003), mat("emaye_cam", (0.04, 0.12, 0.35), 0, 0.08, **{"Coat Weight": 1.0, "Coat Roughness": 0.02}), pah=0.0008)
    kutu("emaye_sag", (0.1485, 0.10, 0.006), (0.07575, 0, 0.003), bpy.data.materials["emaye_cam"], pah=0.0008)
    PAS_OB = kutu("pas", (0.008, 0.07, 0.006), (0, 0, 0.002), PAS, pah=0.002)
    sp = bpy.data.materials["pas"].node_tree.nodes["Principled BSDF"]
    nz = PAS.node_tree.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 400
    bm_ = PAS.node_tree.nodes.new("ShaderNodeBump"); bm_.inputs["Strength"].default_value = 1
    PAS.node_tree.links.new(nz.outputs["Fac"], bm_.inputs["Height"]); PAS.node_tree.links.new(bm_.outputs["Normal"], sp.inputs["Normal"])
    ANOT = silindir("anot", 0.011, 0.30, (0.07, 0.03, 0.05), MAGNEZYUM, kose=48, pah=0.003); ANOT.rotation_euler = (math.pi / 2, 0, 0)
    silindir("anot_cekirdek", 0.0018, 0.31, (0.07, 0.03, 0.05), CELIK, kose=16).rotation_euler = (math.pi / 2, 0, 0)
    pm = parca_mat(); CIDAR_PARCA = []
    random.seed(5)
    for i in range(36):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.002, segments=12, ring_count=6); o = bpy.context.object
        o.data.materials.append(pm); o.color = (0.2, 0.6, 1.0, 1); bpy.ops.object.shade_smooth(); o.scale = (1.5, 1.5, 1.5)
        CIDAR_PARCA.append((o, random.random(), random.uniform(-0.03, 0.03)))
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0.06, 0.06), rotation=(math.pi / 2, 0, 0)); f = bpy.context.object; f.scale = (1, 0.5, 1)
    f.data.materials.append(mat("arka_koyu", (0.02, 0.03, 0.05), 0, 0.6))

# ---------------- parcaciklar (akis) ----------------
PARCA = []
def parcaciklar(n=70):
    pm = parca_mat(); random.seed(3)
    for i in range(n):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.0055, segments=16, ring_count=8); o = bpy.context.object
        bpy.ops.object.shade_smooth(); o.data.materials.append(pm)
        PARCA.append((o, random.random(), random.uniform(-1, 1), random.uniform(0.8, 1.2)))

def renk(u):
    a, b = Vector((0.05, 0.35, 1.0)), Vector((1.0, 0.22, 0.03)); k = max(0.0, min(1.0, (u - 0.25) / 0.35))
    v = a.lerp(b, k); return (v.x, v.y, v.z, 1)

def tek_damla():
    global DAMLA1
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.0055, segments=24, ring_count=12, location=DAMLA_UC)
    DAMLA1 = bpy.context.object; DAMLA1.name = "damla_tek"; bpy.ops.object.shade_smooth(); DAMLA1.data.materials.append(SU_DAMLA)

def hareket(scene, *a):
    f = scene.frame_current; t = f / 24.0
    top = int(os.environ.get("KZ_TOPLAM", 240)); U = min(1.0, f / top)
    yb = 0.02
    for o, ph, s, hz in PARCA:
        u = (t * 0.11 * hz + ph) % 1.0
        if u < 0.25:      # dalma borusundan cikip tabanda rezistansa dogru
            k = u / 0.25; x = -0.10 + 0.13 * k + 0.02 * s; z = 0.07 + 0.02 * s * 0.5; y = -0.04 + 0.05 * s
        elif u < 0.85:    # isinip yukselir
            k = (u - 0.25) / 0.6; x = 0.03 + 0.05 * s * k + 0.012 * math.sin(t * 3 + ph * 9); z = 0.10 + k * 0.60; y = -0.04 + 0.05 * s
        else:             # tepede sicak cikis borusuna
            k = (u - 0.85) / 0.15; x = 0.03 + 0.05 * s + (0.08 - 0.03 - 0.05 * s) * k; z = 0.70 + 0.02 * k; y = 0
        o.location = (x, 0.012 + 0.03 * (s + 1) / 2, z); o.color = renk(u)
        sz = min(1.0, u * 12) * min(1.0, (1 - u) * 10); o.scale = (sz, sz, sz)
    if KARE == "akis":
        REZ_MAT.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 3.0 + 0.6 * math.sin(t * 5)
    if KARE == "omur":     # anot yillar icinde incelir
        k = max(0.0, min(1.0, (U - 0.12) / 0.75)); k = k * k * (3 - 2 * k)
        s = 1.0 - 0.80 * k
        ANOT.scale = (s, s, 1.0 - 0.25 * k); ANOT.location.z = TANK_Z + 0.26 - 0.06 * k
        MG_BUMP.inputs["Strength"].default_value = 0.6 + 1.4 * k
    if KARE == "kirec":
        k = max(0.0, min(1.0, (U - 0.1) / 0.7)); k = k * k * (3 - 2 * k)
        KIREC_OB.data.bevel_depth = 0.0067 + 0.006 * k
        REZ_MAT.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 2.5 + 3.5 * k
    if KARE == "cidar":
        # once pas baslar (0-0.35), sonra akim anoda yonelir, pas geri cekilir, anot asinir
        pk = min(1.0, U / 0.3) if U < 0.45 else max(0.0, 1.0 - (U - 0.45) / 0.3)
        PAS_OB.scale = (0.3 + 0.9 * pk, 0.2 + 0.8 * pk, 0.2 + 1.2 * pk)
        akim = max(0.0, min(1.0, (U - 0.38) / 0.1))
        for o, ph, dy in CIDAR_PARCA:
            u = (t * 0.6 + ph) % 1.0
            x = 0.0 + 0.07 * u; z = 0.004 + 0.06 * math.sin(math.pi * u) * 0.55 + 0.03 * u; o.location = (x - 0.0, dy, z)
            sz = akim * min(1.0, u * 8) * min(1.0, (1 - u) * 8); o.scale = (sz, sz, sz)
        ka = max(0.0, (U - 0.45) / 0.55); s = 1.0 - 0.35 * ka
        ANOT.scale = (s, s, 1.0); MG_BUMP.inputs["Strength"].default_value = 0.6 + 1.2 * ka
    if "DAMLA1" in globals():
        u = (t / 1.7) % 1.0
        if u < 0.7:
            k = u / 0.7; s = 0.35 + 0.65 * k
            DAMLA1.location = (DAMLA_UC.x, DAMLA_UC.y, DAMLA_UC.z - 0.004 * k); DAMLA1.scale = (s, s, s * (1 + 0.4 * k))
        else:
            k = (u - 0.7) / 0.3; dz = 0.5 * 9.81 * (k * 0.5) ** 2
            DAMLA1.location = (DAMLA_UC.x, DAMLA_UC.y, DAMLA_UC.z - 0.006 - dz); DAMLA1.scale = (1, 1, 1.5)

# ---------------- kurulum ----------------
if KARE == "cidar":
    cidar()
    dunya("studio.exr", 0.25, 0.4)
    alan_isik((-0.15, -0.25, 0.30), (0, 0, 0), 5, 0.25)
    alan_isik((0.25, -0.05, 0.12), (0.05, 0, 0.02), 2, 0.15, (0.7, 0.85, 1.0))
    sc.world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.08
    sc.view_settings.exposure = -0.4
    pb = PAS.node_tree.nodes["Principled BSDF"]; pb.inputs["Base Color"].default_value = (0.55, 0.16, 0.02, 1)
    pb.inputs["Emission Color"].default_value = (1.0, 0.3, 0.02, 1); pb.inputs["Emission Strength"].default_value = 0.6
else:
    duvar()
    KASA = govde()
    tesisat()
    IC = ic_aksam()
    dunya("interior.exr", 0.35, 1.2)
    sc.view_settings.exposure = -0.75
    alan_isik((-0.9, -1.3, 1.1), (0, 0, 0.35), 95, 1.2)
    alan_isik((1.0, -0.8, 0.2), (0, 0, 0.3), 55, 0.8, (1.0, 0.93, 0.86))
    if KESITLI:
        alan_isik((0.0, -0.9, 0.40), (0, 0, 0.35), 35, 0.6)
        bpy.ops.object.light_add(type="POINT", location=(0.0, 0.0, 0.40)); l = bpy.context.object; l.data.energy = 1.2; l.data.shadow_soft_size = 0.1
    if KARE == "akis":
        parcaciklar()
    if KARE == "kesit":
        REZ_MAT.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 1.5
        mb = MAGNEZYUM.node_tree.nodes["Principled BSDF"]; mb.inputs["Emission Color"].default_value = (0.7, 0.85, 1.0, 1); mb.inputs["Emission Strength"].default_value = 0.25
    if KARE in ("omur", "kirec"):
        SU_RAMPA.color_ramp.elements[0].color = (0.62, 0.80, 1.0, 1); SU_RAMPA.color_ramp.elements[1].color = (1.0, 0.75, 0.66, 1)
    if KARE == "ventil":
        tek_damla()

KAMERA = {
    "dis":    ((-0.55, -2.1, 0.30), (0.0, 0.0, 0.25), 50, 5.6),
    "kesit":  ((-0.35, -1.65, 0.45), (0.0, 0.0, 0.38), 50, 5.6),
    "akis":   ((-0.10, -1.25, 0.40), (0.0, 0.0, 0.38), 50, 5.6),
    "omur":   ((-0.05, -0.62, 0.34), (-0.045, 0.02, 0.31), 50, 4.0),
    "kirec":  ((0.10, -0.24, 0.33), (0.02, 0.02, 0.26), 50, 4.0),
    "ventil": ((-0.20, -0.32, -0.12), (-0.08, -0.02, -0.18), 50, 4.0),
    "cidar":  ((-0.03, -0.27, 0.10), (0.035, 0.0, 0.02), 50, 5.6),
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
