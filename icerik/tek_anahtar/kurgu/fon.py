"""Kodla, telifsiz ortam sesleri ve efektler (44.1 kHz stereo wav).
Kullanım: python3 fon.py <cikti_klasoru>"""
import sys, os, numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile

SR = 44100
rng = np.random.default_rng(7)
out = sys.argv[1]; os.makedirs(out, exist_ok=True)

def bp(x, lo, hi, o=4):
    return sosfilt(butter(o, [lo, hi], 'bandpass', fs=SR, output='sos'), x)
def lp(x, f, o=4):
    return sosfilt(butter(o, f, 'lowpass', fs=SR, output='sos'), x)
def hp(x, f, o=4):
    return sosfilt(butter(o, f, 'highpass', fs=SR, output='sos'), x)
def norm(x, db=-18):
    x = x / (np.max(np.abs(x)) + 1e-9)
    return x * 10 ** (db / 20)
def smooth_noise(n, rate):  # slow random modulation 0..1
    k = max(2, int(n / SR * rate))
    c = rng.random(k)
    return np.interp(np.arange(n), np.linspace(0, n, k), c)
def stereo(l, r=None):
    if r is None:
        d = int(0.012 * SR); r = np.concatenate([np.zeros(d), l[:-d]])
    return np.stack([l, r], 1)
def save(name, x):
    x = np.clip(x, -1, 1)
    wavfile.write(f"{out}/{name}.wav", SR, (x * 32767).astype(np.int16))

T = 40; n = T * SR; t = np.arange(n) / SR

# rüzgâr: kahverengi gürültü, yavaş dalgalanan
w = np.cumsum(rng.standard_normal(n)); w -= lp(w, 0.5, 2)
w = lp(w, 700) * (0.35 + 0.65 * smooth_noise(n, 0.25))
whistle = bp(rng.standard_normal(n), 900, 1400, 2) * smooth_noise(n, 0.15) ** 3 * 0.25
save("ruzgar", stereo(norm(w + norm(whistle, -6) * np.max(np.abs(w)), -16)))

# yağmur / çisenti: yüksek geçirgen gürültü + rastgele damla tıkırtıları
r = hp(rng.standard_normal(n), 3000) * 0.5 + bp(rng.standard_normal(n), 800, 3000) * 0.25
drops = np.zeros(n); idx = rng.integers(0, n, 9000); drops[idx] = rng.random(9000) * 2 - 1
drops = bp(drops, 2500, 9000, 2)
save("yagmur", stereo(norm(r + drops * 3, -18), norm(np.roll(r, 333) + np.roll(drops, 777) * 3, -18)))

# dere: köpüren su, birçok bant gürültü ve hızlı genlik oynaması
d = np.zeros(n)
for lo, hi, rt in [(200, 600, 6), (500, 1500, 9), (1200, 4000, 13)]:
    d += bp(rng.standard_normal(n), lo, hi, 2) * (0.4 + 0.6 * smooth_noise(n, rt))
save("dere", stereo(norm(d, -20)))

# duvar saati tik-tak
c = np.zeros(n)
for i, s in enumerate(np.arange(0.2, T, 1.0)):
    k = int(s * SR); L = int(0.03 * SR)
    burst = rng.standard_normal(L) * np.exp(-np.arange(L) / (0.004 * SR))
    burst = bp(burst, 2000 if i % 2 else 2600, 6000, 2)
    c[k:k + L] += burst
save("saat", stereo(norm(c, -24)))

# komşu televizyonu: duvar ardından boğuk konuşma mırıltısı
v = np.zeros(n)
syl = (np.sin(2 * np.pi * 4.3 * t) > 0.2).astype(float) * smooth_noise(n, 3)
for f0 in (140, 210, 320):
    v += np.sin(2 * np.pi * (f0 + 30 * smooth_noise(n, 2)) * t)
v = lp(v * syl * (smooth_noise(n, 0.5) > 0.25), 450) + lp(rng.standard_normal(n), 300) * 0.05
save("tv", stereo(norm(v, -30)))

# floresan / buzdolabı uğultusu
h = np.sin(2 * np.pi * 100 * t) * 0.6 + np.sin(2 * np.pi * 200 * t) * 0.25 + rng.standard_normal(n) * 0.03
save("ugultu", stereo(norm(lp(h, 1200), -34)))

