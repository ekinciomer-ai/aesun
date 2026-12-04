# Ağır, saygılı kodla müzik: Re minör pad (yaylı benzeri), alçak drone, rüzgâr, akşam kuşları, geçişlerde yumuşak whoosh. Telif yok.
import sys, json, numpy as np, subprocess
SR=48000; voice=sys.argv[1]; words=json.load(open(sys.argv[2])); out=sys.argv[3]
raw=subprocess.run(['ffmpeg','-v','error','-i',voice,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
v=np.frombuffer(raw,np.float32).astype(float)
P={}
for w in words['words']: p=P.setdefault(w['part'],[w['start'],w['end']]); p[0]=min(p[0],w['start']); p[1]=max(p[1],w['end'])
dur=max(len(v)/SR, words['words'][-1]['end']+1.4); n=int(dur*SR); t=np.arange(n)/SR; rng=np.random.default_rng(5)
def env(a,b,fi=1.5,fo=1.5): return np.clip((t-a)/fi,0,1)*np.clip((b-t)/fo,0,1)
def tone(f,detune=.003):
    s=sum(np.sin(2*np.pi*f*(1+d)*t+ph) for d,ph in [(-detune,0),(0,1.3),(detune,2.1)])
    s+=.35*sum(np.sin(2*np.pi*2*f*(1+d)*t) for d in [-detune,detune]); return s/4
D=73.42; chords=[[D,D*1.189,D*1.498],[D*.89,D*1.122,D*1.335],[D*.794,D*1.0,D*1.189],[D*.89,D*1.122,D*1.498]]
pad=np.zeros(n); L=dur/len(chords)
for i,c in enumerate(chords):
    a,b=i*L,(i+1)*L+.8; e=env(a,b,1.2,1.2)
    for f in c: pad+=tone(f*2)*e*.33
pad*=(1+.15*np.sin(2*np.pi*.18*t))
drone=np.sin(2*np.pi*D/2*t)*.25*env(0,dur,2,2)
noise=rng.standard_normal(n); k=np.ones(400)/400
wind=np.convolve(noise,k,'same')*(.6+.4*np.sin(2*np.pi*.07*t))*3.0
def bird(t0):
    s=np.zeros(n); i0=int(t0*SR); m=int(.12*SR)
    if i0+m<n: tt=np.arange(m)/SR; s[i0:i0+m]=np.sin(2*np.pi*(2600+1800*tt/.12)*tt)*np.hanning(m)*.12
    return s
birds=sum(bird(x) for x in [1.3,1.45,4.2,7.6,7.72,9.9]+[b for b in [35.2,35.35,40.1,48.3,48.45,50.6] if b<dur-.5])
def whoosh(t0,l=.6):
    s=np.zeros(n); i0=int(max(0,t0-l/2)*SR); m=int(l*SR)
    if i0+m<n: x=rng.standard_normal(m); x=np.convolve(x,np.ones(30)/30,'same'); s[i0:i0+m]=x*np.hanning(m)*1.2
    return s
p1=P['P01']; p2=P['P02']; cut1=p1[0]+(p1[1]-p1[0])*.62; cut2=p2[0]
cuts=[cut1]+[P[f'P{k:02d}'][0]+.12 for k in range(2,11) if f'P{k:02d}' in P]
if 'P05' in P: cuts.append(P['P05'][0]+(P['P05'][1]-P['P05'][0])*.62+.1)
sfx=sum(whoosh(c) for c in cuts)
shim=np.zeros(n); a=P['P10'][0]+(P['P10'][1]-P['P10'][0])*.3 if 'P10' in P else p2[0]+(p2[1]-p2[0])*.55
for k2,f in enumerate([587.3,880,1174.7]): shim+=np.sin(2*np.pi*f*t)*np.exp(-np.clip(t-a-k2*.12,0,None)*1.2)*(t>a+k2*.12)*.08
music=pad*.55+drone+shim; amb=wind*.08+birds+sfx*.35
vv=np.zeros(n); vv[:len(v)]=v[:n]
duck=np.convolve((np.abs(vv)>.02).astype(float),np.ones(SR//5)/(SR//5),'same'); duck=1-.5*np.clip(duck*3,0,1)
rms=lambda x: np.sqrt(np.mean(x**2)+1e-12)
music*= (rms(vv)/rms(music))*10**(-15/20)
y=vv+music*duck+amb*(rms(vv)/rms(amb+1e-9))*10**(-24/20)
y=y/np.abs(y).max()*.9
subprocess.run(['ffmpeg','-v','error','-y','-f','f64le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-14:TP=-2.8:LRA=11','-ar','48000',out],input=y.tobytes(),check=True)
print('->',out, round(dur,2),'sn')
