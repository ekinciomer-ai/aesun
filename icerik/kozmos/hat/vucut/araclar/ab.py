"""ab.py NN_ad : yeniden kuyruktaki a/b okumalarını karşılaştırır (süre, harf/sn, whisper)"""
import sys,json,glob,subprocess,re,difflib,numpy as np,soundfile as sf,sherpa_onnx
A='/home/user/v/asr/sherpa-onnx-whisper-small/small-';rec=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=A+'encoder.int8.onnx',decoder=A+'decoder.int8.onnx',tokens=A+'tokens.txt',language='tr',num_threads=2)
sad=lambda q:re.sub(r'[^a-zçğıöşü0-9 ]','',q.lower().replace('İ','i').replace('I','ı'))
B=sys.argv[1];H='/home/user/aesun/icerik/kozmos/hat/vucut';R='/home/user/aesun/sunucu/vox_kuyruk/cikti/'
Y=json.load(open(f'{H}/bolum/{B[:2]}_yeniden.json'))
for s,x in Y.items():
    for m,z in x.items():
        for h,q in z.items():
            p=sorted(glob.glob(f'{R}*kozmos_vucut_{B}_{s}y{m}{h}_tr*.mp3'))
            if not p:print(s,m,h,'YOK');continue
            subprocess.run(['ffmpeg','-v','error','-y','-i',p[-1],'-ac','1','-ar','16000',f'/tmp/ab{B}.wav'],check=True);y,sr=sf.read(f'/tmp/ab{B}.wav',dtype='float32');n=320
            e=20*np.log10(np.sqrt(np.mean(y[:len(y)//n*n].reshape(-1,n)**2,1))+1e-7);k=np.flatnonzero(e>e.max()-32);P=[]
            for i in k:
                if P and i-P[-1][1]<=10:P[-1][1]=i
                else:P.append([i,i])
            st=rec.create_stream();st.accept_waveform(16000,np.r_[y,np.zeros(4000,'float32')]);rec.decode_stream(st);t=st.result.text
            print(s,m,h,f'{len(y)/sr:.2f}s {len(q)/(len(k)*.02):.1f}h/sn oran {difflib.SequenceMatcher(None,sad(q),sad(t)).ratio():.2f}',[(round(a*.02,2),round(b*.02,2),int(e[a:b+1].mean())) for a,b in P],'|',q,'|',t)
