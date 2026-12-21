"""Sıralama videosu sesi: kodla müzik yatağı + geçiş efektleri + anlatım (telifsiz, numpy).
python3 ses_sira.py <vo_klasörü (zaman.json + *.wav)> <çıkış.wav>"""
import json, sys, os, wave, numpy as np
from scipy.signal import butter, sosfilt
SR = 44100
VO = sys.argv[1]; OUT = sys.argv[2]
Z = json.load(open(os.path.join(VO, 'zaman.json'))); AD = Z['adlar']; D = Z['dur']
SEG = np.concatenate([[0], np.cumsum(D)]); T = float(SEG[-1]); N = int(SR * T)
rng = np.random.default_rng(7)
mus = np.zeros((N, 2)); fx = np.zeros((N, 2)); vo = np.zeros((N, 2)); t = np.arange(N) / SR
def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def bp(x, a, b): return sosfilt(butter(2, [a, b], 'band', fs=SR, output='sos'), x)
def add(buf, sig, at, g=1.0, pan=0.0):
    i = int(at * SR); j = min(N, i + len(sig))
    if i >= N or j <= i or i < 0: return
    s = sig[:j - i]; buf[i:j, 0] += s * g * (1 - pan * .5); buf[i:j, 1] += s * g * (1 + pan * .5)
m2f = lambda m: 440 * 2 ** ((m - 69) / 12)

# müzik: Am - F - C - G, 96 BPM, sıralama ilerledikçe yoğunlaşır
BPM = 96; bar = 4 * 60 / BPM
prog = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]
sev = np.interp(t, [0, SEG[1], SEG[-2], T - 2.5, T], [.55, .6, 1.0, 1.0, 0])
k = 0
while k * bar < T:
    ch = prog[k % 4]; st = k * bar; n = int(bar * SR * 1.05); tt = np.arange(n) / SR
    e = np.minimum(1, tt / .5) * np.minimum(1, (bar * 1.05 - tt) / .4)
    pad = sum(np.sin(2 * np.pi * m2f(m) * tt * (1 + d)) for m in ch for d in (-.002, .002)) / 6
    add(mus, lp(pad, 1600) * e, st, .22)
    add(mus, (np.sin(2 * np.pi * m2f(ch[0] - 24) * tt) + .3 * np.sin(2 * np.pi * m2f(ch[0] - 12) * tt)) * e, st, .3)
    for b in range(8):
        nn = int(.4 * SR); tq = np.arange(nn) / SR; m = ch[b % 3] + 12 + (12 if b in (3, 7) else 0)
        add(mus, np.sin(2 * np.pi * m2f(m) * tq) * np.exp(-tq * 7), st + b * bar / 8, .06, pan=(b % 2) * .6 - .3)
    for b in range(4):
        nn = int(.6 * SR); tq = np.arange(nn) / SR
        if b in (0, 2): add(mus, np.sin(2 * np.pi * np.cumsum(60 * np.exp(-tq * 4) + 42) / SR) * np.exp(-tq * 6), st + b * bar / 4, .5)
        else: add(mus, hp(rng.normal(0, 1, int(.12 * SR)), 1500) * np.exp(-np.arange(int(.12 * SR)) / SR * 30), st + b * bar / 4, .12)
        hh = hp(rng.normal(0, 1, int(.05 * SR)), 7000) * np.exp(-np.arange(int(.05 * SR)) / SR * 70)
        add(mus, hh, st + b * bar / 4 + bar / 8, .05)
    k += 1
mus *= sev[:, None]

def whoosh(d=.55):
    n = int(d * SR); x = rng.normal(0, 1, n); ph = np.sin(np.pi * np.arange(n) / n) ** 2; y = np.zeros(n); sg = 2048
    for i in range(0, n, sg):
        fc = 300 + 3500 * np.sin(np.pi * i / n); y[i:i + sg] = bp(x[i:i + sg], fc * .6, min(fc * 1.6, 18000))
    return y * ph
def boom(d=1.6):
    n = int(d * SR); tq = np.arange(n) / SR
    return np.sin(2 * np.pi * np.cumsum(55 * np.exp(-tq * 2) + 30) / SR) * np.exp(-tq * 2.4) + lp(rng.normal(0, 1, n), 200) * np.exp(-tq * 5) * .6
def tick(): n = int(.025 * SR); return np.sin(2 * np.pi * 2400 * np.arange(n) / SR) * np.exp(-np.arange(n) / SR * 160)
def ding():
    n = int(1.2 * SR); tq = np.arange(n) / SR
    return (np.sin(2 * np.pi * 1318 * tq) + .5 * np.sin(2 * np.pi * 1975 * tq)) * np.exp(-tq * 4)
def riser(d):
    n = int(d * SR); tq = np.arange(n) / SR; f = 200 + 1800 * (tq / d) ** 2
    return (bp(rng.normal(0, 1, n), 800, 6000) * .5 + np.sin(2 * np.pi * np.cumsum(f) / SR) * .3) * (tq / d) ** 2

add(fx, boom(), .05, .45)
for i in range(1, len(D)):
    add(fx, whoosh(), SEG[i] - .3, .4)
    if AD[i].startswith('S'):
        add(fx, boom(1.2), SEG[i] + .05, .4)
        for j in range(14): add(fx, tick(), SEG[i] + .5 + j * 1.3 / 14, .09)
        add(fx, ding() * .6, SEG[i] + 1.8, .14)
add(fx, riser(1.6), SEG[-2] - 1.6, .25)   # birinci öncesi gerilim
add(fx, ding(), SEG[-1] + .6, .22)

for i, a in enumerate(AD):
    w = wave.open(os.path.join(VO, a + '.wav')); ch = w.getnchannels(); fr = w.getframerate()
    x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    x = x.reshape(-1, ch).mean(1)
    if fr != SR: x = np.interp(np.arange(int(len(x) * SR / fr)) * fr / SR, np.arange(len(x)), x)
    add(vo, x, SEG[i] + .1, 1.0)
v = np.abs(vo).max(1); kk = int(SR * .3); env = np.convolve(v, np.ones(kk) / kk, 'same')
duck = np.convolve(np.where(env > .015, .42, 1.0), np.ones(int(SR * .25)) / int(SR * .25), 'same')
def norm(x, p): m = np.abs(x).max(); return x / m * p if m > 0 else x
o = norm(vo, .9) + norm(mus, .9) * .28 * duck[:, None] + norm(fx, .9) * .36 * (.6 + .4 * duck[:, None])
fo = int(SR * 2.0); o[-fo:] *= np.linspace(1, 0, fo)[:, None]
o = np.tanh(o * 1.1) / np.tanh(1.1); o = norm(o, .93)
with wave.open(OUT, 'wb') as f:
    f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((o * 32767).astype(np.int16).tobytes())
print('ses ok', round(T, 2))
