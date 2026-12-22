# Hidrolik kriko olay sesleri (miks.py içinde çalışır)
# pompa
p = np.array([k['p'] for k in K]); bol = np.array([k['i'] for k in K]); dp = np.diff(p, prepend=p[0]); dp[np.diff(bol, prepend=0) != 0] = 0; dp[(bol == 2) | (bol == 3) | (bol == 12)] = 0
hv = {0: .8, 1: .8, 4: 1, 5: 1, 6: .7, 7: .55, 8: .7, 9: .7}; ag = np.array([hv.get(b, 0) for b in bol]); x = np.arange(N) / SR * FPS
inis = np.interp(x, np.arange(len(p)), np.maximum(0, -dp) * ag); cik = np.interp(x, np.arange(len(p)), np.maximum(0, dp) * ag); n = R.normal(0, 1, N)
yg = bant(n, 180, 900) * inis * 5 + bant(n, 700, 2600) * cik * 2.2; yg *= 1 + .5 * np.sin(np.cumsum(np.interp(x, np.arange(len(p)), np.abs(dp))) * .02); fx[:, 0] += yg * .8; fx[:, 1] += yg
s = np.sign(np.where(np.abs(dp) > 1e-4, dp, 0)); son = 0; ts = -1
for f in range(len(s)):
    if s[f] and s[f] != son:
        if f / FPS - ts > .18: ekle(metal([420, 1130, 1780, 2950], .3, 16), f / FPS, .11 * hv.get(bol[f], 0), .2); ekle(tik(), f / FPS + .03, .10 * hv.get(bol[f], 0), .2); ts = f / FPS
        son = s[f]
for i in range(1, len(D)):
    if i != 3: ekle(hus(.45), T[i] - .24, .22)
ekle(vur(48, 1.3), .0, .5); ekle(hus(.9, 150, 2000), 0, .25)
h = T[2] + D[2] / 2; ascii_(h - .75, 1.4); ascii_(T[4] - .32, .7); ascii_(T[13] - .55, .5)
ekle(hus(.9, 200, 2800), h + .1, .4)
for j, z in enumerate((.25, .36, .5, .62, .78, .95)): ekle(metal([900 + 170 * j, 2210 + 90 * j, 3470], .6, 8), h + z, .07, (-1) ** j * .4)
for z in (.35, 1.45, 2.55, 3.6): ekle(bip(1250, .09), T[3] + z, .16); ekle(tik(), T[3] + z, .05)
q = tt(D[6] * .45); ekle(np.sin(2 * np.pi * np.cumsum(120 + 620 * (q / q[-1]) ** 2) / SR) * (q / q[-1]) ** 1.5 * np.minimum(1, (q[-1] - q) / .05), T[6], .10); ekle(vur(60, .8), T[6] + D[6] * .43, .35)
for j in range(9): ekle(bip(620 * 2 ** (j / 12), .12), T[7] + 1.5 + .035 + j * .1, .16)
ekle(vur(64, .7), T[7] + D[7] * .66, .28); ekle(vur(64, .8), T[8] + D[8] * .58, .35)
for z in np.arange(0, D[10] * .3, .11): ekle(tik(), T[10] + D[10] * .1 + z, .10, -.4)
q = tt(D[10] * .72); ekle(bant(R.normal(0, 1, len(q)), 200, 1100) * (.6 + .4 * np.sin(2 * np.pi * 7 * q + 3 * np.sin(q * 5))) * np.minimum(1, q / .3) * np.minimum(1, (q[-1] - q) / .4), T[10] + D[10] * .28, .22)
q = tt(D[11] * .13); ekle(bant(R.normal(0, 1, len(q)), 3000, 11000) * (q / q[-1]) ** 2, T[11] + D[11] * .115, .30)
c = T[11] + D[11] * .245; ekle(vur(38, 2.), c, 1.); ekle(metal([210, 480, 910, 1630], 1.6, 3.2), c, .30)
ekle(hus(.6), T[11] + D[11] * .5, .3); ekle(metal([330, 870, 1500, 2600], .9, 6), T[11] + D[11] * .68, .30, -.5); ekle(metal([350, 910, 1560, 2700], .9, 6), T[11] + D[11] * .70, .28, .5)
ekle(hus(1.2, 200, 2500), T[12] + .05, .3); [ekle(metal([700 + 90 * j, 1900], .4, 12), T[12] + .5 + .22 * j, .08, (-1) ** j * .4) for j in range(6)]; ekle(vur(55, .8), T[12] + D[12] * .6, .3)
# --- çizim stillerinin sesleri ---
ekle(cizik(.6), T[3] + .95, .22, -.3); ekle(hus(.6, 200, 1600), T[4] + 1., .20); ekle(cizik(.5), T[8] + .35, .30, .3); ekle(cizik(.35), T[8] + 1., .18, -.3)
q = tt(D[5] - 1.6); ekle((np.sign(np.sin(2 * np.pi * 100 * q)) * .4 + np.sin(2 * np.pi * 200 * q)) * np.minimum(1, q / .05) * np.minimum(1, (q[-1] - q) / .4) * np.where((q < .5) & (np.sin(2 * np.pi * 17 * q) < 0), .1, 1), T[5] + .95, .030)
ascii_(T[6] + .1, .5, .07)
for j, z in enumerate((0, .07, .14, .21, .28, .35)): ekle(np.sign(bip(523 * 2 ** ((0, 4, 7, 12, 16, 19)[j] / 12), .09)) * np.exp(-tt(.09) * 30), T[7] + .95 + z, .05)
for z in np.arange(0, D[9] * .5, 1 / 12): ekle(tik(), T[9] + z, .035)
ekle(hus(.6, 400, 3000), T[10] + D[10] * .3, .2)
for j in range(12): ekle(tik(), T[12] + j * 4 / 24, .16, (-1) ** j * .5); ekle(bip(440 * 2 ** (j / 12), .08), T[12] + j * 4 / 24, .12)
q = tt(1.9); ekle(np.sin(2 * np.pi * np.cumsum(330 + 330 * q / 1.9 + 25 * np.sin(2 * np.pi * 6 * q)) / SR) * np.sin(np.pi * q / 1.9) ** .5, T[12] + 1.55, .05); ekle(metal([1318, 1975, 2637], 1.2, 4), T[12] + 3.45, .12)
