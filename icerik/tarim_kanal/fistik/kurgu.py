"""Kurgu: ham.mp4 + ses parçaları + fon + efekt → yazılı, sesli 1080x1920. kullanım: kurgu.py ham.mp4 ses_klasoru fon.mp3 konum.json cikti.mp4 [k1,k2 kare testi]"""
import sys, json, math, subprocess, os, re
import numpy as np, cv2, cairocffi as cairo
from scipy.signal import butter, sosfilt
HAM, SES, FON, KON, OUT = sys.argv[1:6]; TEST = [int(x) for x in sys.argv[6].split(',')] if len(sys.argv) > 6 else None
FPS = 24; W, H = 1080, 1920; SR = 48000
D = json.load(open('dur.json')); KD = list(D); K0 = np.r_[0, np.cumsum(KD)]; PT = json.load(open(KON))
CEV = {'MEYVESİNİ': ('THIS PLANT', 'ESTA PLANTA'), 'TOPRAĞA GÖMEN BİTKİ': ('BURIES ITS FRUIT', 'ENTIERRA SU FRUTO'), 'KÖK': ('ROOT', 'RAÍZ'), 'BAKLAGİL': ('LEGUME', 'LEGUMBRE'), 'nohut · fasulye · yer fıstığı': ('beans · chickpeas · peanuts', 'frijol · garbanzo · cacahuate'), 'SABAH: AÇAR': ('MORNING: OPENS', 'MAÑANA: ABRE'), 'KISA SÜREDE: SOLAR': ('SOON: FADES', 'PRONTO: SE MARCHITA'), 'GİNOFOR': ('PEG', 'GINÓFORO'), '2 cm': ('1 in', '2 cm'), '8 cm': ('3 in', '8 cm'), 'KARANLIKTA DURUR': ('STOPS IN THE DARK', 'DEJA DE BAJAR'), 'KABUK': ('SHELL', 'CÁSCARA'), 'FISTIK': ('PEANUT', 'CACAHUATE'), 'KURUR': ('DRIES UP', 'SE SECA'), 'KALSİYUM': ('CALCIUM', 'CALCIO'), 'topraktan doğrudan kabuğa': ('from soil straight to shell', 'del suelo a la cáscara'), 'BOŞ KABUK': ('EMPTY SHELL', 'CÁSCARA VACÍA'), 'TOPRAĞI GEVŞET': ('LOOSEN THE SOIL', 'AFLOJA LA TIERRA'), 'YOLU AÇILIR': ('PATH IS CLEAR', 'CAMINO LIBRE')}
DIL = os.environ.get('DIL', 'tr'); L_ = lambda x: x if DIL == 'tr' else CEV[x][DIL == 'es']
ON = .12                                         # ses, bölüm başından bu kadar sonra
IS = json.load(open(os.environ.get('METIN', 'metin.json')))
def oku(p):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout; return np.frombuffer(r, np.float32).copy()
def kirp(x):
    e = np.convolve(np.abs(x), np.ones(480)/480, 'same'); k = np.where(e > .012)[0]; return x[max(0, k[0]-960):k[-1]+2400] if len(k) else x
SESL = [kirp(oku(f'{SES}/S{i+1:02d}.mp3')) for i in range(10)] if SES != 'yok' else [np.zeros(int((d-.35)*SR)) for d in D]
if DIL != 'tr': D = [round(max(len(x)/SR+.38, .8*k)*FPS)/FPS for x, k in zip(SESL, KD)]; D[9] = max(D[9], 5.); print('süreler', [round(d, 2) for d in D])   # diğer dillerde 3D sahne süresi sese uyar
T0 = np.r_[0, np.cumsum(D)]; TOT = T0[-1]; NF = int(round(TOT*FPS))
def kaynak_kare(f): t = (f-1)/FPS; i = min(9, int(np.searchsorted(T0, t+1e-6, 'right')-1)); return min((K0[i]+(t-T0[i])/D[i]*KD[i])*FPS+1, len(PT))   # çıktı karesi -> 3D film karesi (kesirli)
# ses bölümden uzunsa hafif hızlandır; başlangıç, önceki cümle bitmeden gelmesin
def hizla(x, k):
    x.astype(np.float32).tofile('/tmp/h.f32'); q = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '/tmp/h.f32', '-af', f'atempo={k:.4f}', '-f', 'f32le', '-'], capture_output=True).stdout; return np.frombuffer(q, np.float32).copy()
