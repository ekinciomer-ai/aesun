"""Tek Anahtar — Bölüm 0 (soğuk açılış) hareketli kurgu.
Kullanım: python3 b0_kurgu.py <genislik> <cikti.mp4>   (854 → 480p önizleme, 1920 → 1080p)"""
import sys, subprocess, json, math, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
from scipy.io import wavfile

W = int(sys.argv[1]); H = W * 9 // 16; S = W / 1920; FPS = 30
OUT = sys.argv[2]
G = "g/"; SES = "/home/claude/aesun/sunucu/tts_kuyruk/cikti/TA_ACILIS_01__"
FB = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
FM = "/usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf"
def F(sz, b=True): return ImageFont.truetype(FB if b else FM, max(8, int(sz * S)))
SR = 44100

# ---------- ses parçaları ve zaman çizelgesi ----------
def dur(a):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", SES + a + ".mp3"],
                                capture_output=True, text=True).stdout)
plan = [("A01", 1.6), ("A02", None, .8), ("A03", None, .5), ("T01", None, 1.6), ("A04", None, .6),
        ("A05", None, .9), ("G01", None, 1.1), ("A06", None, .7)]
zam = {}; t = 0
for p in plan:
    a = p[0]; s = p[1] if p[1] is not None else t + p[2]
    zam[a] = (s, s + dur(a)); t = zam[a][1]
END = zam["A06"][1] + 4.2
print(json.dumps({k: [round(x, 2) for x in v] for k, v in zam.items()}), "son", round(END, 2))

# ---------- görseller ----------
def load(n): return Image.open(G + n + ".jpg").convert("RGB")
img1 = load("01_b0_cay_bahcesi")
img2 = load("02_b0_kanit_posetinde_anahtar")
d2 = ImageDraw.Draw(img2)  # etiketteki silik karalamanın üstüne "KANIT #1"
lx0, ly0, lx1, ly1 = 588, 497, 808, 537
d2.rounded_rectangle((lx0, ly0, lx1, ly1), 4, fill=(236, 233, 226))
f_ = ImageFont.truetype(FB, 24); tw = d2.textlength("KANIT #1", font=f_)
d2.text(((lx0 + lx1 - tw) / 2, ly0 + 4), "KANIT #1", font=f_, fill=(150, 30, 30))
img3 = load("03_b0_apartman_koridoru")
img5 = load("04_b0_gulsum_mezarda")

