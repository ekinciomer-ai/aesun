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
hx=lambda i,dy:[*N('CH',f'hey{i}'),0,dy]
OL='fark çizimde büyütüldü'
S=[
s('s01',"Efes'te önünde fotoğraf çektirdiğin bu cephe, seni kandırıyor. Zamanı geri saralım ve dikkatli bakalım.",
  c('CT',(850,2000,1.30),(765,1560,.92),yil=[2026,2026,0,0]),
  c('CT',(765,1560,.92),(765,1500,1.0),kelime='Zamanı',sert=1,ozel='yuksel',alt='C',mer=[765,1650],b0=.25,sur=2.3,yil=[2026,120,.25,2.3])),
s('s02','Ortadaki sütunlar, kenardakilerden biraz daha büyük. Basamaklar da dümdüz değil, ortası hafifçe yüksek. Göz, binayı olduğundan geniş sanıyor.',
  c('C',(765,1500,1.0),(765,1490,1.45)),
  c('SU',(765,1420,.74),(765,1400,.80),[['kenar sütunu',506,1500,-60,440,.35,99,'n'],['orta sütun',1059,1500,-70,440,.75,99,'n']],kelime='kenardakilerden',**{'not':[OL,.6]},olcu=[(506,903,506,2001,.3,-150),(1059,726,1059,2001,.7,170)]),
  c('C',(765,1600,1.0),(765,1610,1.13),[['ortası yüksek',pod[6][0],pod[6][1]-30,0,-330,'ortası',99,'n']],kelime='Basamaklar',**{'not':[OL,1.2]},olcu=[(pod[0][0],pod[0][1]+22,pod[12][0],pod[12][1]+22,.35,0)],cizgi=[pod,.9,34]),
  c('C',(765,1400,.86),(765,1400,.80),[['gözün gördüğü',1225,1240,-150,-400,1.5,99,'n']],kelime='Göz',ozel='genis',ids=CEPHE,oran=.16)),
s('s03',"Kapıların yanında dört kadın heykeli duruyor: bilgelik, bilgi, akıl ve erdem. Bugün orada gördüklerin kopya, asılları Viyana'da.",
  c('CH',(765,1360,.708),(765,1420,.735),[['bilgelik',*hx(1,300),'bilgelik',99,'n'],['bilgi',*hx(4,300),'bilgi,',99,'n'],['akıl',*hx(3,420),'akıl',99,'n'],['erdem',*hx(2,420),'erdem',99,'n']]),
  c('CT',(765,1360,.708),(765,1360,.708),kelime='Bugün',anim=ANIM('M4'),yil=[2026,2026,0,0])),
s('s04','İçerideki nişlerin arkasında ikinci bir duvar gizli. Aradaki boşluk, büyük ihtimalle ruloları nemden koruyordu.',
  c('F',P('F','nis',.9,-60,-40),P('F','nis',1.7,0,-60)),
  c('G',(765,1360,.72),(900,1330,.95),[['ikinci duvar',*N('G','dis'),-60,-330,'ikinci',99,'n']],kelime='arkasında'),
  c('G',(980,1300,1.15),(1040,1290,1.6),[['boşluk',N('G','bosluk')[0]-22,N('G','bosluk')[1],-120,-330,'boşluk,',99,'n'],['rulolar',977,1318,-190,300,'ruloları',99,'n']],kelime='Aradaki',sert=1)),
s('s05',"Asıl sır ise yerin altında. Salonun altında, Celsus'un mermer lahdi duruyor. Oğlu Aquila, babasına sıradan bir anıt mezar yerine kütüphane yaptırmış.",
  c('H',(765,1360,.708),(765,1360,.708),[['Celsus’un lahdi',765,1330,0,330,"Celsus'un",99,'n']],anim=ANIM('M5'),dur=2.2),
  c('A1',(765,1300,.72),(765,1240,.80),kelime='Oğlu',ozel='kur',adim=[['A1','A2',[DUV[0]+[60,61,62,63]]+ALT,.35,.05],['A2','A3',UDUV+UST,1.75,.05]])),
s('s06','Yani burası hem kütüphane, hem mezar. Peki sen, adın bir kütüphanede mi yaşasın isterdin, yoksa bir heykelde mi?',
  c('H',(765,1050,.72),(765,1120,.80),[['kütüphane',*N('H','nis'),40,-330,'kütüphane,',99,'n'],['mezar',*N('H','lahit'),0,210,'mezar.',99,'n']]),
  c('F',(765,1330,.72),(740,1330,1.0),kelime='Peki'),
  c('C',(765,1560,.92),(850,2000,1.30),kelime='yoksa',ozel='gece',alt='CT',yil=[120,2026,.3,1.7]))]
json.dump({'yer':'CELSUS KÜTÜPHANESİ · EFES','sahne':S},open(f'{D}/bolum.json','w'),ensure_ascii=False,indent=1)
