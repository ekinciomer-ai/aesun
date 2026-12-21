"""altyazi.py <ses_klasoru_onek> <is.json> <hiz> <dur.json> <altyazi.json> <anlatim.wav> : sesleri kırpar, süreleri ve kelime zamanlarını çıkarır"""
import sys, json, subprocess, numpy as np, re, wave
ON, IS, HIZ, DUR, ALT, CIK = sys.argv[1:7]; HIZ = float(HIZ); SR = 48000; P = json.load(open(IS))['parcalar']; D = []; G = []; mix = []; t0 = 0
RAK = {'on dört kilo': '14 kilo', 'iki yüz yetmiş sekiz': '278', 'yüz yirmi': '120', 'yüz kırk dört': '144', 'on altıyla': "16'yla", 'otuz santim': '30 santim', 'iki milim': '2 milim', 'iki ton': '2 ton', 'dokuz kat ': '9 kat ', 'dokuz katına': '9 katına'}
for n, p in enumerate(P):
    r = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', f"{ON}{p['ad']}.mp3", '-af', f'atempo={HIZ}', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
    a = np.frombuffer(r, np.float32); k = SR // 100; e = np.sqrt(np.mean(a[:len(a) // k * k].reshape(-1, k) ** 2, 1)); es = max(.006, e.max() * .035); on = np.where(e > es)[0]
    a = a[max(0, on[0] - 4) * k:(on[-1] + 9) * k].copy(); a[-SR // 50:] *= np.linspace(1, 0, SR // 50); e = np.sqrt(np.mean(a[:len(a) // k * k].reshape(-1, k) ** 2, 1)) > es
    bas = .12 if n else .05; son = .22 if n < len(P) - 1 else 1.1; L = len(a) / SR; d = round((bas + L + son) * 24) / 24; D.append(d)
    m = np.zeros(int(round(d * SR)), np.float32); i = int(bas * SR); m[i:i + len(a)] = a[:len(m) - i]; mix.append(m)
    txt = p['metin']
    for q, w in RAK.items(): txt = re.sub(q, w, txt)
    C = [c for c in re.split(r'(?<=[.!?,])\s+', txt) if c]; HC = [c for c in re.split(r'(?<=[.!?,])\s+', p['metin']) if c]
    # sessizlikler -> cümle/virgül sınırları
    sl = []; j = 0
    while j < len(e):
        if not e[j]:
            j2 = j
            while j2 < len(e) and not e[j2]: j2 += 1
            if j2 - j >= 7 and j > 5 and j2 < len(e) - 5: sl.append((j / 100, j2 / 100))
            j = j2
        else: j += 1
    ag = [len(re.sub(r'\W', '', c)) for c in HC]; be = np.cumsum(ag)[:-1] / sum(ag) * L; sinir = []; kul = set()
    for b in be:
        ad = [(abs((x + y) / 2 - b) - (y - x) * 1.5, z) for z, (x, y) in enumerate(sl) if z not in kul and abs((x + y) / 2 - b) < 1.1 and (not sinir or x > sinir[-1][1])]
        if ad: z = min(ad)[1]; kul.add(z); sinir.append(sl[z])
        else: sinir.append((b, b))
    A = [0] + [s[1] for s in sinir]; B = [s[0] for s in sinir] + [L]
    for c, x, y in zip(C, A, B):
        ws = c.split(); g = [max(2, len(re.sub(r'\W', '', w)) * (2.6 if re.search(r'\d', w) else 1)) + .8 for w in ws]; q = np.concatenate([[0], np.cumsum(g)]) / sum(g) * (y - x) + x + t0 + bas
        W = [dict(t=w, a=round(float(q[z]), 3), b=round(float(q[z + 1]), 3)) for z, w in enumerate(ws)]
        N = max(1, -(-len(W) // 5)); st = -(-len(W) // N)
        for z in range(0, len(W), st): h = W[z:z + st]; G.append(dict(a=h[0]['a'], b=h[-1]['b'], w=h))
    t0 += d; print(p['ad'], round(d, 2), 'sessizlik', len(sl), 'sınır', [tuple(round(v, 2) for v in s) for s in sinir])
for g, h in zip(G, G[1:]): g['b'] = h['a'] if h['a'] - g['b'] < .6 else g['b'] + .25
json.dump(D, open(DUR, 'w')); json.dump(G, open(ALT, 'w'), ensure_ascii=False); m = np.concatenate(mix); w = wave.open(CIK, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(m, -1, 1) * 32767).astype(np.int16).tobytes()); print('TOPLAM', t0)
