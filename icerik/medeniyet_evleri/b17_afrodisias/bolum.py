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
YER='AFRODİSİAS · AYDIN'
def L_(g,a,b_,n=9):(xa,ya),(xb,yb)=N(g,a),N(g,b_);return [[xa+(xb-xa)*i/(n-1),ya+(yb-ya)*i/(n-1)] for i in range(n)]
KAV=[N('PS',f'k{i}') for i in range(9)]
S=[
s('s01','Burası bugünkü Afrodisias, Aydın. Otların arasında, dev bir taş çukur. Boyu, 270 metre. Peki burada ne vardı?',
  c('VS',TAM,TAM,anim=ANIM('VS'),yil=[2026,2026,0,0]),
  c('GS',TAM,(690,1330,.80),[E('GS','270 metre','mer',170,150,.7)],kelime='Boyu,',cizgi=[L_('GS','b0','d0'),.1,0]),
  c('GS',(690,1330,.80),P('GS','bati',1.35,60,40),kelime='Peki',sert=1)),
s('s02','Zamanı 1.900 yıl geri saralım. 30 sıra basamak doluyor. Tahminen, 30 bin kişi. Burası, Roma çağının dev stadyumu.',
  c('GS',(700,1320,.78),(720,1310,.80),ozel='yuksel',alt='US',mer=N('US','mer'),b0=.2,sur=2.6,yil=[2026,100,.2,2.5]),
  c('US',P('US','bati',1.5,60,-20),P('US','kose',1.9,0,40),[E('US','yaklaşık 30.000 kişi','kose',40,330,'30b')] if 0 else [['tahminî 30.000 kişi',*N('US','kose'),60,330,1.5,99,'n']],kelime='30'),
  c('US',(740,1250,1.0),(765,1330,.75),kelime='Burası,')),
s('s03','Şekline dikkat et. İki ucu da yuvarlak ve kapalı. Uzun kenarlar bile hafifçe kavisli. Büyük ihtimalle, herkes iyi görsün diye.',
  c('PS',(735,1370,.80),(735,1370,.86),[E('PS','yuvarlak uç','dogu',150,-90,'İki'),E('PS','yuvarlak uç','bati',150,110,'ucu')],boya=1.0),
  c('PS',(735,1370,.86),(650,1370,1.12),[['hafif kavis',*KAV[4],-190,-60,.9,99,'n']],kelime='Uzun',sert=1,cizgi=[[list(q) for q in KAV],.1,0])),
s('s04','Yarışçılar, uçlardaki kemerli tünellerden çıkıyor. Koşu, güreş, disk, cirit.',
  c('TS',(765,1330,.86),P('TS','agiz',1.25,0,60),[E('TS','kemerli tünel','tunel',60,-260,'kemerli')]),
  c('YS',(720,1420,1.0),(760,1420,1.12),[E('YS','güreş','gures',140,180,'güreş,'),E('YS','disk','disk',160,-190,'disk,'),E('YS','cirit','cirit',-60,-210,'cirit.')],kelime='güreş,')),
s('s05','Şimdi basamaklara yaklaşalım. Taşlara yazılar kazınmış. Burası kuyumcuların yeri, şurası dericilerin. Yani koltuklar, o gün de ayrılmış.',
  c('BS',(765,1330,.78),(765,1400,1.0)),
  c('BS',P('BS','kuyum',1.7,150,30),P('BS','kuyum',1.95,100,20),[['topos: yer',N('BS','kuyum')[0],N('BS','kuyum')[1]+62,120,240,.5,99,'n']],kelime='Taşlara',sert=1),
  c('BS',P('BS','orta',1.12,0,40),P('BS','orta',1.22,0,10),[E('BS','kuyumcular','k1',-40,-300,.2),E('BS','dericiler','d1',60,-300,'şurası')],kelime='Burası')),
s('s06','Yüzyıllar sonra, doğu ucuna yüksek bir duvar çekildi. Orası artık bir arenaydı. Gladyatörler ve vahşi hayvanlar için.',
  c('ES',(765,1330,.80),(765,1330,.84)),
  c('ES',(765,1330,.84),(765,1300,.95),[E('AS','arena duvarı','duvar',120,200,.9)],ozel='kur',adim=[['ES','AS',[[30]],.0,.1]],kelime='doğu',sert=1),
  c('DS',(850,1420,1.05),P('DS','aslan',1.45,0,60),[E('DS','gladyatörler','glad',60,250,.4),E('DS','aslan','aslan',-20,-230,'vahşi')],kelime='Gladyatörler')),
s('s07','Bugün tribünlerin çoğu hâlâ yerinde. Sence bu stadyumda, yeniden yarış yapılmalı mı?',
  c('US',(720,1310,.86),(720,1320,.80),ozel='yuksel',alt='GS',mer=N('US','mer'),b0=.1,sur=2.1,yil=[100,2026,.1,2.0]),
  c('GS',(720,1320,.80),P('GS','pist',1.12,0,0),kelime='Sence',sert=1))]
json.dump({'yer':YER,'sahne':S},open(f'{D}/bolum.json','w'),ensure_ascii=False,indent=1)
