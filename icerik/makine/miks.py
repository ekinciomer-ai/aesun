"""miks.py <nokta.json> <anlatim.wav> <muzik.mp3> <cikti.wav> : olaylara bağlı efekt (kodla üretilmiş) + müzik + anlatım, -14 LUFS"""
import sys, json, subprocess, numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile
J = json.load(open(sys.argv[1])); K = J['K']; D = J['D']; FPS = J['fps']; SR = 48000; T = np.concatenate([[0], np.cumsum(D)]); N = int(T[-1] * SR); R = np.random.default_rng(3); fx = np.zeros((N, 2))
def bant(x, a, b): return sosfilt(butter(2, [a, b], 'band', fs=SR, output='sos'), x)
def ekle(s, t, g, pan=0.):
    i = int(t * SR); 
    if i < 0: s = s[-i:]; i = 0
    s = s[:max(0, N - i)]; fx[i:i + len(s), 0] += s * g * (1 - max(0, pan)); fx[i:i + len(s), 1] += s * g * (1 + min(0, pan))
def tt(d): return np.arange(int(d * SR)) / SR
def metal(fr, d=.5, dk=9): t = tt(d); return sum(np.sin(2 * np.pi * f * t + R.random() * 6) * np.exp(-t * dk * (1 + j * .5)) / (1 + j) for j, f in enumerate(fr)) * np.minimum(1, t / .001) + bant(R.normal(0, 1, len(t)), 2000, 9000) * np.exp(-t * 90) * .5
def hus(d=.5, a=300, b=3500): t = tt(d); n = R.normal(0, 1, len(t)); e = np.sin(np.pi * t / d) ** 2; return (bant(n, a, b * .4) * (1 - t / d) + bant(n, a * 3, b * 2) * t / d) * e
def vur(f=52, d=1.2): t = tt(d); return np.tanh(2.2 * np.sin(2 * np.pi * (f * t + 5 * (1 - np.exp(-t * 28)))) * np.exp(-t * 4.5)) + bant(R.normal(0, 1, len(t)), 80, 1400) * np.exp(-t * 14) * .8
def bip(f, d=.05): t = tt(d); return np.sin(2 * np.pi * f * t) * np.exp(-t * 60)
def tik(): return metal([1900, 2870, 4310], .12, 40)
# pompa
p = np.array([k['p'] for k in K]); bol = np.array([k['i'] for k in K]); dp = np.diff(p, prepend=p[0]); dp[np.diff(bol, prepend=0) != 0] = 0; dp[(bol == 2) | (bol == 3) | (bol == 12)] = 0
hv = {0: .8, 1: .8, 4: 1, 5: 1, 6: .7, 7: .55, 8: .7, 9: .7}; ag = np.array([hv.get(b, 0) for b in bol]); x = np.arange(N) / SR * FPS
inis = np.interp(x, np.arange(len(p)), np.maximum(0, -dp) * ag); cik = np.interp(x, np.arange(len(p)), np.maximum(0, dp) * ag); n = R.normal(0, 1, N)
yg = bant(n, 180, 900) * inis * 5 + bant(n, 700, 2600) * cik * 2.2; yg *= 1 + .5 * np.sin(np.cumsum(np.interp(x, np.arange(len(p)), np.abs(dp))) * .02); fx[:, 0] += yg * .8; fx[:, 1] += yg
s = np.sign(np.where(np.abs(dp) > 1e-4, dp, 0)); son = 0; ts = -1
for f in range(len(s)):
    if s[f] and s[f] != son:
        if f / FPS - ts > .18: ekle(metal([420, 1130, 1780, 2950], .3, 16), f / FPS, .11 * hv.get(bol[f], 0), .2); ekle(tik(), f / FPS + .03, .10 * hv.get(bol[f], 0), .2); ts = f / FPS
        son = s[f]
for i in range(1, len(D)):
    if i != 3: ekle(hus(.45), T[i] - .24, .22)
