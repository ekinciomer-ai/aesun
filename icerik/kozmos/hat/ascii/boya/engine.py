# Kozmos Lab ASCII render motoru: SDF raymarch -> karakter ızgarası -> 1080x1920 kare
import numpy as np, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1440, 2560
CW, CH = 9, 16
COLS, ROWS = W // CW, H // CH          # 90 x 96
N = COLS * ROWS
FPS = 30
MONO = '/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Bold.ttf'
MONO_R = '/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Medium.ttf'
SANS_B = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
SANS = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'

# ---------- glif atlası ----------
CHARS = " .,:;'`\"-~=+*!^<>()[]{}/\\|_oO0@#%&$8xX?HTILE"
def _atlas():
    f = ImageFont.truetype('/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-ExtraBold.ttf', 14)
    A = np.zeros((128, CH, CW), np.float32)
    for c in set(CHARS):
        im = Image.new('L', (CW, CH), 0)
        d = ImageDraw.Draw(im)
        bb = d.textbbox((0, 0), c, font=f)
        x = (CW - (bb[2] - bb[0])) / 2 - bb[0]
        d.text((x, 0), c, fill=255, font=f)
        A[ord(c)] = np.asarray(im, np.float32) / 255.0
    return A
ATLAS = _atlas()

def ords(s):
    return np.array([ord(c) for c in s], np.int32)

ROW = np.repeat(np.arange(ROWS), COLS)
COL = np.tile(np.arange(COLS), ROWS)

def hash1(a, b=0.0, c=0.0):
    v = np.sin(a * 12.9898 + b * 78.233 + c * 37.719) * 43758.5453
    return v - np.floor(v)

# ---------- SDF yardımcıları ----------
def U(d, m, d2, m2):
    s = d2 < d
    return np.where(s, d2, d), np.where(s, m2, m)

def box(x, y, z, bx, by, bz):
    qx, qy, qz = np.abs(x) - bx, np.abs(y) - by, np.abs(z) - bz
    o = np.sqrt(np.maximum(qx, 0)**2 + np.maximum(qy, 0)**2 + np.maximum(qz, 0)**2)
    return o + np.minimum(np.maximum(qx, np.maximum(qy, qz)), 0)

def cyl_y(x, y, z, r, h):
    dx = np.sqrt(x*x + z*z) - r
    dy = np.abs(y) - h
    return np.minimum(np.maximum(dx, dy), 0) + np.sqrt(np.maximum(dx, 0)**2 + np.maximum(dy, 0)**2)

def capsule(x, y, z, a, b, r):
    pax, pay, paz = x - a[0], y - a[1], z - a[2]
    bax, bay, baz = b[0]-a[0], b[1]-a[1], b[2]-a[2]
    h = np.clip((pax*bax + pay*bay + paz*baz) / (bax*bax + bay*bay + baz*baz), 0, 1)
    return np.sqrt((pax-bax*h)**2 + (pay-bay*h)**2 + (paz-baz*h)**2) - r

def rot_y(x, z, a):
    c, s = math.cos(a), math.sin(a)
    return c*x - s*z, s*x + c*z

# ---------- kamera ----------
def camera(ro, ta, f=1.8):
    ro = np.array(ro, float); ta = np.array(ta, float)
    fw = ta - ro; fw /= np.linalg.norm(fw)
    rt = np.cross(fw, [0, 1, 0]); rt /= np.linalg.norm(rt)
    up = np.cross(rt, fw)
    u = ((COL + 0.5) * CW - W/2) / (H/2)
    v = (H/2 - (ROW + 0.5) * CH) / (H/2)
    rd = fw[None]*f + rt[None]*u[:, None] + up[None]*v[:, None]
    rd /= np.linalg.norm(rd, axis=1, keepdims=True)
    return dict(ro=ro, fw=fw, rt=rt, up=up, f=f, rd=rd)

def project(cam, P):
    v = P - cam['ro'][None]
    z = v @ cam['fw']
    zz = np.maximum(z, 1e-3)
    u = (v @ cam['rt']) * cam['f'] / zz
    w = (v @ cam['up']) * cam['f'] / zz
    px = u * H/2 + W/2
    py = H/2 - w * H/2
    return px, py, np.linalg.norm(v, axis=1), z > 0.05

def march(sdf, cam, t, maxd=60.0, steps=110, k=0.85):
    ro, rd = cam['ro'], cam['rd']
    dist = np.zeros(N); hit = np.zeros(N, bool); alive = np.ones(N, bool); mat = np.zeros(N, np.int32)
    for _ in range(steps):
        idx = np.nonzero(alive)[0]
        if idx.size == 0: break
        p = ro[None] + rd[idx] * dist[idx, None]
        d, m = sdf(p[:, 0], p[:, 1], p[:, 2], t)
        h = d < 0.0015 * dist[idx] + 0.004
        hit[idx[h]] = True; mat[idx[h]] = m[h]
        nh = ~h
        dist[idx[nh]] += d[nh] * k
        far = dist[idx] > maxd
        alive[idx[h | far]] = False
    dist[~hit] = np.inf
    return dist, hit, mat

