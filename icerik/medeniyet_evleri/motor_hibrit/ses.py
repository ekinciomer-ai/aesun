"""Seslendirme + müzik + kodla üretilen efektler -> ses.wav"""
import numpy as np,json,subprocess,os,sys,wave
D=os.path.dirname(os.path.abspath(__file__));T=json.load(open(f'{D}/zaman.json',encoding='utf-8'));R=48000;N=int(T['sure']*R)
def oku(p):return np.frombuffer(subprocess.check_output(['ffmpeg','-v','0','-i',p,'-ac','1','-ar',str(R),'-f','f32le','-']),np.float32).copy()
V=np.zeros(N,np.float32);X=np.zeros(N,np.float32);rng=np.random.default_rng(1)
def koy(b,s,t,g=1.):
    i=int(max(0,t)*R);n=min(len(s),N-i)
    if n>0:b[i:i+n]+=s[:n]*g
def bant(n,a,b):
    f=np.fft.rfft(rng.standard_normal(n));q=np.fft.rfftfreq(n,1/R);f*=np.exp(-((np.log(q+1)-np.log((a*b)**.5))/(np.log(b/a)/1.6))**2);s=np.fft.irfft(f,n);return (s/np.abs(s).max()).astype(np.float32)
# Geçişlerde 'vışh' sesi yok (Ömer istemedi, 22 Ara 2026)
def tik(_=0):   # tınısız, kısa ahşap dokunuşu (din-don yok)
    n=int(.09*R);t=np.arange(n)/R;k=1+rng.uniform(-.07,.07)
    return (.7*bant(n,240*k,900*k)*np.exp(-t*95)+.5*np.sin(2*np.pi*185*k*t)*np.exp(-t*75)).astype(np.float32)*np.minimum(1,t*1500)
def gum():   # taş oturma sesi
    n=int(.35*R);t=np.arange(n)/R;f=rng.uniform(62,88)
    return ((np.sin(2*np.pi*f*t*(1+.25*np.exp(-t*60)))*np.exp(-t*20)+.55*bant(n,140,900)*np.exp(-t*48))*np.minimum(1,t*900)).astype(np.float32)
def tas(d=1.7):
    n=int(d*R);u=np.linspace(0,1,n);g=np.repeat(rng.random(n//900+1),900)[:n];g=np.convolve(g,np.ones(700)/700,'same')
    return (bant(n,60,420)*(.4+.9*g))*np.minimum(1,u*8)*(1-u)**.8
for s in T['ses']:
    p=f"{D}/tek/{s['ad']}.wav"
    if os.path.exists(p):koy(V,oku(p),s['b'])
for i,c in enumerate(T['cekim']):
    TT=lambda q:c['b']+(((c['s']-c['b'])-c.get('bek',0)-q) if c.get('geri') else q)   # geri akan sahnede an
    if c.get('ozel')=='kaldir':koy(X,tas(1.9),c['b']+.2,.5)
    if c.get('ozel')=='yikil':
        koy(X,tas(2.4),c['b']+(.7 if c.get('geri') else .3),.75)
        for k in range(9):koy(X,gum(),TT(.6+k*.13+rng.random()*.08),.30)
    if c.get('ozel')=='kur':
        for on,so,gr,b0,ar in c['adim']:
            for k in range(len(gr)):koy(X,gum(),TT(b0+ar*k+(.62 if c.get('geri') else .38)),.24 if c.get('geri') else .30)
    if c.get('ozel')=='yuksel':
        d=c.get('sur',3.);koy(X,tas(d),c['b']+c.get('b0',0),.42)
        for k in range(int(d*7)):koy(X,gum(),c['b']+c.get('b0',0)+.15+k/7+rng.random()*.09,.16)
    if c.get('ates'):
        n=int((c['s']-c['b'])*R);z=np.zeros(n,np.float32)
        for k in rng.integers(0,max(1,n-900),int(n/R*14)):z[k:k+500]+=(rng.standard_normal(500)*np.exp(-np.arange(500)/70)*rng.random()).astype(np.float32)
        koy(X,z,c['b'],.07)
    for j,e in enumerate(c.get('etiket',[])):koy(X,tik(),c['b']+e[5]+.12,.13)
m=f'{D}/muzik.mp3';M=np.zeros(N,np.float32)
if os.path.exists(m):
    a=oku(m);a=a[np.argmax(np.abs(a)>.01):];xf=int(2*R);p=0
    while p<N:
        b=a.copy();
        if p:b[:xf]*=np.linspace(0,1,xf)**.5
        b[-xf:]*=np.linspace(1,0,xf)**.5;koy(M,b,p/R);p+=len(a)-xf
    e=np.sqrt(np.convolve(V**2,np.ones(R//5)/(R//5),'same'));k=np.convolve(np.where(e>.012,.42,1.),np.ones(R//3)/(R//3),'same')
    M*=k*.20/ (np.sqrt((M**2).mean())+1e-9)*.55;M[-int(1.2*R):]*=np.linspace(1,0,int(1.2*R))
if V.any():V*=.13/np.sqrt((V[np.abs(V)>.01]**2).mean())
S=V+X+M;S=np.tanh(S*1.1)/1.1
w=wave.open(f'{D}/ham.wav','wb');w.setparams((1,2,R,0,'NONE',''));w.writeframes((np.clip(S,-1,1)*32767).astype('<i2').tobytes());w.close()
subprocess.check_call(f'ffmpeg -y -v error -i {D}/ham.wav -af loudnorm=I=-14:TP=-1.5:LRA=9 -ar 48000 -ac 2 {D}/ses.wav'.split())
