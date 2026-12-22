"""Ev Tasarımları: çekim, etiket, kamera ve zaman çizelgesi. python3 bolumler.py avlu|dar|mini"""
import json,os,subprocess,sys
from metin import M
ad=sys.argv[1];D=os.path.dirname(os.path.abspath(__file__));SR=[246,185,59];K=[226,75,60];MV=[63,143,208];Y=[63,157,107];TR=[217,105,74];GR=[52,56,72];MR=[122,106,184]
E={'avlu':{0:[['AVLU',[.25,.4,2],0,-250,SR,'boş',None]],
 1:[['EV',[-5,.1,-2],-60,-150,GR,'Evi',None],['BOŞLUK',[.25,.1,3.2],120,190,SR,'boşluğun',None]],
 2:[['SOKAK: AZ PENCERE',[-2.5,2.2,-6],60,-190,GR,'Sokağa',None],['AVLU: KOCAMAN CAM',[-2,1.7,3],-90,260,MV,'avluya',None]],
 3:[['SALON 41 m²',[-4.6,.6,3.2],-60,230,TR,'salon,',None],['MUTFAK',[-4.6,1.2,-3.4],-20,-230,Y,'mutfak',None]],
 4:[['YATAK ODASI',[5.7,.8,3.2],-40,250,MV,'yatak',None],['BANYO',[6,1,-.3],-330,150,GR,'banyosuyla',None],['ÇOCUK ODASI',[5,1,-3.8],-40,-150,SR,'Çocuk',None]],
 5:[['YAZ: GÖLGE',[.25,4,3.3],130,-260,Y,'Yazın',2.6],['KIŞ: GÜNEŞ İÇERİDE',[-4,.4,2],-60,-300,SR,'güneş',None]],
 6:[['SALON',[-4.9,.5,3.2],-70,200,TR,'Salon,',None],['MUTFAK',[-4.6,1,-3.4],-40,-190,Y,'mutfak,',None],['YATAK ODALARI',[5.5,.8,-2],60,-260,MV,'yatak',None]],
 7:[['155 m²',[-4.5,3.6,-2],-60,-210,GR,'155',3.2]]},
'dar':{0:[['6 METRE',[0,.3,5.9],0,200,SR,'6',None]],
 1:[['3 KAT',[2.9,5,5.9],120,120,GR,'3',None],['+ TERAS',[1.5,10.5,4],60,-200,Y,'teras',None]],
 2:[['YAN DUVAR KAPALI',[2.9,8.6,3],60,-190,GR,'iki',2.5],['YAN DUVAR KAPALI',[-2.9,5,5.9],-90,200,GR,'duvar',2.5],['KARANLIK',[-1.2,4.4,-1],-60,400,K,'karanlık',None]],
 3:[['CAM ÇATI',[-1.2,12,-1],60,-190,MV,'ışık',None],['ZEMİN KATA IŞIK',[-1,.6,-.5],80,190,SR,'zemin',None]],
 4:[['GARAJ + ÇALIŞMA',[1,1,3.3],-20,230,GR,'garaj',None],['SALON + MUTFAK',[-1,8,2],-330,40,TR,'salon',None],['2 YATAK ODASI',[-1,15.6,2],-330,-60,MV,'iki',None]],
 5:[['LAMBASIZ GÜNDÜZ',[-2.1,5,-1],-60,420,SR,'Gündüz',2.9],['SICAK HAVA ÇIKAR',[-1.2,11.6,-1],80,-230,TR,'sıcak',None]],
 6:[['SEBZE',[2.35,10.6,-1],90,-230,Y,'sebze',None],['GÜNEŞ PANELİ',[0,10.4,-4.6],-90,-250,MV,'güneş',None],['ÇAY',[.6,10.4,3.6],-60,260,TR,'akşam',None]],7:[]},
'mini':{0:[['OTOBÜS 12 m',[2,3.3,-5.2],60,-200,K,'otobüsünden',None],['EV 7 m',[-1,2.5,1.4],-60,300,Y,'küçük',None]],
 1:[['2,5 m',[3.6,.8,0],90,-190,SR,'2',None],['7 m',[0,.8,1.25],-40,240,SR,'7',None],['ŞASİ',[-3.9,.5,0],-10,-230,GR,'Tekerlekli',None]],
 2:[['AHŞAP İSKELET',[-2,3.6,-1.2],-60,-190,TR,'iskelet',None],['YALITIM',[2,2.3,1.25],60,300,SR,'yalıtımla',None]],
 3:[['KOLTUK',[-3,1.4,0],-80,-280,MV,'koltuk',2.6],['MİSAFİR YATAĞI',[-2.4,1.3,0],60,290,SR,'misafir',None]],
 4:[['MUTFAK',[0,1.8,-.9],0,-260,Y,'Mutfak',1.35],['BASAMAK = ÇEKMECE',[.8,1.7,.6],0,260,SR,'çekmece',None]],
 5:[['BANYO',[2.6,1.4,0],60,300,MV,'Banyo',None],['YATAK ODASI',[2.6,3.2,0],-60,-240,TR,'Yatak',None]],
 6:[['GÜNEŞ PANELİ',[-.6,4.2,0],0,-200,MV,'güneş',None],['SU DEPOSU',[4,1.6,-.3],60,-300,GR,'su',None],['TERAS',[-1.4,.7,2.6],-80,250,TR,'teras',None]],7:[]}}[ad]
