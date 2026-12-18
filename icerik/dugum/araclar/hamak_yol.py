import math, json, re
Y0, Z0 = -0.95, 1.7
import builtins          # ana ipin ekseni (x yönünde uzanır)
def pt(x, r, phi, lv):       # phi=0: ön yüz (y-), 90: üst, 180: arka, 270: alt
    a = math.radians(phi); return [round(x,3), round(Y0 - r*math.cos(a),3), round(Z0 + r*math.sin(a),3), lv]
def build(tight):
    global Y0; Y0 = -0.95 if not tight else -0.6
    s = 1.0 if not tight else 0.0
    rI, rw, rt, d = (0.86, 0.62, 0.38, 0.8) if not tight else (0.66, 0.42, 0.33, 0.55)
    gap = 1.15 if not tight else 0.8
    # ağaç + tam tur (eski yol aynen)
    head = json.load(open('/tmp/head_%s.json' % ('t' if tight else 'l')))
    out = head[:]; steps = []
    x = -1.45 if not tight else -1.35
    for h in range(2):
        st = len(out)
        xb = x - gap                     # sargının başladığı yer
        # ana ipin önünde (I) xb'ye kadar git; tuck bölgesindeki noktalar üstte (+1)
        n = 6
        for i in range(0 if h == 0 else 1, n+1):
            xi = x + (xb - x)*i/n
            lv = 0
            out.append(pt(xi, rI, -20, lv))
        # sargı: ağaca doğru geri ilerleyerek bir tam tur (üstten → arkadan → alttan)
        m = 14
        for i in range(1, m+1):
            ph = 395*i/m; xi = xb + d*(1-math.cos(math.pi*i/m))/2
            r = rw if ph < 330 else rw + (rt - rw)*min(1,(ph-330)/65)
            lv = 0
            out.append(pt(xi, r, ph, lv))
        # uç: ana iple kendi (I) arasından, uzaklaşan yönde geçer
        k = 7
        for i in range(1, k+1):
            xi = xb + d + (-(d + 0.55) )*i/k
            r = rt if i < k-1 else rt + (rI - rt)*(i-(k-2))/2
            lv = 0
            out.append(pt(xi, r, 35 - 95*i/k, lv))
        x = xb - 0.55
        out[-1] = pt(x, rI, 0, 0)
        steps.append((st, len(out)-1))
    out.append(pt(x-0.35, rI+0.05, -25, 0)); out.append([round(x-0.65,3), round(Y0-rI*0.9,3), 0.8, 0])
    return out, steps
