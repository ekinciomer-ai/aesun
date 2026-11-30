# Toprak Uğruna pilot — kodla üretilen telifsiz müzik + efekt (numpy), sesin altına ducking ile.
# Haber/magazin bülteni dili: jenerik vuruşu, gerilim nabzı, hızlı whoosh'lar, darbe + çınlama.
#   python3 mix.py <story_dir>  ->  audio/mix.wav  (-14 LUFS)
import sys, json, subprocess, pathlib
import numpy as np

SR = 48000
story = pathlib.Path(sys.argv[1])
cues = json.load(open(story / 'audio' / 'cues.json', encoding='utf-8'))
W = json.load(open(story / 'voice' / 'words.json', encoding='utf-8'))['words']
DUR = cues['DUR']; N = int(DUR * SR); rng = np.random.default_rng(11)
part = {}
for w in W:
    p = part.setdefault(w['part'], [w['start'], w['end']]); p[0] = min(p[0], w['start']); p[1] = max(p[1], w['end'])
PS = lambda k: part[f'P{k:02d}'][0]; PE = lambda k: part[f'P{k:02d}'][1]

def load(p):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(p), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()
def save(p, x):
    st = np.stack([x, x], 1) if x.ndim == 1 else x
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', str(p)], input=np.clip(st, -1, 1).astype(np.float32).tobytes(), check=True)
def band(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); m = 1 / (1 + (lo / np.maximum(f, 1)) ** 4) / (1 + (f / hi) ** 4); return np.fft.irfft(X * m, len(x))
def ad(n, a, d): t = np.arange(n) / SR; return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / max(d, 1e-4))
def put(buf, t, x, g=1.0):
    i = int(t * SR); j = min(len(buf), i + len(x))
    if 0 <= i < len(buf) and j > i: buf[i:j] += x[:j - i] * g
HZ = lambda n: 440 * 2 ** (n / 12)          # n: A4'e göre yarım ses
def tone(f, d, harm=(1, .5, .25), a=.01, dec=None):
    n = int(d * SR); t = np.arange(n) / SR; x = sum(h * np.sin(2 * np.pi * f * (k + 1) * t) for k, h in enumerate(harm))
    return x * ad(n, a, dec or d * .6)
def pad(f, d, amp=1):
    n = int(d * SR); t = np.arange(n) / SR
    x = sum(np.sin(2 * np.pi * f * m * t + np.sin(t * .7 + m) * .4) for m in (1, 1.003, 2.001, 3.0)) / 4
    e = np.minimum(1, t / 1.2) * np.minimum(1, (d - t) / 1.2); return x * e * amp
def noise(d): return rng.standard_normal(int(d * SR))
def piano(f, d=1.6): return tone(f, d, (1, .45, .2, .08), .004, .55)
def kick():
    n = int(.5 * SR); t = np.arange(n) / SR; return np.sin(2 * np.pi * (45 + 90 * np.exp(-t * 28)) * t) * ad(n, .001, .22)
def whoosh(d=.45):
    n = int(d * SR); x = band(noise(d), 300, 5000); t = np.arange(n) / SR; return x * np.sin(np.pi * t / d) ** 2 * .5
def hit():
    x = band(noise(.6), 80, 900) * ad(int(.6 * SR), .002, .18) * .6; k = kick(); x[:len(k)] += k * 1.1; return x
def sting():   # haber jeneriği: alçak darbe + parlak çınlama akoru
    x = np.zeros(int(2.4 * SR)); k = kick(); x[:len(k)] += k * 1.2
    for n in (-21, -9, -2, 3, 7): y = tone(HZ(n), 2.4, (1, .6, .3, .15), .003, .8); x[:len(y)] += y[:len(x)] * .18
    return x
