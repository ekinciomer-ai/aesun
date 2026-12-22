import sys; from multiprocessing import Pool
from scipy.signal import butter, sosfilt
import sahneler as S; from motor import *
SR = 48000; CIK = sys.argv[1]; OL = float(sys.argv[2]) if len(sys.argv) > 2 else 1.
M = json.load(open('metin.json')); ALT = json.load(open('alt.json')); ARA = .45
def oku(p): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout, np.float32).copy()
SES = [oku(f'temiz/{i+1:02d}.wav') for i in range(len(M))]; SES = [x*(.10/np.sqrt(np.mean(x[np.abs(x) > .01]**2))) for x in SES]
D = [len(x)/SR+ARA+(.9 if i == len(M)-1 else 0) for i, x in enumerate(SES)]; D = [math.ceil(d*FPS)/FPS for d in D]; T0 = np.r_[0, np.cumsum(D)]; TOT = T0[-1]
def esler(x):                                      # sessizlik aralıkları (sn)
    e = np.convolve(np.abs(x), np.ones(1920)/1920, 'same')[::480]; q = e < max(e.max()*.05, 1e-5); r = []; i0 = None
    for k, v in enumerate(q):
        if v and i0 is None: i0 = k
        if not v and i0 is not None: (k-i0 > 9) and r.append((i0*.01, k*.01)); i0 = None
    return r
def parcala(m, x):
    cum = re.findall(r'[^.?!,]+(?:[.,](?=\d)[^.?!,]+)*[.?!,]*', m); cum = [q.strip() for q in cum if q.strip()]; L = len(x)/SR; n = np.array([len(q)+2 for q in cum], float); ce = np.cumsum(n)/n.sum()*L; es = esler(x); a = 0; seg = []
    for j in range(len(cum)):
        if j == len(cum)-1: b = nx = L
        else:
            ad = [s for s in es if s[0] > a+.2 and abs(sum(s)/2-ce[j]) < max(.7, .12*L)]
            if ad: s = min(ad, key=lambda s: abs(sum(s)/2-ce[j])-1.5*(s[1]-s[0])); b, nx = s
            else: b = nx = max(a+.2, ce[j])
        seg.append((a, b, cum[j])); a = nx
    out = []
    for a, b, q in seg:                            # uzun cümleyi böl, kısa olanları birleştir
        w = q.split(); k = max(1, math.ceil(len(q)/52)); c = [[]]; 
        for z in w:
            if len(' '.join(c[-1]+[z])) > len(q)/k+4 and len(c) < k: c.append([])
            c[-1].append(z)
        c = [' '.join(z) for z in c if z]; t = a; tl_ = sum(len(z) for z in c)
        for z in c: e = t+(b-a)*len(z)/tl_; out.append([t, e, z]); t = e
    son = []
    for p in out:
        if son and len(son[-1][2])+len(p[2]) < 46 and not re.search(r'[.?!]$', son[-1][2]): son[-1][1] = p[1]; son[-1][2] += ' '+p[2]
        else: son.append(p)
    for i in range(len(son)-1): son[i][1] = son[i+1][0]
    son[-1][1] = L+.25; return son
PR = [parcala(m, x) for m, x in zip(ALT, SES)]
def kare(i, t):
    im = S.SAHNE[M[i]['ad']](min(t, D[i]), D[i]); b, s, c = yuzey(im); altyazi(c, PR[i], t); s.flush(); return b[:, :, :3]
def sahne(i):
    p = f'is/{i:02d}.mp4'; w, h = int(W*OL)//2*2, int(H*OL)//2*2; n = int(round(D[i]*FPS)); g = 6
    f = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{w}x{h}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'fast' if OL == 1 else 'veryfast', '-crf', '17' if OL == 1 else '23', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', p+'.g.mp4'], stdin=subprocess.PIPE)
    once = kare(i-1, D[i-1]-.02) if i else None
    for k in range(n):
        im = kare(i, k/FPS)
        if once is not None and k < g: im = cv2.addWeighted(once, 1-(k+1)/(g+1), im, (k+1)/(g+1), 0)
        f.stdin.write((cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA) if OL != 1 else np.ascontiguousarray(im)).tobytes())
    f.stdin.close(); assert f.wait() == 0; os.replace(p+'.g.mp4', p); return i
