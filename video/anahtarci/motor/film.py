# Dört Anahtar filmi: python film.py <çıktı klasörü> <çekim> [ilk] [son] [örnek] [ölçek%] [adım]
import json; from oyuncu import *; import oyuncu as O
from math import sin, cos
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); ALTIN = lambda: mat('#ffc93c', 'metal'); GUM = lambda: mat('#d4d7de', 'metal')
KALDIR = ((.66, -.2, 1.05), (.52, -.52, 1.40), (-2.7, 0, .15)); UZAT = ((.60, -.35, 1.08), (.30, -.86, 1.14), (-1.45, 0, -.1)); COK = ((.70, -.15, 1.05), (.62, -.40, 1.75), (-2.9, 0, .25)); DUS = ((.66, -.22, 1.02), (.42, -.58, 1.09), (-1.45, 0, -.3)); AYNA = lambda k: tuple((-a[0], *a[1:]) for a in k[:2]) + ((k[2][0], 0, -k[2][2]),)
GOVDE = ((.60, -.25, 1.02), (.17, -.50, 1.16), (-1.9, 0, -.7))
UNLU = {**{c: 'a2' for c in 'aeAEâ'}, **{c: 'o' for c in 'oöuüOÖUÜ'}, **{c: 'a1' for c in 'ıiIİ'}}
def konus(c, kim, t):     # -> (ağız | None, enerji)
    for r in c['r']:
        u = t - r['bas']
        if r['kim'] == kim and 0 <= u < r['sure']:
            m = r['metin']; e = r['env'][min(len(r['env']) - 1, int(u * 12))] if r.get('env') else .6 + .4 * sin(u * 19)
            if e < .16: return 'kapa', e
            if r.get('kel'):
                k = next((k for k in r['kel'] if k[1] - .04 <= u <= k[2] + .06), None)
                if not k: return 'a1', e
                h = k[0]; f = (u - k[1]) / max(.05, k[2] - k[1]); i = min(len(h) - 1, max(0, int(f * len(h))))
            else: h = m; i = min(len(m) - 1, int(u / r['sure'] * len(m)))
            j = min((j for j in range(len(h)) if h[j] in UNLU), key=lambda j: abs(j - i), default=None); a = UNLU[h[j]] if j is not None else 'a1'
            return (a if e > .34 or a == 'o' else 'a1'), e
    return None, 0
def oyna(R, c, kim, t, sus='gul', konusma_kapa='tebes', **p):     # konuşma + göz kırpma + nefes
    a, e = konus(c, kim, t); s = {'rifat': 1.3, 'nazli': .4, 'tolga': 2.1}.get(kim, .9); p.setdefault('agiz', sus if a is None else (konusma_kapa if a == 'kapa' else a)); k = (t + s) % 2.9; p.setdefault('kirp', k < .16); eg = p.get('eg', (0, 0, 0)); p['eg'] = (eg[0] + (.05 * e * sin(t * 9 + s) if a else 0) + .008 * sin(t * 2.1 + s), eg[1] + (.035 * sin(t * 5.3 + s) if a else 0), eg[2]); p['dz'] = p.get('dz', 0) + .008 * sin(t * 2.4 + s)
    if 'tolga' == kim or R['K'].get('sapka'): q = p.get('kas', (0, 0)); p['kas'] = (q[0], min(0, q[1]) - .05)
    poz(R, **p)
def zarf(p, h, u=None, d=(0, 0, 0), k=1):
    g = bos(p, u, d); g.scale = (k,) * 3; m = mat(h, 'kumas'); kutu((0, 0, 0), (.62, .42, .035), m, g, yv=.012); kn = mat('#b98a5a', 'kil')
    for s in (-1, 1): sosis([(s * .29, .19, .022, .008), (s * .14, .07, .024, .009), (0, -.04, .022, .008)], kn, g, kap=False)
    top((0, -.05, .025), (.05, .05, .02), mat('#d8453c', 'kil', .35), g); return g
def zarf_dik(u, p=(0, -.12, -.16), h='#ffe9c4'): return zarf(p, h, u, (0, PI, 0), .8)
def isik_gece():
    def alan(p, h, g, b, r): l = D.lights.new('a', 'AREA'); l.energy = g; l.size = b; l.color = renk(r)[:3]; o = D.objects.new('a', l); C.collection.objects.link(o); o.location = p; o.rotation_euler = (V(h) - V(p)).to_track_quat('-Z', 'Y').to_euler()
    alan((-.2, -.9, 3.9), (0, -.5, 1), 105, .5, '#ffb964'); alan((-3.8, -3.0, 4.2), (0, 0, 1.8), 55, 2.2, '#6f95e8'); alan((.6, -3.8, 2.2), (0, 0, 1.8), 26, 1.6, '#ffcf9a'); alan((3.4, .6, 3.4), (0, 0, 1.8), 40, 1.2, '#7f9cf0'); w = D.worlds.new('w'); C.scene.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = renk('#3a4a86'); w.node_tree.nodes['Background'].inputs[1].default_value = .22
