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
YER='BERGAMA AKROPOLÜ · İZMİR';TAM=(765,1360,.708);MO=-170
ORT=lambda a,b:[(p+q)/2 for p,q in zip(N('D7',a),N('D7',b))]
S=[
s('s01',"Burası bugünkü Bergama Akropolü, İzmir. Şu boş terasta, yalnızca basamaklı bir temel kalmış. Çünkü üstündeki sunak, bugün Berlin'de. Hadi, zamanı geri saralım.",
  c('V7',TAM,TAM,anim=ANIM('V7'),yil=[2026,2026,0,0]),
  c('R7',(765,1330,.74),(765,1340,.86),[E('R7','sunağın temeli','orta',-230,-190,'basamaklı')],kelime='yalnızca',yil=[2026,2026,0,0]),
  c('R7',(765,1340,.86),(765,1340,.92),kelime='Hadi',sert=1,yil=[2026,2020,.5,.8])),
s('s02','1878. Alman mühendis Carl Humann burada kazıya başladı. Bulunan kabartmalar, Osmanlı ile yapılan anlaşmayla Berlin\'e taşındı.',
  c('R7',(765,1340,.92),(765,1340,.84),ozel='gece',alt='B7',yil=[2020,1878,.1,1.3]),
  c('B7',(560,1840,1.15),(980,1790,1.22),[['kabartma levhaları',780,1840,120,-230,.35,None,'n']],kelime='Bulunan',yil=[1878,1878,0,0])),
s('s03','Daha da geriye gidelim. Sütunlar yeniden yükseliyor. Yaklaşık 2.200 yıl önce.',
  c('B7',(765,1400,.80),(765,1380,.76),ozel='yuksel',alt='D7',mer=N('D7','mer'),b0=.5,sur=3.2,yil=[1878,MO,.5,3.2]),
  c('U7',TAM,(840,1400,.84),kelime='Yaklaşık',yil=[MO,MO,0,0])),
s('s04','İşte Bergama Sunağı. Eni yaklaşık 36 metre. Merdiveni ise neredeyse 20 metre genişliğinde.',
  c('D7',TAM,TAM,anim=ANIM('D7')),
  c('D7',(765,1400,.74),(765,1420,.80),[E('D7','eni yaklaşık 36 m','orta',0,250,.35)],kelime='Eni',cizgi=[[N('D7','sol0'),ORT('sol0','sag0'),N('D7','sag0')],.1,0]),
  c('D7',(765,1420,.80),P('D7','merdiven',1.05,0,60),[E('D7','merdiven yaklaşık 20 m','merdiven',40,-260,'20')],kelime='Merdiveni',cizgi=[[N('D7','msol'),ORT('msol','msag'),N('D7','msag')],.3,0])),
s('s05','Yaklaşalım. Duvarını dolanan 113 metrelik kabartmada, tanrılar devlerle savaşıyor.',
  c('K7',(765,1330,.74),P('K7','tanri2',1.0,0,40),boya=1.1),
  c('K7',P('K7','tanri2',1.0,0,40),P('K7','dev',1.16,-20,150),[E('K7','tanrılar','tanri',60,-330,'tanrılar'),E('K7','devler','dev',60,330,'devlerle')],kelime='tanrılar',sert=1)),
s('s06','Yamaca ise dev bir tiyatro yaslanmış. 78 sıra, yaklaşık 10.000 kişi. Antik dünyanın en dik tiyatrolarından biri.',
  c('S7',TAM,(765,1290,.86),[E('S7','78 sıra','sira',-60,-330,'78'),E('S7','yaklaşık 10.000 kişi','orta',-120,300,'10.000')]),
  c('S7',P('S7','alt',1.15,40,-60),P('S7','sira',1.1,-60,60),kelime='Antik')),
s('s07',"Yukarıda Athena Tapınağı var. Ünlü kütüphane de büyük ihtimalle onun hemen yanındaydı. İçinde 200.000 rulo olduğu anlatılıyor.",
  c('A7',(765,1330,.72),(765,1330,.82),[E('A7','Athena Tapınağı','cati',120,-260,'Athena')]),
  c('A7',(765,1330,.82),P('A7','kut',1.02,60,150),[E('A7','kütüphane: tahminî yer','kut',60,-200,'kütüphane',None,'x')],kelime='Ünlü',sert=1),
  c('A7',P('A7','kut',1.02,60,150),P('A7','kut',1.15,120,190),kelime='İçinde',sert=1)),
s('s08',"Peki sence bu sunak müzede mi kalmalı, yoksa Bergama'ya mı dönmeli?",
  c('D7',(765,1390,.86),(765,1380,.76)),
  c('D7',(765,1380,.76),(765,1360,.72),kelime='yoksa',sert=1,ozel='gece',alt='R7',yil=[MO,2026,.4,1.7]))]
json.dump({'yer':YER,'sahne':S},open(f'{D}/bolum.json','w'),ensure_ascii=False,indent=1)
