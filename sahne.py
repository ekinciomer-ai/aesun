"""Kozmos Lab - Dokunmatik ekran ve eldiven: tamamen kodla (Blender/Cycles) gercekci 3D sahne.
Kullanim: python3 sahne.py <kare: eldiven|izgara|parmak|olcum|yun|iplik> <cikti.png> [olcek=1.0] [ornek=128]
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
# ======================= BEN ROBOT DEĞİLİM KUTUSU =======================
# Kareler: tik | sinav | el | iz | puan | sahte
SARI = mat("sari", (0.95, 0.62, 0.05), 0.0, 0.3, **{"Coat Weight": 0.5}); TURN = TAS[1]; TURK = TAS[2]; KURAB = mat("kurabiye", (0.62, 0.34, 0.12), 0.0, 0.7); CIKO = mat("cikolata", (0.09, 0.035, 0.015), 0.0, 0.4)
YP = isikli("yp", (0.05, 0.55, 0.16), 0.9); MP = isikli("mp", (0.02, 0.30, 0.95), 0.9); TP = isikli("tp", (0.95, 0.28, 0.03), 0.9); KP = isikli("kp", (0.90, 0.03, 0.02), 0.7)
TEN = mat("ten", (0.80, 0.50, 0.33), 0.0, 0.5); GECE = mat("gece", (0.03, 0.05, 0.10), 0.0, 0.35, **{"Coat Weight": 0.4})
def ad(o): return f"{o}{len(bpy.data.objects)}"
def sekil(P, t, m, ana=None, konum=(0, 0, 0), pah=0.012):
    """(x, z) çokgenini y ekseninde kalınlaştırır; yüzü -y"""
    me = bpy.data.meshes.new("sk"); bm = bmesh.new(); f = bm.faces.new([bm.verts.new((x, -t/2, z)) for x, z in P])
    e = bmesh.ops.extrude_face_region(bm, geom=[f]); bmesh.ops.translate(bm, vec=(0, t, 0), verts=[v for v in e["geom"] if isinstance(v, bmesh.types.BMVert)])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(ad("sk"), me); sc.collection.objects.link(o); o.data.materials.append(m); o.parent = ana; o.location = konum
    b = o.modifiers.new("pah", "BEVEL"); b.width = pah; b.segments = 3; b.limit_method = "ANGLE"; return o
def imlec(s=1.0, m=None):
    """fare imleci; kökü ok ucunda"""
    k = bos(); k.scale = (s, s, s); P = [(0, 0), (0, -0.62), (0.15, -0.49), (0.25, -0.72), (0.35, -0.68), (0.25, -0.45), (0.44, -0.43)]
    sekil([(x*1.0, z*1.0) for x, z in P], 0.09, m or GECE, k); c = (0.15, -0.38)
    sekil([(c[0]+(x-c[0])*1.16, c[1]+(z-c[1])*1.13) for x, z in P], 0.06, BEYAZ, k, (0, 0.03, 0)); return k
def onay(ana, konum, s=1.0, m=None, kal=0.045):
    t = tel(ad("tk"), [(-0.16*s, 0, 0.0), (-0.04*s, 0, -0.13*s), (0.20*s, 0, 0.17*s)], kal*s, m or YP, ana=ana, konum=konum); t.data.bevel_resolution = 6; t.data.use_fill_caps = True; return t
def robot(s=1.0, m=None):
    """k: kök (ayak), kf: kafa, kol: sağ/sol kol, gz: gözler"""
    k = bos(); k.scale = (s, s, s); g = m or TURN
    kutu(ad("rg"), (0.66, 0.44, 0.62), (0, 0, 0.55), g, pah=0.10).parent = k; kutu(ad("rp"), (0.40, 0.05, 0.28), (0, -0.22, 0.57), BEYAZ, pah=0.02).parent = k
    for i, mm in enumerate((KP, YP, MP)): dik(silindir(ad("rd"), 0.035, 0.03, (-0.10+i*0.10, -0.255, 0.60), mm, 24), k)
    for sx in (-1, 1): silindir(ad("ra"), 0.085, 0.22, (sx*0.17, 0, 0.15), METAL, 24).parent = k; kutu(ad("rk"), (0.24, 0.34, 0.12), (sx*0.17, -0.04, 0.05), GOVDE, pah=0.04).parent = k
    kf = bos((0, 0, 0.98)); kf.parent = k; silindir(ad("by"), 0.09, 0.14, (0, 0, -0.06), METAL, 24).parent = kf
    kutu(ad("kf"), (0.76, 0.52, 0.50), (0, 0, 0.26), g, pah=0.12).parent = kf; kutu(ad("yz"), (0.60, 0.05, 0.32), (0, -0.26, 0.26), GECE, pah=0.02).parent = kf; gz = []
    for sx in (-1, 1): o = kure(ad("gz"), 0.068, (sx*0.14, -0.295, 0.29), ISIK, 24); o.parent = kf; gz.append(o); dik(silindir(ad("kl"), 0.09, 0.1, (sx*0.41, 0, 0.26), METAL, 24), kf).rotation_euler = (0, math.pi/2, 0)
    tel(ad("an"), [(0, 0, 0.5), (0, 0, 0.70)], 0.018, METAL, ana=kf); kure(ad("at"), 0.06, (0, 0, 0.74), KP, 24).parent = kf; kol = []
    for sx in (-1, 1):
        a = bos((sx*0.40, 0, 0.76)); a.parent = k; kure(ad("om"), 0.10, (0, 0, 0), METAL, 24).parent = a; tel(ad("kl"), [(0, 0, 0), (sx*0.06, 0, -0.42)], 0.055, METAL, ana=a); kure(ad("el"), 0.10, (sx*0.06, 0, -0.46), GOVDE, 24).parent = a; kol.append(a)
    return k, kf, kol, gz
def kutucuk(w=1.9, h=0.62, kirmizi=False):
    """'ben robot değilim' kutusu: solda boş kare, ortada soyut yazı, sağda küçük robot amblemi; kr: karenin yerel konumu"""
    k = bos(); dik(levha(ad("kc"), w, h, 0.10, 0.06, (0, 0, 0), KIRM if kirmizi else BEYAZ, 0.012), k); dik(levha(ad("kc2"), w-0.05, h-0.05, 0.03, 0.05, (0, -0.05, 0), BEYAZ, 0.005), k)
    x = -w/2+h*0.5; dik(levha(ad("kr"), h*0.56, h*0.56, 0.05, 0.05, (x, -0.075, 0), KIRM if kirmizi else GRI, 0.008), k); dik(levha(ad("kr2"), h*0.46, h*0.46, 0.05, 0.04, (x, -0.085, 0), BEYAZ, 0.006), k)
    for i, u in enumerate((0.40, 0.30)): dik(levha(ad("yz"), w*u, 0.075, 0.02, 0.035, (x+h*0.45+w*u/2, -0.075, 0.075-i*0.15), GRI, 0.003), k)
    a = bos((w/2-0.24, -0.09, 0.0)); a.parent = k; dik(levha(ad("am"), 0.24, 0.18, 0.04, 0.05, (0, 0, 0), KIRM if kirmizi else MAVI, 0.008), a)
    for sx in (-1, 1): dik(silindir(ad("ag"), 0.026, 0.03, (sx*0.05, -0.03, 0.01), BEYAZ, 20), a)
    tel(ad("aa"), [(0, 0, 0.09), (0, 0, 0.16)], 0.012, KIRM if kirmizi else MAVI, ana=a); return k, (x, -0.12, 0)
def pencere(w, h, renk=None, y=0.0):
    """boş tarayıcı penceresi"""
    k = bos(); dik(levha(ad("pn"), w, h, 0.10, 0.10, (0, 0, 0), BEYAZ, 0.015), k); dik(levha(ad("pu"), w-0.02, 0.28, 0.03, 0.09, (0, -0.045, h/2-0.16), renk or MAVI, 0.005), k)
    for i in range(3): dik(silindir(ad("pd"), 0.045, 0.03, (-w/2+0.17+i*0.14, -0.07, h/2-0.16), (KIRM, SARI, YESIL)[i], 24), k)
    dik(levha(ad("pa"), w*0.55, 0.13, 0.02, 0.06, (0.15, -0.065, h/2-0.16), BEYAZ, 0.004), k); return k
def boncuk(P, m, r=0.030, n=None, ana=None):
    """yol boyunca boncuk dizisi"""
    n = n or int(sum(math.dist(a, b) for a, b in zip(P, P[1:]))/0.105); L = []
    for i in range(n): x, z = nokta(P, i/n*0.999); o = kure(ad("bn"), r, (x, 0, z), m, 16); o.parent = ana; L.append(o)
    return L
def akis(L, u):
    """u oranına kadar olan boncuklar görünür"""
    for i, o in enumerate(L): s = min(max((u*len(L)-i)/1.5, 0.001), 1.0); o.scale = (s, s, s)
def kurabiye(ana, konum, r=0.2, tohum=1):
    k = bos(konum); k.parent = ana; dik(silindir(ad("kb"), r, 0.09, (0, 0, 0), KURAB, 40, 0.03), k)
    for i in range(7): a = i*2.4+tohum; d = r*(0.18+0.62*((i*0.37+tohum*0.21) % 1)); kure(ad("ck"), r*0.15, (d*math.cos(a), -0.05, d*math.sin(a)), CIKO, 14).parent = k
    return k
def insan_yolu(x0, z0, x1, z1, gen=0.22):
    P = []
    for i in range(61):
        u = i/60; q = math.sin(math.pi*u); P.append((x0+(x1-x0)*u+0.05*math.sin(u*17)*q, z0+(z1-z0)*u+gen*math.sin(u*math.pi*1.25)*1.0*q+0.045*math.sin(u*31)*q))
    return P
def goz_kirp(gz, t, a=2.7):
    for o in gz: o.scale = (1, 1, 0.12) if (t % a) < 0.13 else (1, 1, 1)
# ======================= DOKUNMATİK EKRAN VE ELDİVEN =======================
# Kareler: eldiven | izgara | parmak | olcum | yun | iplik
from mathutils import Matrix
TENE = mat("tene", (0.78, 0.47, 0.32), 0.0, 0.48, **{"Subsurface Weight": 0.25, "Subsurface Scale": 0.08}); TIRNAK = mat("tirnak", (0.90, 0.66, 0.58), 0.0, 0.22)
GUMUS = mat("gumus", (0.80, 0.83, 0.88), 0.95, 0.30); TELM = isikli("telm", (0.95, 0.55, 0.08), 0.25); BD = isikli("bd", (0.05, 0.42, 1.0), 2.2); TD = isikli("td", (1.0, 0.35, 0.04), 2.2)
CAM2 = mat("cam2", (0.75, 0.90, 1.0), 0.0, 0.05, **{"Alpha": 0.20, "Coat Weight": 1.0})
def yun_mat(ad_, renk):
    """örgü görünümü: iki yönlü dalga kabartması"""
    m = mat(ad_, renk, 0.0, 0.95); nt = m.node_tree; b = nt.nodes["Principled BSDF"]; tc = nt.nodes.new("ShaderNodeTexCoord"); L = nt.links.new
    w = [nt.nodes.new("ShaderNodeTexWave") for _ in range(2)]
    for q, d, s in zip(w, ("X", "Y"), (5.2, 6.5)): q.bands_direction = d; q.inputs["Scale"].default_value = s; q.inputs["Distortion"].default_value = 0.6; L(tc.outputs["Object"], q.inputs["Vector"])
    mu = nt.nodes.new("ShaderNodeMath"); mu.operation = "MULTIPLY"; L(w[0].outputs["Fac"], mu.inputs[0]); L(w[1].outputs["Fac"], mu.inputs[1]); bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.9; bp.inputs["Distance"].default_value = 0.05
    L(mu.outputs[0], bp.inputs["Height"]); L(bp.outputs["Normal"], b.inputs["Normal"]); mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.inputs[6].default_value = (*[c*0.45 for c in renk], 1); mx.inputs[7].default_value = (*renk, 1); L(mu.outputs[0], mx.inputs[0]); L(mx.outputs[2], b.inputs["Base Color"]); return m
YUN = yun_mat("yun", (0.72, 0.06, 0.05)); YUN2 = yun_mat("yun2", (0.10, 0.20, 0.42)); KOL = mat("kol", (0.07, 0.11, 0.20), 0.0, 0.85)
def organik(parcalar, m, vox=0.028):
    """(nokta, yarıçap) zincirlerini küre dizisiyle doldurup tek yumuşak gövdeye kaynaştırır"""
    me = bpy.data.meshes.new("og"); bm = bmesh.new()
    for z in parcalar:
        for (a, ra), (b, rb) in zip(z, z[1:]):
            n = max(2, int(math.dist(a, b)/(min(ra, rb)*0.35)))
            for i in range(n+1):
                u = i/n; c = Vector(a).lerp(Vector(b), u); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=ra+(rb-ra)*u, matrix=Matrix.Translation(c))
    bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(ad("og"), me); sc.collection.objects.link(o); o.data.materials.append(m)
    r = o.modifiers.new("r", "REMESH"); r.mode = "VOXEL"; r.voxel_size = vox; r.use_smooth_shade = True; s = o.modifiers.new("s", "SMOOTH"); s.factor = 0.5; s.iterations = 7
    return o
def el_(tur="ten", s=1.0):
    """işaret parmağı uzanmış sağ el; kök = parmak ucu, +x = bileğe doğru, +z = elin sırtı"""
    k = bos(); k.scale = (s, s, s); e = 0.0 if tur == "ten" else 0.045; m = {"ten": TENE, "yun": YUN, "iplik": YUN2}[tur]; d = 0.10
    P = [[((d, 0, 0), .100+e), ((.34, 0, .05), .112+e), ((.74, 0, .09), .128+e), ((1.22, .02, .02), .165+e)]]
    for i in range(1, 4): y = .25*i; P.append([((1.24, y, .02), .158+e), ((.84+.05*i, y, -.02), .128+e), ((.80+.05*i, y, -.34), .118+e), ((1.12, y, -.44), .115+e)])
    for y in (.06, .28, .50, .70): P.append([((1.22, y, 0), .18+e), ((2.05, .18+y*.5, -.02), .24+e)])
    P.append([((1.95, .10, -.10), .20+e), ((1.50, -.16, -.24), .155+e), ((1.10, -.10, -.36), .125+e), ((.88, .05, -.40), .11+e)])
    P.append([((2.0, .36, -.02), .26+e), ((2.75, .36, -.03), .25+e)])
    organik(P, m).parent = k
    if tur == "ten": t = kure(ad("tr"), 0.075, (.085, 0, .072), TIRNAK, 24); t.scale = (1.15, .95, .42); t.parent = k
    else:
        for i in range(3): c = simit(ad("mn"), .295, .075, (2.50+i*.12, .36, -.03), m, (0, math.pi/2, 0)); c.parent = k
    if tur == "iplik": u = organik([[((d-.004, 0, 0), .156), ((.46, 0, .060), .172)]], GUMUS, 0.02); u.parent = k
    q = silindir(ad("kl"), .37, 2.4, (3.95, .36, -.03), KOL, 48, 0.05); q.rotation_euler = (0, math.pi/2, 0); q.parent = k; return k
def yonel(k, X, Z):
    X = Vector(X).normalized(); Z = (Vector(Z)-X*Vector(Z).dot(X)).normalized(); Y = Z.cross(X); k.rotation_euler = Matrix((X, Y, Z)).transposed().to_euler()
def telefon(w=1.72, h=3.35):
    """yüzü -y'ye bakan telefon; ekran y=-0.10; simgelerin listesi"""
    k = bos(); dik(levha("tg", w, h, 0.17, 0.20, (0, 0, 0), GOVDE, 0.035), k); dik(levha("te", w-0.10, h-0.10, 0.02, 0.16, (0, -0.088, 0), EKRAN, 0.003), k); dik(levha("tc", 0.34, 0.085, 0.02, 0.04, (0, -0.10, h/2-0.16), SIYAH, 0.003), k); S = []
    R = [MP, TP, YP, SARI, TAS[4], TURK, KP, MAVI, SARI, YP, TP, MP]
    for i in range(12):
        q = bos(((i % 3-1)*0.50, -0.105, 0.98-(i//3)*0.56)); q.parent = k; dik(levha(ad("sm"), 0.36, 0.36, 0.05, 0.10, (0, 0, 0), R[i], 0.012), q)
        if i % 4 == 0: dik(silindir(ad("sb"), 0.085, 0.03, (0, -0.03, 0), BEYAZ, 32), q)
        elif i % 4 == 1: sekil([(-0.07, -0.09), (-0.07, 0.09), (0.10, 0)], 0.03, BEYAZ, q, (0, -0.03, 0), 0.01)
        elif i % 4 == 2: dik(levha(ad("sc"), 0.20, 0.13, 0.03, 0.04, (0, -0.03, 0), BEYAZ, 0.006), q)
        else: [dik(levha(ad("sd"), 0.19, 0.035, 0.03, 0.015, (0, -0.03, 0.055-j*0.055), BEYAZ, 0.004), q) for j in range(3)]
        S.append(q)
    return k, S
def kart_ac(ana, konum):
    """dokununca büyüyen uygulama ekranı"""
    k = bos(konum); k.parent = ana; dik(levha(ad("ka"), 1.60, 3.20, 0.03, 0.15, (0, 0, 0), BEYAZ, 0.004), k); dik(levha(ad("kb"), 1.60, 0.62, 0.03, 0.12, (0, -0.012, 1.28), YP, 0.004), k); dik(levha(ad("kr"), 1.30, 1.05, 0.03, 0.08, (0, -0.02, 0.35), MP, 0.005), k); sekil([(-0.16, -0.20), (-0.16, 0.20), (0.22, 0)], 0.04, BEYAZ, k, (0, -0.05, 0.35), 0.02); cizgiler(k, 1.30, 4, -0.45, 0.20, ACIKG, -0.025, kal=0.08); return k
def halka(ana, r=0.3, m=None): s = simit(ad("hl"), r, 0.022, (0, 0, 0), m or TD, (math.pi/2, 0, 0)); s.parent = ana; return s
def olc(o, s): s = max(s, 0.001); o.scale = (s, s, s)
def izgara_kur(nx, ny, a, z, ana=None, uzat=0.16):
    """yatay düzlemde çapraz tel ızgara; kesişimlerin listesi"""
    X = [(i-(nx-1)/2)*a for i in range(nx)]; Y = [(j-(ny-1)/2)*a for j in range(ny)]
    for x in X: tel(ad("ix"), [(x, Y[0]-uzat, z), (x, Y[-1]+uzat, z)], 0.016, TELM, ana=ana)
    for y in Y: tel(ad("iy"), [(X[0]-uzat, y, z-0.05), (X[-1]+uzat, y, z-0.05)], 0.016, TELM, ana=ana)
    return X, Y
def yatay(tur, hz=1.35):
    """yan yakın plan: cam, altında ızgara ve elektrik noktaları, üstten gelen parmak"""
    X, Y = izgara_kur(11, 7, 0.27, hz-0.20); levha("cam", 3.1, 2.0, 0.09, 0.10, (0, 0, hz), CAM2, 0.02); levha("alt", 3.1, 2.0, 0.10, 0.10, (0, 0, hz-0.42), GOVDE, 0.02)
    D = [(kure(ad("nk"), 0.045, (x, y, hz-0.19), BD, 14), x, y) for x in X for y in Y]; H = el_(tur, 1.45); yonel(H, (0.42, -0.10, 1.0), (-0.3, -1, 0.2)); return D, H, hz+0.05
if KARE in ("eldiven", "iplik"):
    T, S = telefon(); T.location = (-0.12, 0, 1.95); T.rotation_euler = (-0.20, 0, 0.16); HX, HZ = S[4].location.x, S[4].location.z
    Kk = kart_ac(T, (HX, -0.15, HZ)); R1 = halka(T); R1.location = (HX, -0.16, HZ); X_ = bos((-0.80, -0.55, 3.30)); dik(silindir("xd", 0.27, 0.08, (0, 0, 0), KIRM, 56, 0.015), X_)
    for sg in (-1, 1): tel("x", [(-0.11, -0.06, -0.11*sg), (0.11, -0.06, 0.11*sg)], 0.032, BEYAZ, ana=X_)
    O_ = bos((-0.80, -0.55, 3.30)); dik(silindir("od", 0.27, 0.08, (0, 0, 0), YESIL, 56, 0.015), O_); onay(O_, (-0.02, -0.07, 0), 0.95, BEYAZ)
    A = el_("yun" if KARE == "eldiven" else "iplik"); A.parent = T; yonel(A, (0.50, -0.62, -0.62), (-0.15, -0.8, 0.6)); B = el_("ten") if KARE == "eldiven" else None
    if B: B.parent = T; yonel(B, (0.50, -0.62, -0.62), (-0.15, -0.8, 0.6))
    def gel(k, t, a, c, dok):
        """a: geliş, dok: dokunma anları, c: gidiş"""
        g = 1-ease((t-a)/0.9)+ease((t-c)/0.8); y = -0.34
        for d in dok: y += 0.20*max(0, 1-abs(t-d)/0.24)
        k.location = (HX+1.6*g, y-0.5*g, HZ-2.6*g)
    def h(t):
        if KARE == "eldiven":
            gel(A, t, 0.1, 4.3, (1.5, 2.3, 3.1)); gel(B, t, 5.0, 99, (6.5,)); olc(X_, pop(t, 2.5)*(1-ease((t-4.6)/0.4))); olc(O_, pop(t, 7.0)); d = 6.55
            A.hide_render = t > 5.3; B.hide_render = t < 4.9
        else: gel(A, t, 0.2, 99, (2.6, 5.6)); olc(X_, 0); olc(O_, pop(t, 6.2)); d = 5.65
        q = (t-d)/0.7; R1.scale = (max(0.001, 0.4+1.5*q),)*3 if 0 < q < 1 else (0.001,)*3; e = ease((t-d-0.12)/0.6); olc(Kk, e); Kk.location = (HX*(1-e), -0.14, HZ*(1-e)); S[4].scale = (1-0.15*max(0, 1-abs(t-d)/0.2),)*3
        T.rotation_euler = (-0.20, 0, 0.16+0.03*math.sin(t*0.8))
elif KARE == "izgara":
    T, S = telefon(1.9, 3.5); T.location = (0, 0, 1.75); T.rotation_euler = (-0.35, 0, 0.42); C = bos(); C.parent = T; dik(levha("cm", 1.84, 3.44, 0.05, 0.19, (0, 0, 0), CAM2, 0.012), C); dik(simit("z", 0.001, 0.0005, (0, 0, 0), METAL), C)
    G = bos(); G.parent = T; GX = [(i-3)*0.26 for i in range(7)]; GZ = [(j-6)*0.26 for j in range(13)]; DK = []
    for x in GX: tel(ad("gx"), [(x, 0, GZ[0]-0.06), (x, 0, GZ[-1]+0.06)], 0.013, TELM, ana=G)
    for z in GZ: tel(ad("gz"), [(GX[0]-0.06, 0.05, z), (GX[-1]+0.06, 0.05, z)], 0.013, TELM, ana=G)
    for i, x in enumerate(GX): DK += [(kure(ad("nk"), 0.034, (x, -0.01, 0), BD, 12), 0, x, j/3+i*0.13) for j in range(3)]
    for i, z in enumerate(GZ): DK += [(kure(ad("nk"), 0.034, (0, 0.04, z), BD, 12), 1, z, j/2+i*0.21) for j in range(2)]
    for o, *_ in DK: o.parent = G
    B = el_("ten"); B.parent = T; yonel(B, (0.50, -0.62, -0.62), (-0.15, -0.8, 0.6))
    def h(t):
        g = 1-ease(t/0.8)+ease((t-2.6)/0.8); y = -0.34+0.20*max(0, 1-abs(t-1.5)/0.5); B.location = (0.1+1.7*g, y-0.4*g, 0.1-2.6*g); B.hide_render = t > 3.6
        a = ease((t-3.2)/1.3); b = ease((t-4.0)/1.3); C.location = (0, -0.12-1.25*a, 0.10*a); G.location = (0, -0.11-0.55*b, 0); G.scale = (1, 1, 1) if t > 3.2 else (0.001,)*3
        v = ease((t-5.6)/0.6)
        for o, yon, c, f in DK:
            u = (f+t*0.28) % 1.0; L = GX if yon else GZ; p = L[0]+(L[-1]-L[0])*u; o.location = (p, 0.04, c) if yon else (c, -0.01, p); olc(o, v)
        for q in S: olc(q, 1-0.999*ease((t-3.0)/0.5))
        T.rotation_euler = (-0.35, 0, 0.42-0.10*ease(t/9))
elif KARE in ("parmak", "yun"):
    D, H, HY = yatay("ten" if KARE == "parmak" else "yun"); X_ = bos((-0.80, -0.9, 2.95)); dik(silindir("xd", 0.28, 0.08, (0, 0, 0), KIRM, 56, 0.015), X_)
    for sg in (-1, 1): tel("x", [(-0.11, -0.06, -0.11*sg), (0.11, -0.06, 0.11*sg)], 0.032, BEYAZ, ana=X_)
    [o.data.materials.append(TD) for o, *_ in D]; R1 = [simit(ad("rl"), 0.34, 0.018, (0, 0, 1.43), TD) for _ in range(2)]; UC = [kure(ad("uc"), 0.045, (0, 0, 0), BD, 14) for _ in range(16)]
    def h(t):
        ten = KARE == "parmak"; g = 1-ease((t-0.6)/1.4)
        if not ten: g += 0.10*max(0, math.sin((t-2.6)*3.2)) if 2.6 < t < 5.5 else 0
        H.location = (0, 0, HY+1.5*g+(0.0 if ten else 0.0)); c = ease((t-2.6)/1.6) if ten else 0
        for i, (o, x, y) in enumerate(D):
            d = math.hypot(x, y); w = math.exp(-(d/0.42)**2)*c; ti = 0.012*math.sin(t*5+i*1.7); o.location = (x*(1-0.45*w), y*(1-0.45*w), 1.16+ti+0.13*w); olc(o, 1+0.5*w)
            m = 1 if w > 0.25 else 0
            if o.data.polygons[0].material_index != m:
                for p in o.data.polygons: p.material_index = m
        for i, o in enumerate(UC):   # parmağa geçen elektrik
            u = ((t-3.0)*0.42+i/16) % 1.0; a = i*2.4; r = 0.30*(1-u)+0.05; vis = ten and t > 3.0; o.location = (r*math.cos(a), r*math.sin(a)-0.16*ease(u*3), 1.20+0.50*u); olc(o, (0.9*math.sin(math.pi*u)) if vis else 0)
        for i, o in enumerate(R1): q = ((t-2.2)*0.7+i*0.5) % 1.0; olc(o, 0.5+1.2*q if ten and t > 2.2 else 0)
        olc(X_, 0 if ten else pop(t, 5.9))
elif KARE == "olcum":
    levha("zm", 2.95, 3.6, 0.12, 0.14, (0, 0.2, 0.55), GOVDE, 0.03); NX, NY, a = 9, 11, 0.30; ST = []; BEY = [BD, TD]
    for i in range(NX):
        for j in range(NY):
            x, y = (i-4)*a, 0.2+(j-5)*a; o = kutu(ad("st"), (0.20, 0.20, 1.0), (0, 0, 0.5), MAVI, 0.03, 2); o.data.materials.append(TUR); c = kutu(ad("kp"), (0.205, 0.205, 0.03), (0, 0, 0), BD, 0.008, 2); c.data.materials.append(TD); ST.append((o, c, x, y))
            for v in o.data.vertices: v.co.z += 0.5
            o.location.z = 0
    TR = kutu("tr", (2.85, 0.05, 0.05), (0, 0, 1.38), YES, 0.01); H = el_("ten", 1.25); yonel(H, (0.35, -0.45, 1.0), (-0.3, -1, 0.1)); N_ = [(-0.60, 0.50), (0.60, -0.10), (0.0, 0.80)]
    def h(t):
        k = ease((t-3.6)/1.0); k2 = ease((t-6.2)/1.0); px = N_[0][0]+(N_[1][0]-N_[0][0])*k+(N_[2][0]-N_[1][0])*k2; py = N_[0][1]+(N_[1][1]-N_[0][1])*k+(N_[2][1]-N_[1][1])*k2; g = 1-ease((t-0.8)/1.0); kal = 0.25*(math.sin(math.pi*k)+math.sin(math.pi*k2))
        H.location = (px, py, 0.98+1.6*g+kal); u = (t*0.55) % 1.0; TR.location = (0, 0.2+(u-0.5)*3.3, 1.34)
        for o, c, x, y in ST:
            w = math.exp(-(math.hypot(x-px, y-py)/0.46)**2)*(1-ease(g*2))*(1-min(1, kal*3)); z = 0.62*(1-0.85*w)+0.02*math.sin(t*4+x*9+y*7); o.scale = (1, 1, z); o.location = (x, y, 0.60); c.location = (x, y, 0.60+z+0.012); m = 1 if w > 0.30 else 0
            for q in (o, c):
                for p in q.data.polygons: 
                    if p.material_index != m: p.material_index = m
HAREKET.append(h)
IS0 = (0, 0, 1.45)
def hareket(scene, *a):
    for h in HAREKET: h((scene.frame_current-1)/24.0)
dunya("studio.exr" if os.path.exists(HDRI+"studio.exr") else "interior.exr", 0.42, 0.8)
sc.view_settings.exposure = -0.6
X, Y, Z = IS0
alan_isik((X-3.2, Y-4.2, Z+3.2), IS0, 240, 2.4); alan_isik((X+3.8, Y-2.8, Z+1.4), IS0, 130, 2.0, (1.0, 0.92, 0.85)); alan_isik((X+0.5, Y+2.6, Z+3.6), IS0, 150, 2.0, (0.85, 0.92, 1.0))
KAMERA = {
    "eldiven": ((0.6, -6.8, 2.3), (0, 0, 1.6), 42, None), "izgara": ((-0.8, -6.8, 2.6), (0, 0, 1.6), 42, None), "parmak": ((0.6, -5.6, 3.1), (0, 0, 1.65), 42, None),
    "olcum": ((0.9, -5.6, 4.3), (0, 0.1, 1.15), 42, None), "yun": ((-0.6, -5.6, 3.1), (0, 0, 1.65), 42, None), "iplik": ((0.6, -6.6, 2.3), (0, 0, 1.6), 42, None),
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
