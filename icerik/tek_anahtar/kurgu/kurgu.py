"""Tek Anahtar ortak kurgu motoru: hareketli görsel + haber bülteni katmanları + ses miksi.
Bir bölüm dosyası SPEC sözlüğü kurar ve calistir(SPEC, genislik, cikti) çağırır."""
import subprocess, json, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
from scipy.io import wavfile
from scipy.signal import butter, sosfilt

FB = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
FM = "/usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf"
SR = 44100; FPS = 30
G = "/home/claude/tek_anahtar/g/"; FON = "/home/claude/tek_anahtar/fon/"
CIKTI = "/home/claude/aesun/sunucu/tts_kuyruk/cikti/"

def ease(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)
def lerp(a, b, u): return a + (b - a) * u
def load(n): return Image.open(G + n + ".jpg").convert("RGB")
def sure(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                capture_output=True, text=True).stdout)

# karakter portre kırpımları (1600 px kart görsellerinde, öndeki figür)
PORTRE = {"tuncay": ("12_kart_tuncay_27", (260, 60, 560, 420)), "saniye": ("10_kart_saniye_56", (270, 90, 570, 450)),
          "erdal": ("13_kart_erdal_24", (250, 50, 550, 410)), "kenan": ("14_kart_kenan_28", (170, 80, 470, 440)),
          "derya": ("11_kart_derya_22", (220, 40, 520, 400)), "gulsum48": ("16_kart_gulsum_48", (240, 60, 540, 420))}

