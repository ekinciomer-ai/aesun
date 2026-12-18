# Kurgu: sahneler + karakter karışımlı geçişler + başlık/HUD/etiket -> ffmpeg
import sys, os, math, subprocess, numpy as np
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont
from engine import *
from scenes_tren import SCENES, t

import os as _os
if _os.environ.get('SURELER'):
    for _sc, _d in zip(SCENES, map(float, _os.environ['SURELER'].split(','))): _sc.dur = _d
STARTS = np.cumsum([0] + [s.dur for s in SCENES])
TOTAL = STARTS[-1]
TR = 0.35  # geçiş yarı süresi

TITLES = {
    0: [(0.2, 7.0, t("Hız treninin\nmotoru nerede?"), t("Kozmos Lab · ASCII sistem turu"))],
    1: [(0.3, 99, t("1 · Zincirli yokuş"), t("Motor sadece treni ilk tepeye çeker"))],
    2: [(0.3, 99, t("2 · Yerçekimi"), t("Yükseklik hıza dönüşür"))],
    3: [(0.3, 99, t("3 · Üç teker"), t("Üstten, yandan, alttan: tren raydan ayrılamaz"))],
    4: [(0.3, 99, t("4 · Mıknatıslı fren"), t("Metal kanat mıknatıslar arasında dokunmadan yavaşlar"))],
    5: [(0.5, 99, t("Döngüler daire değil"), t("Damla şekli vücuda binen yükü azaltır"))],
}
TABS = [t(x) for x in ["YOKUŞ", "İNİŞ", "TEKER", "FREN"]]
INK = (30, 45, 90)
F_T = ImageFont.truetype(SANS_B, int(60*W/1080))
F_S = ImageFont.truetype(SANS, int(34*W/1080))
F_H = ImageFont.truetype(MONO, int(26*W/1080))
F_H2 = ImageFont.truetype(MONO_R, int(24*W/1080))
F_L = ImageFont.truetype(MONO, int(25*W/1080))
F_C = ImageFont.truetype(SANS_B, int(42*W/1080))
import sys as _s; _s.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', 'ortak')); import altyazi

def scene_grid(si, tl):
    sc = SCENES[si]
    cam = sc.cam(tl)
    ch, col, dist, bg = shade(sc, cam, tl)
    sc.extra(tl, ch, col, dist)
    return ch, col, bg, cam

def ease(x): return 0.5 - 0.5*math.cos(math.pi*min(max(x, 0), 1))

S = W / 1080.0
LW = 1080
class SD:
    def __init__(self, im): self.d = ImageDraw.Draw(im, 'RGBA')
    def _p(self, p): return tuple(v * S for v in p)
    def rectangle(self, b, **k):
        if 'width' in k: k['width'] = max(1, round(k['width'] * S))
        self.d.rectangle(self._p(b), **k)
    def line(self, b, **k):
        if 'width' in k: k['width'] = max(1, round(k['width'] * S))
        self.d.line(self._p(b), **k)
    def text(self, xy, txt, **k):
        if 'stroke_width' in k: k['stroke_width'] = round(k['stroke_width'] * S)
        self.d.text(self._p(xy), txt, **k)
    def textlength(self, txt, font): return self.d.textlength(txt, font=font) / S