def isik_oda(ana, dolgu, dunya, g=1, d=.3):
    def alan(p, h, g, b, r): l = D.lights.new('a', 'AREA'); l.energy = g; l.size = b; l.color = renk(r)[:3]; o = D.objects.new('a', l); C.collection.objects.link(o); o.location = p; o.rotation_euler = (V(h) - V(p)).to_track_quat('-Z', 'Y').to_euler()
    alan((-3.0, -3.8, 4.4), (0, 0, 1.8), 330 * g, 2.2, ana); alan((3.8, -2.2, 2.6), (0, 0, 1.8), 130 * g, 2.2, dolgu); alan((1.8, 1.0, 3.8), (0, 0, 2), 120 * g, .9, ana); w = D.worlds.new('w'); C.scene.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = renk(dunya); w.node_tree.nodes['Background'].inputs[1].default_value = d
def cocuk(i, loc, yon=0, kis=0):     # Rıfat amcanın dört çocuğu (yetişkin)
    B = [dict(ten='#f2bb96', ust='#6f8fb8', yaka='#ffffff', kafa=(.55, .50, .54), iris='#6a4426', kas='#3a2620', kulak=1.2, burun=.10, burun_r='#f0a488', goz_r=.145), dict(ten='#e9ad84', ust='#c8553d', yaka='#e8d9b8', kafa=(.60, .52, .52), tombul=.14, iris='#5a3a22', kas='#4a2c1e', kas_k=.034, kulak=1.2, burun=.115, burun_r='#ea9474', goz_r=.14, govde=.47, sapka=1), dict(ten='#f5c3a0', ust='#ffd36b', kafa=(.56, .51, .54), iris='#7a4a2a', kas='#4a2a20', kiz=1), dict(ten='#f8cdb0', ust='#7a5fb0', yaka='#f2a7c0', kafa=(.55, .50, .53), iris='#4a7fb0', kas='#a86a3a', kiz=1, sapka=1)][i]
    B = dict(dict(agiz=('gul', .5), kol=[SOL, SAG]), **B); R = kisi('c%d' % i, B, loc, yon); b = R['bas']; kr = R['kok']
    if i == 0:
        H = mat('#4a2f24', 'kil', .5); L = [top((0, .12, .26), (.585, .50, .46))] + [top((-.36 + j * .17, -.34 + abs(j - 1.4) * .05, .47 - j * .012), (.15, .15, .115), None, None, (0, .4, 0)) for j in range(5)]; birles(L, H, .035, 6, b); dk = mat('#2f2f3a', 'kil', .3)
        for s in (-1, 1): halka((s * .225, -.66, .02), .185, .016, dk, b, (PI / 2, 0, 0))
        sosis([(-.05, -.66, .05, .014), (0, -.68, .065, .014), (.05, -.66, .05, .014)], dk, b, kap=False); kutu((0, -.33, 1.06), (.11, .05, .36), mat('#c8413a', 'kumas'), kr, (-.1, 0, 0)); top((0, -.33, 1.27), (.075, .05, .06), mat('#c8413a', 'kumas'), kr)
    if i == 1:
        H = mat('#2f4f7a', 'kumas'); birles([top((0, .06, .28), (.62, .56, .40))], H, .04, 4, b); kutu((0, -.60, .34), (.62, .42, .055), H, b, (.16, 0, 0), .027); top((0, .06, .69), .05, mat('#ffd24a', 'kil'), b); BY = mat('#5a3624', 'kil', .7)
        for s in (-1, 1): sosis([(s * .02, -.585, -.185, .035), (s * .10, -.575, -.195, .05), (s * .20, -.53, -.20, .02)], BY, b)
        for s in (-1, 1): kutu((s * .20, -.27, .98), (.22, .10, .55), mat('#4a6a4a', 'kumas'), kr, (-.12, 0, s * -.15), .05)
    if i == 2:
        H = mat('#5a3222', 'kil', .5); top((0, .14, .16), (.60, .50, .52), H, b); top((0, .18, .80), .22, H, b)
        for s in (-1, 1): sosis([(0, -.30, .60, .09), (s * .28, -.44, .44, .11), (s * .52, -.24, .14, .07)], H, b); top((s * .60, -.02, -.24), .05, mat('#ffffff', 'goz'), b)
        kutu((0, -.30, .95), (.42, .09, .44), mat('#e86a5c', 'kumas'), kr, (-.12, 0, 0), .05); [sosis([(s * .17, -.30, 1.14, .036), (s * .23, -.2, 1.32, .036), (s * .2, .1, 1.40, .036)], mat('#e86a5c', 'kumas'), kr) for s in (-1, 1)]
    if i == 3:
        H = mat('#c87a3c', 'kil', .5); L = []
        for s in (-1, 1): L += [top((s * .53, .05, -.18), (.13, .20, .40))]
        birles(L + [top((0, .13, .12), (.60, .50, .52))], H, .035, 8, b); S = mat('#f2f2f8', 'kumas'); birles([top((0, .05, .33), (.585, .54, .40))], S, .04, 4, b); halka((0, .03, .33), .545, .085, mat('#f2a7c0', 'kumas'), b, (.16, 0, 0)).scale = (1.02, .93, 1.1); top((0, .06, .82), .14, mat('#f2a7c0', 'kumas'), b); halka((0, .0, 1.36), .30, .12, mat('#f2a7c0', 'kumas'), kr, (-.1, 0, 0)); sosis([(.16, -.32, 1.30, .09), (.20, -.42, 1.05, .10), (.19, -.40, .80, .09)], mat('#f2a7c0', 'kumas'), kr)
    return R
