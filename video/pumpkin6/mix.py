# mix.py (Pumpkin 5: Ninja Turnuvası) — özgün müzik + efektler, numpy ile sentezlenir, sesin altına miks edilir. Örnek ses dosyası yok, telif yok.
#   python3 -I mix.py <hikaye_klasörü>
# Okur: voice/voice.wav, audio/cues.json (render.mjs --cues yazar). Yazar: audio/mix.wav (+ music.wav, sfx.wav)
# Müzik: Re majör pentatonik, 96 bpm. Bölümler ilk üç whoosh ipucundan:
#   A kanca, karlı gök (seyrek kalimba)  B şafak + kalkış (hareketli: bas + çıngırak)  C gökte, kar (sıcak melodi)  D son (yavaş arpej)
import sys, json, subprocess, pathlib
import numpy as np

SR = 48000
story = pathlib.Path(sys.argv[1])
cues = json.load(open(story / 'audio' / 'cues.json', encoding='utf-8'))
DUR = cues['DUR']; N = int(DUR * SR)
rng = np.random.default_rng(11)

def load(p):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(p), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()
def save(p, x):
    x = np.clip(x, -1, 1); st = np.stack([x, x], 1)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', str(p)], input=st.astype(np.float32).tobytes(), check=True)
def band(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(X / (1 + (lo / np.maximum(f, 1)) ** 4) / (1 + (f / hi) ** 4), len(x))
def env(n, a, d):
    t = np.arange(n) / SR; return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / max(d, 1e-4))
def put(buf, t, x, g=1.0):
    i = int(t * SR); j = min(len(buf), i + len(x))
    if 0 <= i < len(buf) and j > i: buf[i:j] += x[:j - i] * g
def noise(d): return rng.standard_normal(max(1, int(round(d * SR))))
T = lambda d: np.arange(int(d * SR)) / SR

# ------------------------------------------------------------------ çalgılar
def kalimba(f, d=1.4):            # tını: temel + 2,76 kat (metal dil), çabuk sönen
    t = T(d); return (np.sin(2 * np.pi * f * t) + .35 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 9)) * env(len(t), .002, d * .32)
def bell(f, d=2.0):
    t = T(d); return sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t * k) for m, a, k in [(1, 1, 2.2), (2, .4, 3.5), (3.01, .2, 5)]) * env(len(t), .004, 9)
def pizz(f, d=.5):                # pizzikato bas
    t = T(d); x = np.sin(2 * np.pi * f * t) + .3 * np.sin(4 * np.pi * f * t); return x * env(len(t), .003, .12)
def shaker():
    return band(noise(.09), 4000, 11000) * env(int(.09 * SR), .01, .025)
def pad(f, d, amp=.06):
    t = T(d); x = sum(((t * f * k) % 1 * 2 - 1) for k in (1, 1.004, .996, 2.003)); x = band(x, 60, 1200) * amp
    return x * np.minimum(1, np.minimum(t / 1.0, (d - t) / 1.0))

