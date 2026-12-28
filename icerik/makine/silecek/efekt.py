# Silecek olay sesleri (miks.py içinde çalışır); anlar nokta.json'daki silecek açısından (w) çıkar
acilis(); gecisler((3,)); AL_ = json.load(open(__import__('os').path.join(__import__('os').path.dirname(sys.argv[1]) or '.', 'alt.json')))
def KE(i, b, n=0):
    z = [w['a'] for g in AL_ for w in g['w'] if T[i] - .02 <= w['a'] < T[i + 1] and w['t'].lower().replace('i̇', 'i').startswith(b)]; return z[n] if len(z) > n else T[i] + .5 * D[i]
def yagmur(t, d, g=.05): q = tt(d); ekle((bant(R.normal(0, 1, len(q)), 1500, 9000) + .6 * bant(R.normal(0, 1, len(q)), 300, 1500)) * np.minimum(1, q / .3) * np.minimum(1, (d - q) / .3), t, g)
def supur(t, d, g=.22, pan=0.): q = tt(d); e = np.sin(np.pi * q / d) ** .8; ekle(bant(R.normal(0, 1, len(q)), 350, 2600) * e + .10 * np.sin(2 * np.pi * np.cumsum(210 + 90 * np.sin(np.pi * q / d)) / SR) * e, t, g, pan)
def motor(t, d, f=95, g=.05): q = tt(d); ekle((np.sign(np.sin(2 * np.pi * f * q)) * .3 + np.sin(2 * np.pi * 2 * f * q) + .4 * np.sin(2 * np.pi * 7 * f * q)) * np.minimum(1, q / .1) * np.minimum(1, (d - q) / .1), t, g)
kare = [(j / FPS, q['i'], q['w']) for j, q in enumerate(K)]; bas_t = 0.; yon = 0
for (t0, i0, w0), (t1, i1, w1) in zip(kare, kare[1:]):
    y = 0 if i0 != i1 or abs(w1 - w0) < .012 else (1 if w1 > w0 else -1)
    if y != yon:
        if yon and t0 - bas_t > .2: supur(bas_t, t0 - bas_t, .20 if i0 in (0, 1, 10) else .13, .3 * yon); ekle(vur(120, .12), t0, .16)
        yon = y; bas_t = t0
for i in (0, 1, 10): yagmur(T[i], D[i])
yagmur(T[2], D[2] * .42)
ekle(bip(300, .35), KE(1, 'aslında'), .4); ekle(metal([740, 1480, 2210], .8, 6), KE(1, 'çoğu'), .3)
h = T[2] + D[2] * .42; ascii_(h - .6, 1.3); ekle(hus(1.0, 200, 2400), h, .3); ekle(metal([240, 610, 1330], 1., 5), h, .16)
for b in ('motor', 'sonsuz', 'dişli', 'kısa', 'uzun'): ekle(bip(1250, .09), KE(3, b), .16); ekle(tik(), KE(3, b), .05)
ekle(cizik(.6), T[3] + .75, .22, -.3); motor(T[4], D[4], 140, .05); [ekle(tik(), z, .05) for z in np.arange(T[4], T[5] - .1, .12)]
for i in (5, 6, 7): motor(T[i], D[i], 95, .025)
motor(T[8], D[8] * .60, 95, .035); ekle(tik(), KE(8, 'kapatınca'), .7); ekle(tik(), T[8] + D[8] * .60, 1.); ekle(vur(90, .3), T[8] + D[8] * .60, .5)
projektor(T[9] + .8, D[9] - .9); q = tt(D[9]); ekle(bant(R.normal(0, 1, len(q)), 200, 900) * (.6 + .4 * np.sin(2 * np.pi * .4 * q)), T[9], .06); ekle(bip(300, .4), KE(9, 'motor'), .35)
[ekle(bip(700 + 25 * j, .05), KE(10, 'dakikada') + .06 * j, .08) for j in range(16)]; [ekle(bip(900 + 25 * j, .05), KE(10, 'saatlik') + .06 * j, .08) for j in range(24)]
for z in (0, .7): ekle(bip(880, .35) + .5 * bip(1320, .35), T[11] + z, .22)
q = tt(D[11] * .37); ekle((np.sign(np.sin(2 * np.pi * 60 * q)) * .4 + .6 * bant(R.normal(0, 1, len(q)), 200, 1200)) * (np.sin(2 * np.pi * 10 * q) > -.3), T[11] + D[11] * .25, .10)
ekle(bip(1046, .2), KE(11, 'önce'), .3); q = tt(D[11]); ekle(bant(R.normal(0, 1, len(q)), 250, 800) * (.6 + .4 * np.sin(2 * np.pi * .5 * q)), T[11], .05); kapanis_s(12)
