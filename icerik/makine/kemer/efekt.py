# Emniyet kemeri olay sesleri (miks.py içinde çalışır)
acilis(); gecisler((3,)); L_ = np.array([k['L'] for k in K]); bol = np.array([k['i'] for k in K])
def circir(i, a, b, g=.10, bas_=0):   # makara dönerken diş tıkırtısı: kemer hareketinden
    son = None
    for f in range(len(K)):
        if bol[f] == i and a <= K[f]['u'] <= b:
            n_ = int(L_[f] * (3 if i != 7 else 2.2))
            if son is not None and n_ != son: ekle(tik(), f / FPS, g, .2)
            son = n_
def kilit(t, g=.6): ekle(vur(70, .7), t, g); ekle(metal([310, 820, 1490, 2600], .7, 7), t, g * .5); ekle(tik(), t, .3)
q = tt(D[0] * .36); ekle(bant(R.normal(0, 1, len(q)), 900, 5000) * np.sin(np.pi * q / q[-1]) ** .6, .05, .10); circir(0, 0, .5, .05); kilit(T[0] + D[0] * .52, .8)
ekle(cizik(.4), T[1] + 1.1, .3); h = T[2] + D[2] / 2; ascii_(h - .6, 1.3); ekle(hus(.8, 200, 2800), T[2] + D[2] * .12, .35); ekle(metal([700, 1900, 3100], .5, 10), T[2] + D[2] * .55, .14)
for j in range(4): ekle(metal([900 + 170 * j, 2210 + 90 * j, 3470], .6, 8), T[2] + D[2] * (.62 + .09 * j), .08, (-1) ** j * .4)
for z in (.15, D[3] * .36, D[3] * .55, D[3] * .74): ekle(bip(1250, .09), T[3] + z, .16); ekle(tik(), T[3] + z, .05)
ekle(cizik(.6), T[3] + .95, .22, -.3); circir(4, 0, 1, .09); ekle(hus(.6, 200, 1600), T[4] + 1., .2); circir(5, 0, .58, .09)
q = tt(D[5] * .42); ekle(bant(R.normal(0, 1, len(q)), 1200, 3800) * np.sin(np.pi * q / q[-1]) ** .5 * (.7 + .3 * np.sin(2 * np.pi * 900 * q)), T[5] + D[5] * .12, .13)
ekle(metal([1500, 2900, 4700], .5, 9), T[5] + D[5] * .30, .12); kilit(T[5] + D[5] * .58); vizilti(T[5] + .95, D[5] - 1.7)
kilit(T[6] + 1.15, .5); q = tt(min(3., D[6] - 1.4)); _n = R.normal(0, 1, len(q)); ekle((bant(_n, 1500, 5200) + .5 * np.sin(2 * np.pi * np.cumsum(1250 - 260 * q / q[-1] + 40 * np.sin(2 * np.pi * 23 * q)) / SR)) * np.exp(-q * .9) * np.minimum(1, q / .05), T[6] + .9, .16); ugl = tt(1.); ekle(np.sin(2 * np.pi * 84 * ugl) * np.minimum(1, (1. - ugl) / .2), T[6], .10); q = tt(D[6] - 1.4); ekle(np.sin(2 * np.pi * np.cumsum(190 - 130 * q / q[-1]) / SR) * np.minimum(1, q / .1) * np.minimum(1, (q[-1] - q) / .2), T[6] + .7, .08)
circir(7, 0, .74, .11); ascii_(T[7] + .8, .5, .06); ekle(hus(.5), T[7] + D[7] * .5, .3); kilit(T[7] + D[7] * .745)
ascii_(T[8], .45); q = tt(D[8] * .3); ekle(np.sin(2 * np.pi * np.cumsum(260 + 420 * q / q[-1]) / SR) * np.minimum(1, (q[-1] - q) / .05), T[8] + D[8] * .3, .09); kilit(T[8] + D[8] * .55, .4)
ekle(cizik(.6), T[9] + .5, .22); ekle(vur(40, 1.6), T[9] + D[9] * .5, .6); q = tt(D[9] * .8); ekle(bant(R.normal(0, 1, len(q)), 90, 420) * (.5 + .5 * np.sin(2 * np.pi * .7 * q)) * np.minimum(1, (q[-1] - q) / .3), T[9] + .2, .12)
ekle(hus(.6, 400, 3000), T[10] + .5, .2); q = tt(D[10] * .5); ekle(metal([1500, 2900], .5, 9), T[10] + D[10] * .5, .1); kilit(T[10] + D[10] * .56, .4)
for z in (0, .7): ekle(bip(880, .35) + .5 * bip(1320, .35), T[11] + z, .22)
kapanis_s(12)
