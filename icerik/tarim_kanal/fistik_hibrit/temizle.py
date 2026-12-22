import numpy as np,subprocess,glob,os,json
SR=48000; os.makedirs('/home/claude/hib/temiz',exist_ok=True); os.makedirs('/tmp/ses_en',exist_ok=True); os.makedirs('/tmp/ses_es',exist_ok=True)
SON={'tlf_en_s04':[(0,9.95)],}
def oku(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).copy()
KES={'tlf_en_s04':[(0,8.6),(20.5,21.9)],'tlf_es_s06':[(0,5.9),(13.66,16)]}
def temiz(f):
    n=os.path.basename(f)[:-4]; X=oku(f); out=[]
    for a,b in KES.get(n,[(0,len(X)/SR)]):
        x=X[int(a*SR):int(b*SR)]
        S=np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(np.pad(x,1536),3072)[::480]*np.hanning(3072),axis=1)); hi=S[:,20:260].sum(1); k=hi>hi.max()*.04
        i=np.where(k)[0]; g=[[i[0],i[0]]]
        for z in i[1:]:
            if z-g[-1][1]>30: g.append([z,z])
            g[-1][1]=z
        g=[q for q in g if q[1]-q[0]>=14 and hi[q[0]:q[1]+1].max()>hi.max()*.15]
        for a2,b2 in g:
            y=x[max(0,(a2-6)*480):(b2+10)*480].copy(); f1=int(.01*SR); y[:f1]*=np.linspace(0,1,f1); y[-3*f1:]*=np.linspace(1,0,3*f1)
            if out: gap=min(.34,max(.05,(a2-onc)*.01-.16)) if onc is not None else .3; out.append(np.zeros(int(gap*SR),np.float32))
            out.append(y); onc=b2
        onc=None
    return np.concatenate(out)
def yaz(y,p): y.astype(np.float32).tofile('/tmp/y.f32'); subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','/tmp/y.f32',*(['-b:a','256k'] if p.endswith('mp3') else []),p],check=True); print(p[-14:],round(len(y)/SR,2),end=' | ')
if __name__=='__main__':
    for f in sorted(glob.glob('/tmp/ham/tlf*.mp3')):
        n=os.path.basename(f)[:-4]
        if n.startswith('tlfh') and n[7]=='_': yaz(temiz(f),f'/home/claude/hib/temiz/{n[5:7]}.wav')
        elif n[4:6] in('en','es') and len(n)==10: yaz(temiz(f),f'/tmp/ses_{n[4:6]}/S{n[-2:]}.mp3')
