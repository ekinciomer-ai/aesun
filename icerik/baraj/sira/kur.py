"""Sıralama videosu kurgusu: uydu uçuşları + cairo bilgi katmanı + ses → tek mp4 (1080x1920, 24 fps).
python3 kur.py <seri> <vo_klasörü (G.wav, S5.wav..)> <çıkış.mp4> [uçuş_klasörü (ucus-<k>/ucus.mp4)] [kare_listesi_test]"""
import sys, os, json, math, subprocess
import numpy as np, cairocffi as cairo
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import metin as M
KOK = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1080, 1920, 24
F = "Montserrat"; B, NW = cairo.FONT_WEIGHT_BOLD, cairo.FONT_WEIGHT_NORMAL
ACC = (1.0, .78, .18); BEY = (1, 1, 1); GRI = (.72, .76, .82); KOY = (.03, .06, .11); MAV = (.35, .68, .95)
ez = lambda x: 0. if x <= 0 else 1. if x >= 1 else x * x * (3 - 2 * x)
def seg(t, a, b): return ez((t - a) / (b - a))
def bk(x):  # geri sekme (slam)
    if x <= 0: return 0.
    if x >= 1: return 1.
    c = 1.7; x -= 1; return 1 + (c + 1) * x ** 3 + c * x ** 2

seri = sys.argv[1]; VO = sys.argv[2]; OUT = sys.argv[3]; UC = sys.argv[4] if len(sys.argv) > 4 else ''
TEST = [int(x) for x in sys.argv[5].split(',')] if len(sys.argv) > 5 and sys.argv[5] else []
S = M.SERI[seri]; L = S['liste']; REF = S['ref']; OL = S['olcu']
PAR = {a: m for a, t, m in S['parcalar']}
REFE = S.get('refe')
for e in L + ([REFE] if REFE else []):
    try: mj = json.load(open(os.path.join(KOK, e['k'], 'meta.json'))); e['lat'], e['lon'] = mj['lat'], mj['lon']
    except Exception: e['lat'], e['lon'] = 30., 100.
REFLL = (REFE['lat'], REFE['lon']) if REFE else (37.4817, 38.3175)
ON = S.get('ondalik', 0)
def fmt(v, son=False):
    """Türkçe sayı: binlik nokta, ondalık virgül"""
    x = f'{v:,.{ON}f}' if (son or ON == 0) else f'{v:,.{ON}f}'
    return x.replace(',', '§').replace('.', ',').replace('§', '.')
GIR = S.get('giris', ('DÜNYANIN', 'EN YÜKSEK', '5 BARAJI')); KIY = S.get('kiyas', 'YÜKSEKLİK KIYASI')

