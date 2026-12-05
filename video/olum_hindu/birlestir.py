import numpy as np, subprocess, json, os, sys, glob
SR=24000; SRC=os.path.expanduser("~/tampon/hindu_ses"); OUT=os.path.expanduser("~/tampon/hindu_birlestir")
def load(f):
    r=subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout
    return np.frombuffer(r,np.float32).copy()
def pink(n,seed):
    R=np.random.default_rng(seed); w=R.standard_normal(n)
    X=np.fft.rfft(w); f=np.arange(len(X)); f[0]=1; X/=np.sqrt(f); p=np.fft.irfft(X,n)
    return (p/np.abs(p).max()*10**(-62/20)).astype(np.float32)
def clean(x):
    fr=int(SR*.02); n=len(x)//fr; e=np.array([np.sqrt(np.mean(x[i*fr:(i+1)*fr]**2)+1e-12) for i in range(n)])
    on=20*np.log10(e)>-40
    if not on.any(): return x
    a=max(np.argmax(on)-3,0); b=min(n-np.argmax(on[::-1])+4,n)
    # iç sessizlik > 0.45 sn ise 0.3 sn'ye indir
    keep=[]; i=a
    while i<b:
        if not on[i]:
            j=i
            while j<b and not on[j]: j+=1
            L=j-i; k=min(L,15) if L>22 else L
            keep+=list(range(i,i+k)); i=j
        else: keep.append(i); i+=1
    y=np.concatenate([x[k*fr:(k+1)*fr] for k in keep])
    fd=int(SR*.012); y[:fd]*=np.linspace(0,1,fd); y[-fd*3:]*=np.linspace(1,0,fd*3); return y
for L in ["tr","en","es"]:
    m=json.load(open(f"/home/claude/aesun_y/video/olum_hindu/metin_{L}.json"))
    os.makedirs(f"{OUT}/{L}",exist_ok=True)
    for pi,(p,t,_) in enumerate(m["parcalar"]):
        fs=sorted(f for f in glob.glob(f"{SRC}/olum_hindu_{L}_{p.lower()}?.mp3"))
        segs=[]
        for f in fs:
            v2=f.replace(".mp3","_v2.mp3"); f=v2 if os.path.exists(v2) else f
            segs.append(clean(load(f)))
        y=segs[0]
        for s in segs[1:]: y=np.concatenate([y,np.zeros(int(SR*.28),np.float32),s])
        y=y+pink(len(y),pi*7+len(L))
        wav=f"{OUT}/{L}/tmp.wav"; y.tofile(wav+".raw")
        subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i",wav+".raw","-af","atempo=1.1,volume=3.5dB,alimiter=limit=0.89","-b:a","192k",f"{OUT}/{L}/OLUM_HINDU_{L.upper()}__{p}.mp3"],check=True)
        os.remove(wav+".raw")
        print(L,p,len(fs),round(len(y)/SR/1.1,2))
