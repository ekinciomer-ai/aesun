import numpy as np, torch
from skimage.measure import marching_cubes as _mc
def marching_cubes(vol, esik):
    v, f, _, _ = _mc(vol.detach().cpu().numpy(), level=float(esik))
    # torchmcubes köşeleri ters eksen sırasıyla verir
    return torch.from_numpy(v[:, ::-1].copy()).float(), torch.from_numpy(f.astype(np.int64))
