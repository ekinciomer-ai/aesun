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
YER='TROYA · ÇANAKKALE'
ATES=[(*N('FB',k),r) for k,r in(('b1',120),('b2',130),('b3',150),('b4',110),('b5',100),('b6',100),('b7',90),('b8',80))]
DUM=[tuple(N('FB',k)) for k in('b1','b2','b3','b5','b6','b8')]
S=[
s('s01','Burası bugünkü Troya, Çanakkale. Taş duvarlar, bir de tepeyi ikiye bölen derin bir yarık. O yarığın hikâyesi çok garip.',
  c('VB',TAM,TAM,anim=ANIM('VB'),yil=[2026,2026,0,0]),
  c('GB',(765,1200,.80),P('GB','yarik',1.55,0,70),[E('GB','yarık','yarik',-120,-230,'yarık.')],kelime='bir',yil=[2026,2026,0,0])),
s('s02','Yarığı, Heinrich Schliemann kazdırdı. Kral Priamos’un hazinesini bulduğunu sandı. Ama yanlış katmandaydı. Hazine, aradığı savaştan yaklaşık bin yıl daha eskiydi.',
  c('SB',(765,1330,.74),(765,1300,.98),boya=.9,yil=[1873,1873,0,0]),
  c('HB',(765,1300,.76),(765,1230,1.0),kelime='Kral'),
  c('HB',P('HB','kupa',1.35,60,-60),P('HB','tac',1.4,0,-60),kelime='Ama',sert=1),
  c('HB',(765,1230,1.05),(765,1330,.80),[E('HB','1.000 yıl daha eski','surahi',-60,-300,.3)],kelime='aradığı',sert=1)),
s('s03','Çünkü burası tek bir şehir değil. Hadi, tepeyi keselim. Üst üste, tam 9 şehir. En altta 5 bin yıllık ilk köy, en üstte Roma şehri.',
  c('KC',(765,1300,.80),(765,1250,.80)),
  c('KC',(765,1250,.80),(765,1220,.80),ozel='kaldir',alt='KB',ids=[30],kelime='Hadi',sert=1),
  c('KB',(765,1220,.80),(765,1220,.86),[[str(i+1),N('KB',f'k{i+1}')[0],N('KB',f'k{i+1}')[1],(110 if i%2 else -110),0,.15+i*.17,99,'n'] for i in range(9)],kelime='Üst'),
  c('KB',P('KB','alt',1.25,0,-60),P('KB','alt',1.45,0,-40),[E('KB','ilk köy','k1',60,170,.3)],kelime='En'),
  c('KB',P('KB','ust',1.2,0,40),P('KB','ust',1.35,0,40),[E('KB','Roma şehri','k9',190,-220,.3)],kelime='üstte')),
s('s04','Şimdi zamanı geri saralım. Yaklaşık 3.300 yıl önce. Karşında altıncı Troya.',
  c('GB',(765,1330,.76),(765,1300,.80),ozel='yuksel',alt='UB',mer=N('UB','mer'),b0=.3,sur=3.4,yil=[2026,-1300,.3,3.3]),
  c('UB',(765,1300,.80),P('UB','kale',1.15,0,190),kelime='Karşında',yil=[-1300,-1300,0,0])),
s('s05','Surlar 5 metre kalın, 8 metreye kadar yüksek. Taş duvar içe doğru eğimli. Üstünde kerpiç bir duvar daha var.',
  c('DB',(765,1330,.76),(765,1330,.92),[['8 metreye kadar',*[(a+b)/2 for a,b in zip(N('DB','olt'),N('DB','olu'))],150,300,'8',99,'n']],boya=1.0),
  c('DB',P('DB','tas',1.15,-60,0),P('DB','tas',1.35,-40,-40),[E('DB','eğimli taş','tas',60,280,.4)],kelime='Taş',sert=1),
  c('DB',P('DB','kerpic',1.35,-60,60),P('DB','kerpic',1.4,-120,40),[E('DB','kerpiç','kerpic',60,-240,.4)],kelime='Üstünde')),
s('s06','İçeride iki katlı büyük evler. Surun dışında da geniş bir aşağı şehir var.',
  c('EB',(765,1360,.74),(765,1250,.95),[E('EB','iki katlı ev','ev',90,-250,.5)],boya=.9),
  c('UB',P('UB','asagi',1.0,300,-100),P('UB','asagi',1.05,420,-60),[E('UB','aşağı şehir','asagi',150,230,.4)],kelime='Surun')),
s('s07','Sonra yedinci Troya. Küpler dolduruluyor, sapan taşları yığılıyor. Milattan önce 1180 civarında, şehir yanıyor.',
  c('PB',(765,1330,.78),(765,1230,.92),boya=.9),
  c('PB',P('PB','kup',1.25,60,0),P('PB','kup',1.4,40,0),[E('PB','erzak küpleri','kup',60,280,.2)],kelime='Küpler',sert=1),
  c('PB',P('PB','sapan',1.3,0,0),P('PB','sapan',1.5,0,-20),[E('PB','sapan taşları','sapan',-60,300,.2)],kelime='sapan',sert=1),
  c('FB',(765,1330,.78),(765,1230,.95),ates=ATES,duman=DUM,kelime='Milattan',yil=[-1180,-1180,0,0])),
s('s08','Homeros’un anlattığı savaş bu muydu? Kesin olarak bilinmiyor. Sence Truva Savaşı gerçekten yaşandı mı?',
  c('FB',(765,1230,.95),(765,1330,.78),ates=ATES,duman=DUM,yil=[-1180,-1180,0,0]),
  c('FB',(765,1330,.78),TAM,kelime='Sence',sert=1,ozel='gece',alt='GB',ates=ATES,sonme=1.6,yil=[-1180,2026,.5,1.9]))]
json.dump({'yer':YER,'sahne':S},open(f'{D}/bolum.json','w'),ensure_ascii=False,indent=1)
