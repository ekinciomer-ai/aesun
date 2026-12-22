"""Makinenin İçinde · ortak 3B motor (Blender Cycles). Konu betiği: from ortak3b import * ; durum listesi S, kur(f), KAM ve ANK doldurur, sonunda calistir(kur, stilli) çağırır.
Komut: python3 <konu>.py <dur.json> <ilk> <son> <cikti> [genislik] [ornek]   |   python3 <konu>.py <dur.json> nokta <cikti.json>   |   KARELER=10,50 yalnız o kareler"""
import bpy, math, json, sys, os, time, subprocess
import numpy as np
from mathutils import Vector, Matrix, noise
from bpy_extras.object_utils import world_to_camera_view as w2c
A = sys.argv[1:]; D = json.load(open(A[0])); NOKTA = A[1] == 'nokta'
RW = int(A[4]) if len(A) > 4 else 1080; SAMP = int(A[5]) if len(A) > 5 else 48
FPS = 24; T0 = [0.] + [float(x) for x in np.cumsum(D)]; NF = int(round(T0[-1] * FPS)); PI = math.pi
BURA = os.path.dirname(os.path.abspath(__file__))
def cl(x, a=0., b=1.): return min(b, max(a, x))
def sm(a, b, x): t = cl((x - a) / (b - a)); return t * t * (3 - 2 * t)
def eo(a, b, x): t = cl((x - a) / (b - a)); return 1 - (1 - t) ** 4
def lerp(a, b, t): return a + (b - a) * t
def seg(t):
    i = min(len(D) - 1, int(np.searchsorted(T0, t + 1e-6, 'right') - 1)); return i, cl((t - T0[i]) / D[i]), t - T0[i]
# ---- sahne ----
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = SAMP; sc.cycles.use_denoising = True
sc.cycles.denoiser = 'OPENIMAGEDENOISE'; sc.cycles.max_bounces = 3; sc.cycles.diffuse_bounces = 1; sc.cycles.glossy_bounces = 3
sc.cycles.transmission_bounces = 2; sc.cycles.use_adaptive_sampling = True; sc.cycles.adaptive_threshold = .06
sc.cycles.sample_clamp_indirect = 4; sc.cycles.caustics_reflective = False; sc.cycles.caustics_refractive = False
sc.render.use_persistent_data = True; sc.render.resolution_x = RW; sc.render.resolution_y = RW * 16 // 9
sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.compression = 15; sc.render.fps = FPS
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.view_settings.exposure = float(os.environ.get('POZ', '0'))

def mat(ad, c, met=0., ro=.4, coat=0., em=0., emc=None, bump=0., bs=8., var=0., aniso=None):
    m = bpy.data.materials.new(ad); m.use_nodes = True; nt = m.node_tree
    b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); I = b.inputs
    I['Base Color'].default_value = (*c, 1); I['Metallic'].default_value = met; I['Roughness'].default_value = ro
    I['Coat Weight'].default_value = coat; I['Coat Roughness'].default_value = .08
    m.cycles.emission_sampling = 'NONE'; I['Emission Color'].default_value = (*(emc or c), 1); I['Emission Strength'].default_value = em
    if bump or var:
        tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); n = nt.nodes.new('ShaderNodeTexNoise')
        mp.inputs['Scale'].default_value = aniso or (1, 1, 1); n.inputs['Scale'].default_value = bs; n.inputs['Detail'].default_value = 5
        nt.links.new(tc.outputs['Object'], mp.inputs[0]); nt.links.new(mp.outputs[0], n.inputs['Vector']); fac = n.outputs[0]
        if bump:
            bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = .05
            nt.links.new(fac, bp.inputs['Height']); nt.links.new(bp.outputs[0], I['Normal'])
        if var:
            r = nt.nodes.new('ShaderNodeMapRange'); r.inputs[3].default_value = max(.03, ro - var); r.inputs[4].default_value = ro + var
            nt.links.new(fac, r.inputs[0]); nt.links.new(r.outputs[0], I['Roughness'])
    return m, b
