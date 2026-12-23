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
YER='HATTUŞA · ÇORUM';TAM=(765,1360,.708);MO=-1250
ATES=[(N('F8',k)[0]+dx*r*.45,N('F8',k)[1]+dy*r*.35,int(r*q)) for k,r in(('y1',190),('y2',220),('y3',180),('y4',150),('y5',210),('y6',160),('btap',250),('kale',230)) for dx,dy,q in((0,0,1.5),(-1,.2,.9),(.9,-.1,.8),(.2,.5,.7),(-.3,-.4,.8))]
S=[
s('s01','Burası bugünkü Hattuşa, Çorum. Tepelere yayılmış taş temeller, ve kapıda bekleyen iki aslan. Hadi, zamanı geri saralım.',
  c('V8',TAM,TAM,anim=ANIM('V8'),yil=[2026,2026,0,0]),
  c('R8',P('R8','mer',.95,0,-60),P('R8','mer',1.35,0,-130),kelime='ve',yil=[2026,2026,0,0]),
  c('R8',P('R8','mer',1.35,0,-130),P('R8','mer',1.42,0,-140),kelime='Hadi',sert=1,yil=[2026,2020,.5,.8])),
s('s02','1834. Fransız gezgin Charles Texier bu harabelere ulaştı. Kerpiç surlar çoktan erimiş, geriye taşlar kalmıştı.',
  c('R8',(765,1360,.80),(765,1380,.84),ozel='gece',alt='T8',yil=[2020,1834,.1,1.3]),
  c('T8',P('R8','duvar',1.15,-60,40),P('R8','aslansag',1.15,60,40),kelime='Kerpiç',yil=[1834,1834,0,0])),
s('s03','Daha da geriye gidelim. Surlar yeniden yükseliyor. Yaklaşık 3.250 yıl önce.',
  c('T8',(765,1380,.76),(765,1290,.73),ozel='yuksel',alt='D8',mer=N('D8','mer'),b0=.5,sur=3.0,yil=[1834,MO,.5,3.0]),
  c('U8',(700,1500,.90),TAM,kelime='Yaklaşık',yil=[MO,MO,0,0])),
s('s04','Burası, Hititlerin başkenti. Çevresinde 6 kilometreyi aşan bir sur. Her 20-25 metrede bir kule. İçeride, tahminen 40 bin kişi yaşıyor.',
  c('U8',TAM,(765,1330,.80),[E('U8','6 km’yi aşan sur','onsur',30,270,'6')]),
  c('W8',(765,1300,.74),(765,1240,.90),[E('W8','taş temel','alt',-40,250,.5),E('W8','kerpiç duvar','kule',150,330,1.1)],kelime='Her',boya=1.0),
  c('U8',P('U8','btap',1.0,-60,120),P('U8','kale',1.0,120,60),kelime='İçeride')),
s('s05','Güneybatıda Aslanlı Kapı. İki aslan, dev kapı taşlarının içinden oyulmuş. Şehre geleni, onlar karşılıyor.',
  c('D8',TAM,TAM,anim=ANIM('D8')),
  c('K8',(765,1330,.76),P('K8','aslansag',1.05,-60,130),[[ 'kapı taşı',N('K8','aslansag')[0]-150,N('K8','aslansag')[1]-560,-190,-60,'taşlarının',None,'n']],kelime='İki',boya=1.0),
  c('K8',P('K8','aslansag',1.05,-60,130),P('K8','aslansag',1.3,-40,60),kelime='Şehre',sert=1)),
s('s06','Aşağı şehirde, Büyük Tapınak. Ortada bir avlu, çevresinde sıra sıra depolar.',
  c('A8',(765,1330,.74),(765,1330,.88),[E('A8','avlu','avlu',40,-330,'avlu')]),
  c('A8',P('A8','kup',1.2,60,0),P('A8','depo',1.25,60,-40),[E('A8','depo küpleri','depo',60,250,'depolar')],kelime='çevresinde')),
s('s07',"Burada bulunan bir kil tablette, Mısır'la yapılan barış yazıyor. Bilinen en eski barış antlaşmalarından biri. Büyütülmüş kopyası, bugün Birleşmiş Milletler binasında.",
  c('P8',(765,1380,.72),P('P8','tab',1.0,0,0),boya=1.1),
  c('P8',P('P8','tab',1.0,0,0),P('P8','ust',1.35,60,120),[E('P8','çivi yazısı','tab',-40,330,.4)],kelime='Bilinen',sert=1),
  c('P8',P('P8','ust',1.35,60,120),P('P8','tab',.90,0,0),kelime='Büyütülmüş',sert=1)),
s('s08','Sonra halkın çoğu gitti, şehir yandı. Peki sence Hititler, bu dev şehri neden bıraktı?',
  c('F8',(600,1650,.95),(765,1400,.78),ates=ATES,duman=[tuple(N('F8',k)) for k in('y1','y2','y5','btap','kale')]),
  c('F8',(765,1400,.78),TAM,kelime='Peki',sert=1,ozel='gece',alt='V8',ates=ATES,sonme=1.6,yil=[-1200,2026,.5,1.9]))]
json.dump({'yer':YER,'sahne':S},open(f'{D}/bolum.json','w'),ensure_ascii=False,indent=1)
