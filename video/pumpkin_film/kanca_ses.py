import numpy as np, subprocess
SR=48000
def load(p):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout; return np.frombuffer(r,np.float32).astype(float)
S='/root/tampon/yumurta-stili/stories/'
v=load(S+'pumpkin-kanca/voice/voice.wav'); sfx=load(S+'pumpkin-cati/audio/sfx.wav'); mus=load(S+'pumpkin-cati/audio/music.wav')
D=7.45; N=int(D*SR); out_s=np.zeros(N); v=np.pad(v,(0,max(0,N-len(v))))[:N]
CUTS=[[0,1.8,17.3],[1.8,3.05,20.1],[3.05,4.3,7.0],[4.3,7.45,23.0]]
rng=np.random.default_rng(3)
for a,b,c in CUTS:
    i,j=int(a*SR),int(b*SR); k=int(c*SR); seg=sfx[k:k+(j-i)]; out_s[i:i+len(seg)]+=seg
    w=rng.standard_normal(int(.4*SR)); X=np.fft.rfft(w); f=np.fft.rfftfreq(len(w),1/SR); w=np.fft.irfft(X/(1+(300/np.maximum(f,1))**4)/(1+(f/3500)**4),len(w)); tt=np.arange(len(w))/SR
    if a>0: s=int((a-.25)*SR); out_s[s:s+len(w)]+=w*np.sin(np.pi*tt/.4)**2*.25
t=np.arange(N)/SR
drone=sum(np.sin(2*np.pi*f*t)*g for f,g in [(73.4,.5),(110,.3),(146.8,.15)])*np.minimum(1,t/1.2)*np.minimum(1,(D-t)/.4)
hit=np.sin(2*np.pi*55*t)*np.exp(-t*3); 
def rms(x): x=x[np.abs(x)>1e-5]; return np.sqrt(np.mean(x**2)) if len(x) else 1
vr=rms(v); m=v+out_s*(vr/max(rms(out_s),1e-6))*10**(-14/20)+drone*(vr/rms(drone))*10**(-22/20)+hit*.15
m=m/np.abs(m).max()*.7
st=np.stack([m,m],1).astype(np.float32)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-14:TP=-2.8',  '/home/claude/film/kanca_mix.wav'],input=st.tobytes(),check=True)
print('ok')