def sure(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
ADLAR = [p[0] for p in S['parcalar']]
# bölüm → kayıt: G/K: None, Y: Türkiye referansı (-1), S#: L indeksi
IDX = {a: (-1 if a == 'Y' else len(L) - int(a[1:]) if a.startswith('S') else None) for a in ADLAR}
def kayit(i): return REFE if i == -1 else L[i]
VD = [sure(os.path.join(VO, a + '.wav')) for a in ADLAR]
DUR = [round(v + .7, 2) for v in VD]; DUR[0] += .3; DUR[-1] += 1.6
SEGS = np.concatenate([[0], np.cumsum(DUR)]); T = float(SEGS[-1]); NF = int(round(T * FPS))
json.dump(dict(adlar=ADLAR, dur=DUR, vo=VD), open(os.path.join(VO, 'zaman.json'), 'w'))

# ---- dünya haritası ----
DUNYA = json.load(open(os.path.join(KOK, '..', 'ov', 'harita_dunya.json')))
def poligonlar(g):
    if g['type'] == 'Polygon': return [g['coordinates']]
    return g['coordinates']
def harita(cr, x0, y0, w, h, lon0, lon1, lat0, lat1, a=1., kara=(.16, .22, .30), deniz=(.05, .09, .15), cizgi=(.32, .42, .55)):
    cr.save(); cr.rectangle(x0, y0, w, h); cr.clip()
    cr.set_source_rgba(*deniz, a); cr.paint()
    P = lambda lo, la: (x0 + (lo - lon0) / (lon1 - lon0) * w, y0 + (lat1 - la) / (lat1 - lat0) * h)
    for ul in DUNYA:
        for pg in poligonlar(ul['g']):
            r = pg[0]
            if max(p[0] for p in r) - min(p[0] for p in r) > 200: r = [(p[0] + 360 if p[0] < 0 else p[0], p[1]) for p in r]
            if max(p[0] for p in r) < lon0 - 5 or min(p[0] for p in r) > lon1 + 5: continue
            cr.move_to(*P(*r[0]))
            for p in r[1:]: cr.line_to(*P(*p))
            cr.close_path()
            cr.set_source_rgba(*kara, a); cr.fill_preserve(); cr.set_source_rgba(*cizgi, a * .8); cr.set_line_width(1.2); cr.stroke()
    cr.restore(); return P

def yazi(cr, s, x, y, sz, col=BEY, a=1., w=B, hiza=0, golge=True):
    if a <= 0: return 0
    cr.select_font_face(F, cairo.FONT_SLANT_NORMAL, w); cr.set_font_size(sz)
    ex = cr.text_extents(s); xx = x - ex[4] * (.5 if hiza == 1 else 1. if hiza == 2 else 0)
    if golge:
        cr.move_to(xx, y); cr.text_path(s); cr.set_source_rgba(0, 0, 0, .55 * a); cr.set_line_width(max(3, sz * .09)); cr.set_line_join(1); cr.stroke()
    cr.set_source_rgba(*col, a); cr.move_to(xx, y); cr.show_text(s); return ex[4]

def kutu(cr, x, y, w, h, r, col, a):
    cr.new_sub_path(); cr.arc(x + w - r, y + r, r, -math.pi / 2, 0); cr.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    cr.arc(x + r, y + h - r, r, math.pi / 2, math.pi); cr.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); cr.close_path()
    cr.set_source_rgba(*col, a); cr.fill()

def gradyan(cr):
    g = cairo.LinearGradient(0, 0, 0, 760); g.add_color_stop_rgba(0, 0, 0, 0, .62); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    cr.rectangle(0, 0, W, 760); cr.set_source(g); cr.fill()
    g = cairo.LinearGradient(0, 1050, 0, H); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(.35, 0, 0, 0, .55); g.add_color_stop_rgba(1, 0, 0, 0, .7)
    cr.rectangle(0, 1050, W, H - 1050); cr.set_source(g); cr.fill()

def altyazi(cr, metin_, t, d):
    """kelime kelime: metni 3-5 kelimelik öbeklere böl, karakter oranına göre zamanla"""
    k = metin_.split(); ob = []; cur = []
    for w_ in k:
        cur.append(w_)
        if len(cur) >= 4 or w_[-1] in '.?!:,' and len(cur) >= 2: ob.append(cur); cur = []
    if cur: ob.append(cur)
    uz = [sum(len(x) + 1 for x in o) for o in ob]; tt = np.concatenate([[0], np.cumsum(uz)]) / sum(uz) * d
    i = int(np.searchsorted(tt, t, 'right') - 1)
    if i < 0 or i >= len(ob) or t > d + .3: return
    s = ' '.join(ob[i]); a = seg(t, tt[i], tt[i] + .12)
    cr.select_font_face(F, cairo.FONT_SLANT_NORMAL, B); sz = 58
    cr.set_font_size(sz)
    while cr.text_extents(s)[4] > W - 120 and sz > 36: sz -= 2; cr.set_font_size(sz)
    # aktif kelime vurgusu
    ws = ob[i]; wt = np.concatenate([[0], np.cumsum([len(x) + 1 for x in ws])]) / sum(len(x) + 1 for x in ws) * (tt[i + 1] - tt[i]) + tt[i]
    j = int(np.clip(np.searchsorted(wt, t, 'right') - 1, 0, len(ws) - 1))
    tot = cr.text_extents(s)[4]; x = W / 2 - tot / 2; y = 1560
    sp = cr.text_extents(' ')[4]
    for n, w_ in enumerate(ws):
        col = ACC if n == j else BEY
        cr.move_to(x, y); cr.text_path(w_); cr.set_source_rgba(0, 0, 0, .8 * a); cr.set_line_width(8); cr.set_line_join(1); cr.stroke()
        cr.set_source_rgba(*col, a); cr.move_to(x, y); cr.show_text(w_)
        x += cr.text_extents(w_)[4] + sp + (cr.text_extents(w_ + ' ')[4] - cr.text_extents(w_)[4] - sp)