def normals(sdf, P, t, e=0.008):
    ks = np.array([[1, -1, -1], [-1, -1, 1], [-1, 1, -1], [1, 1, 1]], float)
    n = np.zeros_like(P)
    for kk in ks:
        q = P + kk[None] * e
        d, _ = sdf(q[:, 0], q[:, 1], q[:, 2], t)
        n += kk[None] * d[:, None]
    n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-9
    return n

# ---------- malzemeler ----------
MAT = {
    1: (" :+*#%@&", (0.50, 0.42, 0.36)),   # beton (açık temada seçilsin diye koyu)
    2: (" .,:;%#&",   (0.60, 0.52, 0.45)),   # kaya
    3: (" .-~=~",     (0.35, 0.72, 1.00)),   # su
    4: (",.'`\";",    (0.35, 0.85, 0.40)),   # çimen
    5: (" .:oO0@$",   (0.80, 0.87, 0.97)),   # çelik türbin
    6: (" .:+*#",     (1.00, 0.58, 0.25)),   # bakır
    7: (" .:oO@",     (1.00, 0.32, 0.32)),   # mıknatıs N
    8: (" .:oO@",     (0.35, 0.55, 1.00)),   # mıknatıs S
    9: (" .:-=",      (0.45, 0.50, 0.58)),   # boru içi
    10: (" :=*#%",    (0.40, 0.45, 0.60)),   # bina
    11: (" .,:;",     (0.55, 0.45, 0.35)),   # toprak
    12: (" .:+xX#",   (0.72, 0.74, 0.80)),   # direk çeliği
    13: (" .:-=+",    (0.30, 0.33, 0.40)),   # koyu demir (rotor gövdesi)
    20: (" .:=#%@",   (0.93, 0.30, 0.30)),   # kabin kırmızı
    21: (" .:=#%@",   (0.98, 0.66, 0.12)),   # kabin sarı
    22: (" .:=#%@",   (0.10, 0.66, 0.66)),   # kabin turkuaz
    23: (" .:=#%@",   (0.50, 0.36, 0.85)),   # kabin mor
    24: (" .:-=+#",   (0.17, 0.25, 0.48)),   # lacivert çelik
    25: (" .:+*#@",   (0.18, 0.18, 0.22)),   # lastik
    26: (" .:-=+#",   (0.55, 0.60, 0.68)),   # beton zemin
    27: (",.'`\";",   (0.35, 0.70, 0.35)),   # çimen (açık tema)
    28: (" .:-=+#",   (0.72, 0.50, 0.30)),   # ahşap
    29: (" .:+*#@",   (0.85, 0.66, 0.22)),   # pirinç
    30: (" .:-=+#",   (0.95, 0.88, 0.78)),   # tente krem
    33: ("  .:---",   (0.62, 0.62, 0.72)),   # damalı ikinci ton (boş kare)
    34: (" .:=#%@",   (0.76, 0.19, 0.22)),   # damalı ikinci ton (boya)
    36: (" .:=#%@",   (0.17, 0.25, 0.48)),   # çizgi (dolu lacivert)
    37: ("  ..:::",   (0.86, 0.76, 0.60)),   # boş kare
    35: (" .:=#%@",   (0.07, 0.52, 0.55)),   # damalı ikinci ton (turkuaz)
}
MAT_ORD = {k: ords(v[0]) for k, v in MAT.items()}
MAT_COL = {k: np.array(v[1]) for k, v in MAT.items()}

