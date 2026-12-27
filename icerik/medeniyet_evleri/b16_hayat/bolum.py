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
YER='SAFRANBOLU'
ONY=[30,31,32,33,34]
S=[
s('s01','Burası bugün Safranbolu. Yamaca dizilmiş, beyaz evler. Dışarıdan sade duruyorlar. Asıl sürpriz, içeride.',
  c('VH',TAM,TAM,anim=ANIM('VH'),yil=[2026,2026,0,0]),
  c('GH',TAM,P('GH','ev',1.45,120,100),kelime='Dışarıdan')),
s('s02','Zamanı 200 yıl geri saralım. Evler aynı yerde, ama arabalar yok. Çarşıya kervanlar geliyor.',
  c('GH',(765,1400,.80),(765,1420,.84),ozel='yuksel',alt='UH',mer=N('UH','mer'),b0=.2,sur=2.4,yil=[2026,1820,.2,2.3]),
  c('UH',P('UH','kervan',1.25,120,-60),P('UH','kervan',1.75,160,-10),[E('UH','kervan','kervan',60,260,.5)],kelime='Çarşıya')),
s('s03','Şimdi, bir evin ön duvarını kaldıralım. En altta, taş kat var. Buraya, hayat deniyor. Ahır, odun ve ambar burada.',
  c('DH',(765,1330,.80),(765,1310,.92)),
  c('DH',(765,1310,.92),(765,1310,.98),ozel='kaldir',alt='KH',ids=ONY,kelime='duvarını',sert=1),
  c('KH',P('KH','hayat',1.25,0,-120),P('KH','hayat',1.62,0,-60),[E('KH','hayat','hayat',0,-300,'hayat'),E('KH','ahır','ahir',-60,240,'Ahır,'),E('KH','odun','odun',90,-160,'odun'),E('KH','ambar','ambar',60,270,'ambar')],kelime='En')),
s('s04','Üst katlar ahşap iskelet, arası kerpiç dolgu. Orta kat, kışın kolay ısınıyor. En üst kat yüksek ve aydınlık.',
  c('KH',(765,1340,1.05),P('KH','tk',1.3,0,-60),[E('KH','ahşap iskelet','iskelet',150,-300,.5)]),
  c('KH',P('KH','k1',1.5,190,0),P('KH','k1',1.8,150,0),[E('KH','kışlık kat','k1',60,250,.4)],kelime='Orta'),
  c('KH',P('KH','k2',1.5,190,0),P('KH','k2',1.85,130,0),[E('KH','başoda','k2',80,-270,.5)],kelime='En')),
s('s05','Her oda, başlı başına bir ev gibi. Gündüz sedirde oturuluyor. Akşam dolaptan yatak çıkıyor, yere seriliyor.',
  c('OH',(765,1360,.76),(765,1420,.95),boya=.9),
  c('OH',(560,1430,1.1),(500,1420,1.3),[E('OH','sedir','sedir',60,260,'sedirde')],kelime='Gündüz'),
  c('OH',(765,1420,.92),(790,1420,1.12),[E('NH','yatak','yatak',-40,260,'yatak'),E('NH','yüklük','yukluk',80,-330,'dolaptan')],ozel='gece',alt='NH',kelime='Akşam')),
s('s06','Şu dolabın kapağını açalım. İçinde küçük bir banyo saklı. Adı, gusülhane.',
  c('CH',(765,1380,.80),(850,1360,.95),ozel='gece',alt='AH'),
  c('AH',(870,1370,1.15),P('AH','gus',1.55,-60,60),[E('AH','gusülhane','ibrik',-120,-330,'gusülhane.')],kelime='İçinde')),
s('s07','Zengin evlerde, bir de dönen dolap var. Yemek bir odadan konuyor, öbür odadan alınıyor. Kimse kimseyi görmüyor.',
  c('LH',(765,1360,.76),P('LH','dolap',1.05,0,40),[['dönme dolap (kesit)',*N('LH','dolap'),-20,330,1.4,99,'n']],boya=.9),
  c('LH',P('LH','dolap',1.05,0,40),P('LH','dolap',1.2,0,30),[E('LH','harem','kadin',-40,-300,.3),E('LH','selamlık','erkek',60,-330,'öbür')],kelime='Yemek')),
s('s08','Yamaçtaki evler, birbirinin manzarasını kapatmıyor. Sence bugünkü evlerimizde en çok hangisi eksik?',
  c('UH',P('UH','yamac',1.55,-150,60),P('UH','yamac',1.35,60,120)),
  c('KH',(765,1310,.98),(765,1330,.78),kelime='Sence'))]
json.dump({'yer':YER,'sahne':S},open(f'{D}/bolum.json','w'),ensure_ascii=False,indent=1)