def ekran(m):
    for a, b in S.get('ekran', {}).items(): m = m.replace(a, b)
    return m
MAXD = max([e['d'] for e in L] + ([S['gelecek'][1]] if S.get('gelecek') else []))
def cubuklar(cr, t, aktif, acilan, a=1.):
    """kıyas: Atatürk + açılan barajlar, yatay çubuk"""
    satir = [(REF[0], REF[1], MAV if aktif == -1 else GRI, aktif == -1)] + [(L[i]['ad'].replace(' Barajı', ''), L[i]['d'], ACC if i == aktif else (.95, .95, .95), i == aktif) for i in acilan]
    n = len(satir); x0, y0, w = 60, 1170, 960; rh = 46; h = 64 + n * rh
    kutu(cr, x0 - 20, y0 - 50, w + 40, h, 22, KOY, .62 * a)
    yazi(cr, KIY, x0, y0 - 10, 26, GRI, a, golge=False)
    for r, (ad, d, col, akt) in enumerate(satir):
        y = y0 + 22 + r * rh; g = seg(t, .25 + r * .06, 1.1 + r * .06) if akt else 1.
        bw = (w - 300) * d / (MAXD * 1.02) * g
        yazi(cr, ad, x0, y + 24, 27, col, a, w=B if akt else NW, golge=False)
        kutu(cr, x0 + 250, y + 2, max(6, bw), 28, 8, col, (.95 if akt else .55) * a)
        yazi(cr, f'{fmt(d * g)} {OL}', x0 + 262 + bw, y + 26, 27, col, a, golge=False)

def konum(cr, e, a):
    x0, y0, w, h = 770, 470, 250, 170
    kutu(cr, x0 - 6, y0 - 6, w + 12, h + 12, 14, KOY, .7 * a)
    lo0, la0 = e['lon'] - 40, e['lat'] - 20
    P = harita(cr, x0, y0, w, h, lo0, lo0 + 80, la0, la0 + 54, a)
    px, py = P(e['lon'], e['lat']); rx, ry = P(REFLL[1], REFLL[0])
    cr.set_source_rgba(*GRI, a); cr.new_sub_path(); cr.arc(rx, ry, 4, 0, 7); cr.fill()
    cr.set_source_rgba(*ACC, a); cr.new_sub_path(); cr.arc(px, py, 7, 0, 7); cr.fill()
    cr.set_source_rgba(*ACC, a * .5); cr.set_line_width(2); cr.new_sub_path(); cr.arc(px, py, 14, 0, 7); cr.stroke()

