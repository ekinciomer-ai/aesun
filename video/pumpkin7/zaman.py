import json, sys, math, shutil
FPS = 12
WEB = '/home/claude/p7/site/p7/'
if sys.argv[1] == 'sahte':
    P = json.load(open('/home/claude/aesun/video/pumpkin7/metin_tr.json'))['parcalar']; t = .12; W = []
    for a, m, g in P:
        for w in m.split():
            d = .13 + .062 * len(w); W.append(dict(word=w, start=round(t, 3), end=round(t + d, 3), part=a)); t += d + (.25 if w[-1] in '.!?' else .02)
        t += g
    D = dict(words=W, duration=t); json.dump([.6 if (i // 4) % 2 else .2 for i in range(int(t * 30) + 30)], open(WEB + 'env.json', 'w'))
else:
    D = json.load(open('/home/claude/p7/ses/voice/words.json')); shutil.copy('/home/claude/p7/ses/voice/env.json', WEB + 'env.json')
W = D['words']; D['duration'] = round(D['duration'] + .2, 3)
pw = lambda p, n: [w for w in W if w['part'] == p][n]['start']
s = lambda p: pw(p, 0)
e = lambda p: [w for w in W if w['part'] == p][-1]['end']
dagOk = pw('P02', 7); nehOk = pw('P03', 2); penOk = pw('P03', 5); kab = s('P05') + .1 * (e('P05') - s('P05')); ev = e('P11') + .15; ev2 = e('P12') + .95
cl = lambda x: max(0, min(1, x)); L = []; N = math.ceil(D['duration'] * FPS)
for i in range(N):
    t = i / FPS
    if t < s('P02') - .02: S = (6, 1, (t - pw('P01', 3)) / 1.1) if t > pw('P01', 3) else (6, 6, 9)
    elif t < dagOk: S = (0, 0, 9)
    elif t < nehOk: S = (0, 8, (t - dagOk) / .9)
    elif t < penOk: S = (8, 5, (t - nehOk) / .9)
    else: S = (5, 6, (t - penOk) / .8)
    k = cl((t - kab) / 1.5) if t >= kab else 0
    h1 = max(.02, cl((t - ev) / .8)) if t >= ev else 0
    h2 = max(.01, cl((t - ev2) / .27)) if t >= ev2 else 0
    dk = 1
    if t >= s('P09') - .02: dk = .12
    if t >= ev: dk = .12 + .88 * cl((t - ev) / 1.0)
    L.append(f"{t+3:.3f} {S[0]} {S[1]} {S[2]:.3f} {k:.3f} {h1:.3f} {h2:.3f} {dk:.3f}")
open('/home/claude/p7/t.txt', 'w').write('\n'.join(L) + '\n')
D['bgfps'] = FPS; D['bgn'] = N; json.dump(D, open(WEB + 'zaman.json', 'w'), ensure_ascii=False); print(N, D['duration'])
for p in range(1, 14): print(p, round(s(f'P{p:02d}'), 2), round(e(f'P{p:02d}'), 2), end=' | ')
