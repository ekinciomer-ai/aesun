import json
s=lambda ad,m,*c:{'ad':ad,'metin':m,'cekim':list(c)}
c=lambda g,a,b,et=(),**k:{'g':str(g),'kam':[a,b],'etiket':[list(e) for e in et],**k}
k=2.55  # kontak sayfası (600 px) -> kaynak
E=lambda t,x,y,dx,dy,b,s=None,tip='n':[t,x*k,y*k,dx,dy,b,s,tip]
P=lambda x,y,z:[x*k,y*k,z]
DU=[(1130,1450)];DT=[(270,560),(735,630),(1165,560),(1330,610)]
S=[
s('s01','Bu evin kapısı nerede? Boşuna arama... Kapı, çatıda!',
  c(2,P(300,760,.98),P(300,700,.92),[E('kapı yok',240,640,0,-90,'nerede?',None,'x')]),
  c(2,P(380,340,1.0),P(390,300,1.1),[E('kapı burada',392,228,-190,330,'Kapı,')],kelime='Kapı,')),
s('s02','Burası Konya, Çatalhöyük. Yaklaşık 9 bin yıl önce. Binlerce insan burada yan yana yaşıyor. Ama şehirde tek bir sokak bile yok!',
  c(0,P(300,640,1.0),P(300,520,.71),[E('MÖ 7400–6200',400,310,0,-10,'9')],duman=DU+DT),
  c(0,P(300,330,1.15),P(330,400,.95),[E('3.500–8.000 kişi',185,315,190,-90,.3,2.3),E('sokak yok',310,470,60,190,'sokak',None,'x')],kelime='Binlerce',duman=DU+DT)),
s('s03','Evler birbirine yapışık. Sokak dediğin, damların üstü. Eve girmek için çatıdaki açıklıktan, merdivenle iniyorsun.',
  c(11,P(300,420,.95),P(290,560,.86),[E('sokak = dam',335,585,-120,-190,'Sokak')],duman=[(1185,1430)]),
  c(11,P(380,760,.95),P(400,860,1.12),[E('giriş',395,910,-260,-60,'çatıdaki'),E('merdiven',330,800,-60,-260,'merdivenle')],kelime='Eve')),
s('s04','Çatıyı kaldıralım. Merdivenin hemen altında ocak var. Yani aynı açıklık hem kapı, hem baca.',
  c(1,P(300,610,.80),P(290,620,1.02),[E('merdiven',240,560,-190,-230,'Merdivenin'),E('ocak',277,650,60,300,'ocak')],ozel='cati',ates=[(715,1665,130)]),
  c(3,P(300,640,.76),P(290,520,.98),[E('kapı + baca',275,545,190,-260,'aynı'),E('ocak',375,800,-10,260,'aynı')],kelime='Yani',ates=[(955,2035,170)],duman=[(1010,1850),(880,1430)])),
s('s05','Duvarlar kerpiç, üstü bembeyaz sıva. Bazı evlerde 450\'den fazla sıva katı sayıldı!',
  c(4,P(260,500,.74),P(300,520,.86),[E('kerpiç',95,430,60,-160,'kerpiç,'),E('sıva',400,420,40,-140,'bembeyaz')]),
  c(4,P(250,700,1.0),P(270,430,1.2),[E('450+ kat',268,520,250,-60,"450'den")],kelime='Bazı')),
s('s06','Duvarlarda av sahneleri, el izleri, boğa boynuzları. Yandaki küçük oda ise kiler.',
  c(5,P(360,520,.78),P(385,440,1.02),[E('av sahnesi',330,440,-190,-190,'av'),E('el izleri',385,585,150,150,'el'),E('boğa boynuzu',430,285,150,-60,'boğa')],toz=1),
  c(5,P(440,700,.95),P(470,740,1.15),[E('kiler',495,700,-250,-130,'kiler.')],kelime='Yandaki',toz=1)),
s('s07','Şu yükseltilerin üstünde uyuyorlardı. Peki altında ne vardı? Ölüleri... Onları evden hiç göndermediler.',
  c(6,P(280,480,.80),P(260,560,.95),[E('yatak',262,618,170,170,'üstünde')],ates=[(1095,1310,190)]),
  c(6,P(270,640,.95),P(270,850,1.08),[E('mezar',255,895,190,-250,'Ölüleri...')],kelime='Peki',ates=[(1095,1310,190)])),
s('s08',"Kapadokya'dan gelen siyah volkanik camdan, ayna bile yaptılar.",
  c(7,P(205,900,1.08),P(212,890,1.04),[E('siyah volkanik cam',150,945,130,-210,'siyah')],toz=1),
  c(7,P(370,440,1.15),P(330,385,1.0),[E('obsidyen ayna',410,510,-60,330,'ayna')],kelime='ayna',toz=1)),
s('s09','Ev eskiyince içini doldurup, üstüne yenisini kurdular. Kat kat... Şehir, 20 metrelik bir tepeye dönüştü.',
  c(8,P(300,450,1.02),P(300,640,.98),[E('yeni ev',130,420,60,-120,'yenisini'),E('eski ev',170,590,-20,170,'yenisini')]),
  c(8,P(300,850,.95),P(300,533,.707),[E('20 metre',300,700,0,-20,'20')],kelime='Kat')),
s('s10','Bugün biz de üst üste yaşıyoruz, ama karşı komşumuzu tanımıyoruz. Sen olsan, kapısı çatıda olan bu evde yaşar mıydın?',
  c(10,P(300,533,.72),P(345,640,1.0),[E('komşu?',335,650,0,240,'komşumuzu')],yer='BUGÜN · APARTMAN'),
  c(0,P(300,560,.80),P(290,600,.92),[],kelime='Sen',ozel='gece',duman=DU,ates=[]))]
json.dump({'yer':'ÇATALHÖYÜK · KONYA','sahne':S},open('bolum.json','w'),ensure_ascii=False,indent=1)
