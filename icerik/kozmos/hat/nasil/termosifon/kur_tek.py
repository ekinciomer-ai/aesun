"""Her cumle icin secilmis klipten sesi kurar, kesin kelime zamanlari cikarir.
Kullanim: python3 kur_tek.py <cumleler.json> <secim.json {cumle: klip}> <tempo> <cikti> [paragraf sonu cumleler, virgulle]"""
import json, os, re, subprocess, sys
C = json.load(open(sys.argv[1])); S = {int(k): v for k, v in json.load(open(sys.argv[2])).items()}
tempo = float(sys.argv[3]); out = sys.argv[4]; os.makedirs(out, exist_ok=True)
PAR = set(map(int, sys.argv[5].split(","))) if len(sys.argv) > 5 else set()
def sure(f): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)
def hece(w): return max(1, len(re.findall(r"[aeıioöuüAEIİOÖUÜ]", w)))
SR = 24000; t = 0.0; parcalar = []; zam = {"cumleler": [], "kelimeler": []}; gi = 0
for ci, (_, c) in enumerate(C):
    klip = f"{out}/c{ci:02d}.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", S[ci], "-af",
                    "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,afade=t=in:d=0.01",
                    "-ar", str(SR), "-ac", "1", klip], check=True)
    d = sure(klip); ws = c.split(); top = sum(hece(w) for w in ws); x = 0.0
    for w in ws:
        dx = d * hece(w) / top
        zam["kelimeler"].append({"i": gi, "cumle": ci, "k": w, "b": round((t + x) / tempo, 3), "s": round((t + x + dx) / tempo, 3)}); x += dx; gi += 1
    zam["cumleler"].append({"i": ci, "metin": c, "b": round(t / tempo, 3), "s": round((t + d) / tempo, 3)})
    parcalar.append(klip); t += d
    if ci < len(C) - 1:
        b = 0.28 + (0.45 if ci in PAR else 0.0)
        sil = f"{out}/s{ci:02d}.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"anullsrc=r={SR}:cl=mono", "-t", f"{b:.3f}", sil], check=True)
        parcalar.append(sil); t += b
open(f"{out}/liste.txt", "w").write("".join(f"file '{p}'\n" for p in parcalar))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{out}/liste.txt",
                "-af", f"atempo={tempo},apad=pad_dur=0.6", "-ar", "48000", "-ac", "1", "-b:a", "192k", f"{out}/ses.mp3"], check=True)
json.dump(zam, open(f"{out}/zamanlar.json", "w"), ensure_ascii=False, indent=0)
print("sure", round(sure(f"{out}/ses.mp3"), 2))
