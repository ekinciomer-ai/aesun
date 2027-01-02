# Direksiyon olay sesleri (miks.py içinde çalışır)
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
def motor(t, d, f0=62, g=.10, son=None):
    """çalışan motor uğultusu; son: kapanış anında devir düşer"""
    q = tt(d); f = np.full(len(q), float(f0)); e = np.minimum(1, q / .2) * np.minimum(1, (d - q) / .15)
    if son is not None: w = np.clip((q - son) / .6, 0, 1); f = f * (1 - .7 * w); e = e * (1 - w)
    p = 2 * np.pi * np.cumsum(f) / SR; ekle((np.sin(p) + .6 * np.sin(2 * p + .4) + .35 * np.sin(3 * p) + .2 * bant(R.normal(0, 1, len(q)), 100, 900)) * e, t, g)
def gicir(t, d, g=.16, f=210): q = tt(d); ekle(np.sign(np.sin(2 * np.pi * np.cumsum(f + 60 * np.sin(2 * np.pi * 2.3 * q)) / SR)) * bant(R.normal(0, 1, len(q)), 300, 2500) * np.sin(np.pi * q / d) ** .5, t, g)
def inle(t, d, g=.10): q = tt(d); p = 2 * np.pi * np.cumsum(330 + 120 * np.sin(np.pi * q / d) + 9 * np.sin(2 * np.pi * 11 * q)) / SR; ekle((np.sin(p) + .5 * np.sin(2 * p) + .3 * np.sin(3 * p)) * np.sin(np.pi * q / d) ** .6, t, g)
motor(T[0], D[0], 58, .12); ekle(hus(.8, 150, 1400), KE(0, 'tek', 0, .2), .25); onay(KE(0, 'tek', 0, .2) + .2, .2); ekle(bip(880, .15), KE(0, ('bu', 'sana'), 0, .65), .25)
g = KE(1, ('bugün', 'şimdi'), 0, .6); projektor(T[1] + .3, g - T[1] - .7); [gicir(z, .45, .16, 190 + 15 * k) for k, z in enumerate(np.arange(T[1] + .5, g - .6, .62))]; onay(g, .3); su(g + .1, max(.4, T[2] - g - .3), .22)
h = T[2] + D[2] * .42; ascii_(h - .6, 1.3); ekle(hus(1.0, 200, 2400), h, .3); ekle(metal([240, 610, 1330], 1., 5), h + .1, .2)
for b, v in (('küçük', .15), ('uzun', .5), ('piston', .9)): ekle(bip(1250, .09), KE(3, b, 0, v), .16); ekle(tik(), KE(3, b, 0, v), .05)
ekle(cizik(.6), T[3] + .75, .22, -.3); motor(T[4], D[4], 74, .09); su(T[4] + .1, D[4] - .3, .22); onay(KE(4, 'düz', 0, .4), .25)
g = KE(5, 'içerideki', 0, .35); esne(g, 1.2, .3, 170, 150); h = KE(5, ('yağın', 'yağa'), 0, .8); ekle(vur(110, .3), h - .1, .5); su(h - .1, max(.5, T[6] - h), .32)
su(T[6], D[6] - .2, .30, lambda q: .5 + .5 * q); g = KE(6, 'piston', 0, .4); ekle(hus(1.2, 100, 900), g, .4); ekle(vur(70, .6), g, .4); ekle(vur(60, .8), KE(6, 'tekerlekler', 0, .6), .5); onay(KE(6, ('ağır', 'asıl'), 0, .8), .25)
su(T[7] + .1, .28 * D[7], .14); su(T[7] + .3 * D[7], .32 * D[7], .36); esne(T[7] + .28 * D[7], .7, .25, 200, 160); h = KE(7, 'bırakınca', 0, .6); esne(h, .6, .25, 320, -170); ekle(cizik(.6), T[7] + .55 * D[7], .2); onay(h + .6, .2)
su(T[8] + .1, .25 * D[8], .25, lambda q: 1 - q); olmaz(T[8] + .2, .28); [ekle(tik(), z, .4) for z in np.arange(T[8] + .32 * D[8], T[9] - .2, .2)]; h = KE(8, ('ama', 'fakat'), 0, .8); gicir(h, max(.5, T[9] - h - .1), .22)
ekle(metal([520, 1040, 1560], 1., 4), T[9] + .2, .25); h = KE(9, ('seri', 'satılan', 'ama'), 0, .5); z_ = .55 * (T[10] - h); [ekle(tik(), h + z_ * k / 25, .3) for k in range(25)]; onay(h + z_, .32); ekle(cizik(.5), T[9] + .7, .2)
inle(T[10] + .2, 1.1, .12); inle(T[10] + 1.3, .9, .10); olmaz(KE(10, 'yağ', 0, .5), .3); h = KE(10, ('ustana', 'hemen'), 0, .75); su(h + .1, max(.5, T[11] - h - .3), .35); onay(T[11] - .6, .25)
for z in (0, .7): ekle(bip(880, .35) + .5 * bip(1320, .35), T[11] + z, .22)
h = KE(11, 'pompa', 0, .5); motor(T[11], D[11], 66, .13, h - T[11] - .9); ruzgar(T[11], D[11], .14); olmaz(h, .3); h = KE(11, 'direksiyon', 0, .7); gicir(h, max(.5, T[12] - h - .1), .2); kapanis_s(12)
