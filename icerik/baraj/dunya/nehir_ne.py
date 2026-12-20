"""Natural Earth (kamu malı) 1:10m nehir hatlarından, kaba referans çizgisine göre sıralı tek parça nehir yolu üretir."""
import json, math, sys
NE = json.load(open(sys.argv[1]))
def lines(names, ref, tol=.6):
    out = []
    for f in NE['features']:
        if f['properties'].get('name') not in names: continue
        g = f['geometry']; L = g['coordinates'] if g['type'] == 'MultiLineString' else [g['coordinates']]
        for l in L:
            if min(min(math.dist(p, r) for r in ref) for p in l[::max(1, len(l) // 10)]) < tol: out.append(l)
    return out
def param(p, ref):
    best = (1e9, 0)
    for i in range(len(ref) - 1):
        a, b = ref[i], ref[i + 1]; dx, dy = b[0] - a[0], b[1] - a[1]; L2 = dx * dx + dy * dy or 1e-9
        t = max(0, min(1, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / L2)); q = (a[0] + t * dx, a[1] + t * dy)
        d = math.dist(p, q)
        if d < best[0]: best = (d, i + t)
    return best[1]
def uzak(p, ref):
    best = 1e9
    for i in range(len(ref) - 1):
        a, b = ref[i], ref[i + 1]; dx, dy = b[0] - a[0], b[1] - a[1]; L2 = dx * dx + dy * dy or 1e-9
        t = max(0, min(1, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / L2)); best = min(best, math.dist(p, (a[0] + t * dx, a[1] + t * dy)))
    return best
def yol(names, ref, adim=.02):
    parcalar = []
    for l in lines(names, ref):
        a, b = param(l[0], ref), param(l[-1], ref)
        if b < a: l = l[::-1]; a, b = b, a
        parcalar.append((a, b, l))
    parcalar.sort(key=lambda x: x[0])
    pts = []; uc = -1
    for a, b, l in parcalar:
        if b <= uc + 1e-3: continue          # tamamen önceki parçanın içinde (kol/ada)
        for p in l:
            if param(p, ref) < uc - .02 or uzak(p, ref) > .8: continue
            if not pts or math.dist(pts[-1], p) >= adim: pts.append([round(p[0], 3), round(p[1], 3)])
        uc = max(uc, b)
    return pts
if __name__ == '__main__':
    j = json.loads(sys.argv[2]); print(json.dumps(yol(j['ad'], j['ref'])))
