"""Özgün arka plan müziği (kodla sentez, telif yok). python3 muzik_sentez.py <cikti.wav> <tohum> [sure=60]
Tohuma göre ton, tempo, dizi ve çalgı rengi değişir; her video farklı olur. Sonda 3 sn kısılma."""
import sys, numpy as np, wave
out, seed = sys.argv[1], int(sys.argv[2]); T = float(sys.argv[3]) if len(sys.argv) > 3 else 60.0
R = 44100; rng = np.random.default_rng(seed); n = int(T*R); t = np.arange(n)/R
kok = 196.0 * 2**(rng.integers(0, 7)/12)              # G3..C#4 arası
diziler = [[0,2,3,5,7,8,10],[0,2,4,7,9],[0,1,4,5,7,8,10],[0,2,3,7,8],[0,2,4,5,7,9,11]]
dz = diziler[seed % len(diziler)]; bpm = 84 + rng.integers(0, 24); vurus = 60/bpm
def nota(f, bas, sure, tip):
    i0 = int(bas*R); m = min(n-i0, int(sure*R))
    if m <= 0: return
    tt = np.arange(m)/R
    if tip == 0: s = np.sin(2*np.pi*f*tt) + 0.3*np.sin(4*np.pi*f*tt); env = np.exp(-tt*3.5)       # marimba
    elif tip == 1: s = np.sign(np.sin(2*np.pi*f*tt))*0.25 + np.sin(2*np.pi*f*tt)*0.6; env = np.exp(-tt*5)  # pluck
    else: s = np.sin(2*np.pi*f*tt + 0.8*np.sin(2*np.pi*f*2*tt)); env = np.exp(-tt*2.5)           # FM zil
    q=min(200,m); env[:q] *= np.linspace(0, 1, q); y[i0:i0+m] += 0.16*s*env
y = np.zeros(n); tip = seed % 3
akor = [0, 5, 3, 4] if seed % 2 else [0, 3, 5, 4]
adim = 0; b = 0.0
while b < T:
    ak = akor[int(b/(vurus*8)) % 4]; d = dz[(ak + [0,2,4,2,5,4,2,0][adim % 8]) % len(dz)]
    oct = 1 + (adim % 8 == 5)
    nota(kok*2**(d/12)*oct, b, vurus*1.6, tip); adim += 1; b += vurus/2
pad = np.zeros(n)
for k, f0 in enumerate([kok/2, kok/2*2**(dz[2]/12), kok/2*2**(dz[4 % len(dz)]/12)]):
    pad += np.sin(2*np.pi*f0*t + 0.3*np.sin(2*np.pi*0.15*t+k)) * (0.5+0.5*np.sin(2*np.pi*0.05*t+k))
y += 0.07*pad
bas_davul = np.zeros(n)
for b in np.arange(0, T, vurus*2):
    i0 = int(b*R); m = min(n-i0, int(0.25*R)); tt = np.arange(m)/R
    bas_davul[i0:i0+m] += np.sin(2*np.pi*(55+40*np.exp(-tt*30))*tt)*np.exp(-tt*12)
y += 0.12*bas_davul
y[-3*R:] *= np.linspace(1, 0, 3*R); y[:R] *= np.linspace(0, 1, R)
y = y/np.max(np.abs(y))*0.7
st = np.stack([y, np.roll(y, 300)], 1)
with wave.open(out, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((st*32767).astype(np.int16).tobytes())
print(out, round(kok,1), bpm, dz, tip)
