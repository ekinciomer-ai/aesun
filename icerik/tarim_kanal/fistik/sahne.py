"""Yer fıstığı toprağın altında nasıl oluşur · Blender (Cycles). 1 birim = 10 cm.
kullanım: python3 sahne.py <dur.json> <ilk> <son> <klasör> [genislik] [ornek] [adim|k1,k2,..]   ·   son arg 'konum' → ekran konumları JSON"""
import bpy, math, json, sys, os
import numpy as np
from mathutils import Vector, Matrix, Euler
A = sys.argv[1:]
D = json.load(open(A[0])); F0, F1 = int(A[1]), int(A[2]); OUT = A[3]
RW = int(A[4]) if len(A) > 4 else 270; SAMP = int(A[5]) if len(A) > 5 else 12
MOD = A[6] if len(A) > 6 else '1'
FPS = 24; SEG = []; _t = 0
for d in D: SEG.append((_t, _t + d)); _t += d
TOTAL = _t; NF = int(round(TOTAL * FPS))
R = np.random.default_rng(7)
def cl(x, a=0., b=1.): return min(b, max(a, x))
def sm(a, b, x): t = cl((x - a) / (b - a)); return t * t * (3 - 2 * t)
def lerp(a, b, t): return a + (b - a) * t
def V(*a): return np.array(a, float)
def hsh(x, y): s = np.sin(x * 127.1 + y * 311.7) * 43758.5453; return s - np.floor(s)
def vn(x, y):
    xi, yi = np.floor(x), np.floor(y); xf, yf = x - xi, y - yi; u, v = xf*xf*(3-2*xf), yf*yf*(3-2*yf)
    return (hsh(xi,yi)*(1-u)+hsh(xi+1,yi)*u)*(1-v)+(hsh(xi,yi+1)*(1-u)+hsh(xi+1,yi+1)*u)*v
def fbm(x, y, o=4):
    s = 0; a = .5
    for _ in range(o): s = s + a*vn(x, y); x = x*2.03+3.1; y = y*2.03+1.7; a *= .5
    return s
# ---------- sahne ----------
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; C = sc.collection
sc.render.engine = 'CYCLES'; cy = sc.cycles; cy.device = 'CPU'; cy.samples = SAMP; cy.use_denoising = True
cy.max_bounces = 5; cy.diffuse_bounces = 2; cy.glossy_bounces = 2; cy.transmission_bounces = 3; cy.transparent_max_bounces = 6
cy.use_adaptive_sampling = True; cy.adaptive_threshold = .05; cy.sample_clamp_indirect = 4
sc.render.use_persistent_data = True
sc.render.resolution_x = RW; sc.render.resolution_y = RW * 16 // 9; sc.render.fps = FPS
sc.render.image_settings.file_format = 'PNG'
sc.view_settings.view_transform = os.environ.get('GOR', 'Khronos PBR Neutral')
sc.view_settings.exposure = float(os.environ.get('POZ', '0.0'))
# ---------- malzeme ----------
class M:
    def __init__(s, name):
        s.m = bpy.data.materials.new(name); s.m.use_nodes = True; s.nt = s.m.node_tree; s.nt.nodes.clear()
        s.out = s.n('ShaderNodeOutputMaterial'); s.b = s.n('ShaderNodeBsdfPrincipled'); s.l(s.b.outputs[0], s.out.inputs[0])
    def n(s, t, **k):
        x = s.nt.nodes.new(t)
        for a, v in k.items():
            if a.startswith('i_'): x.inputs[a[2:].replace('_', ' ')].default_value = v
            else: setattr(x, a, v)
        return x
    def l(s, a, b): s.nt.links.new(a, b)
    def set(s, **k):
        for a, v in k.items(): s.b.inputs[a.replace('_', ' ')].default_value = v
    def ramp(s, f, *st):
        r = s.n('ShaderNodeValToRGB'); e = r.color_ramp.elements
        while len(e) < len(st): e.new(.5)
        for x, (p, c) in zip(e, st): x.position = p; x.color = (*c, 1)
        s.l(f, r.inputs[0]); return r.outputs[0]
    def noise(s, sc_, det=5, co=None):
        x = s.n('ShaderNodeTexNoise'); x.inputs['Scale'].default_value = sc_; x.inputs['Detail'].default_value = det
        if co is None: co = s.n('ShaderNodeNewGeometry').outputs['Position']
        s.l(co, x.inputs['Vector']); return x.outputs[0]
    def attr(s, nm): return s.n('ShaderNodeAttribute', attribute_name=nm).outputs['Fac']
    def math(s, op, a, b):
        x = s.n('ShaderNodeMath', operation=op)
        for i, q in enumerate((a, b)):
            if isinstance(q, (int, float)): x.inputs[i].default_value = q
            else: s.l(q, x.inputs[i])
        return x.outputs[0]
    def mix(s, f, a, b, mode='MIX'):
        x = s.n('ShaderNodeMix', data_type='RGBA', blend_type=mode)
        for i, q in ((0, f), (6, a), (7, b)):
            if isinstance(q, (int, float)): x.inputs[i].default_value = q
            elif isinstance(q, tuple): x.inputs[i].default_value = (*q, 1)
            else: s.l(q, x.inputs[i])
        return x.outputs[2]
    def bump(s, h, st=.4, d=.02):
        x = s.n('ShaderNodeBump'); x.inputs['Strength'].default_value = st; x.inputs['Distance'].default_value = d
        s.l(h, x.inputs['Height']); s.l(x.outputs[0], s.b.inputs['Normal'])
    def col(s, c): s.l(c, s.b.inputs['Base Color'])
    def translucent(s, c, f):
        t = s.n('ShaderNodeBsdfTranslucent'); s.l(c, t.inputs[0]); x = s.n('ShaderNodeMixShader'); x.inputs[0].default_value = f
        s.l(s.b.outputs[0], x.inputs[1]); s.l(t.outputs[0], x.inputs[2]); s.l(x.outputs[0], s.out.inputs[0])
def m_soil():
    m = M('toprak'); g = m.n('ShaderNodeNewGeometry').outputs['Position']; s = m.n('ShaderNodeSeparateXYZ'); m.l(g, s.inputs[0])
    n1 = m.noise(1.6, 6, g); n2 = m.noise(14, 6, g)
    c = m.ramp(n1, (.3, (.085, .036, .016)), (.5, (.15, .066, .028)), (.72, (.24, .115, .05)))
    d = m.ramp(m.math('ADD', m.math('MULTIPLY', s.outputs[2], -.55), m.math('MULTIPLY', n1, .25)), (.05, (1, 1, 1)), (.32, (.72, .66, .62)), (.75, (.95, .72, .5)), (1, (1.1, .8, .5)))
    c = m.mix(1., c, d, 'MULTIPLY'); c = m.mix(.55, c, m.ramp(n2, (.3, (.35, .33, .32)), (.7, (1.25, 1.2, 1.15))), 'MULTIPLY')
    m.col(c); m.set(Roughness=.95); m.bump(m.math('ADD', n2, m.noise(60, 4, g)), .6, .03); return m.m