def giris(cr, t, d):
    lo0, lo1 = 22 - 6 * seg(t, 0, d), 118 + 2 * seg(t, 0, d); la0, la1 = 8, 56
    hh = (H - 300) * .62; y0 = 520
    P = harita(cr, -40, y0, W + 80, hh, lo0, lo1, la0, la1)
    cr.rectangle(0, 0, W, y0); cr.set_source_rgb(*(.05, .09, .15)); cr.fill()
    cr.rectangle(0, y0 + hh, W, H); cr.set_source_rgb(*(.05, .09, .15)); cr.fill()
    yazi(cr, GIR[0], W / 2, 250, 64, GRI, seg(t, 0, .4), hiza=1)
    yazi(cr, GIR[1], W / 2, 345, 96 if len(GIR[1]) < 14 else 80, BEY, seg(t, .15, .55), hiza=1)
    yazi(cr, GIR[2], W / 2, 455, 110 if len(GIR[2]) < 12 else 84, ACC, seg(t, .3, .7), hiza=1)
    rx, ry = P(REFLL[1], REFLL[0]); g = seg(t, 1.2, 1.8)
    if g > 0:
        cr.set_source_rgba(*MAV, g); cr.new_sub_path(); cr.arc(rx, ry, 9, 0, 7); cr.fill()
        cr.set_source_rgba(*MAV, g * (1 - (t * 1.2 % 1))); cr.set_line_width(3); cr.new_sub_path(); cr.arc(rx, ry, 10 + 30 * (t * 1.2 % 1), 0, 7); cr.stroke()
        yazi(cr, REF[0], rx + 18, ry - 14, 32, BEY, g); yazi(cr, f'{fmt(REF[1])} {OL}', rx + 18, ry + 26, 32, MAV, g)
    for i, e in enumerate(L):
        g = seg(t, d * .55 + i * .22, d * .55 + i * .22 + .3)
        if g <= 0: continue
        px, py = P(e['lon'], e['lat']); rr = 10 * bk(g)
        cr.set_source_rgba(*ACC, g); cr.new_sub_path(); cr.arc(px, py, rr, 0, 7); cr.fill()
        yazi(cr, '?', px + (14 if i % 2 else -34), py - 12 - 18 * (i % 3), 40, ACC, g)
    altyazi(cr, ekran(PAR['G']), t - .1, VD[0])
    yazi(cr, 'Kaynak: resmî proje verileri · Harita: Natural Earth', W / 2, 1880, 20, GRI, .7, NW, 1, False)

def sira_kat(cr, t, d, i):
    e = kayit(i); rank = len(L) - i
    gradyan(cr)
    kutu(cr, W / 2 - 300, 120, 600, 56, 28, KOY, .72); yazi(cr, S['baslik'], W / 2, 158, 26, BEY, 1, hiza=1, golge=False)
    g = bk(seg(t, 0, .45)); a = seg(t, 0, .2)
    cr.save(); cr.translate(60, 400); cr.scale(.6 + .4 * g, .6 + .4 * g)
    if i == -1: yazi(cr, 'TR', 0, 0, 190, MAV, a)
    else: yazi(cr, f'#{rank}', 0, 0, 190, ACC, a)
    cr.restore()
    yazi(cr, e['ad'], 345, 300, 58 if len(e['ad']) < 18 else 50, BEY, seg(t, .2, .5))
    yazi(cr, e['yer'], 345, 356, 32, GRI, seg(t, .3, .6), NW)
    v = e['d'] * seg(t, .5, 1.8)
    BS = 150 if len(fmt(e['d'])) <= 4 else 126
    yazi(cr, fmt(v), 60, 590, BS, BEY, seg(t, .4, .6))
    cr.select_font_face(F, cairo.FONT_SLANT_NORMAL, B); cr.set_font_size(BS); vw = cr.text_extents(fmt(e['d']))[4]
    yazi(cr, OL, 80 + vw, 590, 70, ACC, seg(t, .4, .6))
    ca = seg(t, 1.0, 1.4)
    if ca > 0:
        cr.select_font_face(F, cairo.FONT_SLANT_NORMAL, B); cr.set_font_size(28)
        for n, s in enumerate([e['tip'], str(e['yil'])]):
            ww = cr.text_extents(s)[4] + 36; x = 60 + (0 if n == 0 else cr.text_extents(e['tip'])[4] + 36 + 14)
            kutu(cr, x, 625, ww, 50, 25, ACC if n else KOY, (.9 if n else .7) * ca)
            yazi(cr, s, x + 18, 660, 28, KOY if n else BEY, ca, golge=False)
    konum(cr, e, seg(t, .6, 1.0))
    cubuklar(cr, t, i, list(range(0, i + 1)) if i >= 0 else [], seg(t, .2, .6))
    if i >= 0: yazi(cr, S.get('fark', '+{f}').format(f=fmt(e['d'] - REF[1])), W / 2, 1100, 40, ACC, seg(t, 1.6, 2.0), hiza=1)
    else: yazi(cr, "TÜRKİYE'NİN EN YÜKSEĞİ", W / 2, 1100, 40, MAV, seg(t, 1.0, 1.4), hiza=1)
    j = ADLAR.index('Y') if i == -1 else ADLAR.index(f'S{rank}')
    altyazi(cr, ekran(PAR[ADLAR[j]]), t - .1, VD[j])
    yazi(cr, f"Görüntü: {UY.get(e['k'], 'Contains modified Copernicus Sentinel data')} · Arazi: Copernicus DEM GLO-30", W / 2, 1890, 19, GRI, .75, NW, 1, False)

