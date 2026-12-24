import json,subprocess,numpy as np
from scipy.signal import butter,sosfilt
SR=48000;K='/home/claude/p7/';M=json.load(open(K+'meta1.json'));E=M['E'];P=M['PT'];DUR=M['DUR'];N=int(DUR*SR);rg=np.random.default_rng(11)
raw=subprocess.run(['ffmpeg','-v','error','-i',K+'ses1/voice/voice.wav','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
x=np.frombuffer(raw,np.float32);v=np.zeros(N);v[:min(N,len(x))]=x[:N];mu=np.zeros(N);fx=np.zeros(N);T=lambda d:np.arange(int(d*SR))/SR
def put(b,t,x,g=1.):
    i=int(t*SR)
    if i<0 or i>=N:return
    x=x[:N-i];b[i:i+len(x)]+=x*g
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x);ns=lambda d:rg.standard_normal(int(d*SR))
def tone(f,d,k=4,h=(1,.3,.1)):
    t=T(d);return sum(a*np.sin(2*np.pi*f*(i+1)*t) for i,a in enumerate(h))*np.exp(-t*k)*np.minimum(1,t*300)
def slide(f0,f1,d,k=0):
    t=T(d);f=f0*(f1/f0)**(t/d);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1,t*200)*np.minimum(1,(d-t)*60)*np.exp(-t*k)
def boom(d=1.4):
    t=T(d);return np.sin(2*np.pi*(42*t+4*(1-np.exp(-t*14))))*np.exp(-t*3.2)+bp(ns(d),60,400)*np.exp(-t*4)*.6
def whoosh(d=.6,a=400,b=4000):
    t=T(d);return bp(ns(d),a,b)*np.sin(np.pi*t/d)**2
def bell(f,d=1.6):
    t=T(d);return sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*k) for m,a,k in[(1,1,3),(2.76,.35,6),(5.4,.12,11)])
tik=lambda:bp(rg.standard_normal(1800),1800,8000)*np.exp(-np.arange(1800)/SR*160)
def ruz(a,b,g):
    d=b-a;t=T(d);w=bp(ns(d),180,900)*(.7+.3*np.sin(t*1.9)*np.sin(t*.7))*np.minimum(1,t/.25)*np.minimum(1,(d-t)/.25);put(fx,a,w,g)
def alev(t):
    d=.75;q=T(d);put(fx,t,bp(ns(d),120,1500)*np.minimum(1,q*12)*np.minimum(1,(d-q)*5),.16)
W=lambda p,n:[w for w in json.load(open(K+'site/d1/zaman.json'))['words'] if w['part']==p][n]['start']
# ascii geçişleri: harf tıkırtısı
for c,d in[(0.37,.4),(E['dunya'],.42),(E['sepet'],.38),(E['ist'],.42)]:
    for i in range(38):put(fx,c-d+rg.random()*d*2,tik(),.16)
    put(fx,max(0,c-.35),whoosh(.7),.12)
ruz(0,E['dunya'],.10);ruz(E['sepet'],E['ist']+.2,.10);ruz(E['turk']+.2,E['sepet'],.34)
for t in[.5]+[E['yakin']+.4,E['harita']+1.2,E['sepet']+.3]:alev(t)
for i in range(3):put(fx,W('P01',7)+i*.08,slide(420+i*90,700+i*120,.12),.16)
put(fx,E['harita']+.1,bp(ns(.25),1200,7000)*np.sin(np.pi*T(.25)/.25)**2,.12);put(fx,E['don'],whoosh(.3,900,8000),.30);put(fx,E['don']+.2,bell(1175),.10)
d=E['turk']-E['dunya'];q=T(d*.8);put(fx,E['dunya']+.4,bp(ns(d*.8),200,1200)*np.sin(np.pi*q/(d*.8))**2,.18)
for i in range(18):put(fx,E['dunya']+d*(.18+.043*i),bell([587,659,740,880,988,1175][i%6]*(2 if i>11 else 1),.7),.045)
put(fx,E['turk']+.35,slide(700,260,.9),.10)
s=E['tukur']+.28;put(fx,s-.1,bp(ns(.13),900,5000)*np.exp(-T(.13)*22),.5);put(fx,s+.06,slide(1500,380,.95),.09);put(fx,s+1.0,slide(500,1100,.06),.45)
put(fx,E['baslik'],boom(1.4),.4)
for i,f in enumerate([587,740,880,1175]):put(fx,E['baslik']+i*.06,bell(f,2),.09)
def marti(t,g=.07):
    for i in range(4):
        d=.24;q=T(d);f=1500+500*np.sin(np.pi*q/d);put(fx,t+i*.27,(np.sin(2*np.pi*np.cumsum(f)/SR)+.4*np.sin(4*np.pi*np.cumsum(f)/SR))*np.sin(np.pi*q/d),g*(1-.15*i))
marti(E['ist']+.5);marti(E['ver']+1.0,.035);marti(E['sayac']+1,.03)
q=T(1.3);put(fx,E['ist']+1.3,(np.sin(2*np.pi*110*q)+.6*np.sin(2*np.pi*165*q)+.3*np.sin(2*np.pi*220*q))*np.minimum(1,q*8)*np.minimum(1,(1.3-q)*4),.10)
def cevre(a,b,g):
    d=b-a;t=T(d);put(fx,a,bp(ns(d),250,1400)*(.8+.2*np.sin(t*.9))*np.minimum(1,t/.4)*np.minimum(1,(d-t)/.3),g)
