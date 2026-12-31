"""Kozmos Lab - Yangin fiskiyesi: tamamen kodla (Blender/Cycles) gercekci 3D sahne.
Kullanim: python3 sahne.py <kare: film|boru|tup|kiril|dagil|duman> <cikti.png> [olcek=1.0] [ornek=128]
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
# ======================= YANGIN FISKİYESİ =======================
# Başlık yerel eksende: z=0 boru ağzı, aşağı (-z) sarkar; boy ~1.4. Kareler: film | boru | tup | kiril | dagil | duman
import random
PIR = mat("pirinc2", (0.85, 0.62, 0.24), 1.0, 0.22); KROM = mat("krom", (0.80, 0.82, 0.85), 1.0, 0.16); BORU_K = mat("boru_k", (0.62, 0.03, 0.02), 0.1, 0.35, **{"Coat Weight": 0.4})
CAM = mat("cam_tup", (0.75, 0.90, 1.0), 0.0, 0.04, **{"Alpha": 0.10, "Coat Weight": 1.0}); SIVI = isikli("sivi", (0.80, 0.004, 0.008), 0.12); HAVA = isikli("kabarcik", (0.95, 0.97, 1.0), 0.7)
SUM = isikli("su_p", (0.01, 0.20, 0.85), 0.30); SUD = mat("su_dolu", (0.01, 0.18, 0.75), 0.0, 0.12, **{"Emission Color": (0.01, 0.20, 0.85, 1), "Emission Strength": 0.18, "Coat Weight": 0.6})
AL1 = isikli("alev1", (1.0, 0.09, 0.002), 1.3); AL2 = isikli("alev2", (1.0, 0.27, 0.006), 1.9); AL3 = isikli("alev3", (1.0, 0.62, 0.06), 2.8); TAVAN = mat("tavan", (0.80, 0.82, 0.86), 0.0, 0.8); DUM = mat("duman", (0.16, 0.17, 0.19), 0.0, 1.0, **{"Alpha": 0.42})
ISI = isikli("isi", (1.0, 0.16, 0.004), 1.0); SEPET = mat("sepet", (0.10, 0.13, 0.20), 0.3, 0.45); CAKM = mat("cakmak", (0.02, 0.42, 0.45), 0.0, 0.25, **{"Coat Weight": 0.6}); PARLA = isikli("parla", (0.0, 0.62, 0.55), 1.0)
def bag(o, k): o.parent = k; return o
def bosk(konum=(0, 0, 0), rot=(0, 0, 0), ana=None):
    o = bpy.data.objects.new("bos", None); sc.collection.objects.link(o); o.location = konum; o.rotation_euler = rot; o.parent = ana; return o
def yum(t, a, b): return ease((t-a)/(b-a))
def olc(o, k): k = max(0.001, k); o.scale = (k, k, k)
def cokgen(name, P, t, m, ana, konum=(0, 0, 0), pah=0.01):
    me = bpy.data.meshes.new(name); bm = bmesh.new(); f = bm.faces.new([bm.verts.new((x, y, -t/2)) for x, y in P]); e = bmesh.ops.extrude_face_region(bm, geom=[f]); bmesh.ops.translate(bm, vec=(0, 0, t), verts=[v for v in e["geom"] if isinstance(v, bmesh.types.BMVert)]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); o.data.materials.append(m); o.parent = ana; o.location = konum
    if pah: b = o.modifiers.new("pah", "BEVEL"); b.width = pah; b.segments = 2; b.limit_method = "ANGLE"
    return o
def cam_profil(z0, z1, r, k=1.0):
    """iki ucu sivri, ortası dolgun tüp"""
    P = []
    for i in range(33):
        u = i/32; w = min(1.0, (math.sin(math.pi*min(max(u, 0.0), 1.0))**0.32)); w = w*(0.62+0.38*min(1, min(u, 1-u)*6)); P.append((max(1e-4, r*k*w), z0+(z1-z0)*u))
    return P
def tup(ana, z0=-1.12, z1=-0.20, r=0.115):
    """cam tüp + renkli sıvı + hava kabarcığı"""
    K = bosk(ana=ana); c = tor("cam_d", cam_profil(z0, z1, r), CAM, 64); c.parent = K; s = tor("sivi_i", cam_profil(z0+0.05, z1-0.05, r, 0.74), SIVI, 48); s.parent = K
    h = kure("kbr", r*0.46, (0, -r*0.52, z1-0.20), HAVA, 24); h.parent = K; return K, c, s, h
def baslik(ana, yarim=False):
    """sprinkler başlığı: gövde, iki kol, kapak, tüp, dişli tabak"""
    K = bosk(ana=ana); ad = f"gvd{len(bpy.data.objects)}"
    if yarim: YARIM.add(ad)
    g = tor(ad, [(0.24, 0.0), (0.44, 0.0), (0.44, 0.14), (0.38, 0.16), (0.38, 0.24), (0.40, 0.27), (0.38, 0.30), (0.40, 0.33), (0.38, 0.36), (0.40, 0.39), (0.38, 0.42), (0.40, 0.45), (0.38, 0.48), (0.38, 0.55), (0.24, 0.55), (0.24, 0.0)], PIR, 72); g.parent = K
    for s in (-1, 1):
        tel("kol", [(s*0.40, 0, 0.05), (s*0.47, 0, -0.10), (s*0.50, 0, -0.35), (s*0.48, 0, -0.62), (s*0.40, 0, -0.88), (s*0.26, 0, -1.08), (s*0.10, 0, -1.19), (0, 0, -1.21)], 0.062, PIR, ana=K)
    bag(silindir("gbk", 0.13, 0.17, (0, 0, -1.22), PIR, 40, 0.02), K)
    n = 14; P = []
    for i in range(n):
        for u, r in ((0.0, 0.40), (0.16, 0.40), (0.20, 0.64), (0.96, 0.64)):
            a = 2*math.pi*(i+u)/n; P.append((r*math.cos(a), r*math.sin(a)))
    cokgen("tabak", P, 0.045, KROM, K, (0, 0, -1.34), 0.008)
    KP = bosk((0, 0, 0), ana=K); bag(silindir("kapak", 0.29, 0.07, (0, 0, -0.045), PIR, 48, 0.012), KP); bag(silindir("yuva", 0.11, 0.12, (0, 0, -0.13), PIR, 32, 0.012), KP)
    T = tup(K); return K, KP, T
def ates(ana, s=1.0, n=9):
    R = random.Random(3); L = []
    for i in range(n):
        m = (AL1, AL2, AL3)[i % 3]; r = (0.30, 0.22, 0.14)[i % 3]; a = R.uniform(0, 6.28); q = 0.26*math.sqrt(R.random()); h = (1.15, 0.85, 0.50)[i % 3]*(0.75+0.5*R.random())
        o = tor(f"alv{len(bpy.data.objects)}", [(1e-4, 0), (r*0.55, 0.05*h), (r*0.85, 0.2*h), (r*0.78, 0.4*h), (r*0.45, 0.68*h), (r*0.15, 0.9*h), (1e-4, h)], m, 24); o.parent = ana; o.location = (q*math.cos(a)*s, q*math.sin(a)*s-(0.10 if i % 3 == 2 else 0), 0); L.append((o, R.uniform(0, 6), R.uniform(7, 12)))
    def f(t, g=1.0):
        for o, p, w in L: k = max(0.001, g*s); o.scale = (k*(1+0.10*math.sin(t*w*0.7+p)), k*(1+0.10*math.cos(t*w*0.6+p)), k*(0.95+0.25*math.sin(t*w+p))); o.rotation_euler = (0.10*math.sin(t*w*0.5+p), 0.12*math.sin(t*w*0.6+2*p), 0)
    return f
def sagnak(ana, n, z0, zy, gen, r=0.030, tohum=1, hiz=0.85):
    """tabaktan şemsiye gibi dağılan damlalar; f(t, bas, son): bas anında başlar, son anında kesilir"""
    R = random.Random(tohum); L = []
    for i in range(n):
        o = kure("dml", r*R.uniform(0.7, 1.25), (0, 0, -9), SUM, 10); o.parent = ana; L.append((o, R.uniform(0, 6.283), math.sqrt(R.random()), R.random()))
    def f(t, bas, son=1e9):
        for o, a, q, fz in L:
            k = math.floor((t-bas)/hiz-fz); t0 = bas+(k+fz)*hiz; w = (t-t0)/hiz
            if k < 0 or t0 > son or not 0 <= w <= 1: o.location = (0, 0, -9); olc(o, 0); continue
            rr = 0.45+gen*q*(1-(1-w)**1.6); z = z0+0.10*q*math.sin(math.pi*min(1, w*2))*0.8+(zy-z0)*w**1.9; o.location = (rr*math.cos(a), rr*math.sin(a), z); s = min(1, w*8); o.scale = (s, s, s*(1.2+2.6*w))
    return f
def fiskirik(ana, n, z0, z1, r=0.17, tohum=2):
    """ağızdan tabağa inen su sütunu"""
    o = silindir("sutun", r, 1.0, (0, 0, 0), SUM, 32); o.parent = ana; R = random.Random(tohum); L = [(bag(kure("fd", 0.05, (0, 0, -9), SUM, 10), ana), R.uniform(0, 6.283), R.random(), R.random()) for _ in range(n)]
    def f(t, bas, son=1e9):
        u = yum(t, bas, bas+0.12)*(1-yum(t, son, son+0.15)); h = (z0-z1)*max(0.001, u); o.location = (0, 0, z0-h/2); o.scale = (1+0.04*math.sin(t*31), 1+0.04*math.cos(t*27), h) if u > 0.01 else (0.001,)*3
        for q, a, b, c in L:
            w = ((t-bas)*2.4+c) % 1; ok = bas < t < son; q.location = ((r+0.10*b*w)*math.cos(a), (r+0.10*b*w)*math.sin(a), z0-(z0-z1)*w) if ok else (0, 0, -9); olc(q, 1 if ok else 0)
    return f
def tavan(w, z, borular=True):
    kutu("tavan", (w, 2.6, 0.16), (0, 0.5, z+0.62), TAVAN, 0.02)
    bag_ = silindir("boru_t", 0.17, w, (0, 0.0, z+0.98), BORU_K, 40); bag_.rotation_euler = (0, math.pi/2, 0)
def sepet(x, y=0.0):
    K = bosk((x, y, 0)); o = tor(f"spt{len(bpy.data.objects)}", [(1e-4, 0.0), (0.30, 0.0), (0.42, 0.72), (0.38, 0.72), (0.27, 0.05), (1e-4, 0.05)], SEPET, 48); o.parent = K; A = bosk((0, 0, 0.52), ana=K); return K, ates(A, 0.95)

if KARE == "film":
    tavan(5.4, 2.95); HB = []
    for x in (-1.35, 0, 1.35):
        k = bosk((x, 0, 3.02)); k.scale = (0.62,)*3; b = baslik(k); HB.append((k, b, sagnak(k, 95, -1.36, -4.9, 1.15, 0.052, int(x*10)+31), fiskirik(k, 6, -0.02, -1.28)))
    CK = bosk((0.0, -0.35, 0.65)); bag(levha("ckm", 0.34, 0.24, 0.78, 0.08, (0, 0, 0.15), CAKM, 0.03), CK); bag(kutu("ckm_u", (0.32, 0.22, 0.20), (0, 0, 0.64), KROM, 0.02), CK); o = bag(silindir("cark", 0.085, 0.13, (0.09, 0, 0.78), METAL, 24, 0.01), CK); o.rotation_euler = (math.pi/2, 0, 0)
    CA = bosk((-0.05, 0, 0.74), ana=CK); CF = ates(CA, 0.36, 6); SP, SF = sepet(0.0, -0.1)
    def h(t):
        a = pop(t, 0.2, 0.5)*(1-0.999*yum(t, 5.0, 5.4)); olc(CK, a); CF(t, yum(t, 0.7, 0.95)); CK.location.z = 0.40+0.35*yum(t, 0.3, 1.2)
        s = yum(t, 5.2, 5.8); olc(SP, s); SF(t, yum(t, 5.6, 6.2)*(1-0.45*yum(t, 8.2, 10)))
        for i, (k, b, sg, fk) in enumerate(HB):
            orta = i == 1; bas1 = 1.6+0.12*i; ac2 = orta and t > 6.0; acik = bas1 < t < 5.1 or t > 7.4 and orta
            olc(b[2][0], 0 if (acik or (5.1 <= t and False)) else 1); b[1].location.z = -9 if acik else 0
            if t < 6.0: sg(t, bas1, 4.6); fk(t, bas1, 4.9)
            else: sg(t, 7.4 if orta else 99); fk(t, 7.4 if orta else 99)
    IS0 = (0, 0, 1.8)
elif KARE == "boru":
    # borunun ön yarısı açık: içinde su; ortada başlık kesiti
    R1, R2, LX = 0.52, 0.44, 2.6; me = bpy.data.meshes.new("yb"); V = []; F = []; n = 40
    for x in (-LX, LX):
        for r in (R1, R2):
            for i in range(n+1): a = math.pi*i/n-math.pi/2+math.pi/2*0; V.append((x, r*math.cos(a), r*math.sin(a)))
    N1 = n+1
    for i in range(n):
        F += [(i, i+1, 2*N1+i+1, 2*N1+i), (N1+i, 3*N1+i, 3*N1+i+1, N1+i+1), (i, N1+i, N1+i+1, i+1), (2*N1+i, 2*N1+i+1, 3*N1+i+1, 3*N1+i)]
    F += [(0, 2*N1, 3*N1, N1), (n, N1+n, 3*N1+n, 2*N1+n)]; me.from_pydata(V, [], F); me.update(); o = bpy.data.objects.new("yb", me); sc.collection.objects.link(o); o.data.materials.append(BORU_K); o.location = (0, 0, 2.72)
    s = silindir("su_ic", 0.435, 2*LX-0.02, (0, 0.03, 2.72), SUD, 56); s.rotation_euler = (0, math.pi/2, 0)
    for x in (-1.5, 1.5): o = simit("klp", 0.53, 0.06, (x, 0.0, 2.72), METAL, (0, math.pi/2, 0))
    k = bosk((0, 0, 1.86)); k.scale = (1.12,)*3; K, KP, T = baslik(k, True); bag(silindir("su_a", 0.235, 0.60, (0, 0.02, 0.29), SUD, 40), k)
    R = random.Random(4); BB = [(kure("bb", R.uniform(0.02, 0.045), (0, 0, 0), HAVA, 12), R.uniform(-LX, LX), R.uniform(-0.30, 0.30), R.uniform(0.12, 0.4)) for _ in range(26)]
    HL = simit("halka", 0.34, 0.022, (0, -0.05, 1.12), PARLA, (math.pi/2, 0, 0)); HL.scale = (1, 1.8, 1)
    OK = []
    for i, x in enumerate((-0.13, 0.13)):
        q = bosk((x, -0.36, 2.35)); bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=0.085, depth=0.18, location=(0, 0, -0.12), rotation=(math.pi, 0, 0)); c = bpy.context.object; c.data.materials.append(HAVA); c.parent = q; bag(silindir("oks", 0.035, 0.22, (0, 0, 0.06), HAVA, 16), q); OK.append(q)
    def h(t):
        for o, x, z, v in BB: xx = ((x+v*t+LX) % (2*LX))-LX; o.location = (xx, -0.40*math.sqrt(max(0.05, 1-(z/0.43)**2)), 2.72+z)
        for i, q in enumerate(OK): u = (t*0.9+i*0.5) % 1; q.location.z = 2.55-0.45*u; olc(q, min(1, u*5)*min(1, (1-u)*5)*yum(t, 0.6, 1.2))
        p = pop(t, 3.9, 0.5); b = 1+0.05*math.sin(t*6); HL.scale = (max(p*b, .001), max(1.75*p*b, .001), max(p*b, .001)); guc(SIVI, 0.12+0.35*yum(t, 4.4, 5.2)*(0.6+0.4*math.sin(t*5)))
    IS0 = (0, 0, 1.8)
elif KARE == "tup":
    k = bosk((0, 0, 3.42)); k.scale = (1.78,)*3; T, c, s, hv = tup(k, -1.32, -0.10, 0.20); bag(silindir("ust", 0.15, 0.16, (0, 0, -0.03), PIR, 40, 0.02), k); bag(silindir("ust2", 0.33, 0.09, (0, 0, 0.09), KROM, 56, 0.015), k); bag(silindir("alt", 0.15, 0.18, (0, 0, -1.38), PIR, 40, 0.02), k); bag(silindir("alt2", 0.24, 0.10, (0, 0, -1.50), PIR, 40, 0.02), k)
    R = random.Random(8); TZ = [(kure("tz", 0.030, (0, 0, 0), HAVA, 10), R.uniform(0, 6.28), R.uniform(0.1, 0.75), R.uniform(-1.05, -0.35), R.uniform(1, 3)) for _ in range(20)]
    for q in TZ: q[0].parent = k
    A = bosk((0, -0.1, 0.0)); AF = ates(A, 0.72, 9)
    IW = []
    for i in range(9):
        P = [(0.075*math.sin(j*0.75), 0, j*0.045) for j in range(13)]; IW.append(tel("isi", P, 0.024, ISI))
    UC = []                                             # dışa iten oklar
    for a, z in ((0, 0.35), (math.pi, 0.35), (0, -0.25), (math.pi, -0.25)):
        q = bosk((0, -0.02, 2.12+z), (0, 0, a)); bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=0.10, depth=0.2, location=(0.30, 0, 0), rotation=(0, math.pi/2, 0)); o = bpy.context.object; o.data.materials.append(ISI); o.parent = q; o = bag(silindir("okg", 0.038, 0.24, (0.11, 0, 0), ISI, 16), q); o.rotation_euler = (0, math.pi/2, 0); UC.append(q)
    def h(t):
        g = yum(t, 1.8, 7.5); AF(t, 0.35+0.65*yum(t, 1.6, 2.6) if t > 1.6 else 0.0)
        olc(hv, 1-g); hv.location.z = -0.38+0.07*g+0.01*math.sin(t*2); s.scale = (1+0.20*g, 1+0.20*g, 1+0.035*g); s.location.z = 0.025*g*0.7; guc(SIVI, 0.10+0.45*g)
        for o, a, r, z, w in TZ: o.location = (0.20*0.72*r*math.cos(a+t*0.6), -0.155, z+0.10*math.sin(t*w*(0.6+g)+a)); olc(o, 0.55)
        for i, o in enumerate(IW): u = (t*0.55+i/9) % 1; o.location = ((i % 3-1)*0.62+(0.15 if i % 2 else -0.1), -0.25+0.3*(i % 2), 0.75+2.0*u); olc(o, (min(1, u*4)*min(1, (1-u)*4))*yum(t, 1.8, 2.6))
        for i, q in enumerate(UC): p = yum(t, 5.2, 5.8); d = 0.36+0.06*math.sin(t*7); q.location.x = (d if i % 2 == 0 else -d); olc(q, p)
        k.rotation_euler = (0, 0, 0.25*math.sin(t*0.6)); k.location.x = 0.012*math.sin(t*60)*yum(t, 6.8, 8.5)
    IS0 = (0, 0, 1.8)
elif KARE == "kiril":
    kutu("tavan", (5.0, 2.6, 0.16), (0, 0.55, 3.15), TAVAN, 0.02); k = bosk((-0.25, 0, 2.86)); k.scale = (1.38,)*3; K, KP, T = baslik(k); bag(silindir("rozet", 0.62, 0.05, (0, 0, 0.12), KROM, 64, 0.02), k)
    fk = fiskirik(k, 14, -0.02, -1.30, 0.20); sg = sagnak(k, 230, -1.34, -2.35, 1.15, 0.034, 5, 0.55)
    # termometre: sıvı 68'e çıkar
    TM = bosk((1.28, -0.35, 0.62)); bag(kutu("tm_g", (0.46, 0.10, 2.05), (0, 0.06, 0.92), BEYAZ, 0.05), TM); bag(kure("tm_h", 0.17, (0, -0.02, 0.10), SIVI, 32), TM); bag(silindir("tm_c", 0.085, 1.62, (0, -0.02, 1.02), CAM, 32), TM); TS = silindir("tm_s", 0.055, 1.0, (0, -0.02, 0), SIVI, 24); TS.parent = TM
    for i in range(9): bag(kutu("cz", (0.10 if i % 2 else 0.15, 0.02, 0.018), (0.155, -0.0, 0.35+i*0.165), SEPET, 0.002), TM)
    ES = bag(kutu("esik", (0.34, 0.03, 0.035), (0.0, -0.10, 0.35+7*0.165), ISI, 0.006), TM)
    R = random.Random(6); PR = []
    for i in range(46):
        me = bpy.data.meshes.new("prc"); a = [R.uniform(0.04, 0.11) for _ in range(3)]; me.from_pydata([(0, 0, a[0]), (a[1], 0, 0), (-a[1]*0.6, 0, -a[2]), (0, 0.022, 0)], [], [(0, 1, 2), (0, 3, 1), (1, 3, 2), (2, 3, 0)]); o = bpy.data.objects.new("prc", me); sc.collection.objects.link(o); o.data.materials.append(SIVI if i % 3 == 0 else mat("cam_p", (0.75, 0.9, 1.0), 0.1, 0.05, **{"Coat Weight": 1.0}) if i == 1 else PR[1][0].data.materials[0] if i > 1 else CAM); o.parent = k
        PR.append((o, R.uniform(0, 6.28), R.uniform(0.7, 2.2), R.uniform(-1.0, -0.3), R.uniform(-6, 6)))
    TK = 4.0
    CT = [tel("ctl", [(0.10*math.sin(j*2.1+i), -0.118+0.004*j, -0.42-0.08*j-0.12*i) for j in range(4)], 0.008, SEPET, ana=k) for i in range(3)]
    def h(t):
        g = yum(t, 0.3, TK-0.4); L = 0.22+1.27*g; TS.scale = (1, 1, L); TS.location.z = 0.10+L/2; guc(ISI, 0.8+1.6*yum(t, TK-0.6, TK-0.2)*(0.6+0.4*math.sin(t*14)))
        k.location.x = -0.25+(0.010*math.sin(t*70) if TK-1.2 < t < TK else 0); guc(SIVI, 0.10+0.35*g)
        for i, c in enumerate(CT): olc(c, 1 if TK-0.9+0.25*i < t < TK else 0)
        olc(T[0], 1 if t < TK else 0); w = t-TK
        for o, a, v, z, s in PR:
            if w <= 0 or w > 1.6: o.location = (0, 0, -9); olc(o, 0); continue
            y = v*w*0.9; o.location = (y*math.cos(a), -abs(y*math.sin(a))*0.6-0.05, z+0.5*w-1.9*w*w); o.rotation_euler = (s*w, s*w*0.7, a); olc(o, 1)
        if w > 0.02: q = w-0.02; KP.location = (0.75*q, -0.55*q, -0.6*q-3.2*q*q) if q < 1.2 else (0, 0, -9); KP.rotation_euler = (5*q, 3*q, 0)
        else: KP.location = (0, 0, 0); KP.rotation_euler = (0, 0, 0)
        fk(t, TK+0.10); sg(t, TK+0.28)
    IS0 = (0, 0, 1.8)
elif KARE in ("dagil", "duman"):
    IK = KARE == "duman"; XS = (-1.05, 1.05) if IK else (-1.55, 0.0, 1.55); tavan(5.6, 2.95); HB = []
    for i, x in enumerate(XS):
        k = bosk((x, 0, 3.02)); k.scale = (0.86 if IK else 0.66,)*3; b = baslik(k); ac = i == 1; gen, zy = (0.72, -3.45) if IK else (1.15, -4.55)
        HB.append((k, b, ac, sagnak(k, 230, -1.36, zy, gen, 0.044, 9, 0.8) if ac else None, fiskirik(k, 10, -0.02, -1.28) if ac else None))
    SP, SF = sepet(XS[1], -0.05)
    if not IK:
        HX = [simit("hl", 0.36, 0.022, (x, -0.1, 2.52), PARLA, (math.pi/2, 0, 0)) for x in (XS[0], XS[2])]
        def h(t):
            for k, b, ac, sg, fk in HB:
                if ac: olc(b[2][0], 0); b[1].location.z = -9; sg(t+2, 0); fk(t+2, 0)
            SF(t, 1-0.97*yum(t, 1.0, 5.2))
            for i, o in enumerate(HX): p = pop(t, 5.6+0.3*i, 0.5)*(1+0.04*math.sin(t*6)); o.scale = (max(p, .001), max(1.25*p, .001), max(p, .001))
    else:
        # solda dumanlı tava: kapalı kalır; sağda ateş: açılır
        TV = bosk((XS[0], -0.05, 0)); bag(silindir("ayak", 0.40, 0.50, (0, 0, 0.25), SEPET, 48, 0.03), TV); o = tor("tava", [(1e-4, 0.52), (0.40, 0.52), (0.50, 0.70), (0.46, 0.70), (0.37, 0.56), (1e-4, 0.56)], DOKME, 56); o.parent = TV; bag(kutu("sap", (0.62, 0.10, 0.06), (-0.76, 0, 0.67), DOKME, 0.02), TV)
        R = random.Random(12); DU = [(kure("dmn", R.uniform(0.10, 0.19), (0, 0, -9), DUM, 14), R.random(), R.uniform(0, 6.28), R.uniform(0.4, 1.0)) for _ in range(64)]
        HX = simit("hl", 0.42, 0.024, (XS[0], -0.12, 2.42), PARLA, (math.pi/2, 0, 0))
        def h(t):
            for o, f, a, q in DU:
                u = (t*0.22+f) % 1; acik = t*0.22 > f*0.55-0.1; r = (0.10+0.42*u**1.3)*q; o.location = (XS[0]+r*math.cos(a+u*2), -0.05+r*math.sin(a+u*2)*0.7+0.18, 0.72+2.05*u); olc(o, (0.6+1.6*u)*min(1, u*6)*min(1, (1-u)*5) if acik else 0)
            p = pop(t, 2.0, 0.5)*(1+0.04*math.sin(t*6)); HX.scale = (max(p, .001), max(1.35*p, .001), max(p, .001))
            SF(t, yum(t, 1.6, 2.4)*(1-0.9*yum(t, 5.0, 8.0))); k, b, ac, sg, fk = HB[1]; TA = 3.4; olc(b[2][0], 1 if t < TA else 0); b[1].location.z = 0 if t < TA else -9; sg(t, TA+0.15); fk(t, TA)
    IS0 = (0, 0, 1.8)
HAREKET.append(h)
def hareket(scene, *a):
    for h in HAREKET: h((scene.frame_current-1)/24.0)
dunya("studio.exr" if os.path.exists(HDRI+"studio.exr") else "interior.exr", 0.42, 0.8)
sc.view_settings.exposure = -0.6
X, Y, Z = IS0
alan_isik((X-3.2, Y-4.2, Z+3.2), IS0, 240, 2.4); alan_isik((X+3.8, Y-2.8, Z+1.4), IS0, 130, 2.0, (1.0, 0.92, 0.85)); alan_isik((X+0.5, Y+2.6, Z+3.6), IS0, 150, 2.0, (0.85, 0.92, 1.0))
KAMERA = {
    "film": ((0.6, -8.6, 2.0), (0, 0, 1.85), 42, None), "boru": ((-0.9, -6.6, 2.0), (0, 0, 1.85), 42, None), "tup": ((0.6, -6.6, 1.9), (0, 0, 1.65), 42, None),
    "kiril": ((-0.7, -7.2, 1.7), (0.15, 0, 1.8), 42, None), "dagil": ((0.7, -9.2, 2.1), (0, 0, 1.8), 42, None), "duman": ((-0.5, -8.6, 2.1), (0, 0, 1.75), 42, None),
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
