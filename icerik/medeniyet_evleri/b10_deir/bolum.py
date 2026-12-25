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
YER='DEİR EL-MEDİNE · MISIR'
S=[
s('s01',"Burası bugünkü Deir el-Medine, Mısır. Kurak bir vadide, yalnız taş temeller kalmış. Hadi, zamanı geri saralım.",
  c('VD',TAM,TAM,anim=ANIM('VD'),yil=[2026,2026,0,0]),
  c('RD',P('RD','kapi',1.05,-60,-330),P('RD','kapi',1.35,-140,-420),kelime='yalnız',yil=[2026,2026,0,0]),
  c('RD',P('RD','kapi',1.35,-140,-420),(765,1330,.80),kelime='Hadi',sert=1,yil=[2026,1900,.4,1.2])),
s('s02','Duvarlar yeniden yükseliyor. Yaklaşık 3.200 yıl önce.',
  c('RD',(765,1330,.80),(765,1300,.76),ozel='yuksel',alt='DD',mer=N('DD','mer'),b0=.2,sur=2.4,yil=[1900,-1200,.2,2.4]),
  c('UD',P('UD','sokak',.95,60,-60),(800,1420,.80),kelime='Yaklaşık',yil=[-1200,-1200,0,0])),
s('s03','Karşında, firavun mezarlarını yapan ustaların köyü. Surun içinde 68 ev var. Hepsi yan yana, duvarları beyaz, kapıları kırmızı.',
  c('UD',(800,1420,.80),P('UD','sokak',1.12,30,-120),[E('UD','ustaların köyü','kapi',-260,190,'ustaların')]),
  c('UD',P('UD','sokak',1.12,30,-120),P('UD','yan',1.3,-70,60),[E('UD','surun içi: 68 ev','yan',40,-330,.3)],kelime='Surun',sert=1),
  c('SD',(765,1380,.80),(700,1430,1.05),[['kırmızı kapı',452,1440,-120,-330,'kapıları',None,'n']],kelime='Hepsi')),
s('s04','Şimdi bir evin çatısını kaldıralım. Önde giriş odası. Ortada, sütunlu salon. En arkada mutfak.',
  c('DD',(800,1330,.85),P('DD','ev',1.12,20,190),ozel='kaldir',alt='KD',ids=[30,31,32,33]),
  c('KD',P('KD','ev',1.12,20,190),P('KD','ev',1.42,10,150),[E('KD','1 giriş odası','giris',-250,170,.1),E('KD','2 salon','sutun',290,-60,'Ortada'),E('KD','3 mutfak','firin',-170,-230,'arkada')],kelime='Önde',sert=1)),
s('s05','Mutfakta kubbeli bir ekmek fırını var. Salonun altında küçük bir kiler. Merdiven, düz dama çıkıyor.',
  c('MK',P('MK','firin',.90,60,200),P('MK','firin',1.25,40,90),[E('MK','ekmek fırını','firin',60,-300,.5)],boya=.7),
  c('SL',P('SL','sutun',1.0,-20,240),P('SL','kiler',1.5,130,0),[E('SL','kiler ağzı','kiler',120,330,'altında')],kelime='Salonun'),
  c('MK',P('MK','mer1',1.1,-180,240),P('MK','mer1',1.35,-160,120),[E('MK','dama çıkan merdiven','mer1',-60,-300,.2)],kelime='Merdiven')),
s('s06','Köyde kuyu yok. Su, her gün vadiden taşınıyor, büyük küplerde saklanıyor.',
  c('CD',(765,1480,.80),(860,1640,1.0),boya=.7),
  c('CD',P('CD','tas',1.1,-190,-60),P('CD','kupl',1.35,230,60),[E('CD','su küpleri','kupl',110,-300,'küplerde')],kelime='taşınıyor',sert=1)),
s('s07','Ustalar 10 gün mezarlarda çalışıyor, iki gün evde dinleniyor. Maaşları para değil. Buğday, arpa, bir de bira.',
  c('TD',(765,1360,.80),(720,1360,1.15),[E('TD','ressam usta','ressam',90,-330,1.0)],boya=.7,**{'not':['duvar resimleri temsilîdir',.4]}),
  c('PD',(765,1560,.85),(780,1640,1.0),kelime='Maaşları'),
  c('PD',(620,1640,1.0),(700,1640,1.12),[E('PD','buğday','bugday',110,-330,.05),E('PD','arpa','arpa',60,-210,'arpa'),E('PD','bira','bira',-20,-270,'bira')],kelime='Buğday',sert=1)),
s('s08','Üçüncü Ramses döneminde bu maaş gecikti. Ustalar aletlerini bıraktı. Bu, kayda geçen ilk grev sayılıyor.',
  c('GD',(765,1500,.80),P('GD','top',1.0,0,60)),
  c('GD',P('GD','alet',1.35,-60,-60),P('GD','alet',1.15,-60,-240),[E('GD','bırakılan aletler','alet',-40,260,.3)],kelime='aletlerini',sert=1),
  c('GD',P('GD','top',1.1,0,60),P('GD','top',1.35,0,20),[E('GD','kayda geçen ilk grev','top',0,-400,'grev')],kelime='kayda',sert=1)),
s('s09','Peki sence, sen bu evin hangi odasında otururdun?',
  c('KD',P('KD','ev',1.3,10,150),P('KD','ev',1.0,10,190),[E('KD','giriş','giris',-250,170,.5),E('KD','salon','sutun',290,-60,.8),E('KD','mutfak','firin',-170,-230,1.1)]))]
json.dump({'yer':YER,'sahne':S},open(f'{D}/bolum.json','w'),ensure_ascii=False,indent=1)
