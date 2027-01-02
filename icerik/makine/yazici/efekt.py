# Yazıcı olay sesleri (miks.py içinde çalışır)
acilis(); gecisler((3,)); AL_ = json.load(open(__import__('os').path.join(__import__('os').path.dirname(sys.argv[1]) or '.', 'alt.json')))
def KE(i, b, n=0, v=.5):
    nr = lambda x: x.lower().replace('i̇', 'i').replace('ı', 'i'); b = tuple(nr(x) for x in ((b,) if isinstance(b, str) else b)); z = [w['a'] for g in AL_ for w in g['w'] if T[i] - .02 <= w['a'] < T[i + 1] and nr(w['t']).startswith(b)]; return z[n] if len(z) > n else T[i] + v * D[i]
def onay(t, g=.3): ekle(bip(880, .12), t, g); ekle(bip(1318, .2), t + .09, g)
def olmaz(t, g=.4): ekle(bip(300, .35), t, g); ekle(bip(226, .35), t + .12, g * .8)
def esne(t, d=.5, g=.2, a=150, b=70): q = tt(d); ekle(np.sin(2 * np.pi * np.cumsum(a + b * np.sin(np.pi * q / d)) / SR) * np.sin(np.pi * q / d) + .4 * metal([310, 640], d, 6), t, g)
def su(t, d, g=.14, az=None):
    q = tt(d); n = bant(R.normal(0, 1, len(q)), 250, 1500) * (.7 + .3 * np.sin(2 * np.pi * 3.1 * q + np.sin(q * 7))) + .3 * bant(R.normal(0, 1, len(q)), 2000, 6000); e = np.minimum(1, q / .15) * np.minimum(1, (d - q) / .2) * (az(q / d) if az else 1); ekle(n * e, t, g)
def ruzgar(t, d, g=.10): q = tt(d); ekle(bant(R.normal(0, 1, len(q)), 180, 700) * (.55 + .45 * np.sin(2 * np.pi * .45 * q)) * np.minimum(1, q / .3) * np.minimum(1, (d - q) / .3), t, g)
def cirt(t, n=6, ar=.07, g=.4): [ekle(tik(), t + k * ar, g) for k in range(n)]
def serit(t, d, a=900, b=2600, g=.3, hiz=None):
    """çelik şeridin çıkarken/sararken çıkardığı hışırtı"""
    q = tt(d); n = bant(R.normal(0, 1, len(q)), a, b * 2) * (.6 + .4 * np.sin(2 * np.pi * np.cumsum(28 + 40 * q / d) / SR)) + .25 * np.sin(2 * np.pi * np.cumsum(a * .5 + (b - a) * .35 * q / d) / SR); ekle(n * np.minimum(1, q / .05) * np.minimum(1, (d - q) / .04), t, g)
def sak(t, g=.9): ekle(metal([740, 1830, 3120, 5200], .35, 14), t, g); ekle(vur(95, .3), t, g * .8); ekle(tik(), t, g)
def kur_(t, d, n, g=.3): [ekle(tik(), t + d * (k / n) ** .9, g * (.6 + .4 * k / n)) for k in range(n)]
def motor_(t, d, f0=150, g=.12):
    """kafa motoru: kısa vınlama"""
    q = tt(d); h = np.sin(np.pi * q / d) ** .5; p = 2 * np.pi * np.cumsum(f0 * (.6 + .4 * h)) / SR; ekle((np.sin(p) + .5 * np.sin(2 * p) + .25 * np.sin(5 * p)) * h + .3 * bant(R.normal(0, 1, len(q)), 1500, 5000) * h, t, g)
