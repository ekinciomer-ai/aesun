"""Vox seslerinden uğultu/uzun boşluk ayıklar: yalnız konuşma aralıkları alınır, araya kısa doğal es konur. kullanım: ses_temizle.py <ham klasör> <çıktı klasör>
Aralıklar whisper dökümü + spektrum ile elle seçildi (22.12.2026)."""
import sys, os, subprocess, numpy as np
H, O = sys.argv[1:3]; os.makedirs(O, exist_ok=True); SR = 48000
PLAN = {1: [('s01', .05, 2.18), ('s01', 2.50, 4.75)], 2: [('s02', .33, 2.42), ('s02', 2.70, 6.60)], 3: [('s03', .03, 1.78), ('s03', 1.96, 4.78)],
        4: [('s04', .03, 1.42), ('s04', 3.22, 7.22), ('s04b', 0, 0)], 5: [('s05b', 0, 0), ('s05', 3.72, 7.05)], 6: [('s06', .03, 1.68), ('s06', 1.92, 4.32), ('s06', 10.88, 12.55)],
        7: [('s07', .05, 2.55), ('s07', 2.72, 3.98)], 8: [('s08', .02, 5.30), ('s08b', 0, 0)], 9: [('s09', .02, 4.45), ('s09', 7.72, 9.22)], 10: [('s10', .33, 4.95)]}
def oku(k):
    p = f'{H}/{k}.mp3'
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout, np.float32).copy()
for n, pl in PLAN.items():
    out = []
    for j, (k, a, b) in enumerate(pl):
        x = oku(k)
        if b: x = x[int(a*SR):int(b*SR)]
        else:                      # tek cümle: baş/son sessizliği kırp, cümle sonrası kuyruğu at
            e = np.convolve(np.abs(x), np.ones(960)/960, 'same'); s = np.where(e > .012)[0]; g = np.where(np.diff(s) > .7*SR)[0]; son = s[g[0]] if len(g) else s[-1]; x = x[max(0, s[0]-1500):son+3500]
        f = int(.012*SR); x[:f] *= np.linspace(0, 1, f); x[-f*3:] *= np.linspace(1, 0, f*3)
        if j: out.append(np.zeros(int(.20*SR), np.float32))
        out.append(x)
    y = np.concatenate(out); y.tofile('/tmp/y.f32'); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '/tmp/y.f32', '-c:a', 'libmp3lame', '-b:a', '256k', f'{O}/S{n:02d}.mp3'], check=True); print(n, round(len(y)/SR, 2))