# şüpheli panosu (kodla çizilen mantar pano + 4 polaroid)
def pano_bg():
    rng = np.random.default_rng(3)
    n = rng.normal(0, 1, (900 // 3, 1600 // 3)); n = np.kron(n, np.ones((3, 3)))
    base = np.stack([88 + n * 10, 62 + n * 8, 40 + n * 6], 2).clip(0, 255).astype(np.uint8)
    im = Image.fromarray(base).filter(ImageFilter.GaussianBlur(0.8))
    vg = Image.new("L", im.size, 0); ImageDraw.Draw(vg).ellipse((-300, -250, 1900, 1150), fill=255)
    vg = vg.filter(ImageFilter.GaussianBlur(160))
    return Image.composite(im, Image.new("RGB", im.size, (12, 8, 5)), vg)
PANO = pano_bg()
kartlar = [("12_kart_tuncay_27", (260, 60, 560, 420), "KOCA", "Tuncay"),
           ("10_kart_saniye_56", (270, 90, 570, 450), "KAYINVALİDE", "Saniye"),
           ("13_kart_erdal_24", (250, 50, 550, 410), "KAYINBİRADER", "Erdal"),
           ("14_kart_kenan_28", (170, 80, 470, 440), "ARKADAŞ", "Kenan")]
pol_pos = [(250, 230, -4), (560, 190, 3), (870, 240, -2), (1180, 200, 4)]  # 1600x900 pano düzleminde
def polaroid(i):
    n, box, rol, ad = kartlar[i]
    ph = load(n).crop(box).resize((240, 288))
    ph = ImageEnhance.Contrast(ph).enhance(1.05)
    card = Image.new("RGB", (270, 380), (238, 234, 224)); card.paste(ph, (15, 15))
    d = ImageDraw.Draw(card); f1 = ImageFont.truetype(FB, 26); f2 = ImageFont.truetype(FM, 20)
    w1 = d.textlength(rol, font=f1); d.text(((270 - w1) / 2, 310), rol, font=f1, fill=(40, 30, 25))
    w2 = d.textlength(ad, font=f2); d.text(((270 - w2) / 2, 344), ad, font=f2, fill=(110, 90, 80))
    return card.convert("RGBA").rotate(pol_pos[i][2], expand=True, resample=Image.BICUBIC)
POLS = [polaroid(i) for i in range(4)]

# ---------- yardımcılar ----------
def ease(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)
def lerp(a, b, u): return a + (b - a) * u
def cam(im, cx, cy, z):
    """im üstünde merkez (cx,cy oran) ve zoom z ile 16:9 kare kes, W×H'ye ölçekle."""
    iw, ih = im.size; cw = iw / z; ch = cw * 9 / 16
    if ch > ih / z * 1.0001: ch = ih / z; cw = ch * 16 / 9
    x = min(max(cx * iw - cw / 2, 0), iw - cw); y = min(max(cy * ih - ch / 2, 0), ih - ch)
    return im.resize((W, H), Image.BILINEAR, box=(x, y, x + cw, y + ch))

RAIN = np.random.default_rng(5).random((140, 3))
def rain(fr, t, a=70):
    d = ImageDraw.Draw(fr, "RGBA")
    for x0, y0, sp in RAIN:
        y = ((y0 + t * (0.9 + sp)) % 1.1 - .05) * H; x = (x0 + y / H * 0.05) * W
        d.line((x, y, x - 4 * S, y + 34 * S), fill=(200, 210, 225, a), width=max(1, int(1.5 * S)))

GRAIN = [Image.fromarray(np.random.default_rng(i).integers(0, 255, (H // 2, W // 2), dtype=np.uint8)).resize((W, H)) for i in range(6)]
VIG = Image.new("L", (W, H), 0); ImageDraw.Draw(VIG).ellipse((-W * .2, -H * .3, W * 1.2, H * 1.3), fill=255)
VIG = VIG.filter(ImageFilter.GaussianBlur(W // 8))
BLACK = Image.new("RGB", (W, H), 0)
def finish(fr, k):
    fr = Image.composite(fr, Image.blend(fr, BLACK, .55), VIG)
    g = GRAIN[k % 6].convert("RGB")
    return Image.blend(fr, g, .045)

TICKER = "  SON DAKİKA  •  Sisli Dere'de çay bahçesinin tel çitinde genç bir kadın ölü bulundu  •  Evin tek anahtarı vardı, ikinci anahtar ölünün ayağından çıktı  •  Dört şüpheli, yirmi yıl, beş mahkeme kararı  •"
FT = F(26, False); TW = ImageDraw.Draw(BLACK.copy()).textlength(TICKER, font=FT)
def overlay(fr, t):
    d = ImageDraw.Draw(fr, "RGBA")
    # sol üst rozet
    if t > 2.2:
        a = int(255 * ease((t - 2.2) / .5))
        d.rounded_rectangle((28 * S, 24 * S, 330 * S, 62 * S), 6 * S, fill=(170, 20, 25, int(a * .92)))
        d.text((42 * S, 28 * S), "ÖZEL DOSYA", font=F(24), fill=(255, 255, 255, a))
        d.text((196 * S, 33 * S), "gerçek karardan", font=F(17, False), fill=(255, 225, 225, a))
    # alt kayan bant
    if t > 1.0:
        u = ease((t - 1.0) / .6); y0 = H - lerp(0, 56 * S, u)
        d.rectangle((0, y0, W, y0 + 56 * S), fill=(18, 18, 20, 235))
        d.rectangle((0, y0, 210 * S, y0 + 56 * S), fill=(200, 25, 30, 255))
        d.text((22 * S, y0 + 10 * S), "SON DAKİKA", font=F(26), fill=(255, 255, 255))
        off = (t * 120 * S) % TW
        for k in range(3):
            x = 225 * S - off + k * TW
            if x < W: d.text((x, y0 + 12 * S), TICKER, font=FT, fill=(235, 235, 235))
        d.rectangle((0, y0, 214 * S, y0 + 56 * S), fill=(200, 25, 30, 255))
        d.text((22 * S, y0 + 10 * S), "SON DAKİKA", font=F(26), fill=(255, 255, 255))

def jenerik(fr, t):  # 0–2.2 sn: kırmızı ışık süpürmesi + ÖZEL DOSYA
    if t > 2.4: return fr
    d = ImageDraw.Draw(fr, "RGBA")
    a = 1 - ease((t - 1.7) / .7)
    d.rectangle((0, 0, W, H), fill=(0, 0, 0, int(150 * a)))
    sx = lerp(-W * .4, W * 1.2, ease(t / 1.2))
    d.polygon([(sx, 0), (sx + 160 * S, 0), (sx + 40 * S, H), (sx - 120 * S, H)], fill=(220, 30, 35, int(120 * a)))
    f1 = F(96); txt = "ÖZEL DOSYA"; tw = d.textlength(txt, font=f1)
    sc = ease(t / .4)
    d.text(((W - tw) / 2, H * .38), txt, font=f1, fill=(255, 255, 255, int(255 * a * sc)))
    f2 = F(30, False); t2 = "TEK ANAHTAR"; w2 = d.textlength(t2, font=f2)
    d.text(((W - w2) / 2, H * .38 + 120 * S), t2, font=f2, fill=(255, 190, 190, int(255 * a * ease((t - .5) / .4))))
    return fr

def kanit_karti(fr, t, t0, baslik, alt):
    if t < t0: return
    d = ImageDraw.Draw(fr, "RGBA"); u = ease((t - t0) / .35)
    x0 = lerp(-520 * S, 60 * S, u); y0 = H * .62
    d.rectangle((x0, y0, x0 + 470 * S, y0 + 96 * S), fill=(245, 240, 228, 240))
    d.rectangle((x0, y0, x0 + 12 * S, y0 + 96 * S), fill=(190, 25, 30, 255))
    d.text((x0 + 30 * S, y0 + 8 * S), baslik, font=F(34), fill=(150, 20, 25))
    d.text((x0 + 30 * S, y0 + 54 * S), alt, font=F(24, False), fill=(60, 50, 45))

def bant(fr, t, t0, t1, ad, alt):
    if not (t0 <= t <= t1): return
    d = ImageDraw.Draw(fr, "RGBA"); a = ease((t - t0) / .4) * (1 - ease((t - t1 + .4) / .4))
    y0 = H - 150 * S; x1 = lerp(40 * S, 560 * S, ease((t - t0) / .4))
    d.rectangle((40 * S, y0, x1, y0 + 74 * S), fill=(20, 20, 24, int(225 * a)))
    d.rectangle((40 * S, y0, 50 * S, y0 + 74 * S), fill=(200, 25, 30, int(255 * a)))
    d.text((66 * S, y0 + 4 * S), ad, font=F(32), fill=(255, 255, 255, int(255 * a)))
    d.text((66 * S, y0 + 42 * S), alt, font=F(22, False), fill=(220, 220, 220, int(255 * a)))

def kayit(fr, t, t0, t1):
    if not (t0 - .3 <= t <= t1 + .4): return
    d = ImageDraw.Draw(fr, "RGBA")
    if int(t * 2) % 2 == 0: d.ellipse((W - 250 * S, 90 * S, W - 228 * S, 112 * S), fill=(230, 30, 30, 255))
    d.text((W - 218 * S, 84 * S), "SES KAYDI", font=F(24), fill=(255, 255, 255, 230))
    # ses dalgası
    import random; random.seed(int(t * 12))
    for i in range(40):
        h = random.random() * 40 * S * (1 if t0 <= t <= t1 else .15)
        x = W / 2 - 200 * S + i * 10 * S
        d.line((x, H * .5 - h, x, H * .5 + h), fill=(255, 255, 255, 170), width=max(1, int(4 * S)))

# ---------- sahneler ----------
A = zam
c1 = A["A02"][0] - .5                    # 1 → 2 geçiş
kz = A["A03"][0] + 5.55                   # anahtar zoom anı ("bir ev anahtarı")
c2 = A["T01"][0] - .9
c3 = A["A05"][0] - .7
c4 = A["G01"][0] - .9
X = 1.4  # geçiş süresi (kararmalı çözülme)
def sahne(t, k, zorla=None):
    i = zorla if zorla is not None else sum(t >= c for c in (c1, c2, c3, c4))
    if i == 0:
        u = t / (c1 + X)
        fr = cam(img1, lerp(.5, .62, ease(u)), lerp(.42, .62, ease(u)), lerp(1.0, 1.22, ease(u)))
        rain(fr, t, 60); return fr
    if i == 1:
        u = (t - c1) / (kz - c1)
        if t < kz:
            fr = cam(img2, lerp(.45, .5, ease(u)), lerp(.5, .58, ease(u)), lerp(1.05, 1.22, ease(u)))
        else:
            v = ease((t - kz) / .35); w = (t - kz) / 6
            fr = cam(img2, lerp(.5, .565, v), lerp(.58, .62, v), lerp(1.22, 2.1, v) + w * .2)
        return fr
    if i == 2:
        u = (t - c2) / (c3 - c2 + X)
        fr = cam(img3, lerp(.5, .45, ease(u)), lerp(.5, .55, ease(u)), lerp(1.0, 1.45, ease(u)))
        return fr
    if i == 3:
        u = (t - c3) / (c4 - c3 + X)
        base = PANO.copy().convert("RGBA")
        t0 = A["A05"][0]
        for i in range(4):
            ti = t0 + .2 + i * .35
            if t < ti: continue
            v = ease((t - ti) / .25); p = POLS[i]
            sc = lerp(1.35, 1.0, v); pw, ph = int(p.width * sc), int(p.height * sc)
            q = p.resize((pw, ph)); x, y, _ = pol_pos[i]
            q.putalpha(q.getchannel("A").point(lambda a: int(a * v)))
            base.alpha_composite(q, (int(x + 135 - pw / 2), int(y + 190 - ph / 2)))
            dd = ImageDraw.Draw(base)
            if v > .9: dd.ellipse((x + 125, y - 2, x + 147, y + 20), fill=(200, 30, 30), outline=(90, 10, 10))
        if t > t0 + 5.0:  # kırmızı ipler
            v = ease((t - t0 - 5.0) / .8); dd = ImageDraw.Draw(base)
            pts = [(p[0] + 136, p[1] + 9) for p in pol_pos]
            for a_, b_ in [(0, 1), (1, 2), (2, 3), (0, 2), (1, 3)]:
                x0, y0 = pts[a_]; x1, y1 = pts[b_]
                dd.line((x0, y0, lerp(x0, x1, v), lerp(y0, y1, v)), fill=(190, 20, 25), width=4)
        dd = ImageDraw.Draw(base)
        fbig = ImageFont.truetype(FB, 92)
        for txt, tt_, xy in [("20 YIL", t0 + 1.68, (300, 690)), ("5 KARAR", t0 + 2.9, (900, 690))]:
            if t > tt_:
                v = ease((t - tt_) / .25)
                dd.text(xy, txt, font=fbig, fill=(235, 225, 200, int(255 * v)))
        if t > t0 + 8.4:
            v = ease((t - t0 - 8.4) / .4)
            fq = ImageFont.truetype(FB, 150); dd.text((735, 655), "?", font=fq, fill=(230, 30, 35, int(230 * v)))
        fr = cam(base.convert("RGB"), .5, lerp(.45, .5, ease(u)), lerp(1.0, 1.12, ease(u)))
        return fr
    u = (t - c4) / (END - c4)
    fr = cam(img5, lerp(.42, .44, ease(u)), lerp(.5, .6, ease(u)), lerp(1.0, 1.32, ease(u)))
    rain(fr, t, 45); return fr

def gecis_carpani(t):  # kararmalı çözülme: geçiş anında hafif kararma
    for c in (c1, c2, c3, c4):
        if abs(t - c) < X / 2: return 1 - .55 * (1 - abs(t - c) / (X / 2))
    return 1.0

N = int(END * FPS)
ff = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                       "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "/tmp/b0_video.mp4"],
                      stdin=subprocess.PIPE)
prev = None
for k in range(N):
    t = k / FPS
    fr = sahne(t, k)
    for j, c in enumerate((c1, c2, c3, c4)):  # çapraz çözülme
        if c - X / 2 <= t < c + X / 2:
            u = ease((t - (c - X / 2)) / X)
            fr = Image.blend(sahne(t, k, j), sahne(t, k, j + 1), u)
    m = gecis_carpani(t)
    if m < 1: fr = ImageEnhance.Brightness(fr).enhance(m)
    if t < 2.4: fr = jenerik(fr, t)
    if kz <= t < kz + .18:  # beyaz flaş
        fr = Image.blend(fr, Image.new("RGB", (W, H), (255, 255, 255)), 1 - (t - kz) / .18)
    if t > END - 1.0: fr = ImageEnhance.Brightness(fr).enhance(max(0, (END - t) / 1.0))
    fr = finish(fr, k)
    kanit_karti(fr, t, kz + .25, "KANIT #1", "Ayak parmağındaki anahtar") if t < c2 + .3 else None
    kayit(fr, t, A["T01"][0], A["T01"][1])
    bant(fr, t, A["G01"][0] - .2, A["G01"][1] + .6, "GÜLSÜM · 67", "Derya'nın annesi")
    if t > A["A06"][1] - .2:  # BİRAZDAN kuşağı
        d = ImageDraw.Draw(fr, "RGBA"); u = ease((t - A["A06"][1] + .2) / .4)
        y0 = H * .70; x1 = lerp(W, W - 900 * S, u)
        d.rectangle((x1, y0, W, y0 + 80 * S), fill=(200, 25, 30, 235))
        d.text((x1 + 24 * S, y0 + 6 * S), "BİRAZDAN", font=F(30), fill=(255, 255, 255)); tx = x1 + 24 * S + d.textlength("BİRAZDAN ", font=F(30)); d.polygon([(tx, y0 + 14 * S), (tx, y0 + 38 * S), (tx + 20 * S, y0 + 26 * S)], fill=(255, 255, 255))
        d.text((x1 + 24 * S, y0 + 42 * S), "Selden kaçan bir aile, bir düğün ve bir ay sonra kapanan kapı…", font=F(21, False), fill=(255, 230, 230))
    overlay(fr, t)
    ff.stdin.write(fr.tobytes())
    if k % 300 == 0: print("kare", k, "/", N, flush=True)
ff.stdin.close(); ff.wait()

# ---------- ses miksi ----------
def oku(path):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64)
L = int(END * SR) + SR
ses = np.zeros((L, 2)); fon = np.zeros((L, 2)); sfx = np.zeros((L, 2))
def koy(buf, x, t0, g=1.0):
    i = int(t0 * SR); j = min(L, i + len(x)); buf[i:j] += x[:j - i] * g
def db(x): return 10 ** (x / 20)
for a, (s, e) in A.items():
    x = oku(SES + a + ".mp3")
    if a == "T01":  # telefon kaydı süzgeci
        from scipy.signal import butter, sosfilt
        x = sosfilt(butter(4, [350, 3200], "bandpass", fs=SR, output="sos"), x, axis=0) * 1.6
        koy(sfx, oku("fon/cizirti.wav")[: int((e - s + .6) * SR)], s - .3, .9)
    koy(ses, x, s)
def katman(name, t0, t1, g, fade=1.2):
    x = oku(f"fon/{name}.wav"); need = int((t1 - t0) * SR)
    x = np.tile(x, (need // len(x) + 1, 1))[:need].copy()
    f = int(fade * SR); env = np.ones(need); env[:f] = np.linspace(0, 1, f); env[-f:] = np.linspace(1, 0, f)
    koy(fon, x * env[:, None], t0, db(g))
katman("dere", 0, c1 + X, -6); katman("ruzgar", 0, c1 + X, -4); katman("yagmur", 0, c1 + X, -10)
katman("yagmur", c1, c2 + X, -8); katman("ugultu", c1, c2 + X, -2)
katman("tv", c2, c3 + X, -6); katman("yagmur", c2, c3 + X, -16)
katman("ruzgar", c3, c4 + X, -10)
katman("ruzgar", c4, END, -5); katman("yagmur", c4, END, -9); katman("dere", c4, END, -16)
katman("drone", 0, END, -6, 3)
koy(sfx, oku("fon/jenerik.wav"), 0.05, db(-2))
koy(sfx, oku("fon/whoosh.wav"), kz - .45, db(-4)); koy(sfx, oku("fon/vurus.wav"), kz, db(-3))
koy(sfx, oku("fon/gok.wav"), A["A05"][0] - .6, db(-2))
for i in range(4): koy(sfx, oku("fon/kart.wav"), A["A05"][0] + .2 + i * .35, db(-4))
for c in (c1, c2, c3, c4): koy(sfx, oku("fon/whoosh.wav"), c - .35, db(-14))
# konuşma varken fon ~5 dB kısılır (yumuşak yan zincir)
env = np.abs(ses).max(1); k_ = int(.25 * SR)
env = np.convolve(env, np.ones(k_) / k_, "same"); duck = 1 - .6 * np.clip(env / .04, 0, 1)
fon *= duck[:, None]
mix = ses * 1.3 + fon * .55 + sfx * .7
mix = mix[: int(END * SR)]
mix /= max(1e-9, np.abs(mix).max()) / .9
wavfile.write("/tmp/b0_mix.wav", SR, (mix * 32767).astype(np.int16))
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", "/tmp/b0_video.mp4", "-i", "/tmp/b0_mix.wav",
                "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", OUT], check=True)
print("tamam", OUT)