def isaret(cr, x, y, t, d):
    a = seg(t, 2.2, 2.6) * (1 - seg(t, d - .8, d - .3))
    if a <= 0 or not (40 < x < W - 40 and 680 < y < 1040): return
    ph = (t * .9) % 1
    cr.new_sub_path(); cr.arc(x, y, 12, 0, 7); cr.set_source_rgba(*ACC, a); cr.set_line_width(4); cr.stroke()
    cr.new_sub_path(); cr.arc(x, y, 14 + 40 * ph, 0, 7); cr.set_source_rgba(*ACC, a * (1 - ph)); cr.set_line_width(3); cr.stroke()
    cr.move_to(x, y - 16); cr.line_to(x, y - 70); cr.set_source_rgba(*ACC, a); cr.set_line_width(3); cr.stroke()
    kutu(cr, x - 82, y - 116, 164, 46, 23, ACC, a); yazi(cr, 'BARAJ SETİ', x, y - 84, 24, KOY, a, hiza=1, golge=False)

def kapanis(cr, t, d):
    cr.set_source_rgba(.03, .06, .11, .82 * seg(t, 0, .5)); cr.paint()
    a = seg(t, .2, .7)
    yazi(cr, 'SON SIRALAMA', W / 2, 250, 44, GRI, a, hiza=1)
    satir = [(REF[0].replace(' Barajı', ''), REF[1], MAV)] + [(e['ad'].replace(' Barajı', ''), e['d'], ACC if n == len(L) - 1 else BEY) for n, e in enumerate(L)]
    if S.get('gelecek'): satir.append((S['gelecek'][0], S['gelecek'][1], GRI))
    n = len(satir); x0 = 90; bw = (W - 2 * x0) / n; zemin = 1250; olc = 820 / MAXD
    for k, (ad, dd, col) in enumerate(satir):
        g = seg(t, .3 + k * .15, 1.1 + k * .15); hh = dd * olc * g; x = x0 + k * bw + 12; ww = bw - 24
        cr.move_to(x, zemin); cr.line_to(x + ww * .18, zemin - hh); cr.line_to(x + ww * .82, zemin - hh); cr.line_to(x + ww, zemin); cr.close_path()
        cr.set_source_rgba(*col, .9 * g); cr.fill()
        tx = fmt(dd * g); yazi(cr, tx, x + ww / 2, zemin - hh - 16, 34 if len(tx) <= 5 else 27, col, g, hiza=1)
        cr.save(); cr.translate(x + ww / 2 + 11, zemin - 24); cr.rotate(-math.pi / 2)
        cr.rectangle(0, -40, max(0, hh - 34), 60); cr.clip()
        yazi(cr, ad, 0, 0, 30, KOY, g, golge=False); cr.restore()
    yazi(cr, S['kapanis'].get('baslik', ''), W / 2, 1375, 52, ACC, seg(t, 1.6, 2.1), hiza=1)
    altyazi(cr, ekran(PAR['K']), t - .1, VD[-1])
    yazi(cr, S['kapanis']['cta'], W / 2, 1700, 44, BEY, seg(t, VD[-1] * .55, VD[-1] * .55 + .5), hiza=1)
    yazi(cr, 'Yorumlara yaz!', W / 2, 1770, 48, ACC, seg(t, VD[-1] * .7, VD[-1] * .7 + .5), hiza=1)

UY = {}
for e in L:
    try: UY[e['k']] = json.load(open(os.path.join(KOK, e['k'], 'uydu.json')))['atif']
    except Exception: pass

