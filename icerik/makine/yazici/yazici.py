"""Makinenin İçinde 24 · Mürekkep püskürtmeli yazıcı (ısıtıcılı kafa). Kaynak: imaging.org / E. Hanson, HP Labs 'How an ink jet printer works' (≈1 mikrosaniye akım, incecik katman patlayarak kaynar, kabarcık yaklaşık bin kat büyür, yüzey gerilimi deliği yeniden doldurur; delik ≈10 µm = saç telinin ≈1/10'u; damla 1–5 pikolitre; kafa kâğıttan ≈1 mm yukarıda; yazıcı kapalıyken kapak delikleri örter), TechRadar 23.11.2009 (bir 10×15 fotoğrafta ≈35 milyon damla), Canon IP history (havya + şırınga iğnesi, temel patent Ekim 1977), Optica: Ichiro Endo. Ölçüler temsilî, hareket çok yavaşlatılmıştır. Kesit x-z düzleminde, kamera -y."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ortak3b import *
import ortak3b as O
from gunluk3b import *
from yuzey import *
from yardim3b import *
q0 = Q(0, ('yazıcı', 'içinde'), 0 if Q(0, 'bu', 0, 0) < .1 else 1, .5); q1 = Q(1, ('kafası', 'hayır'), 0, .4); q4 = Q(4, ('ısıtıcı', 'çok'), 0, .1); q4b = Q(4, ('kaynar',), 0, .7); q5 = Q(5, ('kabarcık',), 0, .05); q5b = Q(5, ('fırla',), 0, .8); q6 = Q(6, ('söner', 'kaybolur'), 0, .2); q6b = Q(6, ('mürekkep',), 0, .5); q6c = Q(6, ('delik', 'sıra'), 0, .8)
QR = [Q(8, a, 0, v) for a, v in (('mavi', .35), ('pembe', .42), ('sarı', .48), ('siyah', .55))]; q8 = Q(8, 'gözün', 0, .75); q9 = Q(9, ('bu',), 0, .5); q10 = Q(10, ('menüden', 'yazıcının'), 0, .7); q11 = Q(11, ('düğmesinden', 'önce'), 0, .4)
def ham(t):
    """set 0 oda · 1 kafa kesiti · 2 kartuş · 3 yazıcının içi · 4 renk noktaları · 5 saç ve delik · 6 havya ve iğne · 7 çizgili çıktı | p: damla döngüsü 0-1 · g: kafa geçişi sayısı · ck: fotoğrafın çıkışı · fis: fiş · park: kafanın parkı · tem: temizlik"""
    i, u, s = seg(t); d = dict(i=i, u=u, s=s, set=1, p=0., g=0., ck=1., fis=0., park=0., tem=0., n=0., ter=0., uz=0., sars=0., uc=-1.)
    if i == 0: d.update(set=0, ck=sm(-.12, .5, u))
    elif i == 1: d.update(set=3, g=4.29 + .26 * u)
    elif i == 2: d.update(set=2)
    elif i == 4: d.update(p=ara_(u, q4 - .02, 0., q4 + .10, .07, q4b - .05, .09, 1., .22))
    elif i == 5: d.update(p=ara_(u, 0., .22, q5b - .08, .36, q5b + .04, .46, 1., .465), uc=cl((u - q5b - .02) / max(.05, .97 - q5b)))
    elif i == 6: d.update(p=ara_(u, 0., .46, q6 - .06, .47, q6 + .10, .60, q6b - .05, .66, q6c - .02, .97, q6c + .05, 1.) if u < q6c + .06 else ((s - (q6c + .06) * D[6]) / 1.5) % 1., uc=1. if u < q6c + .06 else -1.)
    elif i == 7: d.update(set=3, g=1 + s / .62)
    elif i == 8: d.update(set=4, uz=sm(q8 - .04, .97, u))
    elif i == 9: d.update(set=5 if u < q9 - .01 else 6, ter=(s - q9 * D[9]))
    elif i == 10: d.update(set=7, tem=sm(q10 + .04, .96, u))
    elif i == 11:
        if u < q11 - .02: d.update(set=0, fis=sm(.10, q11 - .10, u))
        else: d.update(set=3, g=9., park=sm(q11, q11 + (1 - q11) * .75, u))
    elif i == 12: d.update(p=(s / 1.5) % 1.)
    return d
S = [ham(f / FPS) for f in range(NF)]
# ---- fotoğraf ---- (kendi çizimimiz: gün batımı, dağ, deniz, balon)
def foto(W=360, H=480):
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); u, v = x / W, 1 - y / H; c = np.zeros((H, W, 3), np.float32)
    def kar(a, b, q): return np.array(a)[None, None] * (1 - q[..., None]) + np.array(b)[None, None] * q[..., None]
    c = kar((1, .55, .18), (.16, .36, .86), np.clip((v - .38) / .58, 0, 1) ** .8); r = np.hypot((u - .68) * .75, v - .52); c = np.where((r < .085)[..., None], np.array([1, .93, .35]), c + np.array([.35, .22, 0]) * np.exp(-r * 9)[..., None])
    d1 = .47 + .13 * np.abs(np.sin(u * 7 + .6)) * (1 - .4 * u) + .02 * np.sin(u * 41); c[v < d1] = (.36, .24, .55); d2 = .40 + .10 * np.abs(np.sin(u * 5 + 2.2)) + .012 * np.sin(u * 60); c[v < d2] = (.12, .36, .40)
    m = v < .36; dal = .5 + .5 * np.sin(v * 330 + 3 * np.sin(u * 14)); dz = kar((.02, .22, .52), (.10, .62, .78), np.clip(v / .36, 0, 1)); dz += (np.exp(-((u - .68) / .07) ** 2) * dal * .8)[..., None] * np.array([1, .7, .2]); c[m] = dz[m]; k = v < .10 + .05 * np.sin(u * 4 + 1); c[k] = (.10, .46, .16)
    bx, by = .30, .76; rb = np.hypot((u - bx) * .75, (v - by) * (1 + .25 * (v < by))); b = rb < .105; dl = (np.floor((u - bx) / .047 + 20) % 2)[..., None]; c[b] = (dl * np.array([.92, .08, .10]) + (1 - dl) * np.array([1, .85, .12]))[b]; s_ = (np.abs(u - bx) < .03) & (np.abs(v - by + .155) < .018); c[s_] = (.35, .18, .07)
    for a in (-.028, .028): c[(np.abs(u - bx - a) < .004) & (v < by - .08) & (v > by - .14)] = (.2, .1, .05)
    return np.clip(c, 0, 1)
FT = foto(); FIM = bpy.data.images.new('foto', FT.shape[1], FT.shape[0]); _p = np.ones((*FT.shape[:2], 4), np.float32); _p[..., :3] = FT[::-1]; FIM.pixels.foreach_set(_p.ravel()); FIM.update(); FIM.pack()
def fotomat(ad):
    """kâğıt: baskı maskesi. Düğmeler: y0 (basılmış sınır, v), y1 (şu anki şeridin sonu), xk (kafanın yeri, u), yon, cz (beyaz çizgi 0-1)"""
    m, b = mat(ad, (.95, .95, .93), 0, .38, .15); nt = m.node_tree; N = nt.nodes.new; L = nt.links.new; uv = N('ShaderNodeUVMap'); sp = N('ShaderNodeSeparateXYZ'); L(uv.outputs[0], sp.inputs[0]); im = N('ShaderNodeTexImage'); im.image = FIM; L(uv.outputs[0], im.inputs[0]); V = {}
    def de(ad, x): n = N('ShaderNodeValue'); n.outputs[0].default_value = x; V[ad] = n.outputs[0]; return n.outputs[0]
    def mt(op, a, b_=None):
        n = N('ShaderNodeMath'); n.operation = op; L(a, n.inputs[0]) if not isinstance(a, (int, float)) else setattr(n.inputs[0], 'default_value', a)
        if b_ is not None: L(b_, n.inputs[1]) if not isinstance(b_, (int, float)) else setattr(n.inputs[1], 'default_value', b_)
        return n.outputs[0]
    bas = mt('LESS_THAN', sp.outputs[1], de('y0', 1.)); ser = mt('LESS_THAN', sp.outputs[1], de('y1', 1.)); yn = mt('GREATER_THAN', mt('MULTIPLY', mt('SUBTRACT', de('xk', 0.), sp.outputs[0]), de('yon', 1.)), 0.); ms = mt('MAXIMUM', bas, mt('MULTIPLY', ser, yn))
    kr = mt('MULTIPLY', mt('GREATER_THAN', mt('MULTIPLY', mt('SUBTRACT', sp.outputs[0], .05), mt('SUBTRACT', .95, sp.outputs[0])), 0.), mt('GREATER_THAN', mt('MULTIPLY', mt('SUBTRACT', sp.outputs[1], .04), mt('SUBTRACT', .96, sp.outputs[1])), 0.))
    dl = mt('LESS_THAN', mt('FRACT', mt('MULTIPLY', sp.outputs[1], 11.)), .24); al = mt('LESS_THAN', sp.outputs[1], de('cz', 0.)); ms = mt('MULTIPLY', mt('MULTIPLY', ms, kr), mt('SUBTRACT', 1., mt('MULTIPLY', dl, al)))
    mx = N('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs[6].default_value = (.93, .93, .91, 1); L(ms, mx.inputs[0]); L(im.outputs[0], mx.inputs[7]); L(mx.outputs[2], b.inputs['Base Color']); return m, V
def kagit_(ad, w, h, m, g, kiv=0.):
    """x-y düzleminde, ön kenarı y=0 olan kâğıt; uv: u=x, v=y"""
    n = 14; V = [(x, h * k / n, z) for z in (0, -.12) for k in range(n + 1) for x in (-w / 2, w / 2)]; F = [(2 * k, 2 * k + 1, 2 * k + 3, 2 * k + 2) for k in range(n)]; M = 2 * (n + 1); F += [(M + 2 * k, M + 2 * k + 2, M + 2 * k + 3, M + 2 * k + 1) for k in range(n)]
    o = nesne(ad, V, F, [m], None, True); l = o.data.uv_layers.new(name='uv')
    for p in o.data.loops: v = o.data.vertices[p.vertex_index].co; l.data[p.index].uv = (v.x / w + .5, v.y / h)
    return ekle(o, g)
SIL = mat('sil', (.22, .27, .36), .15, .36, .3)[0]; PLK = mat('plk', (.86, .58, .16), 1, .26)[0]; TVN = mat('tvn', (.13, .15, .19), .2, .4, .2)[0]; KGT = mat('kgt', (.93, .93, .90), 0, .55, bump=.12, bs=2.5)[0]; ISM = [mat(f'ism{k}', (.75, .22, .05), .3, .35)[0] for k in range(3)]
MRK, MB = mat('mrk', (.01, .16, .62), 0, .42, .1, .35, (.01, .20, .85)); MR2 = mat('mr2', (.015, .24, .80), 0, .10, .8, .25, (.01, .25, .9))[0]; AKT = mat('akt', (.45, .78, 1), 0, .3, 0, .9)[0]; KBR, KB_ = mat('kbr', (.82, .95, 1), 0, .08, .8, .35); KB_.inputs['Alpha'].default_value = .62; LEK = mat('lek', (.01, .14, .58), 0, .25, .3, .15)[0]
CY = mat('cy', (.0, .50, .86), 0, .36, .3)[0]; MG = mat('mg', (.90, .03, .38), 0, .36, .3)[0]; YL = mat('yl', (1, .78, .0), 0, .36, .3)[0]; KK = mat('kk', (.02, .02, .025), 0, .36, .3)[0]; RNK = [CY, MG, YL, KK]; GVD = mat('gvd', (.16, .18, .22), 0, .36, .35)[0]; GVA = mat('gva', (.80, .82, .85), 0, .34, .4)[0]; TAVA = mat('tava', (.06, .065, .08), 0, .5, .2)[0]; SACT = mat('sact', (.22, .10, .05), 0, .45, .4, bump=.5, bs=1.6, aniso=(1, 1, .2))[0]; SIY = mat('siy', (.02, .02, .025), 0, .5)[0]; BYZ = mat('byz', (.94, .94, .90), 0, .4)[0]; YSL = mat('ysl', (.05, .75, .25), 0, .4, .2, .7)[0]
AHS = mat('ahs', (.62, .36, .15), 0, .5, .2, bump=.12, bs=1.2, var=.1, aniso=(.3, 3, 3))[0]; DUVR = mat('duvr', (.50, .62, .66), 0, .8, bump=.05, bs=2)[0]; PARK_ = mat('park', (.42, .25, .12), 0, .4, .3, bump=.08, bs=3, var=.1)[0]; GOM = mat('gomlek', (.08, .34, .62), 0, .75, bump=.3, bs=4)[0]; KRM2 = mat('krm2', (.80, .07, .05), 0, .5, .2)[0]; TRK2 = mat('trk2', (.05, .48, .46), 0, .5, .3)[0]; SCK = mat('sck', (1, .25, .02), .4, .3, 0, 2.2)[0]; SAPM = mat('sapm', (.95, .48, .04), 0, .4, .5)[0]; CMS = cam_malz('cms', (.8, .93, 1), .22)
# ---- KAFA KESİTİ (set 1) ----
K = 'ks'; ZP, ZK, ZT, ZI = 22., 28., 42., 41.2; AR = 36.; XC = [0., -AR, AR]
kutu('kg', (-90, -14, 0), (90, 26, 2.4), KGT, K, .2); kutu('ink', (-70, .7, ZK - .2), (70, 9, 84), MRK, K, 0); kutu('dep', (-74, 9, 20), (74, 11, 100), TVN, K, .3); kutu('dep2', (-74, 0, 84), (74, 9, 90), TVN, K, .5)
for x in XC:
    for sg in (1, -1): ekst('pl', [(x + sg * 2.5, ZP), (x + sg * 18.05, ZP), (x + sg * 18.05, ZK), (x + sg * 5.4, ZK)], 0, 9, PLK, K, .12)
    kutu('tv', (x - 7.5, 0, ZT), (x + 7.5, 9, ZT + 5.5), TVN, K, .5)
for x in (-54, -18, 18, 54): ekst('dv', [(x - 5, ZK), (x + 5, ZK), (x + 5, 46), (x + 3, 50), (x - 3, 50), (x - 5, 46)], 0, 9, SIL, K, .25)
IS3 = [kutu('is', (x - 5.6, -.25, ZI), (x + 5.6, 8.5, ZT + .1), ISM[k], K, .15) for k, x in enumerate(XC)]; [kutu('iy', (x - 6.9, -.12, ZI + .1), (x - 5.5, 8, ZT + 1.6), PLK, K, .1) for x in XC]; [kutu('iy', (x + 5.5, -.12, ZI + .1), (x + 6.9, 8, ZT + 1.6), PLK, K, .1) for x in XC]
def yarikure(ad, m, g):
    n, h = 48, 12; V = [(math.cos(2 * PI * k / n) * math.cos(j * PI / 2 / h), math.sin(2 * PI * k / n) * math.cos(j * PI / 2 / h), -math.sin(j * PI / 2 / h)) for j in range(h) for k in range(n)] + [(0, 0, -1)]
    F = [(j * n + k, (j + 1) * n + k, (j + 1) * n + (k + 1) % n, j * n + (k + 1) % n) for j in range(h - 1) for k in range(n)] + [((h - 1) * n + k, h * n, (h - 1) * n + (k + 1) % n) for k in range(n)]; return ekle(duzelt(nesne(ad, V, F, [m], None, True)), g)
KBO = [yarikure('kb', KBR, K) for _ in XC]; DML = [torna('dm', [(0, -2.5), (1.5, -2.1), (2.4, -.6), (2.1, .8), (1.0, 2.6), (.35, 4.8), (0, 6.0)], MR2, K, r=.5, n=40) for _ in XC]; UYD = [kure('uy', .55, MR2, K, 16) for _ in XC]; LKE = [torna('lk', [(0, 0), (1, 0), (.96, .05), (0, .09)], LEK, K, r=0, n=40) for _ in XC]
class Agiz:
    """delikteki mürekkep: üstten zb'ye kadar dolu koni; zb < ZP ise dışarı sarkan boncuk"""
    def __init__(s, x):
        s.x = x; n = 12; F = []
        for j in range(n - 1): F += [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2)]
        s.n = n; s.o = ekle(nesne('ag', [(0, 0, 0)] * (2 * n), F, [MRK], None, False), K); s.b = kure('agb', 1, MR2, K, 24)
    def yaz(s, zb):
        z0 = max(zb, ZP); z = np.linspace(z0, ZK + .4, s.n); r = 2.5 + (5.4 - 2.5) * np.clip((z - ZP) / (ZK - ZP), 0, 1); V = np.zeros((2 * s.n, 3)); V[::2] = np.stack([s.x - r, 0 * z + .7, z], 1); V[1::2] = np.stack([s.x + r, 0 * z + .7, z], 1); s.o.data.vertices.foreach_set('co', V.ravel()); s.o.data.update(); h = ZP - zb; s.b.hide_render = h <= .05; s.b.location = (s.x, .9, ZP + .1); s.b.scale = (2.45, 2.0, max(.05, h))
