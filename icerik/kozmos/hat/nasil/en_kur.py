# en_kur.py <duduklu|kombi> [ses|video] [en|tr] : eski bölümlerin (01, 02) EN sürümü (tr: aynı kareler + TR ses, <bolum>/tr.json). Cümle cümle ses kurgusu + altyazı + kartlar + montaj.
# Girdi: <bolum>/en.json (cumleler, yama, plan, kartlar), ham ses + kelime zamanları (ses_hizala.yml çıktısı), <bolum>/kareler/
# Çıktı: /tmp/kz/<bolum>_en/{ses.wav, altyazi.ass, plan.json}; video: /tmp/kz/yay/tam/<KOD>.mp4
import difflib, glob, json, os, re, subprocess, sys
bolum = sys.argv[1]; is_ = sys.argv[2] if len(sys.argv) > 2 else "ses"
N = os.path.dirname(os.path.abspath(__file__)); DEPO = os.path.abspath(f"{N}/../../../..")
dil = sys.argv[3] if len(sys.argv) > 3 else "en"
A = json.load(open(f"{N}/{bolum}/{dil}.json", encoding="utf-8")); O = f"/tmp/kz/{bolum}_{dil}"
os.makedirs(O, exist_ok=True); os.makedirs("/tmp/kz/yay/tam", exist_ok=True)
HIZ, LEAD, ARA_C, ARA_B, SONP = A.get("hiz", 1.08), 0.5, 0.38, 0.75, 1.6
UST = A.get("ust", "SO THAT'S HOW")
TUR, BEYAZ = "{\\c&H0028A0FF&}", "{\\c&H00FFFFFF&}"
def ff(*a): subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *a], check=True)
def nm(w): return re.sub(r"[^a-zçğıöşü0-9']", "", (w.replace("İ", "i").replace("I", "ı") if dil == "tr" else w).lower())
def sesyolu(ad):
    k = next(y for y in (f"{DEPO}/icerik/kozmos/nasil/kelimeler/{x}{ad}.json" for x in ("kelimeler/", "")) if os.path.exists(y))
    return f"{DEPO}/sunucu/ses_kuyruk/cikti/{ad}.mp3", json.load(open(k))

