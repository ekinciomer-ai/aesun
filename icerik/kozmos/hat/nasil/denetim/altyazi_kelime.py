"""Kelime kelime altyazi (.ass), GERCEK kelime zamanlariyla (faster-whisper ciktisi).
Kullanim: python3 altyazi_kelime.py <metin(.txt|.json)> <kelimeler.json> <cikti.ass> <baslik_bitis> "<Baslik1>" "<Baslik2>"
Metindeki her kelime, konusma tanima ciktisindaki karsiligina hizalanir; eslesmeyenler komsularindan aradegerlenir."""
import json, re, sys, difflib
sys.path.insert(0, "/home/claude/denetim")
from hizala import nm, cumleler, SAYI

metin_yol, kel_yol, cikti = sys.argv[1:4]
baslik_bit = float(sys.argv[4]); b1, b2 = sys.argv[5], sys.argv[6]
metin = open(metin_yol).read() if metin_yol.endswith(".txt") else json.load(open(metin_yol))["metin"]
H = json.load(open(kel_yol))
C = cumleler(metin)

# betik kelimeleri (gorunen hali) ve normalize hali
gor = []      # (cumle_no, gorunen_kelime)
ref = []      # normalize parca -> gor indeksi
for ci, c in enumerate(C):
    for w in c.split():
        gi = len(gor); gor.append((ci, w))
        for p in nm(w): ref.append((p, gi))
hyp = []
for hj, x in enumerate(H):
    for p in nm(" ".join(SAYI.get(t, t) for t in x["k"].split())): hyp.append((p, hj))
sm = difflib.SequenceMatcher(None, [p for p, _ in ref], [p for p, _ in hyp], autojunk=False)
zaman = [None] * len(gor)
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag not in ("equal", "replace"): continue
    for k in range(i2 - i1):
        gi = ref[i1 + k][1]
        hj = hyp[min(j1 + k * max(1, (j2 - j1)) // max(1, (i2 - i1)), j2 - 1)][1]
        b, s = H[hj]["b"], H[hj]["s"]
        if zaman[gi] is None: zaman[gi] = [b, s]
        else: zaman[gi] = [min(zaman[gi][0], b), max(zaman[gi][1], s)]
# eksikleri aradegerle
bilinen = [i for i, z in enumerate(zaman) if z]
for i in range(len(zaman)):
    if zaman[i]: continue
    onc = max([j for j in bilinen if j < i], default=None); son = min([j for j in bilinen if j > i], default=None)
    if onc is None: zaman[i] = [zaman[son][0] - 0.3, zaman[son][0]]
    elif son is None: zaman[i] = [zaman[onc][1], zaman[onc][1] + 0.3]
    else:
        a, e = zaman[onc][1], zaman[son][0]; n = son - onc
        zaman[i] = [a + (e - a) * (i - onc - 1) / (n - 1 + 1e-9), a + (e - a) * (i - onc) / (n - 1 + 1e-9)] if n > 1 else [a, e]
eksik = len(zaman) - len(bilinen)

def ts(x):
    x = max(0, x); h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60
    return f"{h}:{m:02d}:{s:05.2f}"
ust = open("/home/claude/denetim/ass_ust.txt").read()
TUR = "&H0028A0FF&"
sat = []
if baslik_bit:
    sat.append(f"Dialogue: 1,{ts(0.15)},{ts(baslik_bit)},Ust,,0,0,0,,{{\\fad(200,250)}}ASLINDA NASIL ÇALIŞIR")
    sat.append(f"Dialogue: 1,{ts(0.15)},{ts(baslik_bit)},Baslik,,0,0,0,,{{\\fad(200,250)\\pos(62,215)\\an7}}{b1}\\N{b2}{{\\c{TUR}}}.")
# cumle cumle, 3 kelimelik gruplar; aktif kelime turuncu; kelime, bir sonrakinin basina kadar ekranda kalir
for ci in range(len(C)):
    idx = [i for i, (c, _) in enumerate(gor) if c == ci]
    gruplar, g = [], []
    for i in idx:
        g.append(i)
        if len(g) >= 3 or gor[i][1].endswith((",", ".", "?", "!", ":")):
            gruplar.append(g); g = []
    if g: gruplar.append(g)
    for g in gruplar:
        for j, i in enumerate(g):
            bas = zaman[i][0]
            if j + 1 < len(g): bit = zaman[g[j + 1]][0]
            else:
                bit = zaman[i][1] + 0.12
                if i + 1 < len(gor): bit = min(bit, zaman[i + 1][0])
            bit = max(bit, bas + 0.08)
            parca = " ".join((f"{{\\c{TUR}}}{gor[k][1]}{{\\c&H00FFFFFF&}}" if k == i else gor[k][1]) for k in g)
            sat.append(f"Dialogue: 0,{ts(bas)},{ts(bit)},Alt,,0,0,0,,{parca}")
open(cikti, "w").write(ust + "\n".join(sat) + "\n")
print("kelime", len(gor), "eslesmeyen", eksik)
for ci, c in enumerate(C):
    idx = [i for i, (cc, _) in enumerate(gor) if cc == ci]
    print(f"{zaman[idx[0]][0]:.2f} {zaman[idx[-1]][1]:.2f} {c[:50]}")
