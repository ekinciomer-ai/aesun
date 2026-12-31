# Radyatör vanası olay sesleri (miks.py içinde çalışır)
acilis(); gecisler((3,)); AL_ = json.load(open(__import__('os').path.join(__import__('os').path.dirname(sys.argv[1]) or '.', 'alt.json')))
def KE(i, b, n=0, v=.5):
    z = [w['a'] for g in AL_ for w in g['w'] if T[i] - .02 <= w['a'] < T[i + 1] and w['t'].lower().replace('i̇', 'i').startswith(b)]; return z[n] if len(z) > n else T[i] + v * D[i]
def onay(t, g=.3): ekle(bip(880, .12), t, g); ekle(bip(1318, .2), t + .09, g)
def olmaz(t, g=.4): ekle(bip(300, .35), t, g); ekle(bip(226, .35), t + .12, g * .8)
def esne(t, d=.5, g=.2, a=150, b=70): q = tt(d); ekle(np.sin(2 * np.pi * np.cumsum(a + b * np.sin(np.pi * q / d)) / SR) * np.sin(np.pi * q / d) + .4 * metal([310, 640], d, 6), t, g)
def su(t, d, g=.14, az=None):
    q = tt(d); n = bant(R.normal(0, 1, len(q)), 250, 1500) * (.7 + .3 * np.sin(2 * np.pi * 3.1 * q + np.sin(q * 7))) + .3 * bant(R.normal(0, 1, len(q)), 2000, 6000); e = np.minimum(1, q / .15) * np.minimum(1, (d - q) / .2) * (az(q / d) if az else 1); ekle(n * e, t, g)
def ruzgar(t, d, g=.10): q = tt(d); ekle(bant(R.normal(0, 1, len(q)), 180, 700) * (.55 + .45 * np.sin(2 * np.pi * .45 * q)) * np.minimum(1, q / .3) * np.minimum(1, (d - q) / .3), t, g)
def cirt(t, n=6, ar=.07, g=.4): [ekle(tik(), t + k * ar, g) for k in range(n)]
ruzgar(T[0], D[0], .14); z = KE(0, '5', 0, .3); cirt(z - .16 * D[0], 9, .13, .55); olmaz(KE(0, 'hayır', 0, .88), .5); ekle(vur(60, .7), KE(0, 'hayır', 0, .88), .7)
g = KE(1, 'aslında'); olmaz(KE(1, 'sanırsın')); su(g - .1, T[2] - g, .12); onay(KE(1, 'sıcaklığını', 0, .7))
h = T[2] + D[2] * .42; ascii_(h - .6, 1.3); ekle(hus(1.0, 200, 2400), h, .3); ekle(metal([240, 610, 1330], 1., 5), h + .1, .2); su(h + .5, T[3] - h - .5, .10)
for b in ('kapsül', 'çubuk', 'yay', 'tapa'): ekle(bip(1250, .09), KE(3, b, 0, .85), .16); ekle(tik(), KE(3, b, 0, .85), .05)
ekle(cizik(.6), T[3] + .75, .22, -.3); esne(KE(4, 'genleşir', 0, .45), 1.1, .22, 130, 160); z = KE(4, 'çubuğu', 0, .7); esne(z, .8, .22, 200, -70); ekle(vur(85, .4), z + .1, .5)
su(T[5], D[5], .20, lambda u: 1 - .8 * u); vizilti(T[5] + .5 * D[5], .5 * D[5]); ekle(metal([300, 700], .5, 8), KE(5, 'yol'), .25)
su(T[6], D[6], .22, lambda u: .15 + .85 * np.clip((u - .4) / .35, 0, 1)); z = KE(6, 'yay', 0, .45); esne(z, .7, .3, 180, 220); ekle(metal([620, 1240, 1870], .6, 7), z, .3); onay(KE(6, 'sıcak', 0, .75), .25)
cirt(T[7] + .05 * D[7], 8, .1, .5); z = KE(7, 'kapsül', 0, .3); esne(z, .5, .22, 200, 90); esne(z + .16 * D[7], .5, .22, 220, -80); onay(KE(7, 'yani', 0, .6), .25)
ekle(cizik(.6), T[8] + .7, .22, .3); q = tt(2.2); ekle(np.sin(2 * np.pi * np.cumsum(260 + 340 * q / 2.2) / SR) * np.sin(np.pi * q / 2.2), T[8] + 1.2, .09); ekle(bip(780, .25), T[8] + .55 * D[8], .3); ekle(bip(1040, .25), KE(8, 'geç', 0, .85), .35); su(T[8], D[8], .07)
z = KE(9, 'milimetrenin', 0, .4); ekle(bip(880, .2), T[9] + .2, .25); ekle(vur(140, .2), z + .1 * D[9], .6); ekle(tik(), z + .1 * D[9], .6); piksel(z + .24 * D[9]); onay(KE(9, 'elektrik', 0, .7), .3)
ekle(hus(1.3, 500, 4500), T[10] + .05, .35); cirt(T[10] + .1, 9, .1, .15); ekle(hus(1.4, 150, 1200), KE(10, 'sıcak', 0, .35), .3); z = KE(10, 'erken', 0, .85); ekle(vur(70, .5), z, .6); olmaz(z, .3)
for z in (0, .7): ekle(bip(880, .35) + .5 * bip(1320, .35), T[11] + z, .22)
ruzgar(T[11], D[11], .15); cirt(T[11] + .3 * D[11], 5, .12, .5); z = KE(11, 'kar', 0, .6); cirt(z - .06 * D[11], 5, .1, .5); ekle(metal([1318, 1975, 2637], 1.2, 4), z + .1 * D[11], .25); kapanis_s(12)
