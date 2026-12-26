"""Kozmos Lab - Hava yastigi: tamamen kodla (Blender/Cycles) gercekci 3D sahne.
Kullanim: python3 sahne.py <kare: acilis|carpisma|kapsul|dolum|bas|kemer> <cikti.png> [olcek=1.0] [ornek=128]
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
# ======================= HAVA YASTIĞI =======================
# Birim: 1 = 20 cm kadar. Direksiyon yerel +Z yönünde sürücüye bakar. Kareler: acilis | carpisma | kapsul | dolum | bas | kemer
import numpy as np
DERI = mat("deri", (0.025, 0.028, 0.034), 0.0, 0.5); LOGO = mat("logo", (0.75, 0.77, 0.80), 1.0, 0.2)
KUMAS = mat("kumas", (0.90, 0.90, 0.88), 0.0, 0.85, **{"Sheen Weight": 0.3}); SEFFAF = mat("kumas_seffaf", (0.88, 0.92, 0.97), 0.0, 0.7, **{"Alpha": 0.34})
SARI = mat("manken", (0.95, 0.55, 0.02), 0.0, 0.42, **{"Coat Weight": 0.2}); SIYAH = mat("siyah", (0.015, 0.015, 0.018), 0.0, 0.5)
GAZ = isikli("gaz", (0.12, 0.55, 1.0), 2.2); TUR = isikli("turuncu", (1.0, 0.32, 0.02), 1.4); TOZ = mat("tablet", (0.80, 0.82, 0.86), 0.0, 0.6)
KEMER_M = mat("kemer", (0.75, 0.03, 0.02), 0.0, 0.6); KOLTUK = mat("koltuk", (0.10, 0.12, 0.16), 0.0, 0.7); BETON = mat("beton", (0.52, 0.51, 0.49), 0.0, 0.85)
def bag(o, k): o.parent = k; return o
def bosk(konum=(0, 0, 0), rot=(0, 0, 0), ana=None):
    o = bpy.data.objects.new("bos", None); sc.collection.objects.link(o); o.location = konum; o.rotation_euler = rot; o.parent = ana; return o
def cub(name, a, b, r, m, ana=None, kose=24):
    A, B = Vector(a), Vector(b); d = B-A; o = silindir(name, r, d.length, (A+B)/2, m, kose, r*0.12); o.rotation_euler = d.to_track_quat("Z", "Y").to_euler(); o.parent = ana; return o
def direksiyon(kok, kapak=True):
    bag(simit("cember", 1.0, 0.085, (0, 0, 0), DERI), kok); bag(silindir("gobek", 0.40, 0.20, (0, 0, -0.06), DERI, 64, 0.04), kok)
    for a in (0, 180, 270):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); o = kutu("kol", (0.66, 0.17, 0.07), (0.66*c, 0.66*s, -0.05), DERI, 0.025); o.rotation_euler = (0, 0, math.radians(a)); o.parent = kok
        o = kutu("kol_s", (0.30, 0.05, 0.085), (0.68*c, 0.68*s, -0.045), LOGO, 0.01); o.rotation_euler = (0, 0, math.radians(a)); o.parent = kok
    cub("mil", (0, 0, -0.15), (0, 0, -1.9), 0.13, METAL, kok); cub("mil_k", (0, 0, -0.35), (0, 0, -1.3), 0.21, DERI, kok)
    K = []
    if kapak:                                   # ortadan yarılan kapak: iki kanat
        for s in (-1, 1):
            m = bosk((0, s*0.33, 0.06), ana=kok); o = levha("kapak", 0.62, 0.32, 0.05, 0.05, (0, -s*0.165, 0), DERI, 0.012); o.parent = m; K.append((m, s))
        o = simit("amblem", 0.075, 0.012, (0, -0.165, 0.032), LOGO); o.parent = K[1][0]
    return K
def yastik(kok, m, R=1.18, D=0.98, z0=0.10):
    """şekil anahtarlı torba: katli (temel) -> dolu, sonuk, gocuk (baş gömülü)"""
    N, S = 26, 96; V = []; F = []; U_ = []
    for yuz in (1, -1):                          # ön yüz merkezden kenara, arka yüz kenardan merkeze
        for i in (range(N+1) if yuz > 0 else range(N-1, -1, -1)):
            for j in range(S): U_.append((yuz, i/N, 2*math.pi*j/S))
    def sekil(R, D, buz, goc=0.0, gx=0.0, gr=0.55):
        O = []
        for yuz, q, a in U_:
            q2 = math.sin(q*math.pi/2); h = max(0.0, 1-q2**2.3)**0.62
            k = buz*(q2**3)*0.055*math.sin(a*17+1.3*math.sin(a*5)); r = R*q2*(1+0.35*k); z = D*(0.5+0.5*yuz*h)+k*0.6*D
            x, y = r*math.cos(a), r*math.sin(a)
            if goc and yuz > 0: d2 = ((x-gx)**2+(y*0.9)**2)/gr**2; z -= goc*math.exp(-d2)
            if buz > 1.5: z += 0.05*math.sin(7*x+3*math.sin(4*y))*(1-q2)*D*1.6
            O.append((x, y, z0+max(0.0, z)))
        return O
    T0 = sekil(0.27, 0.05, 0.3); n = len(T0)//S
    for i in range(n-1):
        for j in range(S): F.append((i*S+j, (i+1)*S+j, (i+1)*S+(j+1) % S, i*S+(j+1) % S))
    me = bpy.data.meshes.new("yastik"); me.from_pydata(T0, [], F); me.update()
    for f in me.polygons: f.use_smooth = True
    o = bpy.data.objects.new("yastik", me); sc.collection.objects.link(o); o.data.materials.append(m); o.parent = kok
    o.shape_key_add(name="katli"); A = {}
    for ad, P in (("dolu", sekil(R, D, 1.0)), ("sonuk", sekil(R*0.95, D*0.34, 3.2)), ("gocuk", sekil(R*1.06, D*0.94, 1.6, D*0.56))):
        k = o.shape_key_add(name=ad); k.data.foreach_set("co", np.array(P, np.float32).ravel()); k.value = 0; A[ad] = k
    return o, A
def kabar(A, dolu=0.0, sonuk=0.0, gocuk=0.0): A["dolu"].value, A["sonuk"].value, A["gocuk"].value = dolu, sonuk, gocuk
def manken_bas(kok):
    """çarpışma mankeni başı; yüzü +X; çeyrekli işaret kameraya (-Y)"""
    o = kure("kafa", 0.44, (0, 0, 0), SARI, 48); o.scale = (1.06, 0.86, 1.10); o.parent = kok
    o = kure("cene", 0.27, (0.17, 0, -0.30), SARI, 32); o.scale = (1.0, 0.95, 0.85); o.parent = kok; o = kure("burun", 0.075, (0.47, 0, -0.06), SARI, 20); o.parent = kok
    for i in range(4): bag(silindir("boyun", 0.19-0.012*(i % 2), 0.075, (-0.05, 0, -0.47-i*0.085), SIYAH if i % 2 == 0 else METAL, 40, 0.01), kok)
    q = bosk((-0.03, -0.372, 0.06), (math.pi/2, 0, 0), kok)           # işaret: siyah-sarı çeyrekler
    bag(silindir("isr", 0.17, 0.012, (0, 0, 0), BEYAZ, 48), q)
    for a in (0, math.pi):
        me = bpy.data.meshes.new("ceyrek"); P = [(0, 0, 0.012)]+[(0.15*math.cos(a+math.pi/2*i/12), 0.15*math.sin(a+math.pi/2*i/12), 0.012) for i in range(13)]; me.from_pydata(P, [], [tuple(range(14))]); c = bpy.data.objects.new("ceyrek", me); sc.collection.objects.link(c); c.data.materials.append(SIYAH); c.parent = q
R_ = np.random.default_rng(5)
def zer(n, m, r=0.035): return [kure("gz", r*(0.7+0.6*R_.random()), (0, 0, -9), m, 12) for _ in range(n)]
def yum(t, a, b): return ease((t-a)/(b-a))
YON = (0, -math.pi/2, 0)                                              # yerel +Z -> -X (sürücü solda)

if KARE == "acilis":
    KOK = bosk((0, 0.4, 1.75), (math.radians(78), 0, math.radians(14))); KP = direksiyon(KOK); Y_, A = yastik(KOK, KUMAS)
    def h(t):
        p = min(1.0, max(0.0, (t-1.5)/0.28)); p = 1-(1-p)**3; s = yum(t, 2.6, 6.2); tit = 0.02*math.sin(t*38)*math.exp(-3*max(0, t-1.8)) if t > 1.8 else 0
        kabar(A, p*(1-s)+tit, s); Y_.scale = (1, 1, 1) if p > 0 else (0.001,)*3
        for m, sg in KP: m.rotation_euler.x = -sg*2.1*min(1, p*1.8)
        KOK.rotation_euler.z = math.radians(14-10*yum(t, 0, 7))
    HAREKET.append(h); IS0 = (0, 0, 1.7)
elif KARE == "carpisma":
    B_ = kutu("duvar", (0.7, 2.4, 2.3), (2.05, 0.2, 1.15), BETON, 0.03)
    for i in range(4): o = kutu("serit", (0.02, 0.30, 0.42), (1.69, -0.75+i*0.6, 1.5), TUR if i % 2 == 0 else BEYAZ, 0.004)
    AR = bosk(); CAM = mat("govde_seffaf", (0.03, 0.30, 0.55), 0.1, 0.15, **{"Alpha": 0.30}); KENAR = mat("kenar", (0.02, 0.16, 0.36), 0.3, 0.3)
    def profil(name, P, w, m, ana):
        me = bpy.data.meshes.new(name); bm = bmesh.new(); f = bm.faces.new([bm.verts.new((x, -w/2, z)) for x, z in P]); e = bmesh.ops.extrude_face_region(bm, geom=[f]); bmesh.ops.translate(bm, vec=(0, w, 0), verts=[v for v in e["geom"] if isinstance(v, bmesh.types.BMVert)]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
        o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); o.data.materials.append(m); o.parent = ana; b = o.modifiers.new("pah", "BEVEL"); b.width = 0.05; b.segments = 3; return o
    G1 = [(-1.55, 0.36), (0.62, 0.36), (0.62, 0.98), (0.40, 1.02), (-0.02, 1.56), (-0.95, 1.58), (-1.40, 1.08), (-1.58, 0.98)]; profil("govde1", G1, 1.35, CAM, AR)
    BU = bosk((0.62, 0, 0), ana=AR); G2 = [(0, 0.36), (0.72, 0.36), (0.76, 0.62), (0.70, 0.84), (0, 0.98)]; profil("burun_", G2, 1.35, CAM, BU)
    for P, k in ((G1, AR), (G2, BU)):
        for y in (-0.69, 0.69): tel("cizgi", [(x, y, z) for x, z in P+P[:1]], 0.016, KENAR, 0, k)
    profil("saase", [(-1.5, 0.30), (0.62, 0.30), (0.62, 0.38), (-1.5, 0.38)], 1.2, METAL, AR)
    TK = []
    for x in (-0.95, 0.78):
        for y in (-0.62, 0.62):
            q = bosk((x, y, 0.31), (math.pi/2, 0, 0), AR); bag(silindir("teker", 0.31, 0.20, (0, 0, 0), LASTIK, 48, 0.03), q); bag(silindir("goz", 0.17, 0.22, (0, 0, 0), LOGO, 10, 0.02), q); TK.append(q)
    KS = isikli("sensor", (1.0, 0.05, 0.02), 0.3); SN = bag(kutu("sensor", (0.17, 0.20, 0.17), (0.46, -0.30, 0.55), KS, 0.02), BU)
    BM = isikli("beyin", (0.05, 0.8, 0.3), 0.2); bag(kutu("beyin", (0.36, 0.34, 0.16), (-0.35, -0.30, 0.50), DERI, 0.03), AR); bag(kutu("beyin_i", (0.20, 0.18, 0.02), (-0.35, -0.30, 0.59), BM, 0.005), AR)
    H1 = [(1.0, -0.30, 0.52), (0.55, -0.30, 0.44), (0.1, -0.30, 0.44), (-0.17, -0.30, 0.50)]; H2 = [(-0.35, -0.30, 0.60), (-0.20, -0.30, 0.80), (0.15, -0.28, 0.98), (0.17, -0.25, 1.05)]
    for P in (H1, H2): tel("hat", P, 0.018, TUR, 0, AR)
    PU = [bag(kure("darbe", 0.055, (0, 0, 0), GAZ, 16), AR) for _ in range(2)]
    DK = bosk((0.14, -0.22, 1.05), (0, math.radians(-68), 0), AR); DK.scale = (0.235,)*3; direksiyon(DK, False); Y_, A = yastik(DK, KUMAS)
    q = bosk((-0.72, -0.22, 1.24), ana=AR); q.scale = (0.36,)*3; manken_bas(q); bag(kutu("gov", (0.32, 0.42, 0.52), (-0.78, -0.22, 0.80), SARI, 0.10), AR); o = bag(kutu("kolt", (0.15, 0.48, 0.92), (-1.03, -0.22, 0.86), KOLTUK, 0.06), AR); o.rotation_euler = (0, -0.18, 0); bag(kutu("kolt2", (0.62, 0.48, 0.15), (-0.72, -0.22, 0.48), KOLTUK, 0.05), AR)
    TC = 1.7
    def ara(P, u):
        u = min(0.999, max(0, u))*(len(P)-1); i = int(u); f = u-i; return tuple(P[i][k]+(P[i+1][k]-P[i][k])*f for k in range(3))
    def h(t):
        k = min(1.0, t/TC); x0 = -3.6*(1-k); c = 0 if t < TC else 1-math.exp(-(t-TC)*7); BU.scale.x = 1-0.46*c; AR.location = (0.30+x0+0.34*c, 0, 0); AR.rotation_euler = (0, 0.05*c*math.exp(-1.5*max(0, t-TC)), 0)
        for w in TK: w.rotation_euler = (math.pi/2, (x0+0.3*c)/0.31, 0)
        guc(KS, 0.3+7*(1 if t > TC else 0)*(0.55+0.45*math.sin(t*9))); PU[0].location = ara(H1, (t-TC-0.7)/1.3); PU[0].scale = (1 if 0.7 < t-TC < 2.0 else 0.001,)*3
        guc(BM, 0.2+4*yum(t, TC+1.9, TC+2.3)); PU[1].location = ara(H2, (t-TC-3.2)/1.0); PU[1].scale = (1 if 3.2 < t-TC < 4.2 else 0.001,)*3
        p = min(1.0, max(0.0, (t-TC-4.2)/0.35)); kabar(A, 1-(1-p)**3); q.location.x = -0.72+0.16*yum(t, TC+0.1, TC+4.6)
    HAREKET.append(h); IS0 = (0, 0, 1.2)
elif KARE == "kapsul":
    # yarım kesilmiş gaz üreteci: çelik gövde, ortada ateşleyici, çevrede tabletler, süzgeç, delikler
    KOK = bosk((0, 0.2, 1.25)); YARIM.update({"kap", "ic", "suz"})
    bag(tor("kap", [(0.0, -0.10), (1.22, -0.10), (1.22, 0.86), (0.0, 0.86), (0.0, 0.78), (1.14, 0.78), (1.14, -0.02), (0.0, -0.02), (0.0, -0.10)], METAL, 128), KOK); bag(tor("ic", [(0.24, -0.02), (0.30, -0.02), (0.30, 0.66), (0.0, 0.66), (0.0, 0.60), (0.24, 0.60), (0.24, -0.02)], CELIK_PARLAK, 96), KOK)
    SZ = mat("suzgec", (0.55, 0.40, 0.18), 0.9, 0.45); bag(tor("suz", [(0.92, -0.02), (1.02, -0.02), (1.02, 0.78), (0.92, 0.78), (0.92, -0.02)], SZ, 128), KOK)
    ATES = isikli("ates", (1.0, 0.45, 0.05), 0.0); bag(silindir("fitil", 0.13, 0.34, (0, -0.02, 0.17), SIYAH, 32, 0.02), KOK); FT = bag(kure("fitil_u", 0.12, (0, -0.02, 0.38), ATES, 24), KOK)
    for s in (-1, 1): tel("kablo", [(s*0.05, -0.02, 0.0), (s*0.05, -0.02, -0.30), (s*0.12, -0.02, -0.55), (s*0.12, -0.02, -1.25)], 0.028, TUR if s > 0 else SIYAH, 0, KOK)
    PL = [bag(kure("darbe", 0.06, (0, 0, 0), GAZ, 16), KOK)]; TB = []
    for z in range(6):
        for r, n in ((0.42, 7), (0.60, 10), (0.78, 13)):
            for i in range(n):
                a = math.pi*(i+0.5)/n; o = silindir("tablet", 0.082, 0.075, (r*math.cos(a), r*math.sin(a)-0.03 if a else 0, 0.05+z*0.115), TOZ, 20, 0.012); o.rotation_euler = (0.5*(R_.random()-0.5), 0.5*(R_.random()-0.5), 0); o.parent = KOK; TB.append((o, r, z))
    for s in (-1, 1):
        for z in (0.25, 0.50): bag(kutu("delik", (0.012, 0.10, 0.10), (s*1.222, 0.12, z), SIYAH, 0.003), KOK)
    KOR = isikli("kor", (1.0, 0.30, 0.03), 3.0); GZ = zer(150, GAZ, 0.045); gp = [(R_.random(), R_.uniform(0.05, math.pi-0.05), R_.random(), R_.uniform(0.6, 1.0)) for _ in GZ]
    for g in GZ: g.parent = KOK
    T1 = 2.6
    def h(t):
        u = (t-0.8)/1.7; P = PL[0]; P.location = (0.12-0.07*max(0, (u-0.55)/0.45) if u > 0.55 else 0.12, -0.06, -1.25+1.55*min(1, max(0, u))); P.scale = (1 if 0 < u < 1 else 0.001,)*3
        guc(ATES, 14*yum(t, T1-0.1, T1+0.1)*(1-0.7*yum(t, T1+1.2, T1+3))); FT.scale = (1+0.5*yum(t, T1-0.1, T1+0.2),)*3
        for o, r, z in TB:
            a = T1+(r-0.42)*2.0+abs(z-3)*0.05; o.data.materials[0] = KOR if a < t else TOZ; s = max(0.001, 1-yum(t, a+0.2, a+1.6)); o.scale = (s, s, s)
        for g, (f, a, zz, v) in zip(GZ, gp):
            b = T1+0.25+f*3.4; w = (t-b)/1.5
            if w <= 0 or w >= 1: g.location = (0, 0, -9); g.scale = (0.001,)*3; continue
            r = 0.40+w*1.75*v; z = 0.10+0.62*zz+(w**2)*0.7*(zz-0.3)
            sg = 1 if math.cos(a) >= 0 else -1
            if r > 1.02: g.location = (sg*r, 0.10-0.15*w, 0.25+0.28*zz+(r-1.02)*(zz-0.35)*1.4)
            else: g.location = (r*math.cos(a), max(0.0, r*math.sin(a))*0.9-0.03, z)
            g.scale = (min(1, w*6)*min(1, (1-w)*4),)*3
    HAREKET.append(h); IS0 = (0, 0, 1.5)
elif KARE in ("dolum", "bas"):
    KOK = bosk((0.95, 0, 1.60), (0, math.radians(-78), 0)); KP = direksiyon(KOK); Y_, A = yastik(KOK, SEFFAF if KARE == "dolum" else KUMAS)
    if KARE == "dolum":
        GZ = zer(130, GAZ, 0.040); gp = []
        for g in GZ:
            g.parent = KOK; a = R_.uniform(0, 2*math.pi); q = math.sqrt(R_.random())*0.86; gp.append((a, q, R_.uniform(0.08, 0.92), R_.random()))
        # 25 parçalı halka: yalnız biri yanar = saniyenin yirmi beşte biri
        HK = bosk((-0.95, 0.5, 3.05), (math.pi/2, 0, 0)); SOL = mat("sonuk", (0.35, 0.38, 0.43), 0.0, 0.5); DL = []
        for i in range(25):
            a = math.pi/2-2*math.pi*(i+0.5)/25; o = kutu("dilim", (0.20, 0.075, 0.05), (0.52*math.cos(a), 0.52*math.sin(a), 0), TUR if i == 0 else SOL, 0.012); o.rotation_euler = (0, 0, a); o.parent = HK; DL.append(o)
        HK.rotation_euler = (math.pi/2, 0, 0)
        def h(t):
            p = yum(t, 0.7, 4.6); kabar(A, p); Y_.scale = (1, 1, 1) if t > 0.6 else (0.001,)*3
            for m, sg in KP: m.rotation_euler.x = -sg*2.1*min(1, p*3)
            R, D = 0.27+0.91*p, 0.05+0.93*p
            for i, (g, (a, q, z, f)) in enumerate(zip(GZ, gp)):
                v = min(1.0, max(0.0, (p*1.25-f)/0.25)); r = q*R*0.92*v*math.sqrt(max(0.05, 1-(2*z-1)**2*0.8)); aa = a+0.5*math.sin(t*1.3+i); g.location = (r*math.cos(aa), r*math.sin(aa), 0.14+D*(0.04+(z-0.04)*v)+0.03*math.sin(t*3+i)); g.scale = (max(0.001, v),)*3
            for i, o in enumerate(DL): k = 1.0 if i else 1+0.45*yum(t, 4.4, 5.0)*(0.7+0.3*math.sin(t*6)); o.scale = (k, k, k)
            guc(TUR, 0.3+2.4*yum(t, 3.6, 4.6))
        IS0 = (0, 0, 1.6)
    else:
        MB = bosk((-2.4, 0, 1.75)); manken_bas(MB); GV = bosk((-2.5, 0, 0.72), ana=None); bag(kutu("govde_m", (0.62, 1.05, 1.15), (0, 0, 0), SARI, 0.22, 8), GV); o = bag(kutu("yelek", (0.64, 1.0, 0.10), (0, 0, 0.10), SIYAH, 0.04), GV)
        for y in (-0.62, 0.62): bag(kure("omuz", 0.24, (0.02, y, 0.36), SARI, 28), GV); bag(cub("kol_m", (0.02, y, 0.32), (0.55, y*0.95, -0.12), 0.13, SARI), GV); bag(kure("dirsek", 0.14, (0.55, y*0.95, -0.12), SIYAH, 20), GV); bag(cub("kol_n", (0.55, y*0.95, -0.12), (0.80, y*0.95, -0.50), 0.11, SARI), GV)
        for sg in (-1, 1): bag(silindir("delik", 0.11, 0.02, (0.62*sg, -0.35, 0.115), SIYAH, 32), KOK).rotation_euler = (0, 0, 0)
        GZ = zer(110, GAZ, 0.042); gp = [(R_.random(), R_.choice([-1, 1]), R_.normal(0, 0.22), R_.normal(0, 0.20)) for _ in GZ]
        def h(t):
            i = yum(t, 0.4, 2.6); s = yum(t, 2.6, 6.4); kabar(A, (1-i*0.98)*(1-s), 0.55*s, i*(1-0.75*s))
            for m, sg in KP: m.rotation_euler.x = -sg*2.1
            x = -1.95+1.80*i+0.30*s; MB.location = (x, 0, 1.86-0.10*i-0.05*s); MB.rotation_euler = (0, 0.10+0.16*i, 0); GV.location = (x-0.22-0.16*i, 0, 0.80-0.02*i); GV.rotation_euler = (0, 0.05+0.13*i, 0)
            for g, (f, sg, a, b) in zip(GZ, gp):
                bb = 1.3+f*4.2; w = (t-bb)/1.3
                if w <= 0 or w >= 1: g.location = (0, 0, -9); g.scale = (0.001,)*3; continue
                g.location = (1.02+w*(0.75+0.5*b)*0.9, -0.42-0.35*w+a*w, 1.60+sg*(0.72+w*(0.85+a))); g.scale = (min(1, w*5)*min(1, (1-w)*3),)*3
        IS0 = (0, 0, 1.6)
    HAREKET.append(h)
elif KARE == "kemer":
    # koltukta manken + kemer + göğüs-direksiyon arası ölçü
    KT = bosk((-1.35, 0, 0)); o = bag(kutu("srt", (0.34, 1.25, 1.75), (-0.36, 0, 1.42), KOLTUK, 0.14, 6), KT); o.rotation_euler = (0, -0.16, 0); o = bag(kutu("bas_y", (0.22, 0.62, 0.42), (-0.52, 0, 2.52), KOLTUK, 0.10, 6), KT); o.rotation_euler = (0, -0.10, 0); bag(kutu("otr", (1.35, 1.25, 0.34), (0.22, 0, 0.42), KOLTUK, 0.13, 6), KT); bag(kutu("ayk", (1.1, 0.9, 0.22), (0.15, 0, 0.12), SIYAH, 0.03), KT)
    MB = bosk((-1.27, 0, 2.55)); manken_bas(MB); GV = bosk((-1.30, 0, 1.42)); bag(kutu("govde_m", (0.60, 1.02, 1.25), (0, 0, 0), SARI, 0.22, 8), GV)
    for y in (-0.60, 0.60): bag(kure("omuz", 0.23, (0.02, y, 0.42), SARI, 28), GV); bag(cub("kol_m", (0.02, y, 0.38), (0.42, y*1.0, -0.20), 0.125, SARI), GV); bag(kure("dirsek", 0.135, (0.42, y, -0.20), SIYAH, 20), GV); bag(cub("kol_n", (0.42, y, -0.20), (1.42, y*1.02, 0.28), 0.105, SARI), GV); bag(kure("el", 0.13, (1.46, y*1.02, 0.30), SARI, 20), GV)
    for y in (-0.27, 0.27): bag(cub("bck", (-0.1, y, -0.62), (1.05, y, -0.52), 0.19, SARI), GV); bag(kure("diz", 0.20, (1.08, y, -0.52), SIYAH, 24), GV); bag(cub("bld", (1.10, y, -0.55), (1.35, y, -1.30), 0.14, SARI), GV)
    KOK = bosk((0.55, 0, 1.78), (0, math.radians(-72), 0)); KOK.scale = (0.72,)*3; KP = direksiyon(KOK)
    # kemer: omuzdan kalçaya şerit, çizilerek gelir
    P = [(-0.34, -0.62, 0.72), (-0.06, -0.50, 0.66), (0.20, -0.36, 0.52), (0.335, -0.18, 0.28), (0.345, 0.05, 0.0), (0.335, 0.26, -0.28), (0.20, 0.50, -0.50), (0.0, 0.62, -0.58)]; P2 = [(-0.05, 0.60, -0.50), (0.24, 0.42, -0.40), (0.36, 0.15, -0.38), (0.36, -0.20, -0.38), (0.24, -0.46, -0.42), (-0.05, -0.62, -0.52)]
    KM = []
    for Q in (P, P2):
        c = bpy.data.curves.new("kemer", "CURVE"); c.dimensions = "3D"; c.extrude = 0.075; c.bevel_depth = 0.012; c.twist_mode = "MINIMUM"; s = c.splines.new("NURBS"); s.points.add(len(Q)-1); s.order_u = 4; s.use_endpoint_u = True
        for i, p in enumerate(Q): s.points[i].co = (*p, 1)
        o = bpy.data.objects.new("kemer", c); sc.collection.objects.link(o); o.data.materials.append(KEMER_M); o.parent = GV; KM.append(c)
    TK_ = bag(kutu("toka", (0.10, 0.20, 0.24), (0.02, -0.66, -0.50), LOGO, 0.03), GV)
    # ölçü: göğüs (-0.98) ile direksiyon göbeği (0.48)
    OL = bosk((0, -0.75, 1.62)); cz = cub("olcu", (-0.95, 0, 0), (0.42, 0, 0), 0.026, TUR, OL); UC = []
    for x, s in ((-0.95, -1), (0.42, 1)):
        bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=0.085, depth=0.20, location=(x-s*0.02, 0, 0), rotation=(0, s*math.pi/2, 0)); o = bpy.context.object; o.data.materials.append(TUR); o.parent = OL; cub("cent", (x+s*0.08, 0, -0.24), (x+s*0.08, 0, 0.24), 0.02, TUR, OL)
    for i in range(1, 25): x = -0.95+1.37*i/25; cub("cz", (x, 0, 0.03), (x, 0, 0.16 if i % 5 == 0 else 0.10), 0.009, TUR, OL, 10)
    def h(t):
        for c, a in zip(KM, (0.6, 1.4)): c.bevel_factor_end = max(0.001, yum(t, a, a+1.2))
        TK_.scale = (pop(t, 2.3, 0.5),)*3; k = pop(t, 4.2, 0.7); OL.scale = (k, max(0.001, min(1, k)), k); guc(TUR, 1.2+0.7*math.sin(t*4)); MB.rotation_euler = (0, 0.03*math.sin(t*1.1), 0.0)
    HAREKET.append(h); IS0 = (-0.3, 0, 1.6)
def hareket(scene, *a):
    for h in HAREKET: h((scene.frame_current-1)/24.0)
dunya("studio.exr" if os.path.exists(HDRI+"studio.exr") else "interior.exr", 0.42, 0.8)
sc.view_settings.exposure = -0.6
X, Y, Z = IS0
alan_isik((X-3.2, Y-4.2, Z+3.2), IS0, 240, 2.4); alan_isik((X+3.8, Y-2.8, Z+1.4), IS0, 130, 2.0, (1.0, 0.92, 0.85)); alan_isik((X+0.5, Y+2.6, Z+3.6), IS0, 150, 2.0, (0.85, 0.92, 1.0))
KAMERA = {
    "acilis": ((1.6, -7.2, 2.9), (0, 0, 1.7), 42, None), "carpisma": ((0.7, -8.9, 3.0), (0.35, 0, 1.15), 40, None), "kapsul": ((0.8, -5.6, 2.6), (0, 0, 1.5), 42, None),
    "dolum": ((-0.8, -8.0, 2.4), (0, 0, 1.6), 42, None), "bas": ((-0.9, -8.0, 2.3), (-0.05, 0, 1.6), 42, None), "kemer": ((-0.8, -9.4, 2.7), (0, 0, 1.6), 42, None),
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
