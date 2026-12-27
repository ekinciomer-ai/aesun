# Çekim listesi + ses zamanları -> plan.json. python plan.py [ses klasörü]; ses yoksa tahmini süreyle (deneme) kurar.
import json, os, sys
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); M = {q[0]: (q[1], q[3]) for q in json.load(open(K + '/metin_tr.json'))['parcalar'] if q[0][0] != 'X'}
# (çekim, [(replik, önünde boşluk)], sonunda boşluk)
S = [('c01', [('R1', .55)], .30), ('c02', [('N1', .30)], .25), ('c03', [('R2', .25)], .45), ('c04', [('T1', .50)], .25), ('c05', [('R3', .45)], .60), ('c06', [], 1.7), ('c07', [('T2', .15)], .25), ('c08', [('R4', .40)], .85),
     ('c09', [], 1.9), ('c10', [('R5', .25)], .30), ('c11', [('N2', .35), ('T3', .30), ('N3', .30)], .55), ('g1', [('N4', .9)], .25), ('g2', [], 1.9), ('e1', [], 2.5), ('e2', [], 2.5), ('e3', [], 2.5), ('e4', [], 2.8),
     ('p1', [('R6', .75)], .30), ('p2', [('N5', .30)], .35), ('p3', [('R7', .45)], .75), ('p4', [('R8', .35)], .60), ('p5', [], 2.7), ('s1', [('T4', .75), ('N6', .30), ('T5', .30), ('N7', .30)], 1.1), ('s2', [], 3.6)]
def kur(ses=None):
    P, t0 = [], 0
    for ad, L, son in S:
        t, O = 0, []
        for r, once in L:
            m, kim = M[r]; b = ses[r] if ses else dict(sure=.35 + len(m) * .062, env=None, kel=None); t += once; O.append(dict(ad=r, kim=kim, metin=m, bas=round(t, 3), **b)); t += b['sure']
        n = round((t + son) * 12); P.append(dict(id=ad, bas=round(t0, 4), n=n, r=O)); t0 += n / 12
    return dict(sure=round(t0, 3), cekim=P)
if __name__ == '__main__':
    s = K + '/ses_secim.json'; p = kur(json.load(open(s)) if os.path.exists(s) else None); json.dump(p, open(K + '/plan.json', 'w'), ensure_ascii=False); print(p['sure'], sum(c['n'] for c in p['cekim']), [(c['id'], c['n']) for c in p['cekim']])
