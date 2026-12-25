"""Kozmos Lab - Tarayicidaki kilit simgesi: tamamen kodla (Blender/Cycles) gercekci 3D sahne.
Kullanim: python3 sahne.py <kare: kilit|acik|kapali|sertifika|sahte|harf> <cikti.png> [olcek=1.0] [ornek=128]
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



# ======================= ORTAK PARÇALAR =======================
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
# ======================= TARAYICIDAKİ KİLİT =======================
# Birim: 1 = 10 cm. Kareler: kilit | acik | kapali | sertifika | sahte | harf
YF = next((f for f in (os.path.join(os.path.dirname(os.path.abspath(__file__)), "yazi.otf"), "/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf") if os.path.exists(f)), None)
FONT = bpy.data.fonts.load(YF) if YF else None
ALTIN = mat("altin", (0.92, 0.58, 0.10), 0.9, 0.24)
SIYAH = mat("siyah", (0.01, 0.01, 0.012), 0.0, 0.4)
KAGIT = mat("kagit", (0.93, 0.90, 0.82), 0.0, 0.6)
MAVI = TAS[0]; TUR = TAS[1]; YESIL = mat("yesil_m", (0.02, 0.42, 0.14), 0.0, 0.3, **{"Coat Weight": 0.5}); KIRM = mat("kirmizi_m", (0.62, 0.02, 0.02), 0.0, 0.3, **{"Coat Weight": 0.5})
CAM = mat("cam", (0.85, 0.93, 1.0), 0.0, 0.03, **{"Alpha": 0.05, "Coat Weight": 1.0})
ACIKG = mat("acikgri", (0.70, 0.73, 0.78), 0.0, 0.4)
KBOX = mat("kasa_m", (0.30, 0.35, 0.43), 0.85, 0.32)
def dik(o, ana=None):
    o.rotation_euler = (math.pi/2, 0, 0); o.parent = ana; return o
def yazi(s, boy, konum, m, ana=None, kal=0.012):
    c = bpy.data.curves.new("yz", "FONT"); c.body = s; c.size = boy; c.extrude = kal; c.align_x = "CENTER"; c.align_y = "CENTER"
    if FONT: c.font = FONT
    o = bpy.data.objects.new("yz", c); sc.collection.objects.link(o); o.data.materials.append(m); o.location = konum; return dik(o, ana)
def kilit(s=1.0, govde=None):
    """yüzü -y'ye bakan asma kilit; k: kök (gövde merkezi), h: halka (z kaldırılınca açılır)"""
    k = bos(); k.scale = (s, s, s); g = dik(levha(f"kl{len(bpy.data.objects)}", 0.66, 0.54, 0.24, 0.09, (0, 0, 0), govde or ALTIN, 0.025), k)
    c = silindir("dl", 0.062, 0.03, (0, -0.125, 0.045), SIYAH, 32); dik(c, k); d = kutu("dl2", (0.05, 0.03, 0.17), (0, -0.125, -0.055), SIYAH, 0.008); d.parent = k
    h = bos(); h.parent = k
    P = [(-0.20, 0, 0.10), (-0.20, 0, 0.36)]+[(-0.20*math.cos(a), 0, 0.36+0.20*math.sin(a)) for a in [math.pi*i/20 for i in range(1, 20)]]+[(0.20, 0, 0.36), (0.20, 0, 0.10)]
    t = tel("hlk", P, 0.052, CELIK_PARLAK, ana=h); t.data.bevel_resolution = 8; return k, h
def cizgiler(ana, w, satir, z0, ara, m, y=-0.03, x0=None, kal=0.05, tohum=1):
    L = []
    for i in range(satir):
        u = w*(0.95 if i % 3 == 0 else 0.72 if i % 3 == 1 else 0.86)*(1-0.12*((i*tohum) % 2)); x = (-w/2 if x0 is None else x0)
        L.append(dik(levha(f"cz{len(bpy.data.objects)}", u, kal, 0.02, kal*0.45, (x+u/2, y, z0-i*ara), m, 0.003), ana))
    return L
