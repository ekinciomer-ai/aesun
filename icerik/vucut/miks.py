"""Ses: kelime zamanı çıkarma + miks. python3 miks.py zaman <ses_klasörü> | miks <ses_klasörü> <cc0_klasörü> <cikti.wav>"""
import sys, glob, json, subprocess, os
import numpy as np
SR = 44100; D = os.path.dirname(os.path.abspath(__file__))
def oku(p, ss=0, t=None, f=""):
    c = ["ffmpeg", "-v", "error", "-ss", str(ss)] + (["-t", str(t)] if t else []) + ["-i", p] + (["-af", f] if f else []) + ["-f", "f32le", "-ac", "2", "-ar", str(SR), "-"]
    return np.frombuffer(subprocess.run(c, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()
def kirp(x, esik=.012):
    e = np.abs(x).max(1); n = 441; r = np.array([e[i:i + n].max() for i in range(0, len(e), n)]); i = np.where(r > esik)[0]; return x[max(0, i[0] - 3) * n:(i[-1] + 8) * n]
HIZ = 1.07
def ses(kl, ad): return kirp(oku(sorted(glob.glob(f"{kl}/*_{ad}.mp3"))[-1], f=f"atempo={HIZ}"))
def kelime(x, metin):
    """sesli bölgelere harf oranıyla dağıtır; noktalama duraklarını en uzun sessizliklere oturtur"""
    w = metin.split(); n = 441; e = np.array([np.sqrt((x[i:i + n] ** 2).mean()) for i in range(0, len(x), n)]); s = e < max(.006, e.max() * .035); d = []; i = 0
    while i < len(s):
        if s[i]:
            j = i
            while j < len(s) and s[j]: j += 1
            if j - i >= 9 and i > 5 and j < len(s) - 5: d.append((j - i, i / 100, j / 100))
            i = j
        else: i += 1
    k = [i for i in range(len(w) - 1) if w[i][-1] in ".,?!"]; ag = [len(q.strip(".,?!")) + 1.2 for q in w]; T = len(x) / SR; top_ = sum(ag)
    # her durağı beklenen yere en yakın uzun sessizlikle eşle (sıra korunur)
    d = sorted(sorted(d, reverse=True)[:max(len(k) + 2, 1)], key=lambda q: q[1]); an = [(0, 0., 0.)]; son = -1
    for q in k:
        b = sum(ag[:q + 1]) / top_ * T; a = [(abs((u + v) / 2 - b) - l / 100, i) for i, (l, u, v) in enumerate(d) if i > son]
        if a and min(a)[0] < 1.0: son = min(a)[1]; an.append((q + 1, d[son][1], d[son][2]))
    an.append((len(w), T, T)); o = []
    for (a, _, t0), (b, t1, _) in zip(an, an[1:]):
        g = sum(ag[a:b]); c = 0
        for i in range(a, b): o.append(round(t0 + (t1 - t0) * c / g, 3)); c += ag[i]
    return o
if __name__ == "__main__":
    m, kl = sys.argv[1:3]; MIKS = sys.argv[3:5]; TREN = (2, 2.6); sys.argv = ["x"]; import bolum01 as b
    if m == "zaman":
        z = []
        for i, t in enumerate(b.METIN, 1): x = ses(kl, f"iv01_sopa_{i:02d}"); z.append({"sure": round(len(x) / SR, 3), "kelime": kelime(x, t)}); print(i, z[-1]["sure"], round(len(t) / z[-1]["sure"], 1), "harf/sn")
        json.dump(z, open(D + "/ses01.json", "w")); sys.exit()
    # ---- miks ----
    cc, cik = MIKS; N = int((b.TOPLAM) * SR); vox, fon, fx = (np.zeros((N, 2), np.float32) for _ in range(3)); B = b.BASLA
    def koy(k, x, t, g=1., gir=0., cik_=.02):
        x = x * g; a, c = int(gir * SR), int(cik_ * SR)
        if a: x[:a] *= np.linspace(0, 1, a)[:, None]
        if c: x[-c:] *= np.linspace(1, 0, c)[:, None]
        i = int(max(0, t) * SR); x = x[:max(0, N - i)]; k[i:i + len(x)] += x
    def cn(i, ss=0, t=None, f=""): return oku(f"{cc}/{i}.mp3", ss, t, f)
    def nrm(x, p=.5): return x * (p / (np.abs(x).max() + 1e-6))
    for i in range(10): x = ses(kl, f"iv01_sopa_{i + 1:02d}"); koy(vox, x * (.11 / np.sqrt((x ** 2)[np.abs(x).max(1) > .02].mean())), B[i] + b.BAS_PAY[i])
    bg = nrm(ses(kl, "iv01_sopa_bagir"), .5); koy(fx, bg[:int(1.5 * SR)], .70, 1., 0, .15)
    # fon: avlu kuşları (dış sahneler), derinde boğuk uğultu + kalp, altta müzik
    for t0, t1 in ((0, B[1] - .3), (B[8], B[10])): koy(fon, nrm(cn("0100", 5, t1 - t0), .16), t0, 1, .2, .5)
    koy(fon, nrm(cn("0150", 2, 24, "lowpass=f=480"), .13), B[1] - .2, 1, .4, .8); koy(fon, nrm(cn("1522", 2, 30, "lowpass=f=420"), .10), B[4], 1, .6, .8)
    kl_ = nrm(cn("0243", f="lowpass=f=300"), .34); t = B[1]
    while t < B[8]: koy(fon, kl_.copy(), t); t += .62 if B[3] < t < B[4] else .95
    mz = oku(D + "/../makine/ny_makine_teknik_fon.mp3", 0, 59, "highpass=f=90"); mz = np.concatenate([mz, mz])[:N]; koy(fon, nrm(mz, .12), 0, 1, 1., 1.5)
    # efektler
    wh = nrm(cn("1799"), .4); koy(fx, wh.copy(), .28); koy(fx, nrm(cn("2460"), .95), .60); koy(fx, nrm(kirp(cn("0597", 0, 2)), .95)[:int(.35 * SR)], .61)
    for i in (1, 2, 3, 4, 5, 6, 7, 8): koy(fx, wh.copy(), B[i] - .22, .55)
    koy(fx, nrm(cn("0105", 0, 1.2, "asetrate=26000,aresample=44100,lowpass=f=900"), .55), B[1] + .8)
    dm = kirp(cn("1384", 0, 1.2)); k = b.kz
    for i, t in ((1, k(1, "Tam")), (2, k(2, "yırtılır") - .3), (4, .4), (5, k(5, "sıvı"))): koy(fx, nrm(dm.copy(), .3), B[i] + t)
    bb = nrm(cn("0462", .5, 1.6), .32); koy(fx, bb.copy(), B[2] + k(2, "yırtılır") - .35); koy(fx, nrm(cn("1074", 1, 3), .16), B[5] + k(5, "histamin"), 1, .1, .5)
    el = nrm(cn("0134", 1, .5), .22); koy(fx, el.copy(), B[3] + k(3, "Önce") + .15, 1, .02, .2); koy(fx, el.copy(), B[3] + k(3, "Hemen"), .5, .1, .2)
    koy(fx, nrm(cn("3009", *TREN), .26), B[4] + k(4, "tren") - .1, 1, .2, .6)
    for j in range(5): koy(fx, nrm(cn("1113", 0, .5), .16), B[6] + k(6, "yutar") - 1.2 + j * .42)
    koy(fx, nrm(cn("0596", 0, 1.0), .4), B[9] + 1.2)
    # konuşma varken fonu kıs
    from scipy.ndimage import uniform_filter1d as uf, maximum_filter1d as mf
    e = np.abs(vox).max(1)[::100]; g = uf(mf((e > .02).astype(float), 130), 90); g = np.interp(np.arange(N), np.arange(len(g)) * 100, g)[:, None]; fon *= 1 - .45 * g; fx *= 1 - .25 * g
    y = np.tanh((vox + fon + fx) * 1.1); y = np.concatenate([y]); import wave
    w = wave.open(cik + ".ham.wav", "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y, -1, 1) * 32000).astype(np.int16).tobytes()); w.close()
    q = subprocess.run(["ffmpeg", "-i", cik + ".ham.wav", "-af", "ebur128=framelog=quiet", "-f", "null", "-"], capture_output=True, text=True).stderr; lu = float(q.split("I:")[-1].split("LUFS")[0])
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", cik + ".ham.wav", "-af", f"volume={-14 - lu:.2f}dB,alimiter=limit=0.84:attack=2:release=60:level=0", "-ar", "44100", cik], check=True); os.remove(cik + ".ham.wav")
    r = lambda q: 20 * np.log10(np.sqrt((q ** 2).mean()) + 1e-9); print("dB vox %.1f fon %.1f fx %.1f" % (r(vox), r(fon), r(fx)), "süre", b.TOPLAM)