# uzak gök gürültüsü (tek, 8 sn)
m = 8 * SR; g = np.cumsum(rng.standard_normal(m)); g -= lp(g, 1, 2)
env = np.exp(-np.arange(m) / (2.2 * SR)) * (1 - np.exp(-np.arange(m) / (0.15 * SR)))
save("gok", stereo(norm(lp(g, 180) * env * (0.6 + 0.4 * smooth_noise(m, 6)), -10)))

# gerilim drone (minör, telifsiz): A1 + E2 + C3, yavaş nefes
dr = np.zeros(n)
for f, a in [(55, 1), (82.4, .6), (130.8, .35), (110, .4), (164.8, .15)]:
    dr += a * np.sin(2 * np.pi * f * t + 3 * np.sin(2 * np.pi * 0.07 * t))
dr *= 0.6 + 0.4 * np.sin(2 * np.pi * 0.05 * t)
save("drone", stereo(norm(lp(dr, 600), -24)))

# whoosh (zoom), 0.7 sn
m = int(0.7 * SR); x = rng.standard_normal(m); e = np.sin(np.linspace(0, np.pi, m)) ** 2
lo_ = np.linspace(300, 3000, m)
y = np.zeros(m)
for i in range(0, m, 2048):
    seg = x[i:i + 2048]; y[i:i + 2048] = bp(seg, lo_[i], lo_[i] * 2.5, 2)
save("whoosh", stereo(norm(y * e, -6)))

# vuruş (flaş anı): alçak boom + yüksek tık
m = int(1.4 * SR); tt = np.arange(m) / SR
boom = np.sin(2 * np.pi * (70 - 30 * tt) * tt) * np.exp(-tt / 0.35)
clk = hp(rng.standard_normal(m), 3000) * np.exp(-tt / 0.02)
save("vurus", stereo(norm(boom + clk * 0.3, -3)))

# ÖZEL DOSYA jeneriği: 4 notalık haber sinyali
seq = [(392, .18), (523.25, .18), (659.25, .18), (783.99, .6)]
y = []
for f, du in seq:
    tt = np.arange(int(du * SR)) / SR
    tone = (np.sin(2 * np.pi * f * tt) + 0.4 * np.sin(4 * np.pi * f * tt) + 0.2 * np.sin(6 * np.pi * f * tt))
    y.append(tone * np.exp(-tt / (0.12 if du < .3 else .5)) * (1 - np.exp(-tt / 0.005)))
y = np.concatenate(y); pad = np.zeros(int(.6 * SR)); y = np.concatenate([y, pad])
save("jenerik", stereo(norm(y + 0.25 * np.concatenate([np.zeros(int(.09 * SR)), y[:-int(.09 * SR)]]), -6)))

# kâğıt/kart sesi (pano fotoğrafı düşer)
m = int(0.25 * SR); tt = np.arange(m) / SR
save("kart", stereo(norm(bp(rng.standard_normal(m), 1500, 7000, 2) * np.exp(-tt / 0.05), -10)))

# telefon kaydı cızırtısı
m = 4 * SR
save("cizirti", stereo(norm(bp(rng.standard_normal(m), 1000, 4000, 2) * (0.5 + 0.5 * smooth_noise(m, 20)), -30)))

# kalabalık uğultusu: çok sayıda boğuk konuşma kaynağı
m = 40 * SR; tt = np.arange(m) / SR; cr = np.zeros(m)
for i in range(14):
    f0 = rng.uniform(110, 260); ph = rng.uniform(0, 6)
    syl = (np.sin(2 * np.pi * rng.uniform(3, 5.5) * tt + ph) > 0.1) * smooth_noise(m, rng.uniform(1, 3))
    cr += np.sin(2 * np.pi * f0 * tt + 2 * np.sin(2 * np.pi * 3 * tt)) * syl * (smooth_noise(m, .3) > .3)
cr = bp(cr, 150, 1800, 2) + bp(rng.standard_normal(m), 300, 2500, 2) * 0.15
save("kalabalik", stereo(norm(cr, -24), norm(np.roll(cr, 9999), -24)))
# ritmik el çırpma (düğün)
cl = np.zeros(m)
for b in np.arange(0.3, 40, 0.5):
    for j in range(6):
        k = int((b + rng.normal(0, .02)) * SR); L = int(.04 * SR)
        if k + L < m: cl[k:k + L] += bp(rng.standard_normal(L), 900, 5000, 2) * np.exp(-np.arange(L) / (.008 * SR)) * rng.uniform(.4, 1)
save("alkis", stereo(norm(cl, -22)))
print("tamam")
