import json, numpy as np, wave, sys
# kullanım: mix.py <ses_klasoru_onek> <dur.json> <muzik.wav> <cikti.wav>
on, durf, mz, out = sys.argv[1:5]
D=json.load(open(durf)); SR=44100
mix=np.zeros((int(SR*(sum(D)+0.5)),2),np.float32); t=0.0
for i,d in enumerate(D):
    w=wave.open(f"{on}{i:02d}.wav"); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2).astype(np.float32)/32768
    st=int(SR*(t+0.15)); mix[st:st+len(a)]+=a; t+=d
vm=np.abs(mix).max(1)
w=wave.open(mz); m=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2).astype(np.float32)/32768
m=m[:len(mix)]
if len(m)<len(mix): m=np.pad(m,((0,len(mix)-len(m)),(0,0)))
k=int(SR*0.25); env=np.convolve(vm,np.ones(k)/k,mode="same")
duck=np.where(env>0.02,0.16,0.32); duck=np.convolve(duck,np.ones(int(SR*0.3))/int(SR*0.3),mode="same")
fo=int(SR*2.5); m[-fo:]*=np.linspace(1,0,fo)[:,None]
o=mix*0.95+m*duck[:,None]; o/=max(1.0,np.abs(o).max()/0.95)
with wave.open(out,"wb") as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((o*32767).astype(np.int16).tobytes())
print("ok")