def ping(): return tone(HZ(27), 1.2, (1, .2), .001, .35) * .35
def door():   # ahşap kapı gıcırtısı: kayan frekans + sürtünme
    d = 1.3; n = int(d * SR); t = np.arange(n) / SR; f = 380 + 260 * np.sin(t * 2.2) + 120 * np.sin(t * 9)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * (1 + .5 * np.sign(np.sin(2 * np.pi * 60 * t))) * .25
    return band(x + band(noise(d), 200, 2000) * .15, 150, 3500) * np.minimum(1, t / .1) * np.minimum(1, (d - t) / .2)
def boom():
    x = band(noise(1.7), 30, 200) * ad(int(1.7 * SR), .01, .6) * 1.2; k = kick(); x[:len(k)] += k * 1.5; return x
def heart(t0, t1, g):   # nabız: çift vuruş
    t = t0
    while t < t1: put(music, t, kick(), g); put(music, t + .22, kick(), g * .6); t += .9

music = np.zeros(N); sfx = np.zeros(N)
# 1) kanca: alçak D drone + seyrek piyano (gerilim)
put(music, 0, pad(HZ(-31), PE(1) + .5, .55))
for i, n in enumerate([5, 3, 1, 0]): put(music, .6 + i * 2.6, piano(HZ(n - 12)), .5)
# 2) başlık: haber jeneriği
put(sfx, PS(2) + .05, sting(), .9)
# 3) ahır: nabız + koyu drone
put(music, PS(3), pad(HZ(-34), PE(4) - PS(3) + 1, .6)); heart(PS(3) + .4, PE(4), .55)
# 4) avlu bayram sabahı: sıcak, umutlu ama tedirgin (D minör -> F majör pad, hafif piyano)
put(music, PS(5), pad(HZ(-27), PE(11) - PS(5) + 1, .35))
mel = [5, 8, 7, 5, 3, 5, 0, 3]
t = PS(5) + .5; k = 0
while t < PE(11):
    put(music, t, piano(HZ(mel[k % len(mel)] - 7), 1.4), .32); t += 1.6; k += 1
# 5) çeşme + kapı: yükselen gerilim, sonra sessizlik ve darbe
put(music, PS(12), pad(HZ(-31), PE(13) - PS(12) + 1.5, .55)); heart(PS(12) + .3, PE(13) - .4, .45)
# efektler
for c in cues['cues']:
    ty, t = c['type'], c['t']
    if ty == 'whoosh': put(sfx, t - .2, whoosh(), .6)
    elif ty == 'hit': put(sfx, t, hit(), .9); put(sfx, t, ping(), .7)
    elif ty == 'pop': put(sfx, t, tone(HZ(15), .25, (1, .4), .001, .06), .35)
    elif ty == 'door': put(sfx, t, door(), .8)
    elif ty == 'boom': put(sfx, t, boom(), 1.0)
# son: donan karede müzik kesilir, tek alçak nota çınlar
fz = cues['cues'][-1]['t']
music[int((fz + .1) * SR):] *= np.exp(-np.arange(N - int((fz + .1) * SR)) / SR / .25)
put(music, fz + .2, piano(HZ(-22), 2.5), .7)

vp = story / 'voice' / 'voice.wav'; vp = vp if vp.exists() else story / 'voice' / 'voice.m4a'
voice = load(vp); voice = np.pad(voice, (0, max(0, N - len(voice))))[:N]
def rms(x): return np.sqrt(np.mean(x ** 2) + 1e-12)
venv = np.convolve(np.abs(voice), np.ones(int(.25 * SR)) / int(.25 * SR), 'same')
duck = 1 - .55 * np.clip(venv / (venv.max() * .25 + 1e-9), 0, 1)
vr = rms(voice[voice != 0]) if (voice != 0).any() else .1
music *= (vr / rms(music)) * 10 ** (-15 / 20)
sfx *= (vr / (np.abs(sfx).max() + 1e-9)) * 2.2
mix = voice + music * duck + sfx
save(story / 'audio' / 'premix.wav', mix)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(story / 'audio' / 'premix.wav'), '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', str(story / 'audio' / 'mix.wav')], check=True)
print('mix ok', round(DUR, 1), 'sn')