def shade(scene, cam, t):
    """Sahneyi ızgaraya çiz: (char ord [N], renk [N,3], derinlik [N], bg [N,3])"""
    dist, hit, mat = march(scene.sdf, cam, t, scene.maxd, scene.steps, scene.k)
    ch = np.full(N, 32, np.int32); col = np.zeros((N, 3))
    bg = scene.background(t)
    idx = np.nonzero(hit)[0]
    if idx.size:
        P = cam['ro'][None] + cam['rd'][idx] * dist[idx, None]
        n = normals(scene.sdf, P, t)
        L = scene.light / np.linalg.norm(scene.light)
        diff = np.clip(n @ L, 0, 1)
        rim = np.clip(1 + (n * cam['rd'][idx]).sum(1), 0, 1) ** 3
        b = scene.amb + (1 - scene.amb) * diff + 0.25 * rim
        fog = np.exp(-dist[idx] * scene.fog)
        b = np.clip(b * fog, 0, 1)
        m = mat[idx]
        for k in np.unique(m):
            s = m == k
            r = MAT_ORD[k]; c = MAT_COL[k]
            bb = b[s]
            if k == 3:  # su: dalgalı glif
                wv = 0.5 + 0.5*np.sin(P[s, 0]*1.7 + P[s, 2]*1.1 - t*3.2 + np.sin(P[s, 2]*0.7 + t))
                bb = np.clip(0.25*bb + 0.75*wv*fog[s] + 0.1, 0, 1)
            if k == 4:  # çimen: konuma göre rastgele, rüzgârda salınan
                hh = hash1(np.floor(P[s, 0]*6), np.floor(P[s, 2]*6 + 0.6*np.sin(t*1.5 + P[s, 0]*0.4)))
                gi = (hh * len(r)).astype(int) % len(r)
                ch[idx[s]] = r[gi]
                col[idx[s]] = c[None] * (0.35 + 0.8*bb[:, None]) * (0.7 + 0.5*hh[:, None])
                continue
            if getattr(scene, 'light_theme', False):
                ink = np.clip(0.45 + 0.55*(1 - bb), 0, 1)
                gi = np.clip((1 + ink * (len(r) - 1.01)).astype(int), 1, len(r) - 1)
                ch[idx[s]] = r[gi]
                col[idx[s]] = np.clip(c[None] * (0.95 - 0.40 * ink[:, None]), 0, 1)
                continue
            gi = np.clip((1 + bb * (len(r) - 1.01)).astype(int), 1, len(r) - 1)
            ch[idx[s]] = r[gi]
            col[idx[s]] = np.minimum(c[None] * (0.40 + 1.05 * bb[:, None]), 1)
        ctx = dict(idx=idx, P=P, n=n, mat=m, b=b, t=t, dist=dist)
        scene.post(ch, col, ctx)
        # yüzeylerde kısa süre beliren semboller
        fl = hash1(idx.astype(float), math.floor(t * 9)) > 0.988
        fi = idx[fl]
        ch[fi] = ords("*+'^`")[(hash1(fi.astype(float), 3.1) * 5).astype(int)]
        col[fi] = np.minimum(col[fi] * 1.6 + 0.15, 1) if not getattr(scene, 'light_theme', False) else col[fi] * 0.7
    # parçacıklar
    for P, cs, cc in scene.particles(t):
        if len(P) == 0: continue
        px, py, dd, ok = project(cam, P)
        cx = (px // CW).astype(int); cy = (py // CH).astype(int)
        ok &= (cx >= 0) & (cx < COLS) & (cy >= 0) & (cy < ROWS)
        cell = cy * COLS + cx
        ok &= dd < np.where(ok, dist[np.clip(cell, 0, N-1)], 0) + 0.05
        order = np.argsort(-dd[ok])          # uzaktan yakına
        cl = cell[ok][order]
        ch[cl] = (cs[ok] if np.ndim(cs) else np.full(ok.sum(), cs))[order]
        col[cl] = (cc[ok] if np.ndim(cc) == 2 else np.tile(cc, (ok.sum(), 1)))[order]
        dist[cl] = np.minimum(dist[cl], dd[ok][order])
    return ch, col, dist, bg

# ---------- kare birleştirme ----------
def compose(ch, col, bg, light=False):
    A = ATLAS[ch.reshape(ROWS, COLS)]                       # R,C,CH,CW
    fg = col.reshape(ROWS, COLS, 1, 1, 3)
    bgc = bg.reshape(ROWS, COLS, 1, 1, 3)
    img = bgc + A[..., None] * (fg - bgc)
    img = img.transpose(0, 2, 1, 3, 4).reshape(ROWS*CH, COLS*CW, 3)
    img = np.clip(img * 255, 0, 255).astype(np.uint8)
    im = Image.fromarray(img)
    # parıltı (bloom)
    if light:
        out = np.asarray(im, np.float32) * VIGN_L[..., None]
        return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))
    sm = im.resize((W//4, H//4), Image.BILINEAR).filter(ImageFilter.GaussianBlur(5))
    sm = np.asarray(sm.resize((W, H), Image.BILINEAR), np.float32)
    out = np.asarray(im, np.float32) * 1.12 + 0.7 * sm
    # vinyet
    yy, xx = np.mgrid[0:H, 0:W]
    out *= VIGN[..., None]
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))

_yy, _xx = np.mgrid[0:H, 0:W]
VIGN = (1 - 0.35 * (((_xx - W/2)/(W/2))**2 * 0.6 + ((_yy - H/2)/(H/2))**2 * 0.5)).astype(np.float32)
VIGN_L = (1 - 0.10 * (((_xx - W/2)/(W/2))**2 * 0.6 + ((_yy - H/2)/(H/2))**2 * 0.5)).astype(np.float32)
del _yy, _xx

def sky_bg(t, top=(0.015, 0.02, 0.07), bot=(0.09, 0.045, 0.11)):
    k = (ROW / ROWS)[:, None]
    return np.array(top)[None] * (1 - k) + np.array(bot)[None] * k

def stars(t, ch, col, dist, upto=0.55, dens=0.018):
    """boş gökyüzü hücrelerine göz kırpan yıldızlar (ascii_gaming esintisi)"""
    empty = ~np.isfinite(dist) & (ROW < ROWS * upto) & (ch == 32)
    h = hash1(ROW.astype(float), COL.astype(float), 7.0)
    s = empty & (h < dens)
    tw = 0.5 + 0.5*np.sin(t * (1.5 + 3*h) + h * 40)
    ch[s] = np.where(h[s] < dens * 0.25, ord('*'), np.where(h[s] < dens*0.6, ord('+'), ord('.')))
    col[s] = np.array([0.85, 0.9, 1.0])[None] * (0.3 + 0.7*tw[s, None])
