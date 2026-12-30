# Senkromeç olay sesleri (miks.py içinde çalışır)
acilis(); gecisler((3,)); AL_ = json.load(open(__import__('os').path.join(__import__('os').path.dirname(sys.argv[1]) or '.', 'alt.json')))
def KE(i, *bl):
    for b in bl:
        z = [w['a'] for g in AL_ for w in g['w'] if T[i] - .02 <= w['a'] < T[i + 1] and w['t'].lower().replace('i̇', 'i').startswith(b)]
        if z: return z[0]
    return T[i] + .5 * D[i]
def motor(t, d, f=38, g=.10):
    q = tt(d); p = 2 * np.pi * np.cumsum(f * (1 + .02 * np.sin(2 * np.pi * 3 * q))) / SR; ekle(np.tanh(1.6 * (np.sin(p) + .6 * np.sin(2 * p + .7) + .35 * np.sin(3 * p))) * np.minimum(1, q / .15) * np.minimum(1, (d - q) / .15), t, g)
def disli(t, d, f0=210, f1=None, g=.05):
    """dönen dişli uğultusu"""
    q = tt(d); f = np.linspace(f0, f1 or f0, len(q)); p = 2 * np.pi * np.cumsum(f) / SR; ekle((np.sin(p) + .4 * np.sin(2 * p) + .25 * np.sin(3.01 * p)) * (.8 + .2 * np.sin(2 * np.pi * 9 * q)) * np.minimum(1, q / .1) * np.minimum(1, (d - q) / .12), t, g)
def gicir(t, d=.8, g=.4): q = tt(d); ekle(np.sign(np.sin(2 * np.pi * 47 * q + 3 * np.sin(2 * np.pi * 9 * q))) * bant(R.normal(0, 1, len(q)), 700, 5000) * np.minimum(1, q / .02) * np.minimum(1, (d - q) / .2), t, g); ekle(metal([610, 930, 1710], .6, 7), t, .3)
def tak(t, g=.7): ekle(vur(90, .25), t, g); ekle(metal([820, 1630, 2700], .4, 11), t, g * .6)
motor(T[0], D[0] + KE(1, 'aslında') - T[1], 42, .09); tak(T[0] + .16 * D[0], .7); tak(KE(0, 'içeride') + .10 * D[0], .4); disli(KE(0, 'içeride'), T[1] - KE(0, 'içeride'), 240)
ekle(bip(300, .35), KE(1, 'aslında'), .4); disli(KE(1, 'aslında'), T[2] - KE(1, 'aslında'), 240); ekle(bip(1046, .2), KE(1, 'hep', 'iç'), .3)
h = T[2] + D[2] * .42; ascii_(h - .6, 1.3); ekle(hus(1.0, 200, 2400), h, .3); ekle(metal([240, 610, 1330], 1., 5), h, .16)
disli(h, D[2] * .58 + D[3], 200, None, .035)
for b in ('altta', 'üstte', 'boşta', 'kayan'): ekle(bip(1250, .09), KE(3, b), .16); ekle(tik(), KE(3, b), .05)
ekle(cizik(.6), T[3] + .75, .22, -.3); disli(T[4], D[4], 220); q = tt(.2 * D[4]); ekle(bant(R.normal(0, 1, len(q)), 300, 1500) * np.sin(np.pi * q / q[-1]), KE(4, 'bir'), .14); tak(KE(4, 'bir') + .22 * D[4], .8)
g = KE(5, 'hemen'); disli(T[5], D[5], 300, None, .04); disli(T[5], D[5], 130, None, .04)
for z in np.arange(g + .12 * D[5], T[6] - .5, .95): gicir(z, .75, .30)
g = KE(6, 'dişliye'); e = KE(6, 'hızları'); disli(T[6], D[6], 300, None, .035); disli(T[6], e - T[6], 130, None, .04); disli(e, T[7] - e, 130, 300, .05); q = tt(max(.6, T[7] - g - .5)); ekle(bant(R.normal(0, 1, len(q)), 500, 3000) * np.sin(np.pi * q / q[-1]) ** .6, g, .12); ekle(bip(1046, .25), e + .2 * D[6], .35)
g = KE(7, 'eşitlenince'); disli(T[7], D[7], 300, None, .04)
for z in np.arange(T[7] + .4, g - .1, .5): ekle(metal([520, 980], .25, 14), z, .22)
ekle(bip(880, .2), g, .3); tak(KE(7, 'kayar') + .08 * D[7], 1.); disli(T[8], D[8], 260); motor(T[8], D[8], 48, .07); ekle(cizik(.6), T[8] + .8, .2); q = tt(1.6); ekle(np.sin(2 * np.pi * np.cumsum(280 + 420 * q / 1.6) / SR) * np.sin(np.pi * q / 1.6), KE(8, 'güç'), .10)
g = KE(9, 'ondan'); ekle(bip(1046, .25) + .5 * bip(1568, .25), KE(9, '1928'), .3); projektor(g, T[10] - g)
for j in (1, 2): tak(g + .2 * j * D[9], .7)
g = KE(10, 'araba'); disli(T[10], D[10], 170); ekle(bip(300, .35), KE(10, 'halka'), .4); gicir(g + .24 * D[10], 1., .36)
for z in (0, .7): ekle(bip(880, .35) + .5 * bip(1320, .35), T[11] + z, .22)
g = KE(11, 'çatal'); motor(T[11], g - T[11], 42, .07); q = tt(max(.6, T[12] - g - .2)); ekle(bant(R.normal(0, 1, len(q)), 900, 4200) * (.6 + .4 * np.sin(2 * np.pi * 8 * q)) * np.minimum(1, q / .3), g, .12); disli(g, T[12] - g, 220); kapanis_s(12)
