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
YER='UR · IRAK'
S=[
s('s01','Burası bugünkü Ur, Irak. Çölün ortasında, dev bir tuğla yığını. Oysa bir zamanlar, bu şehrin limanı vardı.',
  c('VU',TAM,TAM,anim=ANIM('VU'),yil=[2026,2026,0,0]),
  c('GU',TAM,P('GU','zig',1.25,0,120),kelime='Oysa',yil=[2026,2026,0,0])),
s('s02','Zamanı 4 bin yıl geri saralım. Nehir geri geliyor, çöl yeşeriyor. Burası, Sümerlerin büyük liman şehri.',
  c('GU',(765,1330,.78),(765,1310,.80),ozel='yuksel',alt='UU',mer=N('UU','mer'),b0=.2,sur=3.2,yil=[2026,-2000,.2,3.1]),
  c('UU',(700,1290,.90),P('UU','liman',1.35,230,60),[E('UU','liman','liman',120,300,.4)],kelime='Burası,')),
s('s03','Bu dev yapının adı, ziggurat. Kral Ur-Nammu başlattı, oğlu Şulgi bitirdi. Ay tanrısı Nanna için.',
  c('ZU',(765,1330,.74),(765,1290,.92),[E('ZU','ziggurat','teras',-60,-330,'ziggurat')],boya=1.0),
  c('ZU',(765,1290,.92),P('ZU','kapi',1.3,-40,20),kelime='Kral')),
s('s04','İçi kerpiç, dışı pişmiş tuğla. Tuğlaların arasında, harç yerine zift var. Ön yüzde 3 merdiven yükseliyor. Her biri yaklaşık 100 basamak.',
  c('BU',(765,1330,.80),(800,1330,.95),[E('BU','pişmiş tuğla','tugla',-120,-330,.9),['kerpiç',N('BU','cekirdek')[0]+62,N('BU','cekirdek')[1]-10,40,-470,.4,99,'n']],boya=.8),
  c('BU',P('BU','zift',1.6,0,40),P('BU','zift',2.1,0,0),[['siyah çizgiler: zift',*N('BU','zift'),-40,300,.3,99,'n']],kelime='Tuğlaların',sert=1),
  c('ZU',(765,1310,.80),(765,1310,.92),[E('ZU','1','sol',-60,240,.3),E('ZU','2','orta',90,250,.6),E('ZU','3','sag',60,-250,.9)],kelime='Ön'),
  c('ZU',P('ZU','orta',1.3,0,-40),P('ZU','kapi',1.5,20,120),[['yaklaşık 100 basamak',*N('ZU','orta'),-180,300,.4,99,'n']],kelime='Her',sert=1)),
s('s05','En tepede bir tapınak vardı. Bugün ondan hiçbir iz yok.',
  c('ZU',P('ZU','tapinak',1.3,0,90),P('ZU','tapinak',1.7,0,60),[E('ZU','tapınak','tapinak',170,-200,.2)]),
  c('ZU',(765,1290,.95),(765,1310,.84),ozel='gece',alt='ZB',kelime='Bugün',yil=[-2000,2026,.3,1.7])),
s('s06','Şimdi, dar sokaklara girelim. Bir evin üstünü kaldıralım. Ortada bir avlu, çevresinde odalar. Gideri olan bir tuvaleti bile var.',
  c('SU',(765,1330,.76),(700,1330,1.05),boya=.7,yil=[-2000,-2000,0,0]),
  c('EU',(765,1300,.80),(765,1290,.86),ozel='kaldir',alt='KU',ids=[30],kelime='Bir'),
  c('KU',(765,1290,.90),P('KU','avlu',1.3,0,0),[E('KU','avlu','avlu',-60,-400,.2),E('KU','konuk odası','konuk',-150,-290,'çevresinde'),E('KU','mutfak','mutfak',60,-330,'odalar')],kelime='Ortada'),
  c('KU',P('KU','tuvalet',1.5,-60,0),P('KU','tuvalet',2.1,-40,0),[E('KU','tuvalet','tuvalet',60,-300,.3)],kelime='Gideri')),
s('s07','Evin altında ise, tuğla bir aile mezarı. Ölenler, evin zemininin altına gömülüyordu.',
  c('MU',(765,1100,.95),(765,1400,.95),[E('MU','tuğla mezar','mezar',-150,-330,'mezarı')],boya=.8),
  c('MU',P('MU','kisi',1.3,120,-160),P('MU','kisi',1.55,140,-60),kelime='Ölenler,')),
s('s08','Sonra Fırat, yatağını değiştirdi. Şehir yavaş yavaş boşaldı. Sence bir şehri ne bitirir, savaş mı, susuzluk mu?',
  c('UU',(765,1300,.86),(765,1310,.80),ozel='gece',alt='GU',yil=[-500,2026,.5,2.2]),
  c('GU',(765,1310,.80),TAM,kelime='Sence',yil=[2026,2026,0,0]))]
json.dump({'yer':YER,'sahne':S},open(f'{D}/bolum.json','w'),ensure_ascii=False,indent=1)
