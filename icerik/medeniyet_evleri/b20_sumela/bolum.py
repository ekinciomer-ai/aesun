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
YER='SÜMELA · TRABZON'
def L_(g,a,b_,n=9):(xa,ya),(xb,yb)=N(g,a),N(g,b_);return [[xa+(xb-xa)*i/(n-1),ya+(yb-ya)*i/(n-1)] for i in range(n)]
YAN=[[*N('KB',k),r] for k,r in(('a1',300),('a2',260),('a3',320),('a4',220),('a5',280))]
DUM=[[N('KB','cati')[0]+q*95,N('KB','cati')[1]-30-q%2*40] for q in range(-4,5)]
S=[
s('s01','Burası bugünkü Sümela, Trabzon. Dik bir kayalıkta, taştan bir cephe. Vadiden 300 metre yukarıda. Peki, içinde ne saklı?',
  c('VS',TAM,TAM,anim=ANIM('VS'),yil=[2026,2026,0,0]),
  c('HS',(765,1330,.74),(765,1330,.78),[['yaklaşık 300 metre',N('HS','v1')[0],(N('HS','v0')[1]+N('HS','v1')[1])/2,-250,-60,.5,99,'n']],kelime='Vadiden',sert=1,olcu=[[N('HS','v1')[0],N('HS','v0')[1],N('HS','v1')[0],N('HS','v1')[1],.1,0]]),
  c('GS',P('GS','cep',1.15,-40,60),P('GS','cep',1.4,-20,40),kelime='Peki,',sert=1)),
s('s02','Zamanı 150 yıl geri saralım. Cephede ahşap balkonlar, üstünde kocaman bir çatı. Tam 72 oda. Keşişler ve misafirler burada kalıyordu.',
  c('GS',P('GS','cep',1.0,-60,40),P('GS','cep',1.12,-50,40),ozel='yuksel',alt='US',mer=N('US','mer'),b0=.2,sur=2.2,yil=[2026,1876,.2,2.1]),
  c('US',P('US','cep',1.3,-20,40),P('US','cep',1.55,20,10),[E('US','ahşap balkonlar','balkon',-60,330,.3),E('US','çatı','cepu',-120,-200,'çatı.')],kelime='Cephede'),
  c('KB',(765,1240,.84),(765,1240,.92),[['72 oda',N('KB','a4')[0]+60,N('KB','a4')[1]-10,240,330,.2,99,'n']],kelime='Tam',sert=1),
  c('KB',P('KB','a2',1.35,-60,20),P('KB','a2',1.55,20,20),kelime='Keşişler',sert=1)),
s('s03','Şimdi bu cepheyi kaldıralım. Arkasında, gizli bir avlu var. Her şeyin kalbi ise, şu mağara. Ağzına duvar örülmüş, içi kilise olmuş.',
  c('KB',(765,1240,.86),(765,1230,.92),ozel='kaldir',alt='KC',ids=[30,31,32,33]),
  c('KC',(765,1220,1.0),P('KC','avlu',1.45,0,40),[E('KC','avlu','avlu',60,300,.35)],kelime='Arkasında,',sert=1),
  c('KC',P('KC','kilise',1.6,60,60),P('KC','kilise',2.0,30,30),[E('KC','mağara kilise','kilise',60,-250,'mağara.')],kelime='Her',sert=1),
  c('RD',(765,1330,.76),(700,1300,.86),kelime='Ağzına',sert=1)),
s('s04','Yaklaşalım. Duvarlar, içten ve dıştan resimlerle kaplı.',
  c('RD',(700,1300,.86),P('RD','apsis',1.3,20,-20)),
  c('RD',P('RD','apsis',1.7,-40,-190),P('RD','apsis',1.8,120,-200),kelime='içten',sert=1)),
s('s05','Su da, kayaya yaslanan kemerlerle geliyordu. Eski fotoğraflarda, on kadar göz sayılıyor.',
  c('AQ',(765,1330,.76),(700,1330,.90),[E('AQ','su kanalı','su',160,-240,.5)]),
  c('AQ',P('AQ','goz',1.15,60,40),P('AQ','orta',1.4,60,20),[E('AQ','su kemeri','goz',120,-300,.3)],kelime='Eski',sert=1)),
s('s06','1923\'te, manastır boşaldı. Sonra bir yangın çıktı. Ahşap ne varsa, yok oldu.',
  c('AM',(740,1400,.95),P('AM','kuyruk',1.35,120,-120),yil=[1923,1923,0,0]),
  c('KB',(765,1230,.92),(765,1230,.96),kelime='Sonra',sert=1,ozel='gece',alt='KF',ates=YAN,duman=DUM),
  c('KF',(765,1230,.96),(765,1230,1.0),ozel='gece',alt='KY',kelime='Ahşap',sert=1,ates=YAN,duman=DUM,sonme=2.0)),
s('s07','Son onarımda, yamaçtan 4.000 ton kaya temizlendi. Sence, burada bir gece kalabilir miydin?',
  c('RS',P('RS','ag',1.0,0,160),P('RS','ag',1.35,-20,60),[E('RS','çelik ağ','ag',150,-260,.5)]),
  c('US',P('US','cep',.95,-40,40),P('US','cep',1.35,-20,30),ozel='gece',alt='FG',kelime='Sence,',sert=1))]
json.dump({'yer':YER,'sahne':S},open(f'{D}/bolum.json','w'),ensure_ascii=False,indent=1)
