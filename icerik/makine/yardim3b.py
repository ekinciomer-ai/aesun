"""Makinenin İçinde · bölümlerde tekrar eden yardımcılar (24. bölümden itibaren). from gunluk3b import * + from yuzey import * sonrası: from yardim3b import *"""
from gunluk3b import *
_ALT = json.load(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])), 'alt.json')))
def Q(i, b, n=0, v=.5):
    """i. bölümde b ile başlayan kelimenin bölüm içi oranı (0-1); b demet olabilir"""
    nr = lambda x: x.lower().replace('i̇', 'i').replace('ı', 'i'); b = tuple(nr(x) for x in ((b,) if isinstance(b, str) else b))
    z = [w['a'] for g in _ALT for w in g['w'] if T0[i] - .02 <= w['a'] < T0[i + 1] and nr(w['t']).startswith(b)]
    if len(z) <= n: print('NOT: kelime yok', i, b); return v
    return (z[n] - T0[i]) / D[i]
def bs(m): return next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs
def duzelt(o):
    import bmesh; bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
def halka2(ad, ic, dis, y0, y1, m, g):
    """x-z düzleminde iki kapalı çizgi arasındaki halka, y boyunca kalın"""
    n = len(ic); V = [(x, y, z) for y in (y0, y1) for L in (ic, dis) for x, z in L]; F = []
    for k in range(n): j = (k + 1) % n; F += [(k, j, n + j, n + k), (2 * n + k, 3 * n + k, 3 * n + j, 2 * n + j), (k, 2 * n + k, 2 * n + j, j), (n + k, n + j, 3 * n + j, 3 * n + k)]
    return ekle(duzelt(nesne(ad, V, F, [m], None, True)), g)
def yuvkare(a, b, c, d, r, n=10):
    """yuvarlak köşeli dikdörtgen: x a..b, z c..d"""
    P_ = []
    for cx, cz, a0 in ((b - r, d - r, 0), (a + r, d - r, PI / 2), (a + r, c + r, PI), (b - r, c + r, 1.5 * PI)): P_ += [(cx + r * math.cos(a0 + q * PI / 2 / n), cz + r * math.sin(a0 + q * PI / 2 / n)) for q in range(n + 1)]
    return P_
def egri(P_, n=40):
    """noktalardan geçen yumuşak eğri (Catmull-Rom)"""
    P_ = np.array(P_, float); Q_ = np.vstack([2 * P_[0] - P_[1], P_, 2 * P_[-1] - P_[-2]]); o = []
    for u in np.linspace(0, len(P_) - 1, n): k = min(int(u), len(P_) - 2); t = u - k; a, b, c, e = Q_[k:k + 4]; o.append(tuple(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - e) * t * t + (3 * b - a - 3 * c + e) * t ** 3)))
    return o
class Yol3:
    """çok noktalı 3B yol: v 0..1 -> (x, y, z), yay uzunluğuyla"""
    def __init__(s, P_): s.p = np.array(P_, float); s.u = np.r_[0, np.cumsum(np.linalg.norm(np.diff(s.p, axis=0), axis=1))]; s.L = s.u[-1]
    def __call__(s, v): v = (v % 1.) * s.L; return tuple(float(np.interp(v, s.u, s.p[:, j])) for j in range(3))
def ara_(x, *kv):
    """parçalı doğrusal: ara_(x, x0,y0, x1,y1, ...) — ara değerler yumuşatılır"""
    X, Y_ = kv[::2], kv[1::2]
    if x <= X[0]: return Y_[0]
    for a, b, p, q in zip(X, X[1:], Y_, Y_[1:]):
        if x <= b: return lerp(p, q, sm(a, max(b, a + 1e-6), x))
    return Y_[-1]
