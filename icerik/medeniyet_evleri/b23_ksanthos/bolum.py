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
YER='KSANTHOS · ANTALYA'
S=[
s('s01','Burası bugünkü Ksanthos, Antalya. Tiyatronun yanında, göğe uzanan taş bir kule. Boyu, neredeyse 9 metre. Peki, tepesindeki bu kutuda ne vardı?',
  c('VS',TAM,TAM,anim=ANIM('VS'),yil=[2026,2026,0,0]),
  c('KB',(765,1360,.76),(765,1300,.84),[['9 metre',N('KB','tepe')[0]-70,(N('KB','tepe')[1]+N('KB','dip')[1])/2,-190,0,.3,99,'n']],kelime='Boyu,',sert=1,olcu=[[N('KB','tepe')[0]-70,N('KB','tepe')[1],N('KB','tepe')[0]-70,N('KB','dip')[1],.1,0]]),
  c('KB',P('KB','kab',1.4,0,60),P('KB','kab',2.2,20,-40),kelime='Peki,',sert=1)),
s('s02',"Zamanı 2.500 yıl geri saralım. Burası, Likya'nın başkenti. Tiyatro henüz yok. Kule ise, yepyeni.",
  c('GS',(765,1330,.80),(765,1310,.84),ozel='yuksel',alt='US',mer=N('US','mer'),b0=.2,sur=2.3,yil=[2026,-480,.2,2.2]),
  c('US',P('US','kon',1.05,60,260),P('US','ev',1.15,40,60),[E('US','beylerin konağı','kon',60,-190,.3)],kelime='Burası,'),
  c('KE',(765,1360,.78),P('KE','ust',1.2,0,370),kelime='Kule',sert=1)),
s('s03','Bu kule, aslında bir mezar. Altta, dev bir taş gövde. Üstte, mermer duvarlı küçük bir oda. En tepede, 15 tondan ağır bir kapak.',
  c('KE',P('KE','ust',1.2,0,370),P('KE','ust',1.25,0,360)),
  c('KE',P('KE','ust',1.25,0,360),P('KE','ust',1.35,0,330),[E('KE','taş gövde','gov',-230,40,.15)],kelime='Altta,'),
  c('KE',P('KE','kab',1.9,-10,20),P('KE','kab',2.2,0,-20),[E('KE','mezar odası','kab',-250,330,.15)],kelime='Üstte,',sert=1),
  c('KE',P('KE','ust',1.3,0,220),P('KE','ust',1.6,0,150),[E('KE','15+ ton kapak','ust',170,-200,.3)],kelime='En',sert=1)),
s('s04','Şimdi, bu kapağı kaldıralım. İşte, mezar odası. Ölü, yandaki bu küçük delikten içeri konuyordu.',
  c('OD',(765,1230,.95),P('OD','ic',1.35,0,40),ozel='kaldir',alt='OA',ids=[30],sert=1),
  c('OA',P('OA','ic',1.35,0,40),P('OA','ic',2.0,0,20),kelime='İşte,'),
  c('DL',P('DL','inek',1.0,0,60),P('DL','delik',1.6,0,-20),[E('DL','giriş deliği','delik',150,330,.5)],kelime='Ölü,',sert=1)),
s('s05','Duvarlarda, kanatlı kadınlar var. Kollarında, küçük insanlar taşıyorlar. Bunlar, belki de ölenlerin ruhları. Arkaları da, masmavi boyalıydı.',
  c('RL',P('RL','sag',.90,0,40),P('RL','sag',1.05,20,10),sert=1),
  c('RL',P('RL','cocuk',1.5,-90,-10),P('RL','cocuk',1.95,-50,-10),[E('RL','küçük insan','cocuk',140,330,.4)],kelime='Kollarında,',sert=1),
  c('RL',P('RL','yuz',1.7,0,30),P('RL','yuz',1.25,-60,120),kelime='Arkaları',sert=1)),
s('s06',"1842'de, İngiliz denizciler kapağı indirdi. Mermerler, gemiyle Londra'ya gitti. Bugün kulede duranlar, yalnızca kopya.",
  c('DZ',(765,1330,.80),(765,1300,.95),[E('DZ','kabartmalar','mer',150,330,'kapağı')],yil=[1842,1842,0,0],sert=1),
  c('GM',(765,1330,.95),(790,1310,1.15),kelime='Mermerler,',sert=1),
  c('RL',P('RL','sag',1.02,0,-60),P('RL','sag',1.0,0,-60),ozel='gece',alt='RK',kelime='Bugün',sert=1)),
s('s07','Sence, bu mermerler evine dönmeli mi?',
  c('KB',P('KB','kab',1.5,0,120),(765,1330,.76),sert=1))]
json.dump({'yer':YER,'sahne':S},open(f'{D}/bolum.json','w'),ensure_ascii=False,indent=1)