S=M[ad][1];B={'sahne':[{'ad':f's{i+1:02d}','metin':m,'cekim':[{'g':str(i),'etiket':E.get(i,[])}]} for i,(_,m) in enumerate(S)]}
json.dump(B,open(f'{D}/bolum_{ad}.json','w'),ensure_ascii=False)
subprocess.check_call([sys.executable,f'{D}/zaman.py'],env={**os.environ,'AD':ad},stdout=subprocess.DEVNULL)
T=json.load(open(f'{D}/{ad}.json'));s=[c['b'] for c in T['cekim']]+[T['sure']]
def w(i,k):
    for g in T['altyazi']:
        for q in g['k']:
            if s[i]-.05<=q['b']<s[i+1] and q['k'].lower().startswith(k.lower()):return q['b']
    raise SystemExit((i,k))
e=s[-1]+1
if ad=='avlu':
    a=s[1]-.25;d3=s[2];Z=dict(ev='avlu',kat={},sure_=dict(duv=2.2,cam=2.2,temel=.8,bahce=1.4,zem=1.2),
     sil={'temel':[[a,d3-.5]],'zem':[[a,d3-.1]],'duv':[[a,d3+.1]],'cam':[[a,d3+.4]],'camav':[[a,w(2,'avluya')-.3]],'cati':[[a,w(2,'sen')-.1]],'avzem':[[a,w(2,'avluya')]],
      'govde':[[a,s[5]-.1]],'yaprak':[[a,s[5]+.5],[w(5,'yaprak')-.25,s[6]-.1]],'guz':[[-9,w(5,'Kışın')-.2],[w(5,'dökülür')-.1,0]],'avesya':[[a,s[5]+.3]],'bahce':[[a,s[2]+1.2]],'arac':[[a,s[2]+1.8]],
      'esS':[[a,s[3]-.6]],'esM':[[a,s[3]-.4]],'esH':[[a,s[3]-.2]],'esY':[[a,s[3]-.3]],'esC':[[a,s[3]-.2]],'kisi':[[a,s[6]-.3]],'cizgi':[[-9,s[1]+.1],[d3+.2,0]],'bosluk':[[-9,w(1,'boşluğun')-.1],[d3+.2,0]]},
     kaldir={'cati':[[0,0],[s[3]+.2,0],[s[3]+1.5,30],[s[7]-.2,30],[s[7]+.9,0]]},golge={'cati':[[s[5]-.2,s[6]-.1]]},ciz=s[1]+.1,
     gunes=[[0,35,46],[s[4],35,55],[s[5]-.2,30,68],[w(5,'Kışın')-.2,30,68],[w(5,'dökülür')+.4,27,27],[s[6]-.2,27,27],[s[6]+.6,35,52],[e,35,40]],dokul=[w(5,'Kışın'),w(5,'dökülür')+.5,s[6]-.1],gece=s[7]+1.0,
     kam=[[0,0,1,.5,84,18,40],[s[1]-.3,.2,1,1,62,26,50],[s[1]+.5,0,0,0,66,8,66],[s[2],0,0,0,64,4,64],[s[2]+1,0,1,0,70,20,42],[w(2,'avluya')-.4,0,1,0,70,152,34] if 0 else [s[2]+1.6,0,1,0,70,24,40],[s[3],0,1,1,64,16,42],[s[3]+1.3,-1.6,0,.5,54,14,58],[s[4]-.2,-1.8,0,0,50,10,60],[s[4]+.8,2.6,0,-.2,52,2,60],[s[5]-.2,2.6,0,-.2,50,-4,60],[s[5]+.7,-1,1,1.6,48,24,46],[s[6]-.2,-1.2,1,1.6,43,16,47],[s[6]+.8,0,0,0,66,20,58],[s[7]-.1,0,0,0,64,26,55],[s[7]+1.2,0,1,.6,70,24,38],[e,0,1,.6,60,8,34]])