def m_leaf():
    m = M('yaprak'); r = m.attr('rnd'); vn_ = m.attr('damar')
    c = m.ramp(r, (0, (.035, .13, .012)), (.5, (.06, .21, .02)), (1, (.13, .32, .035)))
    c = m.mix(m.math('MULTIPLY', vn_, .6), c, (.30, .48, .12)); m.col(c); m.set(Roughness=.42); m.b.inputs['Specular IOR Level'].default_value = .45
    m.bump(m.math('SUBTRACT', m.math('MULTIPLY', m.noise(30, 2), .35), vn_), .22, .008); m.translucent(m.mix(.5, c, (.35, .62, .04)), .32); return m.m
def m_stem():
    m = M('sap'); m.col(m.ramp(m.noise(9, 4), (.35, (.10, .22, .04)), (.65, (.24, .30, .08)))); m.set(Roughness=.5); return m.m
def m_peg(dry):
    m = M('ginofor'); g = m.n('ShaderNodeNewGeometry').outputs['Position']; s = m.n('ShaderNodeSeparateXYZ'); m.l(g, s.inputs[0])
    z = m.math('ADD', m.math('MULTIPLY', s.outputs[2], 1.2), .5)
    c = m.ramp(z, (.0, (.78, .66, .42)), (.42, (.74, .58, .36)), (.60, (.42, .16, .20)), (1, (.27, .34, .08)))
    k = m.n('ShaderNodeValue'); k.name = 'kuru'; k.outputs[0].default_value = 0
    c = m.mix(k.outputs[0], c, (.10, .045, .018)); m.col(c); m.set(Roughness=.42, Subsurface_Weight=.12, Subsurface_Scale=.03); m.bump(m.noise(70, 3), .2, .005); return m.m
def m_petal():
    m = M('tac'); r = m.attr('rnd'); d = m.attr('damar'); k = m.n('ShaderNodeValue'); k.name = 'sol'; k.outputs[0].default_value = 0
    c = m.ramp(r, (0, (.95, .22, .0)), (.35, (1., .52, .0)), (1, (1., .70, .02))); c = m.mix(d, c, (.75, .10, .0)); c = m.mix(k.outputs[0], c, (.30, .13, .03))
    m.col(c); m.set(Roughness=.5); m.translucent(c, .4); return m.m
def m_shell():
    m = M('kabuk'); g = m.n('ShaderNodeTexCoord').outputs['Object']; a = m.attr('damar'); k = m.n('ShaderNodeValue'); k.name = 'olgun'; k.outputs[0].default_value = 1
    c = m.ramp(a, (0, (.26, .135, .05)), (.45, (.50, .30, .125)), (1, (.72, .50, .25))); c = m.mix(.35, c, m.ramp(m.noise(22, 5, g), (.35, (.4, .32, .25)), (.65, (1.1, 1.05, 1))), 'MULTIPLY')
    c = m.mix(k.outputs[0], (.86, .78, .58), c); m.col(c); m.set(Roughness=.75); m.bump(m.noise(90, 3, g), .3, .006); return m.m
def basit(nm, c, r=.6, sss=0, em=0, nz=None):
    m = M(nm); m.set(Base_Color=(*c, 1), Roughness=r)
    if nz: m.col(m.ramp(m.noise(nz, 5, m.n('ShaderNodeTexCoord').outputs['Object']), (.3, tuple(x*.6 for x in c)), (.7, tuple(min(1, x*1.25) for x in c))))
    if sss: m.set(Subsurface_Weight=sss, Subsurface_Scale=.02)
    if em: m.b.inputs['Emission Color'].default_value = (*c, 1); m.set(Emission_Strength=em)
    return m.m
def m_seed():
    m = M('tane'); g = m.n('ShaderNodeTexCoord').outputs['Object']; mp = m.n('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (4, 30, 30); m.l(g, mp.inputs[0])
    m.col(m.ramp(m.noise(1.6, 5, mp.outputs[0]), (.3, (.30, .07, .035)), (.7, (.62, .22, .12)))); m.set(Roughness=.38, Subsurface_Weight=.1, Subsurface_Scale=.02); return m.m
MS, ML, MT, MP, MPD, MF, MK = m_soil(), m_leaf(), m_stem(), m_peg(0), m_peg(1), m_petal(), m_shell()
MIC = basit('ic', (.88, .76, .55), .6, .1); MSEED = m_seed(); MTAS = basit('tas', (.30, .25, .20), .8, nz=6); MKOK = basit('kok', (.55, .38, .20), .7, nz=9)
MNOD = basit('nodul', (.80, .52, .42), .6, .2); MCA = basit('ca', (.0, .42, .95), .3, em=1.6); MAGAC = basit('agac', (.38, .20, .08), .55, nz=5); MDEMIR = basit('demir', (.32, .33, .35), .35); MDEMIR.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value = .85
# ---------- ağ yardımcıları ----------
def mesh(nm, v, f, mat, at=None, coll=C, smooth=True):
    me = bpy.data.meshes.new(nm); v = np.asarray(v, float); f = np.asarray(f, int)
    me.vertices.add(len(v)); me.vertices.foreach_set('co', v.ravel()); k = f.shape[1]
    me.loops.add(f.size); me.loops.foreach_set('vertex_index', f.ravel()); me.polygons.add(len(f)); me.polygons.foreach_set('loop_start', np.arange(len(f)) * k)
    me.update(calc_edges=True); me.polygons.foreach_set('use_smooth', np.full(len(f), smooth))
    for a, x in (at or {}).items(): q = me.attributes.new(a, 'FLOAT', 'POINT'); q.data.foreach_set('value', np.asarray(x, float))
    me.materials.append(mat); me.validate(); o = bpy.data.objects.new(nm, me); (coll or C).objects.link(o); return o
def setv(o, v): o.data.vertices.foreach_set('co', np.asarray(v, float).ravel()); o.data.update()
def grid_f(a, b, wrap=False):
    f = []
    for i in range(a - 1):
        for j in range(b if wrap else b - 1): f.append((i*b+j, i*b+(j+1) % b, (i+1)*b+(j+1) % b, (i+1)*b+j))
    return np.array(f)
def frames(P):
    T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None] + 1e-9; U = np.cross(T, V(0.13, 1, .07)); U /= np.linalg.norm(U, axis=1)[:, None] + 1e-9; return T, U, np.cross(T, U)
