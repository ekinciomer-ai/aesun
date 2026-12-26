"""kare.py NN_ad ... : render uzunluğu. EN wav süreleri ve TR harf tahmininden (12,5 harf/sn) $SES/NN_ad/kareler.json yazar; önce ses_en.py çalışmalı"""
import json,sys,os,soundfile as sf
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));S=os.environ.get('SES','/home/user/v/ses')
for b in sys.argv[1:]:
    d=json.load(open(f'{H}/bolum/{b}.json'));K={}
    for s,x in d['sahneler'].items():
        e=sum(sf.info(f'{S}/{b}/{s}_en_{i}.wav').duration for i in range(len(x['en'])));t=sum(map(len,x['tr']))/12.5;K[s]=round((max(e,t)+1.31+(.95 if s=='v7' else 0))*30)
    json.dump(K,open(f'{S}/{b}/kareler.json','w'));print(b,K,sum(K.values()))
