import json,os,glob
D='/home/claude/c';_n={}
def N(g,k):
    if g not in _n:_n[g]=json.load(open(f'{D}/exr/{g}.json'))
    return _n[g][k]
s=lambda ad,m,*c:{'ad':ad,'metin':m,'cekim':list(c)}
def c(g,a,b,et=(),**k):return {'g':g,'kam':[list(a),list(b)],'etiket':[list(e) for e in et],**k}
def E(g,t,k,dx,dy,b,son=None,tip='n'):x,y=N(g,k);return [t,x,y,dx,dy,b,son,tip]
def P(g,k,z,dx=0,dy=0):x,y=N(g,k);return (x+dx,y+dy,z)
def ANIM(n):return [n,max(1,len(glob.glob(f'{D}/anim/{n}_*.jpg')))]
TAM=(765,1360,.708);MER=N('U5','mer');MO=-9500
HALKA=[[40],[41],[47],[46],[48],[45],[49],[44],[50],[43],[51],[42],[52]]
S=[
s('s01','Burası bugünkü Göbeklitepe, Şanlıurfa. Dev bir çatının altında, taştan halkalar. Mısır piramitlerinden yaklaşık 7.000 yıl daha eski. Hadi, zamanı geri saralım.',
  c('V5',TAM,TAM,anim=ANIM('V5'),yil=[2026,2026,0,0]),
  c('R5',(765,1250,.74),(765,1240,.90),[E('R5','çelik destekler','alt',150,190,'Mısır')],kelime='taştan',yil=[2026,2026,0,0]),
  c('R5',(765,1240,.90),(765,1240,.96),kelime='Hadi',sert=1,yil=[2026,2020,.5,.8])),
s('s02','1994. Arkeolog Klaus Schmidt bu tepeye geldiğinde, halkalar toprağın altındaydı. Kazı ertesi yıl başladı.',
  c('V5',(765,1360,.708),(765,1330,.76),ozel='gece',alt='T5',yil=[2020,1994,.1,1.3]),
  c('T5',(765,1330,.76),(765,1300,.96),[E('T5','halkalar toprağın altında','mer',0,250,'halkalar')],kelime='halkalar',sert=1,yil=[1994,1994,0,0])),
s('s03','Daha da geriye gidelim. Yazı yok, tekerlek yok, çanak çömlek bile yok. Yaklaşık 11.500 yıl önce. Ve taşlar yeniden ayağa kalkıyor.',
  c('T5',(765,1300,.96),(765,1330,.74),ozel='yuksel',alt='U5',mer=MER,b0=.5,sur=4.2,yil=[1994,MO,.5,4.2]),
  c('U5',(765,1330,.74),P('U5','mer',.92,90,60),[E('U5','taş halkalar','e0',-150,-190,'11.500'),E('U5','kulübeler','kulube',-60,-200,'yıl')],kelime='Yaklaşık',sert=1,yil=[MO,MO,0,0]),
  c('B5',(765,1300,.74),(765,1270,.82),kelime='Ve',ozel='kur',adim=[['B5','D5',HALKA,.15,.11]])),
s('s04','Ortada 2 dev taş. Boyları yaklaşık 5,5 metre, her biri 8 ton civarında. Çevrelerinde, T biçimli 11 taş daha.',
  c('D5',(765,1270,.82),P('D5','orta',1.16,-60,120),[E('D5','yaklaşık 5,5 m','ust',230,-90,'5,5'),E('D5','8 ton civarı','orta2',-190,-230,'8')],sert=1,olcu=[[*N('D5','alt'),*N('D5','ust'),1.6,26]]),
  c('D5',TAM,TAM,kelime='Çevrelerinde',anim=ANIM('D5'))),
s('s05','Yaklaşalım. Taşın yan yüzünde kollar var. Eller karnın üstünde birleşiyor. Belde bir kemer, altında hayvan postu. Yani bu taşlar, büyük ihtimalle insanı anlatıyor.',
  c('K5',(765,1360,.72),P('K5','kol',.98,-90,120),[E('K5','kol','kol',230,-60,'kollar')],boya=1.3),
  c('K5',P('K5','el',1.15,60,-60),P('K5','kemer',1.25,20,110),[E('K5','eller','el',-230,-150,'.1' if 0 else .15),E('K5','kemer','kemer',260,40,'kemer'),E('K5','hayvan postu','post',-200,190,'hayvan')],kelime='Eller'),
  c('K5',(790,1220,.95),(765,1360,.72),kelime='Yani')),
s('s06','Üstü kapalı mıydı? Arkeologlar bunu hâlâ tartışıyor.',
  c('C5',(765,1270,.80),(765,1230,.90),[E('C5','çatı: kesin değil','cati',40,-250,'Arkeologlar',None,'x')],ozel='kaldir',alt='D5',ids=[71,72],geri=1.9,bek=.9)),
s('s07','Bunu yapanlar, avcı ve toplayıcılardı. Taşları hemen yakındaki kayalıktan kesip getirdiler.',
  c('O5',(765,1500,.80),P('O5','kizak',1.05,-60,130)),
  c('O5',P('O5','ocak',1.0,60,-120),(760,1560,.86),[E('O5','taş ocağı','ocak',60,260,'kayalıktan'),E('O5','taşıma: tahmin','kizak',60,-210,'getirdiler',None,'x')],kelime='Taşları')),
s('s08','Peki sence burası bir tapınak mıydı, yoksa herkesin buluştuğu bir yer mi?',
  c('D5',(765,1230,.90),(765,1290,.76)),
  c('U5',(765,1330,.80),(765,1360,.708),kelime='yoksa',ozel='gece',alt='V5',yil=[MO,2026,.5,1.9]))]
json.dump({'yer':'GÖBEKLİTEPE · ŞANLIURFA','sahne':S},open(f'{D}/bolum.json','w'),ensure_ascii=False,indent=1)
