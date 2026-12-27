import subprocess,sys,numpy as np
from scipy.signal import butter,sosfilt
for f in sys.argv[1:]:
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-vn','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    if f.endswith(('mp3','wav')):x=x/np.sqrt((x**2).mean())*.1
    r=[]
    for a,b in((5000,9000),(9000,16000)):
        h=sosfilt(butter(4,[a,b],'band',fs=48000,output='sos'),x);n=len(h)//960;q=20*np.log10(np.sqrt((h[:n*960].reshape(n,960)**2).mean(1))+1e-9);r.append([int(v) for v in np.percentile(q,[10,50,95])])
    print(f[-26:],round(len(x)/48000,1),r)