def tube(P, r, k=8):
    P = np.asarray(P, float); T, U, W = frames(P); r = np.broadcast_to(r, len(P)); a = np.linspace(0, 2*np.pi, k, endpoint=False)
    v = P[:, None] + r[:, None, None] * (np.cos(a)[None, :, None] * U[:, None] + np.sin(a)[None, :, None] * W[:, None]); return v.reshape(-1, 3), grid_f(len(P), k, True)
def bez(p, n=30):
    p = [np.array(q, float) for q in p]; t = np.linspace(0, 1, n)[:, None]
    while len(p) > 1: p = [a*(1-t)+b*t for a, b in zip(p[:-1], p[1:])]
    return p[0]
class Bag:
    def __init__(s): s.v = []; s.f = []; s.a = {}; s.n = 0
    def add(s, v, f, **a):
        s.v.append(v); s.f.append(np.asarray(f) + s.n); s.n += len(v)
        for k, x in a.items(): s.a.setdefault(k, []).append(np.broadcast_to(x, len(v)))
    def make(s, nm, mat, coll=None): return mesh(nm, np.vstack(s.v), np.vstack(s.f), mat, {k: np.concatenate(x) for k, x in s.a.items()}, coll)
# ---------- bitki ----------
LF = grid_f(9, 7)
def leaflet(L, W, fold=.35, droop=.25):
    u = np.linspace(0, 1, 9)[:, None]; w = np.linspace(-1, 1, 7)[None, :]; pr = W * np.sin(np.pi * np.clip(u, .0, 1) ** .78) ** .62
    x = u * L * np.ones_like(w); y = w * pr; z = np.abs(w) * pr * fold - droop * L * u ** 2 + .02 * L * np.sin(u * 16) * np.abs(w)
    d = np.exp(-(w / .13) ** 2) * np.ones_like(u) + .35 * (np.abs(np.sin((u * 7 - np.abs(w) * 1.6) * np.pi)) < .22)
    return np.stack([x, y, z], -1).reshape(-1, 3), np.clip(d, 0, 1).ravel()
def basis(d, up=V(0, 0, 1)):
    d = d / np.linalg.norm(d); s = np.cross(up, d); s /= np.linalg.norm(s) + 1e-9; return np.stack([d, s, np.cross(d, s)], 1)
def plant(seed, scale=1., branches=17, hero=False, coll=None, avoid=None):
    r = np.random.default_rng(seed); L = Bag(); S = Bag(); ph = []
    def leafat(p, d, k):
        pet = p + d * .30 * k; Pp = bez([p, p + d*.16*k + V(0, 0, .06*k), pet], 6); v, f = tube(Pp, .012*k, 5); S.add(v, f)
        rr = r.uniform(); 
        for (s, off) in ((1, 0), (-1, 0), (1, 1), (-1, 1)):
            B = basis(d); q = pet - d*.085*k*(1-off); ang = s * (1.0 if off == 0 else .42); dl = B @ V(math.cos(ang), math.sin(ang), r.uniform(-.1, .25))
            v, dm = leaflet(.36*k*r.uniform(.9, 1.1), .125*k, .35, r.uniform(.05, .4)); v = v @ basis(dl, B[:, 2]).T + q
            if avoid is not None and avoid(v): continue
            L.add(v, LF, damar=dm, rnd=cl(rr*.75 + r.uniform(0, .25)), faz=rr*6.28 + off)
    for i in range(branches):
        a = i * 2.39996 + r.uniform(-.2, .2); e = r.uniform(.35, 1.); reach = (2.1 * e) * scale; h = lerp(2.9, 1.1, e**1.5) * scale * r.uniform(.85, 1.1)
        dr = V(math.cos(a), math.sin(a), 0); P = bez([V(0, 0, -.04), dr*reach*.45 + V(0, 0, h*.35), dr*reach*.8 + V(0, 0, h*.8), dr*reach + V(0, 0, h)], 26)
        if avoid is not None and avoid(P[8:]): continue
        v, f = tube(P, np.linspace(.042, .018, 26)*scale, 7); S.add(v, f); T = np.gradient(P, axis=0)
        for j, q in enumerate(np.linspace(.30, 1, 8)):
            k = int(q*25); t = T[k]/np.linalg.norm(T[k]); s = np.cross(t, V(0, 0, 1)); s /= np.linalg.norm(s)+1e-9
            d = t*.45 + s*(1 if j % 2 else -1)*.8 + V(0, 0, .45) + r.normal(0, .15, 3); leafat(P[k], d/np.linalg.norm(d), scale*lerp(1.12, .8, q))
    return L.make('yaprak', ML, coll), S.make('sap', MT, coll)
ND = V(1.05, -.16, .62)           # ana çiçeğin boğumu
BASE = V(-.35, .42, 0)
def avoid(v):
    w = np.atleast_2d(v) + BASE                  # kahraman çiçeğin ve ginoforun önünü açık tut
    return bool(np.any((w[:, 0] > .55) & (w[:, 0] < 1.75) & (w[:, 1] < .12) & (w[:, 2] < 1.12)))
leafO, stemO = plant(3, 1., 19, avoid=avoid); leafO.location = stemO.location = BASE
# ana dal (çiçekli)
HB = bez([BASE + V(0, -.1, -.03), V(.25, .05, .35), V(.75, -.12, .55), ND], 26); HB2 = bez([ND, ND + V(.35, -.04, .10), V(1.95, .1, 1.0), V(2.3, .15, 1.5)], 22)
b = Bag(); b.add(*tube(np.vstack([HB, HB2[1:]]), np.linspace(.042, .02, 47), 9)); b.make('anadal', MT)
hl = Bag(); hs = Bag(); rr = np.random.default_rng(5)
for q, d in ((9, V(.5, .3, .8)), (14, V(.6, -.55, .7)), (19, V(.8, .3, .8)), (21, V(.7, -.4, .6)), (5, V(.2, .5, .9))):
    d = d/np.linalg.norm(d); p = HB2[q]; pet = p + d*.30; hs.add(*tube(bez([p, p+d*.16+V(0, 0, .05), pet], 6), .012, 5))
    for s, off in ((1, 0), (-1, 0), (1, 1), (-1, 1)):
        B_ = basis(d); ang = s*(1. if off == 0 else .42); v, dm = leaflet(.36, .125, .35, .2); hl.add(v @ basis(B_ @ V(math.cos(ang), math.sin(ang), .1), B_[:, 2]).T + pet - d*.085*(1-off), LF, damar=dm, rnd=rr.uniform(.4, 1), faz=q*1.)