topk = sum(len(x) for x in SESL)/SR/(TOT-1.6) if SES != 'yok' else 1; print('ses/süre', round(topk, 3))
BAS = []; son_ = 0
for i in range(10):
    k = max(topk if topk > 1 else 1, len(SESL[i])/SR/(D[i]+.35)); 
    if SES != 'yok' and k > 1.01: SESL[i] = hizla(SESL[i], min(k, 1.18)); print('bölüm', i+1, 'hız', round(k, 3))
    b = max(T0[i]+ON, son_+.10); BAS.append(b); son_ = b+len(SESL[i])/SR
print('kayma', [round(b-T0[i], 2) for i, b in enumerate(BAS)], 'son', round(son_, 2), '/', round(TOT, 2))
# ---- kelime zamanları: cümle sınırları sessizlikten, içi harf sayısından
def zaman(metin, x):
    c = re.findall(r'[^,.!?…]+[,.!?…]*', metin); c = [q.strip() for q in c if q.strip()]; n = np.array([len(q)+2 for q in c], float); L = len(x)/SR
    b = [0]; e = np.convolve(np.abs(x), np.ones(1920)/1920, 'same'); th = max(e.max()*.05, 1e-5); cum = np.cumsum(n)/n.sum()*L
    sess = []; i0 = None
    for k in range(0, len(e), 480):
        if e[k] < th: i0 = k if i0 is None else i0
        elif i0 is not None:
            if k-i0 > .10*SR: sess.append((i0/SR, k/SR))
            i0 = None
    seg = []; a = 0.
    for j in range(len(c)):
        if j == len(c)-1: seg.append((a, L)); break
        ad = [s for s in sess if s[0] > a+.25 and abs((s[0]+s[1])/2-cum[j]) < max(.7, .16*L)]
        if ad: s = min(ad, key=lambda s: abs((s[0]+s[1])/2-cum[j]) - (s[1]-s[0])*1.5); seg.append((a, s[0]+.03)); a = s[1]-.02
        else: seg.append((a, max(a+.2, cum[j]))); a = max(a+.2, cum[j])
    out = []
    for q, (a, b_) in zip(c, seg):
        w = q.split(); m = np.array([len(z)+1.5 for z in w]); cc = np.r_[0, np.cumsum(m)]/m.sum()
        for k, z in enumerate(w): out.append((z, a+(b_-a)*cc[k], a+(b_-a)*cc[k+1], k == len(w)-1))
    return out
CAP = []
for i, m in enumerate(IS):
    w = zaman(m, SESL[i]); g = []
    for z in w:
        g.append(z); L = sum(len(q[0])+1 for q in g)
        if z[3] or L > 15 or len(g) >= 3: CAP.append((BAS[i], g)); g = []
    if g: CAP.append((BAS[i], g))
