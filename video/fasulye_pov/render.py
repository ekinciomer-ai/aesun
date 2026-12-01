#!/usr/bin/env python3
"""Fasulye POV kurgu: görsel + ses -> dikey Shorts.
Dave yöntemi: görsel başına yavaş yakınlaşma/kaydırma, darbe anında sarsıntı, kelime vurgulu altyazı, kodla üretilmiş ortam sesi ve efekt."""
import json, subprocess, sys, re, math, random, wave, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

D = sys.argv[1]; OUT = sys.argv[2]
W, H, FPS = 1080, 1920, 30
J = json.load(open(os.path.join(D, "plan.json"), encoding="utf-8"))
FONT = ImageFont.truetype("/usr/share/fonts/truetype/google-fonts/ofl/firasans/FiraSans-Black.ttf", 84)
random.seed(7)

# ---------- ses: konuşma aralıkları ----------
ses = os.path.join(D, "ses.wav")
dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", ses]).decode())
log = subprocess.run(["ffmpeg", "-i", ses, "-af", "silencedetect=noise=-32dB:d=0.16", "-f", "null", "-"], capture_output=True, text=True).stderr
ss = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]; se = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
sil = list(zip(ss, se + [dur] * (len(ss) - len(se))))
konus = []; t = 0.0
for a, b in sil:
    if a - t > 0.05: konus.append((t, a))
    t = b
if dur - t > 0.05: konus.append((t, dur))
top = sum(b - a for a, b in konus)
def gercek(x):  # konuşma-zamanı -> gerçek zaman
    for a, b in konus:
        if x <= b - a: return a + x
        x -= b - a
    return dur

# ---------- kelimeler: konuşma süresine harf ağırlığıyla dağıtılır ----------
satirlar = J["satirlar"]; kel = []
for si, s in enumerate(satirlar):
    for w in s["metin"].split(): kel.append({"w": w, "s": si, "g": (len(re.sub(r"\W", "", w)) * (3.0 if re.search(r"\d", w) else 1)) + 1.2 + (1.5 if re.search(r"[.,?!…]$", w) else 0)})
gt = sum(k["g"] for k in kel); x = 0.0
for k in kel:
    k["a"] = gercek(x * top / gt); x += k["g"]; k["b"] = gercek(x * top / gt - 1e-4)
# satır başları -> sahne sınırları
sahne = []
for si, s in enumerate(satirlar):
    ks = [k for k in kel if k["s"] == si]; a, b = ks[0]["a"], ks[-1]["b"]
    n = len(s["gorsel"])
    for i, g in enumerate(s["gorsel"]): sahne.append({"ad": g, "a": a + (b - a) * i / n})
sahne[0]["a"] = 0.0
for i, sh in enumerate(sahne): sh["b"] = sahne[i + 1]["a"] if i + 1 < len(sahne) else dur + 0.8
SON = dur + 0.8
# altyazı grupları: 2-3 kelime, satır sonunda kırılır
gr = []; cur = []
for k in kel:
    cur.append(k)
    if len(cur) >= 3 or re.search(r"[.,?!…]$", k["w"]) or (len(cur) == 2 and len(cur[0]["w"]) + len(k["w"]) > 14):
        gr.append(cur); cur = []
if cur: gr.append(cur)

# ---------- görseller ----------
cache = {}
def yukle(ad):
    if ad not in cache:
        im = Image.open(os.path.join(D, ad + ".png")).convert("RGB")
        s = max(W * 1.25 / im.width, H * 1.25 / im.height); im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
        cache[ad] = im
    return cache[ad]
HAREKET = J["hareket"]  # ad -> {"z": [z0,z1], "p": [dx0,dy0,dx1,dy1], "sars": güç}
def ease(u): return u * u * (3 - 2 * u)
def kare(ad, u, tl):
    im = yukle(ad); h = HAREKET.get(ad, {}); z0, z1 = h.get("z", [1.0, 1.08]); p = h.get("p", [0, 0, 0, 0])
    e = ease(u); z = z0 + (z1 - z0) * e
    cw, ch = W / z * (im.width / (W * 1.25)), H / z * (im.height / (H * 1.25))
    cx = im.width / 2 + (p[0] + (p[2] - p[0]) * e) * im.width; cy = im.height / 2 + (p[1] + (p[3] - p[1]) * e) * im.height
    sg = h.get("sars", 0)
    if sg:
        dec = math.exp(-tl * 2.2) * sg; cx += (random.random() - .5) * 2 * dec * im.width * .02; cy += (random.random() - .5) * 2 * dec * im.height * .02
    cx = min(max(cx, cw / 2), im.width - cw / 2); cy = min(max(cy, ch / 2), im.height - ch / 2)
    box = (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2)
    return im.transform((W, H), Image.EXTENT, box, Image.BICUBIC)
# vinyet
yy, xx = np.mgrid[0:H, 0:W]; r = np.sqrt(((xx - W / 2) / (W * .62)) ** 2 + ((yy - H / 2) / (H * .62)) ** 2)
VIN = np.clip(1 - (r - .55) * .55, .62, 1)[..., None].astype(np.float32)