heroL = hl.make('anayaprak', ML); hs.make('anasap', MT)
# arka tarla: kopya bitkiler
pc = []
for k in range(3):
    c = bpy.data.collections.new(f'bitki{k}'); plant(20+k, .95, 13, coll=c); pc.append(c)
def inst(c, loc, rz, s):
    e = bpy.data.objects.new('kopya', None); e.instance_type = 'COLLECTION'; e.instance_collection = c; e.location = loc; e.rotation_euler = (0, 0, rz); e.scale = (s,)*3; C.objects.link(e)
def top(x, y):                    # toprak üstü yüksekliği (sıralar y boyunca, karık)
    ridge = -.16 * (1 - np.cos((np.asarray(x) - BASE[0]) / 4.6 * 2*np.pi)) * np.clip(np.asarray(y)/2.5, 0, 1)
    return ridge + (fbm(np.asarray(x)*1.4+5, np.asarray(y)*1.4+9) - .47)*.10 + (fbm(np.asarray(x)*7, np.asarray(y)*7, 3)-.44)*.05
for i in range(-9, 10):
    for j in range(1, 17):
        if i == 0 and j < 1: continue
        x = BASE[0] + i*4.6 + R.uniform(-.2, .2); y = .9 + j*2.6 + R.uniform(-.3, .3); inst(pc[R.integers(3)], (x, y, float(top(x, y))), R.uniform(0, 6.28), R.uniform(.85, 1.12))
    if i: inst(pc[i % 3], (BASE[0]+i*4.6, .9, 0), i*1.3, 1.)
# ---------- toprak ----------
nx, nz = 700, 260; xs = np.linspace(-8, 8, nx); zz = np.linspace(0, 1, nz)**1.4
X, Z = np.meshgrid(xs, zz); T0 = top(xs, np.zeros(nx)); zc = T0[None, :] - Z*5.
yy = -(fbm(X*2.2+3, zc*2.2+8)-.47)*.10 - (fbm(X*11, zc*11, 3)-.44)*.05 + .06*np.exp(-Z*90)
mesh('kesit', np.stack([X, yy, zc], -1).reshape(-1, 3), grid_f(nz, nx)[:, ::-1], MS)
ys = np.concatenate([np.linspace(0, 3, 170), 3 + np.linspace(0, 1, 110)[1:]**2.2*75]); xs2 = np.sort(np.concatenate([np.linspace(-4, 4, 420), np.linspace(-70, -4.05, 120), np.linspace(4.05, 70, 120)]))
X, Y = np.meshgrid(xs2, ys); mesh('ust', np.stack([X, Y+(.06-(fbm(X*2.2+3, top(X, 0*X)*2.2+8)-.47)*.10)*(Y == 0), top(X, Y)], -1).reshape(-1, 3), grid_f(len(ys), len(xs2)), MS)
def rock(nm, seed, mat, amp=.35, sub=3):
    import bmesh
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1); 
    for v in bm.verts:
        c = v.co; v.co = c * (1 + amp*(float(fbm(np.array(c.x*1.5+seed), np.array(c.y*1.5+c.z*2.1)))*2-1))
    me = bpy.data.meshes.new(nm); bm.to_mesh(me); bm.free(); me.materials.append(mat); me.polygons.foreach_set('use_smooth', [True]*len(me.polygons)); return me
CLOD = [rock(f'kesek{i}', i*3.7, MS) for i in range(5)]; TAS = [rock(f'tas{i}', i*5.1, MTAS, .25) for i in range(3)]
def put(me, loc, s, rot=None):
    o = bpy.data.objects.new('p', me); o.location = loc; o.scale = s if hasattr(s, '__len__') else (s,)*3; o.rotation_euler = rot if rot is not None else R.uniform(0, 6.28, 3); C.objects.link(o); return o
for i in range(1500):
    x = R.normal(.6, 1.9); y = R.uniform(.0, 1)**1.6*4; s = .012 + .045*R.uniform()**4; put(CLOD[i % 5], (x, y, float(top(x, y))+s*.3), (s, s, s*.8))
def clear(x, z): return -1.1 < z < .1 and (1.05 < x < 2.0 or 2.3 < x < 3.3)
for i in range(900):
    x = R.uniform(-3.5, 4.5); z = -R.uniform()**1.2*3.6-.03; s = .010+.05*R.uniform()**5
    if clear(x, z) and s > .02: continue
    me = TAS[i % 3] if R.uniform() < .3 else CLOD[i % 5]; put(me, (x, -.015, z), (s, s*.7, s))
# ---------- kökler ----------
rb = Bag(); nb = Bag(); rk = np.random.default_rng(12); SP = np.array([v.co[:] for v in rock('x', 1, MNOD, .1, 2).vertices]); SPF = np.array([p.vertices[:] for p in bpy.data.meshes['x'].polygons])
def root(p, d, L, r, lv):
    n = 22; P = [np.array(p, float)]; d = np.array(d, float)
    for i in range(n): d = d + rk.normal(0, .16, 3)*V(1, 0, 1) + V(0, 0, -.05); d /= np.linalg.norm(d); q = P[-1] + d*L/n; q[1] = -.035 - .012*(3-lv); P.append(q)
    P = np.array(P); rb.add(*tube(P, np.linspace(r, r*.25, n+1), 7))
    if lv > 0:
        for i in range(3, n, 2 if lv == 2 else 5): root(P[i], V(rk.choice([-1, 1])*rk.uniform(.6, 1), 0, -rk.uniform(.1, .8)), L*rk.uniform(.22, .42), r*.42, lv-1)
    if lv < 2:
        for i in range(2, n, 4):
            if rk.uniform() < .35: s = rk.uniform(.016, .028); nb.add(SP*s + P[i] + V(rk.uniform(-1, 1)*s, -s*.6, 0), SPF)
