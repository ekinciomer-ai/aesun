# Sesler -> sahne süreleri, altyazı zamanları (plan.json) ve ses miksi (ses.wav)
import sys,re,json,math,glob,subprocess,numpy as np
from scipy.signal import butter,sosfilt
sys.path.insert(0,'/home/claude/hib'); from temizle import temiz,oku
SR=48000;FPS=30;ARA=.30
SES=[temiz(f'ham/tlk_s{i:02d}.mp3') for i in range(1,11)]
SES=[x*(.10/np.sqrt(np.mean(x[np.abs(x)>.01]**2))) for x in SES]
ALT=json.load(open('alt.json'))
D=[math.ceil((len(x)/SR+.12+ARA+(1.1 if i==9 else 0))*FPS)/FPS for i,x in enumerate(SES)];T0=np.r_[0,np.cumsum(D)];TOT=T0[-1]
def esler(x):
    e=np.convolve(np.abs(x),np.ones(1920)/1920,'same')[::480];q=e<max(e.max()*.05,1e-5);r=[];i0=None
    for k,v in enumerate(q):
        if v and i0 is None:i0=k
        if not v and i0 is not None:(k-i0>7) and r.append((i0*.01,k*.01));i0=None
    return r
hece=lambda w:max(1,len(re.findall(r"[aeiouyáéíóú]+",re.sub(r"(?<=[^aeiou])e(?=[.,?]?$)","",w.lower()) if 'es'=="en" else w.lower())))
SAY={'−17':6,'−15':4,'7':2,'100':1.5,'−1,6':6,'3':1,'4':2}
alt=[];ELLE={}
for i,(m,x) in enumerate(zip(ALT,SES)):          # "|" öbek sınırı: en iyi bölme (süre beklentisi + sessizlik ödülü, noktalamada uzun sessizlik)
    ob=[q.split() for q in m.split('|')];n=np.array([sum(SAY.get(w,hece(w)) for w in q)+.5 for q in ob]);L=len(x)/SR;es=esler(x);K=len(ob)
    ne=n/n.sum()*(L-sum(e-s for s,e in es));AD=[(0,0,0)]+sorted([(s,e,e-s) for s,e in es if s>.2 and e<L-.2]+[(g,g,0) for g in np.arange(.3,L-.2,.05)])+[(L,L,0)]
    ic=lambda a,b:(b-a)-sum(max(0,min(b,e)-max(a,s)) for s,e in es)
    M=len(AD);C=np.full((K+1,M),1e9);Q=np.zeros((K+1,M),int);C[0,0]=0
    for j in range(1,K+1):
        nokta=ob[j-1][-1][-1] in '.?!,'
        for t in(range(1,M-1) if j<K else[M-1]):
            g=AD[t][2];od=0 if j==K else((2.2*min(g,.3)/.3-(.9 if g==0 else 0)) if nokta else(.5*min(g,.15)/.15))
            for p in range(t):
                if C[j-1,p]>1e8 or AD[t][0]-AD[p][1]<.25:continue
                d=ic(AD[p][1],AD[t][0]);c=C[j-1,p]+((d-ne[j-1])/ne[j-1])**2*4-od
                if c<C[j,t]:C[j,t]=c;Q[j,t]=p
    t=M-1;S=[t]
    for j in range(K,0,-1):t=Q[j,t];S.append(t)
    S=S[::-1]
    if i in ELLE:AD=[(0,0,0)]+[(z,z,0) for z in ELLE[i]]+[(L,L,0)];S=list(range(K+1))
    for j,q in enumerate(ob):
        a=AD[S[j]][1];b,nx=AD[S[j+1]][:2];h=np.array([max(.4,SAY.get(w,hece(w))) for w in q]);c=np.r_[0,np.cumsum(h)/h.sum()]*(b-a)+a+T0[i]+.12
        alt.append([c[0],nx+T0[i]+.12+(.25 if j==K-1 else 0),[[w,c[k],c[k+1]] for k,w in enumerate(q)]])
CAPA=[[[0.43113772455089827, 2], [0.6395209580838324, 3]], [[0.2543859649122807, 1], [0.4877192982456139, 2]], [[0.40725388601036255, 2], [0.687046632124352, 4]], [[0.28196721311475453, 1], [0.5377049180327871, 2], [0.8000000000000005, 3]], [[0.14089068825910933, 1], [0.6, 4], [0.83, 5]], [[0.62, 2]], [[0.32235294117647, 2], [0.7058823529411765, 5]], [[0.2101167315175094, 1], [0.2941634241245132, 2], [0.4739299610894936, 4], [0.639688715953307, 6], [0.8241245136186764, 7]], [[0.3139175257731949, 2], [0.49793814432989675, 4], [0.7608247422680404, 5]], [[0.6168539325842715, 3]]];k=0;WARP=[]
for i,m in enumerate(ALT):
    q=[max(0,(alt[k+j][0]-T0[i])/D[i]) for j in range(len(m.split('|')))];k+=len(q);WARP.append([[0,0]]+[[x,float(q[y])] for x,y in CAPA[i]]+[[1,1]])
