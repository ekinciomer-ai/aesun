import subprocess,numpy as np,sys
R=16000
for p in sys.argv[1:]:
    a=np.frombuffer(subprocess.check_output(['ffmpeg','-v','0','-i',p,'-ac','1','-ar',str(R),'-f','f32le','-']),np.float32);O=[]
    for s in range(0,len(a)-R*3,R*7):
        b=a[s:s+R*7];P=[]
        for k in range(0,len(b)-1024,320):
            x=b[k:k+1024]*np.hanning(1024)
            if np.sqrt((x**2).mean())<.02:continue
            r=np.correlate(x,x,'full')[1023:];l0,l1=R//260,R//65;j=l0+np.argmax(r[l0:l1])
            if r[j]>.45*r[0]:P.append(R/j)
        O.append(round(float(np.median(P))) if P else 0)
    print(p[-14:],round(len(a)/R,1),O)
