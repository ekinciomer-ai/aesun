import json,subprocess,numpy as np
from scipy.signal import butter,sosfilt
SR=48000;K='/home/claude/p7/'
M=json.load(open(K+'meta.json'));E=M['E'];P=M['PT'];DUR=M['DUR'];N=int(DUR*SR);rg=np.random.default_rng(7)
raw=subprocess.run(['ffmpeg','-v','error','-i',K+'ses/voice/voice.wav','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
v=np.zeros(N);x=np.frombuffer(raw,np.float32);v[:min(N,len(x))]=x[:N]
mu=np.zeros(N);fx=np.zeros(N);T=lambda d:np.arange(int(d*SR))/SR
def put(b,t,x,g=1.):
    i=int(t*SR)
    if i<0 or i>=N:return
    x=x[:N-i];b[i:i+len(x)]+=x*g
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
ns=lambda d:rg.standard_normal(int(d*SR))
def tone(f,d,k=4,h=(1,.3,.1)):
    t=T(d);return sum(a*np.sin(2*np.pi*f*(i+1)*t) for i,a in enumerate(h))*np.exp(-t*k)*np.minimum(1,t*400)
def slide(f0,f1,d,k=0):
    t=T(d);f=f0*(f1/f0)**(t/d);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1,t*200)*np.minimum(1,(d-t)*60)*np.exp(-t*k)
def key():
    t=T(.05);return bp(rg.standard_normal(len(t)),1500,7000)*np.exp(-t*140)*.9+np.sin(2*np.pi*190*t)*np.exp(-t*90)*.5
def boom(d=1.4):
    t=T(d);return np.sin(2*np.pi*(42*t+4*(1-np.exp(-t*14))))*np.exp(-t*3.2)+bp(ns(d),60,400)*np.exp(-t*4)*.6
def whoosh(d=.6):
    t=T(d);return bp(ns(d),400,4000)*np.sin(np.pi*t/d)**2
def bell(f,d=1.8):
    t=T(d);return sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*k) for m,a,k in[(1,1,2.5),(2.76,.35,6),(5.4,.12,11)])
def pop(f=500):return slide(f,f*2.2,.09,8)
part=lambda k:P[f'P{k:02d}']
# --- efektler
def yaz(ts):
    for q in ts:put(fx,q,key(),.55)
