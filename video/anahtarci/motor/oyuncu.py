# Oynatılabilir kil karakter: bir kez kurulur, her karede yalnız poz değişir (ağız, göz, kaş, baş, kol, yaş).
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dukkan as DK
from kil import *
def yeni(f): a = set(D.objects); f(); return [o for o in D.objects if o not in a]
def kisi(ad, K, loc, yon=0):
    kok = bos(loc, None, (0, 0, yon)); T = mat(K['ten'], 'ten'); w, dd, h = K['kafa']; bz = K.get('bas_z', 1.98); bas = bos((0, 0, bz), kok); R = dict(kok=kok, bas=bas, bz=bz, loc=V(loc), yon=yon, agiz={}, K=K)
    yk = K.get('tombul', .10); L = [top((0, 0, .06), (w, dd, h)), top((0, -.02, -.20), (w * (.90 + yk), dd * .97, h * .66))]
    for s in (-1, 1): L.append(top((s * (w + .02), .06, -.04), (.085 * K.get('kulak', 1), .07, .12 * K.get('kulak', 1))))
    kf = birles(L, T, .03, 14, bas); C.view_layer.update()
    def yuz(x, z): ok, p, n, _ = kf.ray_cast(V((x, -3, z)), V((0, 1, 0))); return p.y if ok else -dd * .6
    b = K.get('burun', .075); nz = K.get('burun_z', -.10); top((0, yuz(0, nz) - b * .45, nz), (b * 1.15, b, b), mat(K.get('burun_r', K['ten']), 'ten'), bas)
    r = K.get('goz_r', .165); gx = K.get('goz_x', .225); gz = K.get('goz_z', .03); kir = mat(K.get('kirpik', '#3a221c'), 'kil', .4); kz_ = K.get('kiz'); R.update(r=r, goz=[], bebek=[], kas=[], acikg=[], kapal=[], yas=[])
    for s in (-1, 1):
        gy = yuz(gx, gz) + r * .42; R['kapal'] += yeni(lambda: sosis([(s * (gx - .13), gy - r * .62, gz - .01, .014), (s * gx, gy - r * .86, gz + .06, .022), (s * (gx + .13), gy - r * .50, gz - .01, .014)], kir, bas))
        def ac():
            g = bos((s * gx, gy, gz), bas, (0, 0, s * .22)); R['goz'].append(g); top((0, 0, 0), (r, r * .80, r * 1.16), mat('#fffdf8', 'goz'), g); q = bos((-s * .012, 0, 0), g); R['bebek'].append((q, -s * .012))
            top((0, -r * .47, 0), (r * .70, r * .40, r * .80), mat(K.get('iris', '#6a4426'), 'goz'), q); top((0, -r * .60, -r * .02), (r * .47, r * .32, r * .56), mat('#0c0706', 'goz'), q)
            top((-r * .24, -r * .86, r * .30), (r * .17, r * .07, r * .19), mat('#ffffff', 'isik', 2.4), q, seg=16); top((r * .22, -r * .86, -r * .26), (r * .085, r * .05, r * .09), mat('#ffffff', 'isik', 1.6), q, seg=12)
            z1 = r * 1.16; k = .017 if kz_ else .011      # yumuşak kirpik: iç uç yukarıda ve incecik, dış uç aşağı iner (kızgın durmaz)
            sosis([(-s * r * .62, -r * .42, z1 * .82, .005), (0, -r * .50, z1 * 1.0, k), (s * r * .66, -r * .40, z1 * .74, k), (s * r * .98, -r * .24, z1 * .34, .006)], kir, g)
            if kz_: sosis([(s * r * .84, -r * .34, z1 * .56, .013), (s * r * 1.16, -r * .32, z1 * .74, .005)], kir, g); sosis([(s * r * .94, -r * .30, z1 * .38, .011), (s * r * 1.24, -r * .26, z1 * .46, .004)], kir, g)
        R['acikg'] += [o for o in yeni(ac) if o.type != 'EMPTY']
        kz = gz + r * 1.16 + .085 + K.get('kas_y', 0); kk = K.get('kas_k', .026); ke = bos((s * gx, 0, kz), bas); R['kas'].append((ke, s, kz))
        sosis([(-s * .11, yuz(gx - .11, kz) - .012, .004, kk * .7), (0, yuz(gx, kz) - .02, .028, kk * 1.15), (s * .12, yuz(gx + .12, kz) - .004, -.016, kk * .65)], mat(K['kas'], 'kil'), ke)
        yx = gx + .115; yz = gz - r * 1.16 - .06; top((s * yx, yuz(yx, yz) + .012, yz), (.092, .03, .062), mat(K.get('yanak', '#f08a7a'), 'ten'), bas, (0, 0, s * .62))
        def ys(): top((s * (gx + .03), gy - r * .74, gz - r * .86), (r * .62, r * .22, r * .20), mat('#dff3ff', 'cam'), bas); top((s * (gx + .075), yuz(gx + .075, gz - r * 1.5) - .012, gz - r * 1.55), (.026, .02, .036), mat('#dff3ff', 'cam'), bas)
        R['yas'] += yeni(ys)
    az = K.get('agiz_z', -.255); ay = lambda x, z: yuz(x, z) - .004; dk = mat('#7c1f24', 'kil', .5); ci = mat('#5a2622', 'kil', .5)
    def acik(gw, gh, dis):
        top((0, ay(0, az) + .035, az), (gw, .06, gh), dk, bas)
        if dis: kutu((0, ay(0, az) - .012, az + gh * .62), (gw * 1.15, .03, gh * .42), mat('#fffaf0', 'goz'), bas, yv=.012); top((0, ay(0, az) - .008, az - gh * .55), (gw * .62, .03, gh * .38), mat('#f0817c', 'ten'), bas)
    def cizgi(e, g): sosis([(-g, ay(g, az), az + e, .009), (-g * .5, ay(g * .5, az), az + e * .05, .015), (g * .5, ay(g * .5, az), az + e * .05, .015), (g, ay(g, az), az + e, .009)], ci, bas)
    R['agiz'] = {a: yeni(lambda f=f: f()) for a, f in dict(gul=lambda: cizgi(.062, .125), tebes=lambda: cizgi(.03, .10), duz=lambda: cizgi(.004, .08), uzgun=lambda: cizgi(-.030, .08), a1=lambda: acik(.085, .040, 0), a2=lambda: acik(.112, .072, 1), o=lambda: acik(.056, .062, 0), kahkaha=lambda: acik(.135, .095, 1)).items()}
    U = mat(K['ust'], 'kumas'); bw = K.get('govde', .43); L = [top((0, .06, .86), (bw, .36, .50)), top((0, .05, 1.20), (bw * .80, .29, .26))]; birles(L, U, .035, 12, kok); halka((0, .03, 1.40), .19, .06, mat(K.get('yaka', K['ust']), 'kumas'), kok); R['kol'] = []; R['el'] = []; R['bw'] = bw
    for i, s in enumerate((-1, 1)):
        (ex, ey, ez), (hx, hy, hz), rot = K['kol'][i][:3]; O = yeni(lambda: sosis([(s * bw * .72, .04, 1.21, .125), (ex, ey, ez, .118), (hx, hy, hz, .10)], U, kok)); cv = [o for o in O if o.type == 'CURVE'][0]; uc = [o for o in O if o.type == 'MESH'][1]
        gb = bos((hx, hy, hz), kok, rot); halka((0, 0, 0), .088, .034, U, gb); LL = [top((0, 0, -.10), (.105, .085, .115)), top((-s * .10, -.03, -.07), (.042, .042, .062))] + [top((x, -.015, -.195), (.038, .042, .05)) for x in (-.062, 0, .062)]; e = birles(LL, T, .016, 6); e.parent = gb; R['el'].append(gb); R['kol'].append((cv, uc, gb))
    return R
