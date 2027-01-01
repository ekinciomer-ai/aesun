# Şerit metre olay sesleri (miks.py içinde çalışır)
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
def serit(t, d, a=900, b=2600, g=.3, hiz=None):
    """çelik şeridin çıkarken/sararken çıkardığı hışırtı"""
    q = tt(d); n = bant(R.normal(0, 1, len(q)), a, b * 2) * (.6 + .4 * np.sin(2 * np.pi * np.cumsum(28 + 40 * q / d) / SR)) + .25 * np.sin(2 * np.pi * np.cumsum(a * .5 + (b - a) * .35 * q / d) / SR); ekle(n * np.minimum(1, q / .05) * np.minimum(1, (d - q) / .04), t, g)
def sak(t, g=.9): ekle(metal([740, 1830, 3120, 5200], .35, 14), t, g); ekle(vur(95, .3), t, g * .8); ekle(tik(), t, g)
def kur_(t, d, n, g=.3): [ekle(tik(), t + d * (k / n) ** .9, g * (.6 + .4 * k / n)) for k in range(n)]
a = KE(0, ('bıraktı', 'bir'), 0, .35) + .05 * D[0]; serit(T[0] + .05, a - T[0] - .5, 700, 1500, .22); serit(a, .07 * D[0] + .05, 1500, 4200, .6); sak(a + .07 * D[0], 1.); ekle(bip(880, .15), KE(0, ('onu', 'peki'), 0, .75), .25)
for z in np.arange(T[1] + .2, T[2] - .5, .449): ekle(tik(), z, .55); ekle(metal([1400, 2900], .12, 30), z, .2)
olmaz(KE(1, ('bozuk', 'bozulmuş'), 0, .4), .35); onay(KE(1, ('aslında', 'hayır'), 0, .55))
h = T[2] + D[2] * .42; ascii_(h - .6, 1.3); ekle(hus(1.0, 200, 2400), h, .3); ekle(metal([240, 610, 1330], 1., 5), h + .1, .2)
for b, v in ((('makara', 'büyük'), .2), (('çelik', 'şerit'), .4), ('yassı', .8)): ekle(bip(1250, .09), KE(3, b, 0, v), .16); ekle(tik(), KE(3, b, 0, v), .05)
ekle(cizik(.6), T[3] + .75, .22, -.3); serit(T[4] + .1, D[4] - .3, 700, 1700, .16); kur_(T[4] + .2, D[4] - .5, 26, .30); esne(KE(4, ('ortadaki', 'yay'), 0, .4), 1.1, .2, 130, 150); onay(KE(4, ('senin', 'kolunun'), 0, .65), .22)
esne(T[5] + .1, .9, .25, 320, -160); serit(T[5] + .08 * D[5], .85 * D[5], 900, 3000, .26); sak(T[5] + .95 * D[5], .55)
g = KE(6, ('bir', 'takoz'), 0, .35); serit(T[6] + .1, g - T[6] - .05, 800, 2000, .2); sak(g + .09 * D[6], .7); [esne(z, .4, .14, 160, 50) for z in np.arange(KE(6, 'yay', 0, .6), T[7] - .5, .5)]; onay(KE(6, 'yay', 0, .6) + .4, .22)
serit(T[7] + .1, .45 * D[7], 700, 1500, .16); esne(T[7] + .3 * D[7], 1.2, .25, 240, -130); ekle(cizik(.6), T[7] + .55 * D[7], .2, .3); onay(KE(7, 'tıpkı', 0, .65), .28)
vizilti(T[8] + .25, 1.2); g, h = KE(8, ('kenara', 'tahtaya'), 0, .4), KE(8, 'duvara', 0, .6); ekle(hus(.5, 200, 2000), g - .9, .3); ekle(tik(), g + .09 * D[8], .7); ekle(vur(150, .2), g + .09 * D[8], .5); ekle(vur(80, .5), h - .02, .6); ekle(tik(), h + .09 * D[8], .7); onay(KE(8, ('ölçü', 'böylece'), 0, .85), .3)
g = KE(9, ('kancayı', 'onu'), 0, .55); ekle(bip(880, .2), T[9] + .2, .25); [ekle(tik(), z, .5) for z in np.arange(T[9] + .46, g - .1, .924)]
for z in np.arange(g + .28, T[10] - .1, .62): ekle(metal([610, 1490, 2730, 4100], .5, 9), z, .7); ekle(vur(110, .25), z, .8)
olmaz(g + .9, .35); serit(T[10] + .2, KE(10, ('kutuyu', 'kutunun'), 0, .45) - T[10] - .5, 800, 1700, .2); g = KE(10, ('kutuyu', 'kutunun'), 0, .45); ekle(vur(90, .4), g + .05 * D[10], .6); z = KE(10, ('üstünde', 'okuduğun'), 0, .7); piksel(z); onay(z + .5, .25)
for z in (0, .7): ekle(bip(880, .35) + .5 * bip(1320, .35), T[11] + z, .22)
serit(T[11] + .16 * D[11], .06 * D[11] + .05, 1500, 4200, .5); olmaz(T[11] + .24 * D[11], .3); z = KE(11, ('yavaş', 'onu'), 0, .75) - .04 * D[11]; serit(z, T[12] - z - .1, 700, 1300, .16); kapanis_s(12)
