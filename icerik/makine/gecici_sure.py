"""gecici_sure.py <is.json> <klasör> : ses gelmeden sahneyi denemek için cümle uzunluğundan dur.json + alt.json üretir"""
import sys, json, re
D = []; G = []; t = 0
for p in json.load(open(sys.argv[1]))['parcalar']:
    w = p['metin'].split(); L = len(re.sub(r'\W', '', p['metin'])) / 14.2; d = round((L + .5) * 24) / 24; x = t + .12; W = []
    for q in w: e = len(q) + 1; y = x + L * e / sum(len(z) + 1 for z in w); W.append(dict(t=q, a=round(x, 3), b=round(y, 3))); x = y
    G += [dict(a=W[i]['a'], b=W[min(len(W), i + 4) - 1]['b'], w=W[i:i + 4]) for i in range(0, len(W), 4)]; D.append(d); t += d
json.dump(D, open(sys.argv[2] + '/dur.json', 'w')); json.dump(G, open(sys.argv[2] + '/alt.json', 'w'), ensure_ascii=False); print(D, t)
