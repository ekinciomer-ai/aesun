"""Bölüm çatısı: sahne sırası, kelime zamanı, altyazı, yumuşak geçiş, kare/video/miks komutları.
python3 bolumNN.py kare t1,t2,.. cikti.png | izle cikti.png [adet] | tam cikti.mp4"""
import sys, json, subprocess, glob, wave
from parca2 import *
from metinler import M
K_ = (1, 2, 3); FPS = 30; GEC = .2
RK = C("#cc1630"); MOR = C("#6a2a9a"); SARI = C("#ffe26e"); PEM = C("#ff9aa4"); YESL = C("#9affb0"); MAV = C("#a8e2ff"); TUR = C("#ffc08a")


class Kare:
    """dünya (a) + kamera (cam) + yazı katmanı (h)"""
    def __init__(s): s.a = np.zeros((H, W, 3), np.uint8); s.h = np.zeros((H, W, 3), np.uint8); s.h[:] = K_; s.cam = (180, 320, 1, 0, 0); s.flas = 0; s.alt = 520
    def e(s, x, y):
        cx, cy, z, dx, dy = s.cam; w, h = W / z, H / z; x0 = min(W - w, max(0, cx - w / 2 + dx)); y0 = min(H - h, max(0, cy - h / 2 + dy)); return (x - x0) * z, (y - y0) * z
    def et(s, m, x, y, hx, hy, p, r=(255, 255, 255)): hx, hy = s.e(hx, hy); p > 0 and etiket(s.h, m, x, y, hx, hy, p, r)
    def kam(s, t, d, a=(180, 320, 1), b=(180, 320, 1.12), giris=0., sars_=(0, 0)):
        """a'dan b'ye yavaş yaklaşma; giris>0: hızlı yakınlaşmayla açılış"""
        q = ease(t / d); x, y, z = (lerp(u, v, q) for u, v in zip(a, b)); z += giris * (1 - eout(t / .45)); s.cam = (x, y, z, *sars_)
    def saat(s, m, t): sayac(s.h, m, t)
    def buyuk(s, m, p, x=180, y=140, r=(255, 226, 110)): p > 0 and yaz(s.h, x, y - int(6 * (1 - eout(p))), m, r, 48, True, k=3)
    def uyari(s, m, p=1, c="#c01c30", y=418):
        if p > 0: b = 48 if fnt(48).getlength(m) < 300 else 40; w = int(fnt(b).getlength(m)) + 36; kutu(s.h, 180 - w // 2, y, w, 62, C(c), INK, mix(C(c), (255, 255, 255), .5)); yaz(s.h, 180, y + (6 if b == 48 else 10), m, (255, 255, 255), b, True)
    def bitir(s):
        o = kamera(s.a, *s.cam); m = (s.h != K_).any(2)
        if m.any(): m3 = m.repeat(3, 0).repeat(3, 1); o[m3] = s.h.repeat(3, 0).repeat(3, 1)[m3]
        return np.full_like(o, 255) if s.flas else o
def sars(t, g): return (g * math.sin(t * 71) * math.exp(-t * 6), g * math.cos(t * 57) * math.exp(-t * 6)) if t >= 0 else (0, 0)
def ac(t, a, b=9e9, g=.4): return pr(t, a, a + g) if t < b else 0


class Bolum:
    def __init__(s, no, bas=None, son=None):
        s.no, (s.ad, s.m) = no, M[no]; s.sah = []; s.zy = f"{D}/zaman/{no:02d}.json"; os.makedirs(D + "/zaman", exist_ok=True); s.bas = [.6] + [.12] * 9; s.son = [.3] * 9 + [1.1]
        for i, v in (bas or {}).items(): s.bas[i - 1] = v
        for i, v in (son or {}).items(): s.son[i - 1] = v
        s.kur()
    def kur(s):
        try: s.z = json.load(open(s.zy)); assert len(s.z) == 10
        except Exception: s.z = [{"sure": len(m) / 15.5, "kelime": [len(" ".join(m.split()[:i])) / 15.5 for i in range(len(m.split()))]} for m in s.m]
        s.sure = [a + z["sure"] + b for a, z, b in zip(s.bas, s.z, s.son)]; s.b = [sum(s.sure[:i]) for i in range(11)]; s.top = s.b[-1]
    def __call__(s, fn): s.sah.append(fn); return fn
    def k(s, i, kel, n=0):
        w = s.m[i - 1].split(); kel = kel.lower().replace("i̇", "i"); j = [q for q, x in enumerate(w) if x.lower().replace("i̇", "i").startswith(kel)]
        if len(j) <= n: raise KeyError(f"bölüm {s.no} satır {i}: '{kel}' yok")
        return s.bas[i - 1] + s.z[i - 1]["kelime"][j[n]]
    def alt(s, h, i, t, y):
        w = s.m[i].split(); z = s.z[i]["kelime"]; t -= s.bas[i]
        if t < 0 or t > s.z[i]["sure"] + .15: return
        gr, b = [], 0
        for j in range(len(w)):
            if j > b and (len(" ".join(w[b:j + 1])) > 23 or w[j - 1][-1] in ".,?!"): gr.append((b, j)); b = j
        gr.append((b, len(w))); c = max([j for j in range(len(w)) if z[j] <= t + .02] or [0])
        for b, e in gr:
            if b <= c < e: altyazi(h, [x.strip(".,") for x in w[b:e]], c - b, y)
    def tek(s, i, t): f = Kare(); s.sah[i](f, t, s.sure[i], lambda kel, n=0: s.k(i + 1, kel, n)); s.alt(f.h, i, t, f.alt); return f.bitir()
    def kare(s, T):
        T = min(T, s.top - 1e-4); i = max(j for j in range(10) if s.b[j] <= T); t = T - s.b[i]; o = s.tek(i, t)
        if i and t < GEC:   # benekli yumuşak geçiş
            e = s.tek(i - 1, s.sure[i - 1] - 1e-3); m = np.tile(B4, (160, 90)).repeat(3, 0).repeat(3, 1)[:1920, :1080] > (t + .02) / GEC; o = o.copy(); o[m] = e[m]
        return o
    def levha(s, ts, cik, n=8, w=270):
        from multiprocessing import Pool
        with Pool(4) as h: im = h.map(_kucuk, [(s, t, w) for t in ts], 1)
        hh = w * 16 // 9; S = Image.new("RGB", (w * n, hh * -(-len(im) // n)))
        for i, x in enumerate(im): S.paste(Image.fromarray(x), (i % n * w, i // n * hh))
        S.save(cik)
    def video(s, cik):
        from multiprocessing import Pool
        N = round(s.top * FPS); b = [N * i // 16 for i in range(17)]
        with Pool(4) as h: ps = h.map(_parca, [(s, i, b[i], b[i + 1], cik) for i in range(16)], 1)
        open(cik + ".txt", "w").write("".join(f"file '{p}'\n" for p in ps)); subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", cik + ".txt", "-c", "copy", cik + "_g.mp4"], check=True); [os.remove(p) for p in ps]; os.remove(cik + ".txt"); return cik + "_g.mp4"
    def calis(s, SES=(), FON=()):
        """SES: (sahne, an ya da 'kelime', efekt, ses düzeyi[, kaydırma]) · FON: (ilk sahne, son sahne, ortam, düzey)"""
        import ses as sm
        k = sys.argv[1]
        if k == "kare": s.levha([float(x) for x in sys.argv[2].split(",")], sys.argv[3])
        elif k == "izle": n = int(sys.argv[3]) if len(sys.argv) > 3 else 3; s.levha([s.b[i] + s.sure[i] * (j + .6) / n for i in range(10) for j in range(n)], sys.argv[2], 10, 216)
        elif k == "ses": sm.miks(s, SES, FON, sys.argv[2])
        elif k == "tam":
            cik = sys.argv[2]; g = s.video("/tmp/iv%02d" % s.no); w = "/tmp/iv%02d.wav" % s.no; sm.miks(s, SES, FON, w)
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", g, "-i", w, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", cik], check=True); os.remove(g); os.remove(w); print(cik, round(s.top, 1), "sn", os.path.getsize(cik) // 10 ** 6, "MB")
def _kucuk(q): s, t, w = q; return np.asarray(Image.fromarray(s.kare(t)).resize((w, w * 16 // 9), Image.BOX))
def _parca(q):
    s, n, a, b, cik = q; p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "ultrafast", "-crf", "12", "-pix_fmt", "yuv420p", "-threads", "1", f"{cik}_{n}.mp4"], stdin=subprocess.PIPE)
    for i in range(a, b): p.stdin.write(s.kare(i / FPS).tobytes())
    p.stdin.close(); p.wait(); return f"{cik}_{n}.mp4"


def siradaki(f, t, d, k, ciz, ad):
    """kapanış kalıbı: Kemal + büyüyen pencere; ciz(a) sonraki konunun resmi"""
    a = f.a; a[:] = avlu(); adam(a, "rahat" if t < 1 else "bak", dy=1.5 * math.sin(t * 4)); g = ease((t - .4) / .7)
    if g > 0:
        x0, x1, y0, y1 = 214, 344, int(lerp(560, 300, g)), 531; h_ = y1 - y0; b = _res(ciz); s_ = np.asarray(Image.fromarray(b).resize((130, 231), Image.BOX)); h_ > 3 and np.copyto(a[y0:y1, x0:x1], s_[:h_]); h_ > 3 and boyar(a, lambda q: (q.rectangle([x0 - 3, y0 - 3, x1 + 2, y1 + 2], outline=INK, width=2), q.rectangle([x0 - 1, y0 - 1, x1, y1], outline=(255, 255, 255), width=2)))
    z = ease((t - 1.1) / 1.4); f.cam = (lerp(200, 279, z), lerp(300, 415, z), 1.05 + 1.45 * z + .03 * math.sin(t * 6) * (z > .9), *sars(t - 1.3, 4)); f.et(ad, 180, 130, 279, 380, ac(t, 2.1), MAV)
    if t > k("Sıradaki"): f.uyari("SIRADAKİ BÖLÜM", 1, "#1c50b8")
@FC(4)
def _res(ciz): a = karanlik().copy(); r = ciz(a); return a if r is None else r
