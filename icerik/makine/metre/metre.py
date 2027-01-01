"""Makinenin İçinde 23 · Şerit metre. Kaynak: Bob Vila 'How to Use a Tape Measure' (içbükey şerit sertlik verir; kanca kendi kalınlığı kadar, 1/16 inç ≈1,6 mm oynar; kutu boyu kutuda yazar), Fine Homebuilding Şubat/Mart 2004 (yay, kilit, kancanın görevi, keskin kenar), US 11460283 (şerit çekilince enerji yassı sarmal yayda birikir), Wikipedia 'Tape measure' (Fellows 1868, Farrand 1922). Ölçüler temsilî; şerit ve yay kalınlığı, kanca oynaması büyütülmüştür. Kutu x-z düzleminde, kamera -y; şerit sağ alttan çıkar."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ortak3b import *
import ortak3b as O
from gunluk3b import *
from yuzey import *
_AL = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'alt.json')))
def Q(i, b, n=0, v=.5):
    b = (b,) if isinstance(b, str) else b
    z = [w['a'] for g in _AL for w in g['w'] if T0[i] - .02 <= w['a'] < T0[i + 1] and w['t'].lower().replace('i̇', 'i').startswith(b)]
    if len(z) <= n: print('NOT: kelime yok', i, b); return v
    return (z[n] - T0[i]) / D[i]
q0 = Q(0, ('bıraktı', 'bir'), 0, .35); q1 = Q(1, ('aslında', 'hayır'), 0, .55); q6 = Q(6, ('bir', 'takoz'), 0, .35); q8a = Q(8, ('kenara', 'tahtaya'), 0, .4); q8b = Q(8, 'duvara', 0, .6); q9 = Q(9, ('kancayı', 'onu'), 0, .55); q10a = Q(10, ('kutuyu', 'kutunun'), 0, .45); q10b = Q(10, ('üstünde', 'okuduğun'), 0, .7); q11 = Q(11, ('yavaş', 'onu'), 0, .75)
def ham(t):
    """set 0 oda · 1 kesit · 3 kapalı kutu · 4 kanca yakın · 5 iki şerit · 6 dolap içi | T: makaranın açılma turu 0-6 · kil: kilit 0-1 · kn: kanca kayması 0-1 · L: odadaki şerit boyu · dy: sarkma ilerlemesi · tah/duv: tahta, duvar · cek: çekiç"""
    i, u, s = seg(t); d = dict(i=i, u=u, s=s, set=1, T=0., kil=0., kn=0., L=2., dy=0., tah=0., duv=0., cek=-1., sars=0., bir=1.)
    if i == 0:
        a = q0 + .05; g = sm(.02, q0 - .06, u); c = cl((u - a) / .07) ** 2; d.update(set=0, L=2 + 15 * g * (1 - c), bir=float(u < a - .01), sars=.5 * math.exp(-((u - a - .075) / .03) ** 2) if u > a else 0.)
    elif i == 1: d.update(set=4, kn=.5 - .5 * math.cos(s * 7) if u < .9 else .5)
    elif i == 2: d.update(set=3 if u < .42 else 1, T=.6)
    elif i == 3: d.update(T=.6)
    elif i == 4: d.update(T=.4 + 5.4 * sm(.04, .97, u))
    elif i == 5: d.update(T=5.8 - 5.5 * sm(.08, .95, u))
    elif i == 6: k = sm(q6 - .04, q6 + .10, u); d.update(T=3.6 - 1.2 * cl(u / max(.05, q6 + .06)) if u < q6 + .06 else 2.4 - .02 * math.sin(s * 30) * math.exp(-(u - q6 - .06) * 14), kil=k)
    elif i == 7: d.update(set=5, dy=sm(.03, .5, u))
    elif i == 8: d.update(set=4, kn=sm(q8a - .02, q8a + .10, u) - sm(q8b + .05, q8b + .12, u), tah=1 - sm(q8b - .05, q8b + .02, u) if u > q8a - .22 else 0., duv=sm(q8b - .02, q8b + .07, u)); d['tah'] *= sm(q8a - .22, q8a - .04, u)
    elif i == 9: d.update(set=4, kn=.5 - .5 * math.cos(s * 3.4) if u < q9 + .1 else 0., cek=(s - q9 * D[9]) if u > q9 - .02 else -1.)
    elif i == 10: d.update(set=6, L=sm(.04, q10a + .05, u))
    elif i == 11:
        a = .16; d.update(set=0, L=17 - 6 * sm(a, a + .06, u) - 8.5 * sm(q11 - .04, .97, u), bir=float(u > .30), sars=.3 * math.exp(-((u - .22) / .03) ** 2))
    elif i == 12: d.update(T=3 - 2.6 * math.cos(s * 2 * PI / max(2., D[i])))
    return d
S = [ham(f / FPS) for f in range(NF)]
Z = 26.
SAR2 = mat('kasa', (.96, .52, .02), 0, .32, .7)[0]; KASG = mat('kasg', (.05, .055, .065), 0, .5, .2, bump=.15, bs=6)[0]; SRT = mat('srt', (.98, .78, .08), .1, .30, .5)[0]; SRTK = mat('srtk', (.55, .36, .02), .2, .4)[0]; YAYC = mat('yayc', (.10, .42, .95), .55, .24)[0]; TMB = mat('tmb', (.16, .18, .22), .2, .45)[0]; TMB2 = mat('tmb2', (.10, .62, .38), .1, .36, .4)[0]; GOB_ = mat('gob_', (.82, .85, .90), 1, .18)[0]; KIRM = mat('kirm', (.88, .05, .03), 0, .34, .5)[0]; KNC = mat('knc', (.70, .73, .78), 1, .22)[0]; PER = mat('per', (.85, .55, .18), 1, .22)[0]; SIY = mat('siy', (.02, .02, .025), 0, .5)[0]; BYZ = mat('byz', (.94, .94, .90), 0, .4)[0]; KRMZ2 = mat('krmz2', (.85, .04, .03), 0, .5)[0]; DUZ = mat('duz', (.60, .68, .78), .7, .28)[0]
AHS = mat('ahs', (.62, .36, .15), 0, .5, .2, bump=.12, bs=1.2, var=.1, aniso=(.3, 3, 3))[0]; DUVR = mat('duvr', (.56, .62, .66), 0, .8, bump=.05, bs=2)[0]; PARK = mat('park', (.42, .25, .12), 0, .4, .3, bump=.08, bs=3, var=.1)[0]; GOM = mat('gomlek', (.70, .10, .07), 0, .75, bump=.3, bs=4)[0]; ONL = mat('onl', (.06, .16, .36), 0, .7, bump=.2, bs=4)[0]; DLP = mat('dlp', (.82, .78, .70), 0, .45, .3)[0]; DLPI = mat('dlpi', (.56, .46, .36), 0, .6, .1)[0]; BET = mat('bet', (.50, .53, .58), 0, .8, bump=.25, bs=1.5)[0]; CEKM = mat('cekm', (.25, .27, .31), .95, .28)[0]; TURK = mat('turk', (.06, .50, .52), 0, .5, .3)[0]
def _duz(o):
    import bmesh; bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
def halka2(ad, ic, dis, y0, y1, ms, g, ust=None):
    n = len(ic); V = [(x, y, z) for y in (y0, y1) for L in (ic, dis) for x, z in L]; F = []; ix = []
    for k in range(n): j = (k + 1) % n; F += [(k, j, n + j, n + k), (2 * n + k, 3 * n + k, 3 * n + j, 2 * n + j), (k, 2 * n + k, 2 * n + j, j), (n + k, n + j, 3 * n + j, 3 * n + k)]; ix += [1 if len(ms) > 1 else 0, 0, 0, 0]
    return ekle(_duz(nesne(ad, V, F, ms, ix, True)), g)
def yuvkare(a, b, c, d, r, n=10):
    """yuvarlak köşeli dikdörtgen: x a..b, z c..d"""
    P_ = []
    for cx, cz, a0 in ((b - r, d - r, 0), (a + r, d - r, PI / 2), (a + r, c + r, PI), (b - r, c + r, 1.5 * PI)): P_ += [(cx + r * math.cos(a0 + q * PI / 2 / n), cz + r * math.sin(a0 + q * PI / 2 / n)) for q in range(n + 1)]
    return P_
class Kurdele:
    """her karede yeniden yazılan şerit: merkez çizgisi (x,z) noktaları, y0-y1 genişlik, th kalınlık"""
    def __init__(s, ad, n, y0, y1, th, m, g):
        s.n, s.y0, s.y1, s.th = n, y0, y1, th; F = []
        for k in range(n - 1): a, b = 4 * k, 4 * k + 4; F += [(a + j, a + (j + 1) % 4, b + (j + 1) % 4, b + j) for j in range(4)]
        F += [(3, 2, 1, 0), tuple(4 * (n - 1) + j for j in range(4))]; s.o = ekle(nesne(ad, [(0, 0, 0)] * (4 * n), F, [m], None, False), g)
    def yaz(s, P_):
        P_ = np.asarray(P_, float); t = np.gradient(P_, axis=0); t /= np.hypot(*t.T)[:, None] + 1e-9; n_ = np.stack([-t[:, 1], t[:, 0]], 1) * s.th / 2; a, b = P_ + n_, P_ - n_; V = np.zeros((s.n, 4, 3))
        for j, (q, y) in enumerate(((a, s.y0), (a, s.y1), (b, s.y1), (b, s.y0))): V[:, j, 0], V[:, j, 1], V[:, j, 2] = q[:, 0], y, q[:, 1]
        s.o.data.vertices.foreach_set('co', V.ravel()); s.o.data.update()
# ---- KESİT KUTU (set 1) ---- yerel merkez (0,0) -> Z
K = 'ks'; HS = []
def h_(o): HS.append(o); return o
DSK = yuvkare(-15.5, 15.5, -14.2, 15.5, 6.5); ICK = yuvkare(-13.9, 13.9, -12.6, 13.9, 5.2)
h_(halka2('kas', ICK, DSK, -5.4, 8.5, [SAR2, SAR2], K)); h_(ekst('arka', DSK, 8.5, 9.8, KASG, K, .3)); h_(halka2('lst', [(x * .985, z * .985) for x, z in DSK], [(x * 1.045, z * 1.045) for x, z in DSK], -3.4, 6.6, [KASG], K)); [h_(silx('vd', 6.6, 8.3, .9, z, GOB_, K, x=x, eks='Y', n=24)) for x in (-12, 12) for z in (12,)]
h_(kutu('agz', (13.2, -5.5, -12.9), (17.6, 6.4, -12.1), GOB_, K, .15)); h_(kutu('agz2', (14.2, -5.5, -10.6), (17.4, 6.4, -9.2), KASG, K, .3))
MKR = ebeveyn('MAKARA', silx('mf', 5.4, 6.4, 11.4, 0, TMB, K, x=0, eks='Y', n=96), torna('mt', [(5.55, -4.9), (6.15, -4.9), (6.15, 5.4), (5.55, 5.4)], TMB2, K, r=.05), *[kutu('mi', (-.5, -5.05, 5.5), (.5, -4.8, 6.2), BYZ, K, .03) for _ in range(3)])
for o in MKR.children:
    if o.name.startswith('mt'): o.data.transform(Matrix.Rotation(-PI / 2, 4, 'X')); _duz(o)
for k, o in enumerate([o for o in MKR.children if o.name.startswith('mi')]): o.data.transform(Matrix.Rotation(k * 2 * PI / 3, 4, 'Y'))
GOBK = [h_(silx('gb', -5.6, 8.6, 1.05, 0, GOB_, K, x=0, eks='Y', n=40)), h_(kutu('gbk', (-.16, -5.75, -.9), (.16, -5.5, .9), SIY, K, 0)), h_(silx('gbv', -5.7, -5.5, .0 + .5, 0, KASG, K, x=0, eks='Y', n=6))]; GOBK[1].hide_render = False
TAP = Kurdele('tap', 900, -4.5, 4.6, .30, SRT, K); SPR = Kurdele('spr', 760, -4.1, 4.3, .13, YAYC, K); PT, PS = .42, .215; TH = .30; KLT = ebeveyn('KILIT', ekst('kl', [(9.6, -3), (12.8, -3), (12.8, -8.6), (12.2, -9.6), (10.4, -9.6), (9.6, -8.4)], -4.6, 4.2, KIRM, K, .25), kutu('kl2', (12.4, -3, -5.2), (16.6, 3, -3.4), KIRM, K, .2), kutu('kl3', (15.9, -3.6, -7.2), (18.0, 3.6, -1.6), KIRM, K, .6), *[kutu('kl4', (17.8, -3, z), (18.4, 3, z + .5), SIY, K, .1) for z in (-6, -4.7, -3.4)])
CZG = [kutu('cz', (-.16, -4.45, .16), (.16, -1.6 if k % 5 else 1.5, .26), SIY, K, 0) for k in range(40)]; KN1 = ebeveyn('KN1', ekst('k1', [(-3.2, .2), (.35, .2), (.35, -3.6), (0, -3.6), (0, -.1), (-3.2, -.1)], -4, 4, KNC, K, .05), *[silx('k1p', .1, .5, .5, y, PER, K, x=-1.8, y=y, eks='Z', n=20) for y in (-1.8, 1.8)])
for o in KN1.children:
    if o.name.startswith('k1p'): o.data.transform(Matrix.Translation((0, 0, 0)))
KES = ebeveyn('KES', MKR, KLT, KN1, TAP.o, SPR.o, *CZG, *HS); KES.location = (0, 0, Z); kutu('std', (-9, -3, 0), (9, 7, Z - 14.4), TMB, K, .5); kutu('std2', (-16, -9, 0), (16, 11, 1.6), TMB, K, .5)
def spiral(T, n=900):
    """makaradaki şerit + çıkıştaki düz parça: içten dışa saat yönünün tersine; son nokta çıkışın ötesi"""
    wr = 10.6 - T; R_ = 6.3 + PT * wr; XM, ZM = 15., -11.75 ; w = math.atan2(ZM, XM); dd = math.hypot(XM, ZM); R1 = min(R_, dd - .1); at = w - math.acos(R1 / dd)      # teğet noktası (alt taraf)
    m = int(n * .93); s_ = np.linspace(0, 1, m); th = at - 2 * PI * wr * (1 - s_); r = 6.3 + PT * wr * s_; P_ = np.stack([r * np.cos(th), r * np.sin(th)], 1); q = np.linspace(0, 1, n - m + 1)[1:, None]; return np.concatenate([P_, P_[-1] * (1 - q) + np.array([XM, ZM]) * q]), R_
def yay_(T, n=760):
    """yassı yay: iç ucu sabit göbekte, dış ucu kasnakta; gevşekken dışa, kuruluyken içe toplanır"""
    e = T / 6.; u = np.linspace(0, 1, n); A_ = (5.45 ** 2 - 3.7 ** 2); r0 = np.sqrt(3.7 ** 2 + A_ * u); r0 = np.where(u < .10, 1.1 + (r0[int(.10 * n)] - 1.1) * np.sin(np.clip(u / .10, 0, 1) * PI / 2), r0); r1 = np.sqrt(1.1 ** 2 + A_ * .93 * u); r1 = np.where(u > .93, r1[int(.93 * n)] + (5.45 - r1[int(.93 * n)]) * np.clip((u - .93) / .07, 0, 1) ** 1.5, r1); n0, n1 = 8.6, 14.6; a0 = np.concatenate([[0], np.cumsum(np.diff(u) / ((r0[1:] + r0[:-1]) / 2))]); a1 = np.concatenate([[0], np.cumsum(np.diff(u) / ((r1[1:] + r1[:-1]) / 2))]); a0 *= n0 / a0[-1]; a1 *= n1 / a1[-1]
    th = 2 * PI * (a0 * (1 - e) + a1 * e); r = r0 * (1 - e) + r1 * e; return np.stack([r * np.cos(th), r * np.sin(th)], 1), th[-1]
# ---- KAPALI KUTU ----
def kasa(g, etk=True):
    o = [ekst('kk', DSK, -9, 9, SAR2, g, 1.2), halka2('kkl', [(x * .97, z * .97) for x, z in DSK], [(x * 1.045, z * 1.045) for x, z in DSK], -6, 6, [KASG], g), kutu('kka', (13, -5.5, -13.2), (17.4, 5.5, -10), KASG, g, .5), kutu('kkb', (15.4, -3.6, -7.2), (18, 3.6, -1.6), KIRM, g, .6), silx('kkd', -9.5, -8.9, 9.2, 0, KASG, g, x=0, eks='Y', n=72), silx('kkd2', -9.8, -9.4, 7.6, 0, BYZ, g, x=0, eks='Y', n=72)]
    return ebeveyn('KASA', *o)
KP3 = kasa('kap'); KP3.location = (0, 0, Z); yazi('5 m', 6.4, (0, -9.9, Z), 'kap', SIY, ex=.06); kutu('std', (-9, -3, 0), (9, 7, Z - 14), TMB, 'kap', .5); kutu('std2', (-16, -9, 0), (16, 11, 1.6), TMB, 'kap', .5); kutu('kps', (16, -4.5, Z - 11.9), (22, 4.5, Z - 11.6), SRT, 'kap', 0); ekst('kpk', [(20, Z - 11.5), (22.6, Z - 11.5), (22.6, Z - 15), (22.1, Z - 15), (22.1, Z - 11.9), (20, Z - 11.9)], -4, 4, KNC, 'kap', .05)
# ---- KANCA YAKIN (set 4) ---- şerit solda, sıfır çizgisi x=XS
W4, TK4, XU = 9., .55, 8.; GK = 1.9; XS = XU + GK; ZS = 27.; egr = lambda y: .022 * y * y
def oluk(ad, x0, x1, y0, y1, zo, th, m, g, ny=16, egf=egr, nx=2):
    """içbükey (ortası çukur) şerit parçası"""
    V = []; F = []; ys = np.linspace(y0, y1, ny)
    for x in np.linspace(x0, x1, nx):
        for dz in (th, 0): V += [(x, y, zo + egf(y) + dz) for y in ys]
    for k in range(nx - 1):
        a, b = 2 * ny * k, 2 * ny * (k + 1)
        for j in range(ny - 1): F += [(a + j, b + j, b + j + 1, a + j + 1), (a + ny + j, a + ny + j + 1, b + ny + j + 1, b + ny + j)]
        F += [(a, a + ny, b + ny, b), (a + ny - 1, b + ny - 1, b + 2 * ny - 1, a + 2 * ny - 1)]
    for a in (0, 2 * ny * (nx - 1)): F += [(a + j, a + j + 1, a + ny + j + 1, a + ny + j) for j in range(ny - 1)]
    return ekle(_duz(nesne(ad, V, F, [m], None, True)), g)
oluk('s4', -70, XU, -W4, W4, ZS, TK4, SRT, 'kn'); CM = 9.
for k in range(1, 86):
    x = XS - k * CM / 10
    if x < XU - .3 and (x > XU - 7.5) is False or k % 10 == 0: oluk('c4', x - (.13 if k % 10 else .2), x + (.13 if k % 10 else .2), -W4 + .1, -W4 + (3.0 if k % 10 and k % 5 else 4.4 if k % 10 else 7.5), ZS + TK4, .05, SIY if k % 10 else KRMZ2, 'kn', 8)
for k in range(2, 9): o = yazi(str(k), 5.2, (XS - k * CM + 2.6, .6, ZS + TK4 + .16), 'kn', SIY, ex=.05); o.rotation_euler = (0, 0, 0)
PRC = [silx('pr', ZS + TK4 - .1, ZS + TK4 + 1.1, .95, y, PER, 'kn', x=x, y=y, eks='Z', n=32) for x, y in ((3.6, 0), (-.6, 3.2), (-.6, -3.2))]
for o, (x, y) in zip(PRC, ((3.6, 0), (-.6, 3.2), (-.6, -3.2))): o.location.z = egr(y); o.data.transform(Matrix.Translation((0, 0, 0)))
ku = [oluk('kp4', -3.4, XU + GK, -6.6, 6.6, ZS + TK4 + .04, .6, KNC, 'kn'), kutu('kf4', (XU, -6.6, ZS - 9.5), (XU + GK, 6.6, ZS + 1.5), KNC, 'kn', .25)]; KN4 = ebeveyn('KN4', *ku)
OVL = [kutu('ov', (x - .8, y - 1.05, ZS + TK4 + .62 + egr(y)), (x + .8 + GK, y + 1.05, ZS + TK4 + .70 + egr(y)), SIY, 'kn', 0) for x, y in ((1.7 + .1, 0), (-2.4, 3.2), (-2.4, -3.2))]
for o in OVL: o.parent = KN4
TH4 = ebeveyn('TAHTA', kutu('th', (-70, -15, ZS - 7.6), (XS, 15, ZS - .15), AHS, 'tah', .25)); DV4 = ebeveyn('DUVAR', kutu('dv', (XS, -26, 0), (XS + 9, 34, 60), BET, 'duv', .2))
CK4 = ebeveyn('CEKIC', silx('ck', -6, 4.6, 2.6, 0, CEKM, 'cek', x=0, eks='Z', n=40), silx('ck2', -6.6, -5.6, 3.0, 0, CEKM, 'cek', x=0, eks='Z', n=40), boru('cks', [(0, 0, 0), (22, -6, 1), (40, -11, 2)], 1.3, AHS, 'cek'))
# ---- İKİ ŞERİT (set 5) ----
ZA, ZB5 = 40., 25.; kutu('b5', (-26, -8, 0), (-14, 8, 50), TMB, 'iki', .6); [kutu('b5k', (-15, -6, z - 2.4), (-12, 6, z + 3.4), m, 'iki', .4) for z, m in ((ZA, SAR2), (ZB5, YAYC))]; kutu('b5t', (-30, -14, 0), (30, 14, 1.4), TMB, 'iki', .5); egr5 = lambda y: .10 * y * y; SA = oluk('s5a', 0, 1, -4.6, 4.6, ZA, .4, SRT, 'iki', 20, egr5); SBN = 40; SB_ = oluk('s5b', 0, 1, -4.6, 4.6, 0, .4, DUZ, 'iki', 4, lambda y: 0., SBN); SBV = np.array([tuple(v.co) for v in SB_.data.vertices]); KS5 = [oluk('k5', -.12, .12, -4.5, -2.2 if k % 5 else -.4, ZA + .41, .05, SIY, 'iki', 8, egr5) for k in range(36)]
# ---- DOLAP (set 6) ----
DX = 23.; G6 = 'dol'; kutu('zm6', (-90, -90, -1), (90, 30, 0), PARK, G6, 0); [kutu('zm6c', (-90, y, -.02), (90, y + .25, .03), SIY, G6, 0) for y in range(-84, 20, 9)]; kutu('dv6', (-90, 19, 0), (90, 21, 110), DUVR, G6, 0)
kutu('dl1', (-DX - 1.8, -8, 2), (-DX, 18, 72), DLP, G6, .3); kutu('dl2', (DX, -8, 2), (DX + 1.8, 18, 72), DLP, G6, .3); kutu('dl3', (-DX - 1.8, 16.5, 2), (DX + 1.8, 18, 72), DLPI, G6, 0); [kutu('dl4', (-DX, -7, z), (DX, 17, z + 1.5), DLP, G6, .2) for z in (2, 21, 48, 70)]
for sg in (-1, 1): o = kutu('kpk6', (0, -1.4, 2), (23, 0, 72), DLP, G6, .4); o2 = silx('klp', 30, 42, .6, 0, GOB_, G6, x=20.5, y=-2.6, eks='Z', n=20); o.location = (sg * (DX + 1.8), -8, 0); o2.location = o.location; o.rotation_euler = o2.rotation_euler = (0, 0, -.62 if sg > 0 else PI + .62)
[kutu('ktp', (-20 + 2.7 * k, 2, 49.5), (-17.9 + 2.7 * k, 12, 62 + 2.5 * (k * 7 % 3)), m, G6, .2) for k, m in enumerate((KRMZ2, TURK, SAR2, ONL, KRMZ2, TMB2, TURK))]; o = torna('vz', [(0, 0), (3, 0), (4.4, 4), (2.2, 9), (2.8, 11), (2.3, 11), (1.6, 9), (0, 8)], TURK, G6, r=.3, n=48); o.location = (13, 6, 49.5); [elips(mat(f'tb{k}', c_, 0, .4, .5)[0], G6, (6.5 - k * .2, 6, 1.2), (-10, 5, 23.7 + 2.1 * k), 40) for k, c_ in enumerate(((.9, .9, .86), (.25, .5, .6), (.9, .9, .86)))]
KP6 = kasa(G6); KP6.scale = (-.42, .42, .42); YZ6 = yazi('7 cm', 2.9, (0, 0, 0), G6, SIY, ex=.03); S6 = oluk('s6', 0, 1, -1.9, 1.9, 0, .12, SRT, G6, 10, lambda y: .09 * y * y); C6 = [oluk('c6', -.06, .06, -1.85, -.7 if k % 5 else .6, .13, .03, SIY, G6, 5, lambda y: .09 * y * y) for k in range(44)]; KN6 = ekst('k6', [(1.4, .1), (-.25, .1), (-.25, -1.5), (0, -1.5), (0, -.05), (1.4, -.05)], -1.7, 1.7, KNC, G6, .03)
# ---- ODA (set 0) ----
OD = 'od'; kutu('zm', (-120, -120, -1), (120, 32, 0), PARK, OD, 0); [kutu('zmc', (-120, y, -.02), (120, y + .3, .03), SIY, OD, 0) for y in range(-110, 30, 10)]; kutu('dv', (-120, 30, 0), (120, 32, 120), DUVR, OD, 0); kutu('sup', (-120, 29, 0), (120, 30, 4), BYZ, OD, .2)
kutu('tz', (-34, 12, 19), (44, 29, 21.5), AHS, OD, .4); [kutu('tza', (x, y, 0), (x + 3, y + 3, 19), AHS, OD, .3) for x in (-32, 39) for y in (13, 25)]; kutu('pan', (-30, 28.6, 42), (40, 30, 74), TMB2, OD, .4)
def alet(x, z, m, L=14): kutu('al', (x - .9, 27.2, z - L), (x + .9, 28.6, z - 5), m, OD, .4); kutu('al2', (x - .5, 27.4, z - 5), (x + .5, 28.4, z + 1), CEKM, OD, .1)
[alet(x, 66, m) for x, m in ((-24, KRMZ2), (-17, SAR2), (-10, YAYC))]; kutu('tst', (6, 27.2, 50), (26, 28.4, 58), CEKM, OD, .1); kutu('tst2', (24, 26.8, 49.4), (33, 28.6, 60), AHS, OD, .8); [kutu('kls', (16 + 1.5 * k, 14, 21.5), (30 - 2 * k, 26, 23.3 + 1.9 * k), AHS, OD, .2) for k in range(3)]; kutu('kutA', (-30, 15, 21.5), (-16, 27, 30), KRMZ2, OD, .6); boru('kutK', [(-28, 21, 30), (-28, 21, 33), (-18, 21, 33), (-18, 21, 30)], .6, SIY, OD); kutu('tk3', (33, 15, 21.5), (37, 19, 29), TURK, OD, 1.)
ADM, KF = adam3('adm', GOM); ADM.scale = (3.1,) * 3; ADM.location = (-9, 0, 0); ADM.rotation_euler = (0, 0, .42); KL = [kol3('adm', GOM, 1.75, 2.15) for _ in range(2)]; [setattr(o, 'parent', ADM) for o in (elips(ONL, 'adm', (2.1, 1.0, 2.3), (0, -1.25, 4.0), 36), boru('ask', [(-1.2, -1.55, 5.6), (-1.5, -1.0, 6.9)], .25, ONL, 'adm'), boru('ask', [(1.2, -1.55, 5.6), (1.5, -1.0, 6.9)], .25, ONL, 'adm'))]; [setattr(o, 'parent', KF) for o in (torna('brt', [(0, 1.25), (2.66, 1.25), (2.7, 1.7), (2.2, 3.0), (0, 3.5)], SAR2, 'adm', r=.2, n=48), elips(SAR2, 'adm', (1.9, 1.5, .25), (0, -2.3, 1.45), 28))]
KP0 = kasa('adm'); KP0.scale = (.27,) * 3; K0 = Vector((3.2, -11.0, 20.5)); S0 = oluk('s0', 0, 1, -2.0, 2.0, 0, .14, SRT, 'adm', 10, lambda y: .10 * y * y); C0 = [oluk('c0', -.07, .07, -1.95, -.7 if k % 5 else .8, .15, .03, SIY, 'adm', 6, lambda y: .10 * y * y) for k in range(26)]; KN0 = ekst('k0', [(-1.6, .5), (.35, .5), (.35, -2.2), (0, -2.2), (0, .2), (-1.6, .2)], -1.9, 1.9, KNC, 'adm', .05)
isik3(OD, (34, -80, 78), (-4, 0, 24), 40, 46000); isik3(OD, (-46, -50, 60), (-6, 8, 28), 34, 22000, (.80, .90, 1)); isik3(K, (-26, -56, 52), (0, 0, 26), 26, 14000); isik3('kn', (-20, -44, 66), (0, 0, 27), 26, 17000); isik3('kn', (34, -40, 44), (4, 0, 24), 18, 6000, (.8, .9, 1)); isik3('iki', (20, -50, 66), (0, 0, 32), 28, 16000); isik3(G6, (20, -70, 70), (0, 4, 26), 36, 30000); isik3(G6, (-36, -56, 40), (0, 4, 20), 26, 14000, (.85, .92, 1))
ortam(); yuzey_uygula(haric=('zemin', 'duvar', 'ten', 'sac', 'beyaz', 'cizgi', 'duvr', 'siy', 'byz', 'srt', 'spr', 'yayc', 'dlpi', 'tb0', 'tb1', 'tb2'))
C1 = (1, 0, Z)
KAM[:] = [(0, 0, q0 + .02, (18, -98, 42), (3, 0, 25), (14, -88, 38), (3, 0, 24), 46, 46, 12), (0, q0 + .02, 1, (14, -88, 38), (3, 0, 24), (8, -60, 32), (0, 0, 24), 46, 44, 11), (1, 0, 1, (26, -52, 54), (2, 0, 25), (16, -42, 46), (4, 0, 25.5), 42, 42, 11), (2, 0, .42, (34, -82, Z + 18), C1, (22, -78, Z + 12), C1, 44, 44, 12), (2, .42, 1, (18, -80, Z + 12), C1, (8, -76, Z + 8), C1, 44, 44, 12),
 (3, 0, 1, (8, -78, Z + 9), C1, (3, -74, Z + 6), C1, 44, 44, 12), (4, 0, 1, (12, -76, Z + 12), C1, (2, -58, Z + 5), (1, 0, Z - 1), 44, 44, 12), (5, 0, 1, (2, -60, Z + 5), (1, 0, Z - 1), (14, -78, Z + 12), C1, 44, 44, 12), (6, 0, 1, (26, -62, Z + 9), (7, 0, Z - 5), (20, -46, Z + 2), (9, 0, Z - 7), 44, 44, 11), (7, 0, 1, (48, -74, 60), (-1, 0, 29), (36, -82, 50), (-1, 0, 29), 44, 44, 12),
 (8, 0, q8a - .02, (22, -50, 52), (2, 0, 24), (14, -50, 40), (4, 0, 25), 42, 42, 11), (8, q8a - .02, 1, (14, -50, 40), (4, 0, 25), (9, -48, 35), (4.5, 0, 25), 42, 42, 11), (9, 0, 1, (20, -54, 50), (3, 0, 28), (12, -54, 47), (3, 0, 29), 42, 42, 11), (10, 0, q10a - .02, (10, -104, 50), (0, 4, 34), (4, -92, 36), (0, 4, 26), 46, 46, 12), (10, q10a - .02, 1, (4, -92, 36), (0, 4, 26), (4, -80, 27), (2, 4, 20), 46, 44, 12),
 (11, 0, 1, (20, -92, 42), (3, 0, 25), (12, -74, 34), (2, 0, 24), 46, 46, 12), (12, 0, 1, (-22, -76, Z + 14), C1, (20, -76, Z + 10), C1, 44, 44, 12)]
def kur(f):
    d = S[f]; i, u, s = d['i'], d['u'], d['s']; se = d['set']; t = f / FPS
    for g, v in dict(ortam=se in (1, 3, 4, 5), ks=se == 1, kap=se == 3, kn=se == 4, tah=se == 4 and d['tah'] > .01, duv=se == 4 and d['duv'] > .01, cek=se == 4 and d['cek'] >= 0, iki=se == 5, dol=se == 6, od=se == 0, adm=se == 0).items(): grup(g, bool(v))
    AN = {}
    if se == 1:
        T = d['T']; P_, R_ = spiral(T); ext = 2 * PI * (6.3 * T + PT * (10.6 * T - T * T / 2)) * .30; xe = 18.4 + ext; P2 = np.array(P_); nd = 30; P2[-nd:] = P2[-nd - 1] * (1 - np.linspace(0, 1, nd + 1)[1:, None]) + np.array([15., -11.75]) * np.linspace(0, 1, nd + 1)[1:, None]; P2[-1] = (min(xe, 70), -11.75); P2[-2] = (15.2, -11.75); TAP.yaz(P2); Q_, th = yay_(T); SPR.yaz(Q_); MKR.rotation_euler = (0, -th, 0); KLT.location = (0, 0, -1.72 * d['kil']); KN1.location = (xe, 0, -11.75)
        for k, o in enumerate(CZG): x = xe - 2 - k * 1.5; o.location = (x, 0, -11.75); o.hide_render = not (17.7 < x < 60)
        mi = lambda r, a: (r * math.cos(a), -4.6, Z + r * math.sin(a)); AN = dict(mak=mi(5.9, .6), ser=mi(6.3 + PT * (10.6 - T) * .8, 2.2), yay=mi(4.6 - 1.4 * T / 6, 3.9), kil=(11.2, -4.6, Z - 7.4 - 1.7 * d['kil']), cik=(19, -4, Z - 11.6), dug=(18, -3.6, Z - 4.4 - 1.7 * d['kil']), ort=(0, -5, Z))
    if se == 3: AN = dict(ort=(0, -9, Z), cik=(22, -4, Z - 13))
    if se == 4:
        KN4.location = (GK * d['kn'], 0, 0); TH4.location = (-34 * (1 - d['tah']), 0, 0); DV4.location = (30 * (1 - d['duv']) + GK * d['kn'], 0, 0); v = d['cek']
        if v >= 0: z = (v % .62) / .62; h = 15 * (1 - cl(z / .45) ** 2) if z < .45 else 15 * sm(.45, 1, z); CK4.location = (3.6, 0, ZS + 8.6 + h); CK4.rotation_euler = (0, -.03 * h, 0)
        AN = dict(kan=(XS + GK * d['kn'] - .5, -6.6, ZS - 5), sif=(XS, -W4, ZS + 9), sif2=(XS, -W4, ZS - 15), per=(3.6, 0, ZS + 2), g0=(XU, -6.6, ZS - 10), g1=(XU + GK, -6.6, ZS - 10), ser=(-10, -6, ZS + 1), ort=(4, 0, ZS))
    if se == 5:
        L = 6 + 31 * d['dy']; SA.location = (-13, 0, 0); SA.scale = (L, 1, 1); V = SBV.copy(); x = V[:, 0] * L; k_ = .00052; a = np.minimum(1.35, k_ * 1.5 * x * x * (L / 42)); xs = np.linspace(0, L, 200); aa = np.minimum(1.35, k_ * 1.5 * xs * xs * (L / 42)); X_ = np.cumsum(np.cos(aa)) * L / 200; Z_ = -np.cumsum(np.sin(aa)) * L / 200; V[:, 2] += np.interp(x, xs, Z_) + ZB5 + .1 * math.sin(t * 5) * (x / 42) ** 2; V[:, 0] = np.interp(x, xs, X_) - 13; SB_.data.vertices.foreach_set('co', V.ravel()); SB_.data.update()
        for k, o in enumerate(KS5): o.location = (-13 + L - 1 - k * 1.2, 0, 0); o.hide_render = o.location.x < -11.8
        AN = dict(ust=(-13 + L * .8, -4.6, ZA + 2), alt=(float(np.interp(L * .75, xs, X_)) - 13, -4.6, ZB5 + float(np.interp(L * .75, xs, Z_))), ort=(0, 0, 32))
    if se == 6:
        zz = 9.5; L6 = d['L']; xk = DX - .2 - 15.5 * .42 * 1.045 - 18 * (1 - sm(q10a - .08, q10a + .06, u)) * (1 if i == 10 else 0); KP6.location = (xk, 2, zz); YZ6.location = (xk, 2 - 4.2, zz); xm = xk - 17 * .42; xh = lerp(xm - 2, -DX + .25, sm(.05, q10a - .10, u)); S6.location = (xh, 2, zz - 5.0); S6.scale = (xm - xh, 1, 1); KN6.location = (xh, 2, zz - 4.75)
        for k, o in enumerate(C6): x = xh + 1 + k * 1.0; o.location = (x, 2, zz - 5.0); o.hide_render = x > xm
        AN = dict(kut=(xk, -2, zz + 4), sol=(-DX, 0, zz - 4), sag=(DX, 0, zz), agz=(xm, 0, zz - 4.6), ort=(0, 0, 30))
    if se == 0:
        L = d['L']; kv = K0 + Vector((.25 * math.sin(s * 2), 0, .2 * math.sin(s * 2.6))); KP0.location = kv; ag = kv + Vector((17 * .27, 0, -11.7 * .27)); S0.location = ag; S0.scale = (L, 1, 1); KN0.location = ag + Vector((L, 0, 0))
        for k, o in enumerate(C0): o.location = ag + Vector((L - 1.2 - k * .9, 0, 0)); o.hide_render = L - 1.2 - k * .9 < .1
        bpy.context.view_layer.update(); oz = ADM.matrix_world; a, b = oz @ Vector((-2.2, -.6, 5.3)), oz @ Vector((2.2, -.6, 5.3)); kol_ayar(KL[0], a, kv + Vector((-3.6, -1.2, -2.0)), (-4, -3, -4)); el = ag + Vector((L + 1.2, .5, -.6)) if d['bir'] else ag + Vector((20, -1, 5)); tut = oz @ Vector((3.6, -2.2, 3.4)); mes = (el - b).length; el = b + (el - b) * min(1, 21 / mes)
        if i == 11: el = ag + Vector((max(3.5, L * .45), .3, -2.4)) if u > .30 else ag + Vector((L * .8, -.5, 2.5)); el = b + (el - b) * min(1, 21 / max(1, (el - b).length))
        if not d['bir'] and i == 0: el = el.lerp(ag + Vector((13, -2, 9)), .8)
        kol_ayar(KL[1], b, el, (2, -3, -2)); KF.rotation_euler = (.16 if d['bir'] else -.05, 0, .25 + .05 * math.sin(s * 3)); AN = dict(kan=tuple(ag + Vector((L, 0, -.4))), kut=tuple(kv), ort=(0, 0, 30), agz=tuple(ag), ser=tuple(ag + Vector((L * .7, -2, .4))))
    O.kamera(d, .97, d['sars']); bpy.context.view_layer.update(); ANK.clear(); ANK.update({k: tuple(AN.get(k, (0, 0, 24))) for k in ('mak', 'ser', 'yay', 'kil', 'cik', 'dug', 'ort', 'kan', 'sif', 'sif2', 'per', 'g0', 'g1', 'ust', 'alt', 'kut', 'sol', 'sag', 'agz')}); return d
def stilli(d):
    i, s, dd = d['i'], d['s'], D[d['i']]
    return (i == 3 and s > 1.5) or (i == 4 and s > .5 * dd + .7) or (i == 7 and s > .55 * dd + .7) or (i == 8 and .8 < s < (q8a - .22) * dd - .6) or (i == 10 and s > q10b * dd + .7) or (i == 12 and s < 1.9)
if __name__ == '__main__': calistir(kur, stilli, ('set', 'T', 'kil', 'kn', 'L', 'dy', 'tah', 'duv', 'cek'))
