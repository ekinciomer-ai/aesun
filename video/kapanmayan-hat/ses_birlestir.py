# Seçilen Chatterbox okumalarını dizer: voice.wav, words.json (whisper zamanlarına oturtulmuş), env.json. Perdeye dokunulmaz, yalnız ses düzeyi eşitlenir.
import json, subprocess, numpy as np, os, re
SR = 48000; SEC = dict(P01=2, P02=3, P03=2, P04=3, P05=4, P06=3, P07=3, P08=1, P09=1, P10=2, P11=3, P12=3)
P = json.load(open('metin_tr.json', encoding='utf-8'))['parcalar']; out = [np.zeros(int(.25 * SR))]; t = .25; W = []
for k, m, gap in P:
    s = SEC[k]; r = json.load(open(f'ses/rapor_{s}.json', encoding='utf-8'))[k]['kelime']
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'ses/{k}_{s}.mp3', '-af', 'highpass=f=65', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).astype(float)
    h = SR // 100; e = np.sqrt((x[:len(x) // h * h].reshape(-1, h) ** 2).mean(1)); th = .06 * np.percentile(e, 95)
    on = np.where(e > th)[0]; a = max(0, on[0] / 100 - .04)
    q = int(r[-1][2] * 100) - 4                                    # son kelimeden sonra ilk 120 ms sessizlikte kes (motorun kuyruk sesleri dışarıda kalır)
    while q < len(e) - 12 and (e[q:q + 12] > th).any() and q < r[-1][2] * 100 + 45: q += 1
    b = min(len(x) / SR, q / 100 + .06); y = x[int(a * SR):int(b * SR)].copy(); y *= .11 / np.sqrt((y[np.abs(y) > .01] ** 2).mean()); f = int(.03 * SR); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f)
    n = lambda z: max(1, len(re.sub(r'\W', '', z))); cs, ts, c = [0], [r[0][1]], 0
    for z, u, v in r: cs += [c + .01, c + n(z)]; ts += [u, v]; c += n(z)
    tok = m.split(); T = sum(map(n, tok)); c = 0
    for w in tok: u, v = np.interp([(c + .05) / T * cs[-1], (c + n(w)) / T * cs[-1]], cs, ts); c += n(w); W.append(dict(word=w, start=round(t + max(0, u - a), 3), end=round(t + min(b, v) - a, 3), part=k))
    print(k, s, round(t, 2), 'sn', round(b - a, 2), 'ham', round(len(x) / SR, 2)); out += [y, np.zeros(int(gap * SR))]; t += len(y) / SR + gap
v = np.concatenate(out); v = np.tanh(v * 1.1) / 1.1; os.makedirs('voice', exist_ok=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f64le', '-ar', str(SR), '-ac', '1', '-i', '-', 'voice/voice.wav'], input=v.tobytes(), check=True)
json.dump(dict(words=W, duration=round(len(v) / SR, 3)), open('voice/words.json', 'w'), ensure_ascii=False); h = SR // 30; e = np.sqrt((v[:len(v) // h * h].reshape(-1, h) ** 2).mean(1)); json.dump([round(float(z), 3) for z in np.clip(e / np.percentile(e, 95), 0, 1)], open('voice/env.json', 'w')); print(len(v) / SR)