def ses():
    r = np.random.default_rng(4); N = int(TOT*SR); v = np.zeros(N); fx = np.zeros(N)
    for i, x in enumerate(SES): a = int((T0[i]+.12)*SR); v[a:a+len(x)] += x[:N-a]
    tt = lambda d: np.arange(int(d*SR))/SR; bp = lambda x, a, b: sosfilt(butter(2, [a, b], 'band', fs=SR, output='sos'), x)
    def ek(t, x, g): a = int(max(0, t)*SR); x = x[:max(0, N-a)]; fx[a:a+len(x)] += x*g
    def wh(d=.6): q = tt(d); return bp(r.normal(0, 1, len(q)), 300, 3200)*np.sin(np.pi*q/d)**2*.5
    def pp(f=520): q = tt(.14); return np.sin(2*np.pi*(f*q+f*2*q*q))*np.exp(-q*32)*.5
    def cn(f=1250): q = tt(1.); return sum(np.sin(2*np.pi*f*k*q)*np.exp(-q*(5+3*k))/k for k in (1, 2.01, 3.02))*.2
    def ds(d=.5): q = tt(d); return (bp(r.normal(0, 1, len(q)), 150, 3500)*.6+np.sin(2*np.pi*64*q)*np.exp(-q*14))*np.exp(-q*9)
    VUR = {'dunya': (.1, .55), 'verim': (.1, .19, .34), 'cukurova': (.45,), 'iller': (.05, .33, .64, .75), 'pay': (.36, .46, .53, .60, .80), 'ginofor': (.30, .55, .80), 'besin': (.13, .22, .30), 'mineral': (.22, .42, .52, .72, .84), 'alerji': (.05,), 'sicak': (.30, .68), 'toprak': (.15, .3, .4, .52, .7), 'kalsiyum': (.45,), 'jips': (.05,), 'bakteri': (.72,), 'su': (.32, .68), 'olgun': (.62, .8), 'kayip': (.30, .42, .58, .66), 'sokum': (.02, .30, .60), 'kurutma': (.05, .38), 'iscilik': (.15, .5, .75), 'ayar': (.05,), 'uydu': (.1, .62), 'teknoloji': (.12, .32, .52), 'kapanis': (.05, .55), 'tescil': (.05,)}
    for i, m in enumerate(M):
        i and ek(T0[i]-.22, wh(), .8)
        for k, q in enumerate(VUR[m['ad']]): ek(T0[i]+q*D[i], cn(980+120*k) if q == VUR[m['ad']][-1] and len(VUR[m['ad']]) > 1 else pp(420+60*k), .75)
        if m['ad'] in ('sokum', 'ayar', 'uydu'): q = tt(D[i]); ek(T0[i], bp(np.sign(np.sin(2*np.pi*38*q+.8*np.sin(2*np.pi*3*q)))+r.normal(0, .5, len(q)), 50, 420)*np.clip(np.minimum(q, D[i]-q)/.5, 0, 1), .16)
        if m['ad'] == 'su': [ek(T0[i]+k, pp(r.uniform(900, 1600)), .30) for k in np.arange(.4, D[i]-.3, .37)]
        if m['ad'] in ('toprak', 'jips'): ek(T0[i]+.3, ds(), .7)
    f = oku('/tmp/fon.mp3'); f = f/np.sqrt(np.mean(f**2)); x = 2*SR; tam_ = f.copy()
    while len(tam_) < N: rmp = np.linspace(0, 1, x); tam_ = np.concatenate([tam_[:-x], tam_[-x:]*(1-rmp)+f[:x]*rmp, f[x:]])
    f = tam_[:N]; e = np.sqrt(np.convolve(v**2, np.ones(4800)/4800, 'same')); dk = sosfilt(butter(1, 3, fs=SR, output='sos'), 1-.5*np.clip(e/.05, 0, 1)); fd = np.clip((TOT-np.arange(N)/SR)/1.6, 0, 1)
    mix_ = np.tanh((v+fx*.34+f*.030*dk*fd)*1.2)/1.05; mix_.astype(np.float32).tofile('/tmp/mx.f32')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '/tmp/mx.f32', '-af', 'loudnorm=I=-14.5:TP=-1.3:LRA=9', '-ar', str(SR), '-ac', '2', 'is/ses.wav'], check=True)
if __name__ == '__main__':
    os.makedirs('is', exist_ok=True); print('süre', round(TOT, 1), [round(d, 1) for d in D], flush=True); json.dump({'T0': list(T0), 'ad': [m['ad'] for m in M]}, open('is/zaman.json', 'w'))
    sec = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else range(len(M))
    ses()
    with Pool(2) as p: [print('sahne', i, flush=True) for i in p.imap_unordered(sahne, sec)]
    open('is/l.txt', 'w').write(''.join(f"file '{i:02d}.mp4'\n" for i in range(len(M))))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'is/l.txt', '-i', 'is/ses.wav', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', '-shortest', CIK], check=True)
