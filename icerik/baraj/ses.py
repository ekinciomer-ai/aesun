"""Atatürk Barajı: kodla müzik + ses efekti + anlatım miksi (telifsiz, numpy).
kullanım: ses.py <dur.json> <anlatim_onek> <cikti.wav>   (anlatım: <onek>00.wav ...)"""
import json, sys, os, wave, numpy as np
from scipy.signal import butter, sosfilt
SR = 44100
D = json.load(open(sys.argv[1])); ON = sys.argv[2]; OUT = sys.argv[3]
import os
K = int(os.environ.get('BARAJ_HARITA', '0'))
DA = D; SEGA = np.concatenate([[0], np.cumsum(DA)]); T = SEGA[-1] + 1.2; N = int(SR * T)
# efekt zaman çizelgesi eski (haritasız) bölüm numaralarıyla yazıldı: harita bölümlerini atla
D = [DA[0]] + list(DA[K + 1:]); SEG = np.array([SEGA[0]] + list(SEGA[K + 1:]))
rng = np.random.default_rng(5)
mus = np.zeros((N, 2)); fx = np.zeros((N, 2)); vo = np.zeros((N, 2))
t = np.arange(N) / SR
def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def bp(x, a, b): return sosfilt(butter(2, [a, b], 'band', fs=SR, output='sos'), x)
def add(buf, sig, at, g=1.0, pan=0.0):
    i = int(at * SR); j = min(N, i + len(sig))
    if i >= N or j <= i: return
    s = sig[:j - i]
    if s.ndim == 1: buf[i:j, 0] += s * g * (1 - pan * .5); buf[i:j, 1] += s * g * (1 + pan * .5)
    else: buf[i:j] += s * g
m2f = lambda m: 440 * 2 ** ((m - 69) / 12)

# ---- müzik: Dm - Bb - F - C, yavaş epik yatak, sona doğru yükselir ----
BPM = 84; bar = 4 * 60 / BPM
prog = [[50, 53, 57], [46, 50, 53], [41, 45, 48], [48, 52, 55]]
intensity = np.interp(t, [0, SEGA[1], SEG[1], SEG[4], SEG[6], SEG[8], SEG[9], T - 3, T], [.7, .4, .45, .6, .8, .95, 1, 1, 0])
k = 0
while k * bar < T:
    ch = prog[k % 4]; st = k * bar; n = int(bar * SR * 1.05); tt = np.arange(n) / SR
    e = np.minimum(1, tt / .6) * np.minimum(1, (bar * 1.05 - tt) / .5)
    pad = sum(np.sin(2 * np.pi * m2f(m + 12) * tt * (1 + d)) for m in ch for d in (-.002, .002)) / 6
    add(mus, lp(pad, 1800) * e, st, .22)
    bass = np.sin(2 * np.pi * m2f(ch[0] - 12) * tt) + .3 * np.sin(2 * np.pi * m2f(ch[0]) * tt)
    add(mus, bass * e, st, .28)
    # arpej (sekizlikler)
    for b in range(8):
        nn = int(.5 * SR); tq = np.arange(nn) / SR; m = ch[b % 3] + 24 + (12 if b in (3, 7) else 0)
        add(mus, np.sin(2 * np.pi * m2f(m) * tq) * np.exp(-tq * 6), st + b * bar / 8, .07, pan=(b % 2) * .6 - .3)
    # davul: timpani benzeri vuruş + hi-hat
    for b in range(4):
        nn = int(.9 * SR); tq = np.arange(nn) / SR
        if b in (0, 2):
            f = 70 * np.exp(-tq * 3) + 45
            add(mus, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tq * 5), st + b * bar / 4, .55)
        hh = hp(rng.normal(0, 1, int(.06 * SR)), 7000) * np.exp(-np.arange(int(.06 * SR)) / SR * 60)
        add(mus, hh, st + b * bar / 4 + bar / 8, .05)
    k += 1
mus *= intensity[:, None]

# ---- efektler ----
def whoosh(d=.6):
    n = int(d * SR); x = rng.normal(0, 1, n); ph = np.sin(np.pi * np.arange(n) / n) ** 2
    y = np.zeros(n); seg = 2048
    for i in range(0, n, seg):
        fc = 300 + 3500 * np.sin(np.pi * i / n); y[i:i + seg] = bp(x[i:i + seg], fc * .6, min(fc * 1.6, 18000))
    return y * ph
def boom(d=2.0):
    n = int(d * SR); tq = np.arange(n) / SR
    return (np.sin(2 * np.pi * np.cumsum(55 * np.exp(-tq * 2) + 30) / SR) * np.exp(-tq * 2.2) + lp(rng.normal(0, 1, n), 200) * np.exp(-tq * 4) * .6)