elif ad=='dar':
    kr=w(2,'Evin')-.5
    f=s[1]+.1;Z=dict(ev='dar',kuyu=[w(2,'Evin')-.1,w(3,'Güneş')-.2,s[4]-.2,s[5]+.6,s[6]-.2],kat={'arsa':-9},sure_={f'duv{i}':1.1 for i in range(3)},sil={},kaldir={},golge={},huzme=[w(3,'Güneş')-.1,s[4]-.3],hava=[w(5,'sıcak')-.2,s[6]-.2],
     gunes=[[0,30,46],[s[3],30,46],[s[3]+1.2,20,83],[s[4],20,83],[s[4]+.8,40,60],[s[5],40,60],[s[5]+.8,20,83],[s[6]-.3,20,83],[s[6],30,48],[e,30,40]],gece=s[7]+.8,
     kam=[[0,0,2,2,58,22,40],[s[1]-.1,0,3,1,50,14,34],[s[2]-.1,0,5,0,60,26,27],[s[2]+1.0,0,6,0,62,-20,30],[kr-.1,0,6,0,60,-24,30],[kr+.9,0,5.6,0,50,-70,24],[s[3]-.1,0,5.6,-.2,45,-76,24],[s[4]-.2,0,6,-.4,48,-62,29],[s[4]+1.3,0,9.4,0,86,38,30],[s[5]-.2,0,9.4,0,82,30,31],[s[5]+1.3,-.4,5.6,-.9,36,-66,27],[s[6]-.2,-.4,6.2,-.9,36,-80,27],[s[6]+.9,0,10,0,38,30,46],[s[7]-.1,0,10,0,35,16,46],[s[7]+1.2,0,5.5,2,62,14,24],[e,0,5.2,2,56,-6,22]])
    L=Z['kat']
    for i in range(3):
        b=f+i*.75
        for k,o in(('dos',0),('zem',.15),('duv',.2),('cam',.45),('yan',.25),('yab',.2)):L[f'{k}{i}']=b+o
        L[f'es{i}']=L[f'ki{i}']=b+.6
    L.update(balkon=f+1.6,kapak=f+.6,dosT=f+2.3,ter=f+2.4,camT=s[3]+.3,esT=f+2.7,kiT=s[6]-.3)
    for i in range(3):L[f'mer{i}']=s[3]+.5+i*.25;L[f'kor{i}']=s[3]+.9
    for k in('yan0','yan1','yan2','komD'):Z['sil'][k]=[[s[4]-.1,s[5]+.2]]
    for k in('yab0','yab1','yab2','komB'):Z['sil'][k]=[[kr,s[4]+.2],[s[5]+.1,s[6]-.2]]
    Z['sil'].update(kapak=[[s[3]+.2,0]],arsa=[[f+.4,0]],cizgi=[[f,0]])
    for k,h in(('k1',4),('k2',8),('k3',12.5)):Z['kaldir'][k]=[[0,0],[s[4]+.1,0],[s[4]+1.4,h],[s[5]-.1,h],[s[5]+.9,0]]