warp=lambda i,u:float(np.interp(u,[p[0] for p in WARP[i]],[p[1] for p in WARP[i]])) if 0<=u<=1 else u
json.dump({'DIL':'es','D':D,'ALT':alt,'WARP':WARP},open('plan.json','w'),ensure_ascii=False);print('süre',round(TOT,2),[round(d,2) for d in D])
r=np.random.default_rng(4);N=int(TOT*SR);v=np.zeros(N);fx=np.zeros(N)
for i,x in enumerate(SES):a=int((T0[i]+.12)*SR);v[a:a+len(x)]+=x[:N-a]
tt=lambda d:np.arange(int(d*SR))/SR;bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x);gur=lambda q:r.normal(0,1,len(q))
def ek(s,u,x,g):a=int(max(0,T0[s]+warp(s,u)*D[s])*SR);x=x[:max(0,N-a)];fx[a:a+len(x)]+=x*g
def wh(d=.55):q=tt(d);return bp(gur(q),300,3000)*np.sin(np.pi*q/d)**2*.5
def pp(f=520):q=tt(.14);return np.sin(2*np.pi*(f*q+f*2*q*q))*np.exp(-q*32)*.5
def cn(f=1250):q=tt(1.);return sum(np.sin(2*np.pi*f*k*q)*np.exp(-q*(5+3*k))/k for k in(1,2.01,3.02))*.2
def ds(d=.5):q=tt(d);return(bp(gur(q),150,3500)*.6+np.sin(2*np.pi*60*q)*np.exp(-q*14))*np.exp(-q*9)
def tik(f=2100):q=tt(.03);return np.sin(2*np.pi*f*q)*np.exp(-q*190)*.6
def catla():
    q=tt(.6);z=np.zeros(len(q))
    for k in(0,.05,.09,.2,.24,.33):a=int(k*SR);y=gur(tt(.05))*np.exp(-tt(.05)*110);z[a:a+len(y)]+=y*r.uniform(.4,1)
    return bp(z,1400,9000)*.9
def ruzgar(d):q=tt(d);return bp(gur(q),180,900)*(.55+.45*np.sin(2*np.pi*.35*q+1))*np.clip(np.minimum(q,d-q)/.5,0,1)
def damla():q=tt(.12);return np.sin(2*np.pi*(700*q+3800*q*q))*np.exp(-q*34)*.5
for i in range(1,10):ek(i,-.2/D[i],wh(),.55)
ek(0,.02,pp(420),.6);ek(1,0,ruzgar(D[1]),.55);ek(0,0,ruzgar(D[0]),.22)
for s,u,f in[(1,.12,430),(1,.5,520),(2,.12,480),(2,.52,620),(3,.1,560),(3,.55,700),(4,.08,520),(5,.62,600),(6,.03,360),(8,.12,560),(8,.33,340),(9,.12,520)]:ek(s,u,pp(f),.7)
ek(2,.8,cn(1180),.6);ek(4,.84,cn(1320),.7);ek(4,.69,ds(),.55);ek(5,.64,cn(1050),.6);ek(5,.2,wh(.4),.5);ek(9,.35,wh(.4),.5)
for k in range(22):ek(6,.34+.34*(k/21)**.9,tik(1500+30*k),.4)
ek(6,.72,ds(),.8);ek(7,.24,catla(),1.);ek(7,.33,catla(),.7)
for k in range(4):ek(7,.55+.33*k/4,tik(900),.9)
ek(7,.82,ds(),.7)
for k in np.arange(.6,.98,.045):ek(8,k,damla()*r.uniform(.5,1),.4)
f=oku('/tmp/fon.mp3');f=f/np.sqrt(np.mean(f**2));x=2*SR;tm=f.copy()
while len(tm)<N:q=np.linspace(0,1,x);tm=np.concatenate([tm[:-x],tm[-x:]*(1-q)+f[:x]*q,f[x:]])
e=np.sqrt(np.convolve(v**2,np.ones(4800)/4800,'same'));dk=sosfilt(butter(1,3,fs=SR,output='sos'),1-.5*np.clip(e/.05,0,1));fd=np.clip((TOT-np.arange(N)/SR)/1.4,0,1)
mx=np.tanh((v+fx*.34+tm[:N]*.030*dk*fd)*1.2)/1.05;mx.astype(np.float32).tofile('/tmp/mx.f32')
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','/tmp/mx.f32','-af','loudnorm=I=-14.5:TP=-1.5:LRA=9','-ar',str(SR),'-ac','2','ses.wav'],check=True)
