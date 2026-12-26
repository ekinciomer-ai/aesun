# mix.py (Kapanmayan Hat): anlatım + kendi Müzik Üret parçamız + kodla üretilmiş efektler. Hazır kayıt yok.
#   python3 -I mix.py <hikaye_klasörü>   Okur: voice/voice.wav, audio/cues.json, audio/muzik.mp3
import sys, json, subprocess, pathlib
import numpy as np
SR = 48000; story = pathlib.Path(sys.argv[1]); J = json.load(open(story / 'audio/cues.json', encoding='utf-8')); DUR = J['DUR']; N = int(DUR * SR); rng = np.random.default_rng(4)
W = {}
for w in json.load(open(story / 'voice/words.json', encoding='utf-8'))['words']: q = W.setdefault(w['part'], [w['start'], w['end']]); q[1] = w['end']
def load(p): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', str(p), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).astype(float)
def band(x, lo, hi): X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(X / (1 + (lo / np.maximum(f, 1)) ** 4) / (1 + (f / hi) ** 4), len(x))
def put(b, t, x, g=1.):
    i = int(t * SR); j = min(len(b), i + len(x))
    if 0 <= i < j: b[i:j] += x[:j - i] * g
T = lambda d: np.arange(int(d * SR)) / SR
def ring(far=False):                                    # ev telefonu gibi yumuşak zil: 20 vuruş/sn, iki küçük çan + komodinde titreşim
    d = 1.25; t = T(d); x = np.zeros(len(t))
    for k in range(int((d - .3) * 20)):
        s = T(.32); f = 1180 if k % 2 else 1395
        put(x, k / 20, sum(a * np.sin(2 * np.pi * f * m * s) * np.exp(-s * q) for m, a, q in ((1, 1, 13), (2.71, .3, 22), (4.2, .1, 40))), .32)
    x *= np.minimum(1, (d - t) / .15); buzz = np.sign(np.sin(2 * np.pi * 150 * t)) * (t < .95); x = band(x, 300, 1300 if far else 5200) + band(buzz, 90, 700) * (0 if far else .16)
    return x * (.55 if far else 1)
def card(): s = T(.16); return band(rng.standard_normal(len(s)), 250, 2600) * np.exp(-s * 45) + .7 * np.sin(2 * np.pi * 130 * s) * np.exp(-s * 40)
def drawer(): s = T(.55); x = band(rng.standard_normal(len(s)), 120, 900) * np.sin(np.pi * s / .55) ** 1.5 * .5; put(x, .43, card(), 1.); return x
fx = np.zeros(N); quiet = np.ones(N)
for c in J['cues']:
    if c['type'] == 'ring': put(fx, c['t'], ring(c.get('far')), .20)
    if c['type'] == 'card': put(fx, c['t'] + .3, card(), .30)
    if c['type'] == 'drawer': put(fx, c['t'], drawer(), .32)
def amb(a, b, x, g): n = int((b - a) * SR); t = np.arange(n) / SR; put(fx, a, x[:n] * np.minimum(1, np.minimum(t / .6, (b - a - t) / .6)), g)
a, b = W['P05'][0], W['P07'][1] + .5; t = T(b - a + .1); amb(a, b, np.sin(2 * np.pi * 4200 * t) * (np.sin(2 * np.pi * 27 * t) > .5) * (np.sin(2 * np.pi * .8 * t) > 0), .012)   # gece: uzak cırcır böceği
a, b = W['P11'][0], W['P12'][0]; g = np.zeros(int((b - a + .5) * SR)); u = .3                                                                                              # bahçe: kuşlar
while u < b - a - .5:
    f = rng.uniform(2500, 3900)
    for k in range(rng.integers(2, 5)): s = T(.075); put(g, u + k * .1, np.sin(2 * np.pi * np.cumsum(np.linspace(f, f * 1.25, len(s))) / SR) * np.sin(np.pi * s / .075) ** 2)
    u += rng.uniform(.6, 1.3)
amb(a, b, g, .05)
v = load(story / 'voice/voice.wav'); v = np.pad(v, (0, max(0, N - len(v))))[:N]; rms = lambda x: np.sqrt(np.mean(x[np.abs(x) > 1e-3] ** 2))
m = load(story / 'audio/muzik.mp3'); F = 3 * SR
while len(m) < N: r = np.linspace(0, 1, F); m = np.r_[m[:-F], m[-F:] * np.sqrt(1 - r) + m[:F] * np.sqrt(r), m[F:]]
m = m[:N] * rms(v) / rms(m) * 10 ** (-15 / 20); k = int(.3 * SR); act = np.convolve((np.abs(v) > .02).astype(float), np.ones(k) / k, 'same'); m *= 1 - .4 * np.clip(act * 1.6, 0, 1)
e = W['P09'][1]; tt = np.arange(N) / SR; m *= np.minimum(1, tt / 1.5) * (1 - .75 * np.exp(-((tt - (e + .45)) / .5) ** 2)) * np.minimum(1, (DUR - tt) / 2.)                       # babanın cümlesinden sonra bir nefes sessizlik
mix = v + m + fx * rms(v) / .12; print("dB  muzik/ses", round(20*np.log10(rms(m)/rms(v)),1), " zil/ses", round(20*np.log10(rms(fx[:int(1.2*SR)])*rms(v)/.12/rms(v)),1)); o = story / 'audio/premix.wav'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', str(o)], input=(mix / np.abs(mix).max() * .7).astype(np.float32).tobytes(), check=True)
import re
def olc(af): return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(o), '-af', af + 'ebur128=framelog=quiet', '-f', 'null', '-'], capture_output=True, text=True).stderr)[-1])
S = 'pan=stereo|c0=c0|c1=c0,'; G = -14 - olc(S); Z = lambda g: S + f'volume={g:.2f}dB,aresample=192000,alimiter=limit=0.708:attack=3:release=60:level=disabled,aresample=48000'
for _ in range(3): G += -14 - olc(Z(G) + ',')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(o), '-af', Z(G), '-ac', '2', '-c:a', 'pcm_s16le', str(story / 'audio/mix.wav')], check=True); print('OK', DUR, 'LUFS', round(olc(Z(G) + ','), 1))
