"""Kozmos Lab - Yapay zeka sohbeti: tamamen kodla (Blender/Cycles) gercekci 3D sahne.
Kullanim: python3 sahne.py <kare: telefon|bolme|aday|dongu|egitim|yanlis> <cikti.png> [olcek=1.0] [ornek=128]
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



# ======================= YAPAY ZEKÂ SOHBETİ =======================
# Birim: 1 = 10 cm. Yalnız istenen karenin sahnesi kurulur.
def ease(x): x = min(max(x, 0.0), 1.0); return 0.5 - 0.5*math.cos(math.pi*x)
def yol_dikdortgen(w, h, r, n=8):
    P = []
    for cx, cy, a0 in ((w/2-r, h/2-r, 0), (-w/2+r, h/2-r, 90), (-w/2+r, -h/2+r, 180), (w/2-r, -h/2+r, 270)):
        for i in range(n+1):
            a = math.radians(a0 + 90*i/n); P.append((cx + r*math.cos(a), cy + r*math.sin(a)))
    return P
def levha(name, w, h, t, r, konum, m, pah=0.003):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    f = bm.faces.new([bm.verts.new((x, y, -t/2)) for x, y in yol_dikdortgen(w, h, r)])
    e = bmesh.ops.extrude_face_region(bm, geom=[f])
    bmesh.ops.translate(bm, vec=(0, 0, t), verts=[v for v in e["geom"] if isinstance(v, bmesh.types.BMVert)])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); o.location = konum; o.data.materials.append(m)
    if pah:
        b = o.modifiers.new("pah", "BEVEL"); b.width = pah; b.segments = 3; b.limit_method = "ANGLE"
    return o
def bobin_yolu(w, h, tur, aralik, r=0.06):
    P = []
    for k in range(tur):
        q = yol_dikdortgen(w-2*k*aralik, h-2*k*aralik, max(0.02, r-k*aralik*0.5)); P += q
    return P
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

def fon():
    """stüdyo fonu: zemin + yumuşak kıvrımla yükselen arka duvar"""
    P = [(-9.0, 0.0), (4.0, 0.0)] + [(4.0+3*math.sin(a), 3-3*math.cos(a)) for a in [math.pi/2*i/16 for i in range(1, 17)]] + [(7.0, 16.0)]
    me = bpy.data.meshes.new("fon"); V = []; F = []
    for y, z in P: V += [(-16, y, z), (16, y, z)]
    for i in range(len(P)-1): F.append((2*i, 2*i+1, 2*i+3, 2*i+2))
    me.from_pydata(V, [], F); me.update()
    for f in me.polygons: f.use_smooth = True
    o = bpy.data.objects.new("fon", me); sc.collection.objects.link(o); o.data.materials.append(ZEMIN)
ZEMIN = mat("studyo", (0.86, 0.88, 0.91), 0.0, 0.55)
GOVDE = mat("govde", (0.05, 0.06, 0.08), 0.2, 0.3, **{"Coat Weight": 0.5})
METAL = mat("metal", (0.72, 0.74, 0.77), 0.9, 0.25)
BEYAZ = mat("beyaz", (0.95, 0.95, 0.95), 0.0, 0.3)
EKRAN = isikli("ekran", (0.035, 0.07, 0.16), 0.35)
PAL = [(0.02, 0.20, 0.75), (0.90, 0.26, 0.03), (0.02, 0.48, 0.42), (0.88, 0.55, 0.03), (0.36, 0.10, 0.62), (0.05, 0.42, 0.78)]
TAS = [mat(f"tas{i}", c, 0.0, 0.3, **{"Coat Weight": 0.5}) for i, c in enumerate(PAL)]
GRI = mat("gri", (0.42, 0.46, 0.53), 0.0, 0.4, **{"Coat Weight": 0.3})
KIR = isikli("kirmizi", (0.9, 0.03, 0.02), 0.6)
ISIK = isikli("isik", (0.1, 0.55, 1.0), 6.0)
YES = isikli("yesil", (0.08, 1.0, 0.3), 3.0)
HAREKET = []
def bos(konum=(0, 0, 0)):
    bpy.ops.object.empty_add(location=konum); return bpy.context.object
def tas(w, m, h=0.30, t=0.13, yazi=True, i=0):
    """dik duran harf taşı (yüzü kameraya, -y); üstünde soyut yazı çizgileri"""
    k = bos(); g = levha(f"tas_g{len(bpy.data.objects)}", w, h, t, min(0.07, h*0.25), (0, 0, 0), m, 0.012); g.rotation_euler = (math.pi/2, 0, 0); g.parent = k
    if yazi:
        n = max(1, int((w-0.10)/0.085)); a = (w-0.12)/n
        for j in range(n):
            hh = h*(0.24+0.22*((i*7+j*5) % 3)/2)
            c = levha(f"yz{len(bpy.data.objects)}", a*0.55, hh, 0.012, 0.015, (-w/2+0.06+a*(j+0.5), -t/2-0.004, 0), BEYAZ, 0.002); c.rotation_euler = (math.pi/2, 0, 0); c.parent = k
    k["w"] = w; return k
def pop(t, a, d=0.45):
    x = min(max((t-a)/d, 0.0), 1.0)
    return 0.001 if x <= 0 else max(0.001, 1+2.2*(x-1)**3+1.2*(x-1)**2)
def boya(k, m): k.children[0].data.materials[0] = m
fon()
SURE = {"telefon": 9, "bolme": 9, "aday": 11, "dongu": 14, "egitim": 12, "yanlis": 14}[KARE]
if KARE == "telefon":
    K = bos((0, 0.25, 1.62)); K.rotation_euler = (math.radians(-9), 0, 0)
    for nm, w, h, t, r, y, m in (("tel", 1.62, 3.0, 0.16, 0.2, 0.0, GOVDE), ("cerceve", 1.66, 3.04, 0.10, 0.22, 0.0, METAL), ("ek", 1.50, 2.86, 0.02, 0.15, -0.085, EKRAN)):
        g = levha(nm, w, h, t, r, (0, y, 0), m, 0.01); g.rotation_euler = (math.pi/2, 0, 0); g.parent = K
    s = tas(0.95, GRI, 0.26, 0.07, True, 2); s.parent = K; s.location = (0.20, -0.14, 1.05)
    R = [(0.40, 0.56, 0.28), (0.62, 0.32, 0.30), (0.30, 0.44, 0.50), (0.52, 0.70), (0.36, 0.30, 0.46)]; L = []; n = 0
    for r, sat in enumerate(R):
        x = -0.68
        for w in sat:
            o = tas(w, TAS[(n*5+r) % 6], 0.27, 0.10, True, n); o.parent = K; L.append((o, x+w/2, 0.55-r*0.36, n)); x += w+0.045; n += 1
    im = levha("imlec", 0.05, 0.25, 0.05, 0.02, (0, 0, 0), ISIK, 0.005); im.rotation_euler = (math.pi/2, 0, 0); im.parent = K
    A = 6.9/n
    def h(t):
        say = -1
        for o, x, z, i in L:
            a = 0.9+i*A; e = ease((t-a)/0.5); s = pop(t, a); o.scale = (s, s, s); o.location = (x+0.5*(1-e), -0.15-1.3*(1-e), z+0.35*(1-e))
            if t >= a+0.3: say = i
        q = L[max(0, say)]; im.location = ((q[1]+q[0]["w"]/2+0.07) if say >= 0 else -0.66, -0.13, q[2]); im.scale = (1, 1, 1) if (t*2.4) % 1 < 0.6 else (0.001,)*3
    HAREKET.append(h); IS0 = (0, 0, 1.7)
elif KARE == "bolme":
    W = [0.34, 0.22, 0.46, 0.26, 0.40, 0.24, 0.30, 0.38]; L = []; satir = [W[:4], W[4:]]
    n = 0
    for r, S in enumerate(satir):
        x = -sum(S)/2
        for w in S:
            o = tas(w, GRI, 0.46, 0.16, True, n); L.append((o, x+w/2, r, n, len(S))); x += w; n += 1
    bc = kutu("bicak", (0.018, 0.55, 1.25), (0, 0, 3), CELIK_PARLAK, pah=0.006); sap = kutu("sap", (0.09, 0.62, 0.14), (0, 0, 3), BAKALIT, pah=0.03)
    kes_ = [(r, i) for r in (0, 1) for i in range(3)]
    def h(t):
        bx, bz = 1.6, 2.9
        for q, (r, i) in enumerate(kes_):
            a = 1.0+q*0.95; S = satir[r]; x = -sum(S)/2+sum(S[:i+1]); z = 1.95-r*0.85
            d = [e for e in [ease((t-a+0.35)/0.35)] ][0]
            if a-0.45 <= t < a+0.5:
                y = abs((t-a)/0.45); bx = x+sum(0.0 for _ in range(1)); bz = z+0.62*0+min(1.0, y)*0.95+0.12
                ac = sum(0.09*ease((t-(1.0+(r*3+j)*0.95))/0.3) for j in range(i)); bx += ac-0.0
        bc.location = (bx, 0.0, bz+0.45); sap.location = (bx, 0.0, bz+1.12)
        for o, x, r, n, m in L:
            i = n-(0 if r == 0 else 4); ac = sum(0.09*ease((t-(1.0+(r*3+j)*0.95))/0.3) for j in range(i)); son = 1.0+(r*3+min(i, 2))*0.95
            to = sum(0.09*ease((t-7.0+0.1*0)/0.8) for j in range(3))/2
            o.location = (x+ac-to, 0, 1.95-r*0.85); boya(o, TAS[(n*5+1) % 6] if t >= son else GRI)
            o.rotation_euler = (0, 0, 0.10*math.sin((t-son)*7)*math.exp(-3*(t-son)) if t > son else 0)
    HAREKET.append(h); IS0 = (0, 0, 1.6)
elif KARE == "aday":
    x = -0.86
    for i, w in enumerate((0.42, 0.30, 0.52)): o = tas(w, GRI, 0.32, 0.13, True, i+3); o.location = (x+w/2, 0.1, 2.75); x += w+0.06
    b = levha("bosluk", 0.36, 0.32, 0.06, 0.07, (x+0.18, 0.12, 2.75), ISIK, 0.01); b.rotation_euler = (math.pi/2, 0, 0)
    ic = levha("bosluk_ic", 0.32, 0.28, 0.08, 0.06, (x+0.18, 0.10, 2.75), BEYAZ, 0.01); ic.rotation_euler = (math.pi/2, 0, 0)
    ADAY = [(-0.62, 1.55, 0), (0.0, 0.62, 2), (0.62, 0.10, 1)]; L = []
    for x_, y_, c in ADAY:
        s = kutu(f"sut{c}", (0.40, 0.40, 1.0), (x_, 0, 0.5), TAS[c], pah=0.02); o = tas(0.50, TAS[c], 0.32, 0.14, True, c); kutu(f"tb{c}", (0.52, 0.52, 0.06), (x_, 0, 0.03), METAL, pah=0.015); L.append((s, o, x_, y_, c))
    def h(t):
        guc(ISIK, 4+3*math.sin(t*5))
        for i, (s, o, x_, y_, c) in enumerate(L):
            a = 3.4+i*0.5; e = ease((t-a)/1.6); z = 0.02+(y_-0.02)*e+0.012*math.sin(t*3+i)*e
            s.scale = (1, 1, z); s.location = (x_, 0, 0.06+z/2); p = pop(t, 1.4+i*0.35); o.scale = (p, p, p); o.location = (x_, 0, 0.06+z+0.19)
    HAREKET.append(h); IS0 = (0, 0, 1.5)
elif KARE == "dongu":
    # makine: içinde ışıklı halka; seçilen taş dizinin sonuna düşer, dizi makineye geri bakar
    kutu("mk", (1.5, 0.8, 1.05), (0, 0.35, 2.35), GOVDE, pah=0.09); kutu("mk2", (1.56, 0.7, 0.12), (0, 0.35, 1.80), METAL, pah=0.03)
    HL = simit("hl", 0.33, 0.035, (0, -0.07, 2.42), ISIK, (math.pi/2, 0, 0)); simit("hl2", 0.40, 0.02, (0, -0.06, 2.42), METAL, (math.pi/2, 0, 0))
    IB = [kure(f"ib{i}", 0.035, (0, 0, 0), YES) for i in range(6)]
    kutu("raf", (2.1, 0.42, 0.06), (0, 0, 0.86), METAL, pah=0.02)
    W = [0.34, 0.26, 0.40, 0.30, 0.24, 0.36, 0.30, 0.34]; L = [tas(w, TAS[(i*5+2) % 6], 0.32, 0.15, True, i) for i, w in enumerate(W)]
    OK = [kure(f"ok{i}", 0.026, (0, 0, 0), ISIK) for i in range(26)]
    T0, AR = 1.6, 2.3                      # her turda bir taş: 5 tur
    def h(t):
        n = 3+sum(1 for k in range(5) if t >= T0+k*AR+1.2)
        x = -0.92; X = []
        for w in W: X.append(x+w/2); x += w+0.05
        kay = 0.0
        for k in range(5):
            i = 3+k; asim = max(0.0, X[i]+W[i]/2-0.92); once = max(0.0, X[i-1]+W[i-1]/2-0.92); kay += (asim-once)*ease((t-(T0+k*AR+0.2))/0.6)
        for i, o in enumerate(L):
            if i < 3: o.location = (X[i]-kay, 0, 1.05); o.scale = (1, 1, 1)
            else:
                a = T0+(i-3)*AR; s = pop(t, a, 0.4); e = ease((t-a-0.45)/0.75); o.scale = (s, s, s)
                o.location = ((X[i]-kay)*e, -0.30*(1-e), 1.62-0.57*e+0.10*math.sin(math.pi*e))
            if X[i]-kay-W[i]/2 < -1.02: o.scale = (0.001,)*3
        f = ((t-T0) % AR)/AR if t > T0 else 0
        guc(ISIK, 4+7*(1-ease(abs(f-0.93)/0.2)) if t > T0 else 4); HL.rotation_euler = (math.pi/2, t*1.5, 0)
        for i, o in enumerate(IB): a = t*2.6+i*math.pi/3; o.location = (0.33*math.cos(a), -0.11, 2.42+0.33*math.sin(a))
        # geri bakış yolu: dizinin sonundan sağ kenardan makineye
        for i, o in enumerate(OK):
            u = (i/len(OK)+t*0.22) % 1.0; a = -math.pi/2+math.pi*u; o.location = (0.80+0.22*math.cos(a), -0.25, 1.75+0.72*math.sin(a)); s = 0.4+0.6*math.sin(math.pi*u); o.scale = (s, s, s)
    HAREKET.append(h); IS0 = (0, 0, 1.7)
elif KARE == "egitim":
    P = bos((0, 0.3, 1.55)); P.rotation_euler = (math.radians(-10), 0, 0)
    g = levha("panel", 1.95, 2.35, 0.14, 0.08, (0, 0.10, 0), GOVDE, 0.02); g.rotation_euler = (math.pi/2, 0, 0); g.parent = P
    D = []
    for r in range(8):
        for c in range(6):
            k = bos((-0.76+c*0.304, -0.02, 0.98-r*0.28)); k.parent = P
            q = silindir(f"dg{r}{c}", 0.095, 0.10, (0, 0, 0), METAL, 32, 0.012); q.rotation_euler = (math.pi/2, 0, 0); q.parent = k
            b = kutu(f"ib{r}{c}", (0.022, 0.02, 0.085), (0, -0.055, 0.045), TAS[1], pah=0.004); b.parent = k
            D.append((k, r*6+c))
    W = [0.36, 0.28, 0.42, 0.30, 0.34, 0.26, 0.40]; L = [tas(w, TAS[(i*5) % 6], 0.27, 0.12, True, i) for i, w in enumerate(W*2)]
    LM = [kure(f"lm{i}", 0.06, (-0.12+0.24*i, -0.12, 3.05), m) for i, m in enumerate((KIR, YES))]
    def h(t):
        x = -1.5-0.0+0.55*t-3.6
        for i, o in enumerate(L): o.location = (((i*0.42+0.42*t) % 5.88)-2.4, -0.25, 3.42)
        u = t/1.2; f = u % 1.0; dogru = math.floor(u) in (3, 6, 8, 9)
        guc(KIR, 9*(1-f) if not dogru else 0.2); guc(YES, 9*(1-f) if dogru else 0.2)
        n = math.floor(u); son = math.exp(-0.28*t)
        for k, i in D:                     # her yanılmada azar azar döner, giderek yerine oturur
            a0 = 2.4*math.sin(i*2.7+1); hd = 1.5*math.sin(i*1.3)
            def aci(m): return hd+(a0-hd)*math.exp(-0.38*m)+0.35*math.sin(i*5.1+m*2.3)*math.exp(-0.25*m)
            k.rotation_euler = (0, aci(n)+(aci(n+1)-aci(n))*ease(f/0.55), 0)
    HAREKET.append(h); IS0 = (0, 0, 1.8)
elif KARE == "yanlis":
    R = [(0.42, 0.34, 0.50, 0.30), (0.30, 0.56, 0.32, 0.38), (0.46, 0.28, 0.40, 0.42)]; L = []; n = 0
    kutu("pano", (2.0, 0.14, 1.75), (0, 0.22, 1.62), mat("pano", (0.75, 0.79, 0.86), 0.0, 0.5), pah=0.05)
    for r, S in enumerate(R):
        x = -(sum(S)+0.05*3)/2
        for w in S: o = tas(w, TAS[(0, 5, 2)[n % 3]], 0.36, 0.14, True, n); o.location = (x+w/2, 0.06, 2.10-r*0.48); L.append(o); x += w+0.05; n += 1
    YAN = L[5]; hx, hz = YAN.location.x, YAN.location.z
    B = bos(); hk = simit("byt", 0.34, 0.035, (0, 0, 0), METAL, (math.pi/2, 0, 0)); hk.parent = B
    CAM_ = mat("mercek", (0.85, 0.95, 1.0), 0.0, 0.02, **{"Alpha": 0.16}); c = silindir("mc", 0.33, 0.02, (0, 0, 0), CAM_, 48); c.rotation_euler = (math.pi/2, 0, 0); c.parent = B
    s = silindir("byt_sap", 0.045, 0.62, (0.47, 0, -0.47), BAKALIT, 24, 0.01); s.rotation_euler = (0, math.radians(-45), 0); s.parent = B
    yol_ = [(0, (1.5, 0.4)), (4.6, (1.5, 0.4)), (6.0, (-0.45, 2.1)), (7.4, (0.45, 2.1)), (8.8, (hx, hz)), (99, (hx, hz))]
    def h(t):
        for i, o in enumerate(L): p = pop(t, 0.5+i*0.27); o.scale = (p, p, p)
        for (a, p), (b, q) in zip(yol_, yol_[1:]):
            if a <= t < b: e = ease((t-a)/(b-a)); B.location = (p[0]+(q[0]-p[0])*e, -0.42, p[1]+(q[1]-p[1])*e)
        f = ease((t-8.4)/0.5); boya(YAN, KIR if t > 8.5 else TAS[2]); guc(KIR, 0.4+1.6*f*(0.6+0.4*math.sin(t*5)))
        YAN.location = (hx, 0.06-0.10*f, hz)
    HAREKET.append(h); IS0 = (0, 0, 1.6)
def hareket(scene, *a):
    for h in HAREKET: h((scene.frame_current-1)/24.0)
dunya("studio.exr" if os.path.exists(HDRI+"studio.exr") else "interior.exr", 0.42, 0.8)
sc.view_settings.exposure = -0.6
X, Y, Z = IS0
alan_isik((X-3.2, Y-4.2, Z+3.2), IS0, 240, 2.4); alan_isik((X+3.8, Y-2.8, Z+1.4), IS0, 130, 2.0, (1.0, 0.92, 0.85)); alan_isik((X+0.5, Y+2.6, Z+3.6), IS0, 150, 2.0, (0.85, 0.92, 1.0))
KAMERA = {
    "telefon": ((0.9, -4.9, 2.1), (0, 0, 1.38), 42, None), "bolme": ((0.7, -4.5, 2.3), (0, 0, 1.36), 42, None),
    "aday": ((0.45, -5.2, 2.4), (0, 0, 1.42), 42, None), "dongu": ((0.6, -5.1, 2.3), (0, 0, 1.55), 42, None),
    "egitim": ((0.6, -5.3, 2.4), (0, 0, 1.75), 42, None), "yanlis": ((0.5, -4.7, 2.0), (0, 0, 1.36), 42, None),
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
