"""python perde_duzelt.py giris cikti hedefHz us : cümle cümle perdeyi hedefe yaklaştırır (tek tip ses). Süre değişmez."""
import subprocess,numpy as np,sys,wave
g,c,H,U=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]);R=48000
rd=lambda p,r,x='':np.frombuffer(subprocess.check_output(f'ffmpeg -v 0 -i {p} {x} -ac 1 -ar {r} -f f32le -'.split()),np.float32)
a=rd(g,16000);o=rd(g,R);e=np.array([np.sqrt((a[i:i+320]**2).mean()) for i in range(0,len(a)-320,320)]);s=e<.012;B=[0.];i=0
while i<len(s):
    j=i
    while j<len(s) and s[j]:j+=1
    if j-i>=13 and i>15:B.append((i+j)/2*.02)
    i=max(j,i+1)
B.append(len(a)/16000);C=[]
for x,y in zip(B,B[1:]):
    b=a[int(x*16000):int(y*16000)];P=[]
    for k in range(0,len(b)-1024,320):
        q=b[k:k+1024]*np.hanning(1024)
        if np.sqrt((q**2).mean())<.02:continue
        r=np.correlate(q,q,'full')[1023:];j=61+np.argmax(r[61:246])
        if r[j]>.45*r[0]:P.append(16000/j)
    p=float(np.median(P)) if P else H;f=(H/p)**U;n0,n1=int(x*R),int(y*R);z=o[n0:n1]
    w=wave.open('/tmp/p.wav','wb');w.setparams((1,2,R,0,'NONE',''));w.writeframes((np.clip(z,-1,1)*32767).astype('<i2').tobytes());w.close()
    q=rd('/tmp/p.wav',R,f'-af rubberband=pitch={f:.4f}:formant=preserved:pitchq=quality') if abs(f-1)>.02 else z
    q=np.pad(q,(0,max(0,len(z)-len(q))))[:len(z)].copy();n=480;q[:n]*=np.linspace(0,1,n);q[-n:]*=np.linspace(1,0,n);C.append(q);print(round(x,2),round(p),'->',round(p*f))
w=wave.open(c,'wb');w.setparams((1,2,R,0,'NONE',''));w.writeframes((np.clip(np.concatenate(C),-1,1)*32767).astype('<i2').tobytes());w.close()
