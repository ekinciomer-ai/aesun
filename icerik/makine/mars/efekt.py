# Marş motoru olay sesleri (miks.py içinde çalışır)
acilis(); gecisler((3,)); AL_ = json.load(open(__import__('os').path.join(__import__('os').path.dirname(sys.argv[1]) or '.', 'alt.json')))
def KE(i, b, n=0, v=.5):
    b = (b,) if isinstance(b, str) else b; z = [w['a'] for g in AL_ for w in g['w'] if T[i] - .02 <= w['a'] < T[i + 1] and w['t'].lower().replace('i̇', 'i').startswith(tuple(b))]; return z[n] if len(z) > n else T[i] + v * D[i]
def onay(t, g=.3): ekle(bip(880, .12), t, g); ekle(bip(1318, .2), t + .09, g)
def olmaz(t, g=.4): ekle(bip(300, .35), t, g); ekle(bip(226, .35), t + .12, g * .8)
def esne(t, d=.5, g=.2, a=150, b=70): q = tt(d); ekle(np.sin(2 * np.pi * np.cumsum(a + b * np.sin(np.pi * q / d)) / SR) * np.sin(np.pi * q / d) + .4 * metal([310, 640], d, 6), t, g)
def su(t, d, g=.14, az=None):
    q = tt(d); n = bant(R.normal(0, 1, len(q)), 250, 1500) * (.7 + .3 * np.sin(2 * np.pi * 3.1 * q + np.sin(q * 7))) + .3 * bant(R.normal(0, 1, len(q)), 2000, 6000); e = np.minimum(1, q / .15) * np.minimum(1, (d - q) / .2) * (az(q / d) if az else 1); ekle(n * e, t, g)
def ruzgar(t, d, g=.10): q = tt(d); ekle(bant(R.normal(0, 1, len(q)), 180, 700) * (.55 + .45 * np.sin(2 * np.pi * .45 * q)) * np.minimum(1, q / .3) * np.minimum(1, (d - q) / .3), t, g)
def cirt(t, n=6, ar=.07, g=.4): [ekle(tik(), t + k * ar, g) for k in range(n)]
def ugul(t, d, f0=95, f1=150, g=.16, ksk=0):
    """elektrik motoru / marş sesi; ksk: zorlanma titreşimi (Hz)"""
    q = tt(d); f = f0 + (f1 - f0) * np.minimum(1, q / .25) + (14 * np.sin(2 * np.pi * ksk * q) if ksk else 0); p = 2 * np.pi * np.cumsum(f) / SR; e = np.minimum(1, q / .05) * np.minimum(1, (d - q) / .12) * (1 - (.45 * np.sin(2 * np.pi * ksk * q) ** 2 if ksk else 0)); ekle((np.sign(np.sin(p)) * .30 + np.sin(2 * p) * .5 + .35 * np.sin(5.02 * p) + .25 * bant(R.normal(0, 1, len(q)), 700, 3800)) * e, t, g)
