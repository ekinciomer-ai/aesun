import subprocess,numpy as np
from scipy.io import wavfile
def rd(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
def sik(x,mx):
    k=480;n=len(x)//k;e=np.abs(x[:n*k]).reshape(n,k).max(1)>.012
    i0=np.argmax(e);i1=n-np.argmax(e[::-1]);out=[];i=max(0,i0-3);S=min(n,i1+6)
    while i<S:
        j=i
        while j<S and not e[j]:j+=1
        m=j-i
        if m>mx*100: h=int(mx*50);out+=[x[i*k:(i+h)*k],x[(j-h)*k:j*k]]
        elif m:out.append(x[i*k:j*k])
        i=j
        while j<S and e[j]:j+=1
        out.append(x[i*k:j*k]);i=j
    return np.concatenate(out)
def w(n,x): wavfile.write(n,48000,(np.clip(x,-1,1)*32767).astype(np.int16))
ac=sik(rd('AC.mp3'),.30);P=[sik(rd(f'P{i}.mp3'),.52) for i in(1,2,3)]
r=[np.sqrt((p[np.abs(p)>.01]**2).mean()) for p in P+[ac]];P=[p*(r[0]/q) for p,q in zip(P,r)];ac=ac*(r[0]/r[3])
g=np.zeros(int(.38*48000),np.float32);t=np.concatenate([P[0],g,P[1],g,P[2]]);w('ac.wav',ac);w('anl.wav',t);print(len(ac)/48000,len(t)/48000)
