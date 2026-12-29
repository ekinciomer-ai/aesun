import sys;sys.argv,a0=[sys.argv[0],'x'],sys.argv
import numpy as np,soundfile as sf,sherpa_onnx
from scipy.signal import resample_poly
A='/home/user/v/asr/sherpa-onnx-whisper-small/small-'
B=a0[1]
import os
dil=os.environ.get('DIL','tr')
rec=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=A+'encoder.int8.onnx',decoder=A+'decoder.int8.onnx',tokens=A+'tokens.txt',language=dil,num_threads=4)
def asr(a,sr):
    s=rec.create_stream();s.accept_waveform(16000,resample_poly(np.r_[a,np.zeros(sr//4)],16000,sr).astype('float32'));rec.decode_stream(s);return s.result.text
for q in a0[2:]:
    c,*r=q.split(':');y,sr=sf.read(f'/home/user/v/ses/{B}/{c}.wav')
    z=np.concatenate([y[int(float(p.split('-')[0])*sr):int(float(p.split('-')[1])*sr)] for p in r]) if r else y
    print(q,round(len(z)/sr,2),asr(z,sr));n=int(.1*sr);print('   ',' '.join(f'{20*np.log10(np.sqrt(np.mean(z[i:i+n]**2))+1e-6):.0f}' for i in range(0,len(z)-n,n)))
