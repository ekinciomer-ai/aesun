"""ses.py NO_AD ... : EN Kokoro okuması, cümle başına wav"""
import json,sys,os,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('/home/user/v/tts/kokoro-v1.0.onnx','/home/user/v/tts/voices-v1.0.bin');H='/home/user/aesun/icerik/kozmos/hat/vucut/bolum/'
def trim(a,sr):i=np.flatnonzero(np.abs(a)>.008);return a[max(0,i[0]-int(.03*sr)):i[-1]+int(.10*sr)]
for b in sys.argv[1:]:
    d=json.load(open(H+b+'.json'));o=f'/home/user/v/ses/{b}';os.makedirs(o,exist_ok=True);T=0
    for s,x in d['sahneler'].items():
        L=[]
        for i,q in enumerate(x['en']):a,sr=k.create(q,voice='am_michael',lang='en-us',speed=1.15);a=trim(a,sr);sf.write(f'{o}/{s}_en_{i}.wav',a,sr);L.append(round(len(a)/sr,2))
        print(b,s,L);T+=sum(L)
    print(T)
