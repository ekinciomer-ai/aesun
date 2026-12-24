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
YER='ZEUGMA · GAZİANTEP';TAM=(765,1360,.708)
ATES=[(N('FZ',k)[0]+dx*r*.45,N('FZ',k)[1]+dy*r*.35,int(r*q)) for k,r in(('e1',190),('e2',200),('e3',160),('e4',150),('e5',170),('e6',150),('e7',130)) for dx,dy,q in((0,0,1.4),(-1,.2,.9),(.9,-.1,.8),(.2,.5,.7))]
S=[
s('s01',"Burası bugünkü Zeugma, Gaziantep. Fırat'ın üstünde bir baraj gölü. Antik kentin bir bölümü, bu suyun altında. Hadi, zamanı geri saralım.",
  c('VZ',TAM,TAM,anim=ANIM('VZ'),yil=[2026,2026,0,0]),
  c('VZ',P('VZ','cati',1.25,-60,60),(700,1500,.85),[E('VZ','kentin bir bölümü burada','su2',120,150,'altında')],kelime='Antik',yil=[2026,2026,0,0]),
  c('VZ',(700,1500,.85),(765,1400,.75),kelime='Hadi',sert=1,yil=[2026,2000,.5,.8])),
s('s02','2000 yılı. Baraj doluyor, su her gün yaklaşık 10 santim yükseliyor. Arkeologlar, mozaikleri kurtarmak için suyla yarışıyor.',
  c('VZ',(765,1400,.75),(765,1330,.80),ozel='gece',alt='TZ',yil=[2000,2000,0,0]),
  c('TZ',(765,1330,.80),P('TZ','kaz',1.35,0,40),[E('TZ','günde yaklaşık 10 cm','kaz2',60,330,'10')],kelime='su',sert=1,yil=[2000,2000,0,0]),
  c('QZ',(765,1330,.74),P('QZ','mozk',1.15,0,60),[E('QZ','mozaik silindirle sarılıyor','rulo',90,330,'mozaikleri')],kelime='Arkeologlar',boya=.8)),
s('s03','Daha da geriye gidelim. Su çekiliyor, şehir yamaçta yeniden kuruluyor. Yaklaşık 1.800 yıl önce.',
  c('TZ',(765,1360,.80),(765,1330,.74),ozel='yuksel',alt='UZ',mer=N('UZ','mer'),b0=.8,sur=3.2,yil=[2000,220,.8,3.2]),
  c('UZ',(765,1330,.74),P('UZ','kop',1.05,0,-120),kelime='Yaklaşık',sert=1,yil=[220,220,0,0])),
s('s04','Zeugma, köprü ya da geçit demek. Çünkü Fırat, burada dubalı bir köprüyle geçiliyordu.',
  c('PZ',(765,1330,.74),(740,1480,.90),boya=.9),
  c('PZ',(740,1480,.90),P('PZ','duba',1.35,-60,0),[E('PZ','dubalı köprü','duba',-330,250,'dubalı')],kelime='Çünkü',sert=1)),
s('s05','Yamaçta zengin villalar. Ortada güneşli bir avlu, çevresinde sütunlar, sığ bir havuz.',
  c('DZ',(765,1360,.72),P('DZ','mer',.95,-40,120),boya=.8),
  c('DZ',P('DZ','mer',.95,-40,120),P('DZ','mozk',1.45,0,20),[E('DZ','sütunlu avlu','sutun',40,-260,'sütunlar'),E('DZ','sığ havuz','havuz',40,270,'sığ')],kelime='Ortada',sert=1)),
s('s06',"Ve yerde bir deniz. Binlerce küçük taş, deniz tanrısı Poseidon'u çiziyor.",
  c('MZ',(765,1330,.74),P('MZ','tas',1.5,40,0),kelime=None),
  c('MZ',P('MZ','tas',1.5,40,0),P('MZ','yuz',1.35,60,60),[E('MZ','Poseidon','yuz',-60,520,'Poseidon')],kelime='Binlerce',sert=1)),
s('s07','Sonra 253 civarı. Sasaniler şehri yağmaladı, evler yandı. Villalar harabeye döndü.',
  c('UZ',(765,1300,.80),(765,1250,.90),ozel='gece',alt='FZ',yil=[253,253,0,0]),
  c('FZ',P('FZ','e1',1.2,120,-40),P('FZ','e4',1.05,-60,0),ates=ATES,duman=[tuple(N('FZ',k)) for k in('e1','e2','e3','e5','e7')],kelime='evler',sert=1,yil=[253,253,0,0])),
s('s08',"Kurtarılan mozaikler, bugün Gaziantep'te müzede. Peki sence, bu suyun altında daha neler var?",
  c('HZ',(765,1250,.74),P('HZ','moz',1.05,0,90),boya=.7),
  c('VZ',P('VZ','su',.95,0,-60),P('VZ','su2',1.3,100,60),kelime='Peki'))]
for q in S:
    for w in q['cekim']:
        if w.get('kelime','x') is None:w.pop('kelime')
json.dump({'yer':YER,'sahne':S},open(f'{D}/bolum.json','w'),ensure_ascii=False,indent=1)