def pencere(p, w, h, c, k):
    kutu(p, (w, .06, h), mat(c, 'isik', k)); a = mat('#f4ead8', 'kil')
    for s in (-1, 1): kutu((p[0] + s * w / 2, p[1] - .05, p[2]), (.09, .12, h + .1), a); kutu((p[0], p[1] - .05, p[2] + s * h / 2), (w + .1, .12, .09), a)
    kutu((p[0], p[1] - .05, p[2]), (.05, .08, h), a)
def ofis():
    kutu((0, 1.7, 2.2), (9, .1, 8), mat('#7f95b0', 'kil', .85)); pencere((-.9, 1.62, 3.0), 1.5, 1.7, '#23356e', .8); rng = random.Random(3)
    for i in range(6): h = rng.uniform(.4, 1.0); x = -1.5 + i * .24; kutu((x, 1.57, 2.2 + h / 2), (.2, .04, h), mat('#131c40', 'kil')); [kutu((x + rng.choice((-.05, .05)), 1.54, 2.2 + rng.uniform(.1, h - .05)), (.04, .02, .05), mat('#ffd98a', 'isik', 3)) for _ in range(3)]
    kutu((1.15, 1.5, 3.1), (1.1, .4, .07), mat('#9a6a42', 'ahsap')); [kutu((.78 + j * .13, 1.45, 3.33), (.10, .28, .40 - j % 3 * .05), mat(('#d8604a', '#e8b04a', '#4a8f7a', '#5f7fc0', '#e8dcc0')[j], 'kil')) for j in range(5)]
    kutu((0, -.62, .92), (5.4, 1.0, .12), mat('#c89a6a', 'ahsap'), yv=.04); kutu((0, -.95, .3), (5.2, .1, 1.2), mat('#8a5f3e', 'ahsap')); g = bos((-1.05, -.72, .99), None, (0, 0, .5)); kutu((0, 0, .02), (.75, .5, .04), mat('#c4c8d0', 'metal'), g); kutu((0, -.24, .28), (.75, .03, .5), mat('#c4c8d0', 'metal'), g, (.25, 0, 0)); silindir((1.1, -.75, 1.10), .12, .24, mat('#e8604a', 'kil', .4))
def kamyon():
    kutu((0, 1.5, 2.2), (6, .1, 7), mat('#3f4a5a', 'kil')); pencere((0, 1.42, 2.75), 2.5, 1.0, '#f08a5a', 1.3); kutu((0, .75, 1.6), (1.25, .3, 2.2), mat('#7a4a3a', 'kumas'), yv=.14); kutu((0, .72, 2.55), (.8, .26, .5), mat('#8a5644', 'kumas'), yv=.12)
    for s in (-1, 1): kutu((s * 1.62, -.4, 2.6), (.16, .2, 4.2), mat('#2f3846', 'kil'), d=(0, s * .10, 0), yv=.06)
    kutu((0, -.4, 4.35), (3.6, .3, .3), mat('#2f3846', 'kil'), yv=.08); kutu((0, -1.0, .62), (4.4, .9, .5), mat('#39424f', 'kil'), yv=.12); g = bos((0, -.98, 1.02), None, (1.15, 0, 0)); halka((0, 0, 0), .52, .055, mat('#22262e', 'kil', .4), g); [kutu((0, 0, 0), s, mat('#22262e', 'kil', .4), g) for s in ((.95, .1, .05),)]; top((0, 0, .02), (.13, .13, .05), mat('#c4c8d0', 'metal'), g)
    R = bos((.62, -.55, 4.22)); sosis([(0, 0, 0, .008), (0, 0, -.25, .008), (0, 0, -.5, .008)], mat('#fff', 'kil') if 0 else mat('#ffffff', 'kil'), R, kap=False); top((0, 0, -.58), .10, mat('#3f8fd8', 'goz'), R); top((0, -.075, -.58), .06, mat('#ffffff', 'goz'), R); top((0, -.12, -.58), .03, mat('#10131c', 'goz'), R); return R
def mutfak():
    kutu((0, 1.7, 2.2), (9, .1, 8), mat('#f2dcb4', 'kil', .85)); rng = random.Random(5)
    for i in range(12):
        for j in range(4): kutu((-2.2 + i * .4, 1.63, 1.2 + j * .4), (.37, .05, .37), mat(rng.choice(('#7fc0b8', '#a8dcd0', '#f6efe0', '#f6efe0')), 'kil', .3), yv=.02)
    kutu((0, 1.45, 3.15), (3.6, .5, .09), mat('#a8703f', 'ahsap'))
    for i, c in enumerate(('#e8604a', '#f2b84a', '#5f9fd0', '#f7efe0', '#7fb86a')): x = -1.4 + i * .68; silindir((x, 1.35, 3.36), .15, .32, mat(c, 'kil', .35), r2=.17); top((x, 1.35, 3.54), (.15, .15, .05), mat('#a8703f', 'ahsap'))
    kutu((0, -.62, .92), (5.4, 1.0, .12), mat('#e8dcc4', 'kil', .4), yv=.04); kutu((0, -.95, .3), (5.2, .1, 1.2), mat('#5f9a8c', 'ahsap')); silindir((1.12, -.55, 1.16), .32, .36, mat('#d8453c', 'kil', .3), yv=.05); silindir((1.12, -.55, 1.36), .34, .05, mat('#d8453c', 'kil', .3)); top((1.12, -.55, 1.43), .06, mat('#2f2a2a', 'kil', .3))
    B = []
    for j in range(5): B.append(top((1.12, -.5, 1.5), .07, mat('#ffffff', 'cam')))
    return B