def altyazi(img, t):
    g = next((g for g in gr if g[0]["a"] - 0.05 <= t <= g[-1]["b"] + 0.12), None)
    if not g: return
    d = ImageDraw.Draw(img); kel_ = [k["w"].upper().rstrip(".,") for k in g]
    bos = d.textlength(" ", font=FONT); ws = [d.textlength(w, font=FONT) for w in kel_]
    tw = sum(ws) + bos * (len(ws) - 1); x = (W - tw) / 2; y = int(H * .70)
    gi = min(1, (t - g[0]["a"]) / 0.12); y += int((1 - gi) * 18)
    for w, k, ww in zip(kel_, g, ws):
        aktif = k["a"] <= t <= k["b"] + 0.05
        d.text((x, y), w, font=FONT, fill=(255, 214, 40) if aktif else (255, 255, 255), stroke_width=9, stroke_fill=(10, 10, 14))
        x += ww + bos

# ---------- kareleri yaz ----------
ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                       "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", os.path.join(D, "_v.mp4")], stdin=subprocess.PIPE)
N = int(SON * FPS); flas = {sh["ad"] for sh in sahne if HAREKET.get(sh["ad"], {}).get("flas")}
for f in range(N):
    t = f / FPS; sh = next(s for s in sahne if s["a"] <= t < s["b"] or s is sahne[-1])
    u = (t - sh["a"]) / max(.1, sh["b"] - sh["a"]); img = kare(sh["ad"], min(1, u), t - sh["a"])
    a = np.asarray(img, dtype=np.float32) * VIN
    if sh["ad"] in flas and t - sh["a"] < .18: a = a + (255 - a) * (1 - (t - sh["a"]) / .18) * .85
    if t < .35: a *= t / .35
    if t > SON - .5: a *= max(0, (SON - t) / .5)
    a += np.random.normal(0, 3.2, (H // 4, W // 4, 1)).repeat(4, 0).repeat(4, 1)  # hafif gren
    img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); altyazi(img, t)
    ff.stdin.write(img.tobytes())
ff.stdin.close(); ff.wait()

# ---------- ses: anlatım + kodla üretilmiş ortam/efekt ----------
SR = 48000; n = int(SON * SR); tt = np.arange(n) / SR; rng = np.random.default_rng(3)
def lp(x, k):  # basit alçak geçiren
    k = max(1, int(k)); c = np.cumsum(np.insert(x, 0, 0)); return (c[k:] - c[:-k]) / k
deniz = lp(rng.normal(0, 1, n + 2400), 2400)[:n]; deniz = deniz / np.abs(deniz).max() * (0.5 + 0.5 * np.sin(2 * np.pi * tt / 7.5) ** 2)
drone = sum(np.sin(2 * np.pi * f0 * tt + ph) * a0 for f0, a0, ph in [(55, .5, 0), (82.4, .3, 1), (110, .18, 2), (164.8, .08, .5)])
drone *= 0.6 + 0.4 * np.sin(2 * np.pi * tt / 11) ** 2
mix = deniz * 0.10 + drone * 0.07
def ekle(t0, sig, g):
    i = int(t0 * SR); j = min(n, i + len(sig)); mix[i:j] += sig[: j - i] * g
for sh in sahne[1:]:  # geçiş vuşu
    L = int(.35 * SR); w = lp(rng.normal(0, 1, L + 40), 40)[:L] * np.hanning(L); ekle(max(0, sh["a"] - .12), w / np.abs(w).max(), .10)
for ad, g in J.get("patlama", {}).items():
    s0 = next(s for s in sahne if s["ad"] == ad)["a"]; L = int(2.2 * SR); e = np.exp(-np.arange(L) / SR * 2.4)
    b = lp(rng.normal(0, 1, L + 300), 300)[:L] * e + np.sin(2 * np.pi * 42 * np.arange(L) / SR) * e * .6; ekle(s0, b / np.abs(b).max(), g)
for ad in J.get("su", []):
    s0 = next(s for s in sahne if s["ad"] == ad)["a"] + .6; L = int(.7 * SR); e = np.exp(-np.arange(L) / SR * 6)
    b = lp(rng.normal(0, 1, L + 12), 12)[:L] * e; ekle(s0, b / np.abs(b).max(), .22)
# anlatım sırasında ortam sesini düşür (ducking)
v = np.zeros(n)
for a, b in konus: v[int(a * SR):int(b * SR)] = 1
v = lp(np.concatenate([v, np.zeros(9600)]), 9600)[:n]; mix *= 1 - 0.45 * v
mix[: int(.3 * SR)] *= np.linspace(0, 1, int(.3 * SR)); mix[-int(.6 * SR):] *= np.linspace(1, 0, int(.6 * SR))
w = wave.open(os.path.join(D, "_fon.wav"), "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((np.clip(mix, -1, 1) * 32767 * .9).astype(np.int16).tobytes()); w.close()
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(D, "_v.mp4"), "-i", ses, "-i", os.path.join(D, "_fon.wav"),
                "-filter_complex", "[1:a]aresample=48000,highpass=f=70,acompressor=threshold=-18dB:ratio=3:attack=5:release=120,volume=1.6[v];[2:a]volume=1.0[f];[v][f]amix=inputs=2:normalize=0,alimiter=limit=0.95,loudnorm=I=-14:TP=-1.2:LRA=9[a]",
                "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", OUT], check=True)
json.dump({"sure": SON, "sahne": [{k: (round(v, 2) if isinstance(v, float) else v) for k, v in s.items()} for s in sahne]}, open(os.path.join(D, "_zaman.json"), "w"), ensure_ascii=False, indent=1)
print("tamam", OUT, round(SON, 1), "sn")
