# Kozmos Lab · Devre Atölyesi — ses (tamamen numpy sentezi, ücretsiz)
# kullanım: python3 ses.py cikti.wav sure olaylar.json
# olaylar: [[t, "tok"|"zip"|"tink"|"whoosh"|"blip"|"off"|"hum_on"|"hum_off"|"motor_on"|"motor_off"|"click", ek], ...]
import sys, json, numpy as np, wave
SR = 44100
out, dur, ev = sys.argv[1], float(sys.argv[2]), json.load(open(sys.argv[3]))
N = int(SR*dur); L = np.zeros(N); Rr = np.zeros(N)
rng = np.random.default_rng(7)
t_all = np.arange(N)/SR

def env(n, a=.005, r=.3):
    t = np.arange(n)/SR; e = np.minimum(1, t/a) * np.exp(-t/r); return e
def add(sig, t0, g=1., pan=0.):
    i = int(t0*SR); j = min(N, i+len(sig))
    if i >= N or j <= i: return
    L[i:j] += sig[:j-i]*g*(1-pan*.6); Rr[i:j] += sig[:j-i]*g*(1+pan*.6)
def lp(x, k):  # basit tek kutuplu alçak geçiren
    y = np.empty_like(x); a = 0.; kk = np.broadcast_to(np.asarray(k, float), x.shape)
    for i in range(len(x)): a += kk[i]*(x[i]-a); y[i] = a
    return y

# ---------- müzik: yumuşak pad + marimba arpej, 84 BPM
bpm = 84; beat = 60/bpm
chords = [[53,57,60,64],[52,55,59,62],[50,53,57,60],[48,52,55,59]]  # Fmaj7 Em7 Dm7 Cmaj7
f = lambda m: 440*2**((m-69)/12)
bar = beat*4
k = 0; t0 = 0.
while t0 < dur:
    ch = chords[k % 4]; n = int(bar*SR)+SR
    t = np.arange(n)/SR
    pad = np.zeros(n)
    for m in ch:
        for det in (-.07, .07):
            pad += np.sin(2*np.pi*f(m)*(1+det/100)*t) * .5 + .18*np.sin(2*np.pi*f(m)*2*t)
    e = np.minimum(1, t/1.2) * np.minimum(1, np.maximum(0, (bar+.9-t)/.9))
    add(pad*e*.018, t0)
    # bas
    b = np.sin(2*np.pi*f(ch[0]-12)*t) * np.exp(-t/1.4) * np.minimum(1, t/.01)
    add(b*.07, t0)
    # marimba arpej (8'lik)
    seq = [0,2,1,3,2,1,3,2]
    for s, idx in enumerate(seq):
        m = ch[idx]+12; nn = int(.6*SR); tt = np.arange(nn)/SR
        tone = (np.sin(2*np.pi*f(m)*tt) + .3*np.sin(2*np.pi*f(m)*4*tt)*np.exp(-tt/.05)) * env(nn, .002, .18)
        add(tone*.045, t0 + s*beat/2, pan=(.5 if s%2 else -.5))
    k += 1; t0 += bar
# başta ve sonda müzik yumuşasın
fade = np.minimum(1, t_all/1.5) * np.minimum(1, np.maximum(0, (dur-t_all)/2.0))
L *= fade; Rr *= fade

# ---------- efektler
def noise(n): return rng.standard_normal(n)
for t, kind, *x in ev:
    if kind == 'tok':   # tahta parça yerine oturur
        n = int(.18*SR); tt = np.arange(n)/SR
        s = np.sin(2*np.pi*(420*np.exp(-tt*18)+180)*tt)*env(n,.001,.05) + lp(noise(n),.3)*env(n,.001,.012)*.5
        add(s*.35, t, pan=(x[0] if x else 0))
    elif kind == 'zip':  # kablo çizilir
        d = x[0] if x else 1.2; n = int(d*SR); tt = np.arange(n)/SR
        s = lp(noise(n), .05+.25*tt/d) * np.sin(np.pi*tt/d)**.7
        add(s*.18, t)
    elif kind == 'tink':  # lamba yanar
        n = int(1.6*SR); tt = np.arange(n)/SR
        s = (np.sin(2*np.pi*1568*tt)+.5*np.sin(2*np.pi*2352*tt)+.25*np.sin(2*np.pi*3136*tt))*env(n,.002,.45)
        add(s*.09, t)
    elif kind == 'off':
        n = int(.9*SR); tt = np.arange(n)/SR
        s = np.sin(2*np.pi*(600*np.exp(-tt*3)+120)*tt)*env(n,.004,.25)
        add(s*.12, t)
    elif kind == 'whoosh':
        d = x[0] if x else 1.; n = int(d*SR); tt = np.arange(n)/SR
        s = lp(noise(n), .02+.18*np.sin(np.pi*tt/d)) * np.sin(np.pi*tt/d)**2
        add(s*.5, t)
    elif kind == 'blip':  # kart değişir
        n = int(.25*SR); tt = np.arange(n)/SR
        s = np.sin(2*np.pi*880*tt)*env(n,.002,.06) + np.sin(2*np.pi*1320*tt)*env(n,.002,.05)*.6
        add(s*.07, t)
    elif kind == 'click':  # anahtar
        n = int(.08*SR); tt = np.arange(n)/SR
        s = lp(noise(n),.6)*env(n,.0005,.008) + np.sin(2*np.pi*2400*tt)*env(n,.0005,.01)*.4
        add(s*.5, t)
    elif kind in ('motor', 'hum'):  # [t, 'motor', bitis, guc]
        t1, g = x[0], (x[1] if len(x) > 1 else 1)
        n = int((t1-t)*SR); tt = np.arange(n)/SR
        ramp = np.minimum(1, tt/.6) * np.minimum(1, np.maximum(0, (t1-t-tt)/.5))
        if kind == 'motor':
            fr = 95 + 25*np.minimum(1, tt/.8)
            ph = 2*np.pi*np.cumsum(fr)/SR
            s = (np.sin(ph)*.6 + np.sin(2*ph)*.3 + lp(noise(n), .08)*1.4) * ramp
        else:
            s = (np.sin(2*np.pi*100*tt)+.4*np.sin(2*np.pi*200*tt)) * ramp
        add(s*.06*g, t)

m = np.stack([L, Rr], 1)
m = m / max(1e-9, np.abs(m).max()) * .89
w = wave.open(out, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((m*32767).astype(np.int16).tobytes()); w.close()
print('ses', out, dur)
