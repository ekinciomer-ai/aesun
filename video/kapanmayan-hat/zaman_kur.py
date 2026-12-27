# Parçaları dizer: hibrit/zaman.json (film), yumurta için words/env, voice.wav. Ek okumalar yoksa tahmini süre kullanır (yalnız kare denemesi).
import json, subprocess, numpy as np, os, re, sys
os.chdir(os.path.dirname(os.path.abspath(__file__))); SR = 48000
A = json.load(open('metin_tr.json', encoding='utf-8'))['parcalar']; EK = {p[0]: p for p in json.load(open('metin_ek.json', encoding='utf-8'))['parcalar']}
SEC = json.load(open('secim.json')) if os.path.exists('secim.json') else {}
ESKI = dict(P01=2, P02=3, P03=2, P04=3, P05=4, P07=3, P08=1, P10=2); M = {k: (m, g) for k, m, g in A}
SIRA = ['P01', 'P02', 'P03', 'P04', 'P05', 'P06', 'A1', 'P07', 'P08', 'P09', 'P10', 'P11', 'A2', 'P13', 'P12']
BOS = dict(P06=.45, A1=.95, P07=.6, P08=.4, P09=.7, P10=.35, P11=.45, A2=.8, P13=1.0, P12=0); n = lambda z: max(1, len(re.sub(r'\W', '', z)))
def al(yol, r, anne=False):
    af = 'highpass=f=65' if not anne else 'highpass=f=420:p=2,lowpass=f=3100:p=2,acompressor=threshold=-22dB:ratio=4:attack=4:release=90'
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', yol, '-af', af, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).astype(float)
    h = SR // 100; e = np.sqrt((x[:len(x) // h * h].reshape(-1, h) ** 2).mean(1)); th = .06 * np.percentile(e, 95); on = np.where(e > th)[0]; a = max(0, on[0] / 100 - .04); q = int(r[-1][2] * 100) - 4
    while q < len(e) - 12 and (e[q:q + 12] > th).any() and q < r[-1][2] * 100 + 45: q += 1
    b = min(len(x) / SR, q / 100 + .06); y = x[int(a * SR):int(b * SR)].copy(); y *= .11 / np.sqrt((y[np.abs(y) > .01] ** 2).mean()); f = int(.03 * SR); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f); return y, a, b
def dok(m, r, a, b, t, k):
    cs, ts, c = [0], [r[0][1]], 0
    for z, u, v in r: cs += [c + .01, c + n(z)]; ts += [u, v]; c += n(z)
    o = []; T = sum(map(n, m.split())); c = 0
    for w in m.split(): u, v = np.interp([(c + .05) / T * cs[-1], (c + n(w)) / T * cs[-1]], cs, ts); c += n(w); o.append(dict(word=w, start=round(t + max(0, u - a), 3), end=round(t + min(b, v) - a, 3), part=k))
    return o
out = [np.zeros(int(.25 * SR))]; t = .25; W = []; PT = {}; a1 = None
for k in SIRA:
    m, gap = (M[k] if k in ESKI else (EK['A1' if k == 'A2' else k][1], 0)); gap = BOS.get(k, gap); j = 'A1' if k == 'A2' else k
    if k in ESKI: s = ESKI[k]; r = json.load(open(f'ses/rapor_{s}.json'))[k]['kelime']; y, a, b = al(f'ses/{k}_{s}.mp3', r); w = dok(m, r, a, b, t, k)
    elif j in SEC:
        ad, s = SEC[j]; r = json.load(open(f'ses/metin_ek/rapor_{s}.json'))[ad]['kelime']; y, a, b = al(f'ses/metin_ek/{ad}_{s}.mp3', r, j == 'A1'); w = dok(m, r, a, b, t, k)
        if k == 'A2':    # aynı kayıt, yalnız son cümlesi
            i = next(i for i, q in enumerate(w) if q['word'].startswith('Mesaj')); c = max(w[i - 1]['end'], w[i]['start'] - .06) - t; y = y[int(c * SR):].copy(); y[:960] *= np.linspace(0, 1, 960); w = [dict(q, start=round(q['start'] - c, 3), end=round(q['end'] - c, 3)) for q in w[i:]]
    else:
        if k == 'A2': m = m[m.index('Mesaj'):]
        w = []; u = t + .05
        for q in m.split(): v = u + .16 + .055 * len(q); w.append(dict(word=q, start=round(u, 3), end=round(v, 3), part=k)); u = v + (.25 if q[-1] in '.?' else .02)
        y = np.zeros(int((u - t) * SR))
    PT[k] = [round(t, 3), round(t + len(y) / SR, 3)]; W += w; out += [y, np.zeros(int(gap * SR))]; t += len(y) / SR + gap
v = np.tanh(np.concatenate(out) * 1.1) / 1.1; h = SR // 30; vv = v[:len(v) // h * h].reshape(-1, h); e = np.sqrt((vv ** 2).mean(1)); env = [round(float(z), 3) for z in np.clip(e / max(1e-6, np.percentile(e, 95)), 0, 1)]
DUR = np.ceil((PT['P12'][1] + 2.6) * 30) / 30; json.dump(dict(words=W, parca=PT, env=env, DUR=DUR), open('hibrit/zaman.json', 'w'), ensure_ascii=False)
os.makedirs('voice', exist_ok=True); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f64le', '-ar', str(SR), '-ac', '1', '-i', '-', 'voice/voice.wav'], input=v.tobytes(), check=True)
# yumurta motoru yalnız P01..P12 bilir: P13 -> P11 (bahçe), A1/A2 -> komşu parçaya yutulur
Y = [dict(w, part={'P13': 'P11', 'A1': 'P06', 'A2': 'P10x', 'P11': 'P10x'}.get(w['part'], w['part'])) for w in W]; json.dump(dict(words=Y), open('voice/words.json', 'w'), ensure_ascii=False); json.dump(env, open('voice/env.json', 'w'))
print('DUR', DUR); [print(k, *x) for k, x in PT.items()]
