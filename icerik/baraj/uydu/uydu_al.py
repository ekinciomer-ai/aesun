"""Gerçek uydu görüntüsü: Copernicus Sentinel-2 L2A 'visual' (doğal renk, 10 m) — AWS açık veri (Element84 Earth Search).
Ticari kullanım serbest; atıf: "Contains modified Copernicus Sentinel data <yıl>".
kullanım: uydu_al.py <klasör (içinde dem meta.json)> [hedef_çözünürlük_m]
DEM ile aynı merkez ve kapsam; kuzey yukarı. Çıktı: uydu.jpg, uydu.json"""
import sys, os, json, math, urllib.request, datetime
import numpy as np, rasterio
from rasterio.windows import from_bounds
from pyproj import Transformer
from PIL import Image
D = sys.argv[1]; RES = float(sys.argv[2]) if len(sys.argv) > 2 else 10.
m = json.load(open(os.path.join(D, 'meta.json')))
lat0, lon0, N, STEP = m['lat'], m['lon'], m['N'], m['adim_m']
R = (N // 2) * STEP
M = int(2 * R / RES) + 1
xs = (np.arange(M) - M // 2) * RES; ys = (M // 2 - np.arange(M)) * RES
mlat = 111320.; mlon = 111320. * math.cos(math.radians(lat0))
LON = lon0 + xs[None, :] / mlon + 0 * ys[:, None]; LAT = lat0 + ys[:, None] / mlat + 0 * xs[None, :]
bbox = [float(LON.min()), float(LAT.min()), float(LON.max()), float(LAT.max())]
bugun = datetime.date.today()
q = {"collections": ["sentinel-2-l2a"], "bbox": bbox, "limit": 100,
     "datetime": f"{bugun.year - 3}-01-01T00:00:00Z/{bugun.isoformat()}T00:00:00Z",
     "query": {"eo:cloud_cover": {"lt": 8}}, "sortby": [{"field": "properties.datetime", "direction": "desc"}]}
req = urllib.request.Request("https://earth-search.aws.element84.com/v1/search", data=json.dumps(q).encode(),
                             headers={"Content-Type": "application/json", "User-Agent": "aesun-baraj/1.0"})
items = json.load(urllib.request.urlopen(req, timeout=60))['features']
def ay_puan(it):   # karsız / yeşil mevsim önceliği
    mo = int(it['properties']['datetime'][5:7])
    if lat0 > 23: iyi = mo in (6, 7, 8, 9, 10)
    elif lat0 < -23: iyi = mo in (12, 1, 2, 3, 4)
    else: iyi = True
    return (0 if iyi else 1, it['properties'].get('eo:cloud_cover', 50))
items.sort(key=ay_puan)
print('NOT: aday sahne', len(items))
out = np.zeros((M, M, 3), np.uint8); dolu = np.zeros((M, M), bool); kul = []
for it in items:
    if dolu.mean() > .997: break
    href = it['assets'].get('visual', {}).get('href')
    if not href: continue
    try:
        with rasterio.open(href) as src:
            tr = Transformer.from_crs("EPSG:4326", src.crs, always_xy=True)
            X, Y = tr.transform(LON, LAT)
            w = from_bounds(X.min() - 20, Y.min() - 20, X.max() + 20, Y.max() + 20, src.transform)
            a = src.read(window=w, boundless=True, fill_value=0)   # (3, h, w)
            wt = src.window_transform(w)
    except Exception as e:
        print('NOT: okunamadı', it['id'], e); continue
    col = ((X - wt.c) / wt.a).astype(np.float32); row = ((Y - wt.f) / wt.e).astype(np.float32)
    c0 = np.clip(col.astype(int), 0, a.shape[2] - 1); r0 = np.clip(row.astype(int), 0, a.shape[1] - 1)
    v = a[:, r0, c0].transpose(1, 2, 0)
    gecerli = (v.max(2) > 0) & (v.min(2) < 250) & ~dolu
    if gecerli.sum() < 1000: continue
    out[gecerli] = v[gecerli]; dolu |= gecerli
    kul.append(it['properties']['datetime'][:10]); print('NOT: kullanıldı', it['id'], round(float(dolu.mean()) * 100, 1), '%')
# hafif kontrast ve doygunluk (TCI biraz soluk)
f = out.astype(np.float32)
lo, hi = np.percentile(f, 1), np.percentile(f, 99.5)
f = np.clip((f - lo) / (hi - lo + 1e-6), 0, 1) ** .92
g = f.mean(2, keepdims=True); f = np.clip(g + (f - g) * 1.15, 0, 1)
Image.fromarray((f * 255).astype(np.uint8)).save(os.path.join(D, 'uydu.jpg'), quality=88)
Image.fromarray((f * 255).astype(np.uint8)).resize((600, 600)).save(os.path.join(D, 'uydu_kontrol.jpg'), quality=85)
yil = sorted(set(k[:4] for k in kul))
json.dump({'cozunurluk_m': RES, 'M': M, 'tarihler': kul, 'doluluk': float(dolu.mean()),
           'atif': f"Contains modified Copernicus Sentinel data {', '.join(yil)}"}, open(os.path.join(D, 'uydu.json'), 'w'), ensure_ascii=False, indent=1)
print('NOT: uydu', M, 'x', M, 'doluluk', round(float(dolu.mean()) * 100, 1), '% tarihler', kul)