root(BASE*V(1, 0, 1)+V(0, -.03, .02), V(.02, 0, -1), 2.5, .05, 2); rootO = rb.make('kok', MKOK); nodO = nb.make('nodul', MNOD)
# ---------- ginofor ----------
NP = 90
class Peg:
    def __init__(s, pts, r=.022, mat=MP): s.P = bez(pts, 200); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(s.P, axis=0), axis=1))]; s.d = d/d[-1]; s.L = d[-1]; s.r = r; v, f = s.geo(1); s.o = mesh('peg', v, f, mat); s.g = 1
    def at(s, g): return np.array([np.interp(g, s.d, s.P[:, i]) for i in range(3)])
    def geo(s, g, thin=1):
        q = np.linspace(0, max(g, .004), NP); P = np.stack([np.interp(q, s.d, s.P[:, i]) for i in range(3)], 1); e = (q[-1]-q)*s.L; r = s.r*thin*np.sqrt(np.clip(e/.07, 0, 1))*(1+.45*np.exp(-((e-.07)/.05)**2)); return tube(P, np.maximum(r, 1e-4), 12)
    def set(s, g, show=True, thin=1):
        s.o.hide_render = not show or g <= .003
        if show and (g, thin) != s.g: setv(s.o, s.geo(g, thin)[0]); s.g = (g, thin)
hero = Peg([ND+V(-.05, .015, .0), ND+V(.10, -.07, .03), V(1.33, -.10, .40), V(1.36, -.06, .05), V(1.35, -.05, -.2), V(1.36, -.05, -.50)])
poor = Peg([HB2[15], HB2[15]+V(.28, -.08, .0), V(2.52, -.1, .55), V(2.55, -.06, .1), V(2.55, -.05, -.2), V(2.56, -.05, -.46)])
_kd = bez([BASE+V(0, -.1, 0), V(-.7, -.1, 1.2), V(-1.2, -.6, 1.7), V(-2.3, -.66, 2.7), V(-3.2, -.7, 4.0)], 30); _i = int(np.argmin(np.abs(_kd[:, 0]+1.66))); _k0 = _kd[_i]
dry = Peg([_k0, _k0+V(.12, -.08, .02), V(-1.45, -.74, 1.7), V(-1.46, -.74, 1.4), V(-1.44, -.74, 1.02)], .024, MPD)
b = Bag(); b.add(*tube(bez([BASE+V(0, -.1, 0), V(-.7, -.1, 1.2), V(-1.2, -.6, 1.7), V(-2.3, -.66, 2.7), V(-3.2, -.7, 4.0)], 30), np.linspace(.042, .022, 30), 9)); b.make('kurudal', MT)
LB = bez([BASE+V(0, -.12, -.02), V(-.95, .0, .42), V(-1.7, -.02, .62), V(-3.0, .05, 1.5)], 60); b = Bag(); b.add(*tube(LB, np.linspace(.042, .02, 60), 9)); b.make('soldal', MT)
extra = []   # diğer ginofor + kapsüller
for x0, z0, x1, z1 in ((-.9, .55, -1.05, -.42), (-1.4, .75, -1.75, -.55), (.25, .4, .42, -.62), (-.75, .3, -.62, -.95), (.7, .62, .78, -.35), (-1.9, .8, -2.35, -.36)):
    _b = LB if x0 < 0 else HB; _s = _b[int(np.argmin(np.abs(_b[:, 0]-x0)))]
    extra.append((Peg([_s, _s+V((x1-x0)*.5+(.05 if x1 > x0 else -.05), -.05, .03), V(x1, -.1, _s[2]*.4), V(x1, -.05, 0), V(x1, -.05, z1)], .019), x1, z1))
# ---------- kapsül (kabuk) ----------
PL, NU, NT = .52, 120, 56
def prof(u): return .112*np.clip(np.sin(np.pi*np.clip(u, 0, 1)), 0, 1)**.42*(1-.26*np.exp(-((u-.52)/.10)**2))*(1+.06*np.cos((u-.25)*2*np.pi))
def shell(front, thick=.013):
    u = (1-np.cos(np.linspace(0, np.pi, NU)))/2; a = np.linspace(0, np.pi, NT) + (np.pi if front else 0)
    U, TH = np.meshgrid(u, a, indexing='ij'); rr_ = prof(U); lon = np.abs(np.cos(TH*5.+.25*np.sin(U*14)))**7; lat = np.abs(np.sin(U*np.pi*8.5+.8*np.sin(TH*5)))**9*.8; net = np.clip(np.maximum(lon, lat), 0, 1)
    r = rr_ + (.0075*net - .002)*np.clip(rr_/.06, 0, 1); x = U*PL; bend = -.03*np.sin(np.pi*U)
    o = np.stack([x, r*np.sin(TH), r*np.cos(TH)+bend], -1); ri = np.maximum(rr_-thick, .0005); i = np.stack([x*.97+.008, ri*np.sin(TH), ri*np.cos(TH)+bend], -1)
    n = NU*NT; fo = grid_f(NU, NT); rim = [];
    for k in range(NU-1):
        for j in (0, NT-1): rim.append((k*NT+j, (k+1)*NT+j, n+(k+1)*NT+j, n+k*NT+j))
    v = np.vstack([o.reshape(-1, 3), i.reshape(-1, 3)]); f = np.vstack([fo, fo+n, rim]); ob = mesh('kabuk', v, f, MK, {'damar': np.r_[net.ravel(), np.zeros(n)]})
    ob.data.materials.append(MIC); mi = np.r_[np.zeros(len(fo)), np.ones(len(fo)+len(rim))].astype(int); ob.data.polygons.foreach_set('material_index', mi); return ob
class Pod:
    def __init__(s, seeds=True):
        s.e = bpy.data.objects.new('kaps', None); C.objects.link(s.e); s.b = shell(False); s.f = shell(True); s.t = []
        s.h = bpy.data.objects.new('mentese', None); C.objects.link(s.h); s.h.parent = s.e; s.h.location = (0, 0, -.115); s.b.parent = s.e; s.f.parent = s.h; s.f.location = (0, 0, .115)
        if seeds:
            for u in (.27, .76):
                me = rock('tane', u*9, MSEED, .05, 4); o = bpy.data.objects.new('tane', me); C.objects.link(o); o.parent = s.e; o.location = (u*PL, -.005, -.022); s.t.append(o)
        s.all = [s.b, s.f] + s.t
    def set(s, loc, sc_=1, rot=0, open_=0, seed=1, show=True, lid=True):
        for o in s.all: o.hide_render = not show
        if not show: return
        if not lid: s.f.hide_render = True
        s.e.location = loc; s.e.scale = (max(sc_, .001),)*3; s.e.rotation_euler = (0, rot, 0); s.h.rotation_euler = (open_*2.0, 0, 0)
        for o in s.t: o.hide_render = open_ < .01 and True or seed < .02; o.scale = (.105*seed, .077*seed, .077*seed)
