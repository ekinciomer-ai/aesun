# Anahtarcı dükkânı ve üç karakter. Deneme karesi: v/bin/python dukkan.py cikti.png [ornek] [olcek%]
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kil import *; from kil import _m
F = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../icerik/cibali1633/M900.ttf'))
def dukkan():
    rng = random.Random(4); W = mat('#8fb0a4', 'kil', .85); kutu((0, 1.75, 2.2), (9, .1, 7), W); AH = mat('#9a6238', 'ahsap'); AK = mat('#6f4325', 'ahsap')
    kutu((0, 1.62, 2.55), (3.9, .08, 2.6), mat('#d9b27c', 'ahsap')); 
    for x in (-1.98, 1.98): kutu((x, 1.56, 2.55), (.12, .16, 2.75), AK)
    for z in (1.22, 3.88): kutu((0, 1.56, z), (4.08, .16, .12), AK)
    ME = [mat('#d8b04a', 'metal'), mat('#c9ccd2', 'metal'), mat('#b9763c', 'metal'), mat('#d0453a', 'kil', .4), mat('#3f7fae', 'kil', .4)]
    for i in range(12):
        for j in range(5): x = -1.72 + i * .313; z = 3.68 - j * .5; silindir((x, 1.53, z + .1), .018, .12, AK, d=(PI / 2, 0, 0), yv=.004); anahtar((x, 1.50, z), .62 + rng.random() * .1, ME[rng.choice((0, 0, 1, 1, 2, 3, 4))], d=(0, rng.uniform(-.12, .12), rng.uniform(-.3, .3)))
    kutu((0, 1.45, 4.33), (3.3, .09, .62), mat('#2f5a4c', 'kil')); yazi('KAYBETTİĞİN ANAHTARI', (0, 1.37, 4.46), .25, mat('#ffe9b0', 'kil'), font=F); yazi('BURADA ARAMA', (0, 1.37, 4.19), .235, mat('#ffe9b0', 'kil'), font=F)
    # tezgâh
    kutu((0, -.62, .92), (5.4, 1.0, .12), AH, yv=.04); kutu((0, -.95, .3), (5.2, .1, 1.2), AK)
    # anahtar makinesi
    M = bos((1.55, -.62, .98)); G = mat('#3f7f6e', 'kil', .4); S = mat('#c9ccd2', 'metal'); kutu((0, 0, .12), (.72, .5, .24), G, M, yv=.06); kutu((.2, .08, .38), (.3, .3, .32), G, M, yv=.07); silindir((-.1, -.02, .36), .15, .06, S, M, (0, PI / 2, 0)); silindir((.03, -.02, .36), .035, .3, S, M, (0, PI / 2, 0)); top((.2, -.13, .5), .045, mat('#d0453a', 'kil', .3), M); anahtar((-.2, -.06, .42), .34, ME[0], M, (0, PI / 2, 0))
    # çay bardağı, zil, anahtar yığını
    sosis([(-1.72, -.8, 1.0, .085), (-1.72, -.8, 1.08, .066), (-1.72, -.8, 1.2, .095)], mat('#a8381a', 'goz'), kap=False); silindir((-1.72, -.8, .99), .17, .025, mat('#f7efe0', 'kil', .3))
    # lamba
    silindir((0, -.1, 5.35), .5, .34, mat('#e0a43a', 'kil', .4), r2=.16); top((0, -.1, 5.16), .13, mat('#ffe2a8', 'isik', 9))
    kutu((0, 1, -.35), (9, 6, .1), mat('#7a5238', 'ahsap'))
def isik():
    def alan(p, h, g, b, r): l = D.lights.new('a', 'AREA'); l.energy = g; l.size = b; l.color = renk(r)[:3]; o = D.objects.new('a', l); C.collection.objects.link(o); o.location = p; o.rotation_euler = (V(h) - V(p)).to_track_quat('-Z', 'Y').to_euler()
    alan((-3.4, -4.2, 5.2), (0, 0, 1.9), 420, 2.6, '#ffe3bd'); alan((4.2, -2.6, 2.6), (0, 0, 1.8), 130, 2.4, '#a9cfff'); alan((0, .9, 4.9), (0, -.2, 1.5), 90, 1.2, '#ffd28a'); alan((2.4, 1.2, 3.6), (0, 0, 2), 90, .8, '#ffc98a')
    w = D.worlds.new('w'); C.scene.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = renk('#c9b8a4'); w.node_tree.nodes['Background'].inputs[1].default_value = .30