cevre(E['meydan'],DUR-.02,.030)
c=E['cak'];put(fx,c-1.0,slide(1500,300,.98),.17);put(fx,c,boom(1.6),1.0);put(fx,c+.01,bp(ns(.5),500,5000)*np.exp(-T(.5)*9),.45)
for i in range(4):put(fx,c+.03+i*.07,tone(rg.choice([310,420,520,260]),.25,16,(1,.6,.5)),.22)
for i in range(22):put(fx,c+.55+rg.random()*1.0,tone(170+rg.random()*160,.08,45),.16)
for i in range(5):put(fx,c+1.3+i*(.16-.018*i),tone(240,.09,40),.14*(1-.15*i))
for i,f in enumerate([523,659,784,1047]):put(fx,E['kadar']+i*.07,bell(f),.09)
put(fx,E['mapv'],bp(ns(.35),1500,8000)*np.sin(np.pi*T(.35)/.35)**2,.14);put(fx,E['simv'],bell(988),.09)
pe=P['P10']['e'];t=E['ye']+.15
while t<pe+.5:put(fx,t,bp(ns(.07),700,5200)*np.exp(-T(.07)*45),.42);t+=.24
put(fx,E['mapy'],bp(ns(.4),2200,9000)*(np.sin(T(.4)*150)>0)*np.exp(-T(.4)*4),.22)
q=T(.55);f=95+22*np.sin(q*50);put(fx,pe+.62,sosfilt(butter(2,[80,900],'band',fs=SR,output='sos'),np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)))*np.minimum(1,q*30)*np.minimum(1,(.55-q)*8),.45)
s0=W('P11',1)-.15
for i in range(8):put(fx,s0+i*.075,tik(),.6);put(fx,s0+i*.075,tone(700-30*i,.05,50),.15)
put(fx,E['karga'],whoosh(.45),.16)
for i in range(4):put(fx,W('P11',7)+.1+i*.05,bell(2093+i*260,.6),.05)
def gak(t,g):
    d=.34;q=T(d);f=520-170*q/d+30*np.sin(q*190);z=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*.6+rg.standard_normal(len(q))*.5;put(fx,t,bp(z,650,2600)*np.minimum(1,q*50)*np.minimum(1,(d-q)*12),g)
gak(P['P11']['e']+.45,.55);gak(P['P11']['e']+.80,.45)
# --- müzik
n=lambda k:440*2**((k-69)/12);b8=60/116/2;t=0;i=0
SEQ={'gez':([74,None,78,81,78,None,74,71,69,None,74,78,76,74,71,None],[50,57,55,57,50,57,45,52]),'kom':([62,None,65,None,62,61,None,None],[38,None,37,None]),'ist':([74,75,78,79,81,79,78,75,74,None,72,74,75,None,74,None],[50,57,50,57,51,58,50,57]),'giz':([50,None,None,53,None,None,51,None],[38,None,None,None])}
def akor(f,d):
    q=T(d);z=sum(np.sin(2*np.pi*f*m*q+.6*np.sin(2*np.pi*5.4*q))*a for m,a in[(1,1),(2,.55),(3,.35),(4,.2),(5,.12)]);return z*np.minimum(1,q*40)*np.minimum(1,(d-q)*18)
while t<DUR-1.0:
    k='gez'
    if E['harita']<=t<E['dunya']-.2:k='kom'
    if E['sepet']<=t<E['ist']-.2:k='kom'
    if E['ist']-.2<=t<c-1.0:k='ist'
    if c-1.0<=t<c+1.7:k=None
    if c+1.7<=t<E['ye']:k='ist'
    if E['ye']<=t<E['sayac']:k='kom'
    if pe+.4<=t<pe+1.0:k=None
    if t>=E['karga']-.1:k='giz'
    if k:
        m,bs=SEQ[k];z=m[i%len(m)]
        if z:
            if k in('gez','ist'):put(mu,t,akor(n(z),b8*1.5),.045);put(mu,t,tone(n(z+12),.5,8),.05)
            else:put(mu,t,tone(n(z),.9,6,(1,.4,.3,.2)),.15)
        if i%2==0:
            y=bs[(i//2)%len(bs)]
            if y:put(mu,t,tone(n(y),.5,9,(1,.4,.15)),.25)
        elif k in('gez','ist'):
            for y in((57,62,66) if k=='gez' else (57,62,67)):put(mu,t,tone(n(y),.16,18),.05)
            put(mu,t,bp(ns(.05),5000,12000)*np.exp(-T(.05)*70),.09)
        if k=='ist' and i%8 in(0,3,4):put(mu,t,slide(190,120,.12,14),.3)
    i+=1;t+=b8
dl=int(.21*SR);w=np.zeros(N)
for j in range(1,4):w[dl*j:]+=mu[:-dl*j]*.28**j
mu+=w;en=np.sqrt(np.convolve(v**2,np.ones(4800)/4800,'same'));dk=1-.5*np.clip(en/(.25*en.max()),0,1);dk=np.convolve(dk,np.ones(7200)/7200,'same')
y=v*.95+mu*dk*.60+fx*(.5+.5*dk)*.60;y[-int(.3*SR):]*=np.linspace(1,0,int(.3*SR));y/=np.abs(y).max()*1.05
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-ar','48000','-ac','2',K+'mix1.wav'],input=y.astype(np.float32).tobytes(),check=True)