DK.kisi = kisi
SOL = ((-.62, -.22, 1.02), (-.30, -.60, 1.10), (-1.45, 0, .3)); SAG = ((.62, -.22, 1.02), (.30, -.60, 1.10), (-1.45, 0, -.3))
def poz(R, agiz='gul', bx=0, by=0, goz=1, kirp=False, kas=(0, 0), eg=(0, 0, 0), dz=0, dx=0, dy=0, kol=(SOL, SAG), yas=False, yon=None):
    """kas=(eğim,yükseklik): eğim + üzgün/yumuşak (iç uç yukarı), - kızgın. goz: göz açıklığı .4-1.15"""
    R['kok'].location = R['loc'] + V((dx, dy, dz)); R['kok'].rotation_euler = (0, 0, R['yon'] if yon is None else yon); R['bas'].rotation_euler = eg; r = R['r']
    for a, L in R['agiz'].items():
        for o in L: o.hide_render = a != agiz
    for o in R['acikg']: o.hide_render = kirp
    for o in R['kapal']: o.hide_render = not kirp
    for o in R['yas']: o.hide_render = not yas or kirp
    for g in R['goz']: g.scale = (1, 1, goz)
    for q, x0 in R['bebek']: q.location = (x0 + bx * r, 0, by * r)
    for e, s, z in R['kas']: e.location.z = z + kas[1]; e.rotation_euler = (0, s * kas[0], 0)
    for (cv, uc, gb), (e, h, rot) in zip(R['kol'], kol):
        P = cv.data.splines[0].bezier_points
        for p, q in ((P[1], e), (P[2], h)): p.co = q; p.handle_left_type = p.handle_right_type = 'AUTO'
        uc.location = h; gb.location = h; gb.rotation_euler = rot
yy = lambda k: (lambda k: k * k * (3 - 2 * k))(max(0, min(1, k)))
ara = lambda a, b, k: tuple(ara(x, y, k) if hasattr(x, '__len__') else x + (y - x) * k for x, y in zip(a, b))
