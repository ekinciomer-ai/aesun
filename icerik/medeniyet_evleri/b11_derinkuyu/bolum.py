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
YER='DERİNKUYU · NEVŞEHİR'
S=[
s('s01',"Burası bugünkü Derinkuyu, Nevşehir. Sakin bir Kapadokya kasabası. Ama asıl şehir, ayağının altında. Hadi, yeri keselim.",
  c('VY',TAM,TAM,anim=ANIM('VY'),yil=[2026,2026,0,0]),
  c('GY',(765,1000,.90),(765,1150,.80),kelime='asıl',yil=[2026,2026,0,0]),
  c('GY',(765,1150,.80),(765,1330,.72),ozel='yuksel',alt='KY',mer=(765,444),b0=.15,sur=1.5,kelime='Hadi',sert=1)),
s('s02','1963. Bir adam evini onarırken bir duvarı yıkıyor. Arkasından bir oda çıkıyor. Odanın arkasından, koca bir şehir.',
  c('EY',(765,1330,.80),(700,1400,1.05),yil=[1963,1963,0,0]),
  c('EY',P('EY','delik',1.15,-60,60),P('EY','delik',1.7,0,-20),[E('EY','duvarın arkasındaki oda','delik',0,-420,.4)],kelime='Arkasından',sert=1),
  c('KY',(765,700,1.35),(765,1330,.74),kelime='koca')),
s('s03','Zamanı geri saralım. Yaklaşık 1.100 yıl önce. Arap ve Bizans savaşları sürüyor, halk yerin altına sığınıyor.',
  c('KY',(765,1330,.74),(765,1330,.74),ozel='yuksel',alt='DY',mer=(765,444),b0=.2,sur=2.4,yil=[2026,900,.2,2.2]),
  c('DY',(765,620,.95),(640,640,1.5),kelime='Arap',sert=1,yil=[900,900,0,0])),
s('s04','Derinlik, yaklaşık 85 metre. Burada 20 bin kişinin saklanabildiği tahmin ediliyor.',
  c('DY',(765,1360,.708),(765,1360,.72),[['yaklaşık 85 m',70,2050,200,90,.6,99,'n']],olcu=[[70,444,70,2397,.2,0]]),
  c('DY',(560,900,1.15),(900,1330,1.15),kelime='Burada')),
s('s05','İçeride ahırlar, mutfaklar, şarap presleri, depolar var. Hatta küçük kiliseler.',
  c('AY',P('AY','ahir',.85),P('AY','ahir',1.05,0,30),[E('AY','ahır','ahir',-150,-290,.25)]),
  c('MY',P('MY','mutfak',.95),P('MY','mutfak',1.12,0,30),[E('MY','mutfak','mutfak',-130,-290,.1)],kelime='mutfaklar',sert=1),
  c('PY',P('PY','pres',.95),P('PY','pres',1.12,0,30),[E('PY','şarap presi','pres',-120,-300,.1)],kelime='şarap',sert=1),
  c('PY',P('PY','pres',1.1,60,800),P('PY','pres',1.2,60,820),kelime='depolar',sert=1),
  c('CY',P('CY','kilise',.90),P('CY','kilise',1.25,0,30),[E('CY','kaya kilisesi','kilise',0,-370,.3)],kelime='Hatta')),
s('s06','Hava, dar bacalardan iniyor. En büyük baca, 55 metre. Kuyu olarak da kullanılmış.',
  c('DY',(420,700,1.3),(420,1000,1.2),[['dar hava bacası',212,760,190,-250,.3,99,'n']]),
  c('DY',(765,1150,.80),(765,1100,.84),[['baca: 55 metre',765,1100,250,-210,.5,99,'n']],kelime='büyük',sert=1,olcu=[[765,444,765,1763,.15,0]]),
  c('BY',(780,1330,.85),(780,1640,1.25),[['su',780,1830,-200,150,.4,99,'n']],kelime='Kuyu')),
s('s07','Tehlike gelince, yuvarlak taş kapılar kapanıyor. Hem de içeriden. Her kat, ayrı ayrı kapatılabiliyor.',
  c('TY',(765,1370,.80),P('TY','tas',1.0,-200,40),ozel='gece',alt='TK'),
  c('TK',P('TK','tas',1.0,60,40),P('TK','tas',1.45,60,20),[E('TK','taş kapı','tas',-40,-420,.1)],kelime='Hem',sert=1),
  c('DY',(765,900,1.15),(765,1200,1.05),[E('DY','taş kapı','kapi2_0',130,-200,.3),E('DY','taş kapı','kapi2_1',60,-200,.6)],kelime='Her')),
s('s08','1923’ten sonra tüneller terk edildi. Peki sence, sen burada kaç gün dayanırdın?',
  c('DY',(765,1300,.76),(765,1330,.74),ozel='gece',alt='KY',yil=[1923,2026,.5,1.7]),
  c('KY',(765,1330,.74),(765,900,1.0),kelime='Peki'))]
json.dump({'yer':YER,'sahne':S},open(f'{D}/bolum.json','w'),ensure_ascii=False,indent=1)
