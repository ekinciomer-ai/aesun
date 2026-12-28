# Debriyaj olay sesleri (miks.py içinde çalışır)
acilis(); gecisler((3,)); AL_ = json.load(open(__import__('os').path.join(__import__('os').path.dirname(sys.argv[1]) or '.', 'alt.json')))
def KE(i, b, n=0):
    z = [w['a'] for g in AL_ for w in g['w'] if T[i] - .02 <= w['a'] < T[i + 1] and w['t'].lower().replace('i̇', 'i').startswith(b)]; return z[n] if len(z) > n else T[i] + .5 * D[i]
def motor(t, d, f=38, g=.12, eg=None):
    q = tt(d); fr = f * (eg(q / d) if eg else 1 + .02 * np.sin(2 * np.pi * 3 * q)); p = 2 * np.pi * np.cumsum(np.ones(len(q)) * fr) / SR; ekle(np.tanh(1.6 * (np.sin(p) + .6 * np.sin(2 * p + .7) + .35 * np.sin(3 * p) + .2 * np.sin(5 * p))) * np.minimum(1, q / .15) * np.minimum(1, (d - q) / .15), t, g)
def surtun(t, d, g=.12): q = tt(d); ekle(bant(R.normal(0, 1, len(q)), 500, 3000) * (.7 + .3 * np.sin(2 * np.pi * 26 * q)) * np.sin(np.pi * q / d) ** .6, t, g)
def ped(t, g=.6): ekle(vur(95, .25), t, g); ekle(tik(), t, g * .7)
motor(T[0], D[0] + D[1], 36, .10); ped(T[0] + D[0] * .14, .8); motor(T[2], D[2] * .42, 36, .08)
for n in range(1, 12):
    z = T[1] + (2 * np.pi * n - np.pi) / 2.6
    if z < T[2] - .2: ped(z, .45)
ekle(bip(300, .35), KE(1, 'aslında'), .4); ekle(metal([740, 1480, 2210], .8, 6), KE(1, 'birbirine'), .3)
h = T[2] + D[2] * .42; ascii_(h - .6, 1.3); ekle(hus(1.0, 200, 2400), h, .3); ekle(metal([240, 610, 1330], 1., 5), h, .16)
for b in ('volan', 'disk', 'baskı', 'yay'): ekle(bip(1250, .09), KE(3, b), .16); ekle(tik(), KE(3, b), .05)
ekle(cizik(.6), T[3] + .75, .22, -.3); motor(T[4], D[4], 42, .08); ekle(vur(60, .7), T[4] + D[4] * .2, .9); ekle(metal([310, 720, 1480], .7, 7), T[4] + D[4] * .2, .35)
ekle(cizik(.5), T[5] + .7, .2); ped(T[5] + D[5] * .22, .5); q = tt(D[5] * .4); ekle(bant(R.normal(0, 1, len(q)), 250, 900) * np.sin(np.pi * q / q[-1]), T[5] + D[5] * .22, .12); ekle(metal([420, 980], .5, 8), T[5] + D[5] * .62, .3)
motor(T[6], D[6], 42, .08); ekle(metal([520, 1130, 1900], .6, 8), T[6] + .1, .35); ekle(cizik(.6), T[6] + .40 * D[6], .2, .3); ekle(bip(300, .4), KE(6, 'güç'), .4)
motor(T[7], D[7], 42, .09, lambda u: 1 - .15 * np.sin(np.pi * np.clip((u - .34) / .3, 0, 1))); surtun(T[7] + D[7] * .34, D[7] * .46, .16); ekle(bip(1046, .2), KE(7, 'yetişir'), .3)
motor(T[8], D[8], 30, .07)
for z in np.arange(.3, D[8] - .3, 2 * np.pi / 7): ekle(metal([1150, 1720], .35, 12), T[8] + z, .12, R.uniform(-.4, .4))
q = tt(D[9] * .24); ekle(np.sin(2 * np.pi * np.cumsum(280 + 420 * q / q[-1]) / SR) * np.sin(np.pi * q / q[-1]), T[9] + D[9] * .16, .10); ekle(metal([420, 980], .5, 8), T[9] + D[9] * .40, .3); ekle(bip(1046, .25), KE(9, 'iki'), .3)
motor(T[10], D[10], 46, .10, lambda u: 1 + .08 * np.sin(2 * np.pi * 5 * u)); surtun(T[10] + D[10] * .48, D[10] * .5, .24); q = tt(D[10] * .35); ekle(bant(R.normal(0, 1, len(q)), 4000, 10000) * (q / q[-1]), T[10] + D[10] * .62, .08)
for z in (0, .7): ekle(bip(880, .35) + .5 * bip(1320, .35), T[11] + z, .22)
motor(T[11], D[11], 32, .06); ped(T[11] + D[11] * .28, .4); ekle(bip(1046, .2), KE(11, 'boşa'), .3); ekle(bip(300, .4), KE(11, 'yanık'), .35); kapanis_s(12)