ekle(vur(48, 1.3), .0, .5); ekle(hus(.9, 150, 2000), 0, .25)
def ascii_(t, d, g=.10):
    z = 0
    while z < d: ekle(bip(R.choice([1400, 1870, 2350, 3100, 4200]), .035), t + z, g * R.uniform(.4, 1), R.uniform(-.7, .7)); z += R.uniform(.018, .045)
    q = tt(d); ekle(np.sin(2 * np.pi * np.cumsum(500 + 1500 * q / d) / SR) * np.sin(np.pi * q / d) * .5, t, g * .5)
h = T[2] + D[2] / 2; ascii_(h - .75, 1.4); ascii_(T[4] - .32, .7); ascii_(T[13] - .55, .5)
ekle(hus(.9, 200, 2800), h + .1, .4)
for j, z in enumerate((.25, .36, .5, .62, .78, .95)): ekle(metal([900 + 170 * j, 2210 + 90 * j, 3470], .6, 8), h + z, .07, (-1) ** j * .4)
for z in (.35, 1.45, 2.55, 3.6): ekle(bip(1250, .09), T[3] + z, .16); ekle(tik(), T[3] + z, .05)
q = tt(D[6] * .45); ekle(np.sin(2 * np.pi * np.cumsum(120 + 620 * (q / q[-1]) ** 2) / SR) * (q / q[-1]) ** 1.5 * np.minimum(1, (q[-1] - q) / .05), T[6], .10); ekle(vur(60, .8), T[6] + D[6] * .43, .35)
for j in range(9): ekle(bip(620 * 2 ** (j / 12), .12), T[7] + 1.5 + .035 + j * .1, .16)
ekle(vur(64, .7), T[7] + D[7] * .66, .28); ekle(vur(64, .8), T[8] + D[8] * .58, .35)
for z in np.arange(0, D[10] * .3, .11): ekle(tik(), T[10] + D[10] * .1 + z, .10, -.4)
q = tt(D[10] * .72); ekle(bant(R.normal(0, 1, len(q)), 200, 1100) * (.6 + .4 * np.sin(2 * np.pi * 7 * q + 3 * np.sin(q * 5))) * np.minimum(1, q / .3) * np.minimum(1, (q[-1] - q) / .4), T[10] + D[10] * .28, .22)
q = tt(D[11] * .13); ekle(bant(R.normal(0, 1, len(q)), 3000, 11000) * (q / q[-1]) ** 2, T[11] + D[11] * .115, .30)
c = T[11] + D[11] * .245; ekle(vur(38, 2.), c, 1.); ekle(metal([210, 480, 910, 1630], 1.6, 3.2), c, .30)
ekle(hus(.6), T[11] + D[11] * .5, .3); ekle(metal([330, 870, 1500, 2600], .9, 6), T[11] + D[11] * .68, .30, -.5); ekle(metal([350, 910, 1560, 2700], .9, 6), T[11] + D[11] * .70, .28, .5)
ekle(hus(1.2, 200, 2500), T[12] + .05, .3); [ekle(metal([700 + 90 * j, 1900], .4, 12), T[12] + .5 + .22 * j, .08, (-1) ** j * .4) for j in range(6)]; ekle(vur(55, .8), T[12] + D[12] * .6, .3)
# --- çizim stillerinin sesleri ---
def cizik(d): q = tt(d); return bant(R.normal(0, 1, len(q)), 2200, 7000) * (np.sin(2 * np.pi * 7 * q) ** 2 * .8 + .2) * np.sin(np.pi * q / d)
ekle(cizik(.6), T[3] + .95, .22, -.3); ekle(hus(.6, 200, 1600), T[4] + 1., .20); ekle(cizik(.5), T[8] + .35, .30, .3); ekle(cizik(.35), T[8] + 1., .18, -.3)
q = tt(D[5] - 1.6); ekle((np.sign(np.sin(2 * np.pi * 100 * q)) * .4 + np.sin(2 * np.pi * 200 * q)) * np.minimum(1, q / .05) * np.minimum(1, (q[-1] - q) / .4) * np.where((q < .5) & (np.sin(2 * np.pi * 17 * q) < 0), .1, 1), T[5] + .95, .030)
ascii_(T[6] + .1, .5, .07)
for j, z in enumerate((0, .07, .14, .21, .28, .35)): ekle(np.sign(bip(523 * 2 ** ((0, 4, 7, 12, 16, 19)[j] / 12), .09)) * np.exp(-tt(.09) * 30), T[7] + .95 + z, .05)
for z in np.arange(0, D[9] * .5, 1 / 12): ekle(tik(), T[9] + z, .035)
ekle(hus(.6, 400, 3000), T[10] + D[10] * .3, .2)
for j in range(12): ekle(tik(), T[12] + j * 4 / 24, .16, (-1) ** j * .5); ekle(bip(440 * 2 ** (j / 12), .08), T[12] + j * 4 / 24, .12)
q = tt(1.9); ekle(np.sin(2 * np.pi * np.cumsum(330 + 330 * q / 1.9 + 25 * np.sin(2 * np.pi * 6 * q)) / SR) * np.sin(np.pi * q / 1.9) ** .5, T[12] + 1.55, .05); ekle(metal([1318, 1975, 2637], 1.2, 4), T[12] + 3.45, .12)
ir = R.normal(0, 1, (int(.5 * SR), 2)) * np.exp(-np.arange(int(.5 * SR)) / SR * 11)[:, None]; ir /= np.sqrt((ir ** 2).sum(0)); fx = fx + .22 * np.stack([fftconvolve(fx[:, j], ir[:, j])[:N] for j in (0, 1)], 1)
fx = np.tanh(fx * 1.1) * .8
an = wavfile.read(sys.argv[2])[1].astype(float) / 32768; an = np.pad(an, (0, max(0, N - len(an))))[:N]; an *= 10 ** (-17 / 20) / np.sqrt(np.mean(an[np.abs(an) > .01] ** 2))
mz = np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', sys.argv[3], '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).reshape(-1, 2).astype(float)
on = np.where(np.abs(mz).max(1) > .02)[0]; mz = mz[on[0]:on[-1]]
# şarkıyı kendi içinde vuruşa uygun geri sararak uzat; bitiş vuruşu videonun sonuna denk gelsin
def uzat(m, hedef):
    e_ = np.abs(m).mean(1); k = SR // 200; e_ = e_[:len(e_) // k * k].reshape(-1, k).mean(1); e_ = np.maximum(0, np.diff(e_)); P0 = 30.
    ist = hedef - len(m) / SR; en = (-1, 0, 0)
    for bas_ in np.arange(20, 33, .25):
        a = e_[int((bas_ - 3) * 200):int((bas_ + 3) * 200)]
        for z in np.arange(max(2., ist - .9), ist + 1.1, .005):
            q = int((bas_ - z - 3) * 200)
            if q < 0: continue
            b = e_[q:q + len(a)]; r = np.corrcoef(a, b)[0, 1]
            if r > en[0]: en = (r, bas_, z)
    r, b_, z = en; b_ = b_ - .02; c0 = int(b_ * SR); c1 = c0 - int(z * SR); g = int(.04 * SR); w = np.linspace(0, 1, g)[:, None]
    print('müzik eklemi', en); return np.concatenate([m[:c0], m[c0:c0 + g] * (1 - w) + m[c1:c1 + g] * w, m[c1 + g:]])
while N / SR - len(mz) / SR > 2: mz = uzat(mz, min(N / SR, len(mz) / SR + 14))
mz = np.pad(mz, ((0, max(0, N - len(mz))), (0, 0)))
mz = mz[:N] / np.sqrt(np.mean(mz ** 2)) * 10 ** (-21 / 20); mz[-int(1.2 * SR):] *= np.linspace(1, 0, int(1.2 * SR))[:, None]
e = np.convolve(np.abs(an), np.ones(4800) / 4800, 'same'); d = np.clip(e / .03, 0, 1); d = np.convolve(d, np.ones(9600) / 9600, 'same')
o = an[:, None] + mz * (1 - .52 * d)[:, None] + fx * (.95 - .45 * d)[:, None]
wavfile.write('/tmp/_m.wav', SR, (np.clip(o / max(1, np.abs(o).max() / .97), -1, 1) * 32767).astype(np.int16))
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', '/tmp/_m.wav', '-af', 'loudnorm=I=-14:TP=-1.2:LRA=9,apad=pad_dur=4', '-ar', str(SR), '-t', f'{T[-1]:.4f}', sys.argv[4]], check=True); print('miks', T[-1])
