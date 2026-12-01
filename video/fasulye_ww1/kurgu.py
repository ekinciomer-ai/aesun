#!/usr/bin/env python3
"""Fasulye WW1 yatay kurgu: kodla sahneler + parça süreli ses + kelime vurgulu altyazı + kodla fon/efekt.
Kullanım: python3 kurgu.py P01 P05 cikti.mp4  (P01..P05 arası parçalar)"""
import json, sys, subprocess, math, wave, re
import numpy as np, cairo
import sahne as S

W, H, FPS = 1920, 1080, 30
ARA = 0.6
ilk, son, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
M = json.load(open("/home/claude/aesun/sunucu/fasulye_ww1_metin.json", encoding="utf-8"))["parcalar"]
SURE = json.load(open("in/sure.json"))
ids = [p["id"] for p in M]; i0, i1 = ids.index(ilk), ids.index(son)
# parçaların tam sesteki başlangıçları
bas = {}; t = 0.0
for p in M:
    bas[p["id"]] = t; t += (SURE.get(p["id"]) or 0) + ARA
secim = M[i0:i1 + 1]
T0 = bas[ilk]; TOPLAM = bas[son] + SURE[son] + 1.2 - T0

# zaman çizelgesi: sahneler + kelimeler
cekim = []; kel = []
for p in secim:
    a = bas[p["id"]] - T0; d = SURE[p["id"]] + ARA
    fs = S.PLAN.get(p["id"], [S.s_karanlik_harita]); n = len(fs)
    for j, f in enumerate(fs): cekim.append((a + d * j / n, a + d * (j + 1) / n, f))
    ws = p["metin"].split(); g = [len(re.sub(r"\W", "", w)) + 1.2 + (1.5 if re.search(r"[.,?!:;…]$", w) else 0) for w in ws]
    tg = sum(g); x = 0
    for w, gg in zip(ws, g):
        kel.append((a + SURE[p["id"]] * x / tg, a + SURE[p["id"]] * (x + gg) / tg, w)); x += gg
cekim[-1] = (cekim[-1][0], TOPLAM, cekim[-1][2])
gr = []; cur = []
for k in kel:
    cur.append(k)
    if len(cur) >= 4 or re.search(r"[.,?!:;…]$", k[2]): gr.append(cur); cur = []
if cur: gr.append(cur)

def altyazi(c, t):
    g = next((g for g in gr if g[0][0] - 0.05 <= t <= g[-1][1] + 0.15), None)
    if not g: return
    c.select_font_face("Fira Sans", 0, 1); c.set_font_size(58)
    ws = [w.upper().rstrip(".,:;") for _, _, w in g]; bos = c.text_extents("a a").width - c.text_extents("aa").width
    gen = [c.text_extents(w).x_advance for w in ws]; tw = sum(gen) + bos * (len(ws) - 1)
    x = (W - tw) / 2; y = H - 90
    for (a, b, _), w, gw in zip(g, ws, gen):
        c.move_to(x, y); c.text_path(w)
        c.set_source_rgb(0.05, 0.04, 0.04); c.set_line_width(10); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
        c.set_source_rgb(1, 0.84, 0.16) if a <= t <= b + 0.05 else c.set_source_rgb(1, 1, 1); c.fill()
        x += gw + bos

ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                       "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "_v.mp4"], stdin=subprocess.PIPE)
for f in range(int(TOPLAM * FPS)):
    t = f / FPS; a, b, fn = next(x for x in cekim if x[0] <= t < x[1] or x is cekim[-1])
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    u = (t - a) / max(.1, b - a); z = 1.0 + 0.05 * u   # yavaş itme
    c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2); fn(c, t - a, b - a); c.restore()
    if t - a < 0.12 and a > 0: c.set_source_rgba(0, 0, 0, 0.6 * (1 - (t - a) / 0.12)); c.paint()
    if t < 0.4: c.set_source_rgba(0, 0, 0, 1 - t / .4); c.paint()
    if t > TOPLAM - 0.8: c.set_source_rgba(0, 0, 0, min(1, (t - TOPLAM + .8) / .8)); c.paint()
    altyazi(c, t)
    ff.stdin.write(bytes(s.get_data()))
ff.stdin.close(); ff.wait()

# ses: tam sesten kesit + kodla fon
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(T0), "-t", str(TOPLAM), "-i", "in/ses.ogg", "-ac", "1", "-ar", "48000", "_anlatim.wav"], check=True)
SR = 48000; n = int(TOPLAM * SR); tt = np.arange(n) / SR; rng = np.random.default_rng(5)
def lp(x, k): k = max(1, int(k)); cs = np.cumsum(np.insert(x, 0, 0)); return (cs[k:] - cs[:-k]) / k
drone = sum(np.sin(2 * np.pi * f0 * tt + ph) * a0 for f0, a0, ph in [(55, .5, 0), (82.4, .3, 1), (110, .15, 2), (146.8, .08, .4)])
drone *= 0.55 + 0.45 * np.sin(2 * np.pi * tt / 13) ** 2
trampet = np.zeros(n)
for k in np.arange(0, TOPLAM, 60 / 84 * 2):
    i = int(k * SR); L = int(.12 * SR); e = np.exp(-np.arange(L) / SR * 40)
    trampet[i:i + L] += (rng.normal(0, 1, L) * e)[: max(0, min(L, n - i))]
mix = drone * 0.06 + lp(np.concatenate([trampet, np.zeros(6)]), 6)[:n] * 0.05
def ekle(t0, sig, g):
    i = int(t0 * SR); j = min(n, i + len(sig)); mix[i:j] += sig[: j - i] * g
for a, b, fn in cekim[1:]:
    L = int(.35 * SR); w = lp(rng.normal(0, 1, L + 40), 40)[:L] * np.hanning(L); ekle(max(0, a - .12), w / np.abs(w).max(), .08)
for a, b, fn in cekim:
    if fn in (S.s_bomba,): L = int(1.8 * SR); e = np.exp(-np.arange(L) / SR * 2.5); x = lp(rng.normal(0, 1, L + 300), 300)[:L] * e; ekle(a + .8, x / np.abs(x).max(), .55)
    if fn in (S.s_flas,):
        for off in (.4, .75): L = int(.5 * SR); e = np.exp(-np.arange(L) / SR * 12); x = rng.normal(0, 1, L) * e; ekle(a + off, x / np.abs(x).max(), .45)
w = wave.open("_fon.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "_v.mp4", "-i", "_anlatim.wav", "-i", "_fon.wav", "-filter_complex",
                "[1:a]highpass=f=70,acompressor=threshold=-18dB:ratio=3:attack=5:release=120,volume=1.5,asplit=2[v][vs];[2:a]volume=1.0[f];[f][vs]sidechaincompress=threshold=0.05:ratio=6:release=300[fd];[v][fd]amix=inputs=2:normalize=0,alimiter=limit=0.95,loudnorm=I=-14:TP=-1.5:LRA=9[a]",
                "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", OUT], check=True)
print("tamam", OUT, round(TOPLAM, 1), "sn")
