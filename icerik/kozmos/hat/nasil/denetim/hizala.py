import json, re, sys, difflib
def nm(s):
    s = s.replace("İ", "i").replace("I", "ı").lower()
    return re.sub(r"[^a-zçğıöşü0-9 ]", " ", s).split()
SAYI = {"100":"yüz","120":"yüz yirmi","20":"yirmi","94":"doksan dört","60":"altmış"}
def cumleler(metin):
    t = re.sub(r"\[[^\]]*\]", " ", metin)
    return [c.strip() for c in re.split(r"(?<=[.!?])\s+", t) if c.strip()]
def hizala(metin, kel):
    C = cumleler(metin)
    ref = []; 
    for i, c in enumerate(C):
        for w in nm(c): ref.append((w, i))
    hyp = []
    for j, x in enumerate(kel):
        for w in nm(" ".join(SAYI.get(t, t) for t in x["k"].split())): hyp.append((w, j))
    sm = difflib.SequenceMatcher(None, [w for w, _ in ref], [w for w, _ in hyp], autojunk=False)
    sent_h = {i: [] for i in range(len(C))}
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag in ("equal", "replace"):
            for k in range(j2 - j1):
                ri = min(i1 + k, i2 - 1) if i2 > i1 else i1
                sent_h[ref[ri][1]].append(hyp[j1 + k][1])
        elif tag == "insert":
            ri = max(i1 - 1, 0); sent_h[ref[ri][1]].extend(h for _, h in hyp[j1:j2])
    out = []
    for i, c in enumerate(C):
        js = sorted(set(sent_h[i]))
        hy = " ".join(kel[j]["k"] for j in js)
        r = " ".join(nm(c)); h = " ".join(nm(" ".join(SAYI.get(t,t) for t in hy.split())))
        cer = 1 - difflib.SequenceMatcher(None, r, h).ratio()
        b = kel[js[0]]["b"] if js else None; s = kel[js[-1]]["s"] if js else None
        out.append(dict(i=i, metin=c, duyulan=hy, cer=round(cer, 3), b=b, s=s))
    return out
if __name__ == "__main__":
    metin = open(sys.argv[1]).read() if sys.argv[1].endswith(".txt") else json.load(open(sys.argv[1]))["metin"]
    kel = json.load(open(sys.argv[2]))
    for o in hizala(metin, kel):
        isaret = "!!" if o["cer"] > 0.08 else "  "
        print(isaret, o["i"], o["cer"], o["b"], o["s"], "|", o["metin"][:60], "|", o["duyulan"][:70])
