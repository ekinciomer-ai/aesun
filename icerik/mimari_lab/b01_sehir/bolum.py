import json,subprocess,sys
KIR,SAR,MAV,YES,KOY,MOR=(214,70,56),(222,150,24),(38,110,190),(46,140,88),(28,32,46),(108,88,178)
E=lambda y,p,dx,dy,r,b,s=None:[y,p,dx,dy,r,b,s]
s=lambda ad,m,*et:{'ad':ad,'metin':m,'cekim':[{'g':'0','etiket':list(et)}]}
S=[
s('s01','Boş bir araziye şehir kuruyoruz. Sence önce hangisi yapılır? Bina mı, yol mu?',
  E('BİNA?',[-3,0,28],-40,-150,KIR,'Bina'),E('YOL?',[3,0,46],60,170,MAV,'yol')),
s('s02','İkisi de değil! Önce yerin altı. Kanalizasyon en derine iner, çünkü su kendi eğimiyle akar. Üstüne temiz su, elektrik ve internet.',
  E('KANALİZASYON',[-5.2,-5.2,52],-60,150,(150,82,40),'Kanalizasyon'),E('TEMİZ SU',[1.2,-3.4,47],40,190,MAV,'temiz'),E('ELEKTRİK',[6.2,-2.3,40],150,-110,KIR,'elektrik'),E('İNTERNET',[-8.4,-1.9,36],-120,-120,SAR,'internet.')),
s('s03','Şimdi yol. Asfalt dediğin, sadece en üstteki ince kat. Altında, kat kat sıkıştırılmış taş var.',
  E('ASFALT',[4,15.2,22],150,-60,KOY,'Asfalt'),E('BAĞLAYICI KAT',[5,10.2,36],120,-20,KOY,'Altında,'),E('İNCE TAŞ',[5,4.6,44],110,30,SAR,'kat'),E('İRİ TAŞ',[5,-1.4,53],100,60,(150,82,40),'sıkıştırılmış')),
s('s04','Kavşağa ışık yerine, göbek koyuyoruz. Araçlar yavaşlıyor. Çarpışma noktası, 32’den 8’e düşüyor!',
  E('DÖNEL KAVŞAK',[0,8,0],0,-90,YES,'göbek'),E('32 → 8',[9.7,0,9.7],120,170,KIR,'32')),
s('s05','Binalar yola yapışmasın. Önce ağaç, sonra bisiklet yolu, sonra geniş kaldırım. Gölge, yazın sokağı serinletiyor.',
  E('AĞAÇ',[-30.5,5,-4.8],-60,-170,YES,'ağaç,'),E('BİSİKLET',[-27.6,0.2,-6.7],150,190,KIR,'bisiklet'),E('KALDIRIM 3 m',[-36,0.3,-9.4],-70,250,SAR,'geniş')),
s('s06','Şimdi apartmanı açalım! Altta dükkânlar, üstte daireler. Ortadaki merdiven ve asansör, binanın omurgası.',
  E('DÜKKÂN',[-38,2.5,-17],-60,130,KIR,'dükkânlar,'),E('DAİRE',[-20,20.2,-20],130,60,MAV,'daireler.'),E('MERDİVEN + ASANSÖR',[-31,43,-28],0,-110,SAR,'merdiven')),
s('s07','Salon güneye bakıyor, banyo ve merdiven kuzeye. Kışın güneş içeri giriyor, ısınma faturası düşüyor.',
  E('SALON',[-24.7,10.8,-20.5],60,170,MAV,'Salon'),E('BANYO',[-24.5,11.2,-30.6],110,-90,YES,'banyo'),E('KIŞ GÜNEŞİ',[-35.5,16,-10],-40,130,SAR,'Kışın')),
s('s08','Okul, market, park, durak. Hepsi yürüme mesafesinde. Buna, 15 dakikalık şehir deniyor.',
  E('OKUL',[-29,8,27],30,-80,SAR,'Okul,'),E('MARKET',[29,6.5,-20],0,-70,YES,'market,'),E('PARK',[42,2,42],0,-60,(40,130,60),'park,'),E('DURAK',[31,3.6,10],0,70,MAV,'durak.'),E('EV',[-29,20,-25],0,-60,KIR,'Hepsi')),
s('s09','Çatılar da boş durmuyor. Güneş paneli elektrik üretiyor, yağmur suyu depoda birikiyor.',
  E('GÜNEŞ PANELİ',[-24.6,21.3,-20],90,-150,SAR,'paneli'),E('YAĞMUR SUYU',[-12.2,3.4,-26],40,150,MAV,'yağmur')),
s('s10','Ve gece olunca, şehir yaşamaya başlıyor. Peki senin mahallende eksik olan ne?')]
json.dump({'yer':'MİMARİ LAB','sahne':S},open('bolum.json','w'),ensure_ascii=False)
subprocess.check_call([sys.executable,'zaman.py'],stdout=subprocess.DEVNULL)
T=json.load(open('zaman.json'));s0=[c['b'] for c in T['cekim']]+[T['sure']]
K=[w for g in T['altyazi'] for w in g['k']]
def w(i,k):
    for x in K:
        if s0[i-1]-.05<=x['b']<s0[i]+.05 and x['k'].lower().startswith(k.lower()):return x['b']
    raise SystemExit(('yok',i,k))
