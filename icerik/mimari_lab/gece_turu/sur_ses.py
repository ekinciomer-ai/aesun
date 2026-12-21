import numpy as np,json,subprocess,wave
R=48000;T=json.load(open('surus.json'));B=json.load(open('bilgi.json'));N=int(T['sure']*R);t=np.arange(N)/R;rng=np.random.default_rng(3)
q=np.array(B['v']);g=np.arange(len(q))/20;v=np.interp(t,g,q[:,0]);e=np.interp(t,g,np.abs(q[:,1]));a=np.gradient(np.interp(np.arange(0,T['sure']+1,.05),g,q[:,0]),.05);a=np.interp(t,np.arange(0,T['sure']+1,.05)[:len(a)],a)
def bant(n,a,b):
    f=np.fft.rfft(rng.standard_normal(n));w=np.fft.rfftfreq(n,1/R);f*=np.exp(-((np.log(w+1)-np.log((a*b)**.5))/(np.log(b/a)/1.6))**2);s=np.fft.irfft(f,n);return s/np.abs(s).max()
k=v*3.6;vt=np.digitize(k,[18,34,50]);dv=np.array([0,18,34,50])[vt];rp=.28+.62*np.clip((k-dv)/17,0,1);rp=np.where(k<2,.2,rp);c=np.ones(4800)/4800;rp=np.convolve(rp,c,'same')
ph=2*np.pi*np.cumsum(28+rp*82)/R;yuk=np.convolve(np.clip(.55+a*.16,.25,1.),np.ones(9600)/9600,'same')
M=sum(np.sin(ph*h+h*.7)*w for h,w in((1,.7),(2,1),(3,.45),(4,.5),(6,.25),(8,.14)));M=np.tanh(M*.8)*yuk*(.55+.45*rp)
X=M*.085+bant(N,90,600)*np.clip(v/17,0,1)**1.4*.10+bant(N,900,3800)*np.clip(e*v*v/4.6-.55,0,1)*.02
def koy(s,b,g=1.):
    i=int(max(0,b)*R);n=min(len(s),N-i);
    if n>0:X[i:i+n]+=s[:n]*g
def nota(f,d):
    u=np.arange(int(d*R))/R;return (np.sin(2*np.pi*f*u)+.35*np.sin(4*np.pi*f*u)+.15*np.sin(6*np.pi*f*u))*np.exp(-u*7)*np.minimum(1,u*300)
D=B['dur']
for i,d in enumerate(D[:-1]):
    for j,f in enumerate((659,880,1319)):koy(nota(f,.6),d['t']+j*.075,.11)
for j,f in enumerate((523,659,784,1047,784,1047,1319)):koy(nota(f,.9),T['Z']['son']+.9+j*.13,.12)
for a0,b0,_ in T['sinyal']:
    x=a0
    while x<b0:
        u=np.arange(int(.03*R))/R;koy(np.sin(2*np.pi*1900*u)*np.exp(-u*220),x,.06);koy(np.sin(2*np.pi*1300*u)*np.exp(-u*220),x+.36,.05);x+=.72
for c0,_ in T['Z']['kamera'][1:]:
    n=int(.35*R);u=np.linspace(0,1,n);koy(bant(n,400,3000)*np.sin(np.pi*u**.6)**2,c0-.12,.14)
X*=np.where(t>T['Z']['son'],np.clip(1-(t-T['Z']['son'])/4,.25,1),1)
m=np.frombuffer(subprocess.check_output('ffmpeg -v 0 -i muzik.mp3 -ac 1 -ar 48000 -f f32le -'.split()),np.float32).copy();m=m[np.argmax(np.abs(m)>.01):];Z=np.zeros(N);p=0;xf=2*R
while p<N:
    b=m.copy();b[-xf:]*=np.linspace(1,0,xf)**.5
    if p:b[:xf]*=np.linspace(0,1,xf)**.5
    n=min(len(b),N-p);Z[p:p+n]+=b[:n];p+=len(m)-xf
Z*=.12/np.sqrt((Z**2).mean());S=X+Z;S[-int(1.2*R):]*=np.linspace(1,0,int(1.2*R));S=np.tanh(S)
w=wave.open('ham.wav','wb');w.setparams((1,2,R,0,'NONE',''));w.writeframes((np.clip(S,-1,1)*32767).astype('<i2').tobytes());w.close()
subprocess.check_call('ffmpeg -y -v error -i ham.wav -af loudnorm=I=-14:TP=-1.5:LRA=9 -ar 48000 -ac 2 ses.wav'.split())
