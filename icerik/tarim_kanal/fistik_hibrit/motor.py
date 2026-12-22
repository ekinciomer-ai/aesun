"""Tarım Lab · hibrit bölüm motoru (1920x1080, 30 fps): kâğıt zeminli harita/grafik + kendi 3D sahnemiz + gerçek görüntü."""
import json, math, os, subprocess, re, sys
import numpy as np, cv2, cairocffi as cairo
W, H, FPS = 1920, 1080, 30
INK, KAG, TUR, YES, KIR, MAV, SAR = (.16, .10, .06), (.957, .918, .835), (.91, .48, .10), (.25, .49, .23), (.80, .22, .16), (.16, .45, .62), (1, .82, .16)
BLD = cairo.ToyFontFace('Inter', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); NRM = cairo.ToyFontFace('Inter', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
def cl(x, a=0., b=1.): return min(b, max(a, x))
def ez(x): x = cl(x); return 1-(1-x)**3
def pop(x): x = cl(x); return 1+2.2*(x-1)**3+1.2*(x-1)**2 if x < 1 else 1
def an(t, a, d=.5): return ez((t-a)/d)
def tl(s): return f'{s:,.0f}'.replace(',', '.')
# ---- metin
def yaz(c, s, x, y, sz, col=INK, ank='l', a=1, f=BLD, dis=0, dcol=(0, 0, 0)):
    c.set_font_face(f); c.set_font_size(sz); w = c.text_extents(s)[4]; x -= w/2 if ank == 'c' else w if ank == 'r' else 0
    c.move_to(x, y)
    if dis: c.text_path(s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(*dcol, .9*a); c.set_line_width(dis); c.stroke_preserve(); c.set_source_rgba(*col, a); c.fill()
    else: c.set_source_rgba(*col, a); c.show_text(s)
    c.new_path(); return w
def rr(c, x, y, w, h, r):
    c.new_sub_path(); c.arc(x+w-r, y+r, r, -math.pi/2, 0); c.arc(x+w-r, y+h-r, r, 0, math.pi/2); c.arc(x+r, y+h-r, r, math.pi/2, math.pi); c.arc(x+r, y+r, r, math.pi, 1.5*math.pi); c.close_path()
def kutu(c, x, y, w, h, col, r=18, a=1): rr(c, x, y, w, h, r); c.set_source_rgba(*col, a); c.fill()
# ---- kâğıt zemin
rng = np.random.default_rng(2)
_g = cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), 1.1)*7 + cv2.resize(cv2.GaussianBlur(rng.normal(0, 1, (H//8, W//8)).astype(np.float32), (0, 0), 6), (W, H))*34
yy, xx = np.mgrid[0:H, 0:W]; vig = 1-.16*(((xx-W/2)/(W/2))**2+((yy-H/2)/(H/2))**2)/2
KAGIT = np.clip((np.array(KAG[::-1])*255)[None, None]*vig[..., None]+_g[..., None], 0, 255).astype(np.uint8)
def kagit(): return KAGIT.copy()
# ---- görüntü kaynakları
class Klip:
    def __init__(s, yol, bas=0., hiz=1.): s.c = cv2.VideoCapture(yol); s.f = s.c.get(cv2.CAP_PROP_FPS) or 30; s.n = int(s.c.get(cv2.CAP_PROP_FRAME_COUNT)); s.b, s.h, s.i, s.k = bas, hiz, -1, None; assert s.n > 0, yol
    def al(s, t):
        i = min(s.n-1, int((s.b+t*s.h)*s.f))
        if i < s.i or i-s.i > 90: s.c.set(cv2.CAP_PROP_POS_FRAMES, i); s.i = i-1
        while s.i < i:
            ok, k = s.c.read(); s.i += 1
            if ok: s.k = k
            else: break
        return s.k
UC = os.environ.get('UC', '/tmp/ham_son.mp4')
def tam(k, z=1., dx=0, dy=0):               # tam ekran, yavaş yakınlaşma
    h, w = k.shape[:2]; s = max(W/w, H/h)*z; M = np.float32([[s, 0, W/2-(w/2+dx*w)*s], [0, s, H/2-(h/2+dy*h)*s]]); return cv2.warpAffine(k, M, (W, H), flags=cv2.INTER_LINEAR if s < 1.6 else cv2.INTER_CUBIC)
def renk(k):                                # gerçek görüntüyü canlandır
    h = cv2.cvtColor(k, cv2.COLOR_BGR2HSV); h[..., 1] = cv2.convertScaleAbs(h[..., 1], alpha=1.16); return cv2.convertScaleAbs(cv2.cvtColor(h, cv2.COLOR_HSV2BGR), alpha=1.05, beta=-4)
def dikey(k, sag=True, ph=940):              # dikey 3D sahneyi çerçeve içinde göster, zemini aynı görüntünün bulanığı
    z = cv2.GaussianBlur(cv2.resize(k[500:1108], (480, 270)), (0, 0), 14); z = cv2.convertScaleAbs(cv2.resize(z, (W, H)), alpha=.42); pw = ph*1080//1920; x = W-pw-120 if sag else 120; y = (H-ph)//2-10
    p = cv2.resize(k, (pw, ph), interpolation=cv2.INTER_AREA); z[y-6:y+ph+6, x-6:x+pw+6] = (213, 234, 244); z[y:y+ph, x:x+pw] = p; return z, (x, y, pw, ph)
def yuzey(a): 
    b = np.ascontiguousarray(np.dstack([a, np.full(a.shape[:2], 255, np.uint8)])); s = cairo.ImageSurface.create_for_data(memoryview(b).cast('B'), cairo.FORMAT_RGB24, W, H, W*4); return b, s, cairo.Context(s)
# ---- haritalar
def halkalar(g): return [p[0] for p in (g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']])]
TRJ = [(f['properties']['name'], [np.array(r, float) for r in halkalar(f['geometry'])]) for f in json.load(open('tr.json'))['features']]
WJ = [(f['properties']['ADMIN'], [np.array(r, float) for r in halkalar(f['geometry'])]) for f in json.load(open('dunya.json'))['features'] if f['properties']['ADMIN'] != 'Antarctica']
def trp(p, s=72., ox=60., oy=150.): return ox+(p[..., 0]-25.6)*s*math.cos(math.radians(39)), oy+(42.4-p[..., 1])*s
def wp(p, s=4.75, ox=0., oy=0.): return ox+W/2+(p[..., 0]-12)*s*1.0, oy+(84-p[..., 1])*s*1.08
def yolciz(c, rs, pr):
    for r in rs:
        x, y = pr(r); c.move_to(x[0], y[0]); [c.line_to(a, b) for a, b in zip(x[1:], y[1:])]; c.close_path()
def merkez(rs, pr): r = max(rs, key=len); x, y = pr(r); return (x.min()+x.max())/2, (y.min()+y.max())/2
def mix(a, b, q): return tuple(i*(1-q)+j*q for i, j in zip(a, b))
# ---- başlık, kaynak, altyazı
def baslik(c, s, t, alt=None, col=INK, y=108):
    a = an(t, .1, .5); c.save(); c.rectangle(0, 0, W, y+30); c.clip(); w = yaz(c, s, 90, y+70*(1-a), 64, col, a=a); c.restore()
    kutu(c, 90, y+22, (150)*a, 9, TUR, 4)
    if alt: yaz(c, alt, 90, y+76, 32, col, a=.75*an(t, .4), f=NRM)
def kaynak(c, s, col=INK, a=.62):
    if col == (1, 1, 1): c.set_font_face(NRM); c.set_font_size(24); w = c.text_extents(s)[4]+4; kutu(c, W-66-w, 18, w+32, 42, (.10, .07, .04), 10, .72); yaz(c, s, W-50, 48, 24, col, 'r', .95, NRM)
    else: yaz(c, 'Kaynak: '+s, W-60, 48, 24, col, 'r', a, NRM)
def serit(c, s, t, alt=None, t0=.35):        # gerçek görüntü üstünde bilgi bandı
    a = an(t, t0, .45)
    if a <= 0: return
    c.set_font_face(BLD); c.set_font_size(58); w = c.text_extents(s)[4]; c.set_font_face(NRM); c.set_font_size(32); w = max(w, c.text_extents(alt or '')[4])+80; h = 160 if alt else 110; y = 110
    c.save(); c.rectangle(90, y, w*a, h); c.clip(); kutu(c, 90, y, w, h, (.10, .07, .04), 14, .80); c.rectangle(90, y, 12, h); c.set_source_rgb(*TUR); c.fill(); yaz(c, s, 130, y+72, 58, (1, 1, 1)); alt and yaz(c, alt, 130, y+126, 32, (1, .93, .80), f=NRM); c.restore()
def sayac(c, s, alt, x, y, t, t0, col=SAR, sz=150):
    a = cl((t-t0)/.35)
    if a <= 0: return
    c.save(); c.translate(x, y); k = pop(a); c.scale(k, k); yaz(c, s, 0, 0, sz, col, 'c', dis=22, dcol=(.08, .05, .03)); yaz(c, alt, 0, 62, 42, (1, 1, 1), 'c', dis=12, dcol=(.08, .05, .03)); c.restore()
def altyazi(c, parca, t):
    for a, b, s in parca:
        if a <= t < b:
            c.set_font_face(BLD); c.set_font_size(46); w = c.text_extents(s)[4]+64; kutu(c, W/2-w/2, H-118, w, 78, (.08, .05, .03), 16, .82); yaz(c, s, W/2, H-63, 46, (1, 1, 1), 'c'); return
def cubuk(c, x, y, w, h, q, col, zem=(.86, .80, .68)): kutu(c, x, y, w, h, zem, h/2); q > .004 and kutu(c, x, y, max(h, w*q), h, col, h/2)