b=lambda i:s0[i-1]
Z=dict(nok=w(4,'32')-.1,gunok=w(7,'güneye')-.2,bitis=1.15,kaz=w(2,'değil')-.1,kanal=w(2,'Kanal')-.2,su=w(2,'temiz')-.25,elek=w(2,'elektrik')-.25,net=w(2,'internet')-.25,dolgu=b(3)-.1,
 katT=[b(3)+.35,b(3)+.55,b(3)+.75,b(3)+.95],ac=w(3,'Asfalt')+.1,kapa=b(4)-.75,ag=b(4)-.1,gobek=w(4,'göbek')-.25,arac=w(4,'göbek')+.5,agac=w(5,'ağaç')-.15,bisk=w(5,'bisiklet')-.15,kald=w(5,'geniş')-.1,
 ap=w(5,'Gölge'),acil=w(6,'açalım')-.05,s7=b(7)-.35,s8=b(8)-.3,diger=b(8)-.25,park=b(8)+.35,cember=w(8,'Hepsi'),panel=w(9,'Güneş')-.3,depo=w(9,'yağmur')-.3,gece=w(10,'gece')-.35,sur=w(2,'değil')-.1)
Z['kam']=[
 [0,-4,6,2,250,33,41],[1.2,-4,4,2,238,31,41],[2.6,0,0,30,150,30,38],[b(2)-.1,0,0,33,140,26,38],
 [w(2,'altı'),0,-3,37,112,24,45],[w(2,'en')+.3,-2,-3.5,40,92,20,40],[b(3)-.25,0,-3,38,96,34,42],
 [b(3)+1.2,1,1,34,112,34,34],[w(3,'Altında')+.2,2,4.5,32,134,34,33],[b(4)-.8,2,4,31,128,28,35],
 [w(4,'göbek')+.2,0,0,0,150,40,46],[w(4,'Çarpışma'),0,0,1,126,30,52],[b(5)-.3,0,0,1,120,24,54],
 [w(5,'ağaç')-.1,-29,0,-3,84,20,44],[w(5,'geniş')+.6,-31,0,-4,80,12,46],[b(6)-.5,-30,5,-12,112,20,38],
 [w(6,'açalım')-.1,-29,10,-24,122,28,36],[w(6,'açalım')+1.1,-29,23,-24,204,33,40],[b(7)-.5,-29,23,-24,194,25,43],
 [b(7)+.75,-29,8,-22,118,20,54],[b(8)-.5,-29,8,-21.5,110,10,56],
 [b(8)+1.2,-5,2,4,356,24,50],[b(9)-.6,-5,2,3,362,15,51],
 [w(9,'Güneş')-.1,-27,17,-22,104,24,46],[w(9,'yağmur')+.1,-17,9,-23,92,36,34],[b(10)-.3,-16,9,-23,90,40,33],
 [b(10)+1.9,-6,5,0,190,36,37],[T['sure'],-4,6,2,250,33,41]]
T['Z']=Z
for e in T['cekim'][8]['etiket']:
    if e[0]=='GÜNEŞ PANELİ':e[6]=w(9,'yağmur')-b(9)
json.dump(T,open('zaman.json','w'),ensure_ascii=False,indent=1);print(T['sure'],[round(x,1) for x in s0])
