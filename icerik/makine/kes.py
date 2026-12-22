"""kes.py <klasör> <kesim.json> : {"K00": [[4.60, 6.69], [8.55, 99]], ...} saniye aralıklarını sesten çıkarır (Chatterbox'ın uydurduğu sesler). Ek yerlerinde 0,18 sn sessizlik kalır."""
import sys, json, subprocess, numpy as np
SR = 48000
for ad, ar in json.load(open(sys.argv[2])).items():
    p = f'{sys.argv[1]}/{ad}.mp3'; a = np.frombuffer(subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).copy(); P = []; s = 0
    for x, y in ar + [[None, None]]:
        q = a[s:int(x * SR)] if x is not None else a[s:]
        if len(q) > 2000: q = q.copy(); q[:480] *= np.linspace(0, 1, 480); q[-960:] *= np.linspace(1, 0, 960); P += [q, np.zeros(int(.18 * SR), np.float32)]
        if y is not None: s = int(y * SR)
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-b:a', '192k', p], input=np.concatenate(P[:-1]).tobytes(), check=True); print(ad, 'kesildi')
