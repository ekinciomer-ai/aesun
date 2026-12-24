"""Su sayacı · yüzey karşılaştırma karesi (kesit). Kullanım: python3 sayac_su/test.py eski|yeni <cikti.png> <genişlik> <örnek>"""
import sys, os, json, tempfile
mod, cik, gen, orn = sys.argv[1:5]; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
t = tempfile.mktemp(); json.dump([1.0], open(t, 'w')); sys.argv = ['x', t, '1', '1', '/tmp', gen, orn]
from gunluk3b import *
ortam(); Z = 17.
SU = mat('su', (.05, .42, .95), 0, .08, .5)[0]; SU.node_tree.nodes; b = next(n for n in SU.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); b.inputs['Alpha'].default_value = .38
MAVI = mat('mavi', (.01, .16, .55), 0, .32, .6)[0]; KIRM = mat('miknatis', (.72, .03, .02), .1, .35, .5)[0]; MAT_KRG = mat('kadran', (.90, .90, .87), 0, .45)[0]
# pirinç gövde (yarım): kâse + boyun
torna('govde', [(0, -7), (8.6, -7), (10.6, -5), (10.6, 4.6), (11.6, 5.2), (11.6, 7), (9.2, 7), (9.2, -4.2), (7.8, -5.4), (0, -5.4)], PIRINC, 'g', True, r=.35)
yarimboru('boru1', [(-24, -1.2), (-10.2, -1.2)], 2.3, 3.3, PIRINC, 'g'); yarimboru('boru2', [(10.2, -1.2), (24, -1.2)], 2.3, 3.3, PIRINC, 'g')
yarimboru('su1', [(-24, -1.2), (-9.2, -1.2)], 0, 2.25, SU, 'g', kesm=SU); yarimboru('su2', [(9.2, -1.2), (24, -1.2)], 0, 2.25, SU, 'g', kesm=SU)
def somun(x0, x1):
    pts = [(4.9 * math.cos(PI / 3 * k), 4.9 * math.sin(PI / 3 * k)) for k in range(6)]; V = [(x, abs(0) + y, z) for x in (x0, x1) for y, z in pts]
    F = [tuple(range(6)), tuple(range(11, 5, -1))] + [(j, j + 6, (j + 1) % 6 + 6, (j + 1) % 6) for j in range(6)]; o = nesne('somun', V, F, [CELIK], None, False); ekle(o, 'g')
    import bmesh; bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); m = o.modifiers.new('b', 'BEVEL'); m.width = .2; m.segments = 4; m.limit_method = 'ANGLE'; o.data.shade_smooth(); m.harden_normals = True; o.location.z = -1.2
somun(-20, -14.5); somun(14.5, 20)
for x in (-13.2, 13.2): silx('bilezik', x - .7, x + .7, 3.9, -1.2, PIRINC, 'g')
# su haznesi, çark (8 kanat), mil
torna('hazne', [(0, -5.3), (7.7, -5.3), (9.1, -4.1), (9.1, 2.6), (0, 2.6)], SU, 'g', True, SU, r=.1)
C = [silx('gob', -3.8, 1.6, 1.5, 0, MAVI, 'g', x=0, eks='Z')]
for k in range(8):
    a = 2 * PI * k / 8 + .2; o = kutu('kanat', (1.2, -.22, -3.4), (6.6, .22, .9), MAVI, 'g', .1); o.rotation_euler = (0, 0, a); C.append(o)