flat = [(t0+g[0][1], g, t0) for t0, g in CAP]
# ---- yazı
FT = cairo.ToyFontFace('Montserrat', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); FP = cairo.ToyFontFace('Poppins ExtraBold', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
def up(s): return s.replace('i', 'İ').replace('ı', 'I').upper() if DIL == 'tr' else s.upper()
def yaz(c, s, x, y, sz, col=(1, 1, 1), out=12, a=1, ank='c'):
    c.set_font_face(FP); c.set_font_size(sz); e = c.text_extents(s); x0 = x-(e[4]/2 if ank == 'c' else e[4] if ank == 'r' else 0)
    c.move_to(x0, y); c.text_path(s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(0.05, .03, .02, .92*a); c.set_line_width(out); c.stroke_preserve(); c.set_source_rgba(*col, a); c.fill(); return e[4]
def cl(x, a=0., b=1.): return min(b, max(a, x))
def pop(u): u = cl(u); return 1+1.7*(u-1)**3+.7*(u-1)**2 if u < 1 else 1
SARI, KIR, MAV, YES = (1, .84, .10), (1, .36, .28), (.45, .86, 1), (.62, .95, .35)
def etiket(c, s, px, py, tx, ty, a, col=SARI, sz=58):          # noktadan çizgiyle bağlı etiket
    if a <= 0: return
    q = cl(a*1.4); x = px+(tx-px)*q; y = py+(ty-py)*q
    for lw, cc in ((13, (.05, .03, .02, .8)), (6, (*col, 1))): c.set_line_width(lw); c.set_source_rgba(*cc[:3], cc[3]*cl(a*3)); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(px, py); c.line_to(x, y); c.stroke()
    c.arc(px, py, 13*pop(a*2), 0, 7); c.set_source_rgba(.05, .03, .02, .8); c.fill(); c.arc(px, py, 9*pop(a*2), 0, 7); c.set_source_rgba(*col, 1); c.fill()
    if a > .45:
        k = pop((a-.45)/.55); c.save(); c.translate(tx, ty+(-22 if ty < py else 62)); c.scale(k, k); yaz(c, s, 0, 0, sz, col, 14); c.restore()
def ciz(c, f):
    t = (f-1)/FPS; i = min(9, int(np.searchsorted(T0, t, 'right')-1)); u = (t-T0[i])/D[i]; lt = t-T0[i]; P = {k: (v[0]*W, v[1]*H) for k, v in PT[min(int(round(kaynak_kare(f))), len(PT))-1].items()}
    def anim(a, b, d=.45): return cl((u*D[i]-a*D[i])/d)*cl((b*D[i]-u*D[i])/.2)
    if i == 0 or (i == 9 and u > .93):
        a = 1-cl((u-.30)/.06) if i == 0 else 0
        if a > 0: yaz(c, L_('MEYVESİNİ'), W/2, 262, 104, (1, 1, 1), 20, a); yaz(c, L_('TOPRAĞA GÖMEN BİTKİ'), W/2, 360, 78, SARI, 18, a)
    if i == 1:
        etiket(c, L_('KÖK'), P['kok'][0]+10, P['kok'][1]+190, P['kok'][0]+270, P['kok'][1]+270, anim(.20, .50), KIR); a = anim(.48, .98)
        if a: k = pop(a); c.save(); c.translate(W/2, 330); c.scale(k, k); yaz(c, L_('BAKLAGİL'), 0, 0, 112, YES, 20); yaz(c, L_('nohut · fasulye · yer fıstığı'), 0, 74, 46, (1, 1, 1), 12); c.restore()
    if i == 2:
        a = anim(.04, .62, .3); b = anim(.70, .99, .3)
        if a: yaz(c, L_('SABAH: AÇAR'), W/2, 330, 84, SARI, 18, a)
        if b: yaz(c, L_('KISA SÜREDE: SOLAR'), W/2, 330, 76, (1, .62, .3), 18, b)
    if i == 3: etiket(c, L_('GİNOFOR'), *P['uc'], min(P['uc'][0]+190, 800), P['uc'][1]-250, anim(.70, 1.0), SARI, 74)
    if i == 4:
        a = anim(.50, 1., .5)
        if a:
            x = P['z0'][0]-60; x = max(150, min(x, 300)); y0, y2, y8 = P['z0'][1], P['z2'][1], P['z8'][1]; y2, y8 = (y2, y8) if DIL != 'en' else (y0+(y8-y0)*.3175, y0+(y8-y0)*.9525); ye = y0+(y8-y0)*a
            for lw, cc in ((14, (.05, .03, .02, .8)), (6, (1, 1, 1, 1))): c.set_line_width(lw); c.set_source_rgba(*cc); c.move_to(x, y0); c.line_to(x, ye); c.stroke()
            for j in range(9 if DIL != 'en' else 7):
                y = y0+(y8-y0)*j/(8 if DIL != 'en' else 6)
                if y <= ye: L = 34 if j in (0, 2, 8 if DIL != 'en' else 4, 6 if DIL == 'en' else 0) else 18; c.set_line_width(6); c.set_source_rgba(1, 1, 1, 1); c.move_to(x-L/2, y); c.line_to(x+L/2, y); c.stroke()
            yaz(c, L_('2 cm'), x+40, y2+18, 56, SARI, 13, cl((a-.3)*4), 'l'); yaz(c, L_('8 cm'), x+40, y8+18, 56, SARI, 13, cl((a-.95)*20), 'l')
    if i == 5:
        a = anim(.08, .34, .3)
        if a: yaz(c, L_('KARANLIKTA DURUR'), W/2, 330, 80, (1, 1, 1), 18, a)
        etiket(c, L_('KABUK'), P['kapsul'][0]+60, P['kapsul'][1]-20, P['kapsul'][0]+150, P['kapsul'][1]-330, anim(.44, .68), SARI, 66)
        etiket(c, L_('FISTIK'), P['kapsul'][0]+130, P['kapsul'][1]-10, P['kapsul'][0]+190, P['kapsul'][1]-330, anim(.80, .99), YES, 66)
    if i == 6: etiket(c, L_('KURUR'), *P['kuru'], P['kuru'][0]+210, P['kuru'][1]-420, anim(.50, .98), KIR, 78)
    if i == 7:
        a = anim(.14, .58, .4)
        if a: k = pop(a); c.save(); c.translate(W/2, 330); c.scale(k, k); yaz(c, L_('KALSİYUM'), 0, 0, 104, MAV, 20); yaz(c, L_('topraktan doğrudan kabuğa'), 0, 74, 48, (1, 1, 1), 12); c.restore()
        etiket(c, L_('BOŞ KABUK'), P['zayif'][0], P['zayif'][1], W/2, 330, anim(.74, .99), KIR, 84)
    if i == 8:
        a = anim(.22, .66, .3); b = anim(.72, .99, .3)
        if a: yaz(c, L_('TOPRAĞI GEVŞET'), W/2, 330, 86, SARI, 18, a)
        if b: yaz(c, L_('YOLU AÇILIR'), W/2, 330, 92, YES, 18, b)
    # altyazı
    k = [j for j, q in enumerate(flat) if q[0] <= t+.02]
    if k and SES != 'yok' or k and TEST:
        s, g, t0 = flat[k[-1]]; son = t0+g[-1][2]
        if t < son+.35 and (k[-1]+1 == len(flat) or t < flat[k[-1]+1][0]):
            sz = 82; c.set_font_face(FP); c.set_font_size(sz); ws = [up(re.sub(r'[,.…¡]', '', q[0])) for q in g]; adv = [c.text_extents(z)[4] for z in ws]; bos = 26; tw = sum(adv)+bos*(len(ws)-1)
            if tw > 940: sz *= 940/tw; adv = [a*940/tw for a in adv]; tw = 940-bos*0
            sc = .86+.14*pop((t-s)/.14); c.save(); c.translate(W/2, 1430); c.scale(sc, sc); x = -tw/2
            for q, z, a in zip(g, ws, adv): ak = t0+q[1] <= t+.03; ak = ak and t < t0+q[2]+.03; yaz(c, z, x, 0, sz, SARI if ak else (1, 1, 1), 17, 1, 'l'); x += a+bos
            c.restore()
def kare(bgr, f):
    a = np.dstack([bgr, np.full(bgr.shape[:2], 255, np.uint8)]); a = np.ascontiguousarray(a); s = cairo.ImageSurface.create_for_data(memoryview(a).cast("B"), cairo.FORMAT_RGB24, W, H, W*4); c = cairo.Context(s); ciz(c, f); s.finish(); return a[:, :, :3]
if TEST:
    for f in TEST:
        p = f'{HAM}/f_{f:05d}.png'; im = cv2.imread(p); im = cv2.resize(im, (W, H), interpolation=cv2.INTER_CUBIC); cv2.imwrite(f'{OUT}_{f:05d}.jpg', kare(im, f))
    sys.exit()
# ---- ses karışımı
rng = np.random.default_rng(3); N = int((TOT)*SR); v = np.zeros(N); fx = np.zeros(N)
for i, x in enumerate(SESL): a = int(BAS[i]*SR); x = x[:N-a]; v[a:a+len(x)] += x
v *= .125/np.sqrt(np.mean(v[np.abs(v) > .01]**2)); v = np.tanh(v*1.15)/1.05
def bp(x, lo, hi): return sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), x)
def ek(t, x, g=1.): a = int(t*SR); x = x[:max(0, N-a)]; fx[a:a+len(x)] += x*g
def n(d): return rng.normal(0, 1, int(d*SR))
def tt(d): return np.arange(int(d*SR))/SR
def whoosh(d=.7, lo=250, hi=2600): q = tt(d); x = bp(n(d), lo, hi); return x*np.sin(np.pi*q/d)**2*.55
def popf(f0=520): q = tt(.13); return np.sin(2*np.pi*(f0*q+f0*2.2*q*q))*np.exp(-q*34)*.55
def cin(f0=1250): q = tt(1.); return sum(np.sin(2*np.pi*f0*k*q)*np.exp(-q*(5+3*k))/k for k in (1, 2.01, 3.02))*.22
def topr(d=.5, g=1): # toprak: kısa taneli hışırtı + tok vuruş
    x = np.zeros(int(d*SR)); 
    for _ in range(int(130*d)): a = int(rng.uniform()**1.7*d*SR*.9); m = min(len(x)-a, int(rng.uniform(.004, .018)*SR)); x[a:a+m] += rng.normal(0, 1, m)*np.exp(-np.arange(m)/(m/4))*rng.uniform(.2, 1)
    q = tt(d); return (bp(x, 180, 4200)*1.0+np.sin(2*np.pi*62*q*(1-.25*q))*np.exp(-q*15)*.9)*np.exp(-q*3.4/d)*g
