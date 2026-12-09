import json, numpy as np, wave, sys
SR=44100; rng=np.random.default_rng(11)
D=json.load(open(sys.argv[1])); GIR=sys.argv[2]; CIK=sys.argv[3]; KIND=sys.argv[4] if len(sys.argv)>4 else "izbarco"
NS=len(D)-6
w=wave.open(GIR); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2).astype(np.float32)/32768
a=a.copy()
def lp(x,k):  # basit tek kutuplu alçak geçiren
    y=np.empty_like(x); c=0.0
    for i in range(len(x)): c+=k*(x[i]-c); y[i]=c
    return y
def bp(x,k1,k2): return lp(x,k2)-lp(x,k1)
def add(sig,t,g,pan=0.0):
    i=int(t*SR); 
    if i<0: sig=sig[-i:]; i=0
    j=min(len(a),i+len(sig)); a[i:j,0]+=sig[:j-i]*g*(1-pan); a[i:j,1]+=sig[:j-i]*g*(1+pan)
def env(n,att=0.05,rel=0.2):
    t=np.arange(n)/SR; T=n/SR
    return np.minimum(1,t/att)*np.minimum(1,(T-t)/rel)
def whoosh(dur=0.45):
    n=int(SR*dur); x=rng.normal(0,1,n); y=np.zeros(n); c=0.0
    for i in range(n):
        k=0.02+0.25*np.sin(np.pi*i/n); c+=k*(x[i]-c); y[i]=c
    return y*np.sin(np.pi*np.arange(n)/n)**2*0.5
def rope_rub(dur):  # halat sürtünmesi: tanecikli bant geçiren gürültü
    n=int(SR*dur); x=rng.normal(0,1,n); y=bp(x,0.05,0.35)
    grain=np.repeat(rng.uniform(0.3,1.0,n//400+1),400)[:n]
    sw=0.6+0.4*np.sin(2*np.pi*np.arange(n)/SR*2.2)
    return y*grain*sw*env(n,0.08,0.25)*0.9
def creak(dur=0.7):
    n=int(SR*dur); t=np.arange(n)/SR
    f=90+40*np.sin(2*np.pi*3*t); ph=np.cumsum(f)/SR
    s=np.sign(np.sin(2*np.pi*ph))*0.4+rng.normal(0,0.15,n)
    k=int(SR*0.002); s=np.convolve(s,np.ones(k)/k,'same')
    return s*np.exp(-t*2.5)*np.minimum(1,t/0.05)*0.18
def chime():
    n=int(SR*1.6); t=np.arange(n)/SR
    s=sum(np.sin(2*np.pi*f*t)*g*np.exp(-t*d) for f,g,d in [(1318.5,0.5,3),(1975.5,0.3,4),(2637,0.15,6),(987.8,0.35,2.5)])
    return s*np.minimum(1,t/0.004)*0.35
def impact():
    n=int(SR*0.9); t=np.arange(n)/SR
    return (np.sin(2*np.pi*(45+60*np.exp(-t*18))*t)*np.exp(-t*5)+lp(rng.normal(0,1,n),0.05)*np.exp(-t*12)*0.6)*0.6
def waves(dur):
    n=int(SR*dur); x=lp(rng.normal(0,1,n),0.04); t=np.arange(n)/SR
    sw=(0.5+0.5*np.sin(2*np.pi*t/2.8-1.2))**2
    return x*sw*env(n,0.4,0.6)*2.2
def wood_creak():
    n=int(SR*0.9); t=np.arange(n)/SR; f=140+30*np.sin(2*np.pi*1.3*t)
    s=np.sin(2*np.pi*np.cumsum(f)/SR)*(rng.uniform(0.5,1,n)>0.7)
    return lp(s,0.2)*np.sin(np.pi*t/t[-1])*0.25
def wind_leaves(dur):
    n=int(SR*dur); x=bp(rng.normal(0,1,n),0.08,0.5); t=np.arange(n)/SR
    return x*(0.5+0.5*np.sin(2*np.pi*t*0.4))*env(n,0.4,0.6)*0.7
def bird():
    n=int(SR*0.18); t=np.arange(n)/SR
    f=3200+1800*np.sin(2*np.pi*t*22)*np.exp(-t*8); 
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*t/t[-1])**2*0.25
def clink():
    n=int(SR*1.4); t=np.arange(n)/SR
    s=sum(np.sin(2*np.pi*f*t)*np.exp(-t*d) for f,d in [(2210,6),(3470,8),(5210,11),(6890,14),(1290,4)])
    return s*np.minimum(1,t/0.002)*0.12
def chain(dur=0.6):
    s=np.zeros(int(SR*dur))
    for k in range(7):
        c=clink()[:int(SR*0.25)]*rng.uniform(0.3,0.7); i=int(SR*rng.uniform(0,dur-0.26))
        s[i:i+len(c)]+=c
    return s
T=np.concatenate([[0],np.cumsum(D)])
add(impact(),0.0,0.8); add(whoosh(0.8),0.0,0.2)
for j in range(1,NS+1): add(whoosh(),T[j]-0.15,0.15)
add(whoosh(),T[NS+1]-0.15,0.15); add(creak(),T[NS+1]+0.2,1.0)
add(whoosh(0.7),T[NS+2]-0.2,0.2); add(chime(),T[NS+2]+0.1,0.7)
u0=NS+3
for j in range(3): add(whoosh(),T[u0+j]-0.15,0.15)
if KIND=="izbarco":
    add(wood_creak(),T[u0]+0.8,0.8)
    for k in range(4): add(bird(),T[u0+1]+0.4+k*0.55+rng.uniform(0,0.2),0.6,pan=rng.uniform(-0.6,0.6))
    add(clink(),T[u0+2]+0.25,0.9); add(chain(0.8),T[u0+2]+0.5,0.6)
elif KIND=="sekiz":
    add(clink(),T[u0]+0.3,0.7); add(wood_creak(),T[u0+1]+0.5,0.8); add(clink(),T[u0+2]+0.3,0.6)
elif KIND=="kazik":
    for k in range(4): add(bird(),T[u0]+0.4+k*0.6+rng.uniform(0,0.2),0.6,pan=rng.uniform(-0.6,0.6))
    add(wood_creak(),T[u0+1]+0.6,0.8); add(clink(),T[u0+2]+0.3,0.6)
a/=max(1.0,np.abs(a).max()/0.95)
with wave.open(CIK,"wb") as o:
    o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((a*32767).astype(np.int16).tobytes())
print("ok")
