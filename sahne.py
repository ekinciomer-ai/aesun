"""Kozmos Lab - Silinen dosya nereye gider: tamamen kodla (Blender/Cycles) gercekci 3D sahne.
Kullanim: python3 sahne.py <kare: cop|depo|liste|raf|ustune|telefon> <cikti.png> [olcek=1.0] [ornek=128]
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
# ======================= SİLİNEN DOSYA =======================
# Birim: 1 = 10 cm. Kareler: cop | depo | liste | raf | ustune | telefon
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

RENK = [MAVI, TUR, TAS[2], TAS[3], TAS[4], TAS[5]]; AHSAP = mat("ahsap", (0.50, 0.30, 0.13), 0.0, 0.5); DOSYA = mat("dosya_m", (0.95, 0.12, 0.05), 0.0, 0.35, **{"Coat Weight": 0.4, "Emission Color": (1.0, 0.10, 0.03, 1), "Emission Strength": 0.15})
YOK3 = (0.001,)*3
def kagit(s=1.0, m=None):
    """köşesi kıvrık dosya simgesi: kâğıt, renkli başlık, satırlar"""
    k = bos(); k.scale = (s, s, s); dik(levha(f"kg{len(bpy.data.objects)}", 0.60, 0.78, 0.035, 0.05, (0, 0, 0), BEYAZ, 0.006), k); dik(levha(f"kb{len(bpy.data.objects)}", 0.48, 0.16, 0.02, 0.03, (0, -0.024, 0.25), m or DOSYA, 0.004), k)
    cizgiler(k, 0.46, 4, 0.08, 0.115, GRI, -0.024, kal=0.045); return k
def koli(m, s=1.0):
    """raf kutusu: renkli gövde, kapak, beyaz etiket"""
    k = bos(); k.scale = (s, s, s); kutu(f"kl{len(bpy.data.objects)}", (0.50, 0.40, 0.36), (0, 0, 0.18), m, pah=0.025).parent = k; kutu(f"kp{len(bpy.data.objects)}", (0.53, 0.43, 0.09), (0, 0, 0.375), m, pah=0.02).parent = k
    dik(levha(f"et{len(bpy.data.objects)}", 0.27, 0.15, 0.015, 0.03, (0, -0.205, 0.17), BEYAZ, 0.003), k); cizgiler(k, 0.19, 2, 0.20, 0.055, GRI, -0.217, kal=0.025); return k
def raf(x0, z0, nx, nz, ax=0.66, az=0.66, y=0.35):
    """metal raf; dönen değer: göz (i, j) tabanının konumu"""
    w = nx*ax
    for i in range(nz+1): kutu("rt", (w+0.12, 0.56, 0.05), (x0, y, z0+i*az), METAL, pah=0.012)
    for sx in (-1, 1):
        for sy in (-1, 1): kutu("rd", (0.07, 0.07, nz*az+z0+0.02), (x0+sx*(w/2+0.06), y+sy*0.26, (nz*az+z0)/2), GOVDE, pah=0.012)
    return lambda i, j: (x0-w/2+ax*(i+0.5), y-0.02, z0+0.025+j*az)
def pano(w, h, n, renkler, konum):
    """kapıdaki liste: ahşap pano, kâğıt, satır başına renkli kare + çizgi; satırlar ayrı köklerde"""
    k = bos(konum); dik(levha("pn", w+0.16, h+0.24, 0.06, 0.06, (0, 0.04, 0), AHSAP, 0.012), k); dik(levha("pk", w, h, 0.02, 0.03, (0, 0, -0.03), KAGIT, 0.004), k); dik(levha("kls", 0.34, 0.12, 0.06, 0.03, (0, -0.02, h/2+0.05), CELIK_PARLAK, 0.01), k); S = []; a = (h-0.12)/n
    for i in range(n):
        r = bos((0, -0.02, h/2-0.09-a*(i+0.5))); r.parent = k; dik(levha(f"pr{i}", a*0.62, a*0.62, 0.025, 0.02, (-w/2+0.08+a*0.31, 0, 0), renkler[i], 0.004), r)
        u = w-0.30-a*0.62; dik(levha(f"pc{i}", u*(1, 0.8, 0.92)[i % 3], a*0.26, 0.018, a*0.12, (-w/2+0.16+a*0.62+u*(1, 0.8, 0.92)[i % 3]/2, 0, 0), GRI, 0.003), r); S.append(r)
    return k, S, a
if KARE == "cop":
    # çöp kutusuna atılan dosya; kutu boşaltılır, ama dosya diskin üstünde duruyor
    C = bos((-0.45, 0, 0)); g = tor("cop_g", [(0.0, 0.03), (0.38, 0.03), (0.50, 1.02), (0.53, 1.02), (0.53, 1.07), (0.47, 1.07), (0.355, 0.06), (0.0, 0.06)], TAS[5], 72); g.parent = C
    for i in range(12): a = 2*math.pi*i/12; o = tel(f"cz{i}", [(0.395*math.cos(a), 0.395*math.sin(a), 0.12), (0.495*math.cos(a), 0.495*math.sin(a), 0.95)], 0.018, BEYAZ, ana=C)
    KP = bos((-0.53, 0, 1.09)); KP.parent = C; k_ = silindir("kpk", 0.56, 0.06, (0.53, 0, 0.0), TAS[5], 72, 0.015); k_.parent = KP; h_ = simit("kpt", 0.10, 0.025, (0.53, 0, 0.06), CELIK, (math.pi/2, 0, 0)); h_.parent = KP
    D = kagit(0.82); DK = bos((0.62, 0.10, 0.0)); kutu("dsk", (1.02, 1.30, 0.20), (0, 0, 0.12), GOVDE, pah=0.05).parent = DK; PL = silindir("plk", 0.44, 0.03, (0, 0.10, 0.245), CELIK_PARLAK, 96, 0.006); PL.parent = DK; silindir("gbk", 0.10, 0.06, (0, 0.10, 0.27), METAL, 48, 0.01).parent = DK
    KL = bos((0.36, -0.46, 0.27)); KL.parent = DK; kl_ = kutu("kol", (0.05, 0.56, 0.025), (0, 0.27, 0.02), METAL, pah=0.008); kl_.parent = KL; silindir("klp", 0.09, 0.07, (0, 0, 0), METAL, 40, 0.01).parent = KL
    for i in range(4): dik(silindir(f"dl{i}", 0.018, 0.03, (-0.36+i*0.08, -0.65, 0.12), YES if i % 2 else ISIK, 20), DK)
    HD = kagit(0.82); SR = yazi("?", 0.62, (0, 0, 0), TUR, None, 0.05)
    PC = [kure(f"pc{i}", 0.035+0.012*(i % 3), (0, 0, 0), (BEYAZ, DOSYA, GRI)[i % 3], 12) for i in range(22)]
    def h(t):
        a = ease((t-0.4)/1.0); D.location = (-0.45+0.55*(1-a), -0.12*(1-a), 0.62+1.75*(1-a)+0.55*math.sin(math.pi*a)); D.rotation_euler = (0, 0.5*(1-a)+0.10, 0.25*(1-a)); D.scale = (0.82*(1-0.12*a),)*3 if t < 2.7 else YOK3
        kp_ = ease(t/0.35)*(1-ease((t-1.45)/0.35)); ac2 = ease((t-2.3)/0.3)*(1-ease((t-3.6)/0.3)); KP.rotation_euler = (0, -1.75*max(kp_, ac2), 0)
        C.rotation_euler = (0, 0.10*math.sin((t-1.8)*16)*math.exp(-6*(t-1.8)) if t > 1.8 else 0, 0)
        for i, o in enumerate(PC):
            u = (t-2.45-0.02*i)/1.0
            if 0 < u < 1: an = i*2.4; o.location = (-0.45+0.62*u*math.cos(an), 0.62*u*math.sin(an)-0.1, 0.9+1.9*u-1.0*u*u); q = 1-u*u; o.scale = (q, q, q)
            else: o.scale = YOK3
        y = ease((t-3.5)/1.0); C.location.x = -0.45-0.30*y; DK.location = (0.62+2.2*(1-y), 0.10, 0); DK.rotation_euler = (0, 0, -0.10*(1-y)); PL.rotation_euler = (0, 0, t*7); KL.rotation_euler = (0, 0, 0.28+0.12*math.sin(t*5))
        b = pop(t, 4.5, 0.6); HD.scale = (0.82*b,)*3; HD.location = (0.62, -0.05, 0.75+0.32*0.82+0.03*math.sin(t*2.4)); HD.rotation_euler = (0, 0, 0.30*math.sin((t-4.5)*1.1)); c = pop(t, 5.4, 0.5); SR.scale = (c, c, c); SR.location = (0.62, -0.05, 1.86); SR.rotation_euler = (math.pi/2, 0.12*math.sin(t*3), 0)
    HAREKET.append(h); IS0 = (0, 0, 1.2)
elif KARE == "depo":
    # disk = depo: raflarda kutular, kapıda liste
    G = raf(0.42, 0.30, 3, 4); R_ = [(ACIKG, GRI)[(i+j) % 2] for j in range(4) for i in range(3)]; HED = [(1, 2), (0, 1), (2, 3)]; SRA = [(1, 2), (0, 1), (2, 3), (1, 0), (0, 3), (2, 1)]
    for (i, j), m in zip(SRA, RENK): R_[j*3+i] = m
    KK = []
    for j in range(4):
        for i in range(3): k = koli(R_[j*3+i]); k.location = G(i, j); k.rotation_euler = (0, 0, 0.05*((i*5+j*3) % 3-1)); KK.append((k, i, j, G(i, j)))
    P, S, a_ = pano(0.86, 1.42, 6, RENK, (-1.02, -0.42, 1.45)); P.rotation_euler = (0, 0, 0.22)
    kutu("dir", (0.10, 0.10, 0.75), (-1.02, -0.33, 0.37), GOVDE, pah=0.02); kutu("dirt", (0.5, 0.4, 0.05), (-1.02, -0.33, 0.03), GOVDE, pah=0.02)
    OK_ = bos(); o_ = tel("okt", [(0, 0, 0), (0.24, 0, 0)], 0.035, KIR, ana=OK_); bpy.ops.mesh.primitive_cone_add(radius1=0.085, depth=0.16, location=(0.30, 0, 0), rotation=(0, math.pi/2, 0)); bpy.context.object.data.materials.append(KIR); bpy.context.object.parent = OK_
    def h(t):
        for q, (k, i, j, p) in enumerate(KK): b = pop(t, 0.15+0.09*q, 0.4); k.scale = (b, b, b); k.location = p
        for q, r in enumerate(S): b = pop(t, 3.0+0.12*q, 0.35); r.scale = (b, b, b)
        for n, (i, j) in enumerate(HED):
            a = 4.6+1.55*n; u = ease((t-a)/0.35)*(1-ease((t-a-1.2)/0.3)); g = 1+0.16*u; b = S[n].scale[0]; S[n].scale = (b*g, b*g, b*g); S[n].location.y = -0.02-0.10*u
            v = ease((t-a-0.35)/0.35)*(1-ease((t-a-1.2)/0.3)); k, _, _, p = KK[j*3+i]; k.location = (p[0], p[1]-0.46*v, p[2]+0.03*v)
        n = min(2, max(0, int((t-4.6)/1.55))); i, j = HED[n]; q = G(i, j); f = (t-4.6-1.55*n); v = ease((f-0.1)/0.3)*(1-ease((f-1.25)/0.25)) if t > 4.6 else 0; v = max(v, 0.001); OK_.scale = (v, v, v); OK_.location = (-1.02+0.52, -0.62, 1.45+0.71-0.09-a_*(n+0.5))
        an = math.atan2(q[2]+0.2-OK_.location.z, q[0]-0.2-OK_.location.x); OK_.rotation_euler = (0, -an, 0); OK_.location.x += 0.05*math.sin(t*8)
    HAREKET.append(h); IS0 = (0, 0, 1.5)
elif KARE == "liste":
    # silgi listeden tek satırı siler, raftaki kutu yerinde kalır, gözün boş ışığı yanar
    G = raf(0.30, 0.28, 3, 2, 0.72, 0.70, 0.75); HK = None; LMB = []
    for j in range(2):
        for i in range(3):
            hd = (i, j) == (2, 1); k = koli(DOSYA if hd else RENK[(i+j*3+(i > 0)) % 5+(1 if False else 0)] if RENK[(i+j*3+(i > 0)) % 5] is not TUR else TAS[5]); k.location = G(i, j)
            if hd: HK = k; HP = G(i, j)
            m_ = isikli(f"lm{i}{j}", (0.08, 1.0, 0.3), 0.0) if hd else KIR; o = kure(f"lam{i}{j}", 0.045, (G(i, j)[0], 0.45, 0.30+0.70*j), m_, 20); LMB.append((o, hd, m_))
    P, S, a_ = pano(1.05, 1.30, 5, [MAVI, TAS[2], DOSYA, TAS[3], TAS[4]], (-0.55, -0.62, 1.62)); P.rotation_euler = (0, 0, 0.16)
    SL = bos(); kutu("slg", (0.30, 0.13, 0.17), (0, 0, 0), mat("silgi", (0.95, 0.45, 0.55), 0.0, 0.6), pah=0.03).parent = SL; kutu("slk", (0.15, 0.135, 0.175), (0.10, 0, 0), MAVI, pah=0.02).parent = SL
    TZ = [kure(f"tz{i}", 0.018+0.006*(i % 3), (0, 0, 0), (BEYAZ, DOSYA)[i % 2], 10) for i in range(16)]; RY = bos((HP[0], HP[1]-0.35, HP[2]+0.2))
    for i in range(10): a = 2*math.pi*i/10; tel(f"ry{i}", [(0.40*math.cos(a), 0, 0.34*math.sin(a)), (0.50*math.cos(a), 0, 0.43*math.sin(a))], 0.014, TUR, ana=RY)
    zr = 0.65-0.09-a_*2.5
    def h(t):
        u = (t-2.2)/1.9; f = min(max(u, 0), 1); git = ease((t-1.2)/0.9)*(1-ease((t-4.4)/0.7)); x = -0.44+0.88*f; s = math.sin(t*16)*0.04 if 0 < u < 1 else 0
        c = math.cos(0.16); n = math.sin(0.16); lx = x; ly = -0.14-1.2*(1-git); SL.location = (-0.55+lx*c-ly*n, -0.62+lx*n+ly*c, 1.62+zr+s+0.5*(1-git)); SL.rotation_euler = (0, 0, 0.16); SL.scale = (1, 1, 1) if git > 0.01 else YOK3
        r = S[2]; g = max(0.001, 1-f); r.scale = (g, 1, 1) if f < 0.99 else YOK3; r.location.x = 0.44*f; r.location.y = -0.02
        for i, o in enumerate(TZ):
            w = t-2.3-0.11*i
            if 0 < w < 0.9: xx = -0.44+0.88*min(1, (0.1+0.11*i)/1.9); o.location = (-0.55+xx+0.1*math.sin(i*2), -0.86, 1.62+zr-0.05-1.4*w*w); o.scale = (1, 1, 1)
            else: o.scale = YOK3
        for o, hd, m in LMB:
            if hd: guc(m, 5.0*ease((t-5.4)/0.3)); q = 1+0.9*max(0, math.sin((t-5.4)*4))*(1 if t > 5.4 else 0)*0.5+(0.4 if t > 5.4 else 0); o.scale = (q, q, q)
        b = 0.04*abs(math.sin((t-6.4)*5))*math.exp(-0.7*(t-6.4)) if t > 6.4 else 0; HK.location = (HP[0], HP[1]-0.14*ease((t-6.2)/0.4), HP[2]+b)
        q = pop(t, 6.4, 0.5)*(1+0.05*math.sin(t*5)); RY.scale = (q, q, q)
    HAREKET.append(h); IS0 = (0, 0, 1.5)
elif KARE == "raf":
    # kurtarma programı: büyüteç rafları tek tek dolaşır, listede olmayan kutuyu bulur
    G = raf(0.0, 0.30, 3, 4, 0.70, 0.66); HI, HJ = 1, 1; KK = {}
    for j in range(4):
        for i in range(3):
            if (i, j) in ((0, 2), (2, 0)): continue
            k = koli(DOSYA if (i, j) == (HI, HJ) else [MAVI, TAS[2], TAS[3], TAS[4], TAS[5]][(i*2+j*3) % 5]); k.location = G(i, j); KK[(i, j)] = k
    MK, MS = mercek((0, -0.8, 1.5)); MK.scale = (0.78,)*3; YOL_ = [(i if j % 2 else 2-i, j) for j in (3, 2, 1) for i in range(3)]; YOL_ = YOL_[:YOL_.index((HI, HJ))+1]; ADM = 0.62; T1 = 1.0+ADM*(len(YOL_)-1)
    D = kagit(0.74); RY = bos((0, 0, 0))
    for i in range(14): a = 2*math.pi*i/14; tel(f"ry{i}", [(0.62*math.cos(a), 0, 0.62*math.sin(a)), (0.76*math.cos(a), 0, 0.76*math.sin(a))], 0.016, TUR, ana=RY)
    def h(t):
        u = max(0, (t-1.0)/ADM); i = min(len(YOL_)-1, int(u)); f = ease((u-i-0.35)/0.65) if i < len(YOL_)-1 else 0; A = G(*YOL_[i]); B = G(*YOL_[min(i+1, len(YOL_)-1)]); gr = ease(t/0.9); cek = ease((t-T1-1.1)/0.8)
        MK.location = (A[0]+(B[0]-A[0])*f+1.6*(1-gr)+0.62*cek, -0.45-0.25*cek, A[2]+(B[2]-A[2])*f+0.21-0.62*cek); MK.rotation_euler = (0, 0.06*math.sin(t*4), 0)
        for (a, b), k in KK.items():
            p = G(a, b); q = YOL_.index((a, b)) if (a, b) in YOL_ else 99; w = t-1.0-ADM*q; z = 0.05*math.exp(-6*w)*abs(math.sin(w*12)) if 0 < w < 1 and (a, b) != (HI, HJ) else 0; k.location = (p[0], p[1], p[2]+z)
        v = ease((t-T1-0.4)/0.6); p = G(HI, HJ); KK[(HI, HJ)].location = (p[0], p[1]-0.52*v, p[2]+0.02+0.03*abs(math.sin(t*6))*v*math.exp(-0.5*max(0, t-T1-1)))
        c = pop(t, T1+1.3, 0.6); D.scale = (0.74*c,)*3; D.location = (p[0], p[1]-0.62, p[2]+0.50+0.52*ease((t-T1-1.3)/0.7)+0.03*math.sin(t*2.5)); D.rotation_euler = (0, 0, 0.35*math.sin((t-T1)*1.0))
        q = pop(t, T1+1.9, 0.5)*(1+0.05*math.sin(t*5)); RY.scale = (q, q, q); RY.location = (D.location.x, D.location.y+0.08, D.location.z)
    HAREKET.append(h); IS0 = (0, 0, 1.5)
elif KARE == "ustune":
    # üstüne yeni veri yazılınca eski kutu gider; ikinci gözde yeni kutu durdurulur
    G = raf(0.0, 0.95, 2, 1, 1.02, 0.95, 0.20); kutu("alt", (2.16, 0.56, 0.05), (0, 0.20, 0.30), METAL, pah=0.012)
    A_ = koli(DOSYA, 1.35); B_ = koli(DOSYA, 1.35); Y1 = koli(MAVI, 1.35); Y2 = koli(MAVI, 1.35); pA, pB = G(0, 0), G(1, 0)
    PR = [kutu(f"pr{i}", (0.10+0.03*(i % 3), 0.09, 0.08+0.02*(i % 2)), (0, 0, 0), DOSYA if i % 3 else BEYAZ, pah=0.012, seg=2) for i in range(26)]
    X_ = bos(); dik(silindir("xd", 0.40, 0.07, (0, 0, 0), KIRM, 64, 0.02), X_); x_ = kutu("xc", (0.54, 0.05, 0.12), (0, -0.045, 0), BEYAZ, pah=0.02); x_.parent = X_
    rg = [((i*37) % 26/26, (i*17) % 26/26, (i*11) % 26/26) for i in range(26)]
    def h(t):
        a = ease((t-0.8)/0.9); vur = t-1.7; Y1.location = (pA[0]-0.0, pA[1]-2.6*(1-a), pA[2]+0.55*(1-a)); Y1.rotation_euler = (0, 0, 0.3*(1-a)); A_.location = pA; A_.scale = (1.35,)*3 if vur < -0.08 else YOK3
        for i, (o, (p, q, r)) in enumerate(zip(PR, rg)):
            w = vur+0.06
            if w > 0:
                vx = (p-0.5)*1.9-0.25; vz = 0.9+1.5*q; z = pA[2]+0.25*r+vz*w-3.2*w*w; y = pA[1]-0.35-(0.5+0.8*r)*min(w, 1.0); x = pA[0]+vx*min(w, 1.0); z = max(z, 0.05); o.location = (x, y, z); o.rotation_euler = (min(w, 1)*5*p, min(w, 1)*4*q, r*6); s = 1-ease((t-3.9)/0.6); s = max(s, 0.001); o.scale = (s, s, s)
            else: o.scale = YOK3
        B_.location = (pB[0], pB[1], pB[2]+(0.03*abs(math.sin((t-7)*6))*math.exp(-1.2*(t-7)) if t > 7 else 0)); b = ease((t-4.8)/1.2); gr = ease((t-6.6)/1.0); Y2.location = (pB[0]+2.4*gr, pB[1]-2.9+1.45*b, pB[2]+0.20); Y2.scale = (1.35,)*3 if 4.8 < t < 7.6 else YOK3
        c = pop(t, 5.8, 0.4); X_.scale = (0.6*c,)*3; X_.location = (pB[0]-0.02*(1-gr), pB[1]-1.85+1.30*ease((t-7.0)/0.7), pB[2]+0.42-0.12*gr); X_.rotation_euler = (0, 0.10*math.sin((t-5.8)*14)*math.exp(-3*(t-5.8)) if t > 5.8 else 0, 0)
    HAREKET.append(h); IS0 = (0, 0, 1.3)
elif KARE == "telefon":
    # fabrika ayarları: ekrandaki dosyalar silinir, telefon temiz biçimde yeni sahibine gider
    T_ = bos((0, -0.1, 1.42)); dik(levha("tlf", 1.02, 2.06, 0.11, 0.15, (0, 0, 0), GOVDE, 0.03), T_); dik(levha("ekr", 0.92, 1.94, 0.02, 0.11, (0, -0.055, 0), mat("ekr_m", (0.80, 0.87, 0.95), 0.0, 0.25, **{"Emission Color": (0.75, 0.86, 1.0, 1), "Emission Strength": 0.25}), 0.004), T_); dik(levha("cnt", 0.24, 0.05, 0.02, 0.024, (0, -0.066, 0.88), SIYAH, 0.003), T_)
    KG = []
    for r in range(4):
        for c in range(3): k = kagit(0.36, [DOSYA, MAVI, TAS[2], TAS[3], TAS[4]][(r*3+c*2) % 5]); k.parent = T_; k.location = (-0.29+0.29*c, -0.10, 0.62-0.36*r); KG.append((k, r, c))
    OK_ = bos((0, -0.12, -0.05)); OK_.parent = T_; P_ = [(0.27*math.cos(a), 0, 0.27*math.sin(a)) for a in [math.radians(60+290*i/40) for i in range(41)]]; tel("dng", P_, 0.042, TUR, ana=OK_)
    bpy.ops.mesh.primitive_cone_add(radius1=0.12, depth=0.20, location=(0.27*math.cos(math.radians(356)), 0, 0.27*math.sin(math.radians(356)))); q_ = bpy.context.object; q_.data.materials.append(TUR); q_.parent = OK_
    TK = tel("tik", [(-0.22, -0.10, 0.0), (-0.06, -0.10, -0.17), (0.25, -0.10, 0.20)], 0.055, YES, ana=T_); K2 = kisi((1.9, 0.3, 0), TAS[2], 1.75)
    def h(t):
        b = ease((t-0.1)/0.7); y = ease((t-7.6)/1.1); T_.location = (0-0.30*y, -0.1-0.25*y, 1.42-1.9*(1-b)); T_.scale = (1-0.22*y,)*3; T_.rotation_euler = (math.radians(-5), 0, 0.22*math.sin(t*0.8)*(1-y)+0.25*y)
        for n, (k, r, c) in enumerate(KG):
            a = 0.7+0.06*n; s = pop(t, a, 0.35); sil = 1.6+0.0*n; ilk = ((n*7) % 12)
            g = ease((t-(2.3+0.42*ilk/2))/0.35) if ilk < 5 else ease((t-(5.5+0.09*(ilk-5)))/0.35); s = max(0.001, s*(1-g)); k.scale = (0.36*s,)*3; k.location.y = -0.10-0.25*g; k.rotation_euler = (0, 0, 1.6*g)
        v = pop(t, 4.5, 0.5)*(1-ease((t-6.7)/0.3)); v = max(0.001, v); OK_.scale = (v, v, v); OK_.rotation_euler = (0, 7.0*ease((t-4.9)/1.8), 0)
        w = pop(t, 6.9, 0.5); TK.scale = (w, w, w); K2.location = (1.9-1.12*ease((t-7.4)/1.2), 0.35, 0.06*abs(math.sin(t*7))*(1-ease((t-8.5)/0.3)) if t > 7.4 else 0); K2.scale = (1.5,)*3
    HAREKET.append(h); IS0 = (0, 0, 1.45)
def hareket(scene, *a):
    for h in HAREKET: h((scene.frame_current-1)/24.0)
dunya("studio.exr" if os.path.exists(HDRI+"studio.exr") else "interior.exr", 0.42, 0.8)
sc.view_settings.exposure = -0.6
X, Y, Z = IS0
alan_isik((X-3.2, Y-4.2, Z+3.2), IS0, 240, 2.4); alan_isik((X+3.8, Y-2.8, Z+1.4), IS0, 130, 2.0, (1.0, 0.92, 0.85)); alan_isik((X+0.5, Y+2.6, Z+3.6), IS0, 150, 2.0, (0.85, 0.92, 1.0))
KAMERA = {
    "cop": ((0.5, -5.4, 2.1), (0, 0, 1.15), 42, None), "depo": ((-0.3, -6.9, 2.2), (-0.02, 0, 1.5), 42, None), "liste": ((0.6, -6.2, 2.1), (0.12, 0, 1.4), 42, None),
    "raf": ((0.2, -5.3, 2.1), (0, 0, 1.45), 42, None), "ustune": ((0.3, -5.2, 2.2), (0.05, 0, 1.2), 42, None), "telefon": ((0.2, -5.7, 1.9), (0.1, 0, 1.35), 42, None),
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