def karsehir():
    kutu((0, 6, 3), (16, .1, 12), mat('#3d568f', 'isik', .55)); rng = random.Random(9)
    for i in range(7): x = -2.7 + i * .9; h = rng.uniform(2.6, 5.2); y = 3.4 + (i % 2) * .8; kutu((x, y, h / 2 - .4), (.86, .6, h), mat(rng.choice(('#6a5f8a', '#7a6a80', '#56658f')), 'kil')); kutu((x, y, h - .38), (.94, .68, .12), mat('#f6f8ff', 'kil'), yv=.05); [kutu((x + a, y - .31, h - .9 - b * .55), (.2, .04, .28), mat('#ffd27a', 'isik', 2.6) if rng.random() < .6 else mat('#3a4468', 'kil', .3)) for a in (-.2, .2) for b in range(int((h - 1) / .55))]
    kutu((0, 1, .2), (12, 6, .5), mat('#eef3ff', 'kil'), yv=.1); kutu((0, -.66, .93), (5.4, .7, .16), mat('#f4f7ff', 'kil'), yv=.08); kutu((0, -.70, .3), (5.2, .5, 1.2), mat('#5a5f80', 'kil')); [top((-2 + i * .42, -.62, .99), (.26, .24, .06), mat('#f4f7ff', 'kil')) for i in range(10)]; silindir((1.25, .9, 2.2), .05, 4.2, mat('#2f3648', 'kil')); top((1.25, .9, 4.2), .2, mat('#ffe0a0', 'isik', 14)); l = D.lights.new('s', 'POINT'); l.energy = 70; l.color = (1, .75, .4); o = D.objects.new('s', l); C.collection.objects.link(o); o.location = (1.0, .1, 3.8)
    return [(top((0, 0, 0), rng.uniform(.018, .042), mat('#ffffff', 'kil'), seg=8), rng.uniform(-2, 2), rng.uniform(-2.6, 2.4), rng.uniform(0, 5), rng.uniform(.55, 1.0)) for _ in range(90)]
def kam(k, p, h, f):
    k.location = p; k.rotation_euler = (V(h) - V(p)).to_track_quat('-Z', 'Y').to_euler(); k.data.lens = f; k.data.dof.focus_distance = max(1, (V((h[0], -.35, h[2])) - V(p)).length)