NOTE = {'D3': 146.8, 'E3': 164.8, 'F#3': 185.0, 'A3': 220.0, 'B3': 246.9, 'D4': 293.7, 'E4': 329.6, 'F#4': 370.0, 'A4': 440.0, 'B4': 493.9, 'D5': 587.3, 'E5': 659.3, 'F#5': 740.0, 'A2': 110.0, 'D2': 73.4, 'B2': 123.5, 'G2': 98.0, 'G3': 196.0}
W = sorted(c['t'] for c in cues['cues'] if c['type'] == 'whoosh')
tB, tC, tD = (W + [DUR * .4, DUR * .55, DUR * .8])[:3]
beat = 60 / 96
music = np.zeros(N)
A_mel = ['A4', None, 'F#4', None, 'D5', None, 'B4', None, 'A4', None, 'E4', None, None, None, None, None]
B_mel = ['D5', 'B4', 'A4', 'F#4', 'A4', 'B4', 'D5', 'E5', 'D5', 'B4', 'A4', 'B4', 'A4', 'F#4', 'E4', 'F#4']
C_mel = ['F#4', None, 'A4', 'B4', 'A4', None, 'F#4', 'E4', 'D4', None, 'E4', 'F#4', 'A4', None, None, None]
D_arp = ['D4', 'F#4', 'A4', 'D5', 'A4', 'F#4']
bass = {'A': ['D2', None, None, None], 'B': ['D3', 'A2', 'B2', 'A2'], 'C': ['D2', None, 'G2', None], 'D': ['D2', None, None, None]}
i = 0; t = 0.0
while t < DUR - .3:
    sec = 'A' if t < tB else 'B' if t < tC else 'C' if t < tD else 'D'
    step = i % 16
    if sec == 'A':
        n = A_mel[step];  n and put(music, t, kalimba(NOTE[n]), .26)
    elif sec == 'B':
        put(music, t, kalimba(NOTE[B_mel[step]], .8), .22); put(music, t, shaker(), .25 if i % 2 else .12)
    elif sec == 'C':
        n = C_mel[step];  n and put(music, t, kalimba(NOTE[n], 1.6), .3)
        if i % 4 == 2: put(music, t, shaker(), .1)
    else:
        if i % 2 == 0: put(music, t, kalimba(NOTE[D_arp[(i // 2) % 6]], 2.0), .2)
    b = bass[sec][(i // 4) % 4] if i % 4 == 0 else None
    if b: put(music, t, pizz(NOTE[b], .7 if sec != 'B' else .35), .5)
    t += beat / 2; i += 1                                   # sekizlik nota adımı
put(music, 0, pad(NOTE['D3'], tB + .4, .05)); put(music, tB, pad(NOTE['A3'], tC - tB + .4, .04))
put(music, tC, pad(NOTE['D3'], tD - tC + .4, .05)); put(music, tD, pad(NOTE['D3'], DUR - tD, .06))
for f in ('D4', 'F#4', 'A4', 'D5'): put(music, DUR - 1.8, bell(NOTE[f], 1.8), .18)   # son: Re majör akor

# ------------------------------------------------------------------ efektler
sfx = np.zeros(N)
def chirp(f0, f1, d):
    t = T(d); ph = 2 * np.pi * np.cumsum(np.linspace(f0, f1, len(t))) / SR; return np.sin(ph) * np.sin(np.pi * t / d) ** 2
# kar sessizliği: kar başlayınca müzik incelir (yalnız ses ve rüzgâr kalır), sonra geri gelir
for c in cues['cues']:
    if c['type'] in ('hush', 'silence'):
        a, b = int(c['t'] * SR), int((c['t'] + c['dur']) * SR); r = int((.15 if c['type'] == 'silence' else .8) * SR)
        hz = np.ones(N); lv = .05 if c['type'] == 'silence' else .45; hz[a:b] = lv; hz[max(0, a - r):a] = np.linspace(1, lv, a - max(0, a - r)); hz[b:min(N, b + r)] = np.linspace(lv, 1, min(N, b + r) - b)
        music *= hz
for c in cues['cues']:
    t0, ty, d = c['t'], c['type'], c.get('dur', 1.0); n = int(d * SR)
    if ty == 'whoosh':
        x = noise(.45); tt = np.arange(len(x)) / SR; put(sfx, t0, band(x, 300, 3500) * np.sin(np.pi * tt / .45) ** 2, .35)
    elif ty == 'rise':
        x = noise(d); tt = np.arange(len(x)) / SR; put(sfx, t0, band(x, 400, 3000) * (tt / d) ** 1.5 * np.minimum(1, (d - tt) / .05), .22)
    elif ty == 'birds':                                    # orman kuşları: rastgele cıvıltılar, çok kısık
        for _ in range(int(d * 1.6)):
            tb = t0 + rng.uniform(0, max(.1, d - .5)); f = rng.uniform(2600, 4200)
            for k in range(rng.integers(2, 5)): put(sfx, tb + k * .09, chirp(f, f * rng.uniform(1.1, 1.4), .07), .05)
    elif ty == 'rustle':                                   # çalı hışırtısı: kısa yaprak gürültüsü patlamaları
        for k in range(int(d * 9)):
            x = band(noise(.08), 1500, 7000) * env(int(.08 * SR), .005, .03); put(sfx, t0 + k / 9 + rng.uniform(0, .04), x, .3)
    elif ty == 'boom':
        nb = int(1.0 * SR); tt = np.arange(nb) / SR
        put(sfx, t0, np.sin(2 * np.pi * (52 + 30 * np.exp(-tt * 8)) * tt) * env(nb, .003, .3) + band(noise(1.0), 60, 400) * env(nb, .002, .1) * .4, .55)
    elif ty == 'tremble':                                  # titreme: hızlı, kısık takırtı
        for k in range(int(d * 14)): put(sfx, t0 + k / 14, band(noise(.03), 800, 3000) * env(int(.03 * SR), .002, .01), .08)
    elif ty == 'horn':                                     # vapur düdüğü: iki alçak, hafif bozuk ses
        tt = T(1.3); x = sum(np.sign(np.sin(2 * np.pi * f * tt)) for f in (110, 138.6)); x = band(x, 80, 900)
        put(sfx, t0, x * np.minimum(1, np.minimum(tt / .08, (1.3 - tt) / .25)), .16)
    elif ty == 'gulls':
        for _ in range(int(d * 1.2)):
            tb = t0 + rng.uniform(0, max(.1, d - .4))
            for k in range(2): put(sfx, tb + k * .22, chirp(1900, 1100, .18) + .3 * chirp(3800, 2200, .18), .06)
    elif ty == 'crowd':                                    # kalabalık uğultusu
        x = band(noise(d), 250, 1600); tt = np.arange(len(x)) / SR
        x *= (.6 + .4 * np.sin(2 * np.pi * 1.3 * tt) * np.sin(2 * np.pi * .37 * tt)) * np.minimum(1, np.minimum(tt / .3, (d - tt) / .3)); put(sfx, t0, x, .09)
    elif ty == 'steps':
        for k in range(int(d * 7)): put(sfx, t0 + k / 7, band(noise(.06), 80, 600) * env(int(.06 * SR), .002, .02), .4)
    elif ty == 'snap':                                     # simit ikiye bölünür: kuru çıtırtı
        put(sfx, t0, band(noise(.12), 1200, 6000) * env(int(.12 * SR), .001, .02), .5)
        put(sfx, t0 + .04, band(noise(.08), 600, 3000) * env(int(.08 * SR), .001, .02), .3)
    elif ty == 'shimmer':
        tt = T(2.2); put(sfx, t0, sum(np.sin(2 * np.pi * f * tt) * env(len(tt), .01 + i * .06, .9) for i, f in enumerate([1174.7, 1480, 1760, 2349.3])) / 4, .18)
    elif ty == 'burner':                                   # brülör: alçak gürleyen alev
        x = band(noise(d), 60, 700); tt = np.arange(len(x)) / SR
        put(sfx, t0, x * (1 + .3 * np.sin(2 * np.pi * 9 * tt)) * np.minimum(1, np.minimum(tt / .06, (d - tt) / .25)), .5)
    elif ty == 'clang':                                    # rögar kapağı: metalik çınlama
        tt = T(1.0); x = sum(a * np.sin(2 * np.pi * f * tt) * np.exp(-tt * k) for f, a, k in [(420, 1, 5), (1130, .6, 7), (2380, .3, 9)]); put(sfx, t0, x, .2)
    elif ty == 'splash':                                   # suya iniş
        put(sfx, t0, band(noise(.6), 300, 5000) * env(int(.6 * SR), .005, .15), .35)
    elif ty == 'drips':                                    # kanal: yankılı damlalar
        k = 0.0; r = np.random.default_rng(5)
        while k < d:
            f = 900 + r.random() * 900; tt = T(.25); x = np.sin(2 * np.pi * f * (1 + tt * 2) * tt) * np.exp(-tt * 30); put(sfx, t0 + k, x, .08); put(sfx, t0 + k + .18, x, .03); k += .35 + r.random() * .6
    elif ty == 'bigdoor':                                  # ağır ahşap kapı: gıcırtı + gümbürtü
        dd = 1.0; tt = T(dd); f = 180 + 60 * np.sin(2 * np.pi * 1.4 * tt); x = np.sin(2 * np.pi * np.cumsum(f) / SR) * (np.random.default_rng(2).random(len(tt)) > .5) * np.sin(np.pi * tt / dd)
        put(sfx, t0, band(x, 100, 1500), .12); put(sfx, t0 + .9, band(noise(.5), 40, 300) * env(int(.5 * SR), .005, .12), .4)
    elif ty == 'hah':                                      # ninja nidası: kısa, kesin, toplu (konuşma değil efekt)
        for v in range(5): f0 = 260 + v * 60; x = band(noise(.16), f0, f0 * 4) * env(int(.16 * SR), .004, .05); put(sfx, t0 + v * .012, x, .45)
    elif ty == 'squeak':                                   # fare cıyaklaması
        for k in range(2): tt = T(.09); put(sfx, t0 + k * .14, np.sin(2 * np.pi * (2400 + 900 * np.sin(np.pi * tt / .09)) * tt) * np.sin(np.pi * tt / .09), .1)
    elif ty == 'crash':                                    # devrilme, tahta ve metal karışık
        put(sfx, t0, band(noise(.7), 200, 6000) * env(int(.7 * SR), .002, .12), .4); put(sfx, t0, np.sin(2 * np.pi * 60 * T(.4)) * env(int(.4 * SR), .002, .1), .4)
    elif ty == 'gong':                                     # gong: derin, uzun, titreşimli
        tt = T(3.0); x = sum(a * np.sin(2 * np.pi * f * tt) * np.exp(-tt * k) for f, a, k in [(110, 1, .9), (220.5, .5, 1.2), (331, .4, 1.6), (497, .3, 2.2)]) * (1 + .15 * np.sin(2 * np.pi * 5 * tt)); put(sfx, t0, x * env(len(tt), .01, 9), .3)
    elif ty == 'whoosh2':                                  # toplu dönüş: kumaş hışırtısı süpürmesi
        put(sfx, t0, band(noise(.5), 500, 4000) * np.sin(np.pi * T(.5) / .5) ** 2, .3)
    elif ty == 'cricket':                                  # komik sessizlik: cırcır böceği
        tt = T(d); x = np.sin(2 * np.pi * 4400 * tt) * (np.sin(2 * np.pi * 30 * tt) > .3) * (np.sin(2 * np.pi * 1.6 * tt) > 0); put(sfx, t0, x, .05)
    elif ty == 'purr':                                     # mırlama: alçak titreşimli
        tt = T(d); x = band(noise(d), 40, 400) * (.5 + .5 * np.sin(2 * np.pi * 26 * tt)) * np.minimum(1, np.minimum(tt / .3, (d - tt) / .3)); put(sfx, t0, x, .4)
    elif ty == 'thud':                                     # domino gibi düşen ninjalar: tok gümbürtü
        put(sfx, t0, (np.sin(2 * np.pi * 75 * T(.25)) + .5 * band(noise(.25), 80, 600)) * env(int(.25 * SR), .002, .06), .35)
    elif ty == 'boing':                                    # komik yay sesi
        tt = T(.6); f = 180 + 120 * np.exp(-tt * 4) * np.sin(2 * np.pi * 9 * tt); put(sfx, t0, np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(tt), .005, .25), .2)
    elif ty == 'slide':                                    # kayan düdük: aşağıdan yukarı (ayağa fırlama)
        tt = T(.4); f = 400 + 1200 * tt / .4; put(sfx, t0, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * tt / .4), .12)
    elif ty == 'tiptoe':                                   # parmak ucu: minik pizzikato adımlar
        k = 0.0; i = 0
        while k < d: put(sfx, t0 + k, pizz(NOTE[['D5', 'F#5', 'A4', 'E5'][i % 4]], .2), .1); k += .22; i += 1
    elif ty == 'traffic':                                  # şehir uğultusu: motorlar, uzak kornalar, lastik
        x = band(noise(d), 50, 700); tt = np.arange(len(x)) / SR
        put(sfx, t0, x * (.8 + .2 * np.sin(2 * np.pi * .4 * tt)) * np.minimum(1, np.minimum(tt / .4, (d - tt) / .5)), .14)
    elif ty == 'horn':                                     # korna: iki tonlu, kısa, her seferinde farklı perde
        r = np.random.default_rng(int(t0 * 1000)); f = 330 + r.random() * 160; dd = .18 + r.random() * .35; tt = T(dd)
        x = (np.sign(np.sin(2 * np.pi * f * tt)) + np.sign(np.sin(2 * np.pi * f * 1.26 * tt))) * .5; put(sfx, t0, band(x, 250, 3000) * env(len(tt), .01, dd * 2) * (tt < dd - .02), .11 * (.6 + r.random() * .6))
    elif ty == 'shout':                                    # anlaşılmaz bağırış: biçimlendirilmiş gürültü hecesi
        for k in range(int(d / .22)):
            f0 = 500 + 300 * np.sin(k * 1.7); x = band(noise(.18), f0, f0 * 3.2) * env(int(.18 * SR), .02, .08); put(sfx, t0 + k * .22, x, .3)
    elif ty == 'hall':                                     # terminal: geniş yankılı konuşma uğultusu
        x = band(noise(d), 250, 2200); tt = np.arange(len(x)) / SR
        put(sfx, t0, x * (.7 + .3 * np.sin(2 * np.pi * 1.3 * tt) * np.sin(2 * np.pi * .37 * tt)) * np.minimum(1, np.minimum(tt / .6, (d - tt) / .6)), .06)
    elif ty == 'wheels':                                   # bavul tekerleği karo derzlerinde tık tık
        k = 0.0
        while k < d: put(sfx, t0 + k, band(noise(.03), 800, 5000) * env(int(.03 * SR), .001, .01), .12); k += .19
    elif ty == 'chime':                                    # anons zili: üç nota
        for i, f in enumerate(('A4', 'F#4', 'D4')): put(sfx, t0 + i * .32, bell(NOTE[f], 1.2), .1)
    elif ty == 'zip':                                      # fermuar
        dd = .45; tt = T(dd); x = band(noise(dd), 2000, 9000) * (np.sin(2 * np.pi * 70 * tt) > 0) * np.sin(np.pi * tt / dd); put(sfx, t0, x, .14)
    elif ty == 'pop':                                      # çantadan fırlayan eşya: hafif "püf" + düşüş tıkı
        put(sfx, t0, band(noise(.08), 300, 2000) * env(int(.08 * SR), .002, .03), .2); put(sfx, t0 + .45, band(noise(.04), 600, 4000) * env(int(.04 * SR), .001, .01), .12)
    elif ty == 'grumble':                                  # sıradakilerin homurtusu: alçak, kapalı mırıltılar
        for k in range(6):
            f0 = 120 + k * 35; x = band(noise(.4), f0, f0 * 2.5) * env(int(.4 * SR), .08, .2); put(sfx, t0 + k * .21, x, .35)
    elif ty == 'drawer':                                   # ahşap çekmece kayışı + tık
        dd = .5; put(sfx, t0, band(noise(dd), 150, 1200) * np.sin(np.pi * T(dd) / dd), .12); put(sfx, t0 + .5, band(noise(.04), 500, 3000) * env(int(.04 * SR), .001, .015), .2)
    elif ty == 'steps':                                    # koşan adımlar
        k = 0.0
        while k < d: put(sfx, t0 + k, band(noise(.06), 80, 900) * env(int(.06 * SR), .001, .02), .3); k += .17
    elif ty == 'door':                                     # araba kapısı: tok kapanma
        put(sfx, t0, (np.sin(2 * np.pi * 70 * T(.25)) + band(noise(.25), 100, 900)) * env(int(.25 * SR), .002, .06), .4)
    elif ty == 'tick':                                     # saat tik takı
        k = 0.0; i = 0
        while k < d: put(sfx, t0 + k, band(noise(.02), 2500 if i % 2 else 1800, 8000) * env(int(.02 * SR), .0005, .006), .25); k += .5; i += 1
    elif ty == 'meow':                                     # kısa, sorgulayan miyav: perde yükselip iner
        dd = .55; tt = T(dd); f = 520 + 260 * np.sin(np.pi * tt / dd) ** 2
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) + .4 * np.sin(4 * np.pi * np.cumsum(f) / SR); put(sfx, t0, band(x, 300, 4000) * np.sin(np.pi * tt / dd) ** 1.5, .12)
    elif ty == 'flash':                                    # beyaz flaş: kısa parlak süpürme
        put(sfx, t0 - .1, band(noise(.3), 2000, 12000) * np.sin(np.pi * T(.3) / .3), .1)
    elif ty == 'creak':                                    # hasır sepet ve ip gıcırtısı: kısa, perdesi kayan sürtünme
        dd = .35; tt = np.arange(int(dd * SR)) / SR; f = 420 + 160 * np.sin(2 * np.pi * 2.2 * tt)
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) * (np.random.default_rng(int(t0 * 100)).random(len(tt)) > .55) * np.sin(np.pi * tt / dd) ** 2
        put(sfx, t0, band(x, 250, 2500), .07)
    elif ty == 'stampede':                                 # ninja sürüsü: yoğun, hızlı, boğuk adım gümbürtüsü
        for k in range(int(d * 22)): put(sfx, t0 + k / 22 + rng.random() * .02, band(noise(.05), 80, 900) * env(int(.05 * SR), .002, .02), .25 + .15 * rng.random())
    elif ty == 'clank':                                    # demir merdivende adımlar: metalik tın tın
        for k in range(int(d * 7)): f = 900 + rng.random() * 500; tt = T(.18); put(sfx, t0 + k / 7, (np.sin(2 * np.pi * f * tt) + .5 * np.sin(2 * np.pi * f * 2.4 * tt)) * np.exp(-tt * 28), .12)
    elif ty == 'plane':                                    # uçak: yükselen, tepeden geçen, uzaklaşan jet uğultusu
        x = band(noise(d), 60, 2600); tt = np.arange(len(x)) / SR; c0 = c.get('peak', 1.5)
        put(sfx, t0, x * np.exp(-((tt - c0) / 1.3) ** 2) * .9 + band(noise(d), 40, 300) * np.exp(-((tt - c0) / 2.2) ** 2) * .6, .5)
    elif ty == 'wind':                                     # yüksekte hafif rüzgâr
        x = band(noise(d), 150, 1100); tt = np.arange(len(x)) / SR
        put(sfx, t0, x * (.7 + .3 * np.sin(2 * np.pi * .23 * tt)) * np.minimum(1, np.minimum(tt / 1.0, (d - tt) / 1.0)), .05)
    elif ty == 'laugh':                                    # gülüş yerine iki kısa neşeli çan
        put(sfx, t0, kalimba(NOTE['D5'], .5), .12); put(sfx, t0 + .18, kalimba(NOTE['F#5'], .5), .12)
    elif ty == 'evening':                                  # akşam: hafif rüzgâr ve uzak cırcır böceği
        x = band(noise(d), 200, 900); tt = np.arange(len(x)) / SR; put(sfx, t0, x * np.minimum(1, np.minimum(tt / .8, (d - tt) / .8)), .04)
        cr = np.sin(2 * np.pi * 4300 * tt) * (np.sin(2 * np.pi * 28 * tt) > .6) * (np.sin(2 * np.pi * .9 * tt) > 0); put(sfx, t0, cr * np.minimum(1, tt / 1.5), .012)

# ------------------------------------------------------------------ miks: ses üstte, müzik sesin altında ve konuşurken kısılır
voice = load(story / 'voice' / 'voice.wav'); voice = np.pad(voice, (0, max(0, N - len(voice))))[:N]
win = int(.05 * SR); ve = np.sqrt(np.convolve(voice ** 2, np.ones(win) / win, mode='same'))
active = np.convolve((ve > .02).astype(float), np.ones(int(.25 * SR)) / int(.25 * SR), mode='same')
duck = 1 - .45 * np.clip(active, 0, 1)
def rms(x): return np.sqrt(np.mean(x[np.abs(x) > 1e-5] ** 2)) if np.any(np.abs(x) > 1e-5) else 1
vr = rms(voice)
music *= (vr / rms(music)) * 10 ** (-17 / 20)
sfx *= (vr / max(rms(sfx), 1e-6)) * 10 ** (-16 / 20)
mix = voice + music * duck + sfx
fl = int(.4 * SR); mix[-fl:] *= np.linspace(1, 0, fl)
out = story / 'audio'
save(out / 'music.wav', music * duck); save(out / 'sfx.wav', sfx)
save(out / 'premix.wav', mix / max(1e-6, np.abs(mix).max()) * .7)
# AAC kodlama tepeyi yükseltir: TP -2,8 (analizde örnek videonun -1,9 dBTP'ye çıktığı görüldü)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(out / 'premix.wav'), '-af', 'loudnorm=I=-14:TP=-2.8:LRA=11,aresample=48000', str(out / 'mix.wav')], check=True)
print('OK mix.wav', round(DUR, 2), 's')