L=lambda a,b,n:list(np.linspace(a,b,n))
yaz(L(E['dag']-.05,E['dag']+.45,3));yaz(L(E['neh']-.1,E['neh']+.4,5));yaz(L(E['pen']-.1,E['pen']+.4,7))
a,b=part(4)['s'],part(4)['e'];yaz([a+(b-a)*.4,a+(b-a)*.8,E['kabT']-.3,E['kabT']-.2,E['kabT']-.1]);yaz(E['yuva'])
for q in [part(1)['s']+1.1,part(4)['s']-.1,E['kabT']-.2,part(9)['s']-.1,E['evOk']-.2]:put(fx,q,whoosh(),.13)
put(fx,E['dagOk'],boom(2.),.75)
d=part(4)['s']-E['nehOk']+3;t=T(d);r=bp(ns(d),350,2800)*np.minimum(1,t/.3)*np.minimum(1,(d-t)/2.5);put(fx,E['nehOk'],r,.10)
for i,f in enumerate([1175,1480,1760,2349]):put(fx,E['penOk']+i*.09,bell(f),.09)
for i in range(9):put(fx,E['kabT']+.35+i*.12,pop(300+rg.random()*250),.22)
for i,f in enumerate([311,294,277,247]):put(fx,part(6)['s']-.62+i*.0,tone(f,.0001),0)
put(fx,part(6)['s']-.75,slide(240,170,.35,1),.12)
s7=part(7)['s'];q=s7+.1
while q<part(7)['e']+.2:put(fx,q,key(),.35);q+=.11
for i in range(24):put(fx,E['rain']+.3+i*.075+rg.random()*.04,tone(rg.choice([392,494,587,740,880]),.18,16),.07)
put(fx,E['yut']-.35,pop(420),.4);t=T(.32);put(fx,E['yut']+.1,np.sin(2*np.pi*np.cumsum(260-170*(t/.32)+60*np.sin(t*60))/SR)*np.exp(-t*7),.5)
put(fx,E['eTus']+.25,bell(880),.08);put(fx,E['eTus']+.45,bell(932),.08)
c=P['P09']['s']+.55*(P['P09']['e']-P['P09']['s'])
for i in range(3):put(fx,c-.05+i*.13,bp(ns(.1),200,900)*np.exp(-T(.1)*30),.4)
hk=json.load(open(K+'site/p7/zaman.json'))['words'];h0=[w for w in hk if w['part']=='P10'][3]['start']
hic=lambda:np.r_[slide(380,880,.07),np.zeros(int(.01*SR)),bp(ns(.03),500,3000)*.4]
for i in range(3):put(fx,h0+.224+i*.8976,hic(),.18)
for i,f in enumerate([587,740,880,1175,1480]):put(fx,E['evOk']+i*.07,bell(f,2.4),.11)
put(fx,E['evOk'],boom(1.),.35)
put(fx,E['hik'],hic(),.6);put(fx,E['hik']+.05,slide(300,1500,.5),.10);put(fx,E['ev2']-.05,slide(1300,260,.3),.11);put(fx,E['ev2']+.25,boom(1.6),.95);put(fx,E['ev2']+.27,bp(ns(.3),700,5000)*np.exp(-T(.3)*14),.25)
put(fx,part(13)['e']+.35,bell(1175),.12);put(fx,part(13)['e']+.5,bell(880),.12)
# --- muzik: bolumlere gore (Re major pentatonik, oyuncu)
n=lambda k:440*2**((k-69)/12);b8=60/108/2;i=0;t=0
seq={'A':([62,None,66,None,69,None,66,None],[38,None,None,None]),'B':([74,71,69,66,69,71,74,76,74,71,69,71,69,66,64,66],[50,45,47,45]),'K':([62,None,65,None,62,61,None,None],[38,None,37,None]),'S':([69,None,65,None,62,None,None,None],[38,None,None,None]),'Y':([66,69,74,69,71,74,78,74],[50,43,47,45])}
while t<DUR-1.2:
    if t<P['P02']['s']:k='K'
    elif t<E['dagOk']:k='A'
    elif t<E['kabT']-.4:k='B'
    elif t<P['P06']['e']+.4:k='K'
    elif t<P['P08']['s']-.2:k='B'
    elif t<P['P09']['s']:k='K'
    elif t<P['P11']['s']-.3:k='S'
    elif t<E['evOk']:k='A'
    elif t<E['hik']-.05:k='Y'
    elif t<E['ev2']+.9:k=None
    else:k='B'
    if E['kabT']+.6<t<P['P06']['s']-.05:k=None   # bakisma: muzik susar
    if k:
        m,bs=seq[k];x=m[i%len(m)]
        if x:put(mu,t,tone(n(x+(12 if k in'BY' else 0)),1.2,5,(1,.0,.0,.3)),.13)
        if i%2==0:
            y=bs[(i//2)%len(bs)]
            if y:put(mu,t,tone(n(y),.6,9,(1,.4,.15)),.26)
        if k in'BY' and i%2:put(mu,t,bp(ns(.05),5000,12000)*np.exp(-T(.05)*70),.10)
    i+=1;t+=b8
dl=int(.23*SR);w=np.zeros(N)
for j in range(1,4):w[dl*j:]+=mu[:-dl*j]*.3**j
mu+=w
en=np.sqrt(np.convolve(v**2,np.ones(4800)/4800,'same'));dk=1-.5*np.clip(en/(.25*en.max()),0,1);dk=np.convolve(dk,np.ones(7200)/7200,'same')
y=v*.95+mu*dk*.62+fx*(.55+.45*dk)*.62;y[-int(.3*SR):]*=np.linspace(1,0,int(.3*SR))
y/=np.abs(y).max()*1.05
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-14:TP=-2:LRA=11','-ar','48000','-ac','2',K+'mix.wav'],input=y.astype(np.float32).tobytes(),check=True)