podH = Pod(); podP = Pod(); podsX = []
podP.t[0].data.materials[0] = podP.t[1].data.materials[0] = basit('burusuk', (.16, .07, .03), .8, nz=9)
for p, x, z in extra:
    q = Pod(False); fl = R.uniform() < .5; q.set((x, -.055, z), R.uniform(.72, .95), R.uniform(-.1, .45)); podsX.append(q)
    if fl: q.e.rotation_euler = (0, math.pi - R.uniform(-.1, .4), 0)
def show_extra(s):
    for p, _, _ in extra: p.o.hide_render = not s
    for q in podsX: q.b.hide_render = q.f.hide_render = not s
# ---------- çiçek ----------
PN = 13
def petal(W, H, cup, curl, notch=0):
    u = np.linspace(0, 1, PN)[:, None]; w = np.linspace(-1, 1, PN)[None, :]; pr = W*np.sqrt(np.clip(1-(1-np.clip(u, 0, 1)*1.0-.0)**2.2, 0, 1))*np.sqrt(np.clip(1-np.clip((u-.55)/.47, 0, 1)**2.6, 0, 1))
    x = w*pr; z = u*H - notch*H*np.exp(-(w/.25)**2)*u**6; y = -cup*np.abs(w)**2*pr + curl*H*u**2 + .012*np.sin(w*9)*u
    st = (np.abs(np.cos(w*9+0*u))**10)*np.clip(1.15-u*1.7, 0, 1)*.8; return np.stack([x*np.ones_like(u), y*np.ones_like(x), z*np.ones_like(x)], -1).reshape(-1, 3), (u*np.ones_like(w)).ravel(), st.ravel()
def rx(a): c, s = math.cos(a), math.sin(a); return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
def rz(a): c, s = math.cos(a), math.sin(a); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
def ry(a): c, s = math.cos(a), math.sin(a); return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
def flower_geo(op, wl):
    B_ = Bag(); k = 1-.45*wl
    v, r, d = petal(.185*k*lerp(.30, 1, op), .235*k, lerp(2.2, .12, op)+wl*1.5, lerp(-.25, .22, op)-wl*.7, .05); v = v @ rx(lerp(.75, -.10, op)+wl*.9).T; B_.add(v, grid_f(PN, PN), rnd=r, damar=d)
    for s in (-1, 1):
        v, r, d = petal(.062*k, .165*k, 1.2, -.15); v = v @ rx(lerp(.8, 1.05, op)+wl*.5).T @ rz(s*.42*op).T + V(s*.018, -.012, .012); B_.add(v, grid_f(PN, PN), rnd=.55+.45*r, damar=0*d)
    v, r, d = petal(.03*k, .10*k, 3., -.3); v = v @ rx(1.0+wl*.4).T + V(0, -.02, .008); B_.add(v, grid_f(PN, PN), rnd=.9+0*r, damar=0*d); return B_
class Flower:
    def __init__(s, p, sc_=1, rot=0, mat=MF): s.o = flower_geo(1, 0).make('cicek', mat); s.o.location = p; s.o.scale = (sc_,)*3; s.o.rotation_euler = (0, 0, rot); s.k = None
    def set(s, op, wl, show=True):
        s.o.hide_render = not show
        if (op, wl) != s.k: setv(s.o, np.vstack(flower_geo(op, wl).v)); s.k = (op, wl)
FB = ND + V(-.02, -.13, .24)      # çiçek yüzü
b = Bag(); b.add(*tube(bez([ND, ND+V(-.02, -.06, .1), FB], 10), np.linspace(.016, .013, 10), 8)); fstem = b.make('ciceksap', MT); 
b = Bag(); b.add(SP*V(.03, .03, .045)+FB+V(0, .012, -.012), SPF); b.make('canak', MT)
fl = Flower(FB, 1.12, .12); MF2 = MF.copy(); others = []
for x, y, z, r_ in ((-.75, -.55, 1.0, -.3), (.1, -.75, .85, .2), (2.05, -.12, 1.32, .4), (-1.55, -.75, 1.25, -.5), (.35, -.7, 1.55, .1)): others.append(Flower((x, y, z), .8, r_, MF2))
def subd(o, n):
    q = o.modifiers.new('s', 'SUBSURF'); q.levels = q.render_levels = n
for o in [heroL]+[k.o for k in [fl]+others]: subd(o, 2)
subd(leafO, 1)
# ---------- kalsiyum ----------
CAR = np.random.default_rng(4); ca = []; me = bpy.data.meshes.new_from_object(put(rock('cak', 1, MCA, 0, 2), (0, 0, -50), 1))
for i in range(46):
    a = CAR.uniform(0, 6.28); o = put(me, (0, 0, -50), .013); ca.append((o, a, CAR.uniform(.30, .60), CAR.uniform(0, 1), CAR.uniform(.7, 1.3)))
# ---------- çapa ----------
hz = bpy.data.objects.new('capa', None); C.objects.link(hz); b = Bag(); b.add(*tube(np.array([[0, 0, 0], [0, 0, 1], [0, 0, 5.5], [0, 0, 9]]), .085, 14)); q = b.make('sap', MAGAC); q.parent = hz
bv = []; bw = 13; bh = 9
for i in range(bh):
    for j in range(bw): u = i/(bh-1); w = (j/(bw-1)*2-1); bv.append((-.12-u*1.05, w*(.30+.16*u), .10-.42*u**2-.05*w*w))
bl = mesh('agiz', bv, grid_f(bh, bw), MDEMIR); bl.parent = hz; mo = bl.modifiers.new('k', 'SOLIDIFY'); mo.thickness = .035; b = Bag(); b.add(*tube(np.array([[0, 0, -.12], [0, 0, .3]]), .13, 16)); q = b.make('hal', MDEMIR); q.parent = hz
hoe_all = [o for o in bpy.data.objects if o.parent == hz]
HIT = V(2.45, .5, 0.); clods = []; cr = np.random.default_rng(8)
for i in range(150):
    s = .022+.075*cr.uniform()**2; o = put(CLOD[i % 5], (0, 0, -50), s); clods.append((o, cr.uniform(0, 6.28), cr.uniform(.2, 1.3), cr.uniform(2.2, 4.6), s, i % 2, cr.uniform(-6, 6, 3)))
