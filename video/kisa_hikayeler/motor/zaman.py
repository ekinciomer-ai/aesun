# Parçaları dizer: en temiz okumayı seçer -> <bolum>/zaman.json + voice.wav.  python3 zaman.py kh_02_golge [--taslak]
# <bolum>/ayar.json (isteğe bağlı): {"sec":{"P04":3}, "bos":{"P06":0.8}, "son":2.6}
import json, subprocess, numpy as np, os, re, sys
K = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..', sys.argv[1]); os.chdir(K); SR = 48000; TAS = '--taslak' in sys.argv
A = json.load(open('metin_tr.json', encoding='utf-8'))['parcalar']; Y = json.load(open('ayar.json')) if os.path.exists('ayar.json') else {}; n = lambda z: max(1, len(re.sub(r'\W', '', z)))
D = next((d for d in ('ses/metin_tr', 'ses') if os.path.exists(f'{d}/rapor_1.json')), None); R = {} if TAS else {s: json.load(open(f'{D}/rapor_{s}.json')) for s in (1, 2, 3, 4) if os.path.exists(f'{D}/rapor_{s}.json')}
for s in (1, 2, 3, 4):      # yeniden okunan parçalar (metin_ek.json): okuma no 5-8, yalnız bunlar kullanılır
    if R and os.path.exists(f'ses/metin_ek/rapor_{s}.json'):
        for k, v in json.load(open(f'ses/metin_ek/rapor_{s}.json')).items():
            R.setdefault(4 + s, {})[k] = v; [R[q].pop(k, None) for q in (1, 2, 3, 4)]
if R: PM = np.median([r[k]['perde'] for r in R.values() for k in r])
def al(yol, r):
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', yol, '-af', 'highpass=f=65', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).astype(float)
    h = SR // 100; e = np.sqrt((x[:len(x) // h * h].reshape(-1, h) ** 2).mean(1)); th = .06 * np.percentile(e, 95); on = np.where(e > th)[0]; a = max(0, on[0] / 100 - .04); q = int(r[-1][2] * 100) - 4
    while q < len(e) - 12 and (e[q:q + 12] > th).any() and q < r[-1][2] * 100 + 45: q += 1
    b = min(len(x) / SR, q / 100 + .06); y = x[int(a * SR):int(b * SR)].copy(); y *= .11 / np.sqrt((y[np.abs(y) > .01] ** 2).mean()); f = int(.03 * SR); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f); return y, a, b
def dok(m, r, a, b, t, k):
    cs, ts, c = [0], [r[0][1]], 0
    for z, u, v in r: cs += [c + .01, c + n(z)]; ts += [u, v]; c += n(z)
    o = []; T = sum(map(n, m.split())); c = 0
    for w in m.split(): u, v = np.interp([(c + .05) / T * cs[-1], (c + n(w)) / T * cs[-1]], cs, ts); c += n(w); o.append(dict(word=w, start=round(t + max(0, u - a), 3), end=round(t + min(b, v) - a, 3), part=k))
    return o
out = [np.zeros(int(.25 * SR))]; t = .25; W = []; PT = {}
for k, m, gap in A:
    gap = Y.get('bos', {}).get(k, gap)
    if R:
        sm = np.median([r[k]['sure'] for r in R.values() if k in r]); puan = lambda s: R[s][k]['benzer'] - 1.2 * abs(R[s][k]['perde'] / PM - 1) - .25 * abs(R[s][k]['sure'] / sm - 1)
        s = Y.get('sec', {}).get(k) or max((q for q in R if k in R[q]), key=puan); r = R[s][k]['kelime']; y, a, b = al(f'{D}/{k}_{s}.mp3' if s < 5 else f'ses/metin_ek/{k}_{s - 4}.mp3', r); w = dok(m, r, a, b, t, k); b_ = R[s][k]
        print(k, 'okuma', s, 'benzer', b_['benzer'], 'perde', b_['perde'], 'sure', b_['sure'], '' if b_['benzer'] > .94 and abs(b_['perde'] / PM - 1) < .09 else '  <-- KONTROL: ' + b_['dokum'])
    else:
        w = []; u = t + .05
        for q in m.split(): v = u + .16 + .055 * len(q); w.append(dict(word=q, start=round(u, 3), end=round(v, 3), part=k)); u = v + (.25 if q[-1] in '.?' else .02)
        y = np.zeros(int((u - t) * SR))
    PT[k] = [round(t, 3), round(t + len(y) / SR, 3)]; W += w; out += [y, np.zeros(int(gap * SR))]; t += len(y) / SR + gap
v = np.tanh(np.concatenate(out) * 1.1) / 1.1; h = SR // 30; vv = v[:len(v) // h * h].reshape(-1, h); e = np.sqrt((vv ** 2).mean(1)); env = [round(float(z), 3) for z in np.clip(e / max(1e-6, np.percentile(e, 95)), 0, 1)]
DUR = float(np.ceil((PT[A[-1][0]][1] + Y.get('son', 2.6)) * 30) / 30); json.dump(dict(words=W, parca=PT, env=env, DUR=DUR), open('zaman.json', 'w'), ensure_ascii=False)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f64le', '-ar', str(SR), '-ac', '1', '-i', '-', 'voice.wav'], input=v.tobytes(), check=True); print('DUR', DUR, 'kare', round(DUR * 30))
