# Karışım: anlatım (tek ses) + Müzik Üret parçası + kodla efektler, -14 LUFS.  python3 ses.py kh_02_golge
# <bolum>/ses.json: efekt [tip, parça, kelime|null (parça başı)|"~" (parça sonu), kayma sn, güç]; ortam [tip, parça, kelime|null, bitiş (aynı parçada kelime | "~PNN"), güç]; sessiz: bu parçalardan sonra müzik kısılır
# Yasak (Ömer): vışh, din-don, tıs/hışırtı. Perdeye dokunulmaz.
import json, os, re, subprocess, sys, numpy as np
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..', sys.argv[1])); Z = json.load(open('zaman.json')); C = json.load(open('ses.json', encoding='utf-8')); PT = Z['parca']; DUR = Z['DUR']; SR = 48000; N = int(DUR * SR); rng = np.random.default_rng(4); KH = '../kapanmayan-hat/mix.py'
src = open(KH, encoding='utf-8').read(); W = PT; exec(src[src.index('def load('):src.index('fx = np.zeros')])
kc = lambda s: s.replace('I', 'ı').replace('İ', 'i').lower()
def zam(p, k): return PT[p][0] if k is None else PT[p][1] if k == "~" else next(w['start'] for w in Z['words'] if w['part'] == p and kc(w['word']).startswith(k))
sn = lambda f, s: np.sin(2 * np.pi * f * s)
def tikla(f=1900, d=.03): s = T(d); return (sn(f, s) + .5 * sn(f * 1.7, s)) * np.exp(-s * 190)
def tahta(f=210): s = T(.18); return (sn(f, s) + .45 * sn(f * 2.7, s) + .2 * sn(f * 5.1, s)) * np.exp(-s * 38)
def deklansor(): x = np.zeros(int(.3 * SR)); put(x, 0, tikla(2300), .7); put(x, .012, tahta(420), .5); put(x, .11, tikla(1700), .8); put(x, .118, tahta(300), .6); return x
def boru(): s = T(.9); return sum(a * sn(f, s) * np.exp(-s * q) for f, a, q in ((412, 1, 9), (1093, .5, 13), (2140, .22, 22), (3390, .1, 34)))          # metal boruya vurma
def saat(): x = np.zeros(int(.1 * SR)); put(x, 0, tikla(2600, .02), .8); put(x, .004, tahta(700), .3); return x
def dudukf(): s = T(.75); return sn(1, np.cumsum(2150 + 70 * np.sign(np.sin(2 * np.pi * 24 * s))) / SR) * np.minimum(1, np.minimum(s / .03, (.75 - s) / .12)) * .6
E_ = dict(kart=card, cekmece=drawer, zil=ring, tik=lambda: tahta(520), vur=lambda: (lambda s: np.sin(2 * np.pi * 110 * s * (1 - .2 * s)) * np.exp(-s * 22))(T(.22)), kalem=lambda: (lambda s: np.sin(2 * np.pi * np.cumsum(np.linspace(210, 150, len(s))) / SR) * np.sin(np.pi * s / .3) ** 2)(T(.3)),
    deklansor=deklansor, tahta=tahta, kapi=lambda: tahta(150), boru=boru, saat=saat, duduk=dudukf, adim=lambda: tahta(95), dugme=lambda: tikla(1200, .05), pop=lambda: (lambda s: np.sin(2 * np.pi * np.cumsum(np.linspace(300, 720, len(s))) / SR) * np.sin(np.pi * s / .09) ** 2)(T(.09)))
def anahtarlar():     # anahtar şıngırtısı
    x = np.zeros(int(.5 * SR))
    for u, f, g in ((0, 3100, 1), (.045, 4200, .7), (.10, 3600, .8), (.17, 4700, .45), (.25, 3300, .3)): s = T(.22); put(x, u, (sn(f, s) + .6 * sn(f * 1.47, s) + .3 * sn(f * 2.09, s)) * np.exp(-s * 26), g)
    return x
def koy(): x = np.zeros(int(.4 * SR)); put(x, 0, tahta(260), .6); put(x, .004, anahtarlar()[:int(.35 * SR)], .5); return x      # metal anahtar tahtaya konur
def sap(): x = np.zeros(int(.3 * SR)); put(x, 0, tahta(105), .9); put(x, .075, tahta(290), .75); put(x, .082, tikla(900, .04), .3); return x      # bol ayakkabı: topuk iner, taban çarpar
def patla(): x = np.zeros(int(.4 * SR)); put(x, 0, tahta(80), 1); put(x, .006, tikla(1300, .05), .8); put(x, .02, tahta(340), .6); return x
def koytas(): x = np.zeros(int(.3 * SR)); put(x, 0, tahta(330), .8); put(x, .003, tikla(1500, .04), .5); put(x, .07, tahta(410), .3); return x      # taş taşa konur
def kurek():     # kar küreği "hart": sık tahta tanecikleri + kar yığınının düşüşü (hışırtı yok)
    x = np.zeros(int(.5 * SR)); [put(x, .02 * i, tahta(170 + 14 * i), .16 + .05 * i) for i in range(11)]; put(x, .27, tahta(105), .9); return x
def makas():     # makas "şık şık": iki metal ağız kapanır
    x = np.zeros(int(.22 * SR)); put(x, 0, tikla(3300, .04), .55); put(x, .055, tikla(2500, .05), 1); put(x, .058, tahta(640), .3); return x
def para():      # bozukluk avuca düşer
    x = np.zeros(int(.3 * SR)); [put(x, u, sum(q * sn(f * m, T(.2)) * np.exp(-T(.2) * 24) for m, q in ((1, 1), (1.52, .6), (2.31, .3))), g) for u, f, g in ((0, 2900, 1), (.07, 3150, .5), (.12, 3000, .25))]; return x
