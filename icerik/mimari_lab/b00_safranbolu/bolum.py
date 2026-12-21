import json
s=lambda ad,m,*c:{'ad':ad,'metin':m,'cekim':list(c)}
c=lambda g,a,b,et=(),**k:{'g':str(g),'kam':[a,b],'etiket':[list(e) for e in et],**k}
k=2.55
E=lambda t,x,y,dx,dy,b,s=None,tip='n':[t,x*k,y*k,dx,dy,b,s,tip]
P=lambda x,y,z:[x*k,y*k,z]
BACA=[(970,1055)];UZAK=[(66,970),(130,720),(455,810),(905,1000)]
S=[
s('s01','Bu konağın alt katında neden tek bir pencere yok? Çünkü bu ev... sır saklıyor!',
  c(0,P(280,660,.86),P(270,780,1.05),[E('pencere yok',165,800,120,250,'pencere',None,'x')],duman=BACA+UZAK),
  c(2,P(330,730,.95),P(320,560,.80),[E('sır?',215,700,150,-60,'sır')],kelime='Çünkü')),
s('s02',"Burası Safranbolu. Osmanlı'dan kalan konaklar şehri. Yamaca öyle dizilmişler ki, hiçbir ev, komşusunun manzarasını kapatmıyor!",
  c(0,P(300,533,.71),P(300,470,.80),[],duman=BACA+UZAK,kus=1),
  c(0,P(300,360,1.12),P(300,400,1.0),[E('manzara açık',300,330,0,330,'manzarasını')],kelime='Yamaca',duman=BACA+UZAK,
    cizgi=[[[(118,285),(190,205),(290,185)],1.0],[[(210,330),(300,225),(400,200)],1.45],[[(500,365),(500,260),(440,205)],1.9]])),
s('s03','Alt kat, kalın taş duvar. Çünkü evin içi sokağa gösterilmez. İçeride ahır var, ambar var.',
  c(2,P(250,820,1.15),P(280,720,1.0),[E('taş duvar',130,800,170,-60,'taş')]),
  c(3,P(195,755,1.72),P(395,722,1.72),[E('ahır',145,745,40,250,'ahır'),E('ambar',415,695,-90,330,'ambar')],kelime='İçeride')),
s('s04','Üst katlar ise ahşap, ve pencere dolu. Sokağa taşan bu bölümün adı, çıkma. Odaya hem ışık, hem manzara getiriyor.',
  c(4,P(330,640,1.0),P(330,680,1.12),[E('ahşap iskelet',335,745,-40,240,'ahşap,')]),
  c(4,P(300,800,.92),P(300,640,.76),[E('çıkma',285,815,170,130,'çıkma.'),E('ışık + manzara',305,480,-60,-190,'ışık,')],kelime='Sokağa')),
s('s05','Çatıyı kaldıralım. Ortada sofa, çevresinde odalar. Her oda, kendi başına küçük bir ev gibi.',
  c(1,P(290,620,.86),P(295,590,1.14),[E('sofa',250,560,-40,-150,'sofa,'),E('oda',130,560,-40,300,'odalar.'),E('oda',455,560,60,300,'odalar.')],ozel='cati'),
  c(1,P(440,560,1.35),P(170,560,1.35),[],kelime='Her')),
s('s06','Şu dolabı açınca ne çıkıyor? Banyo! Dolabın içinde, gizli bir yıkanma yeri.',
  c(5,P(150,650,1.72),P(170,600,1.62),[E('dolap?',205,560,90,-230,'dolabı')],toz=1),
  c(5,P(355,640,1.15),P(355,640,1.4),[E('gusülhane',350,670,-190,250,'gizli')],kelime='Banyo!',toz=1,duman=[(1010,1680)])),
s('s07','Peki bu dolap? Bu da dönüyor! Yemek bir taraftan konuyor, öbür odadan alınıyor. Kimse kimseyi görmüyor.',
  c(6,P(290,600,1.45),P(290,590,1.2),[E('dönme dolap',290,545,120,-280,'dönüyor!')],ates=[(105,1255,190)],
    cizgi=[[[(238,455),(290,425),(335,462)],1.1]]),
  c(6,P(250,620,1.12),P(360,600,1.02),[E('mutfak',190,480,-60,-160,'taraftan'),E('misafir odası',450,500,60,-190,'öbür')],kelime='Yemek',ates=[(105,1255,190)])),
s('s08','Bazı konaklarda ise odanın ortasında, kocaman bir havuz var. Evin içinde! Ev sahibinin itibarı, suyla ölçülüyor.',
  c(7,P(300,400,.95),P(300,700,1.0),[E('havuz',270,720,-150,300,'havuz')],su=[(92,695),(300,648),(495,705),(290,800)],toz=1),
  c(7,P(330,690,1.25),P(300,540,.74),[],kelime='Evin',su=[(92,695),(300,648),(495,705),(290,800)],toz=1)),
s('s09','Sokaktaki taşlar bile hesaplı. Seli yavaşlatıyor, ağaç köklerine su bırakıyor. Şehir, 1994’ten beri dünya mirası.',
  c(8,P(300,560,.80),P(310,760,1.02),[E('su yolu',345,690,200,-170,'Seli'),E('kökler',95,890,60,160,'köklerine')]),
  c(8,P(300,420,.95),P(300,533,.71),[E('UNESCO · 1994',300,300,0,300,'1994’ten')],kelime='Şehir,',kus=1)),
s('s10','Bugün perdeyi açınca, karşı binanın duvarını görüyoruz. Sen hangisinde yaşamak isterdin?',
  c(10,P(300,533,.74),P(250,440,1.0),[E('manzara?',215,300,0,200,'duvarını',None,'x')],yer='BUGÜN · APARTMAN'),
  c(0,P(290,600,.92),P(300,560,.72),[],kelime='Sen',ozel='gece',duman=BACA))]
q=1.7
CATI=[(x*q,y*q) for x,y in [(48,775),(235,708),(410,648),(543,664),(546,628),(570,616),(597,628),(600,672),(836,744),(838,764),(802,778),(799,898),(711,945),(711,948),(604,985),(574,970),(412,1031),(275,975),(244,986),(164,947),(89,917),(88,794),(50,784)]]
json.dump({'yer':'SAFRANBOLU · KARABÜK','cati':CATI,'sahne':S},open('bolum.json','w'),ensure_ascii=False,indent=1)
