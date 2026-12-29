# Şifreli kilit olay sesleri (miks.py içinde çalışır); anlar sifreli.py ile aynı kelimelerden
acilis(); gecisler((3,)); AL_ = json.load(open(__import__('os').path.join(__import__('os').path.dirname(sys.argv[1]) or '.', 'alt.json')))
def KE(i, b, n=0):
    z = [w['a'] for g in AL_ for w in g['w'] if T[i] - .02 <= w['a'] < T[i + 1] and w['t'].lower().replace('i̇', 'i').startswith(b)]; return z[n] if len(z) > n else T[i] + .5 * D[i]
def cit(t, g=.3, pan=0.): ekle(tik(), t, g, pan); ekle(metal([2400, 3700], .06, 60), t, g * .6, pan)
def cark(t, d, n, g=.3): [cit(t + d * (z + .5) / n, g * R.uniform(.7, 1), R.uniform(-.3, .3)) for z in range(n)]
def tak(t, g=.7): ekle(vur(120, .25), t, g); ekle(metal([420, 930, 1710], .35, 14), t, g * .7)
def ac(t, g=.8): cit(t, .8 * g); ekle(metal([880, 1760, 2640, 3520], .9, 6), t + .02, .5 * g); ekle(vur(90, .4), t, .6 * g)
cark(T[0] + .02 * D[0], .22 * D[0], 8, .4); ac(T[0] + .27 * D[0], 1.)
ekle(bip(300, .35), KE(1, 'sanırsın'), .4); cark(KE(1, 'aslında') + .05 * D[1], .4 * D[1], 6, .25); ekle(metal([740, 1480, 2210], .8, 6), KE(1, 'boşluklar'), .3)
h = T[2] + D[2] * .42; ascii_(h - .6, 1.3); ekle(hus(1.0, 200, 2400), h, .3); ekle(metal([240, 610, 1330], 1., 5), h, .16)
for b in ('halka', 'disk', 'dişli', 'yay'): ekle(bip(1250, .09), KE(3, b), .16); ekle(tik(), KE(3, b), .05)
ekle(cizik(.6), T[3] + .75, .22, -.3); z = KE(4, 'kilidi')
for n in range(3): tak(z + (.02 + .12 * n + .04) * D[4], .8 - .1 * n)
q5 = (KE(5, 'doğru') - T[5]) / D[5]; cark(T[5] + max(0, q5 - .30) * D[5], .42 * D[5], 4, .4); ekle(bip(1046, .2), KE(5, 'çentik'), .3); ekle(hus(.5, 300, 2600), T[5] + (q5 + .24) * D[5], .3)
vizilti(T[6] + .7, D[6] - .8); cark(T[6] + .05 * D[6], .34 * D[6], 8, .35); z = KE(6, 'üçü') + .30 * D[6]
for n in range(3): tak(z + (.10 * n + .03) * D[6], .8 - .1 * n)
ekle(bip(280, .4), KE(6, 'biri'), .4); cark(T[7] + .06 * D[7], .2 * D[7], 2, .5); ac(KE(7, 'alttaki') + .06 * D[7], 1.); q = tt(.5); ekle(np.sin(2 * np.pi * np.cumsum(220 + 500 * q / .5 + 60 * np.sin(2 * np.pi * 22 * q)) / SR) * np.exp(-q * 5), KE(7, 'alttaki') + .06 * D[7], .2)
ekle(cizik(.5), T[8] + .7, .2); cit(KE(8, 'halka') + .05 * D[8], .6); cark(KE(8, 'halka', 1), .16 * D[8], 3, .5); tak(KE(8, 'disk', 1) + .18 * D[8], .4)
piksel(T[9] + .6)
for z in np.arange(.08 * D[9], .92 * D[9], .07): cit(T[9] + z, .13, R.uniform(-.5, .5))
ekle(vur(50, .9), KE(9, 'neredeyse'), .6); ekle(bip(1046, .25), KE(9, '3'), .3)
cit(T[10] + .3, .4); z = [w['a'] for g in AL_ for w in g['w'] if T[10] <= w['a'] < T[11] and w['t'].lower().startswith(('en', 'bilinen'))]; z = z[0] if z else T[10] + .5 * D[10]; ekle(hus(1.1, 100, 1200), z - .1, .4); ekle(metal([196, 392, 587], 2., 2.5), z, .35); projektor(z + .3, max(.2, T[11] - z - .4))
for z in (0, .7): ekle(bip(880, .35) + .5 * bip(1320, .35), T[11] + z, .22)
z = KE(11, 'kapatınca'); tak(z - .06 * D[11], .5); cit(z - .06 * D[11], .8); cark(z, .22 * D[11], 10, .4); kapanis_s(12)