BOYA = mat('boya', (.012, .12, .36), 0, .34, .8, bump=.12, bs=14, var=.06)[0]
KESIT = mat('kesit', (.80, .78, .72), 0, .55, bump=.05, bs=30)[0]
CELIK = mat('celik', (.55, .57, .60), 1, .28, bump=.05, bs=6, var=.1, aniso=(1, 1, 14))[0]
KROM = mat('krom', (.80, .82, .85), 1, .10, bump=.01, bs=5, var=.04, aniso=(1, 1, 10))[0]
KOYU = mat('koyu', (.035, .038, .045), .2, .45, bump=.1, bs=12, var=.08)[0]
PIRINC = mat('pirinc', (.80, .50, .16), 1, .24, var=.06, bs=9)[0]
SARI = mat('sari', (.95, .46, .015), 0, .38, .5, bump=.05, bs=10, var=.05)[0]
CONTA = mat('conta', (.015, .015, .016), 0, .6)[0]
DOKUM = mat('dokum', (.16, .175, .20), .75, .42, bump=.35, bs=1.1, var=.14)[0]
BEYAZ = mat('beyaz', (.95, .60, .03), 0, .5)[0]
CIZ = mat('cizgi', (.02, .02, .02), 0, .6)[0]
AKIS = mat('akis', (1, .85, .45), 0, .3, 0, 5.)[0]
G = {}                                    # görünürlük grupları
def ekle(ob, g, sh=40):
    if ob.name not in sc.collection.objects: sc.collection.objects.link(ob)
    G.setdefault(g, []).append(ob); return ob
def nesne(ad, V, F, ms, idx=None, smooth=True):
    me = bpy.data.meshes.new(ad); me.from_pydata(V, [], F); 
    for m in ms: me.materials.append(m)
    if idx: me.polygons.foreach_set('material_index', idx)
    me.update(); o = bpy.data.objects.new(ad, me)
    if smooth: me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(35))
    return o
def pah(pts, r=.06, n=3):                  # profil köşelerini yuvarla
    out = []; N = len(pts)
    for k in range(N):
        p0, p, p1 = (Vector(pts[(k + j) % N]) for j in (-1, 0, 1)); a, b = p0 - p, p1 - p
        q = min(r, a.length * .45, b.length * .45); s, e = p + a.normalized() * q, p + b.normalized() * q
        for j in range(n + 1):
            t = j / n; out.append(tuple(s * (1 - t) ** 2 + p * 2 * t * (1 - t) + e * t * t))
    return out
def torna(ad, prof, mt, g, yarim=False, kesm=None, r=.06, n=96, yatay=False):
    """(yarıçap, z) kapalı profili döndürür; yarim=True: y>=0 yarısı + kesit yüzü"""
    pr = pah(prof, r) if r else prof; pr = [(max(a, .0005), z) for a, z in pr]; M = len(pr); K = n // 2 if yarim else n
    V = []; F = []; ix = []
    for k in range(K + (1 if yarim else 0)):
        a = PI * k / K if yarim else 2 * PI * k / K; c, s = math.cos(a), math.sin(a)
        V += [(q * c, q * s, z) for q, z in pr]
    R = K + 1 if yarim else K
    for k in range(K):
        k2 = (k + 1) % R
        for j in range(M):
            j2 = (j + 1) % M; F.append((k * M + j, k2 * M + j, k2 * M + j2, k * M + j2)); ix.append(0)
    if yarim: F += [tuple(range(M))[::-1], tuple(K * M + j for j in range(M))]; ix += [1, 1]
    o = nesne(ad, V, F, [mt, kesm or KESIT], ix); return ekle(o, g)
