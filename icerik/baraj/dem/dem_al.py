"""Baraj bölgesi gerçek yükseklik verisi: Copernicus DEM GLO-30 (AWS açık veri, ticari kullanım serbest, atıf gerekli).
kullanım: dem_al.py <wiki_başlık> <çıktı_klasörü> [yarıçap_km]
Çıktı: dem.png (16 bit, dm cinsinden yükseklik, kuzey yukarı, 25 m aralık, merkez = baraj), meta.json"""
import sys, json, math, os, urllib.request, urllib.parse
import numpy as np, rasterio
from rasterio.enums import Resampling
T, OUT = sys.argv[1], sys.argv[2]; R = float(sys.argv[3]) if len(sys.argv) > 3 else 12.
os.makedirs(OUT, exist_ok=True)
import re as _re
if _re.fullmatch(r"-?[0-9.]+,-?[0-9.]+", T):
    lat0, lon0 = map(float, T.split(','))
else:
    u = 'https://en.wikipedia.org/w/api.php?' + urllib.parse.urlencode({'action': 'query', 'prop': 'coordinates', 'titles': T, 'format': 'json', 'redirects': 1})
    d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'aesun-baraj/1.0'})))
    c = list(d['query']['pages'].values())[0]['coordinates'][0]; lat0, lon0 = c['lat'], c['lon']
print('NOT: koordinat', T, lat0, lon0)
STEP = 25.; N = int(2 * R * 1000 / STEP) + 1
xs = (np.arange(N) - N // 2) * STEP           # doğu (m)
ys = (N // 2 - np.arange(N)) * STEP           # kuzey (m), satır 0 = kuzey
mlat = 111320.; mlon = 111320. * math.cos(math.radians(lat0))
LON = lon0 + xs[None, :] / mlon + 0 * ys[:, None]; LAT = lat0 + ys[:, None] / mlat + 0 * xs[None, :]
Z = np.full((N, N), np.nan, np.float32)
for la in range(math.floor(LAT.min()), math.floor(LAT.max()) + 1):
    for lo in range(math.floor(LON.min()), math.floor(LON.max()) + 1):
        nm = f"Copernicus_DSM_COG_10_{'N' if la >= 0 else 'S'}{abs(la):02d}_00_{'E' if lo >= 0 else 'W'}{abs(lo):03d}_00_DEM"
        url = f"https://copernicus-dem-30m.s3.amazonaws.com/{nm}/{nm}.tif"
        try:
            with rasterio.open(url) as src:
                a = src.read(1).astype(np.float32); tr = src.transform
        except Exception as e:
            print('NOT: karo yok', nm, e); continue
        m = (LAT >= la) & (LAT < la + 1) & (LON >= lo) & (LON < lo + 1)
        col = (LON[m] - tr.c) / tr.a; row = (LAT[m] - tr.f) / tr.e
        c0 = np.clip(np.floor(col).astype(int), 0, a.shape[1] - 2); r0 = np.clip(np.floor(row).astype(int), 0, a.shape[0] - 2)
        fx = np.clip(col - c0, 0, 1); fy = np.clip(row - r0, 0, 1)
        v = (a[r0, c0] * (1 - fx) * (1 - fy) + a[r0, c0 + 1] * fx * (1 - fy) + a[r0 + 1, c0] * (1 - fx) * fy + a[r0 + 1, c0 + 1] * fx * fy)
        Z[m] = v
Z = np.nan_to_num(Z, nan=float(np.nanmin(Z)))
from PIL import Image
Image.fromarray(np.clip(Z * 10, 0, 65535).astype(np.uint16)).save(os.path.join(OUT, 'dem.png'))
json.dump({'baslik': T, 'lat': lat0, 'lon': lon0, 'adim_m': STEP, 'N': N, 'min': float(Z.min()), 'max': float(Z.max()),
           'merkez_m': float(Z[N // 2, N // 2]), 'kaynak': 'Copernicus DEM GLO-30 (© DLR e.V. 2010-2014 ve © Airbus Defence and Space GmbH 2014-2018, Copernicus kapsamında AB ve ESA tarafından sağlanmıştır)'},
          open(os.path.join(OUT, 'meta.json'), 'w'), ensure_ascii=False, indent=1)
# kontrol görüntüsü
g = (Z - Z.min()) / (Z.max() - Z.min() + 1e-6)
Image.fromarray((g * 255).astype(np.uint8)).resize((600, 600)).save(os.path.join(OUT, 'kontrol.png'))
print('NOT: dem', N, 'x', N, 'min', Z.min(), 'max', Z.max(), 'merkez', Z[N // 2, N // 2])
