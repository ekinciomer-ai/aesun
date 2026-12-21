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
def vin(d=.45,a=350,b=2600):
    n=int(d*R);u=np.linspace(0,1,n);return bant(n,a,b)*np.sin(np.pi*u**.7)**2
def tik(f=520):
    n=int(.16*R);t=np.arange(n)/R;return ((np.sin(2*np.pi*f*t*(1+.6*np.exp(-t*60)))+.4*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*40))*np.exp(-t*34)).astype(np.float32)
def tas(d=1.7):
    n=int(d*R);u=np.linspace(0,1,n);g=np.repeat(rng.random(n//900+1),900)[:n];g=np.convolve(g,np.ones(700)/700,'same')
    return (bant(n,60,420)*(.4+.9*g)+.35*bant(n,700,3000)*g)*np.minimum(1,u*8)*(1-u)**.8
for s in T['ses']:
    p=f"{D}/ses/{s['ad']}.wav"
    if os.path.exists(p):koy(V,oku(p),s['b'])
for i,c in enumerate(T['cekim']):
    if i:koy(X,vin(),c['b']-.12,.16)
    if c.get('ozel')=='cati':koy(X,tas(),c['b']+.2,.55)
    if c.get('ozel')=='gece':
        n=int((c['s']-c['b'])*R);t=np.arange(n)/R;cr=np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*17*t)>.2)*(np.sin(2*np.pi*1.3*t)>-.1)*np.clip((t-1)/1.5,0,1);koy(X,cr.astype(np.float32),c['b'],.018)
    if c.get('ates'):
        n=int((c['s']-c['b'])*R);z=np.zeros(n,np.float32)
        for k in rng.integers(0,max(1,n-900),int(n/R*14)):z[k:k+500]+=(rng.standard_normal(500)*np.exp(-np.arange(500)/70)*rng.random()).astype(np.float32)
        koy(X,z,c['b'],.07)
    for j,e in enumerate(c.get('etiket',[])):koy(X,tik([523,587,659,440][j%4]),c['b']+e[5]+.12,.17)
Z=T.get('Z',{})
def patla(f=300,d=.22):
    n=int(d*R);t=np.arange(n)/R;return (np.sin(2*np.pi*(f*t+f*1.2*t*t/d))*np.exp(-t*16)).astype(np.float32)
for k,g in(('bitis',.45),('kaz',.6),('dolgu',.5),('kapa',.5),('acil',.55),('s7',.4),('s8',.35)):
    if k in Z:koy(X,tas(1.3),Z[k],g*.8)
for k,n_,ar in(('katT',4,.2),('ap',6,.11),('agac',10,.05),('diger',9,.07),('panel',10,.06),('nok',8,.07)):
    if k in Z:
        b0=Z[k][0] if isinstance(Z[k],list) else Z[k]
        for i in range(n_):koy(X,patla(240+38*i),b0+.12+i*ar,.10)
if 'gece' in Z:
    n=int((T['sure']-Z['gece'])*R);t=np.arange(n)/R;koy(X,(np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*17*t)>.2)*(np.sin(2*np.pi*1.3*t)>-.1)*np.clip((t-1)/1.5,0,1)).astype(np.float32),Z['gece'],.018)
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
