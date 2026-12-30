"""tr_ses.py BOLUM : vox mp3'lerini cümle gruplarına böler, whisper ile denetler, dil başına kare sayılarını yazar (render uzunluğu ayrı: kareler.json).
Bölüm JSON'unda sahneye "kirp": {"M": [baş, son]} = M. cümlenin bitmiş wav'ında tutulacak aralık (sn); birden çok aralık [[a,b],[c,d]] olabilir (aradaki gizli gürültüyü atar).
Sahnede "tut": [[baş, son], ...] = bölmeden önce HAM mp3'te tutulacak aralıklar (sondaki çöp yanlış bölmeye yol açtığında).
Seçenek: v3=0.2:5.1  (yalnız o aralığı kullan)"""
import sys,json,os,glob,subprocess,re,difflib,numpy as np,soundfile as sf
B=sys.argv[1];H=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(H+'/../../../..');SD=os.environ.get('SES','/home/user/v/ses')+'/'+B;d=json.load(open(f'{H}/bolum/{B}.json'));os.makedirs(SD,exist_ok=True)
TUT={a.split('=')[0]:[tuple(map(float,q.split(':'))) for q in a.split('=')[1].split(',')] for a in sys.argv[2:] if '=' in a}
import sherpa_onnx;from scipy.signal import resample_poly
A='/home/user/v/asr/sherpa-onnx-whisper-small/small-';rec=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=A+'encoder.int8.onnx',decoder=A+'decoder.int8.onnx',tokens=A+'tokens.txt',language='tr',num_threads=4)
def asr(a,sr):s=rec.create_stream();s.accept_waveform(16000,resample_poly(a,16000,sr).astype('float32') if sr!=16000 else a);rec.decode_stream(s);return s.result.text
sad=lambda q:re.sub(r'[^a-zçğıöşü0-9 ]','',q.lower().replace('İ','i').replace('I','ı'))
def temizle(y,sr):
    """uçtaki kopuk çöp sesi atar, 0,45 sn'den uzun iç sessizliği 0,32 sn'ye indirir"""
    n=int(.02*sr);e=20*np.log10(np.sqrt(np.mean(y[:len(y)//n*n].reshape(-1,n)**2,1))+1e-7);k=e>np.percentile(e,95)-30;P=[]
    for i in np.flatnonzero(k):
        if P and i-P[-1][1]<=.12/.02:P[-1][1]=i
        else:P.append([i,i])
    sure=lambda p:(p[1]-p[0]+1)*.02
    while len(P)>1 and sure(P[-1])<.24 and (P[-1][0]-P[-2][1])*.02>.5:P.pop()
    while len(P)>1 and sure(P[0])<.24 and (P[1][0]-P[0][1])*.02>.5:P.pop(0)
    out=[]
    for j,(a,b) in enumerate(P):
        out.append(y[max(0,a*n-int(.03*sr)):(b+1)*n+int(.05*sr)])
        if j+1<len(P):
            g=(P[j+1][0]-b)*.02
            out.append(np.zeros(int(.24*sr)) if g>.45 else y[(b+1)*n+int(.05*sr):P[j+1][0]*n-int(.03*sr)])
    for q in out:
        m=min(int(.008*sr),len(q)//2)
        if m and out[0] is not q:q[:m]=q[:m]*np.linspace(.3,1,m)
    return np.concatenate(out)
HIZ=1.15   # okuma hızı (perde değişmez)
def hizla(p):q=p+'.h.wav';subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-af',f'atempo={HIZ}',q],check=True);os.replace(q,p);return sf.info(p).duration
kot=[]
for s,x in d['sahneler'].items():
    p=sorted(glob.glob(f'{R}/sunucu/vox_kuyruk/cikti/*kozmos_vucut_{B}_{s}_tr*.mp3'))
    if not p:print(s,'YOK');kot.append(s);continue
    w=f'/tmp/{B}_{s}.wav';subprocess.run(['ffmpeg','-v','error','-y','-i',p[-1],'-ac','1','-ar','24000',w],check=True);a,sr=sf.read(w)
    if s not in TUT and x.get('tut'):TUT[s]=x['tut']
    if s in TUT:a=np.concatenate([a[int(p0*sr):int(p1*sr)] for p0,p1 in TUT[s]])
    e=np.sqrt(np.convolve(a**2,np.ones(480)/480,'same'));k=e>.012;i=np.flatnonzero(k);b0,b1=i[0],i[-1];n=len(x['tr'])
    # sessizlikler: en uygun n-1 bölme noktası (harf oranına en yakın, uzun sessizlik)
    j=np.flatnonzero(np.diff(i)>.22*sr);bos=[(i[q],i[q+1]) for q in j];top=sum(map(len,x['tr']));kes=[]
    for m in range(1,n):
        hed=b0+(b1-b0)*sum(map(len,x['tr'][:m]))/top;c=[(z[1]-z[0])/sr*1.0-abs((z[0]+z[1])/2-hed)/sr*.45 for z in bos]
        if c:kes.append(bos[int(np.argmax(c))])
    if len(kes)<n-1:print(s,'BOLUNEMEDI')
    sin=[b0]+[z for q in kes for z in q]+[b1];T=[]
    for m in range(len(sin)//2):
        ek=sorted(glob.glob(f'{R}/sunucu/vox_kuyruk/cikti/*kozmos_vucut_{B}_{s}y{m}{x.get("yeniden",{}).get(str(m),"a")}_tr*.mp3')) if str(m) in x.get('yeniden',{}) else []
        y=a[max(0,sin[2*m]-int(.04*sr)):sin[2*m+1]+int(.10*sr)].copy()
        if ek:subprocess.run(['ffmpeg','-v','error','-y','-i',ek[-1],'-ac','1','-ar','24000',w],check=True);y=sf.read(w)[0]
        y=temizle(y,sr);kp=x.get('kirp',{}).get(str(m));y=np.concatenate([np.r_[y[int(q0*HIZ*sr):int(q1*HIZ*sr)],np.zeros(int(.16*sr))] for q0,q1 in (kp if isinstance(kp[0],list) else [kp])])[:-int(.16*sr)] if kp else y;f=np.ones(len(y));f[-int(.04*sr):]=np.linspace(1,0,int(.04*sr));y=y*f;sf.write(f'{SD}/{s}_tr_{m}.wav',y,sr);hizla(f'{SD}/{s}_tr_{m}.wav');h=asr(y,sr);o=difflib.SequenceMatcher(None,sad(x['tr'][m]),sad(h)).ratio();T.append(len(y)/sr/HIZ);print(s,m,round(len(y)/sr/HIZ,2),round(o,2),'' if o>.86 else '<<<',h)
        if o<=.86:kot.append(f'{s}_{m}')
for l in('tr','en'):
    K={}
    for s,x in d['sahneler'].items():
        q=[f'{SD}/{s}_{l}_{i}.wav' for i in range(len(x[l]))]
        if all(map(os.path.exists,q)):K[s]=int(round((sum(sf.info(z).duration for z in q)+.80+(.95 if s==list(d['sahneler'])[-1] else 0))*30))
    json.dump(K,open(f'{SD}/kareler_{l}.json','w'));print(l,K,sum(K.values())/30)
print('KOTU:',kot)