AGZ = [Agiz(x) for x in XC]; kutu('agp', (-60, 8.6, ZP), (60, 9.2, ZK), PLK, K, 0)
TN = [kure('tn', .42, AKT, K, 12) for _ in range(44)]; YL_ = [Yol3([(sg * (10.2 + e), -.1, 78), (sg * (10.2 + e), -.1, 40), (sg * (7 + e * .6), -.1, 34.5), (sg * 3, -.1, 31), (sg * .6, -.1, 28.5)]) for sg in (1, -1) for e in (-1.4, 0., 1.4)]; RN = np.random.default_rng(5).random(44)
def durum_(p):
    """döngü evresi -> (ısı, kabarcık 0-1, ağız alt sınırı, damla: yok|yükseklik, leke 0-1)"""
    isi = sm(0, .06, p) * (1 - sm(.24, .40, p)); kb = .22 * sm(.09, .18, p) + .78 * sm(.18, .38, p); kb *= 1 - sm(.47, .60, p); zb = ZP - 3.6 * sm(.2, .40, p) if p < .42 else lerp(25.6, ZP, sm(.62, .94, p)) if p > .47 else lerp(ZP - 3.6, 25.6, sm(.42, .47, p)); dz = None
    if .40 <= p < .80: dz = lerp(ZP - 3.4, 3.4, ((p - .40) / .40) ** 1.1)
    return isi, kb, zb, dz, sm(.78, .84, p)
