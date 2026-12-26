"""tr_ses.py BOLUM : vox mp3'lerini cümle gruplarına böler, whisper ile denetler, dil başına kare sayılarını yazar (render uzunluğu ayrı: kareler.json).
Seçenek: --tut v3=0.2:5.1  (yalnız o aralığı kullan)"""
import sys,json,os,glob,subprocess,re,difflib,numpy as np,soundfile as sf
B=sys.argv[1];H=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(H+'/../../../..');SD=os.environ.get('SES','/home/user/v/ses')+'/'+B;d=json.load(open(f'{H}/bolum/{B}.json'));os.makedirs(SD,exist_ok=True)
TUT={a.split('=')[0]:[tuple(map(float,q.split(':'))) for q in a.split('=')[1].split(',')] for a in sys.argv[2:] if '=' in a}
import sherpa_onnx;from scipy.signal import resample_poly
A='/home/user/v/asr/sherpa-onnx-whisper-small/small-';rec=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=A+'encoder.int8.onnx',decoder=A+'decoder.int8.onnx',tokens=A+'tokens.txt',language='tr',num_threads=4)
def asr(a,sr):s=rec.create_stream();s.accept_waveform(16000,resample_poly(a,16000,sr).astype('float32') if sr!=16000 else a);rec.decode_stream(s);return s.result.text
sad=lambda q:re.sub(r'[^a-zçğıöşü0-9 ]','',q.lower().replace('İ','i').replace('I','ı'))
kot=[]
for s,x in d['sahneler'].items():
    p=sorted(glob.glob(f'{R}/sunucu/vox_kuyruk/cikti/*kozmos_vucut_{B}_{s}_tr*.mp3'))
    if not p:print(s,'YOK');kot.append(s);continue
    w=f'/tmp/{B}_{s}.wav';subprocess.run(['ffmpeg','-v','error','-y','-i',p[-1],'-ac','1','-ar','24000',w],check=True);a,sr=sf.read(w)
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
        y=a[max(0,sin[2*m]-int(.04*sr)):sin[2*m+1]+int(.10*sr)];f=np.ones(len(y));f[-int(.04*sr):]=np.linspace(1,0,int(.04*sr));y=y*f;sf.write(f'{SD}/{s}_tr_{m}.wav',y,sr);h=asr(y,sr);o=difflib.SequenceMatcher(None,sad(x['tr'][m]),sad(h)).ratio();T.append(len(y)/sr);print(s,m,round(len(y)/sr,2),round(o,2),'' if o>.86 else '<<<',h)
        if o<=.86:kot.append(f'{s}_{m}')
for l in('tr','en'):
    K={}
    for s,x in d['sahneler'].items():
        q=[f'{SD}/{s}_{l}_{i}.wav' for i in range(len(x[l]))]
        if all(map(os.path.exists,q)):K[s]=int(round((sum(sf.info(z).duration for z in q)+.34+.42+.4+.15+(.95 if s=='v7' else 0))*30))
    json.dump(K,open(f'{SD}/kareler_{l}.json','w'));print(l,K,sum(K.values())/30)
print('KOTU:',kot)
