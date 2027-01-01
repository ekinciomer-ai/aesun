# Kodla ses: ambient pad + su/şelale + jeneratör uğultusu + geçiş "whoosh" + glif tıkırtısı
import numpy as np, wave, sys
SR = 44100
import os
EN = os.environ.get('DIL') == 'en'
ST = [float(v) for v in os.environ['STARTS'].split(',')]
T = ST[-1]
n = int(SR * T)
t = np.arange(n) / SR
rng = np.random.default_rng(7)
BOUNDS = ST[1:-1]

def env_seg(a, b, fade=1.0):
    return np.clip((t - a) / fade, 0, 1) * np.clip((b - t) / fade, 0, 1)

def lowpass(x, a):  # tek kutuplu, a: 0..1
    y = np.empty_like(x); acc = 0.0
    # vektörel yaklaşım: üstel filtre için blok döngüsü
    import itertools
    b = 1 - a
    for i in range(0, len(x), 4096):
        seg = x[i:i+4096]
        out = np.empty_like(seg)
        for j, v in enumerate(seg):
            acc = acc * a + v * b; out[j] = acc
        y[i:i+4096] = out
    return y

def fft_filter(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1/SR)
    m = ((f >= lo) & (f <= hi)).astype(float)
    # yumuşak kenar
    m = np.convolve(m, np.hanning(401)/np.hanning(401).sum(), 'same')
    return np.fft.irfft(X * m, len(x))

# --- pad: Am - F - C - G, yavaş ---
def note(f): return 440 * 2 ** ((f - 69) / 12)
chords = [[60, 64, 67, 72], [55, 59, 62, 67], [57, 60, 64, 69], [53, 57, 60, 65]]
pad = np.zeros(n)
cl = 5.4
for k in range(int(T / cl) + 1):
    ch = chords[k % 4]
    a, b = k*cl, (k+1)*cl + 1.5
    e = np.clip((t - a) / 1.8, 0, 1) * np.clip((b - t) / 1.8, 0, 1)
    for m in ch:
        f = note(m)
        for det in (-0.12, 0.12):
            pad += e * np.sin(2*np.pi*f*(1 + det/100)*t + rng.random()*6) * 0.05
        pad += e * np.sin(2*np.pi*f*2*t) * 0.008
# yavaş tremolo + basit yankı
pad *= 0.85 + 0.15*np.sin(2*np.pi*0.2*t)
for d, g in ((0.31, 0.35), (0.53, 0.25), (0.89, 0.18)):
    s = int(d*SR); pad[s:] += pad[:-s] * g
# bas notası
bass = np.zeros(n)
for k in range(int(T / cl) + 1):
    r = chords[k % 4][0] - 12
    e = np.clip((t - k*cl)/0.5, 0, 1) * np.exp(-np.clip(t - k*cl, 0, None)*0.5) * (t >= k*cl)
    bass += e * np.sin(2*np.pi*note(r)*t) * 0.12

# --- müzik kutusu arpejleri ---
box = np.zeros(n)
step = 0.3
for i in range(int(T/step)):
    ts = i*step
    chd = chords[int(ts/cl) % 4]
    m = chd[[0, 1, 2, 3, 2, 1][i % 6]] + 12
    i0 = int(ts*SR); L = min(int(1.2*SR), n - i0)
    dt = np.arange(L)/SR
    f = note(m)
    box[i0:i0+L] += (np.sin(2*np.pi*f*dt) + 0.3*np.sin(2*np.pi*2*f*dt) + 0.1*np.sin(2*np.pi*3.01*f*dt)) * np.exp(-dt*4) * 0.06
for d, g in ((0.25, 0.3), (0.41, 0.2)):
    s_ = int(d*SR); box[s_:] += box[:-s_] * g
