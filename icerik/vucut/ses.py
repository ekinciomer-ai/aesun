"""Bölüm sesi: Chatterbox satırları + CC0 efekt + ortam + müzik. Efekt adları EF sözlüğünde (BigSoundBank)."""
import sys, os, json, glob, subprocess, wave
import numpy as np
SR = 44100; D = os.path.dirname(os.path.abspath(__file__)); CC = os.environ.get("CC0", "/home/user/cc0"); VO = os.environ.get("SESKL", D + "/../dugum/ses_cikti"); HIZ = 1.05
# ad: (kayıt, başlangıç, süre, ffmpeg filtresi, tepe)
EF = {"vus": ("1799", 0, None, "", .4), "darbe": ("2460", 0, None, "", .9), "sak": ("0597", 0, .5, "", .9), "kalpatis": ("0243", 0, None, "lowpass=f=300", .5), "pit": ("1384", 0, 1.0, "", .3), "kopus": ("0462", .5, 1.4, "", .34), "fokur": ("1074", 1, 2.5, "", .2),
      "elektrik": ("0134", 1, .6, "", .24), "kemik": ("0596", 0, 1.0, "", .5), "isir": ("1113", 0, .5, "", .3), "kamci": ("2961", 0, None, "", .4), "agir": ("0105", 0, 1.2, "asetrate=26000,aresample=44100,lowpass=f=900", .55), "buhar": ("0228", 0, 2., "", .3)}
OR = {"kus": ("0100", 5, "", .16), "su": ("0150", 2, "lowpass=f=480", .13), "ugultu": ("1522", 2, "lowpass=f=420", .12)}
if os.path.exists(D + "/efekt.json"): _e = json.load(open(D + "/efekt.json")); EF.update({k: tuple(v) for k, v in _e["EF"].items()}); OR.update({k: tuple(v) for k, v in _e["OR"].items()})


def oku(p, ss=0, t=None, f=""):
    c = ["ffmpeg", "-v", "error", "-ss", str(ss)] + (["-t", str(t)] if t else []) + ["-i", p] + (["-af", f] if f else []) + ["-f", "f32le", "-ac", "2", "-ar", str(SR), "-"]
    return np.frombuffer(subprocess.run(c, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()
def kirp(x, esik=.012):
    e = np.abs(x).max(1); n = 441; r = np.array([e[i:i + n].max() for i in range(0, len(e), n)]); i = np.where(r > esik)[0]; return x[max(0, i[0] - 3) * n:(i[-1] + 8) * n]
def nrm(x, p=.5): return x * (p / (np.abs(x).max() + 1e-6))
def satir(no, i): return kirp(oku(f"{VO}/IV{no:02d}__P{i:02d}.mp3", f=f"atempo={HIZ}"))
def zaman(no, metin, zor=None):
    """satır süreleri + kelime başlangıçları -> zaman/NN.json"""
    sys.path.insert(0, D); from miks import kelime
    z = []
    for i, m in enumerate(metin, 1): x = satir(no, i); z.append({"sure": round(len(x) / SR, 3), "kelime": kelime(x, m)})
    os.makedirs(D + "/zaman", exist_ok=True); json.dump(z, open(f"{D}/zaman/{no:02d}.json", "w")); return z


def miks(b, SES, FON, cik):
    N = int(b.top * SR); vox, fon, fx = (np.zeros((N, 2), np.float32) for _ in range(3)); B = b.b
    def koy(k, x, t, g=1., gir=.005, cik_=.03):
        x = x * g; a, c = int(gir * SR), int(cik_ * SR); a = min(a, len(x) // 2); c = min(c, len(x) // 2); x[:a] *= np.linspace(0, 1, a)[:, None]; x[len(x) - c:] *= np.linspace(1, 0, c)[:, None]; i = int(max(0, t) * SR); x = x[:max(0, N - i)]; k[i:i + len(x)] += x
    def ef(n): i, s, t, f, p = EF[n]; x = nrm(oku(f"{CC}/{i}.mp3", s, t, f), 1); return nrm(kirp(x, .012), p)
    for i in range(1, 11): x = satir(b.no, i); koy(vox, x * (.11 / np.sqrt((x ** 2)[np.abs(x).max(1) > .02].mean())), B[i - 1] + b.bas[i - 1])
    for a, c, n, g in FON:
        i, s, f, p = OR[n]; t0, t1 = B[a - 1] - .2 * (a > 1), B[c]; x = oku(f"{CC}/{i}.mp3", s, t1 - t0, f)
        while 0 < len(x) < (t1 - t0) * SR - 100: x = np.concatenate([x, x])[:int((t1 - t0) * SR)]
        koy(fon, nrm(x, p), t0, g, .4, .6)
    mz = oku(D + "/../makine/ny_makine_teknik_fon.mp3", (b.no * 7) % 20, None, "highpass=f=90"); mz = np.concatenate([mz, mz])[:N]; koy(fon, nrm(mz, .12), 0, 1, 1., 1.5)
    for i in range(1, 10): koy(fx, ef("vus"), B[i] - .22, .5)
    for q in SES:
        i, an, n, g = q[:4]; t = b.k(i, an) if isinstance(an, str) else an; koy(fx, ef(n), B[i - 1] + t + (q[4] if len(q) > 4 else 0), g)
    koy(fx, ef("pit"), B[9] + 1.3, 1)
    from scipy.ndimage import uniform_filter1d as uf, maximum_filter1d as mf
    e = np.abs(vox).max(1)[::100]; g = uf(mf((e > .02).astype(float), 130), 90); g = np.interp(np.arange(N), np.arange(len(g)) * 100, g)[:, None]; fon *= 1 - .45 * g; fx *= 1 - .3 * g
    y = np.tanh((vox + fon + fx) * 1.1); h = cik + ".ham.wav"; w = wave.open(h, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y, -1, 1) * 32000).astype(np.int16).tobytes()); w.close()
    q = subprocess.run(["ffmpeg", "-i", h, "-af", "ebur128=framelog=quiet", "-f", "null", "-"], capture_output=True, text=True).stderr; lu = float(q.split("I:")[-1].split("LUFS")[0])
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", h, "-af", f"volume={-14 - lu:.2f}dB,alimiter=limit=0.84:attack=2:release=60:level=0", "-ar", "44100", cik], check=True); os.remove(h)
    r = lambda q: 20 * np.log10(np.sqrt((q ** 2).mean()) + 1e-9); print("dB vox %.1f fon %.1f fx %.1f" % (r(vox), r(fon), r(fx)))