def damla(t, g=.4): q = tt(.16); ekle(np.sin(2 * np.pi * np.cumsum(500 + 1500 * (q / .16) ** 2) / SR) * np.exp(-q * 22), t, g)
def kaynar(t, d, g=.25): q = tt(d); ekle(bant(R.normal(0, 1, len(q)), 400, 3800) * (q / d) ** 1.5 * np.minimum(1, (d - q) / .05), t, g)
motor_(T[0] + .05, .5 * D[0], 130, .13); [ekle(tik(), z, .22) for z in np.arange(T[0] + .1, T[0] + .5 * D[0], .21)]; [damla(KE(0, 'milyonlarca', 0, .3) + .11 * k, .22) for k in range(6)]; ekle(bip(880, .15), KE(0, 'nasıl', 0, .8), .25)
olmaz(KE(1, ('kafası', 'hayır'), 0, .4), .3); [damla(z, .12) for z in np.arange(T[1] + .2, T[2] - .4, .17)]; onay(KE(1, 'damlaları', 0, .7), .25)
h = T[2] + D[2] * .42; ascii_(h - .6, 1.3); ekle(hus(1.0, 200, 2400), h, .3); su(h + .1, .9, .16)
for b, v in (('mürekkep', .1), ('incecik', .4), ('ısıtıcı', .85)): ekle(bip(1250, .09), KE(3, b, 0, v), .16); ekle(tik(), KE(3, b, 0, v), .05)
ekle(cizik(.6), T[3] + .75, .22, -.3); ekle(bip(620, .3), T[4] + .3, .2); vizilti(T[4] + .3, 1.6); kaynar(KE(4, 'kaynar', 0, .7) - .9, 1.7, .3); onay(KE(4, 'saniyenin', 0, .3), .2)
g = KE(5, 'fırla', 0, .8); kaynar(T[5] + .1, g - T[5] - .05, .4); ekle(vur(120, .4), g, .7); damla(g + .03, .6); ekle(vur(190, .12), T[6] + .02, .3)
ekle(hus(.5, 300, 2600), KE(6, ('söner', 'kaybolur'), 0, .2) - .1, .3); g = KE(6, 'mürekkep', 0, .5); su(g - .1, max(.5, KE(6, ('delik', 'sıra'), 0, .8) - g), .3); onay(KE(6, ('delik', 'sıra'), 0, .8), .28)
for k in range(int(D[7] / .62)): z = T[7] + k * .62; motor_(z, .50, 170 if k % 2 else 150, .15); ekle(tik(), z + .54, .5)
ekle(cizik(.5), T[7] + .62 * D[7], .2)
for j, (b, v) in enumerate((('mavi', .35), ('pembe', .42), ('sarı', .48), ('siyah', .55))): z = KE(8, b, 0, v); ekle(bip(523 * 2 ** ((0, 4, 7, 12)[j] / 12), .25), z, .28); ekle(vur(160, .15), z, .35)
z = KE(8, 'gözün', 0, .75); ekle(hus(1.2, 150, 2600), z - .2, .35); onay(z + .8, .22)
g = KE(9, 'bu', 0, .5); ekle(hus(.7, 120, 1200), T[9] + .05, .3); ekle(vur(80, .4), T[9] + .35 * D[9], .4); onay(KE(9, 'onda', 0, .3), .22); z = g + .75; kaynar(z - .1, .5, .5); [damla(z + .12 + .09 * k, .3) for k in range(14)]; projektor(g + 1.3, max(.5, T[10] - g - 1.5))
olmaz(KE(10, ('bazı', 'delikler'), 0, .35), .32); z = KE(10, ('menüden', 'yazıcının'), 0, .7); piksel(z - .5); motor_(z, 1.0, 110, .16); onay(T[11] - .6, .28)
for z in (0, .7): ekle(bip(880, .35) + .5 * bip(1320, .35), T[11] + z, .22)
h = KE(11, ('düğmesinden', 'önce'), 0, .4); ekle(tik(), T[11] + .25 * (h - T[11]) + .2, .7); ekle(vur(140, .25), T[11] + .3 * (h - T[11]) + .2, .5); olmaz(T[11] + 1.0, .3); ekle(tik(), h, .6); ekle(bip(1000, .1), h + .03, .3); motor_(h + .1, .75 * (T[12] - h), 120, .17); ekle(vur(90, .3), h + .93 * (T[12] - h), .6); kapanis_s(12)