# ---------- ışık, gök, tepeler ----------
su = bpy.data.lights.new('gunes', 'SUN'); su.energy = 4.6; su.angle = .02; su.color = (1, .93, .82); so = bpy.data.objects.new('gunes', su); so.rotation_euler = (math.radians(47), 0, math.radians(-36)); C.objects.link(so)
w = bpy.data.worlds.new('d'); sc.world = w; w.use_nodes = True; nt = w.node_tree; nt.nodes.clear(); wo = nt.nodes.new('ShaderNodeOutputWorld'); bg = nt.nodes.new('ShaderNodeBackground'); tc = nt.nodes.new('ShaderNodeTexCoord'); sx = nt.nodes.new('ShaderNodeSeparateXYZ'); cr_ = nt.nodes.new('ShaderNodeValToRGB')
nt.links.new(tc.outputs['Generated'], sx.inputs[0]); nt.links.new(sx.outputs[2], cr_.inputs[0]); e = cr_.color_ramp.elements; e.new(.5)
for x, (p, c) in zip(e, ((0., (.80, .86, .88)), (.16, (.42, .65, .90)), (.6, (.10, .30, .72)))): x.position = p; x.color = (*c, 1)
nz_ = nt.nodes.new('ShaderNodeTexNoise'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1.6, 1.6, 6); nt.links.new(tc.outputs['Generated'], mp.inputs[0]); nt.links.new(mp.outputs[0], nz_.inputs['Vector']); nz_.inputs['Detail'].default_value = 7
r2 = nt.nodes.new('ShaderNodeValToRGB'); r2.color_ramp.elements[0].position = .52; r2.color_ramp.elements[1].position = .70; nt.links.new(nz_.outputs[0], r2.inputs[0]); mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; nt.links.new(r2.outputs[0], mx.inputs[0]); nt.links.new(cr_.outputs[0], mx.inputs[6]); mx.inputs[7].default_value = (1, 1, 1, 1); nt.links.new(mx.outputs[2], bg.inputs[0]); bg.inputs[1].default_value = .95; nt.links.new(bg.outputs[0], wo.inputs[0])
for k, (dy, h, c) in enumerate(((95, 13, (.16, .27, .20)), (150, 26, (.24, .36, .42)))):
    X, Y = np.meshgrid(np.linspace(-170, 170, 220), np.linspace(0, 50, 30)); hh = h*np.sin(np.pi*Y/50)*(.35+fbm(X*.03+k*9, Y*.03+4)); mesh('tepe', np.stack([X, Y+dy, hh-2], -1).reshape(-1, 3), grid_f(30, 220), basit('tepe', c, 1, nz=.02))
# dolgu ışığı: kesit yüzeyi karanlık kalmasın
al = bpy.data.lights.new('dolgu', 'AREA'); al.energy = 120; al.size = 5; al.color = (1, .95, .88); ao = bpy.data.objects.new('dolgu', al); ao.location = (1, -8, 1.5); ao.rotation_euler = (math.radians(86), 0, 0); C.objects.link(ao)
# ---------- kamera ----------
cd = bpy.data.cameras.new('k'); cam = bpy.data.objects.new('k', cd); C.objects.link(cam); sc.camera = cam; cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 24; cd.lens = 40; cd.clip_end = 500; cd.dof.use_dof = True
# (hedef x,z · görüş yüksekliği · yatay açı° · yükseklik açısı°)
def K(x, z, h, az=0, el=6, y=-.05): return np.array([x, y, z, h, az, el], float)
FY = -.24
CAM = [
 [(0, K(1.10, .92, 1.5, -16, 6, FY)), (.20, K(1.10, .88, 1.55, -10, 6, FY)), (.78, K(1.45, -.48, 2.15, 7, 9)), (1, K(1.50, -.58, 2.0, 9, 9))],
 [(0, K(1.50, -.58, 2.0, 9, 9)), (.38, K(-.25, .35, 5.2, 0, 5)), (1, K(-.30, .25, 4.7, -7, 5))],
 [(0, K(-.30, .25, 4.7, -7, 5)), (.20, K(1.08, .88, 1.55, 12, 8, FY)), (1, K(1.08, .86, 1.25, -8, 6, FY))],
 [(0, K(1.08, .86, 1.25, -8, 6, FY)), (.25, K(1.14, .70, 1.35, -10, 6, -.2)), (.7, K(1.26, .42, 1.55, 4, 7)), (1, K(1.32, .28, 1.5, 10, 9))],
 [(0, K(1.32, .28, 1.5, 10, 9)), (.45, K(1.36, .0, 1.55, 0, 9)), (1, K(1.44, -.42, 1.7, -8, 7))],
 [(0, K(1.44, -.42, 1.7, -8, 7)), (.4, K(1.58, -.55, 1.55, 0, 6)), (1, K(1.61, -.72, 1.45, 8, 4))],
 [(0, K(1.61, -.72, 1.45, 8, 4)), (.20, K(-1.45, 1.42, 2.3, -9, 4, -.7)), (1, K(-1.44, 1.35, 1.9, 5, 2, -.7))],
 [(0, K(-1.44, 1.35, 1.9, 5, 2, -.7)), (.12, K(1.61, -.70, 1.8, -9, 5)), (.55, K(1.61, -.72, 1.6, 3, 5)), (.68, K(2.81, -.68, 1.65, -4, 5)), (1, K(2.81, -.70, 1.45, 5, 5))],
 [(0, K(2.45, .70, 3.9, -12, 19)), (.55, K(2.45, .50, 3.3, -7, 17)), (1, K(2.5, .0, 2.6, 0, 10))],
 [(0, K(1.61, -.68, 1.45, 6, 5)), (.24, K(1.55, -.56, 1.6, 0, 6)), (.85, K(1.10, .92, 1.53, -15, 6, FY)), (1, K(1.10, .92, 1.5, -16, 6, FY))]]
def camera(i, u, t):
    k = CAM[i]; j = next((j for j in range(len(k)-1) if u <= k[j+1][0]), len(k)-2); a, b_ = k[j], k[j+1]; q = sm(a[0], b_[0], u); s = a[1]*(1-q)+b_[1]*q
    x, y, z, h, az, el = s; dist = h/2/math.tan(math.atan(12/cd.lens)); az, el = math.radians(az), math.radians(el); tgt = Vector((x, y, z)); p = tgt + Vector((math.sin(az)*math.cos(el), -math.cos(az)*math.cos(el), math.sin(el)))*dist
    p += Vector((math.sin(t*.9), 0, math.sin(t*1.3+1)))*.004*h
    cam.location = p; cam.rotation_euler = (tgt-p).to_track_quat('-Z', 'Y').to_euler(); cd.dof.focus_distance = dist; cd.dof.aperture_fstop = 1.5/max(1, h/1.6)
