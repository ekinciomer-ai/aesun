"""Sesi sessizliklerden konusma araliklarina boler, her araligi ayri mp3 yazar (yazıya dokum icin)."""
import json, re, subprocess, sys, os
src, onek, hedef = sys.argv[1:4]
log = subprocess.run(["ffmpeg", "-hide_banner", "-i", src, "-af", "silencedetect=noise=-42dB:d=0.22", "-f", "null", "-"], capture_output=True, text=True).stderr
bas = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]
son = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", log); sure = int(m.group(2)) * 60 + float(m.group(3))
ar, t = [], 0.0
for s, e in zip(bas, son + [sure]):
    if s - t > 0.08: ar.append([round(t, 3), round(s, 3)])
    t = e
if sure - t > 0.08: ar.append([round(t, 3), round(sure, 3)])
for i, (a, b) in enumerate(ar):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(max(0, a - 0.05)), "-to", str(b + 0.05), "-i", src, "-ar", "16000", "-ac", "1", "-b:a", "48k",
                    os.path.join(hedef, f"{onek}{i:03d}.mp3")], check=True)
json.dump(ar, open(f"/home/claude/denetim/{onek}araliklar.json", "w"))
print(onek, len(ar), "aralik")