# ---- arka plan kaynakları ----
class Kaynak:
    """uçuş mp4'ü (varsa) ya da uydu.jpg üzerinde yavaş yakınlaşma"""
    def __init__(s, e, d):
        s.e = e; s.d = d; s.p = None; f = os.path.join(UC, f"ucus-{e['k']}", 'ucus.mp4') if UC else ''
        s.n = 0
        s.ek = {}
        try: s.ek = json.load(open(os.path.join(UC, f"ucus-{e['k']}", 'baraj_ekran.json')))
        except Exception: pass
        if f and os.path.exists(f):
            s.olc = min(1., sure(f) / max(d, .1))   # uçuş bölümden kısaysa yavaşlat, donmasın
            s.p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-i', f, '-vf', f'scale={W}:{H}:flags=lanczos,eq=saturation=1.06', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-'], stdout=subprocess.PIPE)
            s.son = None
        else:
            from PIL import Image
            im = Image.open(os.path.join(KOK, e['k'], 'uydu.jpg')).convert('RGB'); s.im = im
    def kare(s, t):
        if s.p is not None:
            while s.n <= int(t * s.olc * FPS):
                b = s.p.stdout.read(W * H * 4)
                if len(b) < W * H * 4: break
                s.son = b; s.n += 1
            return bytearray(s.son) if s.son is not None else bytearray(W * H * 4)
        from PIL import Image
        z = 1.0 + .25 * t / s.d; sw, sh = s.im.size; cw = sw / 2.2 / z; ch = cw * H / W
        box = (sw / 2 - cw / 2, sh / 2 - ch / 2, sw / 2 + cw / 2, sh / 2 + ch / 2)
        r = s.im.resize((W, H), Image.BILINEAR, box=box)
        a = np.asarray(r)[:, :, ::-1]; o = np.empty((H, W, 4), np.uint8); o[:, :, :3] = a; o[:, :, 3] = 255
        return bytearray(o.tobytes())

kaynak = {}
def ciz(f):
    t = f / FPS; si = int(np.searchsorted(SEGS, t, 'right') - 1); si = min(si, len(DUR) - 1); tl = t - SEGS[si]
    if si == 0:
        buf = bytearray(W * H * 4)
    elif IDX[ADLAR[si]] is not None:
        i = IDX[ADLAR[si]]
        if i not in kaynak: kaynak[i] = Kaynak(kayit(i), DUR[si])
        buf = kaynak[i].kare(tl)
    else:
        i = len(L) - 1
        if i not in kaynak: kaynak[i] = Kaynak(L[i], DUR[si])
        buf = kaynak[i].kare(min(tl + DUR[si - 1], DUR[si - 1] + 6))
    srf = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_RGB24, W, H, W * 4); cr = cairo.Context(srf)
    if si == 0: giris(cr, tl, DUR[0])
    elif IDX[ADLAR[si]] is not None:
        i = IDX[ADLAR[si]]; ek = kaynak[i].ek.get(str(int(tl * FPS) + 1))
        if ek: isaret(cr, ek[0] * W, ek[1] * H, tl, DUR[si])
        sira_kat(cr, tl, DUR[si], i)
    else: kapanis(cr, tl, DUR[si])
    # bölüm geçişi: kısa beyaz parlama
    if si > 0 and tl < .12: cr.set_source_rgba(1, 1, 1, .55 * (1 - tl / .12)); cr.paint()
    srf.flush(); return buf

if TEST:
    from PIL import Image
    for f in TEST:
        b = ciz(f); a = np.frombuffer(bytes(b), np.uint8).reshape(H, W, 4)[:, :, 2::-1]
        Image.fromarray(a).save(os.path.join(os.path.dirname(OUT) or '.', f'test_{f:05d}.jpg'), quality=85)
    print('test', TEST, 'T', T); sys.exit()
p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                      '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', OUT + '.video.mp4'], stdin=subprocess.PIPE)
for f in range(NF): p.stdin.write(ciz(f))
p.stdin.close(); p.wait()
print(json.dumps(dict(T=T, dur=DUR)))
