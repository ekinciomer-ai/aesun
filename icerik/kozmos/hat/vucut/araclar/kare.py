"""kare.py NN_ad ... : render uzunluğu. EN wav süreleri ve TR harf tahmininden (14,4 harf/sn) $SES/NN_ad/kareler.json yazar; önce ses_en.py çalışmalı. Var olan sahneler yeniden render edilmeyecekse: kare.py NN_ad v8,v9 (yalnız bunlar yazılır)"""
import json,sys,os,soundfile as sf
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));S=os.environ.get('SES','/home/user/v/ses')
A=[a for a in sys.argv[1:] if not a.startswith('v')];Y=[q for a in sys.argv[1:] if a.startswith('v') for q in a.split(',')]
for b in A:
    d=json.load(open(f'{H}/bolum/{b}.json'));K={}
    for s,x in d['sahneler'].items():
        e=sum(sf.info(f'{S}/{b}/{s}_en_{i}.wav').duration for i in range(len(x['en'])));t=sum(map(len,x['tr']))/14.4;K[s]=round((max(e,t)+.80+(.95 if s==list(d['sahneler'])[-1] else 0))*30)
    K={s:n for s,n in K.items() if not Y or s in Y};json.dump(K,open(f'{S}/{b}/kareler.json','w'));print(b,K,sum(K.values()))
