import numpy as np,json,wave
SR=44100;rs=np.random.RandomState(3)
def T(d):return np.arange(int(d*SR))/SR
def add(b,x,t,v=1,pan=0):
    i=int(t*SR)
    if i<0 or i>=len(b):return
    x=x[:len(b)-i];b[i:i+len(x),0]+=x*v*(1-max(0,pan));b[i:i+len(x),1]+=x*v*(1+min(0,pan))
def lp(x,k):
    n=max(1,int(k));return np.convolve(x,np.ones(n)/n,'same')
def noise(d):return rs.randn(int(d*SR))
def bell(f,d=.7):t=T(d);return (np.sin(2*np.pi*f*t)+.4*np.sin(4.01*np.pi*f*t)*np.exp(-t*6)+.2*np.sin(6.8*np.pi*f*t)*np.exp(-t*14))*np.exp(-t*6)*np.minimum(1,t*300)
def pluck(f,d=.5):t=T(d);return (np.sin(2*np.pi*f*t)+.5*np.sin(4*np.pi*f*t)+.25*np.sin(6*np.pi*f*t))*np.exp(-t*8)*np.minimum(1,t*200)
def thud(f=70,d=.4):t=T(d);return np.sin(2*np.pi*(f*t+f*.12*(1-np.exp(-t*30))))*np.exp(-t*11)+lp(noise(d),40)*np.exp(-t*30)*2
def tap():t=T(.06);return lp(noise(.06),6)*np.exp(-t*70)
def whoosh(d=.5):t=T(d);return lp(noise(d),14)*np.sin(np.pi*t/d)**2
def pad(fs,d,a=1.):
    t=T(d);x=sum(np.sin(2*np.pi*f*t+i)+.5*np.sin(2*np.pi*f*1.004*t)+.25*np.sin(4*np.pi*f*t) for i,f in enumerate(fs));e=np.minimum(1,t/a)*np.minimum(1,(d-t)/a);return x*e/len(fs)