def sahne(c):      # -> kare(t) fonksiyonu
    i, sure = c['id'], c['n'] / 12; bas = {r['ad']: r['bas'] for r in c['r']}; bit = {r['ad']: r['bas'] + r['sure'] for r in c['r']}; K = DK.kamera((0, -7, 2.2), (0, 0, 2), 54)
    if i in ('c01', 'c03', 'c05', 'c08', 'c10', 'p1', 'p3', 'p4', 'p5'):
        DK.sokak(); DK.isik(); R = DK.rifat((0, .05, 0), 0); el = R['el'][1]; A = anahtar((0, -.10, -.16), 1.05, ALTIN(), el, (0, .1, 0)); B = [anahtar((x, -.72 - .04 * (j % 2), 1.0), .62, (ALTIN(), GUM())[j % 2], None, (PI / 2, 0, PI / 2 + .25 * (j - 1.5))) for j, x in enumerate((-.52, -.28, .72, .98))]
        def gizle(L, h):
            for o in L:
                for q in o.children_recursive: q.hide_render = h
        gizle(B, i not in ('c10', 'p3', 'p4')); gizle([A], i not in ('c01', 'c03', 'c05', 'c08')); gizle([DK.TABELA], i not in ('c01', 'c10', 'p1'))
        if i == 'c01':
            def f(t): k = yy(t / .5); oyna(R, c, 'rifat', t, by=.05, eg=(0, -.06 + .05 * yy((t - 1.2) / .6), 0), kas=(.05, .03), kol=(SOL, ara(SAG, KALDIR, k))); kam(K, (.1, -5.7 + .35 * t / sure, 2.0), (.05, 0, 1.80), 60)
        elif i == 'c03':
            def f(t): k = yy((t - .1) / .4); oyna(R, c, 'rifat', t, kas=(.02, .05), eg=(.02, .07 * k, 0), bx=.05, kol=(SOL, ara(KALDIR, COK, .35 * k))); kam(K, (.12, -5.1, 1.98), (.05, 0, 1.86), 62)
        elif i == 'c05':
            def f(t): k = yy((t - .15) / .8); s = yy((t - (bit['R3'] - 1.2)) / .8); oyna(R, c, 'rifat', t, sus='duz' if t < bas['R3'] else 'uzgun', konusma_kapa='duz', bx=-.05 - .22 * s, by=-.05 - .30 * s, kas=(.15 + .28 * s, .01), eg=(.05 + .12 * s, 0, -.12 * s), kol=(SOL, ara(KALDIR, DUS, k)), goz=1 - .12 * s); kam(K, (.05, -4.9 + .45 * t / sure, 1.98), (.0, 0, 1.84), 64)
        elif i == 'c08':
            def f(t):
                y = bas['R4'] + .55; h = .18 * sin((t - bas['R4']) * 13) * (bas['R4'] < t < y); s = yy((t - bit['R4'] + .8) / .6); a = .55 * sin((t - y) * 7) * yy((t - y) / .3) * (1 - yy((t - bit['R4'] + .9) / .4)); kl = ((.62, -.3, 1.05), (.36, -.72, 1.24), (-1.55, a, -.1)); oyna(R, c, 'rifat', t, sus='tebes', eg=(.03 + .05 * s, 0, h), kas=(.10 + .22 * s, .02), by=-.10 * (y < t) - .08 * s, kol=(SOL, ara(DUS, kl, yy((t - bas['R4']) / .5) * (1 - .8 * s)))); kam(K, (.05, -5.1 + .3 * t / sure, 1.98), (0, 0, 1.82), 62)
        elif i == 'c10':
            W = bos((0, -.10, -.14), el, (0, 0, 0)); kutu((0, 0, 0), (.36, .09, .26), mat('#6a3a26', 'kumas'), W, yv=.04); top((0, -.05, .06), .025, mat('#ffd24a', 'metal'), W)
            def f(t): oyna(R, c, 'rifat', t, bx=.10, by=-.22 * (1 - yy((t - .3) / .3)), eg=(.10 * (1 - yy((t - .3) / .3)), .05, 0), kas=(.05, .04), kol=(SOL, ara(DUS, UZAT, yy(t / .5)))); kam(K, (.1, -5.7, 2.15), (.05, 0, 1.72), 60)
        elif i == 'p1':
            gizle(B, False)
            for b in B: b.parent = bos((0, 0, 0))
            G = [b.parent for b in B]
            def f(t):
                k = yy(t / .45); v = bas['R6'] - .12; w = yy((t - v + .3) / .2) - yy((t - v) / .1); hz = .02 * sin(t * 40) * max(0, 1 - abs(t - v - .1) * 5); yu = ((.68, -.2, 1.15), (.40, -.62, 1.62), (-1.6, 0, -.2)); z = lambda q: ara(ara(DUS, yu, yy((t - .1) / .3)), DUS, yy((t - v + .06) / .12)); kk = z(0)
                for g in G: g.location.z = .9 * (1 - yy((t - v + .10) / .14)) if t > v - .12 else 9
                oyna(R, c, 'rifat', t, sus='duz', konusma_kapa='duz', dx=1.5 * (1 - k), dz=.05 * abs(sin(t * 14)) * (1 - k), eg=(-.05 + .10 * yy((t - v) / .1) - .06 * yy((t - v - .2) / .3), .06 * sin(t * 6), 0), kas=(-.20, -.01), kol=(AYNA(kk), kk)); kam(K, (.05, -6.0, 2.05 + hz), (0, 0, 1.76 + hz), 58)
        elif i == 'p3':
            def f(t): s = yy((t - bas['R7'] - .5) / .7); g = yy((t - bit['R7'] + .5) / .5); oyna(R, c, 'rifat', t, sus='duz' if t < bas['R7'] else 'gul', konusma_kapa='tebes', bx=.22 * s * (1 - g), by=.10 * s * (1 - g), eg=(.02, .10 * s * (1 - g), -.10 * s * (1 - g)), kas=(-.10 + .38 * s, .02 + .03 * s), kol=(SOL, ara(DUS, KALDIR, 0))); kam(K, (.05, -5.0 + .4 * t / sure, 2.0), (0, 0, 1.85), 63)
        elif i == 'p4':
            def f(t): g = yy((t - bit['R8'] + .1) / .4); oyna(R, c, 'rifat', t, sus='gul', konusma_kapa='tebes', yas=t > .25, kas=(.34, .05), by=.04, eg=(-.02 - .03 * g, .05 * g, 0), kol=(SOL, ara(DUS, GOVDE, yy((t - .1) / .5))), kirp=t > bit['R8'] + .25); kam(K, (.04, -4.45 + .45 * t / sure, 2.0), (0, 0, 1.92), 66)
        else:
            Q = [cocuk(j, (x, y, z), 0) for j, (x, y, z) in enumerate(((-.52, 2.72, 1.02), (-.70, 2.30, .02), (.58, 2.72, .98), (.66, 2.30, -.04)))]; [setattr(q['kok'], 'scale', (.86,) * 3) for q in Q]; kk = [anahtar((0, -.10, -.16), .95, ALTIN(), q['el'][1], (0, .1, 0)) for q in Q]
            def f(t):
                for j, q in enumerate(Q): oyna(q, c, 'c%d' % j, t + j * .7, sus=('gul', 'kahkaha', 'kahkaha', 'gul')[j], kas=(.15, .03), dz=.04 * abs(sin(t * 5 + j)), eg=(0, .08 * sin(t * 4 + j * 1.7), 0), kol=(((-.58, -.05, .95), (-.42, -.12, .72), (0, 0, 0)), ((.68, -.15, 1.15), (.60 + .12 * sin(t * 9 + j), -.40, 1.72), (-2.9, .35 * sin(t * 9 + j), .2))))
                k = yy((t - .1) / .6); poz(R, yon=PI, dz=-1.42, dy=-.9, eg=(0, .10 * k * sin(t * 3), 0), kol=(SOL, ara(SAG, COK, k))); kam(K, (.0, -6.6 + .3 * t / sure, 2.5), (.05, 1.5, 1.92), 64)
        return f
    if i[0] == 'c' or i in ('p2', 's1'):
        DK.dukkan(); DK.isik(); N = DK.nazli((-.68, .05, 0), .10); T = None if i in ('c02', 'c09', 'p2') else DK.tolga((.70, .15, 0), -.12)
        if i == 'c02':
            def f(t): k = yy((t - bas['N1'] - .75) / .35); oyna(N, c, 'nazli', t, sus='o' if t < bas['N1'] else 'tebes', dx=.62, yon=0, bx=.05, by=-.18 * (1 - k), goz=1.06, eg=(.06 * (1 - k), .10 * k, 0), kas=(.10, .04 + .03 * k), kol=(SOL, ara(SAG, ((.62, -.25, 1.08), (.50, -.58, 1.30), (-2.4, 0, .4)), k))); kam(K, (0, -5.3, 2.2), (0, 0, 1.92), 60)
        elif i == 'p2':
            def f(t): oyna(N, c, 'nazli', t, sus='tebes', dx=.62, yon=0, eg=(.02, .12 * yy(t / .5), 0), kas=(.22, .03), by=.03); kam(K, (0, -5.0 + .2 * t / sure, 2.2), (0, 0, 1.95), 62)
        elif i == 'c04':
            def f(t): k = yy((t - .05) / .3); z = 1 + .0; oyna(T, c, 'tolga', t, sus='o', dz=-1.7 * (1 - k) + .08 * sin(k * PI), goz=1.1, bx=-.02, eg=(0, .08, 0)); oyna(N, c, 'nazli', t, sus='tebes' if t < .3 else 'duz', bx=.42 * yy((t - .25) / .2), eg=(0, 0, .20 * yy((t - .25) / .25)), kas=(.05, .03)); kam(K, (0, -7.0, 2.3), (0, 0, 1.98), 56)
        elif i == 'c06':
            def f(t): a = yy((t - .35) / .2); b = yy((t - .75) / .2); oyna(N, c, 'nazli', t, sus='duz', bx=.05 + .42 * a, eg=(.04, 0, .16 * a), kas=(.34, .01), kirp=1.3 < t < 1.45); oyna(T, c, 'tolga', t, sus='duz', bx=-.05 - .42 * b, eg=(.04, 0, -.16 * b), kas=(.3, -.02), kirp=False); kam(K, (0, -6.6 + .35 * t / sure, 2.3), (0, 0, 2.0), 57)
        elif i == 'c07':
            def f(t): oyna(T, c, 'tolga', t, sus='tebes', bx=-.05, by=.05, eg=(0, -.10, -.03), kas=(.25, 0), kol=(SOL, ara(SAG, ((.68, -.2, 1.1), (.66, -.44, 1.42), (-2.6, .3, .3)), yy(t / .35)))); oyna(N, c, 'nazli', t, sus='duz', bx=.30 * (1 - yy((t - 1.0) / .2)), eg=(.02, 0, .10), kas=(.3, .02)); kam(K, (.25, -6.0, 2.25), (.25, 0, 1.98), 58)
        elif i == 'c09':
            KY = [anahtar((x, -.74, 1.0), .72, (ALTIN(), GUM(), mat('#d98a4c', 'metal'), ALTIN())[j], None, (PI / 2, 0, .15 * (j - 1.5))) for j, x in enumerate((-.60, -.20, .20, .60))]
            def f(t):
                for j, a in enumerate(KY): k = yy((t - .12 - j * .30) / .16); a.location = ((-.60 + .4 * j) * k + .9 * (1 - k), -.62 - .35 * (1 - k), 1.005 + .25 * sin(k * PI) + (0 if k > 0 else -3)); a.rotation_euler = (PI / 2, 0, .15 * (j - 1.5) + 2 * (1 - k))
                k = min(3.99, max(0, (t - .12) / .30)); j = int(k); fr = yy((k - j) * 1.9); hx = -.60 + .4 * j; h = lambda x, y, z: ((.62 + .2 * x, -.25, 1.12), (x, y, z), (-1.3, 0, -.2)); son = yy((t - 1.35) / .3); oyna(N, c, 'nazli', t, sus='tebes', dx=.68, yon=0, by=-.32, eg=(.16, 0, 0), kas=(.15, .02), kol=(SOL, ara(h(hx + .10 + .25 * (1 - fr), -.72, 1.13 + .2 * (1 - fr)), SAG, son))); kam(K, (0, -4.9, 3.2), (0, -.35, 1.42), 48)
        elif i == 'c11':
            def f(t):
                q = yy((t - bas['T3'] + .15) / .2); n3 = yy((t - bas['N3'] + .05) / .15); oyna(N, c, 'nazli', t, sus='tebes' if t < bas['T3'] else 'gul', bx=.40 * n3 - .02, by=.03, eg=(0, .06 - .10 * n3, .16 * n3), kas=(.08, .05), **(dict(kirp=True) if bit['N3'] + .12 < t < bit['N3'] + .5 else {})); oyna(T, c, 'tolga', t, sus='tebes' if t < bas['T3'] else ('o' if t < bas['N3'] else 'duz'), goz=1 + .12 * q, bx=-.08 - .34 * q, eg=(0, .06 * q, -.18 * q)); kam(K, (0, -6.7 + .3 * t / sure, 2.3), (0, 0, 1.98), 56)
        else:      # s1
            def f(t):
                a, b2, k = bas['T4'], bas['T5'], yy((t - bit['N7'] + .25) / .75); siler = yy((t - .1) / .2) - yy((t - .55) / .2); sap = yy((t - bit['T4']) / .2) - yy((t - bas['N6'] - .5) / .25); cep = yy((t - b2 + .2) / .25)
                kl = ara(ara(SAG, ((.62, -.35, 1.25), (.16, -.62, 1.62), (-2.7, 0, -.5)), siler), ((.64, -.25, 1.06), (.44, -.62, 1.22), (-2.75, 0, .12)), max(sap * .3, cep)); oyna(T, c, 'tolga', t, sus='tebes' if t < b2 else 'gul', yas=t < bit['T4'] + .3, kas=(.3, 0), bx=-.25 * yy((t - a) / .3), eg=(.06 * siler, .05 * sin(t * 5) * siler, -.10), kol=(SOL, kl), dx=2.6 * k, dz=.10 * abs(sin(t * 13)) * (k > 0) * (k < 1), yon=-.12 + 1.0 * yy((t - bit['N7'] + .35) / .2)); Y.location.z = 0 if cep > .5 and k < 1 else -20
                oyna(N, c, 'nazli', t, sus='gul', yas=t > bas['N6'] - .3, bx=.36, eg=(0, .05, .18), kas=(.24, .04), **(dict(kirp=True) if t > bit['N7'] + .5 else {})); kam(K, (.12, -6.7 + .35 * t / sure, 2.3), (.12, 0, 1.98), 55)
            Yk = anahtar((0, -.10, -.16), .75, ALTIN(), T['el'][1], (0, .1, 0)); Y = bos((0, 0, 0), T['el'][1]); Yk.parent = Y
        return f
    if i[0] == 'g':
        DK.dukkan(); isik_gece(); N = DK.nazli((0, .05, 0), 0) if i == 'g1' else None; RK = ('#ffe9c4', '#f6c9b8', '#cfe3c8', '#c9d8f0')
        if i == 'g1':
            Z = [zarf((-.95 + .10 * j, -.55, 1.0 + .045 * j), RK[j], None, (0, 0, .2 - .1 * j)) for j in range(3)]; kutu((.02, -.80, .995), (.62, .40, .012), mat('#fffdf2', 'kumas'), d=(0, 0, .05)); KL = bos((0, -.07, -.12), N['el'][1], (.5, -.2, 0)); silindir((0, 0, -.02), .022, .42, mat('#e0a43a', 'kil', .4), KL); silindir((0, 0, -.26), .022, .07, mat('#3a2a22', 'kil', .4), KL, r2=.03); [anahtar((.85 + .11 * j, -.72, 1.0), .42, ALTIN(), None, (PI / 2, 0, .1 * j)) for j in range(4)]
            for j in range(4): kutu((.02, -.68 - .06 * j, 1.003), (.44 - .1 * (j == 3), .012, .004), mat('#5a5a7a', 'kil'), d=(0, 0, .05), yv=.001)
            def f(t): x = .10 + .16 * ((t * .8) % 1); oyna(N, c, 'nn', t, sus='tebes', by=-.36, bx=.05, eg=(.17, .03 * sin(t * 1.1), 0), kas=(.24, .03), goz=.92, kol=(SOL, ((.60, -.30, 1.08), (x + .10, -.74 + .012 * sin(t * 26), 1.20), (-1.2, 0, -.35)))); kam(K, (.1 - .2 * t / sure, -5.4 + .5 * t / sure, 2.75), (0, -.1, 1.66), 56)
        else:
            kutu((0, -.8, .965), (6, 5, .05), mat('#9a6238', 'ahsap')); Z = [zarf(((-.36, .36)[j % 2], (-.42, -1.02)[j // 2], 1.0), RK[j], None, (0, 0, (.08, -.06, -.05, .07)[j])) for j in range(4)]; KY = [anahtar((z.location.x, z.location.y + .10, 1.07), .52, ALTIN(), None, (PI / 2, 0, .5 - .3 * j)) for j, z in enumerate(Z)]
            def f(t):
                for j, a in enumerate(KY): k = yy((t - .1 - j * .28) / .22); a.location.z = 1.055 + .9 * (1 - k) if k > 0 else -5; a.rotation_euler[2] = .5 - .3 * j + 1.6 * (1 - k)
                kam(K, (0, -2.35 + .15 * t / sure, 4.1), (0, -.78, 1.0), 45)
        return f
    if i[0] == 'e':
        j = int(i[1]) - 1; X = (ofis, kamyon, mutfak, karsehir)[j](); [lambda: isik_oda('#ffd9a8', '#7fa0ff', '#5a6a9a', .75), lambda: isik_oda('#ffb27a', '#7f9fff', '#6a6a90', .8), lambda: isik_oda('#ffe0b0', '#ffd0c0', '#d8c0a0', 1), lambda: isik_oda('#a8c4ff', '#ffc890', '#5a70b0', .62)][j](); R = cocuk(j, (0, .05, 0)); el = R['el'][1]; Zf = zarf((0, -.14, -.12), ('#ffe9c4', '#f6c9b8', '#cfe3c8', '#c9d8f0')[j], R['el'][0], (0, 0, 0), .78); Zf.rotation_euler = (.1, 0, .3); A = anahtar((0, -.10, -.16), .85, ALTIN(), el, (0, .1, 0)); TUT = ((-.62, -.28, 1.05), (-.22, -.66, 1.26), (-1.0, 0, .35)); AL = ((.60, -.30, 1.10), (.16, -.68, 1.36), (-1.3, 0, -.3)); YUK = ((.70, -.24, 1.08), (.62, -.60, 1.26), (-2.75, 0, .12))
        def f(t):
            k = yy((t - .55) / .45); s = yy((t - 1.25) / .4)
            for q in A.children_recursive: q.hide_render = t < .62
            y = (dict(sus='uzgun', kas=(.42, .02)), dict(sus='tebes', kas=(.36, 0)), dict(sus='gul', kas=(.36, .05)), dict(sus='gul', kas=(.34, .04)))[j]; son = {}
            if t < 1.2: y = dict(sus='duz' if t < .7 else 'o', kas=(.12, .03 * k))
            if j == 1 and t > 1.75 or j == 2 and t > 2.0: son = dict(kirp=True)
            oyna(R, c, 'x', t + 1.2, yas=t > 1.35, by=-.32 * (1 - k * .8) + (.35 * s if j == 3 and t > 1.7 else 0), bx=.05 + .20 * k * (1 - .3 * s), goz=1 + .08 * k * (1 - s), eg=(.12 * (1 - k) + .03 * s - (.12 * yy((t - 1.7) / .4) if j == 3 else 0), .08 * s, 0), kol=(TUT, ara(SAG, AL, yy(t / .35)) if t < .55 else ara(AL, YUK, k)), **y, **son)
            if j == 1: X.rotation_euler = (0, .16 * sin(t * 4), 0)
            if j == 2:
                for n, o in enumerate(X): u = (t * .45 + n / 5) % 1; o.location = (1.12 + .10 * sin(u * 7 + n), -.4, 1.5 + u * 1.1); o.scale = (.06 + .16 * u,) * 3; o.hide_render = u > .85
            if j == 3:
                for o, x, yq, z, v in X: o.location = (x + .15 * sin(t * 1.5 + z * 3), yq, 4.6 - (z + t * v) % 4.4)
            kam(K, (.1 - .2 * (j % 2) * t / sure, -5.5 + .5 * t / sure, 2.2), (0, 0, 1.86), 58)
        return f
    # s2: tezgâhta tek anahtar
    DK.dukkan(); isik_gece(); l = D.lights.new('g', 'SPOT'); l.energy = 420; l.color = (1, .82, .5); l.spot_size = .5; l.spot_blend = .8; o = D.objects.new('g', l); C.collection.objects.link(o); o.location = (-1.6, -1.6, 4.2); o.rotation_euler = (V((0, -.72, 1)) - o.location).to_track_quat('-Z', 'Y').to_euler(); kutu((0, -.8, .965), (6, 5, .05), mat('#9a6238', 'ahsap')); A = anahtar((-.10, -.55, 1.02), 1.0, ALTIN(), None, (PI / 2, 0, .35))
    def f(t): kam(K, (.25 - .25 * t / sure, -2.75 + .22 * t / sure, 3.0), (.0, -.86, 1.0), 48)
    return f
if __name__ == '__main__':
    import time; cik, ad = sys.argv[1], sys.argv[2]; P = json.load(open(KOK + '/plan.json')); c = next(c for c in P['cekim'] if c['id'] == ad); a = int(sys.argv[3]) if len(sys.argv) > 3 else 0; b = int(sys.argv[4]) if len(sys.argv) > 4 else c['n']; orn = int(sys.argv[5]) if len(sys.argv) > 5 else 20; olc = int(sys.argv[6]) if len(sys.argv) > 6 else 67; ad_ = int(sys.argv[7]) if len(sys.argv) > 7 else 1
    os.makedirs(cik, exist_ok=True); T = time.time(); sifirla(); f = sahne(c); C.scene.render.use_persistent_data = True; print('KUR', ad, round(time.time() - T, 1), flush=True)
    for n in range(a, min(b, c['n']), ad_): T = time.time(); f(n / 12); DK.ciz(f'{cik}/{ad}_{n:03d}.png', orn, olc); print('KARE', ad, n, round(time.time() - T, 1), flush=True)
