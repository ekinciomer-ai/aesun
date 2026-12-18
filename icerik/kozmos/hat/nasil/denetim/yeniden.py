"""Yeniden kurulan sesle videoyu bastan birlestirir: cekim sureleri ve bilgi kartlari CUMLE zamanlarina baglidir,
alt yazi kelime zamanlari kur.py'nin cikardigi kesin zamanlardir.
Kullanim: python3 yeniden.py <ayar.json>"""
import json, os, subprocess, sys
A = json.load(open(sys.argv[1]))
Z = json.load(open(A["zamanlar"])); C = Z["cumleler"]; W = Z["kelimeler"]
SES = A["ses"]; OUT = A["cikti"]; TMP = A["gecici"]; os.makedirs(TMP, exist_ok=True)
def ff(*a): subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)
def sure(f): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)
T = sure(SES)
def sinir(k):   # k. cumlenin basladigi kesim noktasi
    if k <= 0: return 0.0
    if k >= len(C): return T
    return (C[k - 1]["s"] + C[k]["b"]) / 2
def ref(r):
    tip, i, *ek = r; off = ek[0] if ek else 0
    return (C[i]["b"] if tip == "b" else C[i]["s"] if tip == "s" else sinir(i)) + off
# ---- cekimler ----
MI = "minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:vsbmc=1"
parcalar = []
for n, p in enumerate(A["plan"]):
    a, b = sinir(p["ilk"]), sinir(p["son"] + 1); dur = b - a
    kl = p["klasor"]; kare = len([f for f in os.listdir(kl) if f.endswith(".png")])
    bas = p.get("bas", 0.0)
    fps = p["fps"]
    if (kare / fps) - bas < dur + 0.6: fps = kare / (dur + bas + 0.6)        # yetmezse yavaslat (minterpolate son araligi yer)
    vf = (["reverse"] if p.get("ters") else []) + [MI, f"trim=start={bas}:duration={dur:.3f}", "setpts=PTS-STARTPTS"]
    if p.get("koyu"): vf.append("eq=brightness=-0.10:saturation=0.75,gblur=sigma=6")
    vf.append("scale=1080:1920:flags=lanczos,format=yuv420p")
    cik = f"{TMP}/_p{n:02d}.mp4"
    ff("-framerate", f"{fps:.4f}", "-pattern_type", "glob", "-i", f"{kl}/f_*.png", "-vf", ",".join(vf), "-c:v", "libx264", "-crf", "16", "-preset", "medium", cik)
    gercek = sure(cik); print(f"{n} {os.path.basename(kl)} {a:.2f}-{b:.2f} ({dur:.2f} sn) fps {fps:.2f} -> {gercek:.2f}")
    parcalar.append(cik)
open(f"{TMP}/liste.txt", "w").write("".join(f"file '{p}'\n" for p in parcalar))
ff("-f", "concat", "-safe", "0", "-i", f"{TMP}/liste.txt", "-c", "copy", f"{TMP}/sessiz.mp4")
# ---- alt yazi ----
def ts(x):
    x = max(0, x); h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60
    return f"{h}:{m:02d}:{s:05.2f}"
TUR = "&H0028A0FF&"
ust = open("/home/claude/denetim/ass_ust.txt").read()
sat = [f"Dialogue: 1,{ts(0.15)},{ts(ref(A['baslik_bitis']))},Ust,,0,0,0,,{{\\fad(200,250)}}ASLINDA NASIL ÇALIŞIR",
       f"Dialogue: 1,{ts(0.15)},{ts(ref(A['baslik_bitis']))},Baslik,,0,0,0,,{{\\fad(200,250)\\pos(62,215)\\an7}}{A['baslik'][0]}\\N{A['baslik'][1]}{{\\c{TUR}}}."]
for ci in range(len(C)):
    ks = [w for w in W if w["cumle"] == ci]
    gruplar, g = [], []
    for w in ks:
        g.append(w)
        if len(g) >= 3 or w["k"].endswith((",", ".", "?", "!", ":")): gruplar.append(g); g = []
    if g: gruplar.append(g)
    for gi, g in enumerate(gruplar):
        for j, w in enumerate(g):
            bas = w["b"]
            if j + 1 < len(g): bit = g[j + 1]["b"]
            elif gi + 1 < len(gruplar): bit = gruplar[gi + 1][0]["b"]
            else: bit = w["s"] + 0.15
            parca = " ".join((f"{{\\c{TUR}}}{x['k']}{{\\c&H00FFFFFF&}}" if x is w else x["k"]) for x in g)
            sat.append(f"Dialogue: 0,{ts(bas)},{ts(max(bit, bas + 0.08))},Alt,,0,0,0,,{parca}")
for k in A["kartlar"]:
    st, metin, r1, r2 = k[:4]; y = k[4] if len(k) > 4 else (230 if st == "Etiket" else 280)
    sat.append(f"Dialogue: 2,{ts(ref(r1))},{ts(ref(r2))},{st},,0,0,0,,{{\\fad(250,250)\\pos(70,{y})}}{metin}")
open(f"{TMP}/altyazi.ass", "w").write(ust + "\n".join(sat) + "\n")
ff("-i", f"{TMP}/sessiz.mp4", "-i", SES, "-vf", f"ass={TMP}/altyazi.ass", "-c:v", "libx264", "-crf", "17", "-preset", "slow",
   "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", OUT)
print("HAZIR", OUT, round(sure(OUT), 2), "ses", round(T, 2))