def kutu(ad, a, b, mt, g, bev=.2):
    x0, y0, z0 = a; x1, y1, z1 = b
    V = [(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]
    F = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    o = nesne(ad, V, F, [mt], None, False); ekle(o, g)
    if bev:
        m = o.modifiers.new('b', 'BEVEL'); m.width = bev; m.segments = 4; m.limit_method = 'ANGLE'
        o.data.shade_smooth(); m.harden_normals = True
    return o
def silx(ad, x0, x1, r, z, mt, g, x=None, y=0, eks='X', n=48):
    bpy.ops.mesh.primitive_cylinder_add(vertices=n, radius=r, depth=1)
    o = bpy.context.object; o.name = ad; me = o.data
    L = x1 - x0; c = (x0 + x1) / 2
    for v in me.vertices:
        a, b, k = v.co
        v.co = {'X': (c + k * L, y + a, z + b), 'Z': ((x or 0) + a, y + b, c + k * L), 'Y': ((x or 0) + a, c + k * L, z + b)}[eks]
    me.materials.append(mt); me.update(); me.shade_smooth(); me.set_sharp_from_angle(angle=.6)
    if eks != 'Z':  # yön tersini düzelt
        import bmesh; bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    if g: sc.collection.objects.unlink(o) if o.name in sc.collection.objects else None; ekle(o, g)
    return o
def kure(ad, r, mt, g, n=32):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=n, ring_count=n // 2, radius=r); o = bpy.context.object; o.name = ad
    o.data.materials.append(mt); o.data.shade_smooth(); G.setdefault(g, []).append(o); return o

P = {}   # parça adı -> nesneler (patlatma)
def par(ad, *os_): P.setdefault(ad, []).extend(os_)
def yazi(t, size, loc, g, mt, font='M900.ttf', ex=.12, off=.0):
    c = bpy.data.curves.new(t, 'FONT'); c.body = t; c.size = size; c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.extrude = ex; c.offset = off * size
    fp = os.path.join(BURA, 'font', font)
    if os.path.exists(fp): c.font = bpy.data.fonts.load(fp)
    c.materials.append(mt); o = bpy.data.objects.new(t, c); o.location = loc; o.rotation_euler = (PI / 2, 0, 0); return ekle(o, g)
def ekst(ad, pts, y0, y1, mt, g, bev=.05, delik=None):
    """x-z düzlemindeki çokgeni y boyunca kalınlaştırır"""
    n = len(pts); V = [(x, y0, z) for x, z in pts] + [(x, y1, z) for x, z in pts]; F = [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(j, j + n, (j + 1) % n + n, (j + 1) % n) for j in range(n)]
    o = nesne(ad, V, F, [mt], None, False); ekle(o, g)
    import bmesh; bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free()
    if bev:
        m = o.modifiers.new('b', 'BEVEL'); m.width = bev; m.segments = 2; m.limit_method = 'ANGLE'; m.angle_limit = .5; o.data.shade_smooth(); m.harden_normals = True
    return o
def bosalt(o, *kes):
    """nesnelerden delik açar (Boolean) ve sonucu kalıcılaştırır"""
    for q in kes: q.hide_render = True; m = o.modifiers.new('d', 'BOOLEAN'); m.object = q; m.operation = 'DIFFERENCE'; m.solver = 'EXACT'
    dg = bpy.context.evaluated_depsgraph_get(); dg.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data = me; me.shade_smooth(); me.set_sharp_from_angle(angle=.6)
    for q in kes: bpy.data.objects.remove(q)
    return o
def ebeveyn(ad, *cocuk):
    e = bpy.data.objects.new(ad, None); sc.collection.objects.link(e)
    for c in cocuk: c.parent = e
    return e
def boru(ad, pts, r, mt, g, kapali=False):
    c = bpy.data.curves.new(ad, 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 4; c.use_fill_caps = True; s = c.splines.new('POLY'); s.points.add(len(pts) - 1); s.use_cyclic_u = kapali
    for p_, q in zip(s.points, pts): p_.co = (*q, 1)
    c.materials.append(mt); return ekle(bpy.data.objects.new(ad, c), g)
def cam_malz(ad='cam', c=(.75, .88, 1), al=.16):
    m, b = mat(ad, c, 0, .05, .6); b.inputs['Alpha'].default_value = al; return m
def ortam(cizgi=True, bant=True):
    global cam
    ZEM = mat('zemin', (.052, .060, .075), 0, .42, bump=.25, bs=.35, var=.16)[0]; DUV = mat('duvar', (.030, .045, .075), 0, .6, bump=.05, bs=.3)[0]
    kutu('zemin', (-400, -400, -4), (400, 200, 0), ZEM, 'ortam', 0)
    for k in range(-6, 7): kutu(f'panel{k}', (k * 34 - 16.4, 88, 0), (k * 34 + 16.4, 92, 300), DUV, 'ortam', .8)
    kutu('bant', (-260, 87.6, 26), (260, 88.1, 34), SARI, 'ortam', .1)
    kutu('cizgi1', (-400, 40, .0), (400, 45, .06), SARI, 'ortam', 0)
    def isik(ad, loc, hed, boy, w, c, sek=None):
        l = bpy.data.lights.new(ad, 'AREA'); l.energy = w; l.color = c; l.size = boy
        if sek: l.shape = 'RECTANGLE'; l.size_y = sek
        o = bpy.data.objects.new(ad, l); o.location = loc; o.rotation_euler = (Vector(hed) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); sc.collection.objects.link(o); return o
    isik('ana', (-48, -62, 62), (0, 0, 14), 42, 42000, (1, .93, .84)); isik('dolgu', (62, -58, 26), (0, 0, 16), 40, 13000, (.70, .84, 1))
    isik('kontur', (46, 48, 44), (0, 0, 14), 12, 34000, (.62, .80, 1), 60); isik('kontur2', (-50, 42, 30), (0, 0, 12), 10, 20000, (1, .72, .42), 60)
    isik('duv', (0, 60, 130), (0, 90, 20), 120, 50000, (.45, .62, 1), 20); isik('ust', (0, -85, 120), (0, -10, 45), 60, 60000, (1, .97, .93))
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (.10, .13, .19, 1); bg.inputs[1].default_value = .5
    cam = bpy.data.objects.new('kam', bpy.data.cameras.new('kam')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.clip_start = .5; cam.data.clip_end = 2000
    cam.data.sensor_fit = 'VERTICAL'; cam.data.sensor_height = 36
    
KAM = []; ANK = {}
GRY = {}
def grup(ad, v):
    if GRY.get(ad) == v: return
    GRY[ad] = v
    for o in G.get(ad, []): o.hide_render = not v; o.hide_viewport = False
def kamera(d, dof=.95, sars=0.):
    i, u = d['i'], d['u']; K = next(k for k in KAM if k[0] == i and u <= k[2] + 1e-9)
    a = (u - K[1]) / (K[2] - K[1]); a = a * a * (3 - 2 * a) * .75 + a * .25; pos = Vector(K[3]).lerp(Vector(K[5]), a); hed = Vector(K[4]).lerp(Vector(K[6]), a)
    if sars: s = d['s']; pos += Vector((math.sin(s * 70), 0, math.cos(s * 83))) * sars; hed += Vector((0, 0, math.sin(s * 77))) * sars
    cam.location = pos; cam.rotation_euler = (hed - pos).to_track_quat('-Z', 'Y').to_euler(); cam.data.angle = math.radians(lerp(K[7], K[8], a))
    cam.data.dof.use_dof = True; cam.data.dof.focus_distance = (hed - pos).length * dof; cam.data.dof.aperture_fstop = K[9] * .16
def dunya(o, v=(0, 0, 0)): return tuple(o.matrix_world @ Vector(v))
def calistir(kur, stilli=None, alan=(), atla=None):
    """kur(f) sahneyi kurar, durum sözlüğünü döndürür; alan: nokta dosyasına yazılacak durum adları; stilli(d): True ise kare çizim stiliyle kaplanır, düşük çözünürlük yeter"""
    if NOKTA:
        R = []
        for f in range(NF):
            kur(f); bpy.context.view_layer.update(); d = kur(f); q = {}
            for k, v in ANK.items(): c = w2c(sc, cam, Vector(v)); q[k] = [round(c.x * 1080, 1), round((1 - c.y) * 1920, 1)]
            R.append(dict({'i': d['i'], 'u': round(d['u'], 4), 's': round(d['s'], 3), 'a': q}, **{k: round(float(d[k]), 4) for k in alan}))
        json.dump(dict(D=D, fps=FPS, K=R), open(A[2], 'w')); print('NOT: nokta', NF); sys.exit()
    F0, F1, OUT = int(A[1]), int(A[2]), A[3]; os.makedirs(OUT, exist_ok=True)
    KL = [int(x) for x in os.environ['KARELER'].split(',')] if os.environ.get('KARELER') else range(F0, min(F1, NF) + 1)
    for f in KL:
        t = time.time(); d = kur(f - 1)
        if atla and atla(d):   # bu kare başka sahneden gelecek (ek.py): siyah kare, süre harcanmaz
            subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-f', 'lavfi', '-i', f'color=black:s={RW}x{RW * 16 // 9}', '-frames:v', '1', f'{OUT}/f_{f:05d}.png'], check=True); continue
        kucuk = bool(stilli and stilli(d)) and RW >= 1000; w_ = 648 if kucuk else RW
        sc.render.resolution_x = w_; sc.render.resolution_y = w_ * 16 // 9; sc.cycles.seed = f; p = f'{OUT}/f_{f:05d}.png'; sc.render.filepath = p; bpy.ops.render.render(write_still=True)
        if kucuk: subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', p, '-vf', f'scale={RW}:{RW * 16 // 9}:flags=lanczos', p + '.b.png'], check=True); os.replace(p + '.b.png', p)
        print('NOT: kare', f, 'küçük' if kucuk else '', round(time.time() - t, 1), flush=True)
