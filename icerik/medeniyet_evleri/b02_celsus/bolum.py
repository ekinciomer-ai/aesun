import json,os
D=os.path.dirname(os.path.abspath(__file__));_n={}
def N(g,k):
    if g not in _n:_n[g]=json.load(open(f'{D}/exr/{g}.json'))
    return _n[g][k]
s=lambda ad,m,*c:{'ad':ad,'metin':m,'cekim':list(c)}
def c(g,a,b,et=(),**k):return {'g':g,'kam':[list(a),list(b)],'etiket':[list(e) for e in et],**k}
def E(g,t,k,dx,dy,b,son=None,tip='n'):x,y=N(g,k);return [t,x,y,dx,dy,b,son,tip]
def P(g,k,z,dx=0,dy=0):x,y=N(g,k);return (x+dx,y+dy,z)
def ANIM(n):
    import glob;return [n,max(1,len(glob.glob(f'{D}/anim/{n}_*.jpg')))]
DUV=[[30,31,34]];HEY=[[60],[61],[62],[63]]
ALT=[[10],[17],[11],[16],[12],[15],[13],[14],[24],[20],[23],[21],[22]]
UDUV=[[32,33]];UST=[[40],[47],[41],[46],[42],[45],[43],[44],[55],[53,54],[50],[52],[51],[71,74]]
CEPHE=list(range(10,18))+list(range(20,25))+[30,31,32,33,34]+list(range(40,48))+list(range(50,56))+[60,61,62,63,71,74]
YIK=[[71,74],[51],[50],[52],[53,54],[55],[40],[41],[42],[43],[44],[45],[46],[47],[32,33],[20],[21],[22],[23],[24],[10],[11],[12],[13],[14],[15],[16],[17],[60],[61],[62],[63],[30,31,34]]
pod=[N('C',f'pod{i}') for i in range(13)]
S=[
s('s01','Bu kütüphanenin altında bir mezar var! Üstelik cephesi seni kandırıyor. Fark ettin mi?',
  c('A3',(765,1300,.72),(765,1300,.72),anim=ANIM('UF'))),
s('s02','Burası Efes, yaklaşık 1.900 yıl önce. Sağda büyük çarşı, solda zenginlerin yamaç evleri, tam ortada kütüphane. Aquila, babası Celsus için bir anıt mezar istiyor. Ama piramit değil, kütüphane yaptırıyor!',
  c('U',(765,1360,.708),(765,1370,.80),[['liman',1290,760,-330,-45,'yaklaşık',99,'n'],['büyük çarşı',1265,1270,-40,190,'çarşı,',99,'n'],['yamaç evler',235,1400,120,150,'yamaç',99,'n']],boya=1.5),
  c('U',(765,1370,.80),(N('U','g_kut')[0],N('U','g_kut')[1]+110,1.5),[E('U','kütüphane','g_kut',0,-150,'kütüphane.')],kelime='tam',sert=1),
  c('A1',(765,1500,.74),(765,1420,.80),[E('A1','boş temel','bas9',150,-250,'anıt')],kelime='Aquila,',boya=1.3),
  c('A3',(765,1130,.76),(765,1080,.86),[E('A3','kütüphane','alin',0,-110,'kütüphane')],kelime='Ama',boya=.9)),
s('s03','Önce 9 basamak. Sonra mermer sütunlar. En üste de alınlıklar.',
  c('A1',(765,1420,.80),(765,1130,.80),[E('A1','9 basamak','bas1',160,140,.2,1.5)],ozel='kur',
    adim=[['A1','W1',DUV+HEY,.15,.05],['W1','A2',ALT,1.22,.048],['A2','A3',UDUV+UST,2.66,.05]])),
s('s04','Şimdi hileye bak. Ortadaki sütunlar, kenardakilerden biraz daha büyük. Basamaklar da hafifçe bombeli. Göz, binayı olduğundan geniş sanıyor!',
  c('C',P('C','kapi',.86,150,-180),P('C','kapi',1.16,330,-150),[E('C','büyük','orta_u',-150,-150,'Ortadaki'),E('C','küçük','kenar_u',20,-190,'kenardakilerden')],
    olcu=[[*N('C','orta_a'),*N('C','orta_u'),1.6,-44],[*N('C','kenar_a'),*N('C','kenar_u'),2.6,48]]),
  c('C',P('C','kapi',1.0,0,150),P('C','kapi',.80,0,40),[E('C','bombeli (abartılı çizim)','pod6',0,210,'bombeli.')],kelime='Basamaklar',cizgi=[pod,.7,22])),
s('s05','Kapıların yanında dört kadın heykeli duruyor: bilgelik, bilgi, akıl ve erdem.',
  c('D',P('D','heykel',.80,0,60),P('D','heykel',1.12,0,60),boya=1.2),
  c('C',P('C','hey2',1.0,120,-60),P('C','hey2',1.0,170,-60),[E('C','bilgelik','hey1',20,-330,'bilgelik,'),E('C','bilgi','hey4',-30,330,'bilgi,'),E('C','akıl','hey3',40,-420,'akıl'),E('C','erdem','hey2',-30,330,'erdem.')],kelime='bilgelik,')),
s('s06','Cepheyi kaldıralım. İçeride tek bir büyük salon var. Duvardaki nişlerde, yaklaşık 12.000 rulo kitap!',
  c('A3',(765,1130,.82),(765,1130,.98),ozel='kaldir',alt='E',ids=CEPHE),
  c('F',(765,1360,.72),(765,1360,.72),kelime='Duvardaki',anim=ANIM('M2')),
  c('F',P('F','ruloN',1.0,0,-60),P('F','ruloN',1.2,0,-120),[E('F','12.000 rulo','ruloN',-190,-260,.2)],kelime='rulo')),
s('s07','Nişlerin arkasında ikinci bir duvar gizli. Aradaki boşluk, büyük ihtimalle ruloları nemden korumak için.',
  c('G',(765,1250,.76),P('G','bosluk2',.98,40,160),[E('G','2. duvar','arka',-60,-230,'ikinci')],boya=1.3),
  c('G',P('G','bosluk2',.98,40,160),P('G','bosluk2',1.14,60,120),[E('G','hava boşluğu','bosluk2',-60,-250,.25)],kelime='Aradaki',sert=1)),
s('s08',"Ve salonun altında, Celsus'un mermer lahdi. Kitapların tam altında yatıyor.",
  c('H',(765,1000,.76),P('H','lahit',.92,0,-150),boya=1.1),
  c('H',P('H','lahit',1.0,0,-120),P('H','lahit',1.22,0,-20),[E('H','Celsus’un lahdi','lahit',0,250,.2),E('H','kitaplar','kitap',-60,-120,'Kitapların')],kelime="Celsus'un",sert=1)),
s('s09',"262 yılında yangın çıktı, rulolar kül oldu. Sonra deprem, cepheyi de yıktı. Arkeologlar onu 1970'lerde, parça parça yeniden ayağa kaldırdı!",
  c('Y',(765,1300,.76),(765,1240,.92),[E('Y','MS 262','apsis',0,-330,'yılında')],ates=[(150,1480,260),(1400,1450,280),(420,1330,190),(1150,1330,190),(1160,1010,150)],duman=[(170,1400),(1390,1380),(430,1250),(1150,900)]),
  c('Z4',(765,1130,.80),(765,1250,.80),[],kelime='Sonra',ozel='yikil',alt='R',gr=YIK),
  c('R',(765,1250,.80),(765,1100,.84),[E('R',"1970–1978",'yeryer',0,170,"1970'lerde,",None)],kelime='Arkeologlar',ozel='kur',sert=1,adim=[['R','Z1',DUV+HEY,.5,.05],['Z1','Z2',ALT,1.57,.05],['Z2','Z4',UDUV+UST,3.04,.045]])),
s('s10','Bugün 12.000 kitap, cebindeki telefona sığıyor. Peki senden geriye, hangi kitap kalsın isterdin?',
  c('P',(765,1250,.76),P('P','tel',.98,-60,-60),[E('P','12.000 kitap','tel',-250,-330,'cebindeki')],yer='BUGÜN',boya=1.0),
  c('A3',(765,1130,.80),(765,1090,.90),kelime='Peki',ozel='gece',alt='N'))]
json.dump({'yer':'CELSUS KÜTÜPHANESİ · EFES','sahne':S},open(f'{D}/bolum.json','w'),ensure_ascii=False,indent=1)
