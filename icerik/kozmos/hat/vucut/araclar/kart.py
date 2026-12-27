"""kart.py NN [NN...] : takvim.json + bolum/NN_ad.json'dan sunucu/yt_kuyruk kartlarını (TR ve EN) yazar.
Önce video sunucuda olmalı (orman_video.yml adim=sunucuya)."""
import sys,json,os
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));R=os.path.abspath(H+'/../../../..')
T=json.load(open(H+'/takvim.json'));assert T['kanal'],'kanal onayı yok'
L=next(v for v in T.values() if isinstance(v,list))
for no in sys.argv[1:]:
    t=next(x for x in L if x['no']==no);b=json.load(open(f"{H}/bolum/{no}_{t['ad']}.json"))
    assert t['durum'] in('hazir','sirada'),t['durum']
    for dil,on,kanal in(('tr','KZ','KZ_TR'),('en','KZEN','KZ_EN')):
        kod=f"{on}_VUCUT_{no}_{t['ad'].upper()}";et=b['etiketler'][dil]+['shorts']
        ek={'tr':'\n\n#insanvücudu #biyoloji #bilim #shorts','en':'\n\n#humanbody #biology #science #shorts'}[dil]
        k={'kod':kod,'kanal':kanal,'tur':'Short','kategori':'27','seri':{'tr':'Kozmos Lab · Vücudun İçinde','en':'Kozmos Lab · Inside the Body'}[dil],
           'publishAt':t[dil].replace(' ','T')+':00+03:00','baslik':b['baslik'][dil],'aciklama':b['aciklama'][dil]+ek,'etiketler':et,
           'sentetik':True,'ureten':'Claude','ust_bant_izinli':True,'muzik_lisans':'Original synthesis (code-generated, CC0)','sunucu_video':kod+'.mp4'}
        assert len(k['baslik'])<=100 and len(k['aciklama'])<4900
        json.dump(k,open(f'{R}/sunucu/yt_kuyruk/{kod}.json','w'),ensure_ascii=False,indent=1);print(kod,k['publishAt'])
    t['durum']='sirada'
json.dump(T,open(H+'/takvim.json','w'),ensure_ascii=False,indent=1)