def calistir(SP, W, OUT):
    H = W * 9 // 16; S = W / 1920
    def F(sz, b=True): return ImageFont.truetype(FB if b else FM, max(8, int(sz * S)))
    # ---- zaman çizelgesi: ses parçaları sırayla, aralarında es ----
    zam = {}; t = SP.get("bas", 1.0)
    for ad, es in SP["sira"]:
        t += es; d = sure(CIKTI + SP["kod"] + "__" + ad + ".mp3"); zam[ad] = (t, t + d); t += d
    END = t + SP.get("son_ek", 4.0)
    print(json.dumps({k: [round(a, 2), round(b, 2)] for k, (a, b) in zam.items()}), "son", round(END, 2))
    def Z(ref):  # "A01" → başlangıç, "A01+2.5" → başlangıç+2.5, "A01$" → bitiş
        if isinstance(ref, (int, float)): return float(ref)
        if ref == "SON": return END
        k, _, off = ref.partition("+"); off = float(off or 0)
        return (zam[k[:-1]][1] if k.endswith("$") else zam[k][0]) + off
    sh = []
    for s in SP["cekimler"]:
        s = dict(s); s["t0"] = Z(s["t0"]); sh.append(s)
    for i, s in enumerate(sh): s["t1"] = sh[i + 1]["t0"] if i + 1 < len(sh) else END
    imgs = {}
    for s in sh:
        if s["img"] not in imgs: imgs[s["img"]] = s.get("hazirla", lambda im: im)(load(s["img"]))
    X = 1.4

    def cam(im, cx, cy, z):
        iw, ih = im.size; cw = iw / z; ch = cw * 9 / 16
        if ch > ih / z: ch = ih / z; cw = ch * 16 / 9
        x = min(max(cx * iw - cw / 2, 0), iw - cw); y = min(max(cy * ih - ch / 2, 0), ih - ch)
        return im.resize((W, H), Image.BILINEAR, box=(x, y, x + cw, y + ch))
    RAIN = np.random.default_rng(5).random((140, 3))
    def rain(fr, t, a):
        d = ImageDraw.Draw(fr, "RGBA")
        for x0, y0, sp in RAIN:
            y = ((y0 + t * (0.9 + sp)) % 1.1 - .05) * H; x = (x0 + y / H * 0.05) * W
            d.line((x, y, x - 4 * S, y + 34 * S), fill=(200, 210, 225, a), width=max(1, int(1.5 * S)))
    def cekim(i, t):
        s = sh[i]; u = (t - s["t0"]) / max(.1, s["t1"] - s["t0"] + X / 2)
        a, b = s["kamera"]; z = s.get("zoom")
        if z and t >= Z(z["an"]):
            v = ease((t - Z(z["an"])) / .35); c = z["hedef"]
            base = [lerp(a[j], b[j], ease((Z(z["an"]) - s["t0"]) / max(.1, s["t1"] - s["t0"] + X / 2))) for j in range(3)]
            p = [lerp(base[j], c[j], v) for j in range(3)]; p[2] += (t - Z(z["an"])) * .03
        else:
            p = [lerp(a[j], b[j], ease(u)) for j in range(3)]
        fr = cam(imgs[s["img"]], *p)
        if s.get("yagmur"): rain(fr, t, s["yagmur"])
        return fr

    GRAIN = [Image.fromarray(np.random.default_rng(i).integers(0, 255, (H // 2, W // 2), dtype=np.uint8)).resize((W, H)).convert("RGB") for i in range(6)]
    VIG = Image.new("L", (W, H), 0); ImageDraw.Draw(VIG).ellipse((-W * .2, -H * .3, W * 1.2, H * 1.3), fill=255)
    VIG = VIG.filter(ImageFilter.GaussianBlur(W // 8)); BLACK = Image.new("RGB", (W, H), 0)
    TICK = SP["bant_yazisi"]; FT = F(26, False); TW = ImageDraw.Draw(BLACK.copy()).textlength(TICK, font=FT)
    PORT = {}
    def portre(ad):
        if ad not in PORT:
            n, box = PORTRE[ad]; im = load(n).crop(box).resize((int(300 * S), int(360 * S)), Image.LANCZOS)
            fr = Image.new("RGB", (im.width + int(12 * S), im.height + int(12 * S)), (245, 242, 235)); fr.paste(im, (int(6 * S), int(6 * S)))
            PORT[ad] = fr
        return PORT[ad]

    def katmanlar(fr, t):
        d = ImageDraw.Draw(fr, "RGBA")
        # konuşan karakter portresi (sağda, kayarak gelir)
        for p in SP.get("portreler", []):
            t0, t1 = Z(p["t0"]), Z(p["t1"])
            if t0 - .1 <= t <= t1 + .4:
                v = ease((t - t0) / .4) * (1 - ease((t - t1) / .4)); im = portre(p["ad"])
                x = int(lerp(W + 10, W - im.width - 60 * S, v)); y = int(H * .14)
                fr.paste(im, (x, y))
        for b in SP.get("bantlar", []):
            t0, t1 = Z(b["t0"]), Z(b["t1"])
            if t0 <= t <= t1:
                a = ease((t - t0) / .4) * (1 - ease((t - t1 + .4) / .4)); y0 = H - 150 * S; x1 = lerp(40 * S, 600 * S, ease((t - t0) / .4))
                d.rectangle((40 * S, y0, x1, y0 + 74 * S), fill=(20, 20, 24, int(225 * a)))
                d.rectangle((40 * S, y0, 50 * S, y0 + 74 * S), fill=(200, 25, 30, int(255 * a)))
                d.text((66 * S, y0 + 4 * S), b["ad"], font=F(32), fill=(255, 255, 255, int(255 * a)))
                d.text((66 * S, y0 + 42 * S), b["alt"], font=F(22, False), fill=(220, 220, 220, int(255 * a)))
        for k in SP.get("kanitlar", []):
            t0 = Z(k["t0"]); t1 = Z(k.get("t1", k["t0"] + "+4"))
            if t0 <= t <= t1:
                u = ease((t - t0) / .35) * (1 - ease((t - t1 + .3) / .3)); x0 = lerp(-520 * S, 60 * S, u); y0 = H * .62
                d.rectangle((x0, y0, x0 + 470 * S, y0 + 96 * S), fill=(245, 240, 228, 240))
                d.rectangle((x0, y0, x0 + 12 * S, y0 + 96 * S), fill=(190, 25, 30, 255))
                d.text((x0 + 30 * S, y0 + 8 * S), k["baslik"], font=F(34), fill=(150, 20, 25))
                d.text((x0 + 30 * S, y0 + 54 * S), k["alt"], font=F(24, False), fill=(60, 50, 45))
        if "birazdan" in SP and t > END - 4.4:
            u = ease((t - END + 4.4) / .4); y0 = H * .70; x1 = lerp(W, W - 980 * S, u)
            d.rectangle((x1, y0, W, y0 + 80 * S), fill=(200, 25, 30, 235))
            d.text((x1 + 24 * S, y0 + 6 * S), "BİRAZDAN", font=F(30), fill=(255, 255, 255))
            tx = x1 + 24 * S + d.textlength("BİRAZDAN ", font=F(30))
            d.polygon([(tx, y0 + 14 * S), (tx, y0 + 38 * S), (tx + 20 * S, y0 + 26 * S)], fill=(255, 255, 255))
            d.text((x1 + 24 * S, y0 + 42 * S), SP["birazdan"], font=F(21, False), fill=(255, 230, 230))
        if t > .4:  # sol üst rozet
            a = int(255 * ease((t - .4) / .5))
            d.rounded_rectangle((28 * S, 24 * S, 330 * S, 62 * S), 6 * S, fill=(170, 20, 25, int(a * .92)))
            d.text((42 * S, 28 * S), "ÖZEL DOSYA", font=F(24), fill=(255, 255, 255, a))
            d.text((196 * S, 33 * S), "gerçek karardan", font=F(17, False), fill=(255, 225, 225, a))
        if SP.get("bolum_adi") and .4 < t < 4.5:  # bölüm başlığı
            a = ease((t - .4) / .5) * (1 - ease((t - 4.0) / .5))
            d.rectangle((0, H * .40, W, H * .40 + 110 * S), fill=(10, 10, 12, int(170 * a)))
            tw = d.textlength(SP["bolum_adi"], font=F(56)); d.text(((W - tw) / 2, H * .40 + 18 * S), SP["bolum_adi"], font=F(56), fill=(255, 255, 255, int(255 * a)))
        y0 = H - 56 * S  # alt kayan bant
        d.rectangle((0, y0, W, H), fill=(18, 18, 20, 235))
        off = (t * 120 * S) % TW
        for k in range(3):
            x = 225 * S - off + k * TW
            if x < W: d.text((x, y0 + 12 * S), TICK, font=FT, fill=(235, 235, 235))
        d.rectangle((0, y0, 214 * S, H), fill=(200, 25, 30, 255)); d.text((22 * S, y0 + 10 * S), "SON DAKİKA", font=F(26), fill=(255, 255, 255))

    N = int(END * FPS)
    ff = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "/tmp/kurgu_v.mp4"], stdin=subprocess.PIPE)
    flaslar = [Z(s["zoom"]["an"]) for s in sh if s.get("zoom")]
    for k in range(N):
        t = k / FPS; i = sum(t >= s["t0"] + X / 2 for s in sh[1:])
        fr = cekim(i, t)
        if i + 1 < len(sh) and t >= sh[i + 1]["t0"] - X / 2:
            fr = Image.blend(fr, cekim(i + 1, t), ease((t - sh[i + 1]["t0"] + X / 2) / X))
        for s in sh[1:]:
            if abs(t - s["t0"]) < X / 2: fr = ImageEnhance.Brightness(fr).enhance(1 - .5 * (1 - abs(t - s["t0"]) / (X / 2)))
        if t < .8: fr = ImageEnhance.Brightness(fr).enhance(t / .8)
        if t > END - 1.0: fr = ImageEnhance.Brightness(fr).enhance(max(0, (END - t) / 1.0))
        for fl in flaslar:
            if fl <= t < fl + .18: fr = Image.blend(fr, Image.new("RGB", (W, H), (255, 255, 255)), 1 - (t - fl) / .18)
        fr = Image.composite(fr, Image.blend(fr, BLACK, .55), VIG); fr = Image.blend(fr, GRAIN[k % 6], .045)
        katmanlar(fr, t)
        ff.stdin.write(fr.tobytes())
        if k % 600 == 0: print("kare", k, "/", N, flush=True)
    ff.stdin.close(); ff.wait()

    # ---- ses miksi ----
    def oku(p):
        raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", p, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True).stdout
        return np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64)
    L = int(END * SR) + SR; ses = np.zeros((L, 2)); fon = np.zeros((L, 2)); sfx = np.zeros((L, 2))
    def koy(buf, x, t0, g=1.0):
        i = max(0, int(t0 * SR)); j = min(L, i + len(x)); buf[i:j] += x[:j - i] * g
    db = lambda x: 10 ** (x / 20)
    for ad, (s, e) in zam.items():
        x = oku(CIKTI + SP["kod"] + "__" + ad + ".mp3")
        if ad in SP.get("telefon", []):
            x = sosfilt(butter(4, [350, 3200], "bandpass", fs=SR, output="sos"), x, axis=0) * 1.6
        koy(ses, x, s)
    for name, t0, t1, g in SP["fon"]:  # ad, başlangıç, bitiş, dB
        t0, t1 = Z(t0), Z(t1); x = oku(FON + name + ".wav"); need = int((t1 - t0) * SR)
        x = np.tile(x, (need // len(x) + 1, 1))[:need].copy(); f = int(min(1.5, (t1 - t0) / 3) * SR)
        env = np.ones(need); env[:f] = np.linspace(0, 1, f); env[-f:] = np.linspace(1, 0, f)
        koy(fon, x * env[:, None], t0, db(g))
    for name, t0, g in SP.get("efekt", []): koy(sfx, oku(FON + name + ".wav"), Z(t0), db(g))
    for s in sh[1:]: koy(sfx, oku(FON + "whoosh.wav"), s["t0"] - .35, db(-16))
    for fl in flaslar: koy(sfx, oku(FON + "whoosh.wav"), fl - .45, db(-6)); koy(sfx, oku(FON + "vurus.wav"), fl, db(-5))
    env = np.abs(ses).max(1); k_ = int(.25 * SR); env = np.convolve(env, np.ones(k_) / k_, "same")
    fon *= (1 - .6 * np.clip(env / .04, 0, 1))[:, None]   # konuşmada fon ~8 dB kısılır
    mix = ses * 1.3 + fon * .55 + sfx * .7
    mix = mix[: int(END * SR)]; mix /= max(1e-9, np.abs(mix).max()) / .9
    wavfile.write("/tmp/kurgu_a.wav", SR, (mix * 32767).astype(np.int16))
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", "/tmp/kurgu_v.mp4", "-i", "/tmp/kurgu_a.wav",
                    "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", OUT], check=True)
    print("tamam", OUT)
    return zam, END
