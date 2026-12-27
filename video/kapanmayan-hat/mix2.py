# mix2.py (hibrit sürüm): anlatım + annenin telesekreter kaydı + Müzik Üret parçası + kodla efektler. Hışırtı/tıs, vışh, din-don yok.
import json, os, re, subprocess, numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__))); src = open('mix.py', encoding='utf-8').read()
Z = json.load(open('hibrit/zaman.json')); PT = Z['parca']; DUR = Z['DUR']; SR = 48000; N = int(DUR * SR); W = PT; rng = np.random.default_rng(4)
exec(src[src.index('def load('):src.index('fx = np.zeros')])        # yükleyici, zil, çekmece
wt = lambda k, b: next(w['start'] for w in Z['words'] if w['part'] == k and w['word'].lower().startswith(b))
fx = np.zeros(N)
def bip(): s = T(.42); return np.sin(2 * np.pi * 880 * s) * np.minimum(1, np.minimum(s / .02, (.42 - s) / .05))
def vur(f=95, d=.22): s = T(d); return np.sin(2 * np.pi * f * s * (1 - .25 * s / d)) * np.exp(-s * 22)
def kalem(): s = T(.3); return np.sin(2 * np.pi * np.cumsum(np.linspace(210, 150, len(s))) / SR) * np.sin(np.pi * s / .3) ** 2
for t, far in [(.05, 0), (PT['P01'][1] - 1.5, 0), (wt('P05', 'telefon') - .1, 1), (wt('P05', 'evimin') - .2, 0), (wt('P11', 'aradım') - .3, 1), (PT['P12'][1] + .5, 0)]: put(fx, t, ring(far), .19)
for b in ('kart', 'derg', 'kurs'): put(fx, wt('P02', b), kalem(), .22); put(fx, wt('P02', b) + .16, kalem(), .22)
put(fx, wt('P04', 'çekmece'), drawer(), .30)
for k in ('A1', 'A2'): put(fx, PT[k][1] + .14, bip(), .10)
put(fx, wt('P10', 'ödedim') - .02, vur(), .7); put(fx, PT['P08'][0] - .05, vur(120, .16), .3); put(fx, PT['P08'][0] + .3, vur(120, .16), .3)
exec(src[src.index('def amb('):src.index("a, b = W['P05'][0]")])
a, b = PT['P05'][0], PT['P06'][1]; t = T(b - a + .1); amb(a, b, np.sin(2 * np.pi * 4200 * t) * (np.sin(2 * np.pi * 27 * t) > .5) * (np.sin(2 * np.pi * .8 * t) > 0), .012)
for a, b in ((PT['P11'][0], PT['P11'][1] + .3), (PT['P13'][0], PT['P13'][1] + .8)):
    g = np.zeros(int((b - a + .5) * SR)); u = .3
    while u < b - a - .5:
        f = rng.uniform(2500, 3900)
        for k in range(rng.integers(2, 5)): s = T(.075); put(g, u + k * .1, np.sin(2 * np.pi * np.cumsum(np.linspace(f, f * 1.25, len(s))) / SR) * np.sin(np.pi * s / .075) ** 2)
        u += rng.uniform(.6, 1.3)
    amb(a, b, g, .05)
v = load('voice/voice.wav'); v = np.pad(v, (0, max(0, N - len(v))))[:N]; rms = lambda x: np.sqrt(np.mean(x[np.abs(x) > 1e-3] ** 2))
m = load('audio/muzik.mp3'); F = 4 * SR
while len(m) < N: r = np.linspace(0, 1, F); m = np.r_[m[:-F], m[-F:] * np.sqrt(1 - r) + m[:F] * np.sqrt(r), m[F:]]
tt = np.arange(N) / SR; m = m[:N] * rms(v) / rms(m) * 10 ** (-15 / 20); k = int(.3 * SR); act = np.convolve((np.abs(v) > .02).astype(float), np.ones(k) / k, 'same'); m *= 1 - .4 * np.clip(act * 1.6, 0, 1)
cuk = lambda c, w, d: 1 - d * np.exp(-((tt - c) / w) ** 2)
m *= np.minimum(1, tt / 1.5) * cuk(PT['P06'][1] + .1, .55, .85) * cuk(PT['P09'][1] + .35, .5, .7) * np.minimum(1, (DUR - tt) / 2.)     # annenin sesinden hemen önce sessizlik
mix = v + m + fx * rms(v) / .12; story = __import__('pathlib').Path('.'); o = 'audio/premix.wav'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', o], input=(mix / np.abs(mix).max() * .7).astype(np.float32).tobytes(), check=True)
exec(src[src.index('import re\ndef olc'):])