def motor(t, d, g=.3, f=42): q = tt(d); ekle(np.tanh(3 * np.sin(2 * np.pi * np.cumsum(f + 26 * np.exp(-q * 2.2)) / SR)) * (.6 + .4 * np.sin(2 * np.pi * f / 2 * q)) * np.minimum(1, q / .08) * np.minimum(1, (d - q) / .3) + .2 * bant(R.normal(0, 1, len(q)), 90, 700), t, g)
def klik(t, g=.6): ekle(tik(), t, g); ekle(metal([520, 1180, 2350], .25, 16), t, g); ekle(vur(120, .15), t, g * .7)
cirt(T[0] + .06 * D[0], 3, .05, .5); klik(T[0] + .15 * D[0], .5); ugul(T[0] + .16 * D[0], .28 * D[0], 120, 175, .20, 6); ekle(vur(55, .6), T[0] + .42 * D[0], .6); motor(T[0] + .42 * D[0], .58 * D[0], .20); ekle(bip(880, .15), KE(0, 'peki', 0, .6), .25)
g = KE(1, ('şimdi', 'bugün'), 0, .6); projektor(T[1] + .2, g - T[1] - .4)
for z in np.arange(T[1] + .3, g - .3, 1 / .62 / 2): esne(z, .5, .16, 110, 60); ekle(metal([260, 540], .2, 14), z + .2, .15)
klik(g + .75, .5); ugul(g + .8, T[2] - g - .8, 100, 185, .15); onay(g, .2)
h = T[2] + D[2] * .42; ascii_(h - .6, 1.3); ekle(hus(1.0, 200, 2400), h, .3); ekle(metal([240, 610, 1330], 1., 5), h + .1, .2)
for b, v in (('bir', .15), ('elektrik', .35), ('küçük', .6), ('kol', .85)): ekle(bip(1250, .09), KE(3, b, 0, v), .16); ekle(tik(), KE(3, b, 0, v), .05)
ekle(cizik(.6), T[3] + .75, .22, -.3); g = KE(4, ('demir', 'çubuğ'), 0, .55); q = tt(g - T[4] - .2); ekle(np.sin(2 * np.pi * 100 * q) * np.minimum(1, q / .6) + .3 * np.sin(2 * np.pi * 200 * q), T[4] + .2, .10); ekle(hus(.35, 200, 2500), g - .1, .35); klik(g + .14 * D[4], .8)
g, h = KE(5, ('küçük', 'iter'), 0, .4), KE(5, ('büyük', 'sokar', 'geçer'), 0, .7); esne(g - .2, .9, .2, 180, 90); ekle(metal([330, 780, 1620], .5, 9), h + .10 * D[5], .55); klik(h + .10 * D[5], .5)
g, h = KE(6, ('birleştirir', 'birbirine'), 0, .45), KE(6, 'akım', 0, .55); klik(g, .9); ekle(bant(R.normal(0, 1, int(.35 * SR)), 2500, 9000) * np.exp(-tt(.35) * 9), g, .5); ugul(h, T[7] - h, 70, 190, .22)
ugul(T[7], D[7], 185, 185, .13); ekle(cizik(.6), T[7] + .5 * D[7], .2, .3); onay(KE(7, 'hız', 0, .68), .28)
g, h = KE(8, ('tek', 'dişli'), 0, .4), KE(8, 'yoksa', 0, .78); ugul(T[8], g - T[8], 120, 130, .14); motor(T[8], D[8], .10); [ekle(tik(), g + .03 * k * k, .35) for k in range(5)]; ekle(metal([900, 1700, 2600], .8, 6), g, .2); ugul(g, T[9] - g, 220, 260, .05); onay(h, .28)
h = KE(9, 'evindeki', 0, .55); ugul(T[9], D[9], 185, 185, .09); q = tt(1.1); ekle(np.sin(2 * np.pi * np.cumsum(200 + 500 * q / 1.1) / SR) * np.sin(np.pi * q / 1.1), T[9] + .25, .10); piksel(T[9] + .48 * D[9]); ekle(bip(780, .2), h, .3); ekle(bip(420, .3), h + .7, .3)
z = KE(10, 'tık', 0, .2); klik(z, 1.); g = KE(10, ('bobin', 'çubuk'), 0, .65) - .03 * D[10]
for y in np.arange(g, T[11] - .4, 1.15): klik(y + .3, .7); klik(y + .95, .25)
olmaz(KE(10, 'çoğu', 0, .4), .35); g = KE(11, 'yoksa', 0, .7); ugul(T[11] + .12 * D[11], g - .24 * D[11] - T[11], 120, 165, .14, 5)
for z in (0, .7): ekle(bip(880, .35) + .5 * bip(1320, .35), T[11] + z, .22)
ugul(g, T[12] - g, 150, 240, .12, 3); ekle(hus(1.2, 1500, 7000), g + .1, .35); olmaz(g, .3); kapanis_s(12)
