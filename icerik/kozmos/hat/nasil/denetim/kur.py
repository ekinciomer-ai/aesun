"""Seslendirmeyi cumle cumle yeniden kurar ve kesin kelime zamanlari cikarir.
Kullanim: python3 kur.py <video: kombi|duduklu> <ham.mp3> <aralik_onek> <tempo> <cikti_klasoru> [degis.json]
- ham ses konusma araliklarina bolunmus ve her aralik ayri yazıya dokulmustur (kelimeler/<onek>###.json)
- araliklar metinle hizalanir: her aralik bir cumleye atanir, eslesmeyen araliklar (anlamsiz ses) atilir
- degis.json: {cumle_no: "klip.wav"} -> o cumle yerine verilen klip kullanilir
- cikti: ses.mp3 (tempo uygulanmis), zamanlar.json (cumle ve kelime zamanlari), rapor
"""
import json, os, re, subprocess, sys, difflib
sys.path.insert(0, "/home/claude/denetim")
from hizala import nm, SAYI

video, ham, onek, tempo, out = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]), sys.argv[5]
degis = {int(k): v for k, v in json.load(open(sys.argv[6])).items()} if len(sys.argv) > 6 else {}
os.makedirs(out, exist_ok=True)
KEL = "/home/claude/aesun/icerik/kozmos/nasil/kelimeler/"
CUM = json.load(open("/home/claude/denetim/cumleler.json"))[video]     # [(etiket, metin)]
HAM_METIN = open("/home/claude/kombi_metin.txt").read() if video == "kombi" else json.load(open("/home/claude/kz3d/metin.json"))["metin"]
AR = json.load(open(f"/home/claude/denetim/{onek}araliklar.json"))

def norm_kel(s): return nm(" ".join(SAYI.get(t, t) for t in s.split()))
def hece(w): return max(1, len(re.findall(r"[aeıioöuüAEIİOÖUÜ]", w)))

# cumlelerden sonraki es (metindeki [dur x])
toks = re.findall(r"\[[^\]]*\]|[^\[]+", HAM_METIN); es = []
for tk in toks:
    if tk.startswith("[dur"):
        if es: es[-1] = float(tk[4:-1])
    elif not tk.startswith("["):
        for c in re.split(r"(?<=[.!?])\s+", tk.strip()):
            if c.strip(): es.append(0.0)
assert len(es) == len(CUM), (len(es), len(CUM))

# referans kelimeler
ref = []; gor = []
for ci, (_, c) in enumerate(CUM):
    for w in c.split():
        gi = len(gor); gor.append((ci, w))
        for p in norm_kel(w): ref.append((p, gi))
# aralik yazıya dokumleri
hyp = []; ar_metin = []
for ai in range(len(AR)):
    f = f"{KEL}{onek}{ai:03d}.json"
    ws = json.load(open(f)) if os.path.exists(f) else []
    t = " ".join(x["k"] for x in ws); ar_metin.append(t)
    for p in norm_kel(t): hyp.append((p, ai))
sm = difflib.SequenceMatcher(None, [p for p, _ in ref], [p for p, _ in hyp], autojunk=False)
oy = {}; kel_ar = {}
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag not in ("equal", "replace"): continue
    for k in range(max(i2 - i1, j2 - j1)):
        gi = ref[min(i1 + k, i2 - 1)][1]; ai = hyp[min(j1 + k, j2 - 1)][1]
        if tag == "equal" or len(hyp[min(j1 + k, j2 - 1)][0]) >= 4 and difflib.SequenceMatcher(None, ref[min(i1 + k, i2 - 1)][0], hyp[min(j1 + k, j2 - 1)][0]).ratio() >= 0.6:
            oy.setdefault(ai, {}).setdefault(gor[gi][0], 0); oy[ai][gor[gi][0]] += 1
        kel_ar.setdefault(gi, ai)
cum_ar = {ci: [] for ci in range(len(CUM))}; atilan = []
UYDURMA = re.compile(r"altyaz|abone ol|^\W*i\W*i\W*$|^\W*y\W*-?\W*$|halve|^\W*$", re.I)
atama = {}
for ai in range(len(AR)):
    if UYDURMA.search(ar_metin[ai]): atilan.append((ai, ar_metin[ai])); continue
    if ai in oy: atama[ai] = max(oy[ai], key=oy[ai].get)
# eslesmeyen ama gercek konusma olan araliklar: zaman olarak yakin olan komsunun cumlesine
for ai in range(len(AR)):
    if ai in atama or any(ai == x for x, _ in atilan): continue
    onc = max([k for k in atama if k < ai], default=None); son = min([k for k in atama if k > ai], default=None)
    sa = atama[onc] if onc is not None else -1; sb = atama[son] if son is not None else len(CUM)
    if sb - sa > 1: atama[ai] = sa + 1; continue          # arada sesi bulunmayan bir cumle var -> onun parcasi
    g1 = AR[ai][0] - AR[onc][1] if onc is not None else 9e9
    g2 = AR[son][0] - AR[ai][1] if son is not None else 9e9
    atama[ai] = atama[onc] if g1 <= g2 else atama[son]