else:
    f=s[1]+.1;r=s[6];Z=dict(ev='mini',kat={},sure_=dict(isk=1.3,yal=1.5,duvK=1,duvG=1),tavan=12,sil={},kaldir={},golge={},dokul=[90,91,92],
     gunes=[[0,35,46],[s[3],25,60],[r,30,46],[e,40,34]],gece=s[7]+.7,kay={'otobus':[70,0,[[0,0],[s[1]-.35,0],[s[1]+1.9,1]]],'cek':[0,-.34,[[0,0],[w(4,'aslında')-.2,0],[w(4,'aslında')+.5,1],[s[5]-.1,1],[s[5]+.3,0]]]},
     kam=[[0,.5,1.6,-1.5,64,26,30],[s[1]-.3,.5,1.6,-1.5,54,18,28],[s[1]+.9,0,1,0,36,30,34],[s[2]-.1,0,1.2,0,32,22,32],[s[2]+1,0,2,0,38,32,28],[s[3]-.1,0,2,0,36,24,28],[s[3]+1.2,-1.5,1.6,0,29,10,46],[s[4]-.1,-1.3,1.6,0,26,2,47],[s[4]+.7,.2,1.6,0,29,-6,46],[w(4,'Merdivenin')-.3,.2,1.6,0,28,-10,46],[w(4,'Merdivenin')+.7,.5,1.7,.3,23,-160,36],[s[5]-.2,.5,1.7,.3,20,-168,34],[s[5]+.0,1.8,1.7,0,29,16,46],[s[6]-.1,1.6,1.9,0,28,8,40],[s[6]+1,.2,1.7,.6,40,30,30],[s[7]-.1,0,1.7,1,40,20,28],[s[7]+1.1,-1,1.5,2,46,14,24],[e,-1,1.6,1.4,52,-4,25]])
    hep=['sasi','teker','zem','duvK','camK','duvG','camG','duvB','camB','esG','kolt','esM','bas','cek','esB','asma','cati','depo','teras','tente','kamp','kisi','kisi2','kisi3']
    kur=dict(sasi=f,teker=f+.5,zem=f+1.4,duvK=s[3]-1.0,camK=s[3]-.7,duvB=s[3]-.3,camB=s[3]-.2,cati=s[3]-.6,esG=s[3],kolt=s[3]+.3,esM=s[3]+.8,bas=s[4]-.8,cek=s[4]-.5,esB=s[4]-.3,asma=w(5,'Yatak')-.35,duvG=r-.1,camG=r+.1,depo=w(6,'arkada')-.1,teras=w(6,'önde')-.2,tente=w(6,'önde')+.3,kamp=s[7]-.6,kisi=s[7]-.6,kisi2=s[4]-.1,kisi3=s[7]-.4)
    for k in hep:Z['sil'][k]=[[s[1]-.3,kur[k]]]
    for k in('duvK','camK'):Z['sil'][k].append([w(4,'Merdivenin')-.1,s[5]-.35])
    Z['sil']['kamp'][0][0]=-9;Z['sil']['kisi3'][0][0]=-9
    for k in('esM','kisi2'):Z['sil'][k].append([w(4,'Merdivenin')-.1,s[5]-.35])
    Z['sil']['kolt'].append([w(3,'açılınca')-.1,s[4]-.4]);Z['sil']['kyat']=[[-9,w(3,'açılınca')],[s[4]-.5,0]]
    q=s[2]-.2;Z['sil']['isk']=[[-9,q],[s[3]-.3,0]];Z['sil']['yal']=[[-9,w(2,'yalıtımla')-.3],[s[3]-.5,0]]
    Z['kaldir']={'cati':[[0,0],[s[3]+.15,0],[s[3]+1.2,14],[r-.2,14],[r+.8,0]],'asma':[[0,0],[s[5],1.5],[w(5,'Yatak')-.3,1.5],[w(5,'Yatak')+.9,0]]}
Z['ef']={'avlu':lambda:[[s[1]+.1,5,.2],[s[2]+.1,8,.16],[w(2,'avluya')-.2,4,.12],[s[3]-.5,7,.14],[s[5],4,.14]],'dar':lambda:[[s[1]+.1,6,.13],[s[1]+.9,6,.13],[s[1]+1.7,7,.13],[s[3]+.4,6,.12],[s[6]-.2,4,.12]],'mini':lambda:[[s[1]+.1,4,.2],[s[2]-.1,9,.1],[w(2,'yalıtımla')-.2,8,.1],[s[3],4,.14],[w(4,'aslında')-.1,7,.09],[r,6,.15]]}[ad]();Z['gum']={'avlu':lambda:[s[3]+.2],'dar':lambda:[s[4]+.1],'mini':lambda:[s[3]+.15]}[ad]();T.update(Z=Z,yatay=0);json.dump(T,open(f'{D}/{ad}.json','w'),ensure_ascii=False,indent=1);print(ad,T['sure'],[round(x,1) for x in s])
