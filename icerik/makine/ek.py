"""ek.py <ana konu> <ek konu> <bölümler, ör. 0,1,6,11> <ana ham.mp4|-> <ek ham.mp4|-> <cikti.mp4|-> : ek sahneden gelen bölümleri ana videoya yerleştirir ve nokta.json'u birleştirir."""
import sys, json, subprocess, numpy as np
A, B, BL, HA, HB, C = sys.argv[1:7]; BL = [int(x) for x in BL.split(',')]; a = json.load(open(f'{A}/nokta.json')); b = json.load(open(f'{B}/nokta.json')); FPS = a['fps']; k = {v: n for n, v in enumerate(BL)}
sa = [x['i'] for x in a['K']]; sb = [x['i'] for x in b['K']]; ilk = lambda s, i: s.index(i); P = []; f = 0
while f < len(sa):
    i = sa[f]; n = sa.count(i)
    if i in k:
        g = ilk(sb, k[i]); m = sb.count(k[i])
        for z in range(n): e = dict(b['K'][g + min(z, m - 1)]); e.update({q: a['K'][f + z][q] for q in ('i', 'u', 's')}); e = {**{q: v for q, v in a['K'][f + z].items() if q not in e}, **e}; a['K'][f + z] = e
        P.append((1, g, min(n, m), n))
    else: P.append((0, f, n, n))
    f += n
json.dump(a, open(f'{A}/nokta.json', 'w'))
if C != '-':
    fl = ''.join(f"[{w}:v]trim=start_frame={g}:end_frame={g + m},setpts=PTS-STARTPTS{f',tpad=stop_mode=clone:stop={n - m}' if n > m else ''}[p{j}];" for j, (w, g, m, n) in enumerate(P)) + ''.join(f'[p{j}]' for j in range(len(P))) + f'concat=n={len(P)}:v=1[o]'
    subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-i', HA, '-i', HB, '-filter_complex', fl, '-map', '[o]', '-r', str(FPS), '-c:v', 'libx264', '-preset', 'fast', '-crf', '12', '-pix_fmt', 'yuv420p', C], check=True)
print('ek', P)
