import json,os,sys,subprocess
KIR,SAR,MAV,YES,KOY=(214,70,56),(214,146,22),(38,110,190),(46,140,88),(28,32,46)
E=lambda y,p,dx,dy,r,b,s=None:[y,p,dx,dy,r,b,s]
S=lambda i,m,*et:{'ad':f's{i:02d}','metin':m,'cekim':[{'g':'0','etiket':list(et)}]}
B=[S(1,'Yukarıdan bakınca yıldız gibi görünen bir kasaba var. Burası Atça, Aydın.'),
S(2,'Yüz yıl önce böyle değildi. Dar ve kıvrımlı sokakları olan, sıradan bir kasabaydı.'),
S(3,'Kurtuluş Savaşı yıllarında yandı, yıkıldı. Her şeye yeniden başlamak gerekiyordu.'),
S(4,'Fransa’da okumuş bir mühendis, Abdi Bey, planı çizdi. Ortaya bir park koydu. Parktan dışarı, 8 cadde açtı.',E('PARK',[0,1,0],0,-170,YES,'park'),E('8 CADDE',[150,1,-64],40,-150,KIR,'cadde')),
S(5,'İlham, Paris’teki Yıldız Meydanı. Orada 12 cadde var, burada 8. Plan, 1926’da onaylandı.'),
S(6,'Önce caddeler, sonra sokaklar açıldı. Evler, parkın çevresinden dışarı doğru çoğaldı.'),
S(7,'Yıllar geçti. Camiler, okullar, yeni mahalleler geldi. Ama yıldız hiç bozulmadı!'),
S(8,'Bugün burada yaklaşık 7 bin 500 kişi yaşıyor. Ve 8 cadde, hâlâ aynı parka çıkıyor.',E('ATÇA PARKI',[0,3,0],0,-210,YES,'aynı')),
S(9,'Peki senin şehrin, yukarıdan neye benziyor?')]
if len(sys.argv)>1:
    P=[]
    for i,s in enumerate(B):
        m=s['metin'].replace('1926’da','bin dokuz yüz yirmi altıda').replace('7 bin 500','yedi bin beş yüz').replace('12 cadde','on iki cadde').replace('8 cadde','sekiz cadde').replace('burada 8.','burada sekiz.')
        P.append({'ad':s['ad'],'metin':f"[{['heyecan','anlatici','sakin','anlatici','anlatici','anlatici','heyecan','anlatici','soru'][i]}] "+m})
    json.dump({'kod':sys.argv[1],'parcalar':P},open(sys.argv[1]+'.json','w'),ensure_ascii=False,indent=1);raise SystemExit
json.dump({'yer':'','sahne':B},open('bolum_atca.json','w'),ensure_ascii=False)
subprocess.check_call([sys.executable,'zaman.py'],env={**os.environ,'AD':'atca'},stdout=subprocess.DEVNULL)
T=json.load(open('atca.json'));s0=[c['b'] for c in T['cekim']]+[T['sure']];K=[w for g in T['altyazi'] for w in g['k']]
def w(i,k):
    for x in K:
        if s0[i-1]-.05<=x['b']<s0[i]+.05 and x['k'].lower().startswith(k.lower()):return x['b']
    raise SystemExit(('yok',i,k))
b=lambda i:s0[i-1];son=T['sure']
sf=b(2)-1.1;y0=w(3,'yandı')-.3;te=b(4)-.9;p0=w(4,'planı')-.6;yb=b(6)-.5;ev=w(6,'Evler')-.8
Z=dict(sifir=sf,yan=[y0,y0+1.6],temiz=te,plan=[p0,w(4,'cadde')+.4,yb,yb+3.0],arac=w(6,'Evler'),
 kat=dict(eskiyol=sf+.8,eski=sf+.9,eskiagac=sf+.9,yikik=y0+.4,yol=yb+.6,cadde=yb,asf=yb,serit=yb+2.4,park=yb+.3,cagac=yb+2.2,ev=ev,bagac=ev+1.2,kamu=w(7,'Camiler')-.5),
 sure_=dict(eski=1.8,yikik=1.6,ev=b(8)-.8-ev,bagac=b(8)-.8-ev,cagac=2.2,serit=1.6,park=1.8,kamu=2.6),
 gunes=[[sf+.9,y0,.95],[yb+1,b(8)-.4,1.15]],yildiz=[[.35,1.5,2.6,3.3],[w(7,'yıldız')-.2,w(7,'yıldız')+.8,b(8)+.1,b(8)+.9]],gece=b(9)-.4,
 yil=[[0,'ATÇA'],[sf,'~1900 · temsilî',],[y0,'1919–1922'],[p0,'YENİ PLAN'],[w(5,'1926')-.2,1926,1],[ev,1926,1],[w(7,'Yıllar')+.2,1950,1],[b(8)-.6,2022,1],[b(8)+2.5,'BUGÜN']],
 kam=[[0,0,0,40,2250,16,62],[sf-.3,0,0,20,1750,24,58],[sf+1.3,0,0,0,1050,18,46],[y0-.2,0,0,0,860,6,44],[te-.4,0,0,0,980,-2,48],[p0+.5,0,0,10,1500,0,72],[w(4,'park')-.2,0,0,0,900,0,74],[w(4,'cadde')+.6,0,0,10,2250,2,76],[yb-.1,0,0,10,2150,6,74],[yb+2.6,0,0,10,1250,14,58],[ev+1.4,0,0,10,900,24,48],[w(7,'Yıllar')+.4,0,0,20,1500,34,54],[b(8)-.3,0,0,20,2350,18,68],[b(8)+1.0,0,0,20,2200,14,66],[w(8,'aynı')-.4,0,0,6,420,30,40],[b(9)-.2,0,0,6,400,40,40],[son,0,0,30,1900,26,58]],
 gum=[sf,y0+.4],ef=[[sf+.9,14,.07],[p0+.3,8,.1],[yb,10,.09],[ev,26,.13],[w(7,'Camiler')-.4,8,.12]])
Z['yil']=[q if len(q)>1 else q for q in Z['yil']]
for a,c in zip(Z['kam'],Z['kam'][1:]):assert c[0]>a[0]+.02,(a,c)
Z['kaynak']=[b(8)+1.5,son,'Harita verisi: © OpenStreetMap katkıcıları'];T['Z']=Z;T['yatay']=0;json.dump(T,open('atca.json','w'),ensure_ascii=False,indent=1);print(round(son,1),[round(x,1) for x in s0])
