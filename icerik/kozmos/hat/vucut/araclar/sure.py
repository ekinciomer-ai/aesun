"""sure.py NN_ad : harf/sn düşük cümleleri bölütleyip yazıya döker (gizli gürültü denetimi)"""
import sys,json,os,re,numpy as np,soundfile as sf,sherpa_onnx
from scipy.signal import resample_poly
A='/home/user/v/asr/sherpa-onnx-whisper-small/small-';rec=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=A+'encoder.int8.onnx',decoder=A+'decoder.int8.onnx',tokens=A+'tokens.txt',language='tr',num_threads=4)
def asr(a,sr):
    s=rec.create_stream();s.accept_waveform(16000,resample_poly(np.r_[a,np.zeros(sr//4)],16000,sr).astype('float32'));rec.decode_stream(s);return s.result.text
B=sys.argv[1];d=json.load(open(f'/home/user/aesun/icerik/kozmos/hat/vucut/bolum/{B}.json'));esik=float(sys.argv[2]) if len(sys.argv)>2 else 12.5
for s,x in d['sahneler'].items():
    for m,q in enumerate(x['tr']):
        p=f'/home/user/v/ses/{B}/{s}_tr_{m}.wav'
        if not os.path.exists(p):continue
        y,sr=sf.read(p);r=len(q)/(len(y)/sr)
        if r>esik:continue
        n=int(.02*sr);e=20*np.log10(np.sqrt(np.mean(y[:len(y)//n*n].reshape(-1,n)**2,1))+1e-7);k=e>e.max()-32;P=[]
        for i in np.flatnonzero(k):
            if P and i-P[-1][1]<=7:P[-1][1]=i
            else:P.append([i,i])
        print(f'== {s}_{m} {len(y)/sr:.2f}s {r:.1f}/sn | {q}')
        for a,b in P:print(f'   {a*.02:.2f}-{(b+1)*.02:.2f} {e[a:b+1].mean():.0f}dB',asr(y[max(0,a*n-n):(b+2)*n],sr))