def zamanla(kelimeler, H):
    """Metin kelimelerini konuşma tanıma kelimelerine eşler; (başlangıç, bitiş) listesi."""
    z = [None] * len(kelimeler)
    sm = difflib.SequenceMatcher(None, [nm(w) for w in kelimeler], [nm(x["k"]) for x in H], autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            for k in range(i2 - i1): z[i1 + k] = (H[j1 + k]["b"], H[j1 + k]["s"])
        elif op == "replace":
            n = i2 - i1; b, s = H[j1]["b"], H[j2 - 1]["s"]
            for k in range(n): z[i1 + k] = (b + (s - b) * k / n, b + (s - b) * (k + 1) / n)
    for i in range(len(z)):
        if z[i] is None:
            p = next((z[j][1] for j in range(i - 1, -1, -1) if z[j]), 0.0)
            q = next((z[j][0] for j in range(i + 1, len(z)) if z[j]), p + 0.4)
            z[i] = (p, max(p + 0.05, min(q, p + 0.5)))
    print("uyum", round(sm.ratio(), 3)); return z

C = [c for b in A["bolumler"] for c in b]; bol = [i for i, b in enumerate(A["bolumler"]) for _ in b]
kaynak = {}; ham = A["ham"]
duz = [w for c in C for w in c.split()]; z = zamanla(duz, sesyolu(ham)[1]); k = 0; Z = []
for c in C: n = len(c.split()); Z.append((ham, z[k:k + n])); k += n
for no, y in A.get("yama", {}).items():
    no = int(no); C[no] = y["goster"]; t = y["metin"].split(); zz = zamanla(t, sesyolu(y["ses"])[1])
    n = len(y["goster"].split()); Z[no] = (y["ses"], zz[y.get("ilk", 0):y.get("ilk", 0) + n])
girdi = sorted({s for s, _ in Z}); t = LEAD; filt, labs, W, CB, CS = [], [], [], [], []
for ci, c in enumerate(C):
    s, zz = Z[ci]; kel = c.split(); runs = [[0]]
    for i in range(1, len(kel)): (runs.append([i]) if zz[i][0] - zz[i - 1][1] > 0.75 else runs[-1].append(i))
    CB.append(t)
    for ri, r in enumerate(runs):
        a = max(0, zz[r[0]][0] - 0.06); b = zz[r[-1]][1] + 0.12; L = (b - a) / HIZ; lab = f"c{ci}_{ri}"; ms = int(t * 1000)
        filt.append(f"[{girdi.index(s)}:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,aresample=44100,aformat=channel_layouts=mono,atempo={HIZ},afade=t=in:d=0.02,afade=t=out:st={L - 0.06:.3f}:d=0.06,adelay={ms}[{lab}]")
        labs.append(f"[{lab}]")
        W += [(ci, kel[i], t + (zz[i][0] - a) / HIZ, t + (zz[i][1] - a) / HIZ) for i in r]
        t += L + (0.35 if ri + 1 < len(runs) else 0)
    CS.append(t)
    if ci + 1 < len(C): t += ARA_B if bol[ci + 1] != bol[ci] else ARA_C
T = t + SONP
filt.append(f"{''.join(labs)}amix=inputs={len(labs)}:normalize=0,apad=whole_dur={T:.3f}[o]")
ff(*[x for g in girdi for x in ("-i", sesyolu(g)[0])], "-filter_complex", ";".join(filt), "-map", "[o]", "-ac", "1", "-ar", "44100", f"{O}/ses.wav")
def sinir(i): return 0.0 if i <= 0 else T if i >= len(C) else (CS[i - 1] + CB[i]) / 2
P = [dict(p, a=sinir(p["ilk"]), b=sinir(p["son"] + 1)) for p in A["plan"]]
for p in P: print(p["kod"], p["ilk"], p["son"], round(p["b"] - p["a"], 2))
print("toplam", round(T, 2))

def ts(x): x = max(0, x); return f"{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}"
sat = []; bb = CS[1] + 0.2
sat.append(f"Dialogue: 1,{ts(0.15)},{ts(bb)},Ust,,0,0,0,,{{\\fad(200,250)}}{UST}")
sat.append(f"Dialogue: 1,{ts(0.15)},{ts(bb)},Baslik,,0,0,0,,{{\\fad(200,250)\\pos(62,215)\\an7}}{A['baslik'][0]}\\N{A['baslik'][1]}{TUR}.")
for ci in range(len(C)):
    G, g = [], []
    for w in (x for x in W if x[0] == ci):
        g.append(w)
        if len(g) >= 3 or w[1].endswith((",", ".", "?", "!", ":")): G.append(g); g = []
    if g: G.append(g)
    for gi, g in enumerate(G):
        for j, w in enumerate(g):
            bit = g[j + 1][2] if j + 1 < len(g) else G[gi + 1][0][2] if gi + 1 < len(G) else w[3] + 0.15
            sat.append(f"Dialogue: 0,{ts(w[2])},{ts(max(bit, w[2] + 0.08))},Alt,,0,0,0,," + " ".join(f"{TUR}{x[1]}{BEYAZ}" if x is w else x[1] for x in g))
for st, metin, i1, i2, *ek in A["kartlar"]:     # kart: ilk cümlenin başı → son cümlenin sonu; metinde * = turuncu
    y = ek[0] if ek else (230 if st == "Etiket" else 280)
    sat.append(f"Dialogue: 2,{ts(CB[i1])},{ts(CS[i2])},{st},,0,0,0,,{{\\fad(250,250)\\pos(70,{y})}}{metin.replace('*', TUR)}")
open(f"{O}/altyazi.ass", "w", encoding="utf-8").write(open(f"{N}/denetim/ass_ust.txt", encoding="utf-8").read() + "\n".join(sat) + "\n")
if is_ != "video": sys.exit()

def cek(n_p):
    n, p = n_p; D = p["b"] - p["a"]; kl = f"{N}/{bolum}/kareler/{p['kod']}"; say = len(glob.glob(f"{kl}/f_*.png"))
    vf = (["reverse"] if p.get("ters") else []) + ["minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:vsbmc=1", f"trim=duration={D:.3f}", "setpts=PTS-STARTPTS"]
    if p.get("koyu"): vf.append("eq=brightness=-0.10:saturation=0.75,gblur=sigma=6")
    cik = f"{O}/p{n:02d}.mp4"
    ff("-framerate", f"{say / (D + 0.6):.4f}", "-pattern_type", "glob", "-i", f"{kl}/f_*.png", "-vf", ",".join(vf + ["scale=1080:1920:flags=lanczos,format=yuv420p"]), "-c:v", "libx264", "-crf", "16", "-preset", "fast", cik)
    return cik
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(4) as ex: L = list(ex.map(cek, enumerate(P)))
open(f"{O}/liste.txt", "w").write("".join(f"file '{x}'\n" for x in L))
ff("-f", "concat", "-safe", "0", "-i", f"{O}/liste.txt", "-c", "copy", f"{O}/sessiz.mp4")
ff("-i", f"{O}/sessiz.mp4", "-i", f"{O}/ses.wav", "-vf", f"ass={O}/altyazi.ass", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:v", "libx264", "-crf", "18", "-preset", "medium",
   "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-shortest", "-movflags", "+faststart", f"/tmp/kz/yay/tam/{A['kod']}.mp4")
print("ok", A["kod"])
