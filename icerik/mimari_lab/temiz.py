"""Temiz ses: seslendirme + kesintisiz müzik + sahne geçişinde çok hafif rüzgâr. Çın, tık, patlama yok.
python3 temiz.py <klasör> <ad> <muzik.mp3> <cikti.wav>"""
import numpy as np,json,subprocess,os,sys,wave
D,AD,MZ,CK=sys.argv[1:5];T=json.load(open(f'{D}/{AD}.json'));R=48000;N=int(T['sure']*R)
oku=lambda p:np.frombuffer(subprocess.check_output(['ffmpeg','-v','0','-i',p,'-ac','1','-ar',str(R),'-f','f32le','-']),np.float32).copy()
def st(p):return np.frombuffer(subprocess.check_output(['ffmpeg','-v','0','-i',p,'-ac','2','-ar',str(R),'-f','f32le','-']),np.float32).reshape(-1,2).copy()
V=np.zeros(N,np.float32);X=np.zeros(N,np.float32);rng=np.random.default_rng(1)
def koy(b,s,t,g=1.):
    i=int(max(0,t)*R);n=min(len(s),N-i)
    if n>0:b[i:i+n]+=s[:n]*g
def ruz(d=.9):
    n=int(d*R);f=np.fft.rfft(rng.standard_normal(n));q=np.fft.rfftfreq(n,1/R);f*=np.exp(-((np.log(q+1)-np.log(420))/.75)**2);s=np.fft.irfft(f,n);u=np.linspace(0,1,n);return (s/np.abs(s).max()*np.sin(np.pi*u)**2).astype(np.float32)
for s in T['ses']:
    p=f"{D}/ses_{AD}/{s['ad']}.wav"
    if os.path.exists(p):koy(V,oku(p),s['b'])
V*=.13/np.sqrt((V[np.abs(V)>.01]**2).mean())
for i,c in enumerate(T['cekim']):
    if i:koy(X,ruz(),c['b']-.45,.045)
a=st(MZ);e=np.abs(a).max(1);z=np.where(e>.01)[0];a=a[z[0]:z[-1]];xf=int(3*R);M=np.zeros((N,2),np.float32);p=0
while p<N:
    b=a.copy();u=np.linspace(0,np.pi/2,xf)[:,None]
    if p:b[:xf]*=np.sin(u)
    b[-xf:]*=np.cos(u);n=min(len(b),N-p);M[p:p+n]+=b[:n];p+=len(a)-xf
M/=np.sqrt((M**2).mean())+1e-9
k=np.sqrt(np.convolve(V**2,np.ones(R//4)/(R//4),'same'));k=np.where(k>.012,.62,1.);w=int(.9*R);k=np.convolve(k,np.hanning(w)/np.hanning(w).sum(),'same')
M*=(.036*k)[:,None];f=int(.6*R);M[:f]*=np.linspace(0,1,f)[:,None];f=int(2*R);M[-f:]*=np.linspace(1,0,f)[:,None]**1.5
S=np.tanh((V+X)[:,None]+M);w=wave.open('/tmp/h.wav','wb');w.setparams((2,2,R,0,'NONE',''));w.writeframes((np.clip(S,-1,1)*32767).astype('<i2').tobytes());w.close()
subprocess.check_call(f'ffmpeg -y -v error -i /tmp/h.wav -af loudnorm=I=-14:TP=-1.5:LRA=9 -ar 48000 {CK}'.split())