for ai in sorted(atama): cum_ar[atama[ai]].append(ai)
rapor = {"atilan_araliklar": atilan, "cumleler": []}

def sure(f): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)
SR = 24000
parcalar = []; t = 0.0; zam = {"cumleler": [], "kelimeler": []}
for ci, (_, c) in enumerate(CUM):
    klip = f"{out}/c{ci:02d}.wav"
    kel_idx = [i for i, (cc, _) in enumerate(gor) if cc == ci]
    if ci in degis:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", degis[ci], "-af",
                        "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse",
                        "-ar", str(SR), "-ac", "1", klip], check=True)
        d = sure(klip); ic = [[0.0, d]]
        dagit = {0: kel_idx}; kaynak = "yeni:" + os.path.basename(degis[ci])
    else:
        ars = cum_ar[ci]
        if not ars: raise SystemExit(f"cumle {ci} icin ses yok: {c}")
        a0, b0 = AR[ars[0]][0] - 0.03, AR[ars[-1]][1] + 0.05
        # aradaki atilan araliklari (anlamsiz ses) sessizlikle ort
        sustur = [AR[ai] for ai, _ in atilan if a0 < AR[ai][0] < b0]
        af = ",".join(f"volume=enable='between(t,{x[0]-a0-0.02:.3f},{x[1]-a0+0.02:.3f})':volume=0" for x in sustur) or "anull"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a0:.3f}", "-to", f"{b0:.3f}", "-i", ham, "-af", af, "-ar", str(SR), "-ac", "1", klip], check=True)
        d = sure(klip); ic = [[AR[ai][0] - a0, AR[ai][1] - a0] for ai in ars]
        dagit = {}
        for gi in kel_idx:
            ai = kel_ar.get(gi)
            k = ars.index(ai) if ai in ars else None
            dagit.setdefault(k, []).append(gi)
        # yeri bilinmeyen kelimeleri komsusunun araligina koy
        if None in dagit:
            for gi in dagit.pop(None):
                onc = [k for k, v in dagit.items() if any(x < gi for x in v)]
                k = max(onc) if onc else min(dagit) if dagit else 0
                dagit.setdefault(k, []).append(gi)
        dagit = {k: sorted(v) for k, v in dagit.items()}
        kaynak = "ham:" + ",".join(map(str, ars))
    # kelime zamanlari: her araliktaki kelimelere hece sayisiyla pay
    for k, gis in sorted(dagit.items()):
        a, b = ic[k][0], ic[k][1]; top = sum(hece(gor[g][1]) for g in gis); x = a
        for g in gis:
            dx = (b - a) * hece(gor[g][1]) / top
            zam["kelimeler"].append({"i": g, "cumle": ci, "k": gor[g][1], "b": round((t + x) / tempo, 3), "s": round((t + x + dx) / tempo, 3)}); x += dx
    zam["cumleler"].append({"i": ci, "metin": c, "b": round(t / tempo, 3), "s": round((t + d) / tempo, 3)})
    hy = " ".join(ar_metin[ai] for ai in cum_ar.get(ci, [])) if ci not in degis else "(yeni klip)"
    r, h = " ".join(norm_kel(c)), " ".join(norm_kel(hy))
    rapor["cumleler"].append({"i": ci, "metin": c, "duyulan": hy, "cer": round(1 - difflib.SequenceMatcher(None, r, h).ratio(), 3) if ci not in degis else None, "kaynak": kaynak})
    parcalar.append(klip); t += d
    bosluk = 0.22 + 0.5 * es[ci]
    if ci < len(CUM) - 1:
        sil = f"{out}/s{ci:02d}.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"anullsrc=r={SR}:cl=mono", "-t", f"{bosluk:.3f}", sil], check=True)
        parcalar.append(sil); t += bosluk
zam["kelimeler"].sort(key=lambda z: z["i"])
open(f"{out}/liste.txt", "w").write("".join(f"file '{p}'\n" for p in parcalar))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{out}/liste.txt",
                "-af", f"atempo={tempo},apad=pad_dur=0.6", "-ar", "48000", "-ac", "1", "-b:a", "192k", f"{out}/ses.mp3"], check=True)
json.dump(zam, open(f"{out}/zamanlar.json", "w"), ensure_ascii=False, indent=0)
json.dump(rapor, open(f"{out}/rapor.json", "w"), ensure_ascii=False, indent=1)
print("sure", round(sure(f"{out}/ses.mp3"), 2), "atilan", atilan)
for r in rapor["cumleler"]:
    print("!!" if (r["cer"] or 0) > 0.08 else "  ", r["i"], r["cer"], r["kaynak"], "|", r["metin"][:50], "|", r["duyulan"][:60])
