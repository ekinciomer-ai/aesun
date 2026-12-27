"""Kozmos Lab - Motoru duran helikopter: tamamen kodla (Blender/Cycles) gercekci 3D sahne.
Kullanim: python3 sahne.py <kare: acilis|normal|kavrama|hava|inis|sart> <cikti.png> [olcek=1.0] [ornek=128]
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
    P = [(-16.0, 0.0), (4.0, 0.0)] + [(4.0+3*math.sin(a), 3-3*math.cos(a)) for a in [math.pi/2*i/16 for i in range(1, 17)]] + [(7.0, 16.0)]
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
# ======================= HELİKOPTER =======================
# Burun +X, kanatlar yerel Z çevresinde döner. Turuncu = motor, mavi = hava, yeşil = kaldırma. Kareler: acilis | normal | kavrama | hava | inis | sart
import numpy as np
R_ = np.random.default_rng(5)
KIRM = mat("govde_kirmizi", (0.62, 0.025, 0.02), 0.0, 0.28, **{"Coat Weight": 0.6}); CAM = mat("cam", (0.02, 0.05, 0.09), 0.2, 0.06, **{"Coat Weight": 1.0}); SIYAH = mat("siyah", (0.015, 0.015, 0.018), 0.0, 0.45)
KANAT = mat("kanat", (0.05, 0.055, 0.065), 0.0, 0.38); UC = isikli("kanat_uc", (1.0, 0.70, 0.02), 0.5); MOTOR = isikli("motor", (1.0, 0.24, 0.01), 0.8); SONUK = mat("motor_sonuk", (0.20, 0.21, 0.23), 0.6, 0.5)
HAVA = isikli("hava", (0.02, 0.26, 0.95), 1.0); YESIL = isikli("kaldirma", (0.02, 0.60, 0.14), 0.6); CIM = mat("cim", (0.13, 0.33, 0.06), 0.0, 0.9); AGAC = mat("agac", (0.05, 0.22, 0.07), 0.0, 0.85); ODUN = mat("odun", (0.25, 0.13, 0.06), 0.0, 0.8); PIST = mat("pist", (0.22, 0.23, 0.25), 0.0, 0.8); TOPRAK = mat("toprak", (0.33, 0.20, 0.11), 0.0, 0.9)
TUR = isikli("turuncu", (1.0, 0.32, 0.02), 1.4)
def bag(o, k): o.parent = k; return o
def bosk(konum=(0, 0, 0), rot=(0, 0, 0), ana=None):
    o = bpy.data.objects.new("bos", None); sc.collection.objects.link(o); o.location = konum; o.rotation_euler = rot; o.parent = ana; return o
def cub(name, a, b, r, m, ana=None, kose=24):
    A, B = Vector(a), Vector(b); d = B-A; o = silindir(name, r, d.length, (A+B)/2, m, kose, r*0.12); o.rotation_euler = d.to_track_quat("Z", "Y").to_euler(); o.parent = ana; return o
def koni(r, h, konum, m, ana=None, rot=(0, 0, 0), r2=0.0):
    bpy.ops.mesh.primitive_cone_add(vertices=40, radius1=r, radius2=r2, depth=h, location=konum, rotation=rot); o = bpy.context.object; bpy.ops.object.shade_smooth(); yumusat(o, 35); o.data.materials.append(m); o.parent = ana; return o
def yum(t, a, b): return ease((t-a)/(b-a))
def govde(ana):
    """x boyunca kesitlerden örülen gövde; önde cam bölge"""
    K = [(-0.86, 0.20, 0.10, 0.12), (-0.70, 0.13, 0.24, 0.24), (-0.45, 0.04, 0.38, 0.38), (-0.10, 0.0, 0.46, 0.46), (0.28, -0.01, 0.48, 0.48), (0.62, -0.05, 0.44, 0.44), (0.88, -0.11, 0.34, 0.34), (1.05, -0.17, 0.21, 0.22), (1.13, -0.20, 0.06, 0.07)]
    X = np.array([k[0] for k in K]); G = np.linspace(-0.86, 1.13, 64); S = 72; V = []; F = []; mi = []
    from numpy import interp
    def yumi(j):                                      # Catmull benzeri yumuşak ara değer
        Y = np.array([k[j] for k in K]); q = interp(G, X, Y)
        for _ in range(6): q[1:-1] = (q[:-2]+2*q[1:-1]+q[2:])/4
        return q
    zc, ry, rz = yumi(1), yumi(2), yumi(3)
    for i, x in enumerate(G):
        for j in range(S):
            a = 2*math.pi*j/S; c, s = math.cos(a), math.sin(a); p = 2/2.4
            V.append((x, ry[i]*math.copysign(abs(c)**p, c), zc[i]+rz[i]*math.copysign(abs(s)**p, s)))
    n = len(G)
    for i in range(n-1):
        for j in range(S):
            F.append((i*S+j, i*S+(j+1) % S, (i+1)*S+(j+1) % S, (i+1)*S+j)); a = 2*math.pi*(j+0.5)/S; x = (G[i]+G[i+1])/2; h = math.sin(a)
            on = x > 0.34 and h > -0.42+0.55*max(0, 0.75-x); direk = abs(x-0.52) < 0.022 and abs(math.cos(a)) > 0.25 or abs(math.cos(a)) < 0.045 and x > 0.52
            yan = -0.12 < x < 0.24 and -0.05 < h < 0.80
            mi.append(1 if (on and not direk) or yan else 0)
    F += [tuple(range(S)), tuple(range((n-1)*S, n*S))]; mi += [0, 0]
    me = bpy.data.meshes.new("govde"); me.from_pydata(V, [], F); me.materials.append(KIRM); me.materials.append(CAM); me.update()
    for f, q in zip(me.polygons, mi): f.use_smooth = True; f.material_index = q
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new("govde", me); sc.collection.objects.link(o); o.parent = ana; return o
class Heli:
    def __init__(s, konum=(0, 0, 0), yon=0.0, ana=None):
        s.k = bosk(konum, (0, 0, yon), ana); k = s.k; govde(k)
        koni(0.17, 1.55, (-1.45, 0, 0.27), KIRM, k, (0, -math.pi/2, 0), 0.07)                                       # kuyruk
        for a, b, w in (((-2.16, 0, 0.24), (0.30, 0.035, 0.62), 0.30), ((-1.95, 0, 0.27), (0.22, 0.75, 0.03), 0.0)):
            o = kutu("yuzgec", b, a, KIRM, 0.012); o.parent = k; o.rotation_euler = (0, w, 0)
        s.kr = bosk((-2.20, -0.10, 0.36), (math.pi/2, 0, 0), k); bag(silindir("kg", 0.05, 0.10, (0, 0, 0), METAL, 24, 0.01), s.kr)
        for i in range(2): o = kutu("kk", (0.62, 0.075, 0.018), (0, 0, 0.03), KANAT, 0.008); o.rotation_euler = (0, 0, i*math.pi/2); o.parent = s.kr
        for y in (-0.44, 0.44):                                                                                  # kızak
            tel("kizak", [(-0.62, y, -0.72), (0.72, y, -0.72), (0.86, y, -0.68), (0.95, y, -0.59)], 0.032, SIYAH, 0, k)
            for x in (-0.28, 0.46): cub("bacak", (x, y*0.62, -0.40), (x, y, -0.72), 0.026, SIYAH, k)
        # açık motor bölmesi: gövdenin üstünde, direğin arkasında
        bag(kutu("tabla", (0.92, 0.46, 0.07), (-0.22, 0, 0.455), METAL, 0.02), k); s.mot = [silindir("mot1", 0.165, 0.42, (-0.40, 0, 0.64), MOTOR, 48, 0.02), silindir("mot2", 0.12, 0.16, (-0.68, 0, 0.64), MOTOR, 40, 0.02)]
        for o in s.mot: o.rotation_euler = (0, math.pi/2, 0); o.parent = k
        for x in (-0.55, -0.42, -0.29): o = simit("kasnak", 0.168, 0.014, (x, 0, 0.64), METAL, (0, math.pi/2, 0)); o.parent = k
        s.mot.append(cub("saft", (-0.20, 0, 0.64), (0.02, 0, 0.64), 0.045, MOTOR, k)); bag(silindir("disli_k", 0.15, 0.26, (0.05, 0, 0.62), METAL, 48, 0.03), k); cub("direk", (0.05, 0, 0.70), (0.05, 0, 1.10), 0.042, CELIK_PARLAK, k)
        cub("egzoz", (-0.72, 0, 0.64), (-0.92, 0, 0.72), 0.085, SIYAH, k)
        s.r = bosk((0.05, 0, 1.10), (0, 0, 0.5), k); bag(silindir("gobek", 0.13, 0.11, (0, 0, 0), METAL, 40, 0.02), s.r); s.p = []
        for i in range(4):
            q = bosk((0, 0, 0), (0, 0, i*math.pi/2), s.r); w = bosk((0, 0, 0), ana=q); s.p.append(w); cub("kk", (0.08, 0, 0), (0.36, 0, 0), 0.035, METAL, w)
            bag(kutu("kanat", (1.38, 0.155, 0.024), (1.0, 0, 0), KANAT, 0.01), w); bag(kutu("kanat_u", (0.13, 0.158, 0.028), (1.70, 0, 0), UC, 0.01), w)
    def don(s, a, pit=0.18, tilt=0.0):
        s.r.rotation_euler = (0, 0, a+0.5); s.kr.rotation_euler = (math.pi/2, 0, a*1.3)
        for w in s.p: w.rotation_euler = (pit, 0.0-tilt, 0)
    def motor(s, acik):
        for o in s.mot: o.data.materials[0] = MOTOR if acik else SONUK
def cizgiler(n, r0, r1, m=HAVA, uz=0.40, kal=0.021):
    L = []
    for _ in range(n): o = silindir("cz", kal, uz, (0, 0, -9), m, 10, kal*0.6); a = R_.uniform(0, 2*math.pi); L.append((o, a, math.sqrt(R_.uniform(r0*r0, r1*r1)), R_.random(), R_.uniform(0.85, 1.15)))
    return L
def akis(L, t, x, z0, z1, hiz, g=1.0, daral=0.0):
    """çizgiler z0'dan z1'e akar; g: görünürlük"""
    for o, a, r, f, v in L:
        w = (f+t*hiz*v/abs(z1-z0)) % 1.0; z = z0+(z1-z0)*w; rr = r*(1-daral*w); k = g*min(1, w*6)*min(1, (1-w)*5); o.location = (x+rr*math.cos(a), rr*math.sin(a), z); o.scale = (max(0.001, min(1, k)), max(0.001, min(1, k)), max(0.001, k))
ZE = 0.36
def ada(z=0.0, r=2.3, pist=False):
    k = bosk((0, 0, z+ZE)); bag(silindir("ada", r, 0.16, (0, 0, -0.08), CIM, 96, 0.03), k); bag(silindir("ada_t", r*0.985, 0.22, (0, 0, -0.26), TOPRAK, 96, 0.05), k); q = np.random.default_rng(3)
    for i in range(16):
        a = 2*math.pi*(i+0.3*q.random())/16; rr = r*q.uniform(0.74, 0.90); x, y = rr*math.cos(a), rr*math.sin(a)
        if y < -0.35*r and pist: continue
        h = q.uniform(0.22, 0.42); cub("gv", (x, y, 0), (x, y, 0.10), 0.018, ODUN, k, 10)
        for j in range(3): koni(h*0.42*(1-j*0.24), h*0.52, (x, y, 0.12+h*(0.18+j*0.27)), AGAC, k)
    if pist:
        bag(silindir("pist", 1.28, 0.03, (0, 0, 0.012), PIST, 96, 0.008), k); o = simit("pc", 1.12, 0.026, (0, 0, 0.026), BEYAZ); o.scale = (1, 1, 0.3); o.parent = k
        for b, c in (((0.12, 0.92, 0.012), (-0.30, 0, 0.032)), ((0.12, 0.92, 0.012), (0.30, 0, 0.032)), ((0.6, 0.12, 0.012), (0, 0, 0.032))): bag(kutu("h", b, c, BEYAZ, 0.004), k)
    return k
def ok(ana, boy, m, r=0.05):
    """+Z yönünde ok (taban orijinde)"""
    k = bosk((0, 0, 0), ana=ana); cub("okg", (0, 0, 0), (0, 0, boy), r, m, k); koni(r*2.6, r*5, (0, 0, boy+r*2.3), m, k); return k
H0 = math.radians(-14)
if KARE == "acilis":
    ada(0.0); HL = Heli((0, 0, 3.0), H0); L = cizgiler(34, 0.3, 1.6); DM = mat("duman", (0.10, 0.10, 0.11), 0.0, 1.0, **{"Alpha": 0.55}); DU = [(kure("du", R_.uniform(0.07, 0.13), (0, 0, -9), DM, 16), i/18, R_.uniform(-0.08, 0.08), R_.uniform(-0.08, 0.08)) for i in range(18)]
    def h(t):
        s = yum(t, 2.0, 7.5); HL.k.location = (0, 0, 3.25-0.95*s+0.03*math.sin(t*2)); HL.k.rotation_euler = (0.03*math.sin(t*1.3), 0.05*s, H0+0.12*s); HL.motor(t < 1.7); HL.don(3.5*t, 0.20-0.14*yum(t, 1.7, 2.3))
        akis(L, t, 0, HL.k.location.z-0.9, HL.k.location.z+2.6, 1.5, yum(t, 3.2, 4.2))
        for o, f, a, b in DU:                         # motor susunca egzozdan duman
            w = (f+(t-1.7)*0.45) % 1.0; g = 1 if (t-1.7)*0.45 > w and t-1.7-w/0.45 < 2.6 else 0; o.location = (-0.95-0.9*w+a, b, HL.k.location.z+0.74+0.75*w); q = g*(0.5+1.3*w)*min(1, (1-w)*3); o.scale = (max(0.001, q),)*3
    HAREKET.append(h); IS0 = (0, 0, 2.6)
elif KARE == "normal":
    ada(0.0); HL = Heli((0, 0, 2.75), H0); L = cizgiler(64, 0.35, 1.65); OK = bosk((0.05, 0, 4.05)); ok(OK, 0.55, YESIL, 0.075)
    def h(t):
        HL.k.location = (0, 0, 2.75+0.05*math.sin(t*1.7)); HL.motor(True); guc(MOTOR, 0.75+0.35*math.sin(t*9)); HL.don(3.6*t, 0.24)
        akis(L, t, 0.05, 4.35, 0.35, 2.1, yum(t, 2.2, 3.2), -0.12); k = pop(t, 5.2, 0.6); OK.scale = (k, k, k*(1+0.06*math.sin(t*3))); OK.location.z = 4.05+0.05*math.sin(t*1.7)
    HAREKET.append(h); IS0 = (0, 0, 2.7)
elif KARE == "kavrama":
    # makaralı serbest kavrama: turuncu yıldız = motor, koyu dış halka = pervane; ekseni kameraya bakar
    KOK = bosk((0, 0, 1.9), (math.pi/2, 0, 0)); DIS = bosk(ana=KOK); IC = bosk(ana=KOK); Ro, rr = 1.0, 0.13
    def plaka(name, dis, ic, z0, h, m, ana):
        me = bpy.data.meshes.new(name); bm = bmesh.new(); L = [dis]+([ic] if ic else []); es = []
        for P in L: v = [bm.verts.new((x, y, z0)) for x, y in P]; es += [bm.edges.new((v[i], v[(i+1) % len(v)])) for i in range(len(v))]
        bmesh.ops.triangle_fill(bm, use_beauty=True, edges=es, normal=(0, 0, 1)); e = bmesh.ops.extrude_face_region(bm, geom=bm.faces[:]); bmesh.ops.translate(bm, vec=(0, 0, h), verts=[v for v in e["geom"] if isinstance(v, bmesh.types.BMVert)]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
        o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); o.data.materials.append(m); o.parent = ana; b = o.modifiers.new("pah", "BEVEL"); b.width = 0.012; b.segments = 2; b.limit_method = "ANGLE"; return o
    cem = lambda r, n=160: [(r*math.cos(2*math.pi*i/n), r*math.sin(2*math.pi*i/n)) for i in range(n)]
    plaka("dis", cem(1.30), cem(Ro), -0.22, 0.44, METAL, DIS); plaka("arka", cem(1.26), cem(0.40), -0.34, 0.08, SIYAH, DIS)
    for i in range(4):
        q = bosk((0, 0, 0), (0, 0, i*math.pi/2+0.4), DIS); bag(kutu("kk", (0.40, 0.26, 0.20), (1.44, 0, 0), METAL, 0.03), q); o = bag(kutu("kanat", (2.6, 0.46, 0.07), (2.85, 0, 0), KANAT, 0.02), q); o.rotation_euler = (0.25, 0, 0)
        bag(silindir("civ", 0.045, 0.06, (1.15, 0, 0.23), SIYAH, 6), bosk((0, 0, 0), (0, 0, math.pi/4), q)); bag(kutu("isaret", (0.18, 0.09, 0.02), (1.15, 0, 0.225), UC, 0.005), q)
    P = []; N = 8
    for k in range(N):
        for j in range(15): a = 2*math.pi*(k+j/14*0.985)/N; r = 0.80-0.12*j/14; P.append((r*math.cos(a), r*math.sin(a)))
    MK = isikli("yildiz", (1.0, 0.26, 0.01), 0.35); plaka("ic", P, None, -0.20, 0.40, MK, IC); bag(silindir("mil", 0.27, 0.9, (0, 0, 0.12), CELIK_PARLAK, 48, 0.03), IC); bag(kutu("kama", (0.14, 0.09, 0.92), (0.27, 0, 0.12), SIYAH, 0.01), IC)
    for i in range(6): a = i*math.pi/3; bag(silindir("civata", 0.045, 0.05, (0.46*math.cos(a), 0.46*math.sin(a), 0.21), METAL, 6, 0.008), IC)
    SK = isikli("sikisan", (1.0, 0.68, 0.04), 1.0); MA = [bag(silindir("makara", rr, 0.38, (0, 0, 0), SK, 40, 0.015), KOK) for _ in range(N)]
    DR = 2.4
    def h(t):
        d = DR; w = 1.5; a_ic = w*min(t, d)+(w*0.5*0.6*(1-(1-min(1, max(0, t-d)/0.6))**2) if t > d else 0); a_d = w*t; IC.rotation_euler = (0, 0, a_ic); DIS.rotation_euler = (0, 0, a_d)
        s = yum(t, d+0.1, d+0.6); m = SK if s < 0.5 else CELIK_PARLAK; guc(MK, 0.35*(1-s)+0.01); MK.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (1.0-0.74*s, 0.26-0.02*s, 0.01+0.23*s, 1)
        for i, o in enumerate(MA):
            u = 0.50+0.32*s; a = a_ic+2*math.pi*(i+u)/N; r = Ro-rr-0.035*s; o.location = (r*math.cos(a), r*math.sin(a), 0.02); o.data.materials[0] = m
    HAREKET.append(h); IS0 = (0, 0, 1.9)
elif KARE == "hava":
    ada(0.0); HL = Heli((0, 0, 2.7), H0); HL.motor(False); L = cizgiler(72, 0.3, 1.65)
    # rüzgâr gülü
    RG = bosk((0.95, -2.3, 0)); cub("cubuk", (0, 0, 0), (0, 0, 1.25), 0.022, ODUN, RG); FT = bosk((0, -0.07, 1.25), (math.pi/2, 0, 0), RG); FR = bosk(ana=FT); PALR = [(0.85, 0.05, 0.04), (0.98, 0.60, 0.03), (0.03, 0.30, 0.80), (0.05, 0.55, 0.20)]
    for i in range(4):
        me = bpy.data.meshes.new("yaprak"); a = i*math.pi/2; q = lambda x, y, z: (x*math.cos(a)-y*math.sin(a), x*math.sin(a)+y*math.cos(a), z); V = []; F = []
        for u in range(9):
            for v in range(2): f = u/8; V.append(q(0.44*(f if v else f*0.98), (0.0 if not v else 0.30*math.sin(math.pi*(0.15+0.85*f))*0.95), 0.0 if not v else 0.09*math.sin(math.pi*f)))
        for u in range(8): F.append((2*u, 2*u+2, 2*u+3, 2*u+1))
        me.from_pydata(V, [], F); o = bpy.data.objects.new("yaprak", me); sc.collection.objects.link(o); o.data.materials.append(mat(f"yp{i}", PALR[i], 0.0, 0.35)); o.parent = FR; sm = o.modifiers.new("k", "SOLIDIFY"); sm.thickness = 0.008
    kure("rgt", 0.045, (0, 0, 0), UC, 20).parent = FR
    def h(t):
        s = min(1.0, t/11); HL.k.location = (0, 0, 3.15-0.45*s+0.04*math.sin(t*1.6)); HL.k.rotation_euler = (0.02*math.sin(t*1.2), 0.04, H0); HL.don(3.6*t, 0.22-0.18*yum(t, 0.5, 1.6))
        akis(L, t, 0.05, 0.6, 5.0, 2.3, yum(t, 2.4, 3.4)); FR.rotation_euler = (0, 0, 0.3+3.2*max(0, t-5.6)*yum(t, 5.6, 6.6)); k = pop(t, 5.4, 0.7); RG.scale = (k, k, k)
    HAREKET.append(h); IS0 = (0, 0, 2.6)
elif KARE == "inis":
    ada(0.0, 2.45, True); HL = Heli((0, 0, 2.7), H0); HL.motor(False); L = cizgiler(56, 0.35, 1.65); TZ = [kure("toz", R_.uniform(0.05, 0.11), (0, 0, -9), mat("toz", (0.80, 0.74, 0.64), 0.0, 1.0, **{"Alpha": 0.5}) if i == 0 else bpy.data.materials["toz"], 14) for i in range(40)]; tp = [(R_.uniform(0, 6.283), R_.random(), R_.uniform(0.8, 1.2)) for _ in TZ]
    OK = bosk((0.05, 0, 0)); ok(OK, 0.5, YESIL, 0.075); ACI = [0.0]
    for i in range(24*20): ti = i/24; ACI.append(ACI[-1]+(3.7*(1-0.78*yum(ti, 5.0, 9.5)))/24)
    def h(t):
        z = 3.1-1.20*yum(t, 0, 3.6)-0.79*yum(t, 2.6, 6.6); HL.k.location = (0, 0, z+0.0); HL.k.rotation_euler = (0, -0.13*yum(t, 1.2, 2.6)*(1-yum(t, 3.6, 5.6)), H0); pit = 0.05+0.36*yum(t, 2.3, 3.4)
        i = min(len(ACI)-1, max(0, t*24)); HL.don((ACI[int(i)]+(ACI[min(len(ACI)-1, int(i)+1)]-ACI[int(i)])*(i-int(i))), pit); g = yum(t, 2.8, 3.6)*(1-yum(t, 6.4, 7.4)); akis(L, t, 0.05, z+1.3, ZE+0.05, 2.4, g, -0.15)
        k = pop(t, 3.6, 0.6)*(1-yum(t, 7.0, 7.6)); OK.scale = (max(0.001, k),)*3; OK.location.z = z+1.30
        for o, (a, f, v) in zip(TZ, tp):
            w = ((t-3.6)*0.55*v+f) % 1.0; o.location = ((1.15+1.05*w)*math.cos(a), (1.15+1.05*w)*math.sin(a), ZE+0.07+0.28*w); q = g*math.sin(math.pi*w)*(1 if t > 3.7 else 0); o.scale = (max(0.001, q),)*3
    HAREKET.append(h); IS0 = (0, 0, 1.6)
elif KARE == "sart":
    ada(0.0); HL = Heli((-0.1, 0, 2.9), H0); HL.motor(False)
    CT = bosk((-1.82, -0.9, ZE)); bag(kutu("cetvel", (0.20, 0.05, 3.0), (0, 0, 1.5), BEYAZ, 0.02), CT)                         # yükseklik cetveli
    for i in range(16): bag(kutu("cc", (0.13 if i % 5 == 0 else 0.07, 0.012, 0.022), (0.03 if i % 5 else 0, -0.03, 0.12+i*0.184), SIYAH, 0.003), CT)
    IB = koni(0.11, 0.24, (0.26, -0.02, 0), TUR, CT, (0, -math.pi/2, 0))
    HK = bosk((-0.55, -0.9, 1.72), (0, math.pi/2, 0)); ok(HK, 1.15, HAVA, 0.065)                                             # ileri hız
    KR = bosk((1.15, -1.0, 4.35), (math.pi/2, 0, 0)); bag(silindir("kr", 0.42, 0.13, (0, 0, 0), METAL, 72, 0.025), KR); bag(silindir("krk", 0.36, 0.02, (0, 0, 0.068), BEYAZ, 72, 0.004), KR); cub("krd", (0, 0.42, 0), (0, 0.54, 0), 0.05, METAL, KR); IBR = bosk((0, 0, 0.085), ana=KR); bag(kutu("ibre", (0.03, 0.30, 0.012), (0, 0.13, 0), TUR, 0.004), IBR); bag(silindir("ibg", 0.035, 0.03, (0, 0, 0), SIYAH, 24), IBR)
    for i in range(12): a = i*math.pi/6; o = bag(kutu("krc", (0.018, 0.06, 0.008), (0.31*math.sin(a), 0.31*math.cos(a), 0.08), SIYAH, 0.002), KR); o.rotation_euler = (0, 0, -a)
    def h(t):
        z = 2.95+0.05*math.sin(t*1.5); HL.k.location = (-0.1+0.12*math.sin(t*0.7), 0, z); HL.k.rotation_euler = (0.02*math.sin(t), 0.05, H0); HL.don(3.6*t, 0.07)
        k = pop(t, 2.6, 0.6); CT.scale = (min(1, k), min(1, k), max(0.001, yum(t, 2.6, 3.6))); IB.location.z = 0.1+2.75*yum(t, 3.0, 4.2)
        k = pop(t, 4.2, 0.6); HK.scale = (k, k, k); HK.location.x = -0.55+0.12*math.sin(t*3); k = pop(t, 5.6, 0.6); KR.scale = (k, k, k); IBR.rotation_euler = (0, 0, -1.4*max(0, t-5.9))
    HAREKET.append(h); IS0 = (0, 0, 2.5)
def hareket(scene, *a):
    for h in HAREKET: h((scene.frame_current-1)/24.0)
dunya("studio.exr" if os.path.exists(HDRI+"studio.exr") else "interior.exr", 0.42, 0.8)
sc.view_settings.exposure = -0.6
X, Y, Z = IS0
alan_isik((X-3.2, Y-4.2, Z+3.2), IS0, 240, 2.4); alan_isik((X+3.8, Y-2.8, Z+1.4), IS0, 130, 2.0, (1.0, 0.92, 0.85)); alan_isik((X+0.5, Y+2.6, Z+3.6), IS0, 150, 2.0, (0.85, 0.92, 1.0))
KAMERA = {
    "acilis": ((3.4, -9.0, 4.2), (-0.35, 0, 2.6), 42, None), "normal": ((2.6, -9.6, 3.6), (-0.3, 0, 2.7), 42, None), "kavrama": ((0.9, -6.6, 2.7), (0, 0, 1.9), 42, None),
    "hava": ((2.6, -9.6, 3.2), (-0.2, 0, 2.5), 42, None), "inis": ((3.4, -9.4, 3.0), (-0.3, 0, 1.7), 42, None), "sart": ((2.2, -9.8, 3.4), (0, 0, 2.4), 42, None),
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
