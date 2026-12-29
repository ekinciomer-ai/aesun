"""Kozmos Lab - Kırıcı delici betonu nasıl deler: tamamen kodla (Blender/Cycles) gercekci 3D sahne.
Kullanim: python3 sahne.py <kare: siradan|kir|iki|hava|darbe|bak> <cikti.png> [olcek=1.0] [ornek=128]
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
# ======================= KIRICI DELİCİ MATKAP =======================
# Birim: 1 = 10 cm (makine ölçekli). Eksen x boyunca, uç +x'e bakar; kareler: siradan | kir | iki | hava | darbe | bak
import random
SARI = mat("sari", (0.90, 0.50, 0.02), 0.0, 0.32, **{"Coat Weight": 0.5}); SIYAH = mat("siyah", (0.012, 0.012, 0.015), 0.0, 0.42)
MAVI = TAS[0]; TUR = TAS[1]; KIRM = mat("kirmizi_m", (0.70, 0.02, 0.02), 0.0, 0.3, **{"Coat Weight": 0.5}); BAKIR = mat("bakir", (0.85, 0.35, 0.12), 0.9, 0.28)
YESIL = mat("yesil_m", (0.02, 0.50, 0.16), 0.0, 0.3, **{"Coat Weight": 0.5}); CAM = mat("cam", (0.85, 0.93, 1.0), 0.0, 0.03, **{"Alpha": 0.05, "Coat Weight": 1.0})
IC = mat("ic", (0.10, 0.12, 0.16), 0.2, 0.5); TOZ = mat("toz", (0.55, 0.54, 0.52), 0.0, 0.9); DELIK = mat("delik", (0.05, 0.045, 0.04), 0.0, 0.9)
OKM = isikli("okm", (1.0, 0.22, 0.01), 0.35); OKY = isikli("oky", (0.05, 0.85, 0.25), 1.0)
HAVA = mat("hava", (0.35, 0.75, 1.0), 0.0, 0.3, **{"Alpha": 0.32, "Emission Color": (0.2, 0.6, 1.0, 1), "Emission Strength": 0.5}); TANE = isikli("tane", (0.35, 0.75, 1.0), 1.5)
def beton_mat():
    m = mat("beton", (0.52, 0.51, 0.49), 0.0, 0.88); nt = m.node_tree; b = nt.nodes["Principled BSDF"]; L = nt.links.new
    tc = nt.nodes.new("ShaderNodeTexCoord"); n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = 7; n.inputs["Detail"].default_value = 9
    r = nt.nodes.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].position = 0.3; r.color_ramp.elements[0].color = (0.33, 0.32, 0.31, 1); r.color_ramp.elements[1].position = 0.7; r.color_ramp.elements[1].color = (0.60, 0.59, 0.56, 1)
    L(tc.outputs["Object"], n.inputs["Vector"]); L(n.outputs["Fac"], r.inputs["Fac"]); L(r.outputs["Color"], b.inputs["Base Color"])
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.35; bp.inputs["Distance"].default_value = 0.03; L(n.outputs["Fac"], bp.inputs["Height"]); L(bp.outputs["Normal"], b.inputs["Normal"]); return m
BETON = beton_mat(); CAKIL = [mat(f"ck{i}", c, 0.0, 0.6) for i, c in enumerate([(0.30, 0.31, 0.33), (0.62, 0.58, 0.50), (0.42, 0.36, 0.31), (0.72, 0.71, 0.69)])]
YOK3 = (0.001,)*3
def ad(p): return f"{p}{len(bpy.data.objects)}"
def bagla(o, k): o.parent = k; return o
def dik(o, ana=None): o.rotation_euler = (math.pi/2, 0, 0); o.parent = ana; return o
def yat(o, ana=None): o.rotation_euler = (0, math.pi/2, 0); o.parent = ana; return o        # z ekseni -> x
def lp(x, a, b): return a+(b-a)*x
def ara(t, *K):
    """K: (zaman, değer) düğümleri, yumuşak geçiş"""
    if t <= K[0][0]: return K[0][1]
    for (a, u), (b, v) in zip(K, K[1:]):
        if t <= b: return u+(v-u)*ease((t-a)/(b-a))
    return K[-1][1]
def duvar(x0, w, h, konum=(0, 0, 0), n=60, tohum=3, bosluk=()):
    """kesit yüzü y=0'da olan beton duvar; sol yüzü x0'da"""
    R = random.Random(tohum); k = bos(konum); bagla(kutu(ad("dv"), (w, 0.9, h), (x0+w/2, 0.45, h/2), BETON, 0.012), k)
    for i in range(n):
        x, z, r = x0+0.07+R.random()*(w-0.12), 0.07+R.random()*(h-0.14), R.uniform(0.025, 0.085)
        if any(abs(z-b) < 0.16 for b in bosluk): r *= 0.45
        o = kure(ad("ck"), r, (x, 0.0, z), CAKIL[R.randrange(4)], 14); o.scale = (1, 0.12, R.uniform(0.6, 0.95)); o.rotation_euler = (0, R.random()*3, 0); o.parent = k
    return k
def uc(L=1.0, r=0.075, m=None):
    """burgulu matkap ucu: x=0'dan L'ye; kök x ekseni çevresinde döner"""
    k = bos(); m = m or CELIK_PARLAK; bagla(yat(silindir(ad("ug"), r*0.62, L-0.04, (L/2-0.02, 0, 0), METAL, 32)), k); n = int(L*110)
    for f in (0, math.pi): tel(ad("ub"), [(0.10+(L-0.14)*i/n, r*0.72*math.cos(f+i*0.21), r*0.72*math.sin(f+i*0.21)) for i in range(n+1)], r*0.34, m, ana=k)
    bagla(kutu(ad("ut"), (0.07, r*2.25, r*0.5), (L-0.015, 0, 0), IC, 0.008), k); return k
def disli(R, n, m, t=0.10, dh=0.045):
    """yüzü -y'ye bakan dişli"""
    P = []
    for i in range(n):
        for u, r in ((0.0, R), (0.28, R), (0.40, R+dh), (0.68, R+dh)): a = 2*math.pi*(i+u)/n; P.append((r*math.cos(a), r*math.sin(a)))
    me = bpy.data.meshes.new(ad("ds")); bm = bmesh.new(); f = bm.faces.new([bm.verts.new((x, y, -t/2)) for x, y in P]); e = bmesh.ops.extrude_face_region(bm, geom=[f])
    bmesh.ops.translate(bm, vec=(0, 0, t), verts=[v for v in e["geom"] if isinstance(v, bmesh.types.BMVert)]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(ad("ds"), me); sc.collection.objects.link(o); o.data.materials.append(m); b = o.modifiers.new("p", "BEVEL"); b.width = 0.006; b.segments = 2; b.limit_method = "ANGLE"
    k = bos(); dik(o, k)
    for i in range(5): a = 2*math.pi*i/5; dik(silindir(ad("dd"), R*0.17, t+0.012, (R*0.60*math.cos(a), 0, R*0.60*math.sin(a)), IC, 24), k)
    return k
def ok(P, kal, m, uc_=2.6, cift=False):
    """yol boyunca kalın ok"""
    k = bos(); tel(ad("ok"), P, kal, m, ana=k)
    for A, B in [(P[-2], P[-1])]+([(P[1], P[0])] if cift else []):
        d = (Vector(B)-Vector(A)).normalized(); bpy.ops.mesh.primitive_cone_add(radius1=kal*uc_, depth=kal*uc_*1.9, location=Vector(B)+d*kal*uc_*0.8, rotation=d.to_track_quat("Z", "Y").to_euler()); o = bpy.context.object; o.data.materials.append(m); o.parent = k
    return k
def kulp(k, yan=True):
    """arka D tutamak + siyah lastik"""
    tel(ad("kt"), [(-1.72, 0, 0.16), (-1.95, 0, 0.13), (-2.12, 0, 0.0), (-2.17, 0, -0.2), (-2.17, 0, -0.62), (-2.12, 0, -0.80), (-1.95, 0, -0.93), (-1.70, 0, -0.95)], 0.095, SIYAH, ana=k)
    bagla(kutu(ad("tk"), (0.06, 0.09, 0.26), (-2.06, 0, -0.25), KIRM, 0.02), k)
def makine(kesit):
    """kök k; dönen parçalar d sözlüğünde. Kesitte ön yarı (y<0) açıktır."""
    k = bos(); d = {"k": k}
    g = ad("gv"); 
    if kesit: YARIM.add(g)
    P = [(0.24, 0.62), (0.31, 0.60), (0.37, 0.48), (0.40, 0.30), (0.40, -1.02), (0.36, -1.10), (0.31, -1.10), (0.31, 0.44), (0.24, 0.52), (0.24, 0.62)]
    yat(tor(g, P, SARI, 96), k)
    if kesit:
        s = ad("sl"); YARIM.add(s); yat(tor(s, [(0.245, 0.36), (0.285, 0.36), (0.285, -1.04), (0.245, -1.04), (0.245, 0.36)], CELIK, 96), k)
        dik(levha(ad("ar"), 0.98, 1.66, 0.10, 0.22, (-1.42, 0.36, -0.42), SARI, 0.03), k); dik(levha(ad("ai"), 0.86, 1.54, 0.03, 0.17, (-1.42, 0.30, -0.42), IC, 0.005), k)
        P_ = [(-1.42+x*1.0, 0.16, -0.42+y) for x, y in yol_dikdortgen(0.94, 1.62, 0.21)]; i0 = next(i for i, p in enumerate(P_) if p[0] < -1.3); P_ = P_[i0:]+P_[:i0]          # ağız: sağ üstte silindire açık
        Q = [p for p in P_ if not (p[0] > -1.02 and p[2] > -0.38)]; j = max(range(len(Q)-1), key=lambda i: math.dist(Q[i], Q[i+1])); Q = Q[j+1:]+Q[:j+1]; t_ = tel(ad("ck"), Q, 0.05, SARI, ana=k); t_.scale = (1, 1, 1)
        # krank + dişli + motor
        d["kr"] = K = bagla(disli(0.27, 22, METAL), k); K.location = (-1.36, 0.10, 0.0); dik(silindir(ad("kd"), 0.17, 0.07, (0, -0.08, 0), BEYAZ, 48, 0.01), K)
        d["pim"] = dik(silindir(ad("pm"), 0.04, 0.16, (0.13, -0.15, 0), KIRM, 24, 0.006), K); d["pn"] = N = bagla(disli(0.12, 10, BAKIR), k); N.location = (-1.36, 0.10, -0.435)
        S = bos((-1.36, 0.14, -0.86)); S.parent = k; dik(silindir(ad("st"), 0.40, 0.20, (0, 0.06, 0), IC, 72, 0.02), S); s_ = simit(ad("sr"), 0.37, 0.045, (0, -0.06, 0), CELIK, (math.pi/2, 0, 0)); s_.parent = S
        for i in range(8): a = 2*math.pi*(i+0.5)/8; o = simit(ad("bb"), 0.062, 0.024, (0.285*math.cos(a), -0.07, 0.285*math.sin(a)), BAKIR, (math.pi/2, 0, 0)); o.parent = S
        d["rt"] = R = bos((0, -0.06, 0)); R.parent = S; dik(silindir(ad("ro"), 0.175, 0.10, (0, 0, 0), METAL, 48, 0.012), R); dik(silindir(ad("ml"), 0.05, 0.16, (0, 0, 0), CELIK_PARLAK, 32), R)
        for i in range(6): a = 2*math.pi*i/6; dik(silindir(ad("rg"), 0.032, 0.11, (0.12*math.cos(a), 0, 0.12*math.sin(a)), BAKIR, 20), R)
        # pistonlar: arka mavi (kök = merkez), ön kırmızı serbest
        d["pa"] = A = bos(); A.parent = k; yat(silindir(ad("pa"), 0.235, 0.28, (0, 0, 0), MAVI, 72, 0.015), A); s_ = simit(ad("sg"), 0.232, 0.014, (0.07, 0, 0), SIYAH, (0, math.pi/2, 0)); s_.parent = A
        d["po"] = O = bos(); O.parent = k; yat(silindir(ad("po"), 0.235, 0.34, (0, 0, 0), KIRM, 72, 0.02), O); s_ = simit(ad("sg"), 0.232, 0.014, (-0.09, 0, 0), SIYAH, (0, math.pi/2, 0)); s_.parent = O
        d["kol"] = silindir(ad("bk"), 0.045, 1.0, (0, 0, 0), BAKIR, 24); d["kol"].parent = k; d["hv"] = h_ = silindir(ad("hv"), 0.232, 1.0, (0, 0, 0), HAVA, 64); h_.rotation_euler = (0, math.pi/2, 0); h_.parent = k
    else:
        dik(levha(ad("ar"), 0.98, 1.66, 0.62, 0.24, (-1.42, 0, -0.42), SARI, 0.07), k); dik(levha(ad("ap"), 0.60, 0.62, 0.66, 0.14, (-1.42, 0, -0.82), SIYAH, 0.03), k)
        for i in range(5): bagla(kutu(ad("hz"), (0.42, 0.02, 0.045), (-1.42, -0.335, -0.62-0.10*i), GRI, 0.008), k)
        dik(levha(ad("et"), 0.52, 0.16, 0.02, 0.05, (-1.42, -0.315, 0.02), SIYAH, 0.004), k); yat(silindir(ad("bl"), 0.412, 0.10, (-0.15, 0, 0), SIYAH, 72, 0.02), k)
        bagla(silindir(ad("yk"), 0.075, 0.62, (0.16, 0, -0.70), SIYAH, 32, 0.03), k)
    kulp(k); yat(tor(ad("mn"), [(0.0, 0.50), (0.235, 0.50), (0.25, 0.62), (0.21, 0.80), (0.13, 0.98), (0.09, 1.0), (0.0, 1.0)], SIYAH, 64), k); s_ = simit(ad("mh"), 0.225, 0.025, (0.72, 0, 0), KIRM, (0, math.pi/2, 0)); s_.parent = k
    d["uc"] = U = uc(0.95); U.parent = k; U.location = (0.96, 0, 0)
    if kesit:   # sap: mandrenin içinden geçip silindire uzanan kısım görünür
        yat(silindir(ad("sp"), 0.085, 0.24, (-0.52, 0, 0), CELIK_PARLAK, 40, 0.01), U)
    return d
def dongu(p):
    """p: tur (0..1). Arka piston merkezi, ön piston merkezi, hız işareti. Aralarında hep hava kalır."""
    p %= 1.0; xa = -0.75-0.17*math.cos(2*math.pi*p)
    K = [(0.0, -0.34), (0.36, -0.39), (0.62, -0.02), (1.0, -0.34)]
    if p < 0.36: x = lp(ease(p/0.36), -0.34, -0.39)
    elif p < 0.62: x = lp(((p-0.36)/0.26)**1.8, -0.39, -0.02)
    else: x = lp(1-(1-(p-0.62)/0.38)**1.6, -0.02, -0.34)
    return xa, x+0.17
VUR = 0.62
def kur_ic(d, xa, xo, th, sicak=True):
    """iç parçaları yerleştir: xa/xo piston merkezleri, th krank açısı"""
    d["pa"].location = (xa, 0, 0); d["po"].location = (xo, 0, 0); d["kr"].rotation_euler = (0, th, 0); d["pn"].rotation_euler = (0, -th*2.25+0.3, 0); d["rt"].rotation_euler = (0, -th*2.25, 0)
    A = Vector((-1.36+0.13*math.cos(th), -0.12, -0.13*math.sin(th))); B = Vector((xa-0.10, -0.06, 0)); v = B-A; o = d["kol"]; o.location = (A+B)/2; o.rotation_euler = v.to_track_quat("Z", "Y").to_euler(); o.scale = (1, 1, v.length)
    a, b = xa+0.14, xo-0.17; g = max(b-a, 0.004); d["hv"].location = ((a+b)/2, 0, 0); d["hv"].scale = (1, 1, g); s = min(max((0.42-g)/0.32, 0), 1)
    for m, e in ((HAVA, 0.4+2.2*s), (TANE, 1.2+3*s)):
        n = m.node_tree.nodes["Principled BSDF"]; c = (lp(s, 0.15, 1.0), lp(s, 0.6, 0.30), lp(s, 1.0, 0.03), 1); n.inputs["Emission Color"].default_value = c; n.inputs["Emission Strength"].default_value = e; n.inputs["Base Color"].default_value = c
    HAVA.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = lp(s, 0.22, 0.60); return a, g
def krank(p): return math.pi-2*math.pi*p          # p=0: pim en geride
def kirinti(n, tohum=5, boy=(0.02, 0.055)):
    R = random.Random(tohum); L = []
    for i in range(n): o = kutu(ad("kn"), (R.uniform(*boy), R.uniform(*boy), R.uniform(*boy)), (0, 0, 0), [BETON, TOZ, CAKIL[3], CAKIL[0]][i % 4], 0.006, 2); L.append((o, R.random(), R.random(), R.random()))
    return L
def savur(L, t, yer, t0, t1, per=1.0, hiz=1.0, taban=0.03):
    """sürekli kırıntı akışı: her parça per saniyede bir yeniden doğar, -x'e savrulup düşer"""
    for i, (o, a, b, c) in enumerate(L):
        f = i/len(L)*per; u = (t-t0-f) % per if t > t0+f else -1; dog = t-u
        if u < 0 or dog > t1: o.scale = YOK3; continue
        x, y, z = yer(dog); vx = -(0.5+1.1*a)*hiz; vz = (0.2+1.3*b)*hiz; o.location = (x+vx*u, y-(0.15+0.8*c)*u, max(taban, z+vz*u-2.6*u*u)); o.rotation_euler = (u*9*a, u*8*b, u*7*c); q = max(0.001, 1-ease((u-per*0.75)/(per*0.25))); o.scale = (q, q, q)
if KARE == "siradan":
    # üstte sıradan matkap: uç döner, ilerlemez. Altta kırıcı delici: betona girer.
    duvar(0.70, 0.95, 3.1, n=95, bosluk=(2.36, 0.90)); M = bos((-0.54, 0, 2.36)); M.scale = (0.92,)*3
    yat(silindir("mg", 0.27, 0.86, (-0.28, 0, 0), TAS[2], 72, 0.05), M); yat(silindir("mb", 0.22, 0.14, (0.20, 0, 0), SIYAH, 64, 0.03), M); yat(tor("mm", [(0, 0.26), (0.15, 0.26), (0.15, 0.38), (0.06, 0.52), (0, 0.52)], IC, 48), M)
    q = dik(levha("mt", 0.26, 0.72, 0.24, 0.09, (-0.40, 0, -0.50), SIYAH, 0.03), M); q.rotation_euler = (math.pi/2, -0.16, 0); dik(levha("mp", 0.52, 0.22, 0.34, 0.06, (-0.46, 0, -0.93), TAS[2], 0.03), M); bagla(kutu("mk", (0.05, 0.08, 0.15), (-0.20, 0, -0.33), KIRM, 0.012), M)
    U1 = uc(0.72, 0.055); U1.parent = M; U1.location = (0.50, 0, 0)
    d = makine(False); d["k"].scale = (0.57,)*3; DL = silindir("dl", 0.062, 1.0, (0, 0, 0), DELIK, 32); DL.rotation_euler = (0, math.pi/2, 0); K1 = kirinti(34); K0 = kirinti(8, 9, (0.01, 0.022))
    X_ = bos(); [bagla(kutu(f"x{i}", (0.56, 0.09, 0.13), (0, 0, 0), KIRM, 0.03), X_) for i in (0, 1)]; X_.children[0].rotation_euler = (0, math.pi/4, 0); X_.children[1].rotation_euler = (0, -math.pi/4, 0)
    T0 = 5.6
    def h(t):
        a = ease((t-0.2)/0.9); ti = 0.006*math.sin(t*61)*(1 if 1.1 < t < 5.4 else 0); it = 0.03*abs(math.sin((t-1.2)*2.6)) if 1.2 < t < 5.4 else 0
        gr = 0.55*ease((t-5.2)/0.8); M.location = (-0.42-1.7*(1-a)-0.03+it*0.5-gr*0.4, 0, 2.36+ti); M.rotation_euler = (0, 0.012*math.sin(t*43)*(1.1 < t < 5.4), 0); U1.rotation_euler = (t*19, 0, 0)
        savur(K0, t, lambda s: (0.68, -0.02, 2.36), 1.3, 5.0, 0.9, 0.45)
        c = pop(t, 3.7, 0.45); X_.scale = (c,)*3; X_.location = (0.10, -0.45, 2.86); X_.rotation_euler = (0, 0, 0.12*math.sin(t*4))
        b = ease((t-T0+0.9)/0.9); g = min(max((t-T0)/3.2, 0), 1)*0.52; v = 0.012*math.sin(t*75) if t > T0 else 0; d["k"].location = (0.70-1.91*0.57-0.01-2.6*(1-b)+g+v, 0, 0.90); d["uc"].rotation_euler = (t*13, 0, 0)
        DL.scale = (1, 1, max(g, 0.002)) if g > 0.004 else YOK3; DL.location = (0.70+g/2, 0.03, 0.90); savur(K1, t, lambda s: (0.68, -0.03, 0.90), T0+0.1, 12, 0.85, 1.0)
    HAREKET.append(h); IS0 = (0, 0, 1.5)
elif KARE == "kir":
    # kazımak işe yaramaz; uç döner ve arkasından çekiç gibi dövülür
    duvar(0.75, 1.05, 2.9, n=95, bosluk=(1.45,)); Z0 = 1.45; KZ = bos(); bagla(dik(levha("ks", 0.62, 0.42, 0.03, 0.05, (-0.33, 0, 0), GRI, 0.008), None), KZ); yat(silindir("kh", 0.085, 0.72, (-0.98, 0, 0), KIRM, 40, 0.04), KZ)
    U = uc(1.0, 0.13); SP = yat(silindir("sap", 0.12, 0.34, (-0.12, 0, 0), GRI, 48, 0.02), U); C = bos(); yat(silindir("cb", 0.26, 0.42, (0, 0, 0), IC, 64, 0.04), C); yat(silindir("cy", 0.27, 0.10, (0.10, 0, 0), KIRM, 64, 0.02), C); silindir("cs", 0.055, 1.25, (-0.02, 0, -0.80), mat("ahsap", (0.50, 0.30, 0.13), 0.0, 0.5), 32, 0.02).parent = C
    OD = ok([(0, 0.36*math.cos(a), 0.36*math.sin(a)) for a in [math.radians(-60+280*i/40) for i in range(41)]], 0.032, OKM); DL = silindir("dl", 0.135, 1.0, (0, 0, 0), DELIK, 40); DL.rotation_euler = (0, math.pi/2, 0); K1 = kirinti(44, 5, (0.025, 0.075)); K0 = kirinti(10, 9, (0.01, 0.022))
    PR = simit("pr", 0.2, 0.02, (0, 0, 0), OKM, (0, math.pi/2, 0)); TV = 7.3; PER = 0.62; CT = [mat("catlak", (0.03, 0.03, 0.03), 0, 0.9)]; R = random.Random(4); CL = []
    for i in range(7):
        a = math.radians(-75+25*i); P = [(0, -0.012, 0)]; L_ = R.uniform(0.28, 0.5)
        for j in range(1, 7): P.append((L_*j/6*math.cos(a)+R.uniform(-0.03, 0.03), -0.012, L_*j/6*math.sin(a)+R.uniform(-0.03, 0.03)))
        CL.append(tel(f"ct{i}", P, 0.009, CT[0]))
    def h(t):
        s = ease((t-0.6)/0.7)*(1-ease((t-4.2)/0.6)); KZ.location = (0.745-2.4*(1-s), -0.06, Z0+0.42*math.sin((t-0.6)*4.6)*(1 if t > 0.6 else 0)); KZ.rotation_euler = (0, 0, 0); savur(K0, t, lambda q: (0.73, -0.05, Z0+0.42*math.sin((q-0.6)*4.6)), 1.3, 4.0, 0.7, 0.3)
        b = ease((t-4.3)/0.8); n = max(0, (t-TV)/PER); tam = math.floor(n) if t > TV else 0; fr = n-tam; g = min(0.36, 0.072*(tam+1))*(t > TV)-(0.072*(1-ease(fr/0.12)) if t > TV and tam < 5 else 0); g = max(g, 0)
        x = 0.75-1.005-2.4*(1-b)+g; U.location = (x, 0, Z0); U.rotation_euler = (max(0, t-4.6)*5.2, 0, 0); c = pop(t, 5.2, 0.5); OD.scale = (c,)*3; OD.location = (x+0.42, 0, Z0); OD.rotation_euler = (max(0, t-5.2)*3.0, 0, 0)
        cb = ease((t-TV+0.75)/0.6); ger = 0.32*math.sin(math.pi*min(fr, 1))**0.8 if t > TV else 0.32; C.location = (x-0.29-0.215-ger-1.2*(1-cb), 0, Z0); C.rotation_euler = (0, -0.8*ger, 0); C.scale = (1,)*3 if t > TV-0.75 else YOK3
        w = fr*PER/0.22; PR.scale = (1+0.2*w,)*3 if t > TV and w < 1 else YOK3; PR.location = (x-0.2+1.1*w, 0, Z0)
        DL.scale = (1, 1, max(g, 0.002)) if g > 0.004 else YOK3; DL.location = (0.75+g/2, 0.02, Z0); savur(K1, t, lambda q: (0.73, -0.05, Z0), TV, 14, 0.8, 1.15); r = min(1, max(0.001, (t-TV)/2.4))
        for i, o in enumerate(CL): o.location = (0.75+g, 0, Z0); o.scale = (r, 1, r)
    HAREKET.append(h); IS0 = (0, 0, 1.45)
elif KARE in ("iki", "hava"):
    d = makine(True); Z0 = 1.75; d["k"].location = (0.42, 0, Z0) if KARE == "iki" else (0.62, 0, 1.45)
    if KARE == "iki":
        kutu("ayk", (0.9, 0.5, 0.07), (-1.0, 0.36, 0.035), GRI, 0.02); kutu("ay", (0.14, 0.12, 0.6), (-1.0, 0.44, 0.33), GRI, 0.02); O1 = ok([(-0.20, 0, 0), (0.20, 0, 0)], 0.035, isikli("o1", (0.03, 0.2, 0.9), 0.25), cift=True); O2 = ok([(-0.20, 0, 0), (0.20, 0, 0)], 0.035, isikli("o2", (0.8, 0.02, 0.02), 0.25), cift=True)
        def h(t):
            p = max(0, t-2.4)*0.95; p = p if t > 2.4 else 0; xa = dongu(p)[0]; f = ease((t-6.9)/0.5); xo = 0.15-0.06*f+0.075*math.sin((t-6.9)*3.3)*f
            kur_ic(d, xa, xo, krank(p)); HAVA.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = 0.0; d["hv"].scale = YOK3
            s1 = pop(t, 0.6, 0.5); s2 = pop(t, 1.2, 0.5); d["pa"].scale = (1, 1+0.05*math.sin(math.pi*min(max((t-0.5)/0.6, 0), 1)), 1+0.05*math.sin(math.pi*min(max((t-0.5)/0.6, 0), 1)))
            a = pop(t, 2.8, 0.5); O1.scale = (a,)*3; O1.location = (0.42+xa, -0.1, Z0+0.62); b = pop(t, 7.0, 0.5); O2.scale = (b,)*3; O2.location = (0.42+xo, -0.1, Z0+0.62)
        IS0 = (0, 0, 1.35)
    else:
        kutu("ayk", (0.9, 0.5, 0.07), (-0.8, 0.36, 0.035), GRI, 0.02); R = random.Random(8); TN = [(kure(f"tn{i}", 0.017, (0, 0, 0), TANE, 10), R.random(), R.uniform(0.02, 0.21), R.uniform(math.pi*0.95, math.pi*2.05), R.random()*6) for i in range(46)]; O2 = ok([(0, 0, 0), (0.42, 0, 0)], 0.045, OKM)
        def h(t):
            p = 0.05+t*0.42 if t < 4.8 else 0.05+4.8*0.42+(t-4.8)*0.55; xa, xo = dongu(p); a, g = kur_ic(d, xa, xo, krank(p)); q = p % 1.0
            for i, (o, u, r, an, f) in enumerate(TN):
                w = 0.03*math.sin(t*5+f); o.location = (0.62+a+0.02+(g-0.04)*min(max(u+w, 0), 1), r*math.sin(an+0.3*math.sin(t*2+f)), 1.45+r*math.cos(an+0.3*math.sin(t*2+f)))
            s = 1 if (t > 4.9 and 0.34 < q < 0.80) else 0; s *= min(1, max(0.001, (q-0.34)/0.10))*(1-ease((q-0.70)/0.10)); O2.scale = (max(s, 0.001),)*3; O2.location = (0.62+xo-0.15, -0.1, 1.45+0.58); d["uc"].location = (0.96+0.03*math.exp(-((q-VUR)/0.06)**2 if q > VUR else -99), 0, 0)
        IS0 = (0, 0, 1.4)
    HAREKET.append(h)
elif KARE == "darbe":
    # serbest piston uca çarpar, darbe betona geçer, beton ufalanır, toz sarmaldan geri çıkar
    ZD = 1.55; d = makine(True); S_ = 0.86; d["k"].scale = (S_,)*3; WX = 0.72; duvar(WX, 0.9, 2.9, n=85, bosluk=(ZD,)); DL = silindir("dl", 0.075, 1.0, (0, 0, 0), DELIK, 32); DL.rotation_euler = (0, math.pi/2, 0)
    K1 = kirinti(40, 5, (0.018, 0.05)); PR = simit("pr", 0.13, 0.022, (0, 0, 0), OKM, (0, math.pi/2, 0)); PF = kure("pf", 0.09, (0, 0, 0), isikli("pfm", (1.0, 0.45, 0.05), 5), 24); R = random.Random(2); TZ = [(kutu(f"tz{i}", (R.uniform(0.03, 0.055),)*3, (0, 0, 0), [TOZ, CAKIL[3]][i % 2], 0.006, 2), i/26) for i in range(26)]
    def h(t):
        w = 0.95; p = t*w; xa, xo = dongu(p); kur_ic(d, xa, xo, krank(p)); q = p % 1.0; n = math.floor(p-VUR)+1; dt = (p-VUR) % 1.0; g = 0.03+0.045*(n-1+ease(dt/0.10)) if n > 0 else 0.03; itk = 0.018*math.exp(-dt*14) if n > 0 else 0
        KX = WX-1.91*S_+g; d["k"].location = (KX, 0, ZD); d["uc"].location = (0.96+itk, 0, 0); d["uc"].rotation_euler = (t*6.0, 0, 0); DL.scale = (1, 1, max(g, 0.002)); DL.location = (WX+g/2, 0.02, ZD)
        u = dt/w/0.20; PR.scale = (1,)*3 if n > 0 and u < 1 else YOK3; PR.location = (KX+S_*(0.36+1.5*min(u, 1)), 0, ZD); f = max(0.001, 1-abs(u-1.0)/0.45) if n > 0 else 0.001; PF.scale = (f, f*1.5, f*1.5); PF.location = (WX+g, -0.02, ZD)
        savur(K1, t, lambda s: (WX-0.02, -0.04, ZD), 0.75, 20, 0.95, 0.95)
        for o, f0 in TZ:
            v = (t*0.55+f0) % 1.0; o.location = (WX+g-0.05-0.62*v, -0.075*abs(math.cos(v*22+f0*9))-0.03, ZD+0.075*math.sin(v*22+f0*9)-max(0, v-0.72)*1.6); e = (1 if t > 5.6 else 0)*(1-ease((v-0.85)/0.15)); o.scale = (max(e, 0.001),)*3
    HAREKET.append(h); IS0 = (0, 0, 1.45)
elif KARE == "bak":
    # yüklenme: darbe işi yapar. Delmeden önce duvardaki boru ve kabloyu ara.
    d = makine(False); S_ = 0.57; d["k"].scale = (S_,)*3; WX = 0.62; ZA, ZB = 2.05, 1.05; duvar(WX, 1.1, 3.0, n=95, bosluk=(ZA, ZB)); DL = silindir("dl", 0.062, 1.0, (0, 0, 0), DELIK, 32); DL.rotation_euler = (0, math.pi/2, 0)
    # boru + kablo kesit yüzünde: iki dikine olmayan, y yönüne giden uçlar yerine duvar içinde görünen yatay parçalar
    BR = bos((0, 0, ZB)); s_ = dik(silindir("br", 0.15, 0.10, (WX+0.31, -0.02, 0.0), BAKIR, 64, 0.01), BR); dik(silindir("bi", 0.115, 0.11, (WX+0.31, -0.022, 0), isikli("su", (0.05, 0.35, 1.0), 0.6), 64), BR)
    for i, m in enumerate((KIRM, MAVI, YES)): dik(silindir(f"kb{i}", 0.05, 0.12, (WX+0.19+0.115*i, -0.02, 0.33), m, 32, 0.008), BR); dik(silindir(f"kc{i}", 0.022, 0.13, (WX+0.19+0.115*i, -0.024, 0.33), BAKIR, 24), BR)
    MR = bos(); s_ = simit("mr", 0.42, 0.05, (0, 0, 0), METAL, (math.pi/2, 0, 0)); s_.parent = MR; dik(silindir("mrc", 0.40, 0.03, (0, 0, 0), CAM, 64), MR); tel("sap", [(-0.31, 0, -0.31), (-0.80, 0, -0.80)], 0.07, BAKALIT, ana=MR)
    OK1 = ok([(-0.55, 0, 0), (0.0, 0, 0)], 0.065, OKM); X_ = bos(); [bagla(kutu(f"x{i}", (0.60, 0.08, 0.12), (0, 0, 0), KIRM, 0.03), X_) for i in (0, 1)]; X_.children[0].rotation_euler = (0, math.pi/4, 0); X_.children[1].rotation_euler = (0, -math.pi/4, 0)
    TK = tel("tik", [(-0.22, 0, 0.0), (-0.06, 0, -0.17), (0.25, 0, 0.20)], 0.06, YESIL); UY = simit("uy", 0.46, 0.03, (0, 0, 0), KIR, (math.pi/2, 0, 0)); K1 = kirinti(34)
    def h(t):
        # 0-5.4: ZB'nin üstünde değil, ZA'da hafifçe deler; 5.6-8.6: geri çekilir, büyüteç arar; 9+: güvenli noktada tik
        g = 0.40*min(max((t-1.0)/4.2, 0), 1); ger = ease((t-5.5)/0.8); calis = 1.0 < t < 5.4; v = 0.011*math.sin(t*75) if calis else 0; z = ZA+0.0*t
        ind = ease((t-6.0)/0.9)*(1-ease((t-9.6)/0.9)); x = WX-1.91*S_-0.01+g*(1-ger)-0.42*ger-0.30*ind+ (0.42+0.30)*0*t; geri = ease((t-10.6)/0.7); x += (0.42+0.39)*geri*ger
        d["k"].location = (x+v, 0, z-(ZA-ZB)*ind+0.0); d["uc"].rotation_euler = ((min(t, 5.6)*13)+max(0, t-11.0)*13, 0, 0); DL.scale = (1, 1, max(g, 0.002)) if g > 0.004 else YOK3; DL.location = (WX+g/2, 0.03, ZA)
        savur(K1, t, lambda s: (WX-0.02, -0.03, ZA), 1.1, 5.2, 0.85, 1.0)
        a = pop(t, 0.5, 0.45)*(1-ease((t-3.8)/0.4)); a = max(a, 0.001); OK1.scale = (a,)*3; OK1.location = (-0.45+0.05*math.sin(t*7), -0.3, ZA+0.62); c = max(0.001, pop(t, 1.9, 0.4)*(1-ease((t-3.8)/0.4))); X_.scale = (0.9*c,)*3; X_.location = (-0.62, -0.72, ZA+0.62)
        m = ease((t-6.2)/0.8); u = 1-ease((t-9.6)/0.7); MR.scale = (max(0.001, m*u),)*3; MR.location = (WX+0.31+0.35*math.sin((t-6.2)*1.5)*(1-ease((t-7.6)/0.6)), -0.62, ZB+0.12+0.5*(1-ease((t-6.4)/1.2)))
        r = pop(t, 8.1, 0.4)*(1-ease((t-9.8)/0.4)); r = max(r, 0.001)*(1+0.05*math.sin(t*9)); UY.scale = (r,)*3; UY.location = (WX+0.31, -0.66, ZB+0.14); k = pop(t, 10.9, 0.5); TK.scale = (1.15*k,)*3; TK.location = (-0.45, -0.5, ZA+0.62)
    HAREKET.append(h); IS0 = (0, 0, 1.5)
def hareket(scene, *a):
    for h in HAREKET: h((scene.frame_current-1)/24.0)
dunya("studio.exr" if os.path.exists(HDRI+"studio.exr") else "interior.exr", 0.42, 0.8)
sc.view_settings.exposure = -0.6
X, Y, Z = IS0
alan_isik((X-3.2, Y-4.2, Z+3.2), IS0, 240, 2.4); alan_isik((X+3.8, Y-2.8, Z+1.4), IS0, 130, 2.0, (1.0, 0.92, 0.85)); alan_isik((X+0.5, Y+2.6, Z+3.6), IS0, 150, 2.0, (0.85, 0.92, 1.0))
KAMERA = {
    "siradan": ((0.4, -6.6, 2.2), (0.02, 0, 1.42), 42, None), "kir": ((-0.5, -5.8, 2.1), (0.0, 0, 1.40), 42, None), "iki": ((-0.1, -7.6, 2.3), (-0.20, 0, 1.35), 42, None),
    "hava": ((0.5, -4.4, 1.9), (0.22, 0, 1.38), 42, None), "darbe": ((-0.1, -6.4, 2.1), (-0.10, 0, 1.35), 42, None), "bak": ((0.3, -6.6, 2.2), (0.0, 0, 1.45), 42, None),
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