def sayfa(w, h, renk, sahte=False):
    """tarayıcı penceresi: üstte adres çubuğu + kilit, altta soyut sayfa"""
    k = bos(); dik(levha(f"sg{len(bpy.data.objects)}", w, h, 0.09, 0.10, (0, 0, 0), BEYAZ, 0.015), k)
    dik(levha(f"su{len(bpy.data.objects)}", w-0.02, 0.30, 0.02, 0.09, (0, -0.045, h/2-0.17), ACIKG, 0.004), k)
    dik(levha(f"ab{len(bpy.data.objects)}", w-0.18, 0.19, 0.03, 0.09, (0, -0.06, h/2-0.17), BEYAZ, 0.005), k)
    q, _ = kilit(0.18); q.parent = k; q.location = (-w/2+0.20, -0.10, h/2-0.19)
    dik(levha(f"ad{len(bpy.data.objects)}", w*0.52, 0.055, 0.02, 0.025, (0.06, -0.085, h/2-0.17), GRI, 0.003), k)
    dik(levha(f"bn{len(bpy.data.objects)}", w-0.18, 0.44, 0.03, 0.05, (0, -0.055, h/2-0.62), renk, 0.006), k)
    dik(silindir(f"lg{len(bpy.data.objects)}", 0.12, 0.03, (-w/2+0.28, -0.08, h/2-0.62), BEYAZ, 40), k)
    cizgiler(k, w-0.24, 4, h/2-1.02, 0.13, ACIKG, -0.055); dik(levha(f"dg{len(bpy.data.objects)}", w*0.5, 0.17, 0.04, 0.07, (0, -0.06, -h/2+0.20), renk, 0.008), k)
    return k
def mercek(ana_konum):
    k = bos(ana_konum); s = simit("mr", 0.40, 0.045, (0, 0, 0), METAL, (math.pi/2, 0, 0)); s.parent = k
    c = dik(silindir("mrc", 0.385, 0.03, (0, 0, 0), CAM, 64), k); t = tel("sap", [(0.30, 0, 0.30), (0.78, 0, 0.78)], 0.062, BAKALIT, ana=k); return k, s
def kisi(konum, m, s=1.0):
    k = bos(konum); k.scale = (s, s, s); b = tor(f"gv{len(bpy.data.objects)}", [(0.0, 0.0), (0.30, 0.0), (0.31, 0.05), (0.25, 0.16), (0.15, 0.46), (0.11, 0.56), (0.0, 0.58)], m, 64); b.parent = k
    kf_ = kure(f"kf{len(bpy.data.objects)}", 0.19, (0, 0, 0.72), m, 48); kf_.parent = k; return k
if KARE == "kilit":
    K = bos((0, 0.15, 1.55)); K.rotation_euler = (math.radians(-6), 0, 0)
    p = dik(levha("pen", 2.15, 2.5, 0.12, 0.14, (0, 0.10, 0), BEYAZ, 0.02), K); dik(levha("ust", 2.10, 0.74, 0.03, 0.13, (0, 0.035, 0.85), ACIKG, 0.006), K)
    dik(levha("cubuk", 1.92, 0.50, 0.06, 0.24, (0, 0.0, 0.80), BEYAZ, 0.012), K)
    for i in range(3): dik(silindir(f"nk{i}", 0.035, 0.03, (-0.90+i*0.11, 0.015, 1.14), (KIRM, TUR, YESIL)[i], 24), K)
    q, hq = kilit(0.52); q.parent = K; HRF = []
    x = -0.38
    for i, w in enumerate((0.20, 0.34, 0.16, 0.42)):
        o = dik(levha(f"hr{i}", w, 0.12, 0.03, 0.05, (x+w/2, -0.045, 0.80), GRI, 0.004), K); HRF.append(o); x += w+0.05
    dik(levha("afis", 1.86, 0.72, 0.05, 0.07, (0, 0.03, 0.02), MAVI, 0.01), K); cizgiler(K, 1.8, 4, -0.52, 0.17, ACIKG, 0.03, kal=0.075)
    def h(t):
        e = ease((t-0.1)/0.9); b = 0.10*math.sin((t-1.0)*9)*math.exp(-4*(t-1.0)) if t > 1.0 else 0
        z = 0.76; y = -0.16-0.95*(1-ease((t-2.0)/1.0)); q.location = (-0.68*ease((t-2.0)/1.0), y, z-0.55*(1-ease((t-2.0)/1.0))+0.9*(1-e))
        s = 0.52+0.85*(1-ease((t-2.0)/1.0)); q.scale = (s, s, s); hq.location.z = 0.15*(1-ease((t-1.15)/0.25)); q.rotation_euler = (0, b, 0.55*math.sin(t*0.9)*(1-ease((t-2.0)/1.0))+0.22*math.sin((t-3)*1.6)*ease((t-3)/1))
        gl = 1+0.10*max(0, math.sin((t-3.4)*3.2)) if t > 3.4 else 1; q.scale = (s*gl, s*gl, s*gl)
    HAREKET.append(h); IS0 = (0, 0, 1.55)
