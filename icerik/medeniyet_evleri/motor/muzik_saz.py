"""Doğal tınılı Anadolu fonu: tel fiziği (Karplus-Strong) ile bağlama + deri def + oda yankısı. Telifsiz.
python3 muzik_saz.py cikti.wav [süre]"""
import numpy as np,sys,wave
from scipy.signal import lfilter,fftconvolve,butter,sosfilt
R=48000;T=float(sys.argv[2]) if len(sys.argv)>2 else 80;n=int((T+4)*R);g=np.random.default_rng(11)
y=np.zeros(n);d=np.zeros(n)
def tel(f,sure,guc,parlak):
    m=int(sure*R);N=R/f-.5;k=int(N);fr=N-k
    x=np.zeros(m);L=k+1;e=g.uniform(-1,1,L);e=lfilter([parlak],[1,parlak-1],e);e-=e.mean()
    p=max(2,int(L*.17));e=e-np.roll(e,p)               # mızrap yeri
    x[:L]=e/np.abs(e).max()
    s=.5**(1/(f*1.15))                                  # sönüm ~ telin boyuna göre
    q=np.convolve([.5,.5],[1-fr,fr])*s;a=np.zeros(k+3);a[0]=1;a[k:k+3]-=q
    return lfilter([1],a,x)*guc
def vur(t,f,guc,sure=2.2,parlak=.42):
    t+=g.normal(0,.006);guc*=g.uniform(.85,1.1)
    for c,(kat,ge) in enumerate([(1,1),(1.0022,.8),(.5,.32)]):  # çift tel + alt tel
        s=tel(f*kat,sure,guc*ge,parlak);i=int((t+c*.0045)*R);m=min(len(s),n-i)
        if m>0 and i>=0:y[i:i+m]+=s[:m]
def def_(t,guc,tek=False):
    m=int(.5*R);u=np.arange(m)/R;f0=172 if tek else 78
    s=sum(a*np.sin(2*np.pi*f0*r*u*(1+.05*np.exp(-u*45))+p)*np.exp(-u*k) for r,a,k,p in ((1,1,13,.2),(1.59,.45,22,1.),(2.14,.28,30,2.),(2.65,.16,38,.5)))
    z=sosfilt(butter(2,[300,2200],'band',fs=R,output='sos'),g.standard_normal(m))*np.exp(-u*(95 if tek else 70))
    s=(s*(.35 if tek else 1)+z*(.5 if tek else .22))*np.minimum(1,u*900);i=int((t+g.normal(0,.005))*R);q=min(m,n-i)
    if q>0:d[i:i+q]+=s[:q]*guc
K=146.83;D=[0,1,4,5,7,8,10,12,13,16];fr=lambda k:K*2**(D[k]/12)
# (derece, vuruş) cümleleri; None = nefes
C=[[(4,1.5),(5,.5),(4,1),(3,1),(2,1.5),(3,.5),(4,2)],[(3,1),(2,1),(1,1),(2,1),(1,1),(0,3)],
   [(0,.5),(2,.5),(3,1),(4,2),(5,.5),(4,.5),(3,1),(2,2)],[(2,1),(3,.5),(2,.5),(1,2),(0,2),(None,2)],
   [(7,1.5),(6,.5),(5,1),(4,1),(5,1),(4,1),(3,2)],[(4,1),(3,1),(2,.5),(3,.5),(2,1),(1,1),(0,3)]]
B=60/80;t=.15;i=0
while t<T:
    v=t;c=C[[0,1,2,3,4,5][i%6]]
    for k,s in c:
        if k is not None:
            if s>=1.5 and k<9 and g.random()<.6:vur(v-.075,fr(k+1),.30,.25)   # çarpma
            vur(v,fr(k),.8 if s>=1 else .6)
        v+=s*B
    for b in range(0,8,2):vur(t+b*B,K/2,.33,2.8,.25)                          # dem teli
    if i:
        for b,q,k in ((0,.9,0),(1.5,.35,1),(3,.5,1),(4,.7,0),(5,.35,1),(6.5,.3,1)):def_(t+b*B,q,bool(k))
    t+=8*B;i+=1
govde=sosfilt(butter(1,[90,5200],'band',fs=R,output='sos'),y)
for f,q in ((210,.5),(430,.35),(780,.2)):govde+=q*sosfilt(butter(1,[f*.85,f*1.18],'band',fs=R,output='sos'),y)
m=int(1.5*R);u=np.arange(m)/R;ir=sosfilt(butter(1,3200,fs=R,output='sos'),g.standard_normal(m))*np.exp(-u*4.6);ir[:int(.012*R)]=0;ir/=np.sqrt((ir**2).sum())
k=govde/np.abs(govde).max()+.42*d/np.abs(d).max();k=k+.30*fftconvolve(k,ir)[:n]
k=k[:int(T*R)];k[-3*R:]*=np.linspace(1,0,3*R);k=np.tanh(k/np.abs(k).max()*1.3)*.75
w=wave.open(sys.argv[1],'wb');w.setparams((1,2,R,0,'NONE',''));w.writeframes((k*32767).astype('<i2').tobytes());w.close()