C += [silx('taban', -3.8, -3.4, 6.8, 0, MAVI, 'g', x=0, eks='Z', n=96), silx('mil', -5.2, 3.0, .42, 0, KROM, 'g', x=0, eks='Z')]
C.append(silx('mik1', 1.7, 2.5, 2.6, 0, KIRM, 'g', x=0, eks='Z')); 
# ayırma plakası (sızdırmaz), üst mıknatıs, dişliler
torna('plaka', [(0, 2.8), (9.1, 2.8), (9.1, 3.5), (0, 3.5)], CELIK, 'g', True, r=.08); torna('conta', [(8.2, 3.5), (9.1, 3.5), (9.1, 4.1), (8.2, 4.1)], CONTA, 'g', True, r=.1)
silx('mik2', 3.8, 4.6, 2.6, 0, KIRM, 'g', x=0, eks='Z'); silx('mil2', 4.6, 9.4, .3, 0, KROM, 'g', x=0, eks='Z')
def disli(x, y, z0, z1, r, n, m, faz=0):
    p = []
    for k in range(n):
        for q, rr in ((-.30, r - .42), (-.16, r + .12), (.16, r + .12), (.30, r - .42)): a = 2 * PI * (k + q + faz) / n; p.append((rr * math.cos(a), rr * math.sin(a)))
    N = len(p); V = [(x + a, y + b, z) for z in (z0, z1) for a, b in p]; F = [tuple(range(N))[::-1], tuple(range(N, 2 * N))] + [(j, (j + 1) % N, (j + 1) % N + N, j + N) for j in range(N)]
    o = nesne('disli', V, F, [m], None, False); ekle(o, 'g'); w = o.modifiers.new('b', 'BEVEL'); w.width = .05; w.segments = 2; w.limit_method = 'ANGLE'; w.angle_limit = .6; o.data.shade_smooth(); w.harden_normals = True
    silx('mil', z0 - .8, z1 + .7, .26, 0, KROM, 'g', x=x, y=y, eks='Z'); silx('gobek', z0 - .15, z1 + .25, .7, 0, m, 'g', x=x, y=y, eks='Z')
disli(0, 0, 5.3, 6.0, 1.2, 10, PIRINC); disli(-4.1, .3, 5.3, 6.0, 3.05, 26, PIRINC, .3); disli(-4.1, .3, 6.6, 7.3, 1.1, 10, CELIK); disli(-.6, 2.0, 6.6, 7.3, 2.9, 24, CELIK, .2); disli(4.3, .2, 6.6, 7.3, 2.6, 22, PIRINC, .1)
# sayaç kutusu, rakam silindirleri, cam
torna('kutu', [(9.2, 7.05), (10.4, 7.05), (10.4, 13.6), (9.6, 14.4), (8.2, 14.4), (8.2, 13.7), (9.2, 13.2)], MAVI, 'g', True, r=.25)
CAM = cam_malz('cam', al=.13); torna('camk', [(0, 13.75), (8.9, 13.75), (8.9, 14.25), (0, 14.25)], CAM, 'g', True, CAM, r=.05)
for k, s in enumerate('00274'):
    x = -5.6 + k * 2.8; silx('rakam', x - 1.2, x + 1.2, 2.1, 10.9, KOYU if k < 3 else KIRM, 'g', y=.3, n=96)
    y_ = yazi(s, 2.5, (x, -1.86, 10.9), 'g', MAT_KRG, ex=.04)
silx('rmil', -8.4, 8.4, .4, 10.9, KROM, 'g', y=.3)
# kaldır ve ayak
e = ebeveyn('S', *[o for o in G['g'] if not o.parent]); e.location = (0, 0, Z)
for x in (-22, 22): kutu('ayak', (x - 2.2, -1, 0), (x + 2.2, 5, Z - 4.4), KOYU, 'a', .4)
cam = sc.camera; cam.location = (-20, -56, Z + 24); h = Vector((.5, 0, Z + 2.2)); cam.rotation_euler = (h - cam.location).to_track_quat('-Z', 'Y').to_euler(); cam.data.angle = math.radians(44); cam.data.dof.use_dof = True; cam.data.dof.focus_distance = 61; cam.data.dof.aperture_fstop = .9
bpy.context.view_layer.update()
if mod == 'yeni': from yuzey import *; yuzey_uygula()
t = time.time(); sc.render.filepath = cik; bpy.ops.render.render(write_still=True); print('NOT: süre', mod, round(time.time() - t, 1))