def rumble(d):
    n = int(d * SR); x = lp(rng.normal(0, 1, n), 140, 4) * 4; m = 1 + .3 * np.sin(2 * np.pi * 2.3 * np.arange(n) / SR)
    e = np.minimum(1, np.arange(n) / SR / .8) * np.minimum(1, (n - np.arange(n)) / SR / .8); return x * m * e
def water(d):
    n = int(d * SR); x = bp(rng.normal(0, 1, n), 400, 5000) + .6 * lp(rng.normal(0, 1, n), 300)
    e = np.minimum(1, np.arange(n) / SR / 1.2) * np.minimum(1, (n - np.arange(n)) / SR / 1.0); return x * e * .5
def wind(d):
    n = int(d * SR); x = bp(rng.normal(0, 1, n), 200, 1200); m = .6 + .4 * np.sin(2 * np.pi * .15 * np.arange(n) / SR)
    return x * m
def zap(d=.5):
    n = int(d * SR); tq = np.arange(n) / SR
    return (np.sign(np.sin(2 * np.pi * (120 + 40 * rng.normal(0, 1, n).cumsum() / n) * tq)) * .3 + hp(rng.normal(0, 1, n), 3000)) * np.exp(-tq * 7)
def tick(): n = int(.03 * SR); return np.sin(2 * np.pi * 2200 * np.arange(n) / SR) * np.exp(-np.arange(n) / SR * 150)
def ding():
    n = int(1.2 * SR); tq = np.arange(n) / SR
    return (np.sin(2 * np.pi * 1318 * tq) + .5 * np.sin(2 * np.pi * 1975 * tq)) * np.exp(-tq * 4)

add(fx, wind(T), 0, .05)
add(fx, boom(), .05, .5)
for s in SEGA[1:-1]: add(fx, whoosh(), s - .3, .35)
for j in range(1, K + 1): add(fx, ding() * .5, SEGA[j] + .3, .12)   # harita: işaret sesi
add(fx, water(D[1]), SEG[1], .10)                                   # nehir
add(fx, water(D[2] * .6), SEG[2] + D[2] * .4, .16, pan=-.6)         # tünele akış
add(fx, rumble(D[3] * .7), SEG[3] + D[3] * .3, .5)                  # kazı
add(fx, rumble(D[4] + D[5]), SEG[4], .7)                            # kamyonlar
for j in range(int(D[5] * 6)): add(fx, tick(), SEG[5] + j / 6, .10) # metre sayacı
add(fx, boom(1.2), SEG[6] - .05, .35)                               # 169 m vuruşu
NTD = min(int(os.environ.get('BARAJ_TURBIN', '8')), 12)
for j in range(NTD): add(fx, ding() * .4, SEG[6] + .4 + j * D[6] * .56 / NTD, .18)   # türbinler
add(fx, boom(), SEG[7] + D[7] * .2, .45)                            # tünel kapanışı
add(fx, water(D[7] * .8 + D[8]), SEG[7] + D[7] * .2, .35)           # göl dolar
add(fx, zap(), SEG[9] + D[9] * .05, .35); add(fx, zap(), SEG[9] + D[9] * .2, .25)
for j in range(int(D[9] * 5 * .55)): add(fx, tick(), SEG[9] + D[9] * .15 + j / 5, .08)
add(fx, ding(), SEG[10], .25)

# ---- anlatım ----
for i in range(len(DA)):
    w = wave.open(f"{ON}{i:02d}.wav"); ch = w.getnchannels(); fr = w.getframerate()
    a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    a = a.reshape(-1, ch).mean(1)
    if fr != SR: a = np.interp(np.arange(int(len(a) * SR / fr)) * fr / SR, np.arange(len(a)), a)
    add(vo, a, SEGA[i] + .1, 1.0)
v = np.abs(vo).max(1); k = int(SR * .3); env = np.convolve(v, np.ones(k) / k, 'same')
duck = np.convolve(np.where(env > .015, .45, 1.0), np.ones(int(SR * .25)) / int(SR * .25), 'same')
def norm(x, p): m = np.abs(x).max(); return x / m * p if m > 0 else x
o = norm(vo, .9) * 1.0 + norm(mus, .9) * .30 * duck[:, None] + norm(fx, .9) * .38 * (0.6 + .4 * duck[:, None])
fo = int(SR * 2.0); o[-fo:] *= np.linspace(1, 0, fo)[:, None]; o[:int(SR * .05)] *= np.linspace(0, 1, int(SR * .05))[:, None]
o = np.tanh(o * 1.1) / np.tanh(1.1); o = norm(o, .93)
with wave.open(OUT, 'wb') as f:
    f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((o * 32767).astype(np.int16).tobytes())
print("ok", round(T, 2))
