"""Kozmos Lab - V8 motor: tamamen kodla (Blender/Cycles) gercekci 3D sahne.
Kullanim: python3 sahne.py <kare: dis|silindir|krank|sira|egzoz|butun> <cikti.png> [olcek=1.0] [ornek=128]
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



def ease(x): x = min(max(x, 0.0), 1.0); return 0.5 - 0.5*math.cos(math.pi*x)
def tel(name, P, kal, m, z=0.0, ana=None, konum=(0, 0, 0)):
    c = bpy.data.curves.new(name, "CURVE"); c.dimensions = "3D"; c.bevel_depth = kal; c.bevel_resolution = 3
    s = c.splines.new("POLY"); s.points.add(len(P)-1)
    for i, p in enumerate(P): s.points[i].co = (p[0], p[1], p[2] if len(p) > 2 else z, 1)
    o = bpy.data.objects.new(name, c); sc.collection.objects.link(o); o.data.materials.append(m); o.location = konum
    if ana: o.parent = ana
    return o
def nokta(P, u):
    """kapalı olmayan yol üzerinde u∈[0,1) konumu"""
    L = [0.0]
    for a, b in zip(P, P[1:]): L.append(L[-1] + math.dist(a, b))
    d = (u % 1.0)*L[-1]
    import bisect
    i = min(len(P)-2, max(0, bisect.bisect_right(L, d)-1)); k = (d-L[i])/max(1e-9, L[i+1]-L[i])
    return (P[i][0]+(P[i+1][0]-P[i][0])*k, P[i][1]+(P[i+1][1]-P[i][1])*k)
def kure(name, r, konum, m, seg=16):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=konum, segments=seg, ring_count=seg//2)
    o = bpy.context.object; o.name = name; bpy.ops.object.shade_smooth(); o.data.materials.append(m); return o
def isikli(name, renk, guc): return mat(name, renk, 0.0, 0.35, **{"Emission Color": (*renk, 1), "Emission Strength": guc})
def guc(m, g): m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = g

KOYU = KARE in ("krank", "sira", "egzoz", "butun")
ZEMIN = mat("studyo", (0.045, 0.06, 0.09) if KOYU else (0.86, 0.88, 0.91), 0.0, 0.6, **{"Emission Color": (0.05, 0.075, 0.13, 1) if KOYU else (0.80, 0.84, 0.90, 1), "Emission Strength": 0.22 if KOYU else 0.42})
def fon():
    """stüdyo fonu: zemin + yumuşak kıvrımla yükselen arka duvar"""
    P = [(-30.0, 0.0), (6.0, 0.0)] + [(6.0+34*math.sin(a), 34-34*math.cos(a)) for a in [math.pi/2*i/24 for i in range(1, 25)]] + [(40.0, 60.0)]
    me = bpy.data.meshes.new("fon"); V = []; F = []
    for y, z in P: V += [(-40, y, z), (40, y, z)]
    for i in range(len(P)-1): F.append((2*i, 2*i+1, 2*i+3, 2*i+2))
    me.from_pydata(V, [], F); me.update()
    for f in me.polygons: f.use_smooth = True
    o = bpy.data.objects.new("fon", me); sc.collection.objects.link(o); o.data.materials.append(ZEMIN)
fon()

# ======================= V8 MOTOR =======================
# Eksen: krank Y boyunca, silindir sıraları dikeyden ±45°. Çapraz (cross-plane) krank; ateşleme L-R-L-L-R-L-R-R.
ALU = mat("aluminyum", (0.62, 0.64, 0.67), 0.9, 0.38)
DOKUM = mat("dokum", (0.30, 0.32, 0.35), 0.75, 0.5)
KRANK = mat("krank_celik", (0.55, 0.57, 0.60), 1.0, 0.22)
PISTON = mat("piston", (0.80, 0.81, 0.83), 1.0, 0.25)
SEGMAN = mat("segman", (0.08, 0.08, 0.09), 0.8, 0.35)
KAPAK = mat("kapak", (0.55, 0.012, 0.015), 0.2, 0.3, **{"Coat Weight": 0.7})
KABLO = mat("kablo", (0.9, 0.22, 0.02), 0.0, 0.4)
KAYIS = mat("kayis", (0.015, 0.015, 0.017), 0.0, 0.6)
SERAMIK = mat("seramik", (0.93, 0.92, 0.88), 0.0, 0.25)
GOMLEK = mat("gomlek", (0.70, 0.80, 0.90), 0.1, 0.08, **{"Alpha": 0.16})
KABUK = mat("kabuk", (0.50, 0.68, 0.88), 0.1, 0.12, **{"Alpha": 0.13})
BORU = mat("boru", (0.80, 0.82, 0.86), 0.3, 0.12, **{"Alpha": 0.15})
BORU_K = mat("boru_kati", (0.62, 0.50, 0.38), 1.0, 0.25)
R_KR, L_BI, R_SI, ARA, ZK = 0.42, 1.35, 0.46, 1.2, 1.55     # krank yarıçapı, biyel, silindir, aralık, krank yüksekliği
GUV = 2.20                                                    # blok üst yüzü (krank merkezinden)
FAZ = [0, 90, 270, 180]
# krank açısı (0..720) -> (sıra, silindir): her 90 derecede bir ateşleme
ATES = [("L", 2), ("R", 2), ("L", 1), ("L", 0), ("R", 0), ("L", 3), ("R", 3), ("R", 1)]
ATES_ACI = {c: 45+90*i for i, c in enumerate(ATES)}
def piston_s(th, faz, beta):
    a = math.radians(th+faz-beta); return R_KR*math.cos(a)+math.sqrt(L_BI**2-(R_KR*math.sin(a))**2)
def bos(konum=(0, 0, 0), rot=(0, 0, 0), ana=None):
    o = bpy.data.objects.new("bos", None); sc.collection.objects.link(o); o.location = konum; o.rotation_euler = rot; o.parent = ana; return o
def cokgen(name, P, y0, y1, m, pah=0.0):
    """xz düzleminde çokgen, Y boyunca uzatılmış"""
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    f = bm.faces.new([bm.verts.new((x, y0, z)) for x, z in P]); e = bmesh.ops.extrude_face_region(bm, geom=[f])
    bmesh.ops.translate(bm, vec=(0, y1-y0, 0), verts=[v for v in e["geom"] if isinstance(v, bmesh.types.BMVert)])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); o.data.materials.append(m)
    if pah:
        b = o.modifiers.new("pah", "BEVEL"); b.width = pah; b.segments = 3; b.limit_method = "ANGLE"
    return o
def yatay(name, r, y0, y1, m, x=0.0, z=0.0, ana=None, pah=0.0, kose=64):
    o = silindir(name, r, y1-y0, (x, (y0+y1)/2, z), m, kose, pah); o.rotation_euler = (math.pi/2, 0, 0); o.parent = ana; return o
def piston_yap(ana, yarim=False):
    ad = f"piston{len(bpy.data.objects)}"
    if yarim: YARIM.add(ad)
    r = R_SI-0.012
    p = tor(ad, [(0.0, 0.33), (r-0.02, 0.33), (r, 0.31), (r, 0.265), (r-0.03, 0.265), (r-0.03, 0.235), (r, 0.235), (r, 0.195), (r-0.03, 0.195), (r-0.03, 0.165), (r, 0.165), (r, 0.125), (r-0.03, 0.125), (r-0.03, 0.095), (r, 0.095), (r-0.005, -0.27), (r-0.07, -0.27), (r-0.07, 0.02), (0.0, 0.05)], PISTON, 72); p.parent = ana
    for z0 in (0.25, 0.18, 0.11):
        ad2 = ad+f"s{z0}"
        if yarim: YARIM.add(ad2)
        s = tor(ad2, [(r-0.028, z0-0.012), (r+0.006, z0-0.012), (r+0.006, z0+0.012), (r-0.028, z0+0.012), (r-0.028, z0-0.012)], SEGMAN, 72); s.parent = p
    yatay("pim", 0.085, 0.0 if yarim else -0.34, 0.34, CELIK_PARLAK, ana=p, kose=32)
    return p
def biyel_yap(y=0.0):
    k = bos((0, y, 0))
    def halka(rd, ri, t, z):
        n = 40; me = bpy.data.meshes.new("hal"); bm = bmesh.new(); V = []
        for i in range(n):
            a = 2*math.pi*i/n; V.append([bm.verts.new((q*math.cos(a), yy, z+q*math.sin(a))) for q, yy in ((ri, -t), (rd, -t), (rd, t), (ri, t))])
        for i in range(n):
            for j in range(4): bm.faces.new((V[i][j], V[i][(j+1) % 4], V[(i+1) % n][(j+1) % 4], V[(i+1) % n][j]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
        o = bpy.data.objects.new("hal", me); sc.collection.objects.link(o); o.data.materials.append(KRANK); o.parent = k
        for f in me.polygons: f.use_smooth = True
        yumusat(o)
    halka(0.27, 0.165, 0.10, 0.0); halka(0.145, 0.08, 0.10, L_BI)
    g = cokgen("biyel", [(-0.125, 0.22), (0.125, 0.22), (0.075, L_BI-0.11), (-0.075, L_BI-0.11)], -0.035, 0.035, KRANK); g.parent = k
    for sg in (-1, 1):
        q = cokgen("biyel_k", [(sg*0.125, 0.20), (sg*0.090, 0.20), (sg*0.050, L_BI-0.10), (sg*0.078, L_BI-0.10)], -0.075, 0.075, KRANK, 0.008); q.parent = k
        c = silindir("civ", 0.035, 0.30, (sg*0.235, 0, -0.02), CELIK_PARLAK, 6); c.parent = k
    return k
def krank_yap(fazlar, ys, uc=0.55):
    k = bos((0, 0, ZK)); y0, y1 = ys[0]-ARA/2, ys[-1]+ARA/2
    def web(yb, faz):
        P = [(0.24*math.sin(a), R_KR+0.24*math.cos(a)) for a in [math.radians(-80+160*i/14) for i in range(15)]]
        P += [(0.56*math.cos(a), -0.56*math.sin(a)*1.0) for a in [math.radians(12+156*i/20) for i in range(21)]]
        w = cokgen("web", P, yb-0.055, yb+0.055, KRANK, 0.015); w.parent = k; w.rotation_euler = (0, math.radians(faz), 0)
    for f, y in zip(fazlar, ys):
        a = math.radians(f); web(y-0.31, f); web(y+0.31, f)
        yatay("kol", 0.16, y-0.30, y+0.30, CELIK_PARLAK, R_KR*math.sin(a), R_KR*math.cos(a), k)
    sinir = [y0-uc]+[y+s for y in ys for s in (-0.31, 0.31)]+[y1+0.25]
    for i in range(0, len(sinir), 2): yatay("muylu", 0.19, sinir[i], sinir[i+1], CELIK_PARLAK, ana=k)
    return k
YS = [(i-1.5)*ARA for i in range(4)]
class Motor:
    """dört dirsekli krank + sekiz piston; ac(th) hepsini krank açısına kurar"""
    def __init__(s, gomlek=True, alev=True):
        s.k = krank_yap(FAZ, YS); s.c = {}
        for b, beta in (("L", -45), ("R", 45)):
            for i, y in enumerate(YS):
                yy = y+(-0.13 if b == "L" else 0.13)
                g = bos((0, yy, ZK), (0, math.radians(beta), 0)); p = piston_yap(g); r = biyel_yap(yy)
                if gomlek:
                    o = tor(f"gom{b}{i}", [(R_SI, 0.92), (R_SI+0.045, 0.92), (R_SI+0.045, GUV), (R_SI, GUV), (R_SI, 0.92)], GOMLEK, 64); o.parent = g
                a = None
                if alev:
                    m = isikli(f"alev{b}{i}", (1.0, 0.27, 0.02), 0.0); a = silindir("al", R_SI-0.02, 1.0, (0, 0, 0), m, 40); a.parent = g
                s.c[(b, i)] = (beta, FAZ[i], yy, p, r, a)
    def ac(s, th):
        s.k.rotation_euler = (0, math.radians(th), 0)
        for key, (beta, faz, yy, p, r, a) in s.c.items():
            u = piston_s(th, faz, beta); p.location = (0, 0, u)
            A = math.radians(th+faz); kx, kz = R_KR*math.sin(A), R_KR*math.cos(A); B = math.radians(beta)
            r.location = (kx, yy, ZK+kz); r.rotation_euler = (0, math.atan2(u*math.sin(B)-kx, u*math.cos(B)-kz), 0)
            if a:
                q = (th-ATES_ACI[key]) % 720; g = math.exp(-q/45.0) if q < 180 else 0.0
                if q > 712: g = (q-712)/8
                ta = u+0.34; h = max(0.02, GUV-ta); a.location = (0, 0, ta+h/2); a.scale = (1, 1, h) if g > 0.02 else (0.001,)*3
                guc(a.data.materials[0], 3.6*g)
def kabuk(m, kapak=KAPAK, kati=True):
    """V blok + kapaklar + emme manifoldu"""
    y0, y1 = YS[0]-0.72, YS[-1]+0.72; c = math.sqrt(0.5)
    def nk(s, t, sg): return (sg*(s*c+t*c), ZK+s*c-t*c)      # s: silindir ekseni, t: dışa
    sag = [nk(0.70, 0.62, 1), nk(GUV, 0.60, 1), nk(GUV, -0.60, 1), (0.0, ZK+1.25)]
    P = [(-0.62, ZK-0.35), (0.62, ZK-0.35)]+sag+[(-x, z) for x, z in reversed(sag[:3])]
    L = [cokgen("blok", P, y0, y1, m, 0.04 if kati else 0)]
    for sg in (-1, 1):
        L.append(cokgen("kafa", [nk(GUV+0.02, 0.58, sg), nk(GUV+0.50, 0.52, sg), nk(GUV+0.50, -0.50, sg), nk(GUV+0.02, -0.58, sg)], y0+0.03, y1-0.03, ALU if kati else m, 0.03 if kati else 0))
        L.append(cokgen("ust", [nk(GUV+0.52, 0.46, sg), nk(GUV+0.80, 0.34, sg), nk(GUV+0.80, -0.32, sg), nk(GUV+0.52, -0.44, sg)], y0+0.08, y1-0.08, kapak, 0.07 if kati else 0))
        if kati:
            for i in range(5): L.append(cokgen("yiv", [nk(GUV+0.80, 0.24-0.12*i+0.02, sg), nk(GUV+0.83, 0.24-0.12*i+0.02, sg), nk(GUV+0.83, 0.24-0.12*i-0.02, sg), nk(GUV+0.80, 0.24-0.12*i-0.02, sg)], y0+0.35, y1-0.35, ALU, 0.006))
    L.append(cokgen("karter", [(-0.60, ZK-0.37), (0.60, ZK-0.37), (0.44, ZK-1.05), (-0.44, ZK-1.05)], y0+0.05, y1-0.05, DOKUM if kati else m, 0.06 if kati else 0))
    return L
def emme():
    kutu("plenum", (0.78, 4.25, 0.42), (0, 0, ZK+2.42), ALU, pah=0.10); silindir("gaz_kel", 0.30, 0.30, (0, -0.2, ZK+2.75), DOKUM, 48, 0.03); silindir("filtre", 0.72, 0.26, (0, -0.2, ZK+3.0), mat("filtre", (0.02, 0.02, 0.022), 0.0, 0.5), 64, 0.05); silindir("filtre_k", 0.66, 0.05, (0, -0.2, ZK+3.15), CELIK_PARLAK, 64, 0.02); silindir("kelebek_s", 0.05, 0.10, (0, -0.2, ZK+3.2), DOKUM, 6)
    for sg in (-1, 1):
        for y in YS:
            tel("kanal", [(sg*0.25, y, ZK+2.42), (sg*0.55, y, ZK+2.40), (sg*0.80, y, ZK+2.25), (sg*0.98, y, ZK+2.02)], 0.13, ALU)
            tel("buji_k", yumusak([(sg*0.30, y*0.5+1.0, ZK+2.62), (sg*0.9, y*0.8+0.3, ZK+2.80), (sg*1.6, y+0.1, ZK+2.72), (sg*2.12, y, ZK+2.35), (sg*2.26, y, ZK+2.02)]), 0.028, KABLO)
def kasnaklar():
    k = []; yk = YS[0]-1.05
    def kas(x, z, r, oran):
        o = bos((x, yk, z)); yatay("kas", r, -0.10, 0.10, DOKUM, ana=o, pah=0.02); yatay("kas2", r*0.80, -0.125, -0.09, ALU, ana=o, pah=0.01); yatay("gob", r*0.28, -0.2, 0.1, CELIK_PARLAK, ana=o, pah=0.01)
        for j in range(5):
            a = 2*math.pi*j/5; yatay("del", r*0.15, -0.135, -0.10, LASTIK, r*0.54*math.cos(a), r*0.54*math.sin(a), o, kose=24)
        k.append((o, oran)); return (x, z, r)
    C = [kas(0, ZK, 0.50, 1.0), kas(-0.82, ZK+1.55, 0.30, 1.67), kas(0.82, ZK+1.55, 0.30, 1.67)]
    # kayış: üç dairenin dış teğeti (saat yönü tersine dış sınır)
    Q = []
    for i in range(0, 361, 3):
        a = math.radians(i); d = (math.cos(a), math.sin(a)); x, z, r = max(C, key=lambda c: c[0]*d[0]+c[1]*d[1]+c[2]); q = (x+(r+0.02)*d[0], yk, z+(r+0.02)*d[1]); Q.append(q)
    me = bpy.data.meshes.new("kayis"); n = len(Q); V = [(x, y+s*0.085, z) for x, y, z in Q for s in (-1, 1)]
    me.from_pydata(V, [], [(2*i, 2*i+1, 2*((i+1) % n)+1, 2*((i+1) % n)) for i in range(n)]); o = bpy.data.objects.new("kayis", me); sc.collection.objects.link(o); o.data.materials.append(KAYIS)
    sd = o.modifiers.new("k", "SOLIDIFY"); sd.thickness = 0.04
    return k
def egzoz(m, uzun=True):
    """yol[(sıra,i)] = gaz lekesinin izlediği noktalar"""
    yol = {}
    for b, sg in (("L", -1), ("R", 1)):
        for i, y in enumerate(YS):
            if not uzun: y = -y
            P = [(sg*2.02, y, ZK+1.32), (sg*2.35, y, ZK+1.15), (sg*2.50, y-0.15, ZK+0.70), (sg*2.50, y-0.45, ZK+0.25), (sg*2.45, min(y-0.8, -1.2) if i < 2 else y-0.9, ZK-0.15)]
            son = [(sg*2.40, -2.4, ZK-0.35), (sg*2.40, -3.4, ZK-0.40)] if uzun else [(sg*2.40, -2.4, ZK-0.35), (sg*2.40, -3.4, ZK-0.40)]
            if not uzun: P = [(a, -b_, c_) for a, b_, c_ in P]; son = [(a, -b_, c_) for a, b_, c_ in son]
            tel("primer", yumusak(P+[son[0]]), 0.15, m); yol[(b, i)] = yumusak(P+son)
        yatay("ana_boru", 0.26, -3.5 if uzun else 2.2, -2.2 if uzun else 4.5, m, sg*2.40, ZK-0.38, kose=48)
    return yol
def yumusak(P, n=8):
    Q = [Vector(p) for p in P]; O = []
    for i in range(len(Q)-1):
        a, b, c, d = Q[max(0, i-1)], Q[i], Q[i+1], Q[min(len(Q)-1, i+2)]
        for j in range(n):
            u = j/n; O.append(tuple(0.5*((2*b)+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3)))
    return O+[tuple(Q[-1])]
def nokta3(P, u):
    f = min(max(u, 0), 1)*(len(P)-1); i = min(int(f), len(P)-2); k = f-i; return tuple(P[i][j]+(P[i+1][j]-P[i][j])*k for j in range(3))

fon()
HAREKET = []
TOPLAM = float(os.environ.get("KZ_TOPLAM", "240"))/24.0
HIZ = 72.0                                                    # derece/sn (ağır çekim)
if KARE == "dis":
    kabuk(DOKUM); emme(); K = kasnaklar(); egzoz(BORU_K, False)
    def h(t):
        for o, r in K: o.rotation_euler = (0, math.radians(HIZ*r*t), 0)
    HAREKET.append(h); IS0 = (0, 0, 2.6)
elif KARE == "silindir":
    BETA = 0.0; krank_yap([0], [0.45], 0.0) if False else None
    k = bos((0, 0.42, ZK))
    P = [(0.24*math.sin(a), R_KR+0.24*math.cos(a)) for a in [math.radians(-80+160*i/14) for i in range(15)]]+[(0.56*math.cos(a), -0.56*math.sin(a)) for a in [math.radians(12+156*i/20) for i in range(21)]]
    w = cokgen("web", P, -0.06, 0.06, KRANK, 0.015); w.parent = k; yatay("muylu", 0.19, 0.0, 0.7, CELIK_PARLAK, ana=k); yatay("kol", 0.16, -0.62, 0.05, CELIK_PARLAK, 0, R_KR, k, 0.01)
    g = bos((0, 0, ZK)); PST = piston_yap(g, True); r = biyel_yap(-0.02)
    YARIM.update({"gomlek", "ceket"})
    q = tor("gomlek", [(R_SI, 0.90), (R_SI+0.06, 0.90), (R_SI+0.06, GUV), (R_SI, GUV), (R_SI, 0.90)], CELIK, 96); q.parent = g
    q = tor("ceket", [(R_SI+0.17, 0.98), (R_SI+0.30, 0.98), (R_SI+0.30, GUV), (R_SI+0.17, GUV), (R_SI+0.17, 0.98)], KAPAK, 96); q.parent = g
    # kafa: kesit düzleminin arkasında, önünde iki kanal
    kf = kutu("kafa", (1.56, 0.72, 0.62), (0, 0.37, ZK+GUV+0.33), DOKUM, pah=0.02)
    V = []
    for sg, m in ((-1, mat("emme_boru", (0.15, 0.45, 1.0), 0.0, 0.15, **{"Alpha": 0.30})), (1, mat("egz_boru", (1.0, 0.35, 0.12), 0.0, 0.15, **{"Alpha": 0.30}))):
        yol = yumusak([(sg*0.235, -0.02, ZK+GUV+0.02), (sg*0.26, -0.02, ZK+GUV+0.18), (sg*0.42, -0.02, ZK+GUV+0.34), (sg*0.80, -0.02, ZK+GUV+0.42), (sg*1.35, -0.02, ZK+GUV+0.44)])
        tel("kanal", yol, 0.15, m)
        v = bos((sg*0.235, -0.02, ZK+GUV)); d = tor("supap", [(0.0, -0.012), (0.175, -0.012), (0.175, 0.006), (0.05, 0.05), (0.022, 0.10), (0.022, 1.02), (0.0, 1.02)], CELIK_PARLAK, 48); d.parent = v
        tb = silindir("tabla", 0.10, 0.03, (0, 0, 0.98), CELIK_PARLAK, 32); tb.parent = v
        yay = tel("yay", [(0.085*math.cos(a), 0.085*math.sin(a), 0.66+0.30*a/(2*math.pi*5)) for a in [2*math.pi*5*i/120 for i in range(121)]], 0.012, KABLO); yay.parent = v
        cm = bos((sg*0.235, -0.02, ZK+GUV+1.19)); yatay("mil", 0.07, -0.12, 0.6, CELIK_PARLAK, ana=cm)
        lob = cokgen("lob", [(0.13*math.cos(a), 0.13*math.sin(a)) for a in [math.radians(-10-160*i/16) for i in range(17)]][::1]+[(0.045*math.cos(a), 0.215+0.045*math.sin(a)) for a in [math.radians(170-160*i/8) for i in range(9)]], -0.09, 0.09, KRANK, 0.01); lob.parent = cm
        V.append((sg, v, cm, yol))
    buji = bos((0, -0.02, ZK+GUV)); 
    for rr, z0, z1, m in ((0.045, 0.0, 0.22, CELIK_PARLAK), (0.075, 0.22, 0.34, CELIK_PARLAK), (0.048, 0.34, 0.72, SERAMIK), (0.03, 0.72, 0.82, CELIK_PARLAK)):
        o = silindir("bj", rr, z1-z0, (0, 0, (z0+z1)/2), m, 32, 0.006); o.parent = buji
    o = silindir("elk", 0.012, 0.05, (0, 0, -0.025), CELIK_PARLAK, 12); o.parent = buji
    KIV = isikli("kivilcim", (0.55, 0.75, 1.0), 0.0); kv = kure("kiv", 0.05, (0, -0.03, ZK+GUV-0.07), KIV)
    GAZ = mat("gaz", (0.2, 0.5, 1.0), 0.0, 0.6, **{"Alpha": 0.0, "Emission Color": (1, 0.27, 0.02, 1), "Emission Strength": 0.0}); GB = GAZ.node_tree.nodes["Principled BSDF"]
    YARIM.add("gazh"); gz = tor("gazh", [(0, 0), (R_SI-0.01, 0), (R_SI-0.01, 1), (0, 1)], GAZ, 64)
    TA = [kure(f"ta{i}", 0.028, (0, 0, 0), isikli(f"tm{i}", (0.10, 0.42, 1.0), 1.4) if i == 0 else bpy.data.materials["tm0"], 12) for i in range(26)]
    TE = [kure(f"te{i}", 0.034, (0, 0, 0), mat("duman", (0.10, 0.09, 0.09), 0.0, 0.9) if i == 0 else bpy.data.materials["duman"], 12) for i in range(26)]
    import random; rr = random.Random(4); RS = [(rr.uniform(-1, 1), rr.uniform(0, 1), rr.random()) for _ in range(26)]
    def h(t):
        f = min(1.0, max(0.0, (t/TOPLAM-0.12)/0.86))*4; n = min(3, int(f)); u = f-n; su = u*0.35+0.65*(u*u*(3-2*u)); th = 180*(n+su)
        k.rotation_euler = (0, math.radians(th), 0); s = piston_s(th, 0, 0); PST.location = (0, 0, s)
        A = math.radians(th); kx, kz = R_KR*math.sin(A), R_KR*math.cos(A); r.location = (kx, -0.14, ZK+kz); r.rotation_euler = (0, math.atan2(-kx, s-kz), 0)
        def ac(a0): x = (th-a0)/200.0; return math.sin(math.pi*x)**2 if 0 < x < 1 else 0.0
        AC = {-1: ac(-8), 1: ac(528)}
        for sg, v, cm, yol in V:
            v.location.z = ZK+GUV-0.15*AC[sg]; cm.rotation_euler = (0, math.radians(180+(th-(92 if sg < 0 else 628))/2), 0)
        ta = ZK+s+0.335; hh = max(0.01, ZK+GUV-ta); gz.location = (0, 0, ta); gz.scale = (1, 1, hh)
        al = 0.0; em = 0.0; renk = (0.15, 0.45, 1.0)
        if n == 0: al = 0.30*su
        elif n == 1: al = 0.30+0.35*su; renk = (0.25+0.4*su, 0.40, 1.0-0.3*su)
        elif n == 2: al = 0.75-0.35*su; em = 3.4*math.exp(-u*2.6)*min(1, u/0.03+0.2); renk = (1.0, 0.35, 0.08)
        else: al = 0.40*(1-su)+0.05; renk = (0.25, 0.22, 0.21)
        if f <= 0: al = 0
        GB.inputs["Alpha"].default_value = al; GB.inputs["Base Color"].default_value = (*renk, 1); GB.inputs["Emission Strength"].default_value = em
        z = 1.0 if (n == 1 and u > 0.93) or (n == 2 and u < 0.06) else 0.0
        guc(KIV, 90*z); kv.scale = (1, 1, 1) if z else (0.001,)*3
        for T0, akt, sg, geri in ((TA, n == 0 and f > 0, -1, True), (TE, n == 3, 1, False)):
            yol = [q[3] for q in V if q[0] == sg][0]; m = len(T0)
            for i, o in enumerate(T0):
                x = ((u*2.2 + i/m) % 1.0); a, b, c = RS[i]
                kap = u*2.2 > i/m if geri else True
                if not akt or (geri and u > 0.93) or u < 0.03: o.scale = (0.001,)*3; continue
                if x < 0.55: q = nokta3(yol, 1-x/0.55 if geri else 1-(0.55-x)/0.55) if geri else nokta3(yol, x/0.55)
                else: q = (sg*0.235+(a*0.36-sg*0.235)*(x-0.55)/0.45, 0.02+0.2*b*(x-0.55)/0.45, ZK+GUV-0.04-(hh-0.06)*c*(x-0.55)/0.45)
                if not geri and x >= 0.55: y = (1-x)/0.45; q = (sg*0.235+(a*0.36-sg*0.235)*y, 0.02+0.2*b*y, ZK+GUV-0.04-max(0, hh-0.06)*c*y); 
                o.location = (q[0]+a*0.05, q[1]-0.02, q[2]+(b-0.5)*0.08); o.scale = (1, 1, 1)
    HAREKET.append(h); IS0 = (0, -0.2, ZK+1.7)
elif KARE in ("krank", "sira"):
    M_ = Motor(gomlek=KARE == "sira", alev=KARE == "sira")
    HAREKET.append(lambda t: M_.ac(20+HIZ*t)); IS0 = (0, 0, 2.6)
elif KARE == "egzoz":
    M_ = Motor(); yol = egzoz(BORU); LK = isikli("lk", (1.0, 0.27, 0.02), 4.0); RK = isikli("rk", (0.02, 0.28, 1.0), 6.0)
    TOPS = {c: [kure(f"g{c}{j}", 0.135-0.018*j, (0, 0, -9), LK if c[0] == "L" else RK) for j in range(4)] for c in ATES}
    def h(t):
        th = 20+HIZ*t; M_.ac(th)
        for c, T0 in TOPS.items():
            q = ((th-ATES_ACI[c]-150) % 720)/HIZ                   # egzoz supabı açılınca
            for j, o in enumerate(T0):
                u = (q-j*0.10)/2.6
                if 0 < u < 1: o.location = nokta3(yol[c], u); o.scale = (1, 1, 1)
                else: o.scale = (0.001,)*3
    HAREKET.append(h); IS0 = (0, -0.6, 2.4)
elif KARE == "butun":
    M_ = Motor(gomlek=False); kabuk(KABUK, KABUK, False); K = kasnaklar(); egzoz(BORU_K, False)
    def h(t):
        M_.ac(20+HIZ*t)
        for o, r in K: o.rotation_euler = (0, math.radians(20+HIZ*r*t), 0)
    HAREKET.append(h); IS0 = (0, 0, 2.6)
def hareket(scene, *a):
    for h in HAREKET: h(scene.frame_current/24.0)

dunya("studio.exr" if os.path.exists(HDRI+"studio.exr") else "interior.exr", 0.65, 0.8)
sc.view_settings.exposure = -0.4
sc.cycles.transparent_max_bounces = 16
X, Y, Z = IS0; KT = 1.0 if KARE == "silindir" else 2.0; GC = 130 if KARE == "silindir" else 520
alan_isik((X-2.2*KT, Y-2.6*KT, Z+2.6*KT), IS0, GC, 1.8*KT); alan_isik((X+2.6*KT, Y-1.6*KT, Z+1.4*KT), IS0, GC*0.7, 1.4*KT, (1.0, 0.92, 0.85)); alan_isik((X+0.5*KT, Y+3.0*KT if KARE == "silindir" else Y+3.4, Z+2.4*KT), IS0, GC*0.7, 1.6*KT, (0.85, 0.92, 1.0))
KAMERA = {
    "dis":      ((3.6, -10.2, 4.6), (0, 0, 2.6), 42, None),
    "silindir": ((0.5, -7.2, 3.6), (0.0, 0, 3.05), 50, None),
    "krank":    ((5.4, -9.0, 4.2), (0, 0, 2.2), 42, None),
    "sira":     ((3.4, -10.0, 5.0), (0, 0, 2.5), 42, None),
    "egzoz":    ((0.6, -13.0, 4.6), (0, -0.8, 2.1), 42, None),
    "butun":    ((-3.8, -10.6, 4.6), (0, 0, 2.5), 42, None),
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
