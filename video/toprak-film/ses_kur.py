# Film: satır mp3'lerini plan sırasıyla birleştirir -> voice/voice.m4a, words.json (part=L###), env.json
# python3 ses_kur.py <mp3 klasörü>   (dosya adı: v2_<i:03d>.mp3)
import json, sys, subprocess, numpy as np, os
SR = 48000; D = sys.argv[1]
P = json.load(open('plan.json', encoding='utf-8'))
DUR_ARA = {'fragman': .12, 'flash': .25}
def load(p):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32).copy(); a = np.abs(x) > .01
    if a.any(): i, j = np.argmax(a), len(a) - np.argmax(a[::-1]); x = x[max(0, i - 800):min(len(x), j + 2400)]
    return x
out, words, t, eksik, prev = [np.zeros(int(.4 * SR))], [], .4, [], None
for k, s in enumerate(P):
    if prev is not None and s['sahne'] != prev:            # sahne değişiminde nefes payı (başlık kartları daha uzun)
        g = 1.4 if s['sahne'] in ('baslik', 'p2_baslik', 'koy', 'karar', 'flash', 'siyah', 'mahkeme', 'final', 'soru') else .55
        out.append(np.zeros(int(g * SR))); t += g
    prev = s['sahne']
    f = os.path.join(D, f"v2_{s['i']:03d}.mp3")
    if os.path.exists(f): x = load(f)
    else: x = np.zeros(int(len(s['metin']) / 15.5 * SR)); eksik.append(s['i'])
    dur = len(x) / SR; ws = s['metin'].split(); L = sum(len(w) + 2 for w in ws); c = 0
    for w in ws:
        a = t + dur * c / L; c += len(w) + 2; b = t + dur * c / L - .03
        words.append({'word': w, 'start': round(a, 3), 'end': round(b, 3), 'part': f"L{s['i']:03d}", 'kar': s['kar']})
    g = DUR_ARA.get(s['sahne'], .18) if s['kar'] == 'ANL' else .14
    out += [x, np.zeros(int(g * SR))]; t += dur + g
y = np.concatenate(out); os.makedirs('voice', exist_ok=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'aac', '-b:a', '160k', 'voice/voice.m4a'], input=y.astype(np.float32).tobytes(), check=True)
json.dump({'words': words, 'duration': round(len(y) / SR, 3)}, open('voice/words.json', 'w', encoding='utf-8'), ensure_ascii=False)
hop = SR // 30; e = [float(np.sqrt(np.mean(y[i:i + hop] ** 2))) for i in range(0, len(y), hop)]; m = max(e) or 1
json.dump([round(min(1, v / m * 1.6), 3) for v in e], open('voice/env.json', 'w'))
print(f'{len(y)/SR/60:.1f} dk · eksik: {eksik}')
