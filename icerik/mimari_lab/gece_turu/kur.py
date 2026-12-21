import json
b=json.load(open('bilgi.json'));V=b['v'];sn=[];i=0
while i<len(V):
    if abs(V[i][1])>.05:
        j=i;yn=1 if V[i][1]<0 else -1
        while j<len(V) and V[j][1]*-yn>.03:j+=1
        if j-i>12:sn.append([round(i/20-1.9,2),round(j/20-.4,2),yn])
        i=j
    i+=1
s2=[]
for q in sn:
    if q[2]==-1 and any(abs(q[0]-c)<5 for c in(12.5,68)):continue
    s2.append(q)
s=b['sure'];T=dict((k['ad'],k['t']) for k in b['dur'])
Z=dict(sure_={},kat={},kam=[[0,0,0,0,300,0,40],[1,0,0,0,300,0,40]],gece=-5,trn=200,bas=.6,durak=[['KÖPRÜ',0,104],['MEYDAN',0,46],['HASTANE',126,2],['İTFAİYE',170,-42],['SANAYİ',170,-126],['STADYUM',42,-170],['CAMİ',-2,-122],['ŞEHİR PARKI',-2,56]],
 kamera=[[0,'bas'],[T['KÖPRÜ']+1.3,'kabin'],[T['SANAYİ']+1.6,'takip'],[T['STADYUM']-3.0,'kabin'],[T['CAMİ']+1.7,'takip'],[T['CAMİ']+7.2,'kabin'],[T['ŞEHİR PARKI']-3.2,'son']],son=T['ŞEHİR PARKI']-.6,sonsure=6.2)
su=round(Z['son']+8.2,1)
for y in(0,1):json.dump(dict(sure=su,yatay=y,Z=Z,cekim=[],altyazi=[],ses=[],sinyal=s2,yazilar=[[.25,3.2,'GECE TURU','8 durak, tek şehir'],[Z['son']+.9,su-3.6,'TUR TAMAM!','800 PUAN'],[su-3.3,su+1,'SIRADAKİ ŞEHİR','hangisi olsun?']]),open(f"surus{'_y' if y else ''}.json",'w'),ensure_ascii=False)
print(su,s2,T,Z['kamera'])