EL = [[(-.62, -.22, 1.02), (-.30, -.60, 1.10), (-1.45, 0, .3)], [(.62, -.22, 1.02), (.30, -.60, 1.10), (-1.45, 0, -.3)]]
def nazli(loc, yon=0, **k):
    K = dict(ten='#f2bd98', ust='#fff0d2', kafa=(.58, .52, .54), iris='#3f8a5a', kas='#5a3226', kiz=1, agiz=('gul', .9), kol=EL); K.update(k); R = kisi('nazli', K, loc, yon); b = R['bas']; H = mat('#7a4230', 'kil', .5)
    top((0, .12, .15), (.64, .52, .56), H, b); L = []
    for s in (-1, 1): L += [top((s * .55, .06, -.16), (.15, .24, .34)), top((s * .50, -.06, -.40), (.12, .15, .13))]          # içe dönük küt saç
    birles(L, H, .035, 8, b)
    for i in range(5): x = -.40 + i * .19; sosis([(x * .5 + .1, -.10, .66, .10), (x + .03, -.42 + abs(x) * .22, .53, .105), (x - .05, -.50 + abs(x) * .30, .405, .05)], H, b)
    for s in (-1, 1): top((s * .11 + .36, -.36, .60), (.12, .06, .085), mat('#f0584e', 'kil', .45), b, (0, s * -.4, .5))        # fiyonk
    top((.36, -.40, .60), .05, mat('#d83c38', 'kil', .45), b); kr = R['kok']; O = mat('#4a8fd0', 'kumas'); kutu((0, -.30, .98), (.44, .09, .42), O, kr, (-.12, 0, 0), .05); kutu((0, -.355, .96), (.22, .04, .16), mat('#3b78b4', 'kumas'), kr, (-.12, 0, 0), .025)
    for s in (-1, 1): sosis([(s * .18, -.31, 1.17, .042), (s * .24, -.20, 1.33, .042), (s * .22, .1, 1.40, .042)], O, kr); top((s * .18, -.35, 1.16), .042, mat('#ffd24a', 'kil', .3), kr)
    return R
def tolga(loc, yon=0, **k):
    K = dict(ten='#f7c8a4', ust='#ff9a4a', yaka='#ffb870', kafa=(.55, .50, .52), iris='#3f7fc0', kas='#b0602a', kulak=1.35, burun=.085, burun_r='#f5a688', goz_r=.17, goz_x=.215, agiz=('acik', .6), bas_z=1.94, kol=EL); K.update(k); R = kisi('tolga', K, loc, yon); b = R['bas']; S = mat('#5fbfae', 'kumas')
    birles([top((0, .05, .30), (.60, .55, .42))], S, .04, 4, b); halka((0, .03, .31), .555, .085, mat('#8fdccc', 'kumas'), b, (.16, 0, 0)).scale = (1.02, .93, 1.1); top((0, .06, .80), .13, mat('#fff6e0', 'kumas'), b)
    for i in range(4): x = -.16 + i * .10; sosis([(x, -.46, .30, .05), (x + .05, -.525, .25, .042), (x + .10, -.52, .19, .016)], mat('#e08a3c', 'kil'), b)
    for s in (-1, 1):
        for x, z in ((.13, -.13), (.18, -.10), (.17, -.16)): top((s * x, -.485, z), .012, mat('#d98a60', 'ten'), b, seg=10)
    return R
def rifat(loc, yon=0, **k):
    K = dict(ten='#f3bb98', ust='#8a6a54', yaka='#fff6e6', kafa=(.57, .52, .52), tombul=.14, iris='#6a4426', kas='#fbf8f4', kas_k=.042, kulak=1.25, burun=.115, burun_r='#f0957c', goz_r=.145, goz_x=.215, goz_z=.06, agiz=('gul', .4), agiz_z=-.345, bas_z=1.90, kol=EL); K.update(k); R = kisi('rifat', K, loc, yon); b = R['bas']; BY = mat('#fffaf4', 'kil', .7); FO = mat('#5f8a5c', 'kumas')
    for s in (-1, 1):
        for i in range(4): top((s * (.56 - i * .045), .02 + i * .13, .10 - (i % 2) * .05), (.11, .12, .12), BY, b)
        sosis([(s * .02, -.585, -.215, .055), (s * .12, -.575, -.235, .07), (s * .23, -.51, -.225, .045), (s * .30, -.46, -.17, .016)], BY, b)
    g = bos((0, .02, .40), b, (-.06, .06, 0)); silindir((0, 0, 0), .74, .06, FO, g, yv=.03); silindir((0, 0, .19), .50, .36, FO, g, yv=.12, r2=.42); halka((0, 0, .06), .495, .05, mat('#f0584e', 'kumas'), g)
    kr = R['kok']; pp = mat('#f0584e', 'kumas')
    for s in (-1, 1): top((s * .10, -.33, 1.30), (.10, .05, .07), pp, kr, (0, s * .25, 0))
    top((0, -.36, 1.30), .042, pp, kr)
    for z in (.95, 1.12): top((0, -.335 - (1.12 - z) * .15, z), .034, mat('#ffd24a', 'kil', .3), kr)
    return R
