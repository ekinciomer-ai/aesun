"""vox_is.py NN_ad [yeniden] : TR ses işlerini sunucu/vox_kuyruk'a yazar (yeniden: bolum/NN_yeniden.json'daki a/b okumaları)"""
import json,sys,os
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));R=os.path.abspath(H+'/../../../../sunucu/vox_kuyruk');B=sys.argv[1]
def yaz(s,m):
    ad=f'kozmos_vucut_{B}_{s}_tr';json.dump({"ad":ad,"ses":"cb_charon","hiz":1.0,"oto_ton":False,"dil":"tr","metin":"[anlatici] "+m},open(f'{R}/{ad}.json','w'),ensure_ascii=False,indent=1);print(ad)
if len(sys.argv)>2:
    for s,x in json.load(open(f'{H}/bolum/{B[:2]}_yeniden.json')).items():
        for m,z in x.items():
            for h,q in z.items():yaz(f'{s}y{m}{h}',q)
else:
    for s,x in json.load(open(f'{H}/bolum/{B}.json'))['sahneler'].items():yaz(s,' [dur 0.6] '.join(x['tr']))