def overlay(im, si, tl, T, cam):
    d = SD(im)
    # --- HUD (oyun arayüzü esintisi) ---
    if si < 5:
        d.rectangle((40, 120, 1040, 232), fill=(255, 255, 255, 190), outline=INK, width=2)
        d.text((60, 130), t("KOZMOS//LAB  ·  SİSTEM: HIZ TRENİ"), font=F_H, fill=INK)
        x = 60
        for i, tab in enumerate(TABS):
            lab = f"[{tab}]"
            w = d.textlength(lab, font=F_H2)
            act = i == si - 1
            if act:
                d.rectangle((x - 4, 176, x + w + 4, 210), fill=(235, 90, 60, 255))
                d.text((x, 179), lab, font=F_H2, fill=(255, 255, 255))
            else:
                d.text((x, 179), lab, font=F_H2, fill=(120, 130, 155))
            x += w + 14
        # sağ üstte akan sayaç
        from scenes_tren import speed_kmh
        sc = SCENES[si]
        if si in (0, 2):
            v = speed_kmh(sc.head(tl)); hud = t("hız: {v} km/sa   motor: KAPALI").format(v=f"{v:5.1f}")
        elif si == 1: hud = t("hız:   4.0 km/sa   motor: AÇIK (zincir)")
        elif si == 3: hud = t("teker: 3 yön   ray: kilitli")
        else: hud = t("fren: mıknatıs   hız: {v} km/sa").format(v=f"{32*math.exp(-tl*0.45):4.1f}")
        d.text((60, 246), hud, font=F_H2, fill=(200, 80, 50, 255))
    # --- etiketler ---
    lbls = SCENES[si].labels(tl)
    if lbls:
        a = int(255 * ease((tl - 0.6) / 0.6))
        for P, txt in lbls:
            px, py, dd, ok = project(cam, np.array([P], float))
            if not ok[0]: continue
            px, py = float(px[0]) / S, float(py[0]) / S
            w = d.textlength(txt, font=F_L)
            lx = min(max(px + 40, 30), LW - w - 60) if px < LW*0.6 else max(px - w - 70, 30)
            ly = py - 70
            d.line((px, py, lx + (0 if lx > px else w + 16), ly + 20), fill=INK + (a,), width=2)
            d.rectangle((px - 5, py - 5, px + 5, py + 5), outline=INK + (a,), width=2)
            d.rectangle((lx - 8, ly, lx + w + 16, ly + 40), fill=(255, 255, 255, int(a*0.9)), outline=INK + (a,), width=2)
            d.text((lx + 4, ly + 5), txt, font=F_L, fill=INK + (a,))
    # --- başlıklar ---
    cap_y = None
    for t0, t1, ti, sub in TITLES.get(si, []):
        if t0 <= tl <= t1 + 0.4:
            a = ease((tl - t0) / 0.35) * (1 - ease((tl - t1) / 0.4))
            dy = (1 - ease((tl - t0) / 0.35)) * 20
            yb = 1330 if si != 5 else 1380
            lines = ti.split("\n")
            y = yb + dy
            for ln in lines:
                w = d.textlength(ln, font=F_T)
                d.text(((LW - w)/2, y), ln, font=F_T, fill=INK + (int(255*a),),
                       stroke_width=6, stroke_fill=(255, 255, 255, int(230*a)))
                y += 76
            if altyazi.CH is None:
                w = d.textlength(sub, font=F_S)
                d.text(((LW - w)/2, y + 10), sub, font=F_S, fill=(200, 70, 45, int(255*a)),
                       stroke_width=5, stroke_fill=(255, 255, 255, int(230*a)))
            else:
                cap_y = yb + 76 * len(lines) + 14
    if altyazi.CH is not None:
        if cap_y is None:
            ts = TITLES.get(si, [])
            yb0 = 1330 if not ts else (1330 if si != len(SCENES)-1 else (1380 if 'tren' in __file__ else 1260))
            cap_y = yb0 + 76 * (len(ts[-1][2].split('\n')) if ts else 1) + 14
        altyazi.ciz(d, T, cap_y, F_C, LW, INK)
    return im

def render(fi):
    T = fi / FPS
    si = int(np.searchsorted(STARTS, T, side='right') - 1); si = min(si, len(SCENES)-1)
    tl = T - STARTS[si]
    ch, col, bg, cam = scene_grid(si, tl)
    # karakter karışımlı geçiş
    nb = STARTS[si + 1] if si + 1 < len(SCENES) else 1e9
    pv = STARTS[si]
    other = None
    if si + 1 < len(SCENES) and T > nb - TR:
        p = (T - (nb - TR)) / (2*TR); other = (si + 1, T - nb, p, True)
    elif si > 0 and T < pv + TR:
        p = (T - (pv - TR)) / (2*TR); other = (si - 1, T - STARTS[si - 1], p, False)
    if other:
        oi, otl, p, nxt = other
        ch2, col2, bg2, _ = scene_grid(oi, otl)
        r = hash1(ROW.astype(float) * 0.37, COL.astype(float) * 0.11, 5.0) * 0.8 + (ROW / ROWS) * 0.2
        if nxt:   # mevcut A, diğer B
            A, B = (ch, col, bg), (ch2, col2, bg2)
        else:
            A, B = (ch2, col2, bg2), (ch, col, bg)
        useB = r < p
        edge = np.abs(r - p) < 0.07
        ch = np.where(useB, B[0], A[0]); col = np.where(useB[:, None], B[1], A[1]); bg = np.where(useB[:, None], B[2], A[2])
        rnd = ords("01#%@$&*+=/\\|")[(hash1(ROW.astype(float), COL.astype(float), math.floor(T*30)) * 13).astype(int)]
        ch = np.where(edge, rnd, ch); col = np.where(edge[:, None], np.array([0.93, 0.35, 0.25])[None], col)
        if not nxt: pass
    im = compose(ch, col, bg, light=True)
    im = overlay(im, si, tl, T, cam)
    return np.asarray(im.convert('RGB')).tobytes()

if __name__ == '__main__':
    out = sys.argv[1]
    f0 = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    f1 = int(sys.argv[3]) if len(sys.argv) > 3 else int(TOTAL * FPS)
    if out.endswith('.png'):
        for fi in range(f0, f1):
            Image.frombytes('RGB', (W, H), render(fi)).save(out.replace('.png', f'_{fi:04d}.png'))
        sys.exit()
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                          '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18',
                          '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    with Pool(4) as pool:
        for i, b in enumerate(pool.imap(render, range(f0, f1), chunksize=2)):
            p.stdin.write(b)
            if i % 60 == 0: print(i, flush=True)
    p.stdin.close(); p.wait()
