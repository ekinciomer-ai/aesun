import subprocess,numpy as np,json,re,wave
SR=48000
src=open('sahne.js').read();MET=json.loads(re.search(r'const METIN=(\[.*?\]);',src,re.S).group(1))
def oku(f,ex=''):
    return np.frombuffer(subprocess.run(f'ffmpeg -v error -i {f} {ex} -ac 1 -ar {SR} -f f32le -',shell=True,capture_output=True).stdout,np.float32).copy()
ARA=.28;BAS=.15;parca=[];kel=[];V=[];t=BAS
for i,m in enumerate(MET):
    a=oku(f'ses/TARIM_01_FISTIK_TR__S{i+1:02d}.mp3','-af highpass=f=70,loudnorm=I=-16:TP=-2:LRA=7')
    n=480;e=np.sqrt(np.convolve(a**2,np.ones(n)/n,'same'));e=np.array([e[k*n] for k in range(len(a)//n)]);s=e>.012
    ix=np.where(s)[0];i0=max(0,ix[0]-4);i1=min(len(s),ix[-1]+10);a=a[i0*n:i1*n];s=s[i0:i1]
    # kısa boşlukları konuşma say
    k=0
    while k<len(s):
        if not s[k]:
            j=k
            while j<len(s) and not s[j]:j+=1
            if j-k<11:s[k:j]=True
            k=j
        else:k+=1
    cs=np.cumsum(s)/max(1,s.sum());w=m.split(' ');ag=np.array([len(q)+1.6 for q in w],float);c=np.r_[0,np.cumsum(ag)/ag.sum()]
    bul=lambda q:np.searchsorted(cs,q)*n/SR
    kel.append([dict(q=q,a=round(t+bul(c[j]+1e-4),3),b=round(t+bul(c[j+1]-1e-4),3)) for j,q in enumerate(w)])
    d=len(a)/SR;parca.append(round(d,3));f=int(.01*SR);a[:f]*=np.linspace(0,1,f);a[-f:]*=np.linspace(1,0,f);V.append((t,a));t+=d+ARA
SURE=t-ARA+1.6;N=int(SURE*SR);json.dump(dict(parca=parca,ara=ARA,bas=BAS,kelime=kel),open('zaman.json','w'),ensure_ascii=False)
B=[v[0] for v in V];P=parca
ses=np.zeros(N)
for b,a in V:
    i=int(b*SR);ses[i:i+len(a)]+=a[:N-i]
r=np.random.default_rng(3);fx=np.zeros(N)
def koy(t,x,g):
    i=int(max(0,t)*SR);x=x[:max(0,N-i)];fx[i:i+len(x)]+=x*g
def bant(x,lo,hi):
    F=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(F*(f>lo)*(f<hi)*np.minimum(1,f/(lo+1)),len(x))
def whoosh(d=.5):
    n=int(d*SR);x=r.standard_normal(n);o=np.zeros(n);q=6
    for k in range(q):
        z=bant(x,250+k*330,700+k*520);e=np.exp(-((np.arange(n)/n-(k+.8)/q)/.16)**2);o+=z*e
    return o/np.abs(o).max()
def pop(f=620):
    n=int(.14*SR);u=np.arange(n)/SR;return np.sin(2*np.pi*(f*u+240*u*u*4))*np.exp(-u*34)
def cizir(d=1.4,yog=140):
    n=int(d*SR);o=np.zeros(n)
    for _ in range(int(d*yog)):
        i=r.integers(0,n-900);k=r.integers(120,800);o[i:i+k]+=r.standard_normal(k)*np.exp(-np.arange(k)/(k*.22))*r.uniform(.2,1)
    o=bant(o,180,5200);return o/np.abs(o).max()*np.minimum(1,np.minimum(np.linspace(0,8,n),np.linspace(8,0,n)))
def vur():
    n=int(.5*SR);u=np.arange(n)/SR;g=np.sin(2*np.pi*(78*u+22*np.exp(-u*30)))*np.exp(-u*14);h=bant(r.standard_normal(n),400,4500)*np.exp(-u*26);m=np.sin(2*np.pi*1900*u)*np.exp(-u*40)*.18;return g+h/np.abs(h).max()*.7+m
def isil(d=1.0):
    n=int(d*SR);o=np.zeros(n)
    for k in range(9):
        i=int(k*d/11*SR);u=np.arange(n-i)/SR;o[i:]+=np.sin(2*np.pi*r.choice([1568,1760,2093,2349,2637])*u)*np.exp(-u*9)
    return o/np.abs(o).max()
def gerin(d=1.5):
    n=int(d*SR);u=np.arange(n)/SR;f=170+260*(u/d)**2;x=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*.4+np.sin(4*np.pi*np.cumsum(f)/SR);x*=.6+.4*np.sin(2*np.pi*23*u);return bant(x,150,2600)*np.sin(np.pi*u/d)**.7*.6
for i in range(1,10):koy(B[i]-.36,whoosh(),.30)
koy(0,whoosh(.4),.28);koy(B[0]+P[0]*.45,pop(520),.34);koy(B[0]+P[0]*.45,vur(),.30)
for s,k in[(1,.12),(1,.72),(2,.02),(3,.8),(4,.55),(5,.78),(7,.16),(7,.66),(8,.42)]:koy(B[s]+P[s]*k,pop(560+30*s),.34)
koy(B[3]+P[3]*.2,gerin(P[3]*.6),.13);koy(B[4]+P[4]*.12,cizir(P[4]*.72,150),.36);koy(B[5]+P[5]*.22,cizir(P[5]*.4,90),.26);koy(B[5]+P[5]*.7,pop(300),.4);koy(B[5]+P[5]*.7,cizir(.35,260),.3)
koy(B[6]+P[6]*.45,cizir(P[6]*.5,70),.2);koy(B[6]+P[6]*.5,vur(),.3);koy(B[7]+.3,isil(2.2),.12)
for k in(.3,.52,.74):koy(B[8]+P[8]*k,vur(),.6);koy(B[8]+P[8]*k,cizir(.6,190),.34)
koy(B[9]+P[9]*.35,whoosh(.9),.2);koy(SURE-1.5,isil(1.3),.14);koy(SURE-1.55,vur(),.4)
mz=np.resize(oku('fon.mp3'),N);rms=np.sqrt(np.mean(mz**2));mz*=.085/rms
g=np.sqrt(np.convolve(ses**2,np.ones(9600)/9600,'same'));duck=1-.62*np.clip(g/.06,0,1);k=9600;duck=np.convolve(duck,np.ones(k)/k,'same')
fd=np.ones(N);fd[-int(.7*SR):]=np.linspace(1,0,int(.7*SR));fd2=np.convolve(1-.8*np.clip(g/.06,0,1),np.ones(4800)/4800,'same');mix=ses+fx*.75*fd2+mz*.85*duck*fd
mix=np.tanh(mix*1.05)
with wave.open('ham.wav','wb') as w:
    w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(mix,-1,1)*32000).astype(np.int16).tobytes())
subprocess.run('ffmpeg -y -v error -i ham.wav -af loudnorm=I=-15:TP=-1.5:LRA=8 -ar 48000 -ac 2 son.wav',shell=True)
print(SURE,parca)