# rüzgâr
wind = fft_filter(rng.standard_normal(n), 200, 1200) * 0.05 * (0.6 + 0.4*np.sin(2*np.pi*0.13*t))
# motor uğultusu, hidrolik, poşet sesi
A = lambda s, o: ST[s]+(ST[s+1]-ST[s])*o
motor = (np.sin(2*np.pi*48*t)*0.5 + np.sin(2*np.pi*96*t)*0.3 + fft_filter(rng.standard_normal(n), 50, 260)*3) * 0.030 * (0.7 + 0.6*env_seg(ST[0], ST[1], 0.8))
creak = np.zeros(n)
def tin(ts, f, g=0.05, u=0.10):
    i0 = int(ts*SR); L = min(int(u*3*SR), n-i0); dt = np.arange(L)/SR
    creak[i0:i0+L] += np.sin(2*np.pi*f*dt)*np.exp(-dt/u*2)*g
def pof(ts, g=0.16):
    i0 = int(ts*SR); L = min(int(0.28*SR), n-i0); dt = np.arange(L)/SR; creak[i0:i0+L] += fftn[i0:i0+L]*np.exp(-dt*16)*g*6+np.sin(2*np.pi*95*dt)*np.exp(-dt*22)*g
fftn = fft_filter(rng.standard_normal(n), 150, 1400)
hid = fft_filter(rng.standard_normal(n), 300, 900)*0.30+np.sin(2*np.pi*(118+6*np.sin(2*np.pi*0.7*t))*t)*0.022
def hidro(a, b, g=1.0): creak[:] += hid*env_seg(a, b, 0.25)*g*0.5
for i in range(7): pof(A(1, 0.06+0.105*i)+0.75)
hidro(A(2, 0.10), A(2, 0.34)); hidro(A(2, 0.36), A(2, 0.88), 1.2); tin(A(2, 0.34), 170, 0.12, 0.2); tin(A(2, 0.88), 140, 0.12, 0.25)
hidro(A(3, 0.30), A(3, 0.72), 1.3); creak += fft_filter(rng.standard_normal(n), 2500, 7000)*0.10*env_seg(A(3, 0.34), A(3, 0.78), 0.6)
for i in range(4): hidro(A(4, 0.04+0.215*i), A(4, 0.04+0.215*(i+0.95)), 0.8); tin(A(4, 0.04+0.215*(i+0.66)), 150, 0.10, 0.2)
hidro(A(5, 0.05), A(5, 0.21)); hidro(A(5, 0.27), ST[6]-4.0, 0.9)
for i in range(22): pof(A(5, 0.27)+(ST[6]-4.0-A(5, 0.27))*(0.2+0.66*i/22), 0.09)
# --- geçiş whoosh ---
wh = np.zeros(n)
for b in BOUNDS:
    i0 = int((b - 0.45)*SR); L = int(0.9*SR)
    seg = rng.standard_normal(L)
    e = np.sin(np.linspace(0, np.pi, L))**2
    wh[i0:i0+L] += seg * e * 0.25
wh = fft_filter(wh, 400, 6000)
# --- glif tıkırtıları (klavye/terminal hissi) ---
tick = np.zeros(n)
for ts in rng.uniform(0, T - 0.2, 150):
    i = int(ts*SR); L = int(0.006*SR)
    tick[i:i+L] += np.sin(2*np.pi*rng.uniform(2500, 4200)*np.arange(L)/SR) * np.exp(-np.arange(L)/(0.0012*SR)) * 0.10
# kapanış: logo "ding"
i = int((ST[-2] + 0.3)*SR); L = n - i
dt = np.arange(L)/SR
ding = np.zeros(n)
for m, g in ((81, 0.15), (88, 0.08), (76, 0.1)):
    ding[i:] += np.sin(2*np.pi*note(m)*dt) * np.exp(-dt*1.2) * g

mix = pad*0.6 + bass*0.7 + box + wind + motor + creak + wh*0.6 + tick + ding
mix *= np.clip(t/0.6, 0, 1) * np.clip((T - t)/1.5, 0, 1)
# basit stereo genişlik
L = mix + 0.15*np.roll(pad, 300); R = mix + 0.15*np.roll(pad, -300)
st = np.stack([L, R], 1)
st /= np.abs(st).max() / 0.89
rms = np.sqrt((st**2).mean()); print('rms dBFS', 20*np.log10(rms))
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((st * 32767).astype(np.int16).tobytes())
