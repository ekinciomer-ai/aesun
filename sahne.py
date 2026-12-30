"""Kozmos Lab - Ben robot degilim kutusu: tamamen kodla (Blender/Cycles) gercekci 3D sahne.
Kullanim: python3 sahne.py <kare: tik|sinav|el|iz|puan|sahte> <cikti.png> [olcek=1.0] [ornek=128]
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
if KARE == "tik":
    W = pencere(2.3, 2.15); W.location = (0, 0.30, 1.85); cizgiler(W, 1.9, 2, 0.52, 0.15, ACIKG, -0.055, kal=0.07); K, KR = kutucuk(1.96, 0.72); K.parent = W; K.location = (0, -0.10, -0.20)
    dik(levha("dgm", 0.9, 0.20, 0.04, 0.08, (0, -0.06, -0.80), MAVI, 0.008), W); T = onay(K, (KR[0], -0.14, 0.01), 1.0); C = imlec(0.95); R, RK, RL, RG = robot(1.02); C2 = imlec(0.62, TURN)
    def h(t):
        e = ease((t-0.3)/1.4); bx, bz = -0.62, 1.60; ge = ease((t-3.3)/0.9); C.location = (1.05-1.67*e+0.55*ge, -0.55-0.12*(1 if 1.85 < t < 2.05 else 0)*-1, 0.75+(bz-0.75)*e+0.22*math.sin(e*3.1)-0.6*ge)
        s = 0.95*(0.86 if 1.8 < t < 2.05 else 1)*(1-0.999*ease((t-3.9)/0.5)); C.scale = (s, s, s); p = pop(t, 2.0); T.scale = (p, p, p)
        r = ease((t-4.2)/1.0); R.location = (0.80, -0.75, -1.9+1.9*r); R.rotation_euler = (0, 0, 0.28-0.06*math.sin(t*1.6)); RK.rotation_euler = (0.05*math.sin(t*2.1), 0, 0.30*math.sin(t*1.2)+0.25)
        q = ease((t-5.4)/0.8); RL[0].rotation_euler = (0, 1.95*q, 0); RL[1].rotation_euler = (0, -0.15*math.sin(t*3), 0); goz_kirp(RG, t)
        v = pop(t, 6.0)*0.62; v *= 0.86 if 7.0 < t < 7.2 else 1; C2.scale = (max(v, 0.001),)*3; m = ease((t-6.1)/0.8); C2.location = (0.10-0.72*m, -0.95, 1.22+0.36*m)
elif KARE == "sinav":
    W = pencere(2.35, 2.5); W.location = (0, 0.30, 1.65); K, KR = kutucuk(1.5, 0.56); K.parent = W; K.location = (0.28, -0.10, 0.52); T = onay(K, (KR[0], -0.13, 0.01), 0.8)
    YOL = insan_yolu(-0.80, 0.55, -0.18, 2.17, 0.0); YOL = [(-0.85+0.67*u+0.72*math.sin(u*math.pi)*(1-0.35*u)+0.04*math.sin(u*40), 0.55+1.62*u+0.10*math.sin(u*2*math.pi)) for u in [i/70 for i in range(71)]]
    KB = bos((0, 0.12, 0)); B = boncuk(YOL, MP, 0.036, ana=KB); C = imlec(0.72); M, MS = mercek((0, -0.55, 1)); M.scale = (0.9, 0.9, 0.9)
    def h(t):
        u = ease((t-0.2)/2.4); x, z = nokta(YOL, min(u, 0.999)); C.location = (x, -0.12, z); akis(B, u); p = pop(t, 2.7); T.scale = (p, p, p); s = 0.72*(0.86 if 2.55 < t < 2.8 else 1); C.scale = (s, s, s)
        v = ease((t-3.2)/0.7); w = 0.5+0.46*math.sin((t-3.9)*1.15-math.pi/2) if t > 3.9 else 0.04; mx, mz = nokta(YOL, min(max(w, 0.02), 0.97)); M.location = (mx+1.6*(1-v), -0.52, mz-0.9*(1-v)); M.rotation_euler = (0, 0.06*math.sin(t*2), 0)
        for i, o in enumerate(B):
            if t > 3.6: d = math.hypot(o.location.x-mx, o.location.z-mz); g = 1+0.75*max(0, 1-d/0.36)*v; o.scale = (g, g, g)
elif KARE == "el":
    PN = []
    for i, (z, r) in enumerate(((2.12, MAVI), (0.83, TURN))):
        k = bos((0, 0.25, z)); dik(levha(ad("sr"), 2.45, 1.16, 0.10, 0.10, (0, 0, 0), BEYAZ, 0.015), k); dik(levha(ad("sr2"), 2.45, 0.09, 0.12, 0.04, (0, -0.01, -0.56), r, 0.005), k); PN.append(k)
        dik(levha(ad("hd"), 0.40, 0.40, 0.05, 0.06, (0.86, -0.075, 0.0), GRI, 0.01), k); dik(levha(ad("hd2"), 0.33, 0.33, 0.05, 0.05, (0.86, -0.085, 0.0), BEYAZ, 0.008), k)
    I = kisi((-0.98, -0.05, 1.62), MAVI, 0.72); R, RK, RL, RG = robot(0.46); R.location = (-0.98, -0.05, 0.36); RG2 = RG
    Y1 = [(-0.66+1.62*u+(0.0), 2.12+0.30*math.sin(u*math.pi*1.7)*(1-0.55*u)+0.030*math.sin(u*46)) for u in [i/60 for i in range(61)]]+[(1.02+0.06*math.sin(a), 2.17+0.14*math.sin(a*0.5)*1.0) for a in [i*0.35 for i in range(1, 8)]]+[(1.0-0.14*u, 2.30-0.17*u) for u in [i/8 for i in range(1, 9)]]
    Y2 = [(-0.62, 0.83), (0.86, 0.83)]; k1 = bos((0, 0.12, 0)); B1 = boncuk(Y1, MP, 0.030, ana=k1); B2 = boncuk(Y2, TP, 0.030, ana=k1); C1 = imlec(0.55); C2 = imlec(0.55, TURN)
    T1 = onay(PN[0], (0.86, -0.14, 0.01), 0.85); T2 = onay(PN[1], (0.86, -0.14, 0.01), 0.85, TP)
    def h(t):
        u = 0.62*ease((t-0.4)/2.6)+0.24*ease((t-3.0)/1.5)+0.14*ease((t-4.9)/1.0); x, z = nokta(Y1, min(u, 0.999)); tr = 0.012*math.sin(t*23) if u < 0.99 else 0; C1.location = (x, -0.10, z+tr); akis(B1, u); p = pop(t, 6.0); T1.scale = (p, p, p)
        v = min(max((t-6.9)/0.75, 0), 1); C2.location = (Y2[0][0]+1.48*v, -0.10, 0.83); akis(B2, v); p = pop(t, 7.75); T2.scale = (p, p, p); I.rotation_euler = (0, 0.05*math.sin(t*2.3), 0); RK.rotation_euler = (0, 0, 0.35*math.sin(t*1.4)*(1-ease((t-6.4)/0.4))+0.5*ease((t-6.4)/0.4)); goz_kirp(RG2, t)
elif KARE == "iz":
    W = pencere(2.35, 2.6); W.location = (0, 0.30, 1.65); K, KR = kutucuk(1.5, 0.50); K.parent = W; K.location = (0, -0.10, -0.92); T = [kurabiye(W, (x, -0.12, z), r, i+1) for i, (x, z, r) in enumerate(((-0.72, 0.62, 0.24), (0.02, 0.72, 0.20), (0.74, 0.58, 0.25), (-0.36, 0.08, 0.21), (0.40, 0.02, 0.23)))]
    ST = bos((0.80, -0.10, -0.42)); ST.parent = W
    C = imlec(0.62); M, MS = mercek((0, -0.6, 1)); G = bos(); G.parent = M; ak = kure("ak", 0.235, (0, 0.02, 0), BEYAZ, 48); ak.scale = (1, 0.35, 0.72); ak.parent = G; ir = dik(silindir("ir", 0.115, 0.04, (0, -0.075, 0), MP, 40), G); bb = dik(silindir("bb", 0.055, 0.04, (0, -0.10, 0), SIYAH, 32), G)
    D = [(-0.72, 2.27), (0.02, 2.37), (0.74, 2.23), (0.40, 1.67), (-0.36, 1.73)]
    def h(t):
        C.location = (0.95+0.05*math.sin(t*1.7), -0.30, 0.52+0.04*math.sin(t*2.3)); M.scale = (0.86,)*3
        a = ease((t-0.5)/0.8); q = min(max((t-2.4)/1.35, 0), 4.0); i = min(int(q), 3); f = ease((q-i)/0.55) if q < 4 else 1; x = D[i][0]+(D[i+1][0]-D[i][0])*f; z = D[i][1]+(D[i+1][1]-D[i][1])*f; M.location = (x-1.7*(1-a), -0.55, z+0.02*math.sin(t*3))
        G.scale = (1, 1, 0.08) if (t % 2.9) < 0.12 else (1, 1, 1)
        for o in (ir, bb): o.location.x = 0.05*math.sin(t*2.4); o.location.z = 0.02*math.sin(t*1.7)
        for j, o in enumerate(T): p = pop(t, 1.2+j*0.28); n = [0, 1, 2, 4, 3][j]; y = 1+0.16*max(0, 1-abs(q-n)/0.45) if t > 2.4 else 1; o.scale = (p*y,)*3; o.rotation_euler = (0, 0.12*math.sin(t*1.1+j), 0)
elif KARE == "puan":
    GP = bos((0, 0.30, 1.98)); dik(silindir("kd", 0.98, 0.14, (0, 0, 0), BEYAZ, 96, 0.03), GP); s_ = simit("kdh", 0.98, 0.07, (0, -0.02, 0), METAL, (math.pi/2, 0, 0)); s_.parent = GP
    for a0, a1, m in ((200, 128, KP), (124, 64, SARI), (60, -20, YP)): t_ = tel(ad("yay"), [(0.74*math.cos(math.radians(a0+(a1-a0)*i/24)), -0.09, 0.74*math.sin(math.radians(a0+(a1-a0)*i/24))) for i in range(25)], 0.075, m, ana=GP)
    N = bos((0, -0.16, 0)); N.parent = GP; sekil([(-0.05, -0.10), (0.05, -0.10), (0.018, 0.66), (-0.018, 0.66)], 0.05, GECE, N); dik(silindir("gb", 0.10, 0.10, (0, -0.02, 0), GOVDE, 40, 0.02), N)
    # ipuçları: yol, kurabiye, saat
    IP = []
    for i in range(3):
        k = bos(); dik(silindir(ad("jt"), 0.27, 0.07, (0, 0, 0), (MAVI, TURK, TAS[4])[i], 56, 0.015), k)
        if i == 0: tel(ad("jy"), [(-0.16+0.32*u, -0.05, 0.09*math.sin(u*7)) for u in [j/20 for j in range(21)]], 0.02, BEYAZ, ana=k)
        elif i == 1: kurabiye(k, (0, -0.06, 0), 0.17, 2)
        else: dik(silindir("sa", 0.18, 0.03, (0, -0.045, 0), BEYAZ, 48), k); tel("s1", [(0, -0.07, 0.12), (0, -0.07, 0), (0.09, -0.07, -0.03)], 0.014, GECE, ana=k)
        IP.append(k)
    OK_ = bos((0, -0.25, 0.62)); dik(silindir("ok", 0.36, 0.10, (0, 0, 0), YESIL, 64, 0.02), OK_); onay(OK_, (-0.02, -0.08, -0.01), 1.15, BEYAZ)
    PZ = bos((0, -0.35, 0.98)); dik(levha("pz", 1.66, 1.66, 0.08, 0.06, (0, 0.03, 0), MAVI, 0.012), PZ); KT = []; SC = {0: 1, 2: 1, 4: 1, 7: 1}
    for i in range(9):
        x, z = (i % 3-1)*0.52, (1-i//3)*0.52; k = bos((x, -0.03, z)); k.parent = PZ; dik(levha(ad("kt"), 0.48, 0.48, 0.05, 0.03, (0, 0, 0), mat(ad("gk"), (0.55, 0.78, 0.95), 0, 0.5), 0.006), k); dik(levha(ad("ky"), 0.48, 0.15, 0.055, 0.02, (0, -0.002, -0.165), GRI if i in SC else YESIL, 0.004), k)
        if i in SC:   # trafik lambası
            dik(levha(ad("tl"), 0.13, 0.31, 0.06, 0.03, (0, -0.045, 0.05), GECE, 0.006), k)
            for j, m in enumerate((KP, SARI, YP)): dik(silindir(ad("tn"), 0.038, 0.03, (0, -0.085, 0.145-j*0.095), m, 24), k)
        elif i % 2: silindir(ad("gv"), 0.022, 0.16, (0, -0.05, -0.06), KURAB, 16).parent = k; kure(ad("yp"), 0.12, (0, -0.06, 0.08), YESIL, 24).parent = k
        else:
            dik(levha(ad("ev"), 0.24, 0.17, 0.06, 0.01, (0, -0.045, -0.02), KAGIT, 0.004), k); sekil([(-0.16, 0), (0.16, 0), (0, 0.13)], 0.07, KIRM, k, (0, -0.05, 0.065), 0.004)
        sr = onay(k, (0.13, -0.13, 0.13), 0.42, YP, 0.075) if i in SC else None; KT.append((k, sr))
    def h(t):
        for i, k in enumerate(IP):
            a = 0.2+i*0.55; e = ease((t-a)/0.6); f = ease((t-a-0.95)/0.6); x = (i-1)*0.75; k.location = (x*(1-f), -0.35-0.1*f, 0.60+1.35*f+0.5*(1-e)*-1); s = max(0.001, pop(t, a)*(1-0.999*ease((t-a-1.3)/0.3))); k.scale = (s, s, s)
        p = ease((t-1.2)/1.8); aci = 1.75*(1-p)-1.15*p+0.05*math.sin(t*6)*(1 if t < 5.4 else 0.6); y = ease((t-5.4)/0.9); aci = aci*(1-y)+(0.10+0.07*math.sin(t*3.1))*y; N.rotation_euler = (0, -aci, 0)
        s = pop(t, 3.3)*(1-0.999*ease((t-5.2)/0.35)); OK_.scale = (max(s, 0.001),)*3; OK_.rotation_euler = (0, 0, 0.18*math.sin(t*2))
        z = ease((t-6.0)/0.8); s = max(z, 0.001); PZ.scale = (s, s, s); PZ.location = (0, -0.45, 0.35+0.57*z); GP.location = (0, 0.30, 1.98+0.35*z); g = 1-0.28*z; GP.scale = (g, g, g); n = 0
        for i, (k, sr) in enumerate(KT):
            if sr: q = pop(t, 7.3+n*0.5); sr.scale = (q, q, q); k.scale = (1-0.10*min(q, 1),)*3; n += 1
elif KARE == "sahte":
    W = pencere(2.35, 2.45, KIRM); W.location = (0, 0.30, 1.62); K, KR = kutucuk(1.96, 0.62, True); K.parent = W; K.location = (0, -0.10, 0.50)
    PA = bos((0, -0.12, -0.12)); PA.parent = W; dik(levha("kmt", 1.96, 0.50, 0.06, 0.06, (0, 0, 0), GECE, 0.012), PA); tel("ok1", [(-0.84, -0.05, 0.08), (-0.74, -0.05, 0.0), (-0.84, -0.05, -0.08)], 0.018, YP, ana=PA)
    KH = [dik(levha(ad("kh"), w_, 0.07, 0.03, 0.03, (x_+w_/2, -0.045, 0), YP, 0.003), PA) for x_, w_ in ((-0.62, 0.26), (-0.30, 0.42), (0.18, 0.18), (0.42, 0.40))]
    IN = bos((0, -0.12, -0.78)); IN.parent = W; dik(levha("ind", 1.96, 0.46, 0.06, 0.08, (0, 0, 0), SARI, 0.012), IN); OKI = sekil([(-0.05, 0.16), (0.05, 0.16), (0.05, 0.02), (0.13, 0.02), (0, -0.12), (-0.13, 0.02), (-0.05, 0.02)], 0.05, GECE, IN, (0, -0.06, 0.0), 0.006); dik(levha("tb", 0.36, 0.045, 0.05, 0.02, (0, -0.06, -0.165), GECE, 0.004), IN)
    KX = bos((W.location.x+1.0, 0.18, 2.69)); dik(silindir("kx", 0.15, 0.06, (0, 0, 0), BEYAZ, 48, 0.01), KX)
    for sg in (-1, 1): tel("x", [(-0.07, -0.05, -0.07*sg), (0.07, -0.05, 0.07*sg)], 0.022, KP, ana=KX)
    U = bos((0, -0.75, 1.62)); sekil([(-0.62, -0.50), (0.62, -0.50), (0, 0.60)], 0.12, KIRM, U, (0, 0, 0), 0.05); sekil([(-0.47, -0.41), (0.47, -0.41), (0, 0.42)], 0.06, BEYAZ, U, (0, -0.06, 0), 0.03); dik(levha("un", 0.10, 0.36, 0.05, 0.045, (0, -0.11, 0.0), KIRM, 0.01), U); dik(silindir("un2", 0.058, 0.05, (0, -0.11, -0.28), KIRM, 32, 0.008), U)
    C = imlec(0.75); GR, KR2 = kutucuk(2.0, 0.74); GT = onay(GR, (KR2[0], -0.14, 0.01), 1.0); INS = kisi((0, 0.25, 0.0), MAVI, 1.35)
    def h(t):
        s = pop(t, 0.7)*(1-0.999*ease((t-2.2)/0.35)); U.scale = (max(s, 0.001),)*3; U.rotation_euler = (0, 0.07*math.sin(t*9), 0)
        for i, o in enumerate(KH): q = ease((t-2.7-i*0.35)/0.25); o.scale = (max(q, 0.001), 1, 1)
        p = 1+0.10*max(0, math.sin((t-4.4)*5))*(1 if 4.4 < t < 6.4 else 0); IN.scale = (p, p, p); OKI.location.z = 0.03*math.sin(t*5)
        c = ease((t-8.5)/0.55); g = max(1-c, 0.001); W.scale = (g, g, g); W.location = (1.0*c, 0.30, 1.62+1.05*c); q = max(1-ease((t-8.7)/0.4), 0.001); r = q*(1+0.15*max(0, math.sin(t*5))*(1 if t > 6.6 else 0)); KX.scale = (r, r, r)
        a = ease((t-3.0)/1.2); b = ease((t-6.9)/1.1); d = ease((t-9.0)/0.5); C.location = (0.9-0.75*a+0.85*b, -0.55, 0.30+0.62*a+1.76*b); v = 0.75*(0.85 if 8.2 < t < 8.45 else 1)*(1-0.999*d); C.scale = (max(v, 0.001),)*3
        e = pop(t, 9.4, 0.6); GR.scale = (e, e, e); GR.location = (0, -0.15, 2.15); e2 = pop(t, 10.1); GT.scale = (e2, e2, e2); e3 = ease((t-9.5)/0.7); INS.location = (0, 0.25, -1.6+1.75*e3); INS.rotation_euler = (0, 0.06*math.sin(t*2.4), 0)
HAREKET.append(h)
IS0 = (0, 0, 1.45)
def hareket(scene, *a):
    for h in HAREKET: h((scene.frame_current-1)/24.0)
dunya("studio.exr" if os.path.exists(HDRI+"studio.exr") else "interior.exr", 0.42, 0.8)
sc.view_settings.exposure = -0.6
X, Y, Z = IS0
alan_isik((X-3.2, Y-4.2, Z+3.2), IS0, 240, 2.4); alan_isik((X+3.8, Y-2.8, Z+1.4), IS0, 130, 2.0, (1.0, 0.92, 0.85)); alan_isik((X+0.5, Y+2.6, Z+3.6), IS0, 150, 2.0, (0.85, 0.92, 1.0))
KAMERA = {
    "tik": ((0.7, -6.6, 2.2), (0, 0, 1.45), 42, None), "sinav": ((-0.7, -6.2, 2.3), (0, 0, 1.55), 42, None), "el": ((0.6, -6.4, 2.2), (0, 0, 1.45), 42, None),
    "iz": ((0.7, -6.3, 2.2), (0, 0, 1.55), 42, None), "puan": ((-0.6, -6.6, 2.2), (0, 0, 1.45), 42, None), "sahte": ((0.6, -6.4, 2.2), (0, 0, 1.5), 42, None),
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
