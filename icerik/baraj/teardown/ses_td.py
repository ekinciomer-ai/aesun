"""Teardown sahnesinin sesi + ana miksajın araya ekleme ile yeniden kurulması.
python3 ses_td.py <ana_mix.wav> <vo.wav> T L <cikis.wav>"""
import sys, numpy as np, soundfile as sf
ana, vo_p, T, L, out = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
x, sr = sf.read(ana, always_2d=True)
v, sr2 = sf.read(vo_p, always_2d=True); assert sr2 == sr
v = v.mean(1)
n = int(round(L * sr)); t = np.arange(n) / sr
# yatak: alçak, yavaş dalgalanan pad (teknik çizim havası)
bed = (np.sin(2 * np.pi * 110 * t) * .5 + np.sin(2 * np.pi * 164.8 * t) * .35 + np.sin(2 * np.pi * 220.5 * t) * .2) * (0.6 + .4 * np.sin(2 * np.pi * .25 * t))
bed *= 10 ** (-30 / 20)
# patlama anında hava sesi (whoosh) 1.5-2.7 sn
rng = np.random.default_rng(3); nz = rng.standard_normal(n)
from scipy.signal import butter, lfilter
b, a = butter(2, [300 / (sr / 2), 3000 / (sr / 2)], "band"); nz = lfilter(b, a, nz)
env = np.clip((t - 1.5) / .6, 0, 1) * np.clip((2.8 - t) / .6, 0, 1)
wh = nz * env * 10 ** (-20 / 20) / (np.abs(nz).max() + 1e-9) * 3
# etiket tıkları
tik = np.zeros(n)
n_et = 6; bas_e = 3.4; ara = max(.45, (L - bas_e - 1.2) / n_et)
for i in range(n_et):
    s0 = int((bas_e + i * ara) * sr); k = np.arange(int(.08 * sr))
    if s0 + len(k) < n: tik[s0:s0 + len(k)] += np.sin(2 * np.pi * 1800 * k / sr) * np.exp(-k / sr / .015) * 10 ** (-24 / 20)
td = bed + wh + tik
s0 = int(.35 * sr); m = min(len(v), n - s0); td[s0:s0 + m] += v[:m]
f = int(.2 * sr); td[:f] *= np.linspace(0, 1, f); td[-f:] *= np.linspace(1, 0, f)
td = np.stack([td, td], 1)
iT = int(round(T * sr)); A, B = x[:iT].copy(), x[iT:].copy()
g = int(.3 * sr); A[-g:] *= np.linspace(1, 0, g)[:, None]; B[:g] *= np.linspace(0, 1, g)[:, None]
y = np.concatenate([A, td, B])
y = np.clip(y, -1, 1)
sf.write(out, y, sr)
print(len(y) / sr)
