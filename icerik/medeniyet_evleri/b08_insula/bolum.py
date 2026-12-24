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
YER='OSTIA · İTALYA';TAM=(765,1360,.708);ATES=[(N('F9','ates')[0]+a,N('F9','ates')[1]+b,q) for a,b,q in((0,0,150),(-30,30,90),(35,-20,110),(0,-90,120))]
S=[
s('s01',"Burası bugünkü Ostia, Roma'nın eski limanı. Tuğla duvarlar, çatısız odalar, yarım kalmış katlar. Hadi, zamanı geri saralım.",
  c('V9',TAM,TAM,anim=ANIM('V9'),yil=[2026,2026,0,0]),
  c('R9',P('R9','mer',1.02,-60,-160),P('R9','mer',1.35,-120,-160),kelime='Tuğla',yil=[2026,2026,0,0]),
  c('R9',P('R9','mer',1.35,-120,-160),(765,1330,.80),kelime='Hadi',sert=1,yil=[2026,1990,.5,1.2])),
s('s02','Duvarlar yeniden yükseliyor. Yaklaşık 1.870 yıl önce.',
  c('R9',(765,1330,.80),(765,1300,.74),ozel='yuksel',alt='D9',mer=N('D9','mer'),b0=.2,sur=2.6,yil=[1990,150,.2,2.6]),
  c('U9',(700,1500,.95),(765,1330,.74),kelime='Yaklaşık',yil=[150,150,0,0])),
s('s03',"Karşında bir Roma apartmanı. Adı, insula. Tuğladan örülmüş, tam 4 katlı. İmparator Augustus, Roma'da yüksekliği yaklaşık 20 metreyle sınırlamıştı.",
  c('D9',(765,1330,.74),(765,1180,.88),[E('D9','insula','ust',-40,-190,'insula')]),
  c('D9',(765,1180,.88),(765,1120,.95),[E('D9','1','d2',330,-60,.1),E('D9','2','k1s',250,-20,.35),E('D9','3','k2',560,-10,.6),E('D9','4','k3s',190,0,.85)],kelime='Tuğladan',sert=1),
  c('D9',(765,1120,.95),(765,1200,.80),[E('D9','sınır: yaklaşık 20 m','t20',-330,-90,.9)],kelime='İmparator',sert=1,olcu=[[*N('D9','t0'),*N('D9','t20'),.3,0]])),
s('s04','Şimdi ön duvarı kaldıralım. Zemin katta dükkânlar var. Sıcak yemek, ekmek, şarap.',
  c('D9',(765,1200,.80),(765,1130,.90),ozel='kaldir',alt='K9',ids=[30,31,32,33,34]),
  c('K9',P('K9','orta',.92,0,120),P('K9','mer1',1.35,-60,190),kelime='Zemin',sert=1),
  c('S9',(800,1400,.80),(760,1420,.96),[E('S9','sıcak yemek','dolia',60,-230,.15),E('S9','fırın','firin',70,-250,'ekmek')],kelime='Sıcak',boya=.7)),
s('s05','Üstünde en iyi daireler. Geniş odalar, büyük pencereler, sokağa bakan balkon.',
  c('B9',(765,1420,.74),P('B9','k1',1.05,0,20),[E('B9','en iyi daire','k1',-40,-330,.3)],boya=.8),
  c('D9',P('D9','pen',1.25,60,60),P('D9','balkon',1.5,0,20),[E('D9','balkon','balkon',60,260,'balkon')],kelime='büyük')),
s('s06','Yukarı çıktıkça odalar küçülüyor, kira ucuzluyor. Çoğu dairede akan su yok. Suyu, merdivenlerden taşıyorsun.',
  c('M9',(765,1500,.95),(765,1000,.95)),
  c('O9',(765,1330,.74),P('O9','k3',1.15,20,40),[E('O9','en üst kat: dar oda','yatak',40,300,.3)],kelime='kira'),
  c('M9',P('M9','mer1',1.15,0,120),P('M9','mer2',1.3,0,-40),[E('M9','su testisi','mer2',-250,-260,'taşıyorsun')],kelime='Suyu')),
s('s07','En büyük korku, yangın. Küçük ocaklar, ahşap döşemeler. Kurala göre, her evde su bulunması gerekiyordu.',
  c('K9',(765,1200,.80),(765,1130,.86),ozel='gece',alt='F9'),
  c('F9',(765,1130,.86),P('F9','ates',1.4,-120,30),ates=ATES,duman=[tuple(N('F9','catiates'))],kelime='Küçük',sert=1),
  c('O9',P('O9','man',1.0,150,0),P('O9','man',1.35,80,20),[E('O9','ocak','man',-20,300,.1,1.6),E('O9','su küpü','kup',-120,-260,'su')],kelime='Kurala')),
s('s08',"Dördüncü yüzyılın listelerinde, yalnız Roma şehrinde 44 binden fazla insula yazıyor. Peki sence, sen hangi katta otururdun?",
  c('U9',P('U9','ev',1.1,0,-60),TAM),
  c('K9',(765,1200,.80),(765,1130,.90),[E('K9','en üst: ucuz, dar','k3',60,-60,.4),E('K9','alt kat: geniş, pahalı','k1',60,60,.9)],kelime='Peki',yil=None))]
for q in S:
    for w in q['cekim']:
        if w.get('yil','x') is None:w.pop('yil')
json.dump({'yer':YER,'sahne':S},open(f'{D}/bolum.json','w'),ensure_ascii=False,indent=1)
