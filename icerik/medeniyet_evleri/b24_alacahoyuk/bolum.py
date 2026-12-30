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
YER='ALACAHÖYÜK · ÇORUM'
S=[
s('s01','Burası bugünkü Alacahöyük, Çorum. Kapıda, iki taş sfenks bekliyor. Hitit Güneşi dediğimiz kurs, işte bu toprağın altından çıktı. Ama onu, Hititler yapmadı. Peki, kim yaptı?',
  c('VS',TAM,TAM,anim=ANIM('VS'),yil=[2026,2026,0,0]),
  c('SB',(765,1500,.95),P('SB','sf1',1.7,60,60),[E('SB','sfenks','sf1',150,-280,.5)],kelime='Kapıda,',sert=1),
  c('KZ',(765,1300,.80),P('KZ','kurs',1.05,0,30),[E('KZ','“Hitit Güneşi”','ust',0,-190,.25)],kelime='Hitit',sert=1),
  c('KZ',P('KZ','kurs',1.05,0,30),P('KZ','kurs',1.7,0,0),kelime='Ama')),
s('s02','Zamanı 3.300 yıl geri saralım. Hititler, bu kapıdan geçiyor. Duvarda, kral ile kraliçe bir boğaya dua ediyor.',
  c('GS',(765,1330,.80),(765,1310,.84),ozel='yuksel',alt='US',mer=N('US','mer'),b0=.2,sur=2.1,yil=[2026,-1300,.2,2.0]),
  c('SH',(765,1400,.76),(765,1420,.90),kelime='Hititler,',sert=1),
  c('OR',P('OR','orta',.95,0,-20),P('OR','orta',1.05,0,-10),[E('OR','kral','kral',-60,-300,'kral'),E('OR','kraliçe','kra',60,-390,'kraliçe'),E('OR','boğa','boga',-20,-300,'boğaya')],kelime='Duvarda,',sert=1)),
s('s03','Ama biz, bin yıl daha geriye gidelim. Hititler henüz yok. Burada, Hattiler yaşıyor. Bugün, önemli biri gömülüyor.',
  c('US',(765,1330,.84),(765,1320,.82),ozel='gece',alt='GH',yil=[-1300,-2400,.3,1.9],sert=1),
  c('GH',P('GH','mzr',1.0,0,120),P('GH','mzr',2.1,0,10),kelime='Hititler',yil=[-2400,-2400,0,0])),
s('s04','Mezar, taş duvarlı geniş bir çukur. Ölü, dizleri karnına çekili yatıyor. Yanında, altın kaplar var. Ve tunçtan, güneş kursları.',
  c('MZ',(765,1250,.80),P('MZ','orta',.98,0,20),[E('MZ','taş duvar','duvar',60,330,'taş')],sert=1),
  c('MZ',P('MZ','olu',1.6,60,20),P('MZ','olu',2.1,40,0),kelime='Ölü,',sert=1),
  c('MZ',P('MZ','altin',1.8,-60,20),P('MZ','altin',2.1,0,0),[E('MZ','altın kaplar','altin',20,-300,.3)],kelime='Yanında,',sert=1),
  c('MZ',P('MZ','kurs',1.9,40,20),P('MZ','kurs',2.4,60,10),[E('MZ','güneş kursu','kurs',-60,-320,'güneş')],kelime='Ve',sert=1)),
s('s05','Sonra, üstü kalaslarla kapatılıyor. Kalaslar, kille sıvanıyor. En üste de, kurban edilen sığırların başları diziliyor.',
  c('MZ',P('MZ','orta',.98,0,20),P('MZ','orta',1.0,0,20),ozel='kur',adim=[['MZ','MK',[[40+i] for i in range(14)],.3,.10]],sert=1),
  c('MK',P('MK','orta',1.0,0,20),P('MK','orta',1.0,0,20),ozel='kur',adim=[['MK','ML',[[70],[71,72],[73,74],[75,76]],.15,.62]],kelime='Kalaslar,'),
  c('ML',P('ML','orta',1.0,0,20),P('ML','bas1',1.75,0,20),kelime='kurban')),
s('s06',"Bu mezarlar, 1935'te başlayan kazılarda bulundu. Kurs da, Ankara'nın simgesi oldu.",
  c('KA',(765,1260,.84),P('KA','kurs2',1.25,-40,40),yil=[1935,1935,0,0],sert=1),
  c('MU',(765,1330,.80),P('MU','kurs',1.15,0,80),kelime='Kurs',sert=1)),
s('s07','Yani Hitit Güneşi, Hititlerden yüzlerce yıl eski. Sence, adı değişmeli mi?',
  c('MU',P('MU','kurs',1.4,0,40),P('MU','kurs',2.2,0,0),sert=1),
  c('KZ',P('KZ','kurs',1.0,0,30),(765,1330,.80),kelime='Sence,',sert=1))]
json.dump({'yer':YER,'sahne':S},open(f'{D}/bolum.json','w'),ensure_ascii=False,indent=1)