def kamera(p, h, f=50, uzak=None, acik=2.2): c = D.cameras.new('k'); c.lens = f; o = D.objects.new('k', c); C.collection.objects.link(o); o.location = p; o.rotation_euler = (V(h) - V(p)).to_track_quat('-Z', 'Y').to_euler(); c.dof.use_dof = True; c.dof.focus_distance = uzak or (V(h) - V(p)).length; c.dof.aperture_fstop = acik; C.scene.camera = o; return o
def ciz(yol, orn=48, olc=100):
    s = C.scene; s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'; s.cycles.samples = orn; s.cycles.use_denoising = True; s.cycles.denoiser = 'OPENIMAGEDENOISE'; s.cycles.max_bounces = 5; s.cycles.use_adaptive_sampling = True; s.cycles.adaptive_threshold = .03; s.render.resolution_x = 1080; s.render.resolution_y = 1920; s.render.resolution_percentage = olc; s.view_settings.view_transform = 'AgX'; s.view_settings.look = 'AgX - Medium High Contrast'; s.view_settings.exposure = .35; s.render.image_settings.file_format = 'PNG'; s.render.filepath = os.path.abspath(yol); bpy.ops.render.render(write_still=True)
def sokak():      # müşterinin arkası: camlı kapı, akşamüstü sokak
    AK = mat('#7a4a2a', 'ahsap'); kutu((0, 3.6, 2.2), (12, .1, 9), mat('#f2c48a', 'isik', .9))
    for x, h, c in ((-2.6, 3.2, '#c98a6a'), (-.9, 2.5, '#a9b8a0'), (1.0, 3.5, '#d8b080'), (2.7, 2.7, '#8fa6b8')):
        kutu((x, 3.2, h / 2 - .3), (1.6, .3, h), mat(c, 'kil'))
        for i in (-.35, .35):
            for j in range(2): kutu((x + i, 3.03, h - 1.0 - j * .85), (.36, .05, .5), mat('#ffe6a8', 'isik', 1.6) if (i > 0) ^ (j > 0) else mat('#5f7f8c', 'kil', .3))
    for x in (-1.75, 1.75): kutu((x, 1.7, 2.2), (.2, .2, 5.2), AK)
    kutu((0, 1.7, .5), (3.4, .16, 1.3), AK); kutu((0, 1.7, 4.55), (3.7, .2, .2), AK)
    for x in (-3.4, 3.4): kutu((x, 1.75, 2.2), (3.1, .1, 7), mat('#8fb0a4', 'kil', .85))
    top((1.45, 1.52, 1.75), .09, mat('#d8b04a', 'metal')); global TABELA; g = TABELA = bos((-.42, 1.55, 3.55), None, (0, -.08, 0)); kutu((0, 0, 0), (.95, .05, .42), mat('#d0453a', 'kil'), g); yazi('AÇIK', (0, -.04, 0), .26, mat('#fff4dc', 'kil'), g, font=F)
    kutu((0, -.62, .92), (5.4, 1.0, .12), mat('#9a6238', 'ahsap'), yv=.04); kutu((0, -.95, .3), (5.2, .1, 1.2), mat('#6f4325', 'ahsap')); kutu((0, 1, -.35), (9, 6, .1), mat('#7a5238', 'ahsap'))
if __name__ == '__main__':
    import time; t = time.time(); sifirla(); sah = sys.argv[4] if len(sys.argv) > 4 else 'iki'
    if sah == 'iki': dukkan(); isik(); nazli((-.68, .05, 0), .10, bx=.10); tolga((.70, .15, 0), -.12, bx=-.14); kamera((0, -7.4, 2.25), (0, 0, 2.12), 54)
    if sah == 'rifat': sokak(); isik(); R = rifat((0, .05, 0), 0, by=.06, kol=[EL[0], [(.66, -.2, 1.05), (.52, -.52, 1.40), (-2.7, 0, .15)]], eg=(0, -.06, 0)); anahtar((.0, -.10, -.16), 1.05, mat('#ffc93c', 'metal'), R['el'][1], (0, .1, 0)); kamera((.1, -5.4, 2.0), (.05, 0, 1.86), 62)
    if sah == 'nazli': dukkan(); isik(); nazli((0, .05, 0), 0, bx=.1, by=.08, agiz=('uzgun', .05), kas_d=-.05, kas_y=.03); kamera((.1, -5.0, 2.2), (0, 0, 2.0), 64)
    print('kur', time.time() - t); ciz(sys.argv[1], int(sys.argv[2]), int(sys.argv[3])); print('toplam', time.time() - t)