def buyu(d, a=150, b=430): q = tt(d); f = a+(b-a)*(q/d)**1.5; p = 2*np.pi*np.cumsum(f)/SR; return (np.sin(p)+.4*np.sin(2.01*p))*(.6+.4*np.sin(2*np.pi*13*q))*np.sin(np.pi*q/d)**.7*.16+bp(n(d), 700, 2600)*np.sin(np.pi*q/d)*.035
def kus():
    x = np.zeros(int(.9*SR)); f = rng.uniform(2700, 4300)
    for k in range(rng.integers(2, 6)): q = tt(.09); a = int(k*.12*SR); x[a:a+len(q)] += np.sin(2*np.pi*(f*q+rng.uniform(-6000, 9000)*q*q))*np.sin(np.pi*q/.09)**2
    return x*.09
s = lambda i, u: T0[i]+u*D[i]
amb = bp(n(TOT), 120, 900)*.010*(1+.5*np.sin(np.arange(N)/SR*.5))
for t in np.arange(.2, TOT, 1.7): ek(t+rng.uniform(0, .9), kus(), .8)
ek(s(0, .16), whoosh(1.6, 120, 1500), .9); ek(s(0, .55), topr(.7), .5); ek(s(0, .72), popf(420)); ek(s(1, .02), whoosh(1.2)); ek(s(1, .20), popf(300)); ek(s(1, .48), cin(980), .8); ek(s(2, 0), whoosh(.8)); ek(s(2, .16), buyu(1.7, 260, 760), .9); ek(s(2, .54), cin(1500), .7); ek(s(2, .72), buyu(1.2, 420, 170), .8)
ek(s(3, .30), buyu(D[3]*.62, 130, 420), 1.1); ek(s(3, .72), popf(560)); ek(s(4, .27), topr(.9), 1.); ek(s(4, .45), topr(1.6), .55); ek(s(4, .5), popf(480)); ek(s(5, .10), whoosh(.8, 120, 900), .8); ek(s(5, .2), buyu(D[5]*.4, 110, 330), 1.1); ek(s(5, .44), popf(520)); ek(s(5, .64), topr(.35), .7); ek(s(5, .66), popf(700)); ek(s(5, .8), cin(1320), .7)
ek(s(6, .0), whoosh(.9)); ek(s(6, .40), buyu(1.2, 330, 90), 1.); ek(s(6, .52), popf(190), 1.3); ek(s(7, .0), whoosh(.9))
for k in np.linspace(.16, .55, 11): ek(s(7, k), popf(rng.uniform(900, 1500)), .28)
ek(s(7, .15), cin(1100), .6); ek(s(7, .55), whoosh(1., 160, 1500)); ek(s(7, .75), popf(170), 1.4)
for th in (.20, .46): ek(s(8, th)-.42, whoosh(.45, 300, 3000), 1.); ek(s(8, th), topr(.8), 1.7); q = tt(.25); ek(s(8, th), np.sin(2*np.pi*1900*q)*np.exp(-q*30), .10)
ek(s(8, .62), buyu(D[8]*.36, 150, 420), .8); ek(s(8, .72), cin(1250), .7); ek(s(9, .2), whoosh(D[9]*.55, 110, 1700), .9); ek(s(9, .88), cin(1500), .6)
m = oku(FON); m = m[:N] if len(m) >= N else np.pad(m, (0, N-len(m))); m /= np.sqrt(np.mean(m**2))+1e-9; e = np.sqrt(np.convolve(v**2, np.ones(4800)/4800, 'same')); duck = 1-.45*np.clip(e/.05, 0, 1); duck = sosfilt(butter(1, 3, fs=SR, output='sos'), duck)
fade = np.clip((TOT-np.arange(N)/SR)/.9, 0, 1); mix = v+fx*.42+m*.040*duck*fade+amb*fade; mix = np.tanh(mix*1.1)*.95
mix.astype(np.float32).tofile('/tmp/mix.f32'); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '/tmp/mix.f32', '-af', 'loudnorm=I=-14:TP=-1.2:LRA=9', '-ar', str(SR), '-ac', '2', '/tmp/mix.wav'], check=True)
r = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', HAM, '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
w = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', '/tmp/mix.wav', '-vf', 'unsharp=3:3:0.35,format=yuv420p', '-c:v', 'libx264', '-preset', 'medium', '-crf', '15', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', '-t', str(TOT), OUT], stdin=subprocess.PIPE)
def al():
    b = r.stdout.read(W*H*3); return np.frombuffer(b, np.uint8).reshape(H, W, 3) if len(b) == W*H*3 else None
A = al(); B = al(); ia = 1; akis = None; DIS = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST); GX, GY = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32))
for f in range(1, NF+1):                         # ara kareler hareket akışıyla üretilir (yavaşlatınca takılma olmasın)
    q = kaynak_kare(f)
    while q >= ia+1-1e-6 and B is not None: A, B, ia, akis = B, al(), ia+1, None
    k = float(q-ia)
    if k < .04 or B is None: im = A
    elif k > .96: im = B
    else:
        if akis is None: g = [cv2.resize(cv2.cvtColor(z, cv2.COLOR_BGR2GRAY), (W//3, H//3), interpolation=cv2.INTER_AREA) for z in (A, B)]; akis = cv2.resize(DIS.calc(g[0], g[1], None), (W, H))*3
        im = cv2.addWeighted(cv2.remap(A, GX-k*akis[..., 0], GY-k*akis[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE), 1-k, cv2.remap(B, GX+(1-k)*akis[..., 0], GY+(1-k)*akis[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE), k, 0)
    w.stdin.write(kare(im, f).tobytes())
r.kill(); w.stdin.close(); w.wait(); print('kare', f, '/', NF)
