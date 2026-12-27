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
YER='OĞUZ OTAĞI · BOZKIR'
MO=[-1,-1]
S=[
s('s01','Burası bugün, Orta Asya’da bir yayla. Karşında yuvarlak, beyaz bir ev. Bu evin temeli yok. Çünkü sahibiyle birlikte yola çıkıyor.',
  c('VO',TAM,TAM,anim=ANIM('VO'),yil=[2026,2026,0,0]),
  c('BK',(765,1360,.80),(765,1290,1.0),kelime='Karşında',yil=[2026,2026,0,0]),
  c('BK',(765,1290,1.0),P('BK','kapi',1.25,-60,-20),[['temel yok',560,1590,-90,230,.2,99,'n']],kelime='evin',sert=1)),
s('s02','Zamanı bin yıl geri saralım. Oğuzlar bozkırda. Sürüleriyle göçüyor, çadırlarda yaşıyorlar. Hükümdarlarına, yabgu deniyor.',
  c('GO',(765,1330,.80),(765,1310,.84),ozel='yuksel',alt='UO',mer=N('UO','mer'),b0=.2,sur=2.4,yil=[2026,1000,.2,2.3]),
  c('UO',P('UO','suru',1.15,140,-90),P('UO','suru',1.3,160,-60),kelime='Sürüleriyle'),
  c('UO',(765,1290,1.0),P('UO','otag',1.5,0,60),[E('UO','yabgunun otağı','mer',-40,-300,.4)],kelime='Hükümdarlarına')),
s('s03','Hadi, bu evi birlikte kuralım. Önce kapı. Sonra açılıp kapanan ahşap kafesler. En tepeye yuvarlak bir çember, araya uzun çubuklar.',
  c('K0',(765,1330,.80),(765,1310,.86)),
  c('K0',(765,1310,.86),(765,1310,.88),[E('K1','kapı','kapi',60,-420,.7)],ozel='kur',adim=[['K0','K1',[[40]],.0,.1]],kelime='Önce'),
  c('K1',(765,1310,.88),(765,1310,.94),[E('K2','ahşap kafes','kafes',-60,-330,1.2)],ozel='kur',adim=[['K1','K2',[[43],[44],[42],[45],[41],[46]],.0,.20]],kelime='Sonra',sert=1),
  c('K2',(765,1300,.94),(765,1290,1.0),[E('K3','çember','cember',160,-190,.9),E('K3','çubuklar','cubuk',-150,-250,2.0)],ozel='kur',adim=[['K2','K3',[[50],[53],[54],[52],[55],[51],[56]],.0,.26]],kelime='En',sert=1)),
s('s04','Üstüne keçe örtülüyor. Keçe, koyun yünü ıslatılıp sıkıştırılarak yapılıyor. Dıştan, kalın bir yün kuşakla bağlanıyor.',
  c('K3',(765,1290,1.0),(765,1290,1.0),ozel='kur',adim=[['K3','K4',[[61],[62],[60],[63],[65,66],[64,67],[68,69]],.0,.07]]),
  c('EO',(765,1300,.80),P('EO','mer',1.05,0,60),[E('EO','ıslatılan yün','yun',-60,330,.5),E('EO','keçe rulosu','rulo',120,-330,1.2)],kelime='Keçe,'),
  c('K4',P('K4','kusak',1.15,150,-40),P('K4','kusak',1.45,90,0),[E('K4','yün kuşak','kusak',-60,300,.3)],kelime='Dıştan,')),
s('s05','Deneyimli bir ekip, evi yaklaşık yarım saatte kurabiliyor.',
  c('K4',(765,1290,1.0),(765,1330,.80),[['yaklaşık 30 dakika',765,1010,0,-230,1.0,99,'n']])),
s('s06','İçeride, tam ortada ocak yanıyor. Duman, tepedeki açıklıktan çıkıyor. Kapının karşısı başköşe. Konuk oraya oturuyor.',
  c('IO',(765,1330,.76),(765,1420,1.0),[E('IO','ocak','ocak',-200,230,'ocak')],boya=.9,ates=[(*N('IO','ocak'),200)]),
  c('IO',(765,1300,.95),P('IO','cember',1.35,0,150),[E('IO','duman deliği','cember',180,-170,.4)],kelime='Duman,',ates=[(*N('IO','ocak'),200)],duman=[(N('IO','kazan')[0],N('IO','kazan')[1]-60)]),
  c('IO',P('IO','tor',1.2,0,-60),P('IO','tor',1.9,0,-30),[E('IO','başköşe','tor',120,-330,.3)],kelime='Kapının',ates=[(*N('IO','ocak'),200)])),
s('s07','Göç vakti gelince ev sökülüyor, develere yükleniyor. Geriye yalnız bozkır kalıyor.',
  c('HO',(700,1330,.80),(765,1400,1.0),[E('HO','kafesler','kafes',-60,-330,.9),E('HO','keçeler','kece',150,-300,1.4)],boya=.9),
  c('K4',(765,1310,.86),(765,1330,.78),ozel='gece',alt='KX',kelime='Geriye')),
s('s08','O tepedeki çember, bugün Kırgızistan bayrağının tam ortasında. Peki sence, sen böyle bir evde yaşar mıydın?',
  c('TO',(765,1360,.72),(765,1330,1.15),boya=.8),
  c('BK',(765,1290,1.0),(765,1330,.78),kelime='Peki',yil=[2026,2026,0,0]))]
json.dump({'yer':YER,'sahne':S},open(f'{D}/bolum.json','w'),ensure_ascii=False,indent=1)
