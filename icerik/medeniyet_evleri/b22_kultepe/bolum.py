import json,os,glob
D=os.path.dirname(os.path.abspath(__file__));_n={}
def N(g,k):
    if g not in _n:_n[g]=json.load(open(f'{D}/exr/{g}.json'))
    return _n[g][k]
s=lambda ad,m,*c:{'ad':ad,'metin':m,'cekim':list(c)}
def c(g,a,b,et=(),**k):et=k.pop('etiket',et);return {'g':g,'kam':[list(a),list(b)],'etiket':[list(e) for e in et],**k}
def E(g,t,k,dx,dy,b,son=None,tip='n'):x,y=N(g,k);return [t,x,y,dx,dy,b,son,tip]
def P(g,k,z,dx=0,dy=0):x,y=N(g,k);return (x+dx,y+dy,z)
def ANIM(n):return [n,max(1,len(glob.glob(f'{D}/anim/{n}_*.jpg')))]
TAM=(765,1360,.708)
YER='KÜLTEPE · KAYSERİ'
YAN=[[*N('YF',k),r] for k,r in(('a1',260),('a2',330),('a3',260))]
DUM=[[N('YF','a2')[0]+q*90,N('YF','a2')[1]-40-q%2*50] for q in range(-3,4)]
S=[
s('s01','Burası bugünkü Kültepe, Kayseri. Geniş bir höyük, önünde taş duvar temelleri. Ama bu toprağın altından, 23 bin tablet çıktı. Peki, bunları kim yazdı?',
  c('VS',TAM,TAM,anim=ANIM('VS'),yil=[2026,2026,0,0]),
  c('SC',(765,1230,.86),P('SC','tab',1.5,-110,-170),[E('SC','tabletler','tab',60,300,'tablet')],kelime='Ama',sert=1),
  c('ZF',P('ZF','mek',1.35,-60,0),P('ZF','mek',1.7,-20,0),kelime='Peki,',sert=1)),
s('s02','Zamanı 3.900 yıl geri saralım. Tepede saray, eteğinde tüccar mahallesi. Şehrin adı, Kaniş.',
  c('GS',(765,1330,.80),(765,1310,.84),ozel='yuksel',alt='US',mer=N('US','mer'),b0=.2,sur=2.5,yil=[2026,-1875,.2,2.4]),
  c('US',P('US','saray',1.15,-60,260),(760,1420,1.0),[E('US','saray','saray',-60,-190,.3),E('US','tüccar mahallesi','mah',60,330,'tüccar')],kelime='Tepede')),
s('s03',"Sokağa bir eşek kervanı giriyor. Asur'dan çıkalı, 6 hafta olmuş. Yükü, kalay ve kumaş. Karşılığında, gümüş ve altın alacaklar.",
  c('KR',(765,1340,.76),P('KR','bas',1.25,-80,-20),sert=1),
  c('KR',P('KR','yuk',1.75,-60,-40),P('KR','yuk',2.1,0,-20),[E('KR','kumaş','kumas',-200,300,'kumaş'),E('KR','kalay','yuk',-150,-420,'kalay')],kelime='Yükü,',sert=1),
  c('KR',P('KR','adam',1.7,60,-20),P('KR','adam',1.45,90,-60),kelime='Karşılığında,',sert=1)),
s('s04','Şimdi, bir tüccarın evini açalım. Taş temel, kerpiç duvar, iki kat. Yukarıda yatak odaları, aşağıda mutfak. Şu küçük oda ise, evin arşivi.',
  c('EV',(765,1330,.82),P('EV','orta',1.12,0,40),sert=1),
  c('EV',P('EV','kerp',1.7,-40,0),P('EV','orta',1.25,0,20),[E('EV','taş temel','tas',-60,280,.1),E('EV','kerpiç duvar','kerp',170,250,'kerpiç')],kelime='Taş',sert=1),
  c('EV',P('EV','orta',1.25,0,20),P('EV','orta',1.35,0,20),ozel='kaldir',alt='EU',ids=[31],kelime='iki'),
  c('EU',P('EU','orta',1.35,0,20),P('EU','orta',1.38,0,20),[E('EU','yatak odası','yatak',150,-170,.1)],kelime='yatak'),
  c('EU',P('EU','orta',1.35,0,20),P('EU','orta',1.4,0,20),ozel='kaldir',alt='EG',ids=[30],kelime='aşağıda',etiket=[E('EG','mutfak','firin',-90,-190,'mutfak')]),
  c('EG',P('EG','orta',1.5,0,0),P('EG','arsiv',2.3,20,20),[E('EG','arşiv odası','arsiv',140,-260,.4)],kelime='Şu')),
s('s05','Tabletler, raflarda ve küplerde duruyordu. Mektuplar, kilden zarflara konup mühürleniyordu. Birinde bir tüccar, kardeşlerinden yol arkadaşlarının haberini soruyor.',
  c('AR',(765,1330,.80),(765,1290,.98),[E('AR','raflar','raf',90,-230,'raflarda'),E('AR','küpler','kup',-60,280,'küplerde')],sert=1),
  c('ZF',P('ZF','zarf',1.3,120,40),P('ZF','muhur',1.9,20,-20),[E('ZF','kil zarf','zarf',60,-330,.3),E('ZF','mühür baskısı','muhur',180,330,'mühürleniyordu')],kelime='Mektuplar,',sert=1),
  c('ZF',P('ZF','mek',1.6,-30,0),P('ZF','mek',2.0,0,0),[E('ZF','mektup','mek',-150,-360,.3)],kelime='Birinde',sert=1)),
s('s06','Sonra bir gün, mahalle yandı. Evler çöktü. Tabletler, toprağın altında kaldı.',
  c('EV',P('EV','orta',1.0,0,60),P('EV','orta',1.05,0,60),ozel='gece',alt='YF',ates=YAN,duman=DUM,sert=1),
  c('YK',P('YF','orta',1.05,0,60),P('YF','orta',.95,0,60),kelime='Evler',duman=DUM),
  c('SC',P('SC','kup',1.3,60,-200),P('SC','kup',1.5,110,-190),kelime='Tabletler,',sert=1)),
s('s07',"Bunlar, Anadolu'nun bilinen en eski yazılı belgeleri. Sence, bizim mesajlarımız 4 bin yıl sonra okunabilir mi?",
  c('AR',P('AR','raf',1.5,-60,60),P('AR','yazici',1.6,-60,60),sert=1),
  c('TL',(765,1230,.95),(765,1260,1.04),kelime='Sence,',sert=1))]
json.dump({'yer':YER,'sahne':S},open(f'{D}/bolum.json','w'),ensure_ascii=False,indent=1)