# ---- KARTUŞ (set 2) ----
G2 = 'kr'; DSK = yuvkare(-17, 17, 20, 62, 3.5); ICK = yuvkare(-15.2, 15.2, 21.8, 60.2, 2.4); HC = 'hc'; halka2('kas', ICK, DSK, 0, 9, GVD, HC); ekst('kasa', DSK, 9, 10.4, GVD, HC, .3); ekst('kmr', [(-15.3, 21.7), (15.3, 21.7), (15.3, 52), (-15.3, 52)], .8, 9, MRK, HC, 0); kutu('kbd', (-9, 0, 62), (9, 9, 65), GVD, HC, .6); halka2('suz', yuvkare(-5.4, 5.4, 22.4, 25.6, .3, 3), yuvkare(-6.4, 6.4, 21.9, 26.4, .5, 3), -.2, 8, CELIK, HC); kutu('suz2', (-5.5, .2, 22.3), (5.5, 7, 25.7), mat('suzm', (.30, .36, .44), .6, .5, bump=.9, bs=9)[0], HC, 0)
ekst('kka', DSK, -9, 10.4, GVD, 'kpl', 1.3); kutu('kke', (-12.5, -9.5, 32), (12.5, -8.9, 56), BYZ, 'kpl', .2); DM2 = torna('kkd', [(0, -5.4), (3.4, -4.6), (5.2, -1.6), (4.4, 1.8), (2.0, 5.6), (0, 8.8)], CY, 'kpl', r=.8, n=48); DM2.scale = (1, .25, 1); DM2.location = (0, -9.6, 42.5); kutu('kbd', (-9, -7, 62), (9, 9, 65), GVD, 'kpl', .6)
kutu('chp', (-10, -5, 17.4), (10, 8, 20.2), PLK, G2, .3); [kutu('dlk', (-8.4 + 1.2 * k, -5.15, 17.2), (-7.9 + 1.2 * k, -4.6, 17.9), SIY, G2, 0) for k in range(15)]; kutu('kg2', (-60, -30, 0), (60, 30, 1.2), KGT, G2, .1); D2 = [kure('d2', .34, MR2, G2, 12) for _ in range(30)]
# ---- YAZICININ İÇİ (set 3) ---- kâğıt yüzü z=9
M3 = 'mk'; PW, PH, ZPP, ZNZ, BND = 60., 80., 9., 13.5, 80. / 14; PM3, PV3 = fotomat('pm3'); PP3 = kagit_('pp3', PW, PH, PM3, M3); kutu('tab', (-70, -34, 0), (72, 40, 6.6), TAVA, M3, .6); [kutu('kab', (x, -3, 6.5), (x + 1.2, 3.5, 8.8), GVD, M3, .2) for x in range(-34, 36, 7)]
RUL_ = [ebeveyn('RUL', silx('rl', -36, 36, 2.6, 0, TAVA, M3, n=40), *[silx('rl2', x, x + 6, 3.0, 0, KOYU, M3, n=40) for x in (-28, -10, 8, 22)], *[kutu('rl3', (x + 1, -.3, 2.8), (x + 5, .3, 3.15), BYZ, M3, .05) for x in (-28, -10, 8, 22)]) for _ in range(2)]; RUL_[0].location = (0, 11, ZPP + 3.1); RUL_[1].location = (0, -11.5, ZPP - 3.2)
silx('ray', -70, 72, 1.5, 34, KROM, M3, y=7, n=40); silx('ray2', -70, 72, 1.0, 20, KROM, M3, y=10, n=32); kutu('kay', (-70, 9, 26), (72, 10, 28.4), SIY, M3, .1); [kutu('yan', (x, -10, 0), (x + 4, 30, 52), GVD, M3, .8) for x in (-74, 72)]; kutu('ark', (-74, 30, 0), (76, 34, 58), GVD, M3, .8)
KFA = ebeveyn('KAFA', kutu('kf', (-12, -5, 16), (12, 10, 20.6), GVD, M3, .8), kutu('kfa', (-12.6, 5, 20), (12.6, 11, 38), GVD, M3, .8), *[kutu('kc', (-11.2 + 5.7 * k, -5.4, 20), (-5.9 + 5.7 * k, 5, 37), RNK[k], M3, .6) for k in range(4)], *[kutu('kce', (-10.2 + 5.7 * k, -5.7, 24), (-6.9 + 5.7 * k, -5.2, 33), BYZ, M3, .1) for k in range(4)], kutu('kn', (-10.5, -4, ZNZ), (10.5, 5, 16.2), PLK, M3, .3), *[kutu('knd', (-9.6 + .9 * k, -4.15, ZNZ - .05), (-9.25 + .9 * k, -3.8, ZNZ + .7), SIY, M3, 0) for k in range(22)]); D3 = [[kure('d3', .33, RNK[c], M3, 10) for _ in range(9)] for c in range(4)]
KPP = ebeveyn('KAPAK', kutu('kp', (-12, -6, -3), (12, 7, 0), KOYU, M3, .6), kutu('kp2', (-10.8, -5, 0), (10.8, 6, 1.3), KRM2, M3, .4)); XPK = 52.
# ---- RENK NOKTALARI (set 4) ---- düzlem y=0, hücre hücre dört renk
G4 = 'rn'; NX, NY = 72, 96; HC_ = 1.0; img = FT[::FT.shape[0] // NY, ::FT.shape[1] // NX][:NY, :NX]; img = np.clip(img, 0, 1); kk = 1 - img.max(2); cmy = (1 - img - kk[..., None]) / np.maximum(1e-3, 1 - kk)[..., None]; KN = [cmy[..., 0], cmy[..., 1], cmy[..., 2], kk * 1.0]; kutu('rk', (-NX / 2 - 3, .3, -3), (NX / 2 + 3, 1.4, NY + 3), KGT, G4, .1)
def noktalar(c, al):
    dx, dz = ((-.25, .25), (.25, .25), (-.25, -.25), (.25, -.25))[c]; V = []; F = []; rn = np.random.default_rng(20 + c)
    for r in range(NY):
        for k in range(NX):
            a = float(al[r, k]); R_ = .44 * math.sqrt(max(0, a)) * 1.02
            if R_ < .05: continue
            x, z = k - NX / 2 + .5 + dx + rn.normal(0, .02), NY - 1 - r + .5 + dz + rn.normal(0, .02); b = len(V); V += [(x + R_ * math.cos(q), .0, z + R_ * math.sin(q)) for q in np.arange(14) * PI / 7] + [(x + R_ * .8 * math.cos(q), -.07, z + R_ * .8 * math.sin(q)) for q in np.arange(14) * PI / 7]; F += [tuple(b + 14 + j for j in range(14))] + [(b + j, b + (j + 1) % 14, b + 14 + (j + 1) % 14, b + 14 + j) for j in range(14)]
    return ekle(nesne(f'nk{c}', V, F, [RNK[c]], None, False), G4)
NKT = [noktalar(c, KN[c]) for c in range(4)]; NM = (-22., 71.)    # yakın bakılan yer (balonun yanı)
# ---- SAÇ TELİ VE DELİK (set 5) ----
G5 = 'sc'; PL5 = kutu('p5', (-60, -3, 0), (60, 3, 60), PLK, G5, .3); bosalt(PL5, *[silx('b5', -6, 6, 1.25, z, SIY, None, x=x, eks='Y', n=40) for x in (-4.5, 4.5) for z in range(6, 60, 6)]); kutu('p5a', (-60, 2.6, 0), (60, 3.4, 60), SIY, G5, 0); SC = boru('sac5', egri([(-60, -15.5, 20), (-24, -15.3, 27), (0, -15, 31), (26, -15.2, 37), (62, -15.6, 41)], 40), 12.5, SACT, G5); SC.scale = (1, 1, 1)
# ---- HAVYA VE ŞIRINGA (set 6) ----
G6 = 'hv'; ZY = 34.; kutu('ms6', (-70, -30, 0), (70, 40, 3), AHS, G6, .4); SR = [silx('sr', -40, -8, 5.2, ZY, CMS, G6, n=56), silx('srm', -30, -8.3, 4.5, ZY, MRK, G6, n=48), silx('sru', -8.3, -5.5, 3.0, ZY, BYZ, G6, n=40), silx('sri', -5.5, 16, .62, ZY, KROM, G6, n=24), silx('srp', -58, -30, 1.1, ZY, BYZ, G6, n=24), silx('srk', -31, -29.4, 4.4, ZY, SIY, G6, n=40), silx('srb', -60, -58, 4.6, ZY, BYZ, G6, n=40), silx('srf', -41, -39.6, 7.4, ZY, BYZ, G6, n=40)]; [kutu('src', (-36 + 3 * k, -5.4, ZY - .8), (-35.7 + 3 * k, -5.0, ZY + (2.4 if k % 3 else 3.6)), SIY, G6, 0) for k in range(9)]; [kutu('ay6', (x, -2, 3), (x + 3, 5, ZY - 5), TAVA, G6, .5) for x in (-34, -14)]
def zx(ad, prof, m): return torna(ad, prof, m, G6, r=.15, n=40)
HV = ebeveyn('HAVYA', zx('hu', [(0, 0), (.9, 1.5), (1.3, 7), (0, 7)], SCK), zx('hg', [(0, 7), (1.9, 7), (1.9, 22), (0, 22)], KROM), zx('hh', [(0, 22), (4.0, 22), (4.2, 25), (3.2, 30), (3.6, 50), (2.4, 54), (0, 54)], SAPM), boru('hk', [(0, 0, 53), (2, 0, 62), (12, 4, 70), (30, 10, 72)], .8, SIY, G6)); D6 = [kure('d6', .55, MR2, G6, 16) for _ in range(16)]; D6B = [kure('db', .5, KBR, G6, 14) for _ in range(7)]
# ---- ODA ---- masa üstü z=20
OD = 'od'; kutu('zm', (-120, -140, -1), (120, 34, 0), PARK_, OD, 0); [kutu('zmc', (-120, y, -.02), (120, y + .3, .03), SIY, OD, 0) for y in range(-130, 32, 10)]; kutu('dv', (-120, 32, 0), (120, 34, 130), DUVR, OD, 0); kutu('sup', (-120, 31, 0), (120, 32, 4), BYZ, OD, .2); kutu('rf', (8, 22, 66), (56, 32, 68), AHS, OD, .3); [kutu('kt', (12 + 3.2 * k, 23, 68), (14.6 + 3.2 * k, 31, 80 + 2 * (k * 5 % 3)), m, OD, .2) for k, m in enumerate((KRM2, TRK2, YL, GOM, KRM2, TRK2))]; o = torna('sks', [(0, 0), (4, 0), (5, 7), (0, 7)], KRM2, OD, r=.4, n=40); o.location = (45, 27, 68); [elips(YAPR_, OD, (2, 1.4, 6), (45 + a, 27, 79 - abs(a) * .6), 20) for YAPR_ in (mat('yaprak', (.07, .40, .14), 0, .6)[0],) for a in (-4, -1.5, 1.5, 4)]
MO = 'mo'; kutu('ms', (-44, -22, 17.5), (52, 31, 20), AHS, MO, .5); [kutu('msa', (x, y, 0), (x + 3.5, y + 3.5, 17.6), AHS, MO, .3) for x in (-41, 46) for y in (-20, 26)]
kutu('yg', (-19, -2, 20.4), (25, 26, 35), GVA, MO, 2.); kutu('yu', (-18, -1, 34.4), (24, 25.4, 37.4), GVD, MO, 1.2); kutu('yag', (-13.5, -2.6, 23), (19.5, 1.0, 28.4), SIY, MO, .4); kutu('ytp', (-12, -25, 20.6), (18, -1, 21.6), GVD, MO, .5); kutu('yek', (16, -2.7, 30.4), (22.5, -1.6, 33.6), YSL, MO, .2); [silx('yd', -2.8, -1.7, .8, 32, m, MO, x=x, eks='Y', n=24) for x, m in ((11.5, CY), (13.8, KRM2))]; kutu('ybs', (-9, 15, 36), (15, 24, 56), GVD, MO, .8).rotation_euler = (0, 0, 0); kutu('yks', (-8, 14, 38), (14, 15.2, 60), KGT, MO, .1)
PM0, PV0 = fotomat('pm0'); PP0 = kagit_('pp0', 25, 33, PM0, MO); PP0.data.transform(Matrix.Translation((3, 0, 0)))
ADM, KF = adam3(MO, GOM); ADM.scale = (3.2,) * 3; ADM.location = (-32, -2, 0); ADM.rotation_euler = (0, 0, .62); KL = [kol3(MO, GOM, 1.8, 2.2) for _ in range(2)]
# fiş
PZ = (36., 31.6, 46.); kutu('prz', (PZ[0] - 5, 30.8, PZ[2] - 5), (PZ[0] + 5, 32, PZ[2] + 5), BYZ, MO, .8); silx('prd', 30.4, 31, 3.6, PZ[2], GVA, MO, x=PZ[0], eks='Y', n=48); [silx('prh', 30.2, 30.6, .55, PZ[2] + a, SIY, MO, x=PZ[0], eks='Y', n=16) for a in (-1.7, 1.7)]; FS = ebeveyn('FIS', silx('fs', -7, -.4, 3.2, 0, SIY, MO, x=0, eks='Y', n=40), silx('fs2', -9.5, -7, 1.6, 0, SIY, MO, x=0, eks='Y', n=24), *[silx('fsu', -.5, 3.2, .45, a, KROM, MO, x=0, eks='Y', n=16) for a in (-1.7, 1.7)]); KBF = boru('kbf', [(0, 0, 0)] * 30, .75, SIY, MO); ELF = kol3(MO, TEN, 1.9, 3.0)
# ---- ÇİZGİLİ ÇIKTI (set 7) ----
G7 = 'cz'; AD7, KF7 = adam3(G7, GOM); AD7.scale = (3.4,) * 3; AD7.location = (0, -8, 0); KL7 = [kol3(G7, GOM, 1.9, 2.3) for _ in range(2)]; PM7, PV7 = fotomat('pm7'); PP7 = kagit_('pp7', 24, 29, PM7, G7); PP7.rotation_euler = (PI / 2 - .10, 0, 0); PP7.location = (0, -21, 2.5); PP7.scale = (.9, .9, .9)
isik3(OD, (30, -80, 86), (0, 0, 24), 40, 48000); isik3(OD, (-46, -60, 60), (-4, 0, 26), 34, 24000, (.82, .91, 1)); isik3(K, (-24, -60, 62), (0, 0, 32), 28, 17000); isik3(K, (30, -50, 20), (0, 0, 26), 20, 6000, (.8, .9, 1)); isik3(G2, (-26, -60, 62), (0, 0, 36), 28, 15000); isik3(M3, (-20, -60, 66), (0, 0, 14), 34, 26000); isik3(M3, (40, -36, 50), (0, 0, 14), 22, 9000, (.85, .92, 1)); isik3(G4, (-30, -90, 100), (0, 0, 50), 60, 42000); isik3(G5, (-34, -60, 66), (0, 0, 30), 22, 15000); isik3(G6, (-20, -60, 70), (0, 0, 30), 30, 20000)
ortam(); yuzey_uygula(haric=('zemin', 'duvar', 'ten', 'sac', 'beyaz', 'cizgi', 'duvr', 'siy', 'byz', 'kgt', 'mrk', 'mr2', 'akt', 'kbr', 'lek', 'cy', 'mg', 'yl', 'kk', 'pm0', 'pm3', 'pm7', 'yaprak', 'sact', 'ysl', 'sck', 'ism0', 'ism1', 'ism2', 'suzm'))
ISI = [bs(m) for m in ISM]
for I_ in ISI: I_['Emission Color'].default_value = (1, .16, .01, 1)
C1 = (0, 0, 31)
KAM[:] = [(0, 0, q0 - .02, (30, -104, 66), (-9, -2, 29), (20, -90, 62), (-9, -4, 28), 46, 46, 12), (0, q0 - .02, 1, (20, -90, 62), (-9, -4, 28), (8, -52, 62), (3, -11, 22), 46, 42, 12), (1, 0, 1, (36, -62, 30), (2, 0, 17), (14, -44, 20), (2, 0, 14), 42, 40, 11), (2, 0, .42, (34, -84, 62), (0, 0, 37), (20, -80, 54), (0, 0, 37), 46, 46, 12), (2, .42, 1, (16, -82, 50), (0, 0, 37), (6, -78, 44), (0, 0, 37), 46, 46, 12),
 (3, 0, 1, (14, -168, 62), (0, 0, 44), (5, -150, 54), (0, 0, 42), 48, 48, 12), (4, 0, 1, (10, -76, 42), (0, 0, 35), (3, -58, 36), (0, 0, 35), 44, 44, 11), (5, 0, 1, (3, -58, 36), (0, 0, 33), (8, -82, 30), (0, 0, 24), 44, 44, 11), (6, 0, 1, (8, -82, 32), (0, 0, 27), (-4, -74, 40), (0, 0, 31), 44, 46, 11), (7, 0, 1, (40, -92, 78), (0, -4, 14), (14, -86, 74), (0, -8, 12), 46, 46, 12),
 (8, 0, q8 - .05, (NM[0] + 2, -18, NM[1] - 2), (NM[0], 0, NM[1]), (NM[0], -14, NM[1]), (NM[0], 0, NM[1]), 42, 42, 16), (8, q8 - .05, 1, (NM[0], -14, NM[1]), (NM[0], 0, NM[1]), (0, -142, 48), (0, 0, 46), 42, 46, 16), (9, 0, q9 - .01, (20, -118, 52), (0, -4, 30), (-10, -104, 42), (0, -4, 30), 44, 44, 13), (9, q9 - .01, 1, (26, -112, 54), (4, 0, 34), (18, -96, 44), (7, 0, 33), 46, 46, 12),
 (10, 0, 1, (16, -88, 36), (0, -12, 20), (4, -76, 28), (0, -12, 19), 44, 44, 12), (11, 0, q11 - .02, (18, -44, 52), (30, 20, 38), (22, -36, 48), (33, 24, 43), 46, 44, 12), (11, q11 - .02, 1, (14, -92, 50), (22, 0, 18), (36, -84, 40), (47, 0, 18), 46, 46, 12), (12, 0, 1, (-22, -84, 42), C1, (18, -84, 38), C1, 46, 46, 12)]
def baski(V, g):
    """g geçiş sayısı: basılmış şeritler, kafanın yeri (x), kâğıdın ön kenarı (y)"""
    k = int(g); r = g - k; v = sm(0, .84, r) if r < .84 else 1.; yon = 1 if k % 2 == 0 else -1; x = (-1 + 2 * v) * (PW / 2 + 5) * yon; V['y0'].default_value = k * BND / PH; V['y1'].default_value = (k + 1) * BND / PH; V['xk'].default_value = x / PW + .5; V['yon'].default_value = yon; return x, -(k + sm(.84, 1, r)) * BND - BND / 2, r < .84
def kur(f):
    d = S[f]; i, u, s = d['i'], d['u'], d['s']; se = d['set']; t = f / FPS
    for g, v in {'ortam': se in (1, 2, 3, 5, 6), K: se == 1, G2: se == 2, HC: se == 2 and u >= .42, 'kpl': se == 2 and u < .42, M3: se == 3, G4: se == 4, G5: se == 5, G6: se == 6, OD: se in (0, 7), MO: se == 0, G7: se == 7}.items(): grup(g, bool(v))
    AN = {}
    if se == 1:
        for j, x in enumerate(XC):
            p = d['p'] if j == 0 else ((d['p'] + (.33 if j == 1 else .66)) % 1. if i == 12 else 0.); isi, kb, zb, dz, lk = durum_(p); uc = d['uc']
            if uc >= 0: dz = None if uc <= 0 or uc >= .9 else lerp(ZP - 3.4, 3.4, (uc / .9) ** 1.1); lk = sm(.88, 1, uc)
            ISI[j]['Emission Strength'].default_value = 3.2 * isi; ISI[j]['Base Color'].default_value = (lerp(.45, 1, isi), .16, .05, 1)
            KBO[j].hide_render = kb < .01; tt_ = .25 * math.sin(t * 20) * kb; KBO[j].location = (x, .7, ZI); KBO[j].scale = (1.2 + 8.6 * kb ** .5 + tt_, .5 + 5.2 * kb ** .7, .4 + 10.2 * kb); AGZ[j].yaz(zb); DML[j].hide_render = UYD[j].hide_render = dz is None
            if dz is not None: w = (ZP - dz) / 19; DML[j].location = (x, .9, dz); DML[j].scale = (1, 1, 1 + .5 * (1 - w)); UYD[j].location = (x, .9, min(ZP - 1, dz + 8.5 - 2 * w))
            leke = 1. if i == 6 or i == 12 and s > 1.3 else lk if p > .5 or uc >= 0 else 0.; LKE[j].hide_render = leke < .02; LKE[j].location = (x, .9, 2.4); LKE[j].scale = (1.5 + 3.4 * leke, 1.5 + 3.0 * leke, 1)
        ak = sm(.60, .64, d['p']) * (1 - sm(.93, .99, d['p'])) if i in (5, 6, 12) else 0.
        for k, o in enumerate(TN): o.location = YL_[k % 6](RN[k] + (d['p'] * 1.1 if i in (6, 12) else t * .03)); o.hide_render = o.location.z > 74; o.scale = (.6 + .8 * ak,) * 3
        isi, kb, zb, dz, lk = durum_(d['p']); dz = lerp(ZP - 3.4, 3.4, d['uc']) if d['uc'] > 0 else dz; AN = dict(dep=(0, 0, 68), del_=(0, 0, ZP), isit=(0, -.3, ZI + .3), kab=(0, -3, ZI - 4 - 5 * kb), dam=(0, 0, dz if dz is not None else ZP - 2), giris=(10.5, 0, 46), del2=(AR * .5, 0, ZP), ort=C1)
    if se == 2:
        for k, o in enumerate(D2): v = (k * .37 + t * 1.1) % 1.; o.location = (-8.1 + 1.2 * (k % 15), -4.2, 17.2 - 16 * v * v)
        AN = dict(ort=(0, -9, 42), dep=(-6, 0, 40), del_=(0, -5, 17.5))
    if se == 3:
        x, yp, at = baski(PV3, d['g'])
        if d['park'] > 0: x = lerp(x, XPK, d['park']); at = False
        KFA.location = (x, 0, 0); PP3.location = (0, yp, ZPP); KPP.location = (XPK, 0, lerp(8.0, ZNZ - 1.0, sm(.86, 1, d['park']))); RUL_[0].rotation_euler = (yp / 3, 0, 0); RUL_[1].rotation_euler = (-yp / 3, 0, 0)
        for c in range(4):
            for k, o in enumerate(D3[c]): v = (k * .41 + c * .13 + t * 3.1) % 1.; xx = x - 8.6 + 5.7 * c + (k % 3) * .9; o.location = (xx, -3.0 + 2.6 * (k % 4) * .5, lerp(ZNZ, ZPP, v)); o.hide_render = not at or abs(xx) > PW / 2 - 3; o.scale = (1, 1, 1.9)
        AN = dict(kafa=(x, -5, 28), ara=(x - 6, -4, (ZNZ + ZPP) / 2), kgt=(-20, -22, ZPP), kap=(XPK, -6, KPP.location.z), g0=(x + 11, -4.2, ZNZ), g1=(x + 11, -4.2, ZPP), ort=(0, 0, 14))
    if se == 4:
        for c, o in enumerate(NKT): o.hide_render = u < QR[c] - .01; q = eo(0, .05, u - QR[c] + .01); o.location = (0, -1.6 * (1 - q), 0)
        AN = dict(ort=(NM[0], 0, NM[1]))
    if se == 5: SC.location = (0, 0, 14 * (1 - sm(0, .35, u))); AN = dict(sac=(-14, -26, 28), dlk=(4.5, -3, 12), ort=(0, -3, 30))
    if se == 6:
        v = d['ter']; yk = sm(.15, .75, v); HV.rotation_euler = (0, .52, 0); HV.location = (7 + 7 * (1 - yk), -.2, ZY + .7 + 15 * (1 - yk)); z0 = v - .85
        for k, o in enumerate(D6):
            w = ((z0 - k * .07) / 1.1); o.hide_render = z0 < k * .07; w = w % 1. if not o.hide_render else 0; o.location = (16 + 30 * w, .6 * math.sin(k * 2.3), ZY + (6 + 1.5 * math.sin(k * 1.9)) * w - 34 * w * w); o.scale = (1.5 - .5 * w, 1, 1)
        for k, o in enumerate(D6B): o.hide_render = z0 < 0; w = (k / 7 + t * 1.6) % 1.; o.location = (7 + 9 * w, 0, ZY); o.scale = (1 + .5 * w, .7, .7)
        AN = dict(uc=(8, -1, ZY + 1), igne=(14, -.6, ZY), sir=(-22, -5, ZY), ort=(6, 0, ZY))
    if se == 0:
        PV0['y0'].default_value = 1.; q = d['ck']; PP0.location = (0, lerp(-1.5, -24.5, q), lerp(25, 22.0, sm(.2, 1, q))); PP0.rotation_euler = (lerp(0., .07, q), 0, 0); h = d['fis']; fy = 30.2 - 13 * h; FS.location = (PZ[0], fy, PZ[2] - 1.5 * h); P_ = egri([(PZ[0], fy - 9.5, PZ[2] - 1.5 * h), (PZ[0] + 1, fy - 14, PZ[2] - 8), (PZ[0] - 1, 14, 24), (30, 16, 21), (24, 18, 22)], 30)
        for p, k in zip(KBF.data.splines[0].points, P_): p.co = (*k, 1)
        for o in ELF: o.hide_render = i != 11
        if i == 11: kol_ayar(ELF, (62, -24, 40), (PZ[0] + 1.5, fy - 6, PZ[2] - 1.5 * h), (2, -4, -7))
        bpy.context.view_layer.update(); oz = ADM.matrix_world; a, b = oz @ Vector((-2.2, -.6, 5.3)), oz @ Vector((2.2, -.6, 5.3)); kol_ayar(KL[0], a, a + Vector((-2, -7, -9)), (-4, -2, -2)); kol_ayar(KL[1], b, (-15, -17 + .5 * math.sin(s * 5), 25.5), (1, -2, -5)); KF.rotation_euler = (.22, .05 * math.sin(s * 3), .30); AN = dict(foto=(3, -16, 23), yaz=(3, -2, 30), fis=(PZ[0], fy - 5, PZ[2] - 1.5 * h), ort=(0, 0, 28))
    if se == 7:
        PV7['y0'].default_value = 1.; PV7['cz'].default_value = 1.02 * (1 - d['tem']); AD7.rotation_euler = (0, 0, .04 * math.sin(s * 2)); bpy.context.view_layer.update(); oz = AD7.matrix_world; [kol_ayar(KL7[j], oz @ Vector((sg * 2.2, -.5, 5.3)), (sg * 11.2, -21.4, 15), (sg * 5, -1, -4)) for j, sg in enumerate((-1, 1))]; KF7.rotation_euler = (.30 if d['tem'] < .5 else .05, .12 * math.sin(s * 4) * (d['tem'] < .1), 0); AN = dict(ort=(0, -22, 18), cizgi=(-6, -22, 2.5 + 26 * .74), ust=(0, -22, 27))
    O.kamera(d, .97, d['sars']); bpy.context.view_layer.update(); ANK.clear(); ANK.update({k: tuple(AN.get(k, (0, 0, 24))) for k in ('dep', 'del_', 'isit', 'kab', 'dam', 'giris', 'del2', 'ort', 'kafa', 'ara', 'kgt', 'kap', 'g0', 'g1', 'sac', 'dlk', 'uc', 'igne', 'sir', 'foto', 'yaz', 'fis', 'cizgi', 'ust')}); return d
def stilli(d):
    i, s, dd = d['i'], d['s'], D[d['i']]
    return (i == 3 and s > 1.5) or (i == 6 and 1.0 < s < q6c * dd - .6) or (i == 7 and s > .62 * dd + .7) or (i == 9 and s > q9 * dd + 1.7) or (i == 12 and s < 1.9)
if __name__ == '__main__': calistir(kur, stilli, ('set', 'p', 'g', 'ck', 'fis', 'park', 'tem', 'uz', 'ter'))
