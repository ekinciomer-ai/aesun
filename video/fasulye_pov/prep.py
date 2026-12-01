import sys, re, subprocess, numpy as np, wave
src, dst, maxp = sys.argv[1], sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else 0.5
a = np.frombuffer(subprocess.check_output(["ffmpeg", "-loglevel", "error", "-i", src, "-ac", "1", "-ar", "24000", "-f", "s16le", "-"]), np.int16)
SR = 24000; log = subprocess.run(["ffmpeg", "-i", src, "-af", "silencedetect=noise=-34dB:d=0.25", "-f", "null", "-"], capture_output=True, text=True).stderr
ss = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]; se = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
se += [len(a) / SR] * (len(ss) - len(se)); out = []; pos = 0
for s, e in zip(ss, se):
    s0 = max(0, int((s + 0.05) * SR)); out.append(a[pos:s0]); L = e - s
    keep = min(L, 0.12 if s < 0.1 else (maxp if e < len(a) / SR - 0.05 else 0.3))
    out.append(np.zeros(int(keep * SR), np.int16)); pos = int(e * SR) - int(0.05 * SR)
out.append(a[pos:]); b = np.concatenate(out)
w = wave.open(dst, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(b.tobytes()); w.close()
print(f"{len(a)/SR:.1f} -> {len(b)/SR:.1f} sn")