elif KARE in ("acik", "kapali"):
    # ağ cihazları arasında akan bant: açık kart okunur, kilitli kasa okunmaz
    kutu("bant", (5.4, 0.62, 0.10), (0, 0, 0.74), GOVDE, pah=0.03); kutu("bantk", (5.4, 0.66, 0.05), (0, 0, 0.66), METAL, pah=0.02)
    for x in (-1.35, 1.35): kutu("ayak", (0.16, 0.4, 0.66), (x, 0.05, 0.33), METAL, pah=0.02)
    LED = []
    for i, x in enumerate((-1.02, 1.02)):        # iki geçiş cihazı (kapılı kutu)
        for sg in (-1, 1): kutu("yan", (0.50, 0.12, 0.86), (x, sg*0.42, 1.18), GOVDE, pah=0.03)
        kutu("cati", (0.54, 0.98, 0.30), (x, 0, 1.70), GOVDE, pah=0.05)
        for j in range(4): LED.append((kure(f"ld{i}{j}", 0.028, (x-0.15+j*0.10, -0.50, 1.70), YES if j % 2 else ISIK), i, j))
        for j in (-1, 1): tel("ant", [(x+j*0.17, 0.2, 1.8), (x+j*0.24, 0.2, 2.28)], 0.016, BAKALIT)
    MK, MS = mercek((0, -0.62, 1.22)); G = kisi((0.0, 0.95, 0.70), mat("golge", (0.03, 0.035, 0.05), 0.0, 0.5), 1.75)
    GZ = [kure("gz", 0.045, (sg*0.11, 0.70, 2.0), ISIK) for sg in (-1, 1)]
    L = []
    for i in range(5):
        k = bos()
        if KARE == "acik":
            dik(levha(f"krt{i}", 0.62, 0.44, 0.035, 0.04, (0, 0, 0), KAGIT, 0.005), k); cizgiler(k, 0.50, 3, 0.10, 0.10, MAVI if i % 2 else TUR, -0.024, kal=0.045, tohum=i+1)
        else:
            kutu(f"ks{i}", (0.62, 0.36, 0.44), (0, 0, 0), KBOX, pah=0.035).parent = k
            for sx in (-0.24, 0.24): kutu(f"kb{i}", (0.05, 0.38, 0.46), (sx, 0, 0), METAL, pah=0.01).parent = k
            q, _ = kilit(0.34); q.parent = k; q.location = (0, -0.22, -0.03)
        L.append(k)
    AR = 1.5
    def h(t):
        # orta noktada kısa duraklama: kart merceğin altında durur
        s = t/2.6; n = math.floor(s); f = s-n; yol = (n+ease(f/0.62))*AR
        for i, k in enumerate(L): x = ((i*AR+yol+2.5*AR) % (5*AR))-2.5*AR; k.location = (x, -0.02, 1.03)
        dur = ease((f-0.60)/0.08)*(1-ease((f-0.95)/0.05)); MK.location = (0.0, -0.62-0.05*dur, 1.24+0.55*(1-dur)*0.55)
        for o, i, j in LED: g = 1 if math.sin(t*9+i*2+j*1.7) > -0.2 else 0.45; o.scale = (g, g, g)
        for sg, o in zip((-1, 1), GZ): o.location = (sg*0.11+0.03*math.sin(t*1.3), 0.64, 1.98-0.015*dur); o.scale = (1, 1, 0.12) if (t % 2.6) < 0.14 else (1, 1, 1 if KARE == "acik" else 0.5)
        G.rotation_euler = (0.10*dur, 0, 0)
        if KARE == "kapali": MK.rotation_euler = (0, 0.10*math.sin(t*7)*dur, 0)
    HAREKET.append(h); IS0 = (0, 0, 1.4)
