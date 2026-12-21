"""Kozmos Lab - Temassiz kart: tamamen kodla (Blender/Cycles) gercekci 3D sahne.
Kullanim: python3 sahne.py <kare: turnike|ic|okuyucu|uyanis|titreme|iki> <cikti.png> [olcek=1.0] [ornek=128]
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



# ======================= TEMASSIZ KART =======================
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

ZEMIN = mat("studyo", (0.86, 0.88, 0.91), 0.0, 0.55)
PVC = mat("pvc", (0.015, 0.10, 0.42), 0.0, 0.28, **{"Coat Weight": 0.6})
PVC2 = mat("pvc2", (0.75, 0.16, 0.06), 0.0, 0.28, **{"Coat Weight": 0.6})
PVC_ALT = mat("pvc_alt", (0.93, 0.93, 0.95), 0.0, 0.4)
BAKIR = mat("bakir", (0.85, 0.38, 0.16), 1.0, 0.22)
ALTIN = mat("altin", (0.95, 0.70, 0.25), 1.0, 0.2)
SILIKON = mat("silikon", (0.03, 0.03, 0.045), 0.3, 0.2, **{"Coat Weight": 0.8, "Emission Color": (0.15, 1.0, 0.45, 1), "Emission Strength": 0.0})
GOVDE = mat("okuyucu_govde", (0.06, 0.07, 0.085), 0.1, 0.35, **{"Coat Weight": 0.4})
GOVDE_A = mat("turnike_govde", (0.72, 0.74, 0.77), 0.9, 0.25)
BEYAZ = mat("beyaz", (0.95, 0.95, 0.95), 0.0, 0.3)
HALKA = isikli("halka", (0.15, 0.5, 1.0), 3.0)
YESIL_L = isikli("yesil_l", (0.08, 1.0, 0.3), 0.0)
KIRMIZI_L = isikli("kirmizi_l", (1.0, 0.08, 0.04), 0.0)
ELEKTRON = isikli("elektron", (0.1, 0.75, 1.0), 7.0)
ALAN = isikli("alan", (0.12, 0.42, 1.0), 2.2)
DALGA = isikli("dalga", (1.0, 0.45, 0.05), 3.0)

KW, KH, KR = 0.856, 0.54, 0.032*1.0
BOB = bobin_yolu(KW-0.07, KH-0.07, 4, 0.016)
def kart(on=PVC, seffaf=False, bobinli=True):
    """kart kökü (boş nesne) + katmanlar; yüzü +z"""
    bpy.ops.object.empty_add(location=(0, 0, 0)); k = bpy.context.object
    alt = levha("kart_alt", KW, KH, 0.010, KR, (0, 0, -0.006), PVC_ALT); alt.parent = k
    if bobinli:
        tel("bobin", BOB, 0.0042, BAKIR, 0.004, k)
        for x, y in ((KW/2-0.10, 0.05),): pass
        c = levha("cip_taban", 0.13, 0.115, 0.006, 0.015, (-0.20, 0.03, 0.004), ALTIN, 0.001); c.parent = k
        s = levha("cip", 0.062, 0.062, 0.012, 0.004, (-0.20, 0.03, 0.010), SILIKON, 0.001); s.parent = k
        p0, p1 = BOB[0], BOB[-1]
        tel("uc1", [(p1[0], p1[1]), (p1[0]-0.02, 0.05), (-0.135, 0.05)], 0.0035, BAKIR, 0.007, k)
        tel("uc2", [(-0.135, 0.01), (KW/2-0.05, 0.01)], 0.0035, BAKIR, 0.010, k)
    ust = None
    if not seffaf:
        ust = levha("kart_ust", KW, KH, 0.008, KR, (0, 0, 0.018), on); ust.parent = k
        y = levha("kart_serit", KW-0.12, 0.05, 0.002, 0.02, (0, -0.16, 0.0232), BEYAZ, 0); y.parent = ust; y.matrix_parent_inverse.identity(); y.location = (0, -0.16, 0.0052)
        for i in range(4):          # temassız dalga işareti
            r = 0.022+0.02*i
            w = tel(f"isaret{i}", [(r*math.cos(a), r*math.sin(a)) for a in [math.radians(-42+84*j/12) for j in range(13)]], 0.004, BEYAZ, 0.0); w.parent = ust; w.location = (0.24, 0.12, 0.005)
    return k, ust
def okuyucu(konum, acik=False, olcek=1.0):
    """okuyucu kutusu; acik: kapağı yok, bobini görünür"""
    bpy.ops.object.empty_add(location=konum); k = bpy.context.object
    g = levha("ok_govde", 1.25, 0.95, 0.16, 0.10, (0, 0, -0.10), GOVDE, 0.02); g.parent = k
    if acik:
        ic = levha("ok_ic", 1.10, 0.80, 0.02, 0.06, (0, 0, -0.012), mat("kart_pcb", (0.02, 0.20, 0.11), 0.0, 0.4), 0.002); ic.parent = k
        tel("ok_bobin", bobin_yolu(0.98, 0.68, 5, 0.024, 0.10), 0.0075, BAKIR, 0.006, k)
        for i in range(3):
            e = levha(f"ok_cip{i}", 0.10, 0.07, 0.025, 0.006, (-0.16+i*0.16, 0.0, 0.008), SILIKON if False else DOKME, 0.002); e.parent = k
    else:
        h = tel("ok_halka", yol_dikdortgen(1.05, 0.75, 0.10)+[yol_dikdortgen(1.05, 0.75, 0.10)[0]], 0.012, HALKA, -0.016, k)
        for i in range(4):
            r = 0.05+0.055*i
            w = tel(f"ok_isaret{i}", [(r*math.cos(a)-0.10, r*math.sin(a)) for a in [math.radians(-45+90*j/14) for j in range(15)]], 0.010, BEYAZ, -0.018, k)
    return k
def alan_cizgileri(merkez, n=5, m=ALAN):
    """bobin alanı: dikey düzlemlerde kapalı ilmekler"""
    L = []
    for a in (0, math.pi):
        for i in range(n):
            R = 0.16+0.13*i
            P = []
            for j in range(49):
                q = 2*math.pi*j/48
                P.append((math.cos(a)*(0.46+R*0.75*math.cos(q)-0.0), 0.0, R*1.15*math.sin(q)))
            o = tel(f"alan{i}_{a:.0f}", P, 0.0045, m, konum=merkez); L.append((o, i))
    return L

def fon():
    """stüdyo fonu: zemin + yumuşak kıvrımla yükselen arka duvar"""
    P = [(-9.0, 0.0), (4.0, 0.0)] + [(4.0+3*math.sin(a), 3-3*math.cos(a)) for a in [math.pi/2*i/16 for i in range(1, 17)]] + [(7.0, 16.0)]
    me = bpy.data.meshes.new("fon"); V = []; F = []
    for y, z in P: V += [(-16, y, z), (16, y, z)]
    for i in range(len(P)-1): F.append((2*i, 2*i+1, 2*i+3, 2*i+2))
    me.from_pydata(V, [], F); me.update()
    for f in me.polygons: f.use_smooth = True
    o = bpy.data.objects.new("fon", me); sc.collection.objects.link(o); o.data.materials.append(ZEMIN)
fon()
HAREKET = []
if KARE == "turnike":
    kutu("direk", (0.95, 1.1, 2.2), (0, 0.25, 1.1), GOVDE_A, pah=0.05)
    kutu("yan", (0.35, 2.6, 1.9), (-0.95, 0.9, 0.95), GOVDE_A, pah=0.05)
    kutu("kanat", (1.3, 0.05, 0.9), (1.2, 0.8, 1.2), mat("cam_kanat", (0.55, 0.80, 0.95), 0.0, 0.05, **{"Alpha": 0.45}), pah=0.02)
    ok = okuyucu((0, -0.02, 2.33)); ok.rotation_euler = (math.radians(32), 0, 0); ok.scale = (0.9, 0.9, 0.9)
    lam = levha("lamba", 0.5, 0.05, 0.02, 0.02, (0, -0.31, 1.95), YESIL_L, 0.003); lam.rotation_euler = (math.pi/2, 0, 0)
    k, u = kart(PVC)
    n = Vector((0, -math.sin(math.radians(32)), math.cos(math.radians(32))))
    def h(t):
        e = ease((t-0.6)/2.0); k.rotation_euler = (math.radians(32+18*(1-e)), math.radians(-14*(1-e)), math.radians(16*(1-e)))
        k.location = Vector((0, -0.02, 2.33)) + n*(0.10+0.95*(1-e)) + Vector((0.55*(1-e), -0.55*(1-e), 0))
        guc(YESIL_L, 9.0*ease((t-2.6)/0.2)); guc(HALKA, 2.0+1.2*math.sin(t*4) if t < 2.6 else 5.0)
    HAREKET.append(h); IS0 = (0, 0, 2.3)
elif KARE == "ic":
    k, u = kart(PVC); k.location = (0, 0, 0.35); k.rotation_euler = (0, 0, math.radians(12))
    def h(t):
        e = ease((t-0.5)/2.2); u.location = (0.0, 0.16*e, 0.018+0.42*e); u.rotation_euler = (math.radians(38*e), 0, 0)
        k.rotation_euler = (0, 0, math.radians(12-1.6*t)); guc(SILIKON, 0.0)
    HAREKET.append(h); IS0 = (0, 0, 0.4)
elif KARE == "okuyucu":
    ok = okuyucu((0, 0, 0.35), acik=True); L = alan_cizgileri((0, 0, 0.36))
    L2 = alan_cizgileri((0, 0, 0.36), 3)
    for o, i in L2: o.rotation_euler = (0, 0, math.pi/2)
    def h(t):
        for o, i in L+L2:
            s = 0.55+0.6*((t*0.45+i*0.2) % 1.0); o.scale = (s, 1, s)
        guc(ALAN, 2.2+1.4*math.sin(t*7))
    HAREKET.append(h); IS0 = (0, 0, 0.5)
elif KARE == "uyanis":
    ok = okuyucu((0, 0, 0.2), acik=False); L = alan_cizgileri((0, 0, 0.22), 4)
    k, u = kart(PVC, seffaf=True); E = [kure(f"e{i}", 0.0125, (0, 0, 0), ELEKTRON) for i in range(34)]
    for e in E: e.parent = k
    def h(t):
        e = ease((t-0.4)/2.0); k.location = (0.9*(1-e), -0.2*(1-e), 0.62+0.45*(1-e)); k.rotation_euler = (math.radians(6), math.radians(-10*(1-e)), 0)
        a = ease((t-1.9)/1.0)
        for i, o in enumerate(E):
            p = nokta(BOB, i/len(E) + max(0, t-1.9)*0.045); o.location = (p[0], p[1], 0.010); s = max(0.001, a); o.scale = (s, s, s)
        for o, i in L:
            s = 0.6+0.5*((t*0.45+i*0.25) % 1.0); o.scale = (s, 1, s)
        guc(SILIKON, 5.0*ease((t-3.2)/0.6)*(0.8+0.2*math.sin(t*6)))
    HAREKET.append(h); IS0 = (0, 0, 0.6)
elif KARE == "titreme":
    # okuyucu altta, kart üstte; aradaki alan çizgisi kartın yük anahtarlamasıyla titrer
    ok = okuyucu((0, 0, 0.3), acik=True); k, u = kart(PVC, seffaf=True); k.location = (0, 0.1, 1.62); k.rotation_euler = (math.radians(38), 0, 0)
    NP = 360; Z0, Z1 = 0.36, 1.50; bit = [1, 0, 1, 1, 0, 1, 0, 0, 1, 0]
    W = [tel(f"dalga{j}", [(0, 0, Z0+(Z1-Z0)*i/(NP-1)) for i in range(NP)], 0.011, DALGA) for j in range(1)]
    def h(t):
        for o in W:
            for i, q in enumerate(o.data.splines[0].points):
                x = i/(NP-1); f = x*4.0 + t*0.9; b = bit[int(math.floor(f)) % len(bit)]
                nb = bit[int(math.floor(f)+1) % len(bit)]; g = b + (nb-b)*ease((f-math.floor(f)-0.8)/0.2)
                uc = min(1.0, x/0.06, (1-x)/0.06)
                q.co = (uc*(0.09+0.17*g)*math.sin(x*2*math.pi*16 - t*5), -0.12+0.10*x, Z0+(Z1-Z0)*x, 1)
        guc(SILIKON, 0.6+5.0*(bit[int(math.floor(4.0+t*0.9)) % len(bit)])); guc(DALGA, 3.0)
    HAREKET.append(h); IS0 = (0, 0, 0.9)
elif KARE == "iki":
    ok = okuyucu((0, 0, 0.2)); lam_k = levha("lk", 0.22, 0.05, 0.03, 0.02, (-0.17, -0.42, 0.19), KIRMIZI_L, 0.004); lam_y = levha("ly", 0.22, 0.05, 0.03, 0.02, (0.17, -0.42, 0.19), YESIL_L, 0.004)
    k1, u1 = kart(PVC); k2, u2 = kart(PVC2)
    def h(t):
        ay = ease((t-T_AYIR)/1.4); g = ease((t-0.3)/1.2)
        k1.location = (0, 0.03, 0.34+0.7*(1-g)); k1.rotation_euler = (0, 0, math.radians(4))
        k2.location = (0.05+1.25*ay, -0.03+0.1*ay, 0.40+0.7*(1-g)+0.35*math.sin(math.pi*ay)*1.0+0.05*ay); k2.rotation_euler = (0, math.radians(18*ay), math.radians(-7-10*ay))
        b = 1.0 if (t*2.2) % 1.0 < 0.55 else 0.15
        guc(KIRMIZI_L, 9.0*b if 1.5 < t < T_AYIR+1.0 else 0.0); guc(YESIL_L, 9.0 if t >= T_AYIR+1.5 else 0.0); guc(HALKA, 3.0)
    T_AYIR = float(os.environ.get("KZ_AYIR", "6.0")); HAREKET.append(h); IS0 = (0, 0, 0.4)
def hareket(scene, *a):
    for h in HAREKET: h(scene.frame_current/24.0)

dunya("studio.exr" if os.path.exists(HDRI+"studio.exr") else "interior.exr", 0.55, 0.8)
sc.view_settings.exposure = -0.6
X, Y, Z = IS0
alan_isik((X-2.2, Y-2.6, Z+2.6), IS0, 120, 1.8); alan_isik((X+2.6, Y-1.6, Z+1.4), IS0, 80, 1.4, (1.0, 0.92, 0.85)); alan_isik((X+0.5, Y+3.0, Z+2.4), IS0, 90, 1.6, (0.85, 0.92, 1.0))
KAMERA = {
    "turnike":  ((1.5, -3.6, 3.7), (0.05, 0.0, 2.2), 42, None),
    "ic":       ((0.5, -1.7, 1.75), (0, 0.05, 0.5), 42, None),
    "okuyucu":  ((0.7, -3.1, 1.9), (0, 0, 0.5), 42, None),
    "uyanis":   ((0.4, -2.3, 2.3), (0, 0, 0.5), 42, None),
    "titreme":  ((0.5, -3.9, 2.0), (0, 0, 0.95), 42, None),
    "iki":      ((0.5, -2.1, 1.9), (0.1, 0, 0.3), 42, None),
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
