# Tahta Vadi sesi: tamamen kodla sentez (telifsiz). Marimba (ahşap) müzik + rüzgâr + efektler.
import numpy as np, wave

SR = 44100

def _t(d): return np.arange(int(d * SR)) / SR

def marimba(f, d=0.9, v=0.5):
    t = _t(d)
    s = np.sin(2 * np.pi * f * t) * np.exp(-t * 5) + 0.35 * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t * 18)
    s += 0.15 * np.sin(2 * np.pi * f * 10 * t) * np.exp(-t * 40)
    return v * s * np.minimum(1, t * 400)

def pad(f, d, v=0.08):
    t = _t(d)
    vib = np.sin(2 * np.pi * 5 * t) * 0.004
    s = np.sin(2 * np.pi * f * t * (1 + vib)) + 0.3 * np.sin(2 * np.pi * 2 * f * t)
    env = np.minimum(1, t / 0.6) * np.minimum(1, (d - t) / 0.6)
    return v * s * env

def noise(d, rng): return rng.standard_normal(int(d * SR))

def lowpass(x, a):
    y = np.empty_like(x); acc = 0.0
    for i in range(len(x)):
        acc += a * (x[i] - acc); y[i] = acc
    return y

def tok(v=0.6):  # tahta vuruşu
    t = _t(0.12); rng = np.random.default_rng(1)
    return v * (np.sin(2 * np.pi * 820 * t) * np.exp(-t * 60) + 0.4 * rng.standard_normal(len(t)) * np.exp(-t * 120))

def chirp(v=0.3):
    t = _t(0.09); f = np.linspace(2600, 4200, len(t))
    return v * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / 0.09)

def squeak(d=0.35, v=0.25):  # plastik gıcırtı
    t = _t(d); f = 650 + 250 * np.sin(2 * np.pi * 9 * t) + 300 * t / d
    ph = np.cumsum(f) / SR
    return v * (2 * (ph % 1) - 1) * np.sin(np.pi * t / d) ** 2

def pop(v=0.9):
    t = _t(0.35); rng = np.random.default_rng(3)
    return v * (rng.standard_normal(len(t)) * np.exp(-t * 45) + 0.8 * np.sin(2 * np.pi * 70 * t) * np.exp(-t * 14))

def whistle(d=1.6, v=0.18):
    t = _t(d); f = np.linspace(1500, 450, len(t))
    return v * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.minimum(1, t * 8) * np.minimum(1, (d - t) * 4)

def whoosh(d=1.3, v=0.35):
    rng = np.random.default_rng(5); t = _t(d)
    n = lowpass(noise(d, rng), 0.08)
    return v * n * np.sin(np.pi * t / d) ** 2 * 4

def thud(v=0.7):
    t = _t(0.3)
    return v * np.sin(2 * np.pi * 75 * t) * np.exp(-t * 18)

def hoot(v=0.2):
    out = []
    for d in (0.22, 0.4):
        t = _t(d); out.append(v * np.sin(2 * np.pi * 380 * t) * np.sin(np.pi * t / d) ** 1.5); out.append(np.zeros(int(0.1 * SR)))
    return np.concatenate(out)

def click(v=0.35):
    t = _t(0.05); return v * np.sin(2 * np.pi * 3200 * t) * np.exp(-t * 120)

def build(path, dur):
    n = int(dur * SR); mix = np.zeros(n)
    def add(sig, at, g=1.0):
        i = int(at * SR); j = min(n, i + len(sig))
        if i < n: mix[i:j] += g * sig[:j - i]
    rng = np.random.default_rng(9)
    wind = lowpass(noise(dur, rng), 0.02) * 0.9
    mix += wind * (0.6 + 0.4 * np.sin(np.linspace(0, 9, n)))
    # müzik — D majör pentatonik, 84 bpm
    N = {'D4': 293.7, 'E4': 329.6, 'F#4': 370, 'A4': 440, 'B4': 493.9, 'D5': 587.3, 'E5': 659.3, 'F#5': 740, 'A3': 220, 'D3': 146.8, 'B3': 246.9, 'G3': 196}
    beat = 60 / 84
    calm = ['F#4', 'A4', 'B4', 'A4', 'F#4', 'E4', 'D4', 'E4']
    for i in range(16):                      # 0–11 sn: sakin vadi
        add(marimba(N[calm[i % 8]], v=0.32), i * beat * 0.85)
        if i % 4 == 0: add(marimba(N['D3'], 1.6, 0.35), i * beat * 0.85)
    play = ['A4', 'B4', 'D5', 'E5', 'D5', 'B4', 'A4', 'D5']
    for i in range(18):                      # 11–19.4: oyunbaz, hızlı
        at = 11 + i * beat * 0.5
        if at < 19.3: add(marimba(N[play[i % 8]], 0.6, 0.3), at)
        if i % 4 == 0 and at < 19.3: add(marimba(N['A3'], 1.2, 0.3), at)
    add(pad(N['B3'], 3.5, 0.08), 15.8)        # endişe
    # 19.5 patlama → sessizlik; 22.4 kurtuluş kabarması
    add(pad(N['D3'], 4.8, 0.12), 22.4); add(pad(N['A3'], 4.8, 0.08), 22.6)
    soft = ['D5', 'B4', 'A4', 'F#4', 'A4', 'B4', 'A4', 'D4']
    for i in range(9):                       # 27–33: şefkat
        add(marimba(N[soft[i % 8]], 1.4, 0.26), 27 + i * beat * 1.0)
    add(pad(N['D4'], 6, 0.06), 27); add(marimba(N['D3'], 3, 0.3), 31.4); add(marimba(N['F#4'], 3, 0.2), 31.42); add(marimba(N['A4'], 3, 0.2), 31.44)
    # efektler (ses önce, tepki 0,2–0,4 sn sonra)
    for at in (1.0, 3.0): add(squeak(), at)
    for at in (5.0, 5.48, 5.95): add(tok(0.35), at)
    add(squeak(0.3, 0.3), 6.2); add(chirp(), 7.7); add(chirp(), 7.85)
    for at in np.arange(8.1, 10.8, 0.45): add(tok(0.2), at)
    add(hoot(0.12), 9.3)
    add(chirp(0.3), 13.05); add(chirp(0.3), 13.2); add(squeak(0.5, 0.2), 14.5); add(squeak(0.5, 0.2), 16.2)
    add(pop(), 19.5); add(whistle(), 19.75)
    add(whoosh(), 22.4); add(thud(0.6), 23.8); add(tok(0.4), 23.82)
    add(whoosh(1.0, 0.25), 24.6); add(tok(0.6), 26.4); add(thud(0.5), 26.4); add(tok(0.3), 26.95)
    add(hoot(0.14), 28.6); add(click(), 30.75); add(chirp(0.15), 31.0)
    mix *= 0.9 / max(1e-6, np.abs(mix).max())
    fade = int(0.8 * SR); mix[-fade:] *= np.linspace(1, 0, fade)
    st = np.stack([mix, mix], 1)
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((st * 32767).astype(np.int16).tobytes())