elif KARE == "sertifika":
    S = kutu("snc", (0.86, 0.62, 1.72), (-0.62, 0.42, 0.87), GOVDE, pah=0.05); LED = []
    for i in range(6):
        kutu(f"rf{i}", (0.72, 0.03, 0.20), (-0.62, 0.10, 0.27+i*0.255), KBOX, pah=0.012)
        for j in range(3): LED.append((kure(f"l{i}{j}", 0.022, (-0.40+j*0.07, 0.075, 0.27+i*0.255), YES if (i+j) % 3 else ISIK), i*3+j))
    P = bos((0.38, -0.30, 1.52)); dik(levha("cer", 1.22, 1.58, 0.05, 0.06, (0, 0.03, 0), ALTIN, 0.012), P); dik(levha("kag", 1.08, 1.44, 0.03, 0.03, (0, -0.005, 0), KAGIT, 0.004), P)
    q, _ = kilit(0.46); q.parent = P; q.location = (0, -0.07, 0.40); cizgiler(P, 0.86, 3, 0.02, 0.13, GRI, -0.025, kal=0.05); AD_ = dik(levha("adr", 0.90, 0.17, 0.03, 0.07, (0, -0.03, 0.02), MAVI, 0.005), P)
    MH = bos((0.22, -0.05, -0.50)); MH.parent = P; dik(silindir("muh", 0.17, 0.04, (0, 0, 0), KIRM, 48, 0.01), MH)
    for i in range(18): a = 2*math.pi*i/18; o = kure(f"mk{i}", 0.032, (0.165*math.cos(a), 0, 0.165*math.sin(a)), KIRM, 16); o.parent = MH
    t1 = tel("tik", [(-0.075, -0.035, 0.0), (-0.02, -0.035, -0.06), (0.085, -0.035, 0.065)], 0.018, BEYAZ, ana=MH)
    ST = bos(); ST.parent = P; dik(silindir("st1", 0.20, 0.12, (0, 0, 0), BAKALIT, 48, 0.02), ST); dik(silindir("st2", 0.06, 0.42, (0, -0.26, 0), PIRINC, 32, 0.01), ST); kure("st3", 0.12, (0, -0.5, 0), BAKALIT, 32).parent = ST
    G = kisi((1.02, 0.55, 0.0), mat("golge", (0.03, 0.035, 0.05), 0.0, 0.5), 1.35); SR = yazi("?", 0.62, (0, 0, 0), TUR, None, 0.05)
    def h(t):
        for o, i in LED: g = 1 if math.sin(t*(5+i % 4)+i*1.9) > -0.1 else 0.5; o.scale = (g, g, g)
        e = ease((t-0.2)/1.1); P.location = (0.38+0.12*(1-e)-0.26*ease((t-6.6)/1.2), -0.30, 1.52-1.7*(1-e)); P.rotation_euler = (math.radians(-4), 0, -0.10+0.05*math.sin(t*0.8)); s = e if e > 0.001 else 0.001; P.scale = (s, s, s)
        y = 1.3*(1-ease((t-2.4)/0.45))+1.5*ease((t-3.2)/0.6); ST.location = (0.22, -0.12-y, -0.50+0.5*ease((t-3.2)/0.7)); ST.scale = (1, 1, 1) if 1.7 < t < 3.9 else (0.001,)*3
        m_ = 1 if t > 2.85 else 0.001; MH.scale = (m_, m_, m_)
        v = ease((t-3.8)/0.5); AD_.scale = (1+0.10*v*abs(math.sin((t-3.8)*3))*(1 if t < 6 else 0),)*3
        g = ease((t-6.8)/0.9); G.location = (0.96+1.0*(1-g), 0.10, 0.0); p = pop(t, 7.8, 0.6); SR.scale = (p, p, p); SR.location = (1.06, -0.50, 1.62+0.03*math.sin(t*3))
    HAREKET.append(h); IS0 = (0, 0, 1.4)