def iplik():     # gerilen ipliğe dokunma: kısa, tok tel
    s = T(.32); return sum(q * sn(330 * m, s) * np.exp(-s * (9 + 7 * m)) for m, q in ((1, 1), (2.01, .5), (3.03, .25), (4.1, .12)))
def kop(): x = np.zeros(int(.35 * SR)); put(x, 0, iplik(), .6); put(x, .004, tikla(1500, .05), .9); put(x, .01, tahta(620), .5); return x      # ip kopar
def dus():       # düğme tahtaya düşer, iki kez seker
    x = np.zeros(int(.95 * SR)); [(put(x, u, tahta(560 + 60 * i), .8 * q), put(x, u, tikla(2100, .03), .5 * q)) for i, (u, q) in enumerate(((0, 1), (.42, .6), (.7, .35)))]; return x
E_.update(iplik=iplik, kop=kop, dus=dus, makas=makas, para=para, kurek=kurek, koytas=koytas, anahtar=anahtarlar, koy=koy, sap=sap, patla=patla)
fx = np.zeros(N)
for tip, p, k, kay, g in C.get('efekt', []): put(fx, max(0, zam(p, k) + kay), E_[tip](), g)
NOT = {n: i for i, n in enumerate('C C# D D# E F F# G G# A A# B'.split())}
def pnota(n, d=1.1):  # kodla piyano: '-' es; ad+oktav (C4)
    f = 440 * 2 ** ((NOT[n[:-1]] + 12 * int(n[-1]) - 57) / 12); s = T(d); return sum(a * sn(f * m * (1 + .0004 * m * m), s) * np.exp(-s * (2.6 + 1.1 * m)) for m, a in ((1, 1), (2, .5), (3, .28), (4, .14), (5, .07))) * np.minimum(1, s / .004) * np.minimum(1, (d - s) / .08)
for p, k, kay, dizi, adim, g in C.get('melodi', []):   # [parça, kelime, kayma, "C4 E4 -", nota arası sn, güç]
    for i, n in enumerate(dizi.split()):
        if n != '-': put(fx, zam(p, k) + kay + i * adim, pnota(n), g)
def dalga(d): t = T(d); return band(rng.standard_normal(len(t)), 70, 420) * (.45 + .55 * np.sin(2 * np.pi * .16 * t - 1) ** 2) * 6
def kus(d):
    g = np.zeros(int(d * SR)); u = .3
    while u < d - .6:
        f = rng.uniform(2500, 3900)
        for k in range(rng.integers(2, 5)): s = T(.075); put(g, u + k * .1, np.sin(2 * np.pi * np.cumsum(np.linspace(f, f * 1.25, len(s))) / SR) * np.sin(np.pi * s / .075) ** 2)
        u += rng.uniform(.6, 1.3)
    return g
def cirlak(d): t = T(d); return np.sin(2 * np.pi * 4200 * t) * (np.sin(2 * np.pi * 27 * t) > .5) * (np.sin(2 * np.pi * .8 * t) > 0)
def tiktak(d):
    g = np.zeros(int(d * SR)); [put(g, u, saat(), 1 if i % 2 else .75) for i, u in enumerate(np.arange(.05, d - .15, .5))]; return g
def tren(d):
    g = np.zeros(int(d * SR)); [put(g, u + o, tahta(120), .8) for u in np.arange(.05, d - .5, .9) for o in (0, .13)]; return g
def ruzgar(d): t = T(d); return band(rng.standard_normal(len(t)), 60, 300) * (.5 + .5 * np.sin(2 * np.pi * .11 * t)) * 7
O_ = dict(dalga=dalga, kus=kus, cirlak=cirlak, tiktak=tiktak, tren=tren, ruzgar=ruzgar)
for tip, p, k, bit, g in C.get('ortam', []):
    a = zam(p, k); b = PT[bit[1:]][1] + .4 if bit.startswith('~') else zam(p, bit); x = O_[tip](b - a + .05); n = int((b - a) * SR); t = np.arange(n) / SR; put(fx, a, x[:n] * np.minimum(1, np.minimum(t / .5, (b - a - t) / .5)), g)
v = load('voice.wav'); v = np.pad(v, (0, max(0, N - len(v))))[:N]; rms = lambda x: np.sqrt(np.mean(x[np.abs(x) > 1e-3] ** 2))
m = load('muzik.mp3'); F = 4 * SR
while len(m) < N: r = np.linspace(0, 1, F); m = np.r_[m[:-F], m[-F:] * np.sqrt(1 - r) + m[:F] * np.sqrt(r), m[F:]]
tt = np.arange(N) / SR; m = m[:N] * rms(v) / rms(m) * 10 ** (C.get('muzik', -15) / 20); k = int(.3 * SR); act = np.convolve((np.abs(v) > .02).astype(float), np.ones(k) / k, 'same'); m *= 1 - .4 * np.clip(act * 1.6, 0, 1); m *= np.minimum(1, tt / 1.5) * np.minimum(1, (DUR - tt) / 2.)
for p in C.get('sessiz', []): m *= 1 - .7 * np.exp(-((tt - PT[p][1] - .3) / .5) ** 2)
mix = v + m + fx * rms(v) / .12; print('müzik/ses dB', round(20 * np.log10(rms(m) / rms(v)), 1)); o = 'premix.wav'; story = __import__('pathlib').Path('.')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', o], input=(mix / np.abs(mix).max() * .7).astype(np.float32).tobytes(), check=True)
exec(src[src.index('import re\ndef olc'):].replace("story / 'audio/mix.wav'", "'mix.wav'"))
