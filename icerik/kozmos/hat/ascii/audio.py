# Kodla ses: ambient pad + su/şelale + jeneratör uğultusu + geçiş "whoosh" + glif tıkırtısı
import numpy as np, wave, sys
SR = 44100
T = 43.0
n = int(SR * T)
t = np.arange(n) / SR
rng = np.random.default_rng(7)
BOUNDS = [7, 15, 23, 31, 38]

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
chords = [[57, 60, 64, 69], [53, 57, 60, 65], [48, 55, 60, 64], [55, 59, 62, 67]]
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

# --- su: şelale gürültüsü ---
noise = rng.standard_normal(n)
water = fft_filter(noise, 150, 5000) * 0.10
wenv = env_seg(-1, 15.5, 1.2) * 0.9 + env_seg(15, 23.3, 0.8) * 0.55 + env_seg(0, 7.2, 0.5) * 0.3
water *= wenv * (0.8 + 0.2*np.sin(2*np.pi*0.7*t))
# boru içi gürleme (sahne 2)
rumble = fft_filter(rng.standard_normal(n), 30, 220) * 0.35 * env_seg(7, 15.3, 1.0)

# --- türbin dönüş vızıltısı + jeneratör uğultusu (50 Hz) ---
turb = (np.sin(2*np.pi*95*t) * 0.5 + np.sin(2*np.pi*190*t)*0.25) * (0.6 + 0.4*np.sin(2*np.pi*2.4/ (2*np.pi) * 9 * t)) * 0.06 * env_seg(15, 23.3, 1.0)
hum = (np.sin(2*np.pi*50*t)*0.6 + np.sin(2*np.pi*100*t)*0.5 + np.sin(2*np.pi*150*t)*0.25 + np.sin(2*np.pi*250*t)*0.1) * 0.07 * env_seg(22.7, 31.5, 1.0)
# kıvılcım çıtırtıları
crack = np.zeros(n)
for ts in rng.uniform(23.5, 31, 70):
    i = int(ts*SR); L = int(0.012*SR)
    crack[i:i+L] += rng.standard_normal(L) * np.exp(-np.arange(L)/(0.002*SR)) * 0.25
crack = fft_filter(crack, 2000, 12000)
# iletim hattı vızıltısı
line = fft_filter(rng.standard_normal(n), 900, 1400) * 0.05 * env_seg(31, 38.5, 1.0) + np.sin(2*np.pi*100*t)*0.02*env_seg(31, 38.5, 1.0)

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
i = int(38.2*SR); L = n - i
dt = np.arange(L)/SR
ding = np.zeros(n)
for m, g in ((81, 0.15), (88, 0.08), (76, 0.1)):
    ding[i:] += np.sin(2*np.pi*note(m)*dt) * np.exp(-dt*1.2) * g

mix = pad*0.9 + bass + water + rumble + turb + hum + crack + line + wh + tick + ding
mix *= np.clip(t/0.6, 0, 1) * np.clip((T - t)/1.5, 0, 1)
# basit stereo genişlik
L = mix + 0.15*np.roll(pad, 300); R = mix + 0.15*np.roll(pad, -300)
st = np.stack([L, R], 1)
st /= np.abs(st).max() / 0.89
rms = np.sqrt((st**2).mean()); print('rms dBFS', 20*np.log10(rms))
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((st * 32767).astype(np.int16).tobytes())