elif KARE == "sahte":
    A_ = bos((-0.60, 0, 1.55)); B_ = bos((0.60, 0, 1.55)); a_ = sayfa(1.10, 1.95, MAVI); a_.parent = A_; b_ = sayfa(1.10, 1.95, MAVI); b_.parent = B_
    # sahte sayfanın arkası: kırmızı pano + maske; tepesinde olta
    dik(levha("ark", 1.10, 1.95, 0.05, 0.10, (0, 0.075, 0), KIRM, 0.015), B_)
    M_ = bos((0, 0.13, 0.10)); M_.parent = B_; ms = kure("ms", 0.36, (0, 0, 0), BAKALIT, 48); ms.scale = (1.0, 0.22, 0.62); ms.parent = M_
    for sg in (-1, 1): g = kure("mg", 0.10, (sg*0.14, 0.075, 0.03), BEYAZ, 32); g.scale = (1.0, 0.3, 0.6); g.parent = M_
    O_ = tel("olta", [(0, 0, 3.6), (0, 0, 0.42)]+[(0.17-0.17*math.cos(a), 0, 0.42-0.0-0.20*math.sin(a)) for a in [math.pi*i/14 for i in range(15)]]+[(0.34, 0, 0.52)], 0.022, CELIK_PARLAK)
    HL = [simit("kh", 0.17, 0.016, (0, 0, 0), ISIK, (math.pi/2, 0, 0)) for _ in (0, 1)]
    def h(t):
        ea = ease((t-0.1)/0.8); eb = ease((t-0.7)/0.9); A_.location = (-0.60, 0, 1.45-0.0+0.02*math.sin(t*1.4)); A_.scale = (max(0.001, ea),)*3
        d = math.pi*ease((t-5.6)/1.3); sal = 0.05*math.sin(t*1.9)
        B_.location = (0.60, -0.15*math.sin(d), 1.45+3.0*(1-eb)); B_.rotation_euler = (0, sal*0.6, sal+d)
        O_.location = (0.44, -0.10, 2.06+3.0*(1-eb)); O_.rotation_euler = (0, 0, sal)
        for i, o in enumerate(HL):
            v = pop(t, 3.0+0.35*i, 0.5); n = (1+0.12*math.sin(t*5))*v*(1 if t < 5.5 else max(0.001, 1-ease((t-5.5)/0.3))); o.scale = (n, n, n); o.location = ((-0.60, 0.60)[i]-0.35+(-0.0), -0.16, 1.45+0.975-0.17)
    HAREKET.append(h); IS0 = (0, 0, 1.45)
