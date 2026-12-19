"""Gerçek arazi (Copernicus DEM) → sahne ızgarası.
Sahne: 1 birim = 10 m; baraj merkezde, akış yönü three +z (Blender -Y), sahne y = (kot - B0)/10.
Göl tabanı DEM'de düz su yüzeyi olduğu için göl ve gövde alanı oyularak baraj öncesi vadi canlandırılır."""
import json, os, math
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

class DEM:
    def __init__(self, klasor, crest_m=1800., govde_h=169., kayma=(0., 0.)):
        meta = json.load(open(os.path.join(klasor, 'meta.json')))
        Z = np.asarray(Image.open(os.path.join(klasor, 'dem.png')), np.float32) / 10.
        Z = ndi.zoom(Z, .5, order=1)                       # 50 m aralık
        self.step = meta['adim_m'] * 2; n = Z.shape[0]; c = n // 2
        st = self.step
        E = (np.arange(n) - c)[None, :] * st + 0 * Z; Nn = (c - np.arange(n))[:, None] * st + 0 * Z
        E = E - kayma[0]; Nn = Nn - kayma[1]
        # akış yönü: 1,5 km halkada en düşük nokta = mansap
        r = np.hypot(E, Nn); ring = (r > 1200) & (r < 1800)
        k = np.argmin(np.where(ring, Z, 1e9)); d = np.array([E.flat[k], Nn.flat[k]]); d /= np.linalg.norm(d)
        ex = np.array([d[1], -d[0]])                       # baraj ekseni
        A = E * ex[0] + Nn * ex[1]; Bf = E * d[0] + Nn * d[1]   # eksen boyunca / akış boyunca (m)
        self.d, self.ex = d, ex
        # mansap yatak kotu
        sel = (Bf > 300) & (Bf < 2000) & (np.abs(A) < 500)
        B0 = float(np.percentile(Z[sel], 3)); self.B0 = B0
        # göl (DEM'de düz su yüzeyi) var mı? memba bölgesindeki düz piksellerin baskın kotu
        gy0, gx0 = np.gradient(Z, st); flat0 = np.hypot(gx0, gy0) < .002
        reg = (Bf < -600) & (Bf > -4000) & (np.abs(A) < 2500) & flat0 & (Z > B0 + 40)
        lakeL = None; lake = np.zeros_like(Z, bool)
        if reg.sum() > 400:
            v = np.round(Z[reg]); vals, cnt = np.unique(v, return_counts=True); L_ = float(vals[np.argmax(cnt)])
            m = (np.abs(Z - L_) < 1.2) & flat0
            lab, _ = ndi.label(m); ids, cn = np.unique(lab[reg & m], return_counts=True)
            ids = ids[(ids > 0)]
            if len(ids):
                sz = ndi.sum(m, lab, ids); big = ids[sz > 2000]
                if len(big): lakeL = L_; lake = ndi.binary_fill_holes(np.isin(lab, big))
        crest = B0 + govde_h
        foot = (np.abs(A) < crest_m / 2 + 150) & (np.abs(Bf) < 650) & (Z <= crest + 8)
        carve = lake | foot
        dsh = np.zeros_like(Z)
        if carve.any():
            dsh = ndi.distance_transform_edt(carve) * st
            bed = B0 + np.where(Bf < 0, 1.3e-3, -1.3e-3) * np.hypot(A, Bf)
            top = np.minimum(Z, lakeL if lakeL else crest)
            Zc = np.where(carve, np.maximum(bed, top - .42 * dsh), Z)
            Zc = np.where(carve, ndi.gaussian_filter(Zc, 1.0), Zc)
        else:
            Zc = Z.copy()
        self.lakeL = lakeL if lakeL else None
        self.Zc, self.E, self.Nn = Zc, E, Nn
        self.n, self.c = n, c
        self.kayma = kayma
        # su (nehir) maskesi: vadi tabanı (yerel en düşük) + oyulmuş vadide orta çizgi
        lmin = ndi.minimum_filter(Zc, size=7)
        wm = (Zc <= lmin + 1.5) & (Zc < B0 + 35) & ~foot
        if lake.any():
            # oyulmuş göl vadisinde ana nehir: barajdan, gölün harita kenarındaki en geniş koluna en ucuz yol
            from skimage.graph import route_through_array
            wm = np.where(carve, False, wm)
            bd = np.zeros_like(lake); bd[:3, :] = bd[-3:, :] = bd[:, :3] = bd[:, -3:] = True
            cand = np.argwhere(lake & bd)
            if len(cand):
                e = cand[np.argmax(dsh[lake & bd])]
                st_ = np.argwhere(carve & (Bf < -500) & (Bf > -900) & (np.abs(A) < 300))
                s0 = st_[np.argmax(dsh[tuple(st_.T)])] if len(st_) else np.array([c, c])
                cost = np.where(carve, 1. / (dsh + 25.), 1.)
                path, _ = route_through_array(cost, tuple(s0), tuple(e), fully_connected=True, geometric=True)
                pm = np.zeros_like(lake); pr = np.array(path); pm[pr[:, 0], pr[:, 1]] = True
                # barajdan mansaba bağla
                f0 = np.argwhere(foot); 
                pm = ndi.binary_dilation(pm, iterations=1)
                wm = wm | pm | (foot & (Zc < B0 + 3))
                bedp = B0 + 1.3e-3 * np.hypot(A, Bf)
                ch = ndi.binary_dilation(pm, iterations=2)
                Zc = np.where(ch & carve, np.minimum(Zc, bedp - 1.5), Zc); self.Zc = Zc
        lab, nl = ndi.label(wm)
        if nl:
            sz = ndi.sum(wm, lab, range(1, nl + 1)); wm = np.isin(lab, 1 + np.nonzero(sz > 40)[0])
        wm = ndi.binary_dilation(wm, iterations=1)
        self.water = wm
        self.foot = foot

    def _pix(self, x, z):
        off_e = 10 * (x * self.ex[0] + z * self.d[0]) + self.kayma[0]
        off_n = 10 * (x * self.ex[1] + z * self.d[1]) + self.kayma[1]
        col = self.c + off_e / self.step; row = self.c - off_n / self.step
        return row, col

    def sample(self, arr, x, z, order=1):
        row, col = self._pix(np.asarray(x, float), np.asarray(z, float))
        return ndi.map_coordinates(arr.astype(np.float32), [row, col], order=order, mode='nearest')

    def height(self, x, z):
        return (self.sample(self.Zc, x, z) - self.B0) / 10.

    def mask(self, arr, x, z):
        return self.sample(arr.astype(np.float32), x, z, order=1) > .5

    def lake_level(self, final_default):
        return ((self.lakeL if self.lakeL else final_default) - self.B0) / 10.
