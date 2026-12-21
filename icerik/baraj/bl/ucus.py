"""Sıralama videoları: gerçek arazi (Copernicus DEM) + gerçek uydu görüntüsü (Sentinel-2) üzerinde baraj üstü uçuş.
python3 ucus.py <yer_klasörü> <süre_sn> <F0> <F1> <çıkış> [genişlik] [örnek]
Kamera: önce yüksekten iner (bölge), sonra barajın mansabından gölü de görecek şekilde yay çizer.
Birim: 1 = 10 m. Kare numaraları 1..süre*24."""
import bpy, sys, os, json, math
import numpy as np
from PIL import Image
a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
YER, SURE, F0, F1, OUT = a[0], float(a[1]), int(a[2]), int(a[3]), a[4]
RW = int(a[5]) if len(a) > 5 else 720; SAMP = int(a[6]) if len(a) > 6 else 16
FPS = 24; NF = int(round(SURE * FPS)); os.makedirs(OUT, exist_ok=True)
meta = json.load(open(os.path.join(YER, 'meta.json')))
Z = np.asarray(Image.open(os.path.join(YER, 'dem.png')), np.float32) / 10.   # m
N = Z.shape[0]; STEP = meta['adim_m']; R = (N // 2) * STEP
hc = float(np.median(Z[N // 2 - 4:N // 2 + 5, N // 2 - 4:N // 2 + 5]))

# --- mansap yönü: 1,0-1,8 km halkadaki en alçak nokta (nehir aşağı) ---
best = (1e9, 0.)
for ang in np.linspace(0, 2 * math.pi, 180, endpoint=False):
    hs = []
    for rr in np.linspace(1000, 1800, 6):
        x, y = rr * math.cos(ang), rr * math.sin(ang)
        j = int(round(N // 2 - y / STEP)); i = int(round(N // 2 + x / STEP))
        hs.append(Z[np.clip(j, 0, N - 1), np.clip(i, 0, N - 1)])
    v = float(np.mean(hs))
    if v < best[0]: best = (v, ang)
MANS = best[1]
if 'mansap_derece' in meta: MANS = math.radians(meta['mansap_derece'])

# --- sahne ---
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = SAMP; sc.cycles.use_denoising = True
try: sc.cycles.denoiser = 'OPENIMAGEDENOISE'
except Exception: pass
sc.cycles.max_bounces = 3; sc.cycles.use_adaptive_sampling = True; sc.cycles.adaptive_threshold = .04
sc.render.use_persistent_data = True
sc.render.resolution_x = RW; sc.render.resolution_y = int(RW * 16 / 9); sc.render.fps = FPS
sc.render.image_settings.file_format = 'PNG'
try: sc.view_settings.view_transform = 'Standard'; sc.view_settings.exposure = -1.0; sc.view_settings.look = 'None'
except Exception: pass

# arazi ağı (50 m aralık), UV = uydu görüntüsü
ST = max(1, int(round(30 / STEP))); Zs = Z[::ST, ::ST]; n = Zs.shape[0]
xs = (np.arange(n) - n // 2) * STEP * ST / 10.; ys = (n // 2 - np.arange(n)) * STEP * ST / 10.
XX, YY = np.meshgrid(xs, ys); HH = (Zs - hc) / 10.
verts = np.stack([XX.ravel(), YY.ravel(), HH.ravel()], 1).astype(np.float32)
ii = np.arange(n * n).reshape(n, n)
faces = np.stack([ii[:-1, :-1].ravel(), ii[1:, :-1].ravel(), ii[1:, 1:].ravel(), ii[:-1, 1:].ravel()], 1)
me = bpy.data.meshes.new('Arazi'); me.from_pydata(verts.tolist(), [], faces.tolist()); me.update()
uv = me.uv_layers.new(name='UV')
U = (XX.ravel() - xs[0]) / (xs[-1] - xs[0]); V = (YY.ravel() - ys[-1]) / (ys[0] - ys[-1])
lu = np.stack([U, V], 1).astype(np.float32)
loop_v = np.zeros(len(me.loops), np.int32); me.loops.foreach_get('vertex_index', loop_v)
uv.data.foreach_set('uv', lu[loop_v].ravel())
for p in me.polygons: p.use_smooth = True
ob = bpy.data.objects.new('Arazi', me); sc.collection.objects.link(ob)
# etek: kenarlardan aşağı sarkan perde (ufukta kesik görünmesin)
m = bpy.data.materials.new('Uydu'); m.use_nodes = True; nt = m.node_tree; bs = nt.nodes['Principled BSDF']
tex = nt.nodes.new('ShaderNodeTexImage'); tex.image = bpy.data.images.load(os.path.join(YER, 'uydu.jpg')); tex.interpolation = 'Cubic'
# uzaklık pusu: kenar/ufuk gökyüzüne karışsın
cd = nt.nodes.new('ShaderNodeCameraData'); mr = nt.nodes.new('ShaderNodeMapRange')
mr.inputs[1].default_value = 1300.; mr.inputs[2].default_value = 3400.; mr.inputs[3].default_value = 0.; mr.inputs[4].default_value = .7
nt.links.new(cd.outputs['View Distance'], mr.inputs[0])
mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'
nt.links.new(mr.outputs[0], mx.inputs['Factor']); nt.links.new(tex.outputs[0], mx.inputs['A']); mx.inputs['B'].default_value = (.42, .50, .62, 1)
nt.links.new(mx.outputs['Result'], bs.inputs['Base Color'])
# su: koyu-mavi pikseller parlak (yansıma), kara mat
img = np.asarray(Image.open(os.path.join(YER, 'uydu.jpg')).convert('RGB'), np.float32)
lum = img.mean(2); su = ((img[..., 2] > img[..., 0] + 4) & (lum < 95)) | (lum < 38)
from PIL import ImageFilter
rimg = Image.fromarray(np.where(su, 60, 235).astype(np.uint8))
rp = os.path.join(OUT, '_rough.png'); rimg.save(rp)
rt = nt.nodes.new('ShaderNodeTexImage'); rt.image = bpy.data.images.load(rp); rt.image.colorspace_settings.name = 'Non-Color'
nt.links.new(rt.outputs[0], bs.inputs['Roughness'])
# parlaklık yalnız suda: speküler = (1 - pürüzlülük) * 0.4
m1 = nt.nodes.new('ShaderNodeMath'); m1.operation = 'SUBTRACT'; m1.inputs[0].default_value = 1.
nt.links.new(rt.outputs[0], m1.inputs[1])
m2 = nt.nodes.new('ShaderNodeMath'); m2.operation = 'MULTIPLY'; m2.inputs[1].default_value = .4
nt.links.new(m1.outputs[0], m2.inputs[0])
try: nt.links.new(m2.outputs[0], bs.inputs['Specular IOR Level'])
except Exception: pass
ob.data.materials.append(m)

# gökyüzü + güneş
w = bpy.data.worlds.new('W'); sc.world = w; w.use_nodes = True; wn = w.node_tree; wn.nodes.clear()
wo = wn.nodes.new('ShaderNodeOutputWorld'); bg = wn.nodes.new('ShaderNodeBackground'); sky = wn.nodes.new('ShaderNodeTexSky')
for t in ('MULTIPLE_SCATTERING', 'NISHITA', 'HOSEK_WILKIE'):
    try: sky.sky_type = t; break
    except Exception: pass
GUN = MANS + math.radians(140)   # güneş mansap kamerasının çaprazından: gölgeler derinlik verir
for k, v in dict(sun_elevation=math.radians(34), sun_rotation=GUN, altitude=500., air_density=1.0, dust_density=1.6, sun_intensity=.7).items():
    try: setattr(sky, k, v)
    except Exception: pass
bg.inputs['Strength'].default_value = .28
wn.links.new(sky.outputs[0], bg.inputs[0]); wn.links.new(bg.outputs[0], wo.inputs[0])
sl = bpy.data.lights.new('Gunes', 'SUN'); sl.energy = 2.4; sl.angle = math.radians(1.2); sl.color = (1, .96, .9)
so = bpy.data.objects.new('Gunes', sl); sc.collection.objects.link(so)
so.rotation_euler = (math.radians(90 - 34), 0, GUN + math.pi / 2)

# hafif pus: hacim yok, dünya rengi + kamera uzaklık sisi (mist pass yerine renk)
# kamera
cam = bpy.data.cameras.new('K'); cam.lens = 30; cam.clip_end = 6000; cam.sensor_fit = 'VERTICAL'; cam.sensor_height = 36
co = bpy.data.objects.new('K', cam); sc.collection.objects.link(co); sc.camera = co

def h_at(x, y):
    i = (x / (STEP * ST / 10.)) + n // 2; j = n // 2 - (y / (STEP * ST / 10.))
    i0 = int(np.clip(math.floor(i), 0, n - 2)); j0 = int(np.clip(math.floor(j), 0, n - 2)); fx = min(max(i - i0, 0), 1); fy = min(max(j - j0, 0), 1)
    return float(HH[j0, i0] * (1 - fx) * (1 - fy) + HH[j0, i0 + 1] * fx * (1 - fy) + HH[j0 + 1, i0] * (1 - fx) * fy + HH[j0 + 1, i0 + 1] * fx * fy)

ez = lambda u: u * u * (3 - 2 * u)
def kamera(u):
    """u 0..1: yüksekten iniş + mansaptan yay"""
    k = ez(min(1, u / .35))                   # ilk %35: iniş
    az = MANS + math.radians(-28 + 56 * ez(u))
    r = 620 - 230 * k - 30 * ez(max(0, (u - .35) / .65))
    hgt = 700 - 330 * k - 30 * ez(max(0, (u - .35) / .65))
    p = np.array([r * math.cos(az), r * math.sin(az), hgt])
    p[2] = max(p[2], h_at(p[0], p[1]) + 45)
    hedef = np.array([-35 * math.cos(MANS), -35 * math.sin(MANS), 0.])   # barajın biraz membası: göl de kadraja girsin
    return p, hedef

def bak(p, t):
    d = t - p; yaw = math.atan2(d[1], d[0]); pit = math.atan2(d[2], math.hypot(d[0], d[1]))
    return (math.pi / 2 + pit, 0, yaw - math.pi / 2)

KL = [int(x) for x in os.environ.get('UCUS_KARELER', '').split(',') if x.strip()]
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector
EKRAN = {}
for f in (KL or range(F0, F1 + 1)):
    u = (f - 1) / max(1, NF - 1)
    p, t = kamera(u)
    # görüş hattı: tepe arada kalırsa yüksel
    for _ in range(40):
        ok = all(h_at(*(p + (t - p) * q)[:2]) < (p + (t - p) * q)[2] - 3 for q in np.linspace(.1, .9, 16))
        if ok: break
        p[2] += 8
    co.location = p.tolist(); co.rotation_euler = bak(p, t)
    v = world_to_camera_view(sc, co, Vector((0, 0, h_at(0, 0) + 2))); EKRAN[f] = [round(v.x, 4), round(1 - v.y, 4)]
    sc.frame_set(f); sc.render.filepath = os.path.join(OUT, f'f_{f:05d}.png')
    bpy.ops.render.render(write_still=True)
json.dump(EKRAN, open(os.path.join(OUT, 'baraj_ekran.json'), 'w'))
print('NOT: ucus bitti', YER, F0, F1, 'mansap', round(math.degrees(MANS)))