elif KARE == "harf":
    # aynı görünen iki adres: tek harf farklı (O yerine 0)
    U_, V_ = "KOZMOS", "KOZM0S"; R_ = []
    for r, (S_, z) in enumerate(((U_, 1.95), (V_, 1.22))):
        dik(levha(f"yuva{r}", 2.20, 0.52, 0.06, 0.14, (0, 0.12, z), ACIKG, 0.012))
        for i, c in enumerate(S_):
            k = bos((-0.86+i*0.344, 0, z)); g = dik(levha(f"hk{r}{i}", 0.31, 0.38, 0.13, 0.06, (0, 0, 0), BEYAZ, 0.012), k); yazi(c, 0.30, (0, -0.066, 0), SIYAH, k, 0.010); R_.append((k, g, r, i))
    q, _ = kilit(0.40); q.location = (-0.0, 0.05, 2.62); MK, MS = mercek((0, -0.55, 1.6)); MK.scale = (0.62,)*3
    BY = mat("tas_yes", (0.10, 0.62, 0.26), 0.0, 0.35, **{"Coat Weight": 0.4}); BK = mat("tas_kir", (0.85, 0.06, 0.04), 0.0, 0.35, **{"Coat Weight": 0.4, "Emission Color": (1.0, 0.05, 0.02, 1), "Emission Strength": 0.25})
    T0, AD = 2.2, 0.85
    def h(t):
        e = ease((t-0.9)/0.9); q.location = (0, 0.05-0.5*(1-e), 2.62-0.25*(1-e)); s = 0.62-0.22*e; q.scale = (s, s, s); q.rotation_euler = (0, 0, 0.5*math.sin(t*1.2)*(1-0.6*e))
        u = (t-T0)/AD; i = max(0, min(5, math.floor(u))); f = u-i; xi = -0.86+0.344*(i+(ease((f-0.65)/0.35) if i < 4 else 0)) if u > 0 else -0.86-1.2*(1-ease((t-1.3)/0.9)); xi = min(xi, -0.86+0.344*4)
        ust_ = ease((f*2) % 1 if False else 0.5-0.5*math.cos(2*math.pi*max(0, u))) if u < 4.6 else 1
        son_ = ease((t-(T0+AD*5.1))/0.7); MK.location = (xi-0.10*son_, -0.42, 1.95-0.73*ust_-0.62*son_)
        for k, g, r, j in R_:
            ok = t > T0+AD*(j+0.62); m_ = BEYAZ
            if ok: m_ = BK if (j == 4 and r == 1) else (BEYAZ if j == 4 or (j == 5) else BY)
            if j == 5: m_ = BEYAZ
            g.data.materials[0] = m_; b = 0.0
            if j == 4 and r == 1 and ok: a = t-(T0+AD*4.62); k.rotation_euler = (0, 0.22*math.sin(a*14)*math.exp(-1.6*a), 0); b = 0.16*ease(a/0.4); sc_ = 1+0.22*ease(a/0.4); k.scale = (sc_, sc_, sc_)
            else: k.rotation_euler = (0, 0, 0); k.scale = (1, 1, 1)
            k.location.y = -b
    HAREKET.append(h); IS0 = (0, 0, 1.6)
def hareket(scene, *a):
    for h in HAREKET: h((scene.frame_current-1)/24.0)
dunya("studio.exr" if os.path.exists(HDRI+"studio.exr") else "interior.exr", 0.42, 0.8)
sc.view_settings.exposure = -0.6
X, Y, Z = IS0
alan_isik((X-3.2, Y-4.2, Z+3.2), IS0, 240, 2.4); alan_isik((X+3.8, Y-2.8, Z+1.4), IS0, 130, 2.0, (1.0, 0.92, 0.85)); alan_isik((X+0.5, Y+2.6, Z+3.6), IS0, 150, 2.0, (0.85, 0.92, 1.0))
KAMERA = {
    "kilit": ((0.9, -5.4, 2.2), (0, 0, 1.45), 42, None), "acik": ((0.9, -5.2, 2.5), (0, 0, 1.15), 42, None), "kapali": ((-0.9, -5.2, 2.5), (0, 0, 1.15), 42, None),
    "sertifika": ((0.5, -5.4, 2.1), (0.1, 0, 1.2), 42, None), "sahte": ((0.4, -5.6, 1.9), (0, 0, 1.35), 42, None), "harf": ((0.4, -5.3, 2.1), (0, 0, 1.5), 42, None),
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