def kick():t=T(.3);return np.sin(2*np.pi*(48*t+6*(1-np.exp(-t*40))))*np.exp(-t*13)
def hat():t=T(.05);n=noise(.05);return (n-lp(n,4))*np.exp(-t*80)
def save(b,f,g=.92):
    b=np.tanh(b*1.1);b*=g/np.abs(b).max();w=wave.open(f,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((b*32767).astype('<i2').tobytes())
def verb(b,d=.28,g=.25):
    o=b.copy()
    for k,(dl,gg) in enumerate([(.031,.5),(.053,.45),(.083,.36),(.127,.28),(.19,.2),(d,.14)]):
        n=int(dl*SR);o[n:]+=b[:-n][:,::-1 if k%2 else 1]*gg*g*2
    return o
A=lambda n:440*2**((n-69)/12)
# ---- PIL ----
D=39;b=np.zeros((D*SR,2));pent=[0,2,4,7,9]
for t,n in json.load(open('ev_a.json')):
    k=n if t<16 or t>19 else n
    m=57+12*(k*.42//5 if 0 else 0)+ (int(k*.36)//5)*12+pent[int(k*.36)%5]
    dense=t>7.6
    add(b,bell(A(m+12),.5),t,.17 if dense else .34,rs.uniform(-.3,.3)); add(b,tap(),t,1.3)
# akorlar (Am F C G -> finalde C majör)
ch={0:[45,52,57,60],1:[41,48,57,60],2:[48,55,60,64],3:[43,50,59,62]}
def P(t0,t1,seq,v,step=2.4):
    t=t0;i=0
    while t<t1-.1:
        d=min(step,t1-t);add(b,pad([A(x) for x in ch[seq[i%len(seq)]]],d+.5,.35),t,v);t+=step;i+=1
P(0,5.4,[0,1],.10,2.7);P(5.4,14.3,[0,1,2,3],.13,2.2);P(19.2,26.7,[0,1,2,3],.16,1.9);P(27.65,38.8,[2,3,1,2],.17,2.8)
def beat(t0,t1,bpm,v):
    s=60/bpm;i=0;t=t0
    while t<t1-.02:
        if i%2==0:add(b,kick(),t,v)
        add(b,hat(),t+s/2,v*.25,.2);i+=1;t+=s/1
beat(7.6,14.25,132,.45);beat(19.7,26.7,144,.6)
arp=[0,7,12,16,12,7];
for i in range(int(7/ .2083)):
    t=19.7+i*.2083
    if t<26.6:add(b,pluck(A(57+[0,3,7,12,10,7][i%6]+(0 if t<23.4 else 3)),.3),t,.10,(-1)**i*.4)
for t in np.arange(0,2.6,.35):add(b,pluck(A(82),.08),t,.10) # düşük pil bip
add(b,whoosh(1.9),2.8,1.6)
for t in (1.95,2.12,2.29,12.0,12.17,12.34,17.8,17.97,18.14,18.31):add(b,pluck(A(67+rs.randint(4)),.13),t,.22,-.4) # kıkırdama
for t0,t1,g in((5.2,7.5,.05),(11,12.8,.09),(17,19.5,.05)):
    for t in np.arange(t0,t1,.19):add(b,pluck(A(76+rs.choice([0,3,5,7,12])),.09),t,g,-.4) # telefon
add(b,lp(noise(.5),3)*np.exp(-T(.5)*7),14.3,.45);add(b,thud(60),14.32,.6);x=T(2.3);add(b,np.sin(2*np.pi*(620*x-115*x*x))*.5*np.minimum(1,x*9),14.7,.14)
for i in range(12):
    t=14.8+2.1*(i/12)**.75;add(b,thud(80+i*4,.2),t,.5);add(b,bell(A(76-i*2),.25),t,.12)
add(b,thud(48,.8),16.95,1.3)
add(b,whoosh(.4),18.4,.9);add(b,pluck(A(57)),19.1,.4)
add(b,whoosh(.75),22,1.8);add(b,thud(75),22.75,.6)
for t in(23.6,23.85,24.05,24.3):add(b,pluck(A(80),.07),t,.18)
add(b,tap(),27.36,2);add(b,tap(),27.6,3);add(b,thud(55,.9),27.62,1)
for i,m in enumerate([60,64,67,72,76,79,84]):add(b,bell(A(m),1.8),27.65+i*.055,.22,(-1)**i*.3)
x=T(1.2);add(b,np.sin(2*np.pi*(300*x-90*x*x))*np.exp(-x*2),29.3,.18)
for t in np.arange(30.7,31.6,.19):add(b,tap(),t,1.4)
add(b,whoosh(.8),32,.9);add(b,tap(),32.9,2.5)
add(b,np.sin(2*np.pi*(200*T(.5)+700*T(.5)**2))*np.minimum(1,T(.5)*9),32.95,.13);add(b,bell(A(72),1.2),33.38,.5);add(b,bell(A(79),1.2),33.5,.4)
for t in np.arange(35.75,36.7,.24):add(b,tap(),t,1.4)
for i,m in enumerate([60,67,72,76]):add(b,bell(A(m),1.6),37.48+i*.07,.32)
b=verb(b);n=int(.4*SR);b[-n:]*=np.linspace(1,0,n)[:,None];save(b,'pil.wav')
# ---- DRON ----
e=json.load(open('ev_b.json'));TL=e['TL'];N=int(e['DUR']*SR);b=np.zeros((N,2));t=np.arange(N)/SR
tr=np.array(e['track'],float);ft=np.arange(len(tr))/30;vy=np.interp(t,ft,tr[:,0])
lost=sum(((t>p[1])*1. for p in e['parts']));f=128+vy*.022+lost*6+np.sin(t*2*np.pi*(6+lost))*lost*2.2
f*=np.where(t>TL,np.exp(-(t-TL)*5),1);ph=2*np.pi*np.cumsum(f)/SR
buzz=sum(np.sin(ph*k*(1+.004*k))/k for k in(1,2,3,5,7));env=np.where(t>TL,np.exp(-(t-TL)*8),1)*np.minimum(1,t*4)*(1+.35*np.sin(2*np.pi*13*t)*lost/6)
b+=(buzz*env*.045)[:,None];wind=lp(rs.randn(N),30)*.12*env;b+=wind[:,None]
def zap():x=T(.25);return np.sign(np.sin(2*np.pi*70*x))*noise(.25)*np.exp(-x*16)*.3
for tt,k in e['ev']:
    p=rs.uniform(-.3,.3)
    if k=='rip':add(b,noise(.3)*np.exp(-T(.3)*11)*(np.sin(2*np.pi*55*T(.3))>-.3)*.5,tt,.30)
    elif k=='ucak':add(b,(noise(.2)-lp(noise(.2),3))*np.exp(-T(.2)*20),tt,.16,p);add(b,thud(150,.12),tt,.25)
    elif k=='camasir':add(b,whoosh(.3),tt,.9)
    elif k=='ucurtma':add(b,lp(noise(.25),3)*np.exp(-T(.25)*16),tt,.3,p)
    elif k=='balon':add(b,noise(.08)*np.exp(-T(.08)*60),tt,.5,p)
    elif k=='canak':add(b,bell(310,.9)+bell(523,.7)*.6+bell(811,.5)*.4,tt,.26,p);add(b,thud(90,.25),tt,.5)
    elif k=='fisek':
        add(b,thud(50,.6),tt,.8)
        for i in range(16):add(b,noise(.025)*np.exp(-T(.025)*150),tt+.12+rs.rand()*.6,.25,rs.uniform(-.8,.8))
    elif k=='dron':add(b,zap(),tt,.9,p);add(b,thud(110,.2),tt,.5)
    elif k=='part':x=T(.3);add(b,np.sin(2*np.pi*(700*x-900*x*x))*np.exp(-x*9),tt+.05,.13,p)
    elif k=='thud':add(b,thud(48,.7),tt,1.1)
for i in range(5):add(b,pluck(1500,.07),TL-2.2+i*.45,.10)
x=T(.6);add(b,np.sin(2*np.pi*(620*x-420*x*x))*np.exp(-x*3),TL,.2)
add(b,thud(120,.15),TL+1.35,.4);add(b,tap(),TL+1.55,2)
for i,m in enumerate([72,76,79,84]):add(b,bell(A(m),1.4),TL+1.8+i*.09,.26)
add(b,pluck(A(48),.5),TL+2.8,.5);add(b,pluck(A(47),.8),TL+3.05,.5)
v=np.load('vo.npy');v=v[:N];v=np.pad(v,(0,N-len(v)));v=v-lp(v,500);en=lp(np.abs(v),2200);v=v/np.maximum(en,.03)**.35;v=np.tanh(v*1.4/np.abs(v).max()*1.6)
duck=1-.62*np.clip(lp(np.abs(v),6000)*9,0,1);b=b*duck[:,None]+v[:,None]*.62
n=int(.2*SR);b[-n:]*=np.linspace(1,0,n)[:,None];save(b,'dron.wav')