# ---------- kare durumu ----------
L0 = np.empty(len(leafO.data.vertices)*3); leafO.data.vertices.foreach_get('co', L0); L0 = L0.reshape(-1, 3).copy(); fz = np.empty(len(L0)); leafO.data.attributes['faz'].data.foreach_get('value', fz)
H0 = np.empty(len(heroL.data.vertices)*3); heroL.data.vertices.foreach_get('co', H0); H0 = H0.reshape(-1, 3).copy()
def val(m, n, v): m.node_tree.nodes[n].outputs[0].default_value = v
PODR = .16
def state(f):
    t = (f-1)/FPS; i = next((k for k, (a, b_) in enumerate(SEG) if t < b_), len(SEG)-1); a, b_ = SEG[i]; u = cl((t-a)/(b_-a)); return t, i, u
def apply(f):
    t, i, u = state(f); camera(i, u, t)
    am = np.clip(L0[:, 2]-.5, 0, 3)**1.2*.016; o = L0.copy(); o[:, 0] += am*(np.sin(t*1.6+L0[:, 0]*.6)+.5*np.sin(t*3.1+fz)); o[:, 2] += .010*np.sin(t*2.7+fz*2)*np.clip(L0[:, 2]-.4, 0, 1); setv(leafO, o)
    o = H0.copy(); o[:, 2] += .008*np.sin(t*2.3+H0[:, 0]*3)*np.clip(H0[:, 0]-1.3, 0, 1); setv(heroL, o)
    ripe = i in (0, 1, 9); show_extra(ripe)
    op, wl, g, dn = 1, 0, 1, 1
    pod = dict(loc=(1.35, -.055, -.49), sc_=1.12, rot=PODR, open_=0, seed=1, show=True)
    if ripe: pod['open_'] = 1 if i == 9 else sm(.72, .95, u) if i == 0 else 1-sm(.1, .3, u)
    if i == 2: op = sm(.18, .55, u); wl = sm(.72, 1, u); g = 0; pod['show'] = False
    if i >= 3 and i < 9: wl = 1
    if i == 3: g = .60*sm(.30, .97, u)**1.1; pod['show'] = False
    if i == 4: g = lerp(.60, 1, sm(.18, .92, u)); pod['show'] = False
    if i == 5: s = sm(.16, .62, u); pod.update(sc_=lerp(.10, 1.12, s), rot=lerp(math.pi/2, PODR, sm(.10, .40, u)), open_=sm(.64, .80, u), seed=lerp(.25, 1, sm(.68, .95, u))); 
    if i in (6, 7, 8): pod['open_'] = 1 if i < 8 else 0
    hero.set(round(g, 5), g > 0); podH.set(**pod); fl.set(round(op, 4), round(wl, 4)); val(MF, 'sol', wl); val(MK, 'olgun', sm(.25, .60, u) if i == 5 else 1)
    dg = 1 if i != 6 else lerp(.55, 1, sm(.0, .35, u)); dk = sm(.36, .72, u) if i == 6 else (1 if i > 6 else 0); dry.set(round(dg, 4), True, round(1-.5*dk, 4)); val(MPD, 'kuru', dk)
    for k in others: k.set(1, 0, i in (0, 1, 2, 9))
    poor.set(1 if i != 8 else round(lerp(.45, .98, sm(.62, 1, u)), 4), i in (7, 8)); podP.set((2.555, -.055, -.45), 1.0, .12, 1, .36, i == 7)
    for k, (ob, a, d, ph, sp) in enumerate(ca):
        if i != 7: ob.hide_render = True; continue
        ob.hide_render = False; few = k >= 38; q = (t*.55*sp+ph) % 1; cx, cz = ((2.82, -.50) if few else (1.63, -.56)); r_ = lerp(d, .13, q); ob.location = (cx+math.cos(a)*r_*1.7, -.10-.03*math.sin(q*3), cz+math.sin(a)*r_*1.1); s = .0135*math.sin(math.pi*min(1, q*1.0))**.5*sm(.06, .16, u); ob.scale = (max(s, 1e-4),)*3
    H = i == 8
    for ob in hoe_all: ob.hide_render = not H
    T1, T2 = .20, .46; T_ = D[8]
    if H:
        def sw(q): return 1-sm(0, 1, q)
        k = 1.
        for th in (T1, T2): k = min(k, abs(u-th)/.13 if u < th else (0 if u < th+.05 else (u-th-.05)/.15))
        k = cl(k); k = k*k*(3-2*k); aw = sm(.60, .74, u); hz.location = HIT+V(.55+.35*k, .25, .12+1.05*k+aw*5); hz.rotation_euler = (math.radians(6), math.radians(14+34*k), math.radians(22))
    for ob, a, v, vz, s, w_, sp in clods:
        th = (T1, T2)[w_]; dt = (u-th)*T_
        if not H or dt < 0: ob.location = (0, 0, -50); continue
        x = HIT[0]-.35+(w_-.5)*.25; y = HIT[1]; tl = 2*vz*.55/5.5; q = min(dt, tl); px, py = x+math.cos(a)*v*q*.75, max(.02, y+math.sin(a)*v*q*.6); gz = float(top(px, py))+s*.35; ob.location = (px, py, gz+max(0, vz*.55*q-2.75*q*q)); ob.rotation_euler = tuple(np.array(sp)*q)
PTS = dict(cicek=FB+V(0, 0, .12), uc=None, kapsul=V(1.62, -.12, -.55), zayif=V(2.83, -.1, -.5), kuru=V(-1.44, -.74, 1.02), kok=V(-.33, -.05, -.9), topz=V(1.0, -.05, 0), z2=V(1.0, -.05, -.2), z8=V(1.0, -.05, -.8), z0=V(1.0, -.05, 0.))
if MOD == 'konum':
    from bpy_extras.object_utils import world_to_camera_view as w2c
    out = []
    for f in range(1, NF+1):
        t, i, u = state(f); camera(i, u, t); bpy.context.view_layer.update(); g = hero.g[0] if isinstance(hero.g, tuple) else 1
        g = .60*sm(.30, .97, u)**1.1 if i == 3 else lerp(.60, 1, sm(.18, .92, u)) if i == 4 else 1
        r = {}
        for k, p in PTS.items():
            p = hero.at(g) if k == 'uc' else p; c = w2c(sc, cam, Vector(p)); r[k] = [round(c.x, 4), round(1-c.y, 4)]
        out.append(r)
    json.dump(out, open(OUT, 'w')); print('NOT: konum', len(out)); sys.exit()
os.makedirs(OUT, exist_ok=True); import time
fr = [int(x) for x in MOD.split(',')] if ',' in MOD else range(F0, F1+1, int(MOD))
for f in fr:
    a = time.time(); apply(f); sc.cycles.seed = f; sc.render.filepath = f'{OUT}/f_{f:05d}.png'; bpy.ops.render.render(write_still=True); print('NOT:', f, state(f)[1:], round(time.time()-a, 1), 'sn', flush=True)
