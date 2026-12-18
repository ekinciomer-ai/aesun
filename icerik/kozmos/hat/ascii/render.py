# Kurgu: sahneler + karakter karışımlı geçişler + başlık/HUD/etiket -> ffmpeg
import sys, os, math, subprocess, numpy as np
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont
from engine import *
from scenes import SCENES

STARTS = np.cumsum([0] + [s.dur for s in SCENES])
TOTAL = STARTS[-1]
TR = 0.35  # geçiş yarı süresi

TITLES = {
    0: [(0.2, 3.5, "Bir baraj elektriği\nnasıl üretir?", "Kozmos Lab · ASCII tesis turu"),
        (3.7, 7.0, "Biriken su =\ndepolanmış enerji", "Su ne kadar yüksekteyse, o kadar çok enerji")],
    1: [(0.3, 8.0, "1 · Cebri boru", "Su borudan aşağı düşerken hızlanır")],
    2: [(0.3, 8.0, "2 · Türbin", "Hızlı su kanatlara çarpar, çark döner")],
    3: [(0.3, 8.0, "3 · Jeneratör", "Dönen mıknatıslar bakır sargıda akım doğurur")],
    4: [(0.3, 7.0, "4 · İletim hattı", "Trafo gerilimi yükseltir, hatlar şehre taşır")],
    5: [(1.4, 5.0, "Su → Türbin →\nJeneratör → Şehir", "Atatürk Barajı: 8 türbin × 300 MW = 2.400 MW")],
}
TABS = ["REZERVUAR", "BORU", "TÜRBİN", "JENERATÖR", "HAT"]

F_T = ImageFont.truetype(SANS_B, 60)
F_S = ImageFont.truetype(SANS, 34)
F_H = ImageFont.truetype(MONO, 26)
F_H2 = ImageFont.truetype(MONO_R, 24)
F_L = ImageFont.truetype(MONO, 25)

def scene_grid(si, tl):
    sc = SCENES[si]
    cam = sc.cam(tl)
    ch, col, dist, bg = shade(sc, cam, tl)
    sc.extra(tl, ch, col, dist)
    return ch, col, bg, cam

def ease(x): return 0.5 - 0.5*math.cos(math.pi*min(max(x, 0), 1))

def overlay(im, si, tl, T, cam):
    d = ImageDraw.Draw(im, 'RGBA')
    # --- HUD (oyun arayüzü esintisi) ---
    if si < 5:
        d.rectangle((40, 120, 1040, 232), fill=(0, 0, 0, 150))
        d.text((60, 130), "KOZMOS//LAB  ·  TESİS: HİDROELEKTRİK BARAJ", font=F_H, fill=(170, 230, 255))
        x = 60
        for i, tab in enumerate(TABS):
            lab = f"[{tab}]"
            w = d.textlength(lab, font=F_H2)
            act = i == si
            if act:
                d.rectangle((x - 4, 176, x + w + 4, 210), fill=(120, 220, 255, 255))
                d.text((x, 179), lab, font=F_H2, fill=(0, 0, 0))
            else:
                d.text((x, 179), lab, font=F_H2, fill=(110, 130, 150))
            x += w + 14
        # sağ üstte akan sayaç
        mw = int(2400 * min(T / (TOTAL - 5), 1))
        d.text((60, 246), f"t={T:05.2f}s  güç: {mw:4d} MW  ", font=F_H2, fill=(255, 210, 120, 220))
    # --- etiketler ---
    lbls = SCENES[si].labels(tl)
    if lbls:
        a = int(255 * ease((tl - 0.6) / 0.6))
        for P, txt in lbls:
            px, py, dd, ok = project(cam, np.array([P], float))
            if not ok[0]: continue
            px, py = float(px[0]), float(py[0])
            w = d.textlength(txt, font=F_L)
            lx = min(max(px + 40, 30), W - w - 60) if px < W*0.6 else max(px - w - 70, 30)
            ly = py - 70
            d.line((px, py, lx + (0 if lx > px else w + 16), ly + 20), fill=(255, 255, 255, a), width=2)
            d.rectangle((px - 5, py - 5, px + 5, py + 5), outline=(255, 255, 255, a), width=2)
            d.rectangle((lx - 8, ly, lx + w + 16, ly + 40), fill=(0, 0, 0, int(a*0.75)), outline=(255, 255, 255, a), width=2)
            d.text((lx + 4, ly + 5), txt, font=F_L, fill=(255, 255, 255, a))
    # --- başlıklar ---
    for t0, t1, ti, sub in TITLES.get(si, []):
        if t0 <= tl <= t1 + 0.4:
            a = ease((tl - t0) / 0.35) * (1 - ease((tl - t1) / 0.4))
            dy = (1 - ease((tl - t0) / 0.35)) * 20
            yb = 1330 if si != 5 else 1240
            lines = ti.split("\n")
            y = yb + dy
            for ln in lines:
                w = d.textlength(ln, font=F_T)
                for ox, oy in ((3, 3), (0, 0)):
                    d.text(((W - w)/2 + ox, y + oy), ln, font=F_T,
                           fill=(0, 0, 0, int(200*a)) if ox else (255, 255, 255, int(255*a)))
                y += 76
            w = d.textlength(sub, font=F_S)
            d.text(((W - w)/2 + 2, y + 12), sub, font=F_S, fill=(0, 0, 0, int(200*a)))
            d.text(((W - w)/2, y + 10), sub, font=F_S, fill=(225, 235, 245, int(255*a)))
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
        ch = np.where(edge, rnd, ch); col = np.where(edge[:, None], np.array([0.7, 1.0, 0.85])[None], col)
        if not nxt: pass
    im = compose(ch, col, bg)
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
                          '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16',
                          '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    with Pool(4) as pool:
        for i, b in enumerate(pool.imap(render, range(f0, f1), chunksize=2)):
            p.stdin.write(b)
            if i % 60 == 0: print(i, flush=True)
    p.stdin.close(); p.wait()
