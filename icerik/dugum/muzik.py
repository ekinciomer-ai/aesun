import numpy as np, sys, wave
SR=44100; BPM=96; beat=60/BPM; DUR=float(sys.argv[1]) if len(sys.argv)>1 else 50
N=int(SR*DUR); out=np.zeros((N,2))
rng=np.random.default_rng(7)
def note(f): return 440*2**((f-69)/12)
def ks(freq, dur, damp=0.996):
    n=int(SR*dur); p=int(SR/freq); buf=rng.uniform(-1,1,p); y=np.zeros(n)
    for i in range(n):
        y[i]=buf[i%p]; buf[i%p]=damp*0.5*(buf[i%p]+buf[(i+1)%p])
    return y
def add(sig, t, gain=1.0, pan=0.0):
    i=int(t*SR); j=min(N, i+len(sig))
    if i>=N: return
    out[i:j,0]+=sig[:j-i]*gain*(1-pan)/1.0; out[i:j,1]+=sig[:j-i]*gain*(1+pan)/1.0
# akorlar: Am F C G (MIDI)
CH=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]]
bar=4*beat
# pad
t=np.arange(int(SR*bar))/SR
env=np.minimum(1,t/0.6)*np.minimum(1,(bar-t)/0.6)
pads={}
for k,c in enumerate(CH):
    s=sum(np.sin(2*np.pi*note(m-12)*t)*0.5+np.sin(2*np.pi*note(m)*t*1.003)*0.25 for m in c)
    pads[k]=s*env*0.05
plk={}
for c in CH:
    for m in c+[c[0]+12, c[1]+12]:
        if m+12 not in plk: plk[m+12]=ks(note(m+12),0.9)
tt=0.0; b=0
while tt<DUR:
    k=b%4; c=CH[k]
    add(pads[k], tt, 1.0)
    arp=[c[0]+12,c[1]+12,c[2]+12,c[1]+12,c[0]+24,c[2]+12,c[1]+12,c[2]+12]
    for i,m in enumerate(arp):
        if m not in plk: plk[m]=ks(note(m),0.9)
        add(plk[m], tt+i*beat/2, 0.16, pan=(-0.4 if i%2 else 0.4))
    # bas
    bs=ks(note(c[0]-12),1.6,0.998); add(bs, tt, 0.35); add(bs, tt+2*beat, 0.25)
    # davul (2. bardan itibaren)
    if b>=1:
        for q in range(4):
            kt=np.arange(int(SR*0.25))/SR; kick=np.sin(2*np.pi*(55+90*np.exp(-kt*30))*kt)*np.exp(-kt*12)
            if q in (0,2): add(kick, tt+q*beat, 0.45)
            hn=int(SR*0.05); hat=rng.uniform(-1,1,hn)*np.exp(-np.arange(hn)/SR*90)
            hat=np.diff(np.concatenate([[0],hat]))
            add(hat, tt+q*beat+beat/2, 0.10, pan=0.3)
            if q in (1,3):
                sn=rng.uniform(-1,1,int(SR*0.15))*np.exp(-np.arange(int(SR*0.15))/SR*25); add(sn, tt+q*beat, 0.08)
    tt+=bar; b+=1
# giriş/çıkış sönümü + normalize
fi=int(SR*1.0); fo=int(SR*2.5)
out[:fi]*=np.linspace(0,1,fi)[:,None]; out[-fo:]*=np.linspace(1,0,fo)[:,None]
out/=np.max(np.abs(out))*1.12
with wave.open("muzik.wav","wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes())
print("ok")
