import json,os,glob
D=os.path.dirname(os.path.abspath(__file__));_n={}
def N(g,k):
    if g not in _n:_n[g]=json.load(open(f'{D}/exr/{g}.json'))
    return _n[g][k]
s=lambda ad,m,*c:{'ad':ad,'metin':m,'cekim':list(c)}
def c(g,a,b,et=(),**k):return {'g':g,'kam':[list(a),list(b)],'etiket':[list(e) for e in et],**k}
def E(g,t,k,dx,dy,b,son=None,tip='n'):x,y=N(g,k);return [t,x,y,dx,dy,b,son,tip]
def P(g,k,z,dx=0,dy=0):x,y=N(g,k);return (x+dx,y+dy,z)
def ANIM(n):return [n,max(1,len(glob.glob(f'{D}/anim/{n}_*.jpg')))]
TAM=(765,1360,.708)
YER='PERGE · ANTALYA'
def L_(g,a,b_,n=9):(xa,ya),(xb,yb)=N(g,a),N(g,b_);return [[xa+(xb-xa)*i/(n-1),ya+(yb-ya)*i/(n-1)] for i in range(n)]
S=[
s('s01','Burası bugünkü Perge, Antalya. İki yuvarlak kule, uzun bir cadde. Caddenin tam ortasında da, taştan bir kanal. Peki, bu kanal ne işe yarıyordu?',
  c('VS',TAM,TAM,anim=ANIM('VS'),yil=[2026,2026,0,0]),
  c('CB',(765,1500,.80),(860,1640,.95),[E('CB','taş kanal','kan',-330,-250,.5)],kelime='Caddenin',sert=1),
  c('CB',(940,1760,1.15),(1000,1850,1.4),kelime='Peki,',sert=1)),
s('s02','Zamanı 1.900 yıl geri saralım. Şehir canlanıyor. Kanal suyla doluyor. Caddenin ortasından, küçük bir dere akıyor.',
  c('GS',(700,1330,.80),(720,1320,.84),ozel='yuksel',alt='US',mer=N('US','mer'),b0=.2,sur=2.4,yil=[2026,130,.2,2.3]),
  c('CB',(800,1560,.84),(830,1590,.90),kelime='Kanal',sert=1,ozel='gece',alt='CD'),
  c('CD',(900,1640,1.0),P('CD','kan2',1.55,60,90),kelime='Caddenin',sert=1)),
s('s03','Önce, kapıya bakalım. Üç katlı iki kule. Arkasında, at nalı biçiminde bir avlu. Bu avluyu, Plancia Magna adında bir kadın yeniletti. Duvarlarda, tanrıların ve kurucuların heykelleri duruyordu.',
  c('KP',(765,1300,.80),(740,1180,.98),[E('KP','1','k1',-150,60,'Üç'),E('KP','2','k2',-150,0,'katlı'),E('KP','3','k3',-150,-60,'iki')]),
  c('KP',(765,1180,.96),(765,1180,1.0),ozel='kaldir',alt='KC',ids=[30,31],kelime='Arkasında,'),
  c('KC',(765,1180,1.0),P('KC','avlu',1.5,20,-60),[E('KC','at nalı avlu','avlu',-60,330,.1)],kelime='biçiminde'),
  c('AV',P('AV','pm',.95,-60,-20),P('AV','pm',1.5,-20,10),[E('AV','Plancia Magna','pm',-190,-420,'Plancia')],kelime='Bu',sert=1),
  c('AV',P('AV','h2',1.3,-60,-120),P('AV','h1',1.35,-80,60),[E('AV','heykelli nişler','h1',-160,-250,.5)],kelime='Duvarlarda,',sert=1)),
s('s04','Kapıdan sonra, 300 metrelik cadde başlıyor. 20 metre genişlikte. İki yanda sütunlar, arkalarında dükkânlar.',
  c('US',(640,1200,.92),(560,1020,1.25),[E('US','300 metre','kan2',210,130,.6)],sert=1),
  c('CD',(765,1400,.76),(765,1440,.84),[['20 metre',*[(p+q)/2 for p,q in zip(N('CD','w0'),N('CD','w1'))],0,-230,.45,99,'n']],kelime='20',sert=1,cizgi=[L_('CD','w0','w1'),.1,0]),
  c('CD',(900,1330,.95),(1040,1280,1.15),[E('CD','sütunlar','sut',-190,-280,.15),E('CD','dükkânlar','duk',-90,330,'arkalarında')],kelime='İki',sert=1)),
s('s05','Peki, su nereden geliyor? Caddenin sonunda, büyük bir çeşme var. Ortasında, nehir tanrısı Kestros uzanıyor. Su, onun altından çıkıp kanala dökülüyor.',
  c('CD',P('CD','kan2',1.0,40,60),P('CD','ces',2.0,40,120)),
  c('CE',(765,1330,.74),(765,1290,.86),[E('CE','anıtsal çeşme','ust',-60,-210,.6)],kelime='Caddenin',sert=1),
  c('CE',P('CE','kes',1.45,30,20),P('CE','kes',2.0,40,10),[E('CE','nehir tanrısı Kestros','kes',60,-330,.4)],kelime='Ortasında,',sert=1),
  c('CE',P('CE','su',1.8,0,-20),P('CE','kan',1.25,20,-40),kelime='Su,',sert=1)),
s('s06','Yüzyıllar sonra, nehir çamurla doldu. Şehir yavaş yavaş boşaldı.',
  c('CD',(765,1420,.80),(765,1440,.84),ozel='gece',alt='CS'),
  c('US',(700,1320,.84),(700,1310,.80),ozel='gece',alt='GS',kelime='Şehir',sert=1)),
s('s07',"Ama bu çeşme, 2024'te yeniden aktı. Sence, bugünkü şehirlerde de böyle bir cadde olmalı mı?",
  c('CF',(765,1330,.80),P('CF','su',1.5,30,40),yil=[2024,2024,0,0],sert=1),
  c('CB',(830,1560,.84),(900,1620,1.0),kelime='Sence,',sert=1,ozel='gece',alt='CD'))]
json.dump({'yer':YER,'sahne':S},open(f'{D}/bolum.json','w'),ensure_ascii=False,indent=1)
