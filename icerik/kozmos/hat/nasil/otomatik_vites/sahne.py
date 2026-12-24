"""Kozmos Lab - otomatik vites (gezegen dişli takımı): tamamen kodla (Blender/Cycles) gercekci 3D sahne.
Kullanim: python3 sahne.py <kare: dis|set|dusuk|yuksek|kavrama|butun> <cikti.png> [olcek=1.0] [ornek=128]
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
    l.data.energy = guc; l.data.size = boyut; l.data.color = renk; l.visible_camera = False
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

KOYU = KARE in ("dusuk", "yuksek", "kavrama", "butun")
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

# ======================= GEZEGEN DİŞLİ TAKIMI =======================
# Güneş 16, gezegen 16 (dört adet), halka 48 diş. Halka tutulunca oran 1 + 48/16 = 4.
# Dişliler yerel XY düzleminde, eksen yerel Z; kök boş nesne sahneye çevirir.
ZS, ZP, ZR = 16, 16, 48
RP = 0.75; MOD = 2*RP/ZS; RC = 2*RP; RR = 3*RP
GUNES = mat("gunes", (0.95, 0.42, 0.04), 0.85, 0.28)
GEZ = mat("gezegen", (0.62, 0.68, 0.76), 1.0, 0.22)
HALKA = mat("halka", (0.05, 0.16, 0.42), 0.7, 0.32)
TASIYICI = mat("tasiyici", (0.03, 0.36, 0.20), 0.45, 0.35)
GOVDE = mat("govde", (0.42, 0.44, 0.47), 0.85, 0.42)
KOYU_CELIK = mat("koyu_celik", (0.16, 0.17, 0.19), 0.9, 0.38)
BALATA = mat("balata", (0.30, 0.13, 0.05), 0.0, 0.75)
FREN = mat("fren", (0.60, 0.02, 0.015), 0.2, 0.35)
KILIT = mat("kilit", (0.90, 0.60, 0.02), 0.6, 0.3)
BEYAZ = mat("beyaz", (0.95, 0.95, 0.95), 0.0, 0.4, **{"Emission Color": (1, 1, 1, 1), "Emission Strength": 0.9})
YAG = mat("yag", (0.95, 0.38, 0.02), 0.0, 0.1, **{"Alpha": 0.55, "Emission Color": (1.0, 0.35, 0.02, 1), "Emission Strength": 0.35})

def bos(konum=(0, 0, 0), rot=(0, 0, 0), ana=None):
    o = bpy.data.objects.new("bos", None); sc.collection.objects.link(o); o.location = konum; o.rotation_euler = rot; o.parent = ana; return o
def halka_cisim(name, A, B, z0, z1, m, pah=0.0, ana=None, acik=False):
    """A ve B aynı sayıda noktalı iki çevre; aralarını doldurup Z boyunca uzatır (acik: yarım kesit)"""
    me = bpy.data.meshes.new(name); bm = bmesh.new(); n = len(A)
    V = [[bm.verts.new((*P[i], z)) for i in range(n)] for P, z in ((A, z0), (B, z0), (B, z1), (A, z1))]
    for i in range(n-1 if acik else n):
        j = (i+1) % n
        for k in range(4): bm.faces.new((V[k][i], V[k][j], V[(k+1) % 4][j], V[(k+1) % 4][i]))
    if acik:
        for i in (0, n-1): bm.faces.new([V[k][i] for k in range(4)])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    for f in bm.faces: f.smooth = True
    bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); o.data.materials.append(m); o.parent = ana; yumusat(o, 25)
    if pah:
        b = o.modifiers.new("pah", "BEVEL"); b.width = pah; b.segments = 2; b.limit_method = "ANGLE"; b.angle_limit = math.radians(35)
    return o
def dis_profil(z, r, ic=False, kaydir=0.0):
    """diş çevresi: [(açı, yarıçap)] ; ic: içe bakan halka dişi. Diş 0. açıda ortalanır."""
    p = 2*math.pi/z; a, d = (-MOD, 1.2*MOD) if ic else (MOD*0.95, -1.2*MOD); O = []
    for i in range(z):
        c = i*p+kaydir
        O += [(c-0.42*p, r+d), (c-0.31*p, r+d), (c-0.235*p, r), (c-0.17*p, r+a*0.6), (c-0.115*p, r+a), (c+0.115*p, r+a), (c+0.17*p, r+a*0.6), (c+0.235*p, r), (c+0.31*p, r+d), (c+0.42*p, r+d)]
    return O
def kut(L): return [(r*math.cos(a), r*math.sin(a)) for a, r in L]
def disli(name, z, r, r_ic, z0, z1, m, ana, kaydir=0.0):
    P = dis_profil(z, r, False, kaydir); return halka_cisim(name, kut(P), kut([(a, r_ic) for a, _ in P]), z0, z1, m, 0.010, ana)
def halka_disli(name, r_dis, z0, z1, m, ana, yarim=False):
    P = dis_profil(ZR, RR, True)
    if yarim:
        P = [(a, r) for a, r in P if 0.0 <= a <= math.pi]; P = [(0.0, RR+MOD)]+P+[(math.pi, RR+MOD)] if P[0][0] > 0.001 else P
    return halka_cisim(name, kut(P), kut([(a, r_dis) for a, _ in P]), z0, z1, m, 0.0 if yarim else 0.010, ana, yarim)
def cember(name, r0, r1, z0, z1, m, ana, pah=0.0, n=96, yarim=False):
    A = [(math.pi*i/n if yarim else 2*math.pi*i/n) for i in range(n+1 if yarim else n)]
    return halka_cisim(name, kut([(a, r0) for a in A]), kut([(a, r1) for a in A]), z0, z1, m, pah, ana, yarim)
def mil(name, r, z0, z1, m, ana, x=0.0, y=0.0, kose=48, pah=0.012):
    o = silindir(name, r, z1-z0, (x, y, (z0+z1)/2), m, kose, pah); o.parent = ana; return o
def cubuk(name, boyut, konum, m, ana, pah=0.02, rot=0.0):
    o = kutu(name, boyut, konum, m, pah, 3); o.rotation_euler = (0, 0, rot); o.parent = ana; return o

class Takim:
    """güneş + dört gezegen + taşıyıcı + halka; ac(gs, gc) güneş ve taşıyıcı açılarını (radyan) kurar"""
    def __init__(s, kok, z=0.0, kal=0.62, yarim=False, isaret=True, on_cember=True, r_dis=2.62):
        s.kok = bos((0, 0, z), ana=kok); K = s.kok; h = kal/2
        s.g = bos(ana=K); disli("gunes", ZS, RP, 0.24, -h, h, GUNES, s.g); mil("gmil", 0.25, -h-0.05, h+0.42, CELIK_PARLAK, s.g); cember("gob", 0.25, 0.40, h, h+0.07, GUNES, s.g, 0.012)
        s.t = bos(ana=K); s.p = []
        for i in range(4):
            f = i*math.pi/2; x, y = RC*math.cos(f), RC*math.sin(f); q = bos((x, y, 0), ana=s.t)
            disli("gez", ZP, RP, 0.20, -h, h, GEZ, q, math.pi/ZP)
            for j in range(5):
                a = 2*math.pi*j/5; mil("oyuk", 0.085, h-0.02, h+0.006, KOYU_CELIK, q, 0.40*math.cos(a), 0.40*math.sin(a), 24, 0.0)
            mil("pim", 0.185, -h-0.30, h+0.16, CELIK_PARLAK, s.t, x, y); s.p.append(q)
        s.tc = []
        if on_cember:
            s.tc.append(cember("tas_on", RC-0.15, RC+0.15, h+0.05, h+0.13, TASIYICI, s.t, 0.012))
            for i in range(4): s.tc.append(cember("tas_goz", 0.185, 0.30, h+0.05, h+0.14, TASIYICI, bos((RC*math.cos(i*math.pi/2), RC*math.sin(i*math.pi/2), 0), ana=s.t), 0.012))
        cember("tas_ark", 0.30, RC+0.42, -h-0.24, -h-0.08, TASIYICI, s.t, 0.015); mil("cikis", 0.34, -h-1.3, -h-0.2, CELIK_PARLAK, s.t)
        s.h = bos(ana=K); s.hd = halka_disli("halka", r_dis, -h, h, HALKA, s.h, yarim)
        if not yarim:
            for i in range(12):
                a = math.pi*(i+0.5)/6; mil("civ", 0.055, h-0.01, h+0.035, KOYU_CELIK, s.h, 2.50*math.cos(a), 2.50*math.sin(a), 6, 0.0)
        if isaret:
            mil("is_g", 0.080, h-0.01, h+0.015, BEYAZ, s.g, 0.53, 0.0, 24, 0.0)
            mil("is_t", 0.090, h+0.12, h+0.150, BEYAZ, s.t, RC*math.cos(math.pi/4), RC*math.sin(math.pi/4), 24, 0.0)
    def ac(s, gs, gc):
        s.g.rotation_euler.z = gs; s.t.rotation_euler.z = gc
        gp = 2*gc-gs                                    # gezegenin mutlak açısı
        for q in s.p: q.rotation_euler.z = gp-gc        # taşıyıcıya göre
        s.h.rotation_euler.z = gc+(gp-gc)*ZP/ZR

HAREKET = []
TOPLAM = float(os.environ.get("KZ_TOPLAM", "240"))/24.0
ON = (math.pi/2, 0, 0)                      # yerel Z -> kameraya (-Y)
YAN = (0, math.pi/2, 0)                     # yerel Z -> +X, yarım kesitler arkada (y>=0)
MER = (0, 0, 2.85)
def yum(t, a, b): return ease((t-a)/(b-a))
if KARE == "set":
    KOK = bos(MER, ON); T = Takim(KOK); IS0 = MER
    def h(t):
        u = t/TOPLAM; T.ac(0.9*t, 0.225*t)
        k = 1-yum(u, 0.05, 0.14)+yum(u, 0.36, 0.50); T.t.location.z = -5.0*(1-k); T.t.scale = (max(0.001, min(1, k*1.3)),)*3
        k = 1-yum(u, 0.03, 0.12)+yum(u, 0.66, 0.80); T.h.location.z = 4.5*(1-k); T.h.scale = (max(0.001, min(1, k*1.3)),)*3
    HAREKET.append(h)
elif KARE in ("dusuk", "yuksek"):
    KOK = bos(MER, ON); T = Takim(KOK); IS0 = MER
    # halkayı tutan iki kırmızı pabuç (gövdeye bağlı)
    PB = []
    for sg in (-1, 1):
        q = bos(ana=KOK); A = [math.radians((180 if sg < 0 else 0)-26+52*i/20) for i in range(21)]
        halka_cisim("pabuc", kut([(a, 2.63) for a in A]), kut([(a, 2.95) for a in A]), -0.36, 0.36, FREN, 0.03, q, True)
        cubuk("kol", (0.55, 0.42, 0.42), (sg*3.18, 0, 0), KOYU_CELIK, q); PB.append((q, sg))
    if KARE == "dusuk":
        def h(t):
            u = t/TOPLAM; a = 0.0; k = yum(u, 0.03, 0.12)
            for q, sg in PB: q.location.x = sg*0.55*(1-k)
            w = 2*math.pi*4*max(0.0, min(1.0, (u-0.13)/0.80)); T.ac(w, w/4)      # tam 4 tur : 1 tur
        HAREKET.append(h)
    else:
        L = bos(ana=T.g)                       # güneşi halkaya bağlayan kilit kolu
        cubuk("kilit", (5.02, 0.34, 0.13), (0, 0, 0.56), KILIT, L, 0.03); cember("kil_g", 0.25, 0.46, 0.49, 0.66, KILIT, L, 0.02)
        for sg in (-1, 1): mil("kil_p", 0.10, 0.28, 0.68, CELIK_PARLAK, L, sg*2.42, 0.0)
        def h(t):
            u = t/TOPLAM; k = yum(u, 0.04, 0.14)
            for q, sg in PB: q.location.x = sg*0.75*k
            g = yum(u, 0.15, 0.27); L.location.z = 2.6*(1-g); L.scale = (max(0.001, min(1, g*2)),)*3
            x = max(0.0, u-0.30)*TOPLAM; w = 1.25*(x-0.5*(1-math.exp(-2*x))); T.ac(w, w)
        HAREKET.append(h)
elif KARE == "kavrama":
    KOK = bos((0, 0, 2.7), YAN); IS0 = (0, 0, 2.7)
    # yarım kesilmiş tambur (dış diskleri tutar), içte dönen göbek
    cember("tambur", 2.12, 2.32, -1.75, 1.55, GOVDE, KOK, 0, 96, True); cember("dip", 0.62, 2.12, -1.75, -1.55, GOVDE, KOK, 0, 96, True); cember("on", 1.95, 2.12, 1.30, 1.46, KOYU_CELIK, KOK, 0, 96, True)
    G = bos(ana=KOK); mil("mil", 0.40, -2.7, 2.7, CELIK_PARLAK, G); cember("gobek", 0.40, 1.05, -0.62, 1.40, KOYU_CELIK, G, 0.02)
    for i in range(16):
        a = 2*math.pi*i/16; cubuk("kama", (0.10, 0.12, 2.0), (1.08*math.cos(a), 1.08*math.sin(a), 0.39), CELIK, G, 0.01, a)
    DD = []; DI = []
    for i in range(5):
        q = bos(ana=G); cember("balata", 1.12, 1.92, -0.035, 0.035, BALATA, q, 0.006)
        for j in range(12):
            a = 2*math.pi*j/12; cubuk("yarik", (0.74, 0.035, 0.074), (1.52*math.cos(a), 1.52*math.sin(a), 0), KOYU_CELIK, q, 0.0, a)
        mil("is", 0.075, -0.045, 0.045, BEYAZ, q, 1.80, 0.0, 24, 0.0); DI.append(q)
    for i in range(6): DD.append(cember("celik_d", 1.22, 2.10, -0.035, 0.035, CELIK_PARLAK, KOK, 0.004, 96, True))
    PT = bos(ana=KOK); cember("piston", 0.70, 2.10, -0.10, 0.10, GEZ, PT, 0, 96, True); cember("piston_u", 1.45, 2.0, 0.10, 0.26, GEZ, PT, 0, 96, True)
    YG = cember("yag", 0.64, 2.11, 0, 1, YAG, KOK, 0, 96, True); BR = mil("boru", 0.14, 0, 1.6, KOYU_CELIK, KOK, -0.0, 1.5); BR.location = (0, 1.5, -2.5)
    def h(t):
        u = t/TOPLAM; k = yum(u, 0.40, 0.52)*(1-yum(u, 0.74, 0.82)); z0 = -1.55; zp = -1.42+0.30*k
        PT.location.z = zp+0.10; YG.location.z = z0; YG.scale.z = max(0.001, zp-z0)
        ara = 0.205-0.133*k; son = 1.26
        for i, d in enumerate(DD): d.location.z = son-0.0-2*ara*(5-i)*1.0
        for i, d in enumerate(DI): d.location.z = son-ara-2*ara*(4-i)
        # sıkışınca durur, bırakınca yine döner (hızın integrali)
        n = 200; w = 0.0
        for j in range(n):
            x = t*(j+0.5)/n/TOPLAM; w += 1.5*(1-yum(x, 0.42, 0.56)*(1-yum(x, 0.76, 0.88)))*t/n
        G.rotation_euler.z = w
    HAREKET.append(h)
elif KARE in ("dis", "butun"):
    KOK = bos((0, 0, 2.9), YAN); IS0 = (0, 0, 2.9)
    # kesilmiş gövde: çan, orta, kuyruk
    P = [(3.35, -5.0), (3.35, -4.75), (3.15, -4.75), (2.98, -3.4), (2.98, 3.0), (1.35, 4.2), (0.80, 5.6), (0.55, 5.6)]; D = [(3.0, -4.75), (2.80, -3.4), (2.80, 2.9), (1.15, 4.05), (0.62, 5.45), (0.55, 5.45)]
    YARIM.add("govde"); g = tor("govde", P+D[::-1]+[(3.0, -5.0), (3.35, -5.0)], GOVDE, 400); g.parent = KOK
    for z in (-2.6, -0.9, 0.8, 2.5): cember("kaburga", 2.97, 3.10, z-0.06, z+0.06, GOVDE, KOK, 0, 64, True)
    kutu("karter", (5.2, 2.4, 0.5), (-0.2, 1.4, -0.32), KOYU_CELIK, 0.08).location = (-0.2, 1.4, 0.05)
    TK = [Takim(KOK, z, 0.52, True, False, True, 2.74) for z in (1.75, -0.55, -2.85)]
    for T in TK:                                  # yan görünüşte iç dişliler görünsün
        T.kok.rotation_euler = (math.pi, 0, 0); T.h.rotation_euler = (0, 0, 0)
        for c in list(T.h.children): c.rotation_euler = (math.pi, 0, 0)
    mil("ana_mil", 0.22, -5.2, 5.9, CELIK_PARLAK, KOK)
    # takımlar arasında disk paketleri
    for z in (0.6, -1.7):
        for i in range(5): cember("dsk", 1.9, 2.78, z-0.24+i*0.12-0.022, z-0.24+i*0.12+0.022, BALATA if i % 2 else CELIK_PARLAK, KOK, 0, 72, True)
    def h(t):
        w = 1.35*t+0.4
        for T, o in zip(TK, (1.0, 0.7, 0.45)):
            T.ac(w*o, w*o/4); T.h.rotation_euler.z = 0.0
    HAREKET.append(h)
def hareket(scene, *a):
    for h in HAREKET: h(scene.frame_current/24.0)

dunya("studio.exr" if os.path.exists(HDRI+"studio.exr") else "interior.exr", 0.65, 0.8)
sc.view_settings.exposure = -0.4
sc.cycles.transparent_max_bounces = 16
X, Y, Z = IS0; KT = 2.2; GC = 620
alan_isik((X-2.2*KT, Y-2.6*KT, Z+2.6*KT), IS0, GC, 1.8*KT); alan_isik((X+2.6*KT, Y-1.6*KT, Z+1.4*KT), IS0, GC*0.7, 1.4*KT, (1.0, 0.92, 0.85)); alan_isik((X+0.5*KT, Y+3.4, Z+2.4*KT), IS0, GC*0.7, 1.6*KT, (0.85, 0.92, 1.0))
KAMERA = {
    "dis":     ((-11.5, -18.0, 8.4), (0.1, 0, 2.8), 42, None),
    "set":     ((2.6, -14.0, 4.2), MER, 42, None),
    "dusuk":   ((2.2, -14.8, 4.2), MER, 42, None),
    "yuksek":  ((2.6, -14.8, 4.4), MER, 42, None),
    "kavrama": ((5.6, -11.0, 5.4), (0.1, 0, 2.7), 42, None),
    "butun":   ((-9.5, -20.5, 8.0), (0.1, 0, 2.8), 42, None),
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
