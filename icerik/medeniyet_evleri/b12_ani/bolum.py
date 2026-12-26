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
YER='ANİ · KARS'
k0,k1=(264.5, 714.8),(226.2, 1721.6)   # kubbe hizasında ölçü çizgisi
S=[
s('s01','Burası bugünkü Ani, Kars. Rüzgârın dolaştığı, bomboş bir ova. Ama tam burada, koca bir başkent vardı.',
  c('VA',TAM,TAM,anim=ANIM('VA'),yil=[2026,2026,0,0]),
  c('GA',TAM,P('GA','kat',1.05,130,80),kelime='Ama',yil=[2026,2026,0,0])),
s('s02','Zamanı bin yıl geri saralım. Surlar yükseliyor, sokaklar doluyor. Ermeni Bagratlı krallarının başkentindeyiz.',
  c('GA',(765,1330,.76),(765,1300,.80),ozel='yuksel',alt='UA',mer=N('UA','mer'),b0=.3,sur=3.6,yil=[2026,1040,.3,3.4]),
  c('UA',(765,1300,.80),P('UA','kat',1.45,60,90),kelime='Ermeni',yil=[1040,1040,0,0])),
s('s03','Şehrin iki yanı derin vadi. Açık kalan tek taraf, kuzey. Kral Sımbat oraya çift sıra sur ördürüyor.',
  c('UA',(765,1330,.72),(765,1330,.74),[['Arpaçay vadisi',150,1225,130,-190,.35,99,'n'],['Bostanlar vadisi',1365,1290,-120,-230,.9,99,'n']]),
  c('WA',(765,1330,.74),(765,1300,.98),[['dış sur',1150,1500,60,300,.5,99,'n'],E('WA','iç sur','kule',40,-260,1.1)],kelime='Kral',boya=1.0)),
s('s04',"Meydandaki büyük katedral, mimar Tırdat'ın eseri. Aynı usta, İstanbul'da Ayasofya'nın kubbesini de onardı.",
  c('CA',(765,1330,.74),(765,1260,.92),[E('CA','Ani Katedrali','kapi',150,330,'katedral')],boya=1.2),
  c('CA',P('CA','kubbe',1.05,0,120),P('CA','kubbe',1.65,0,0),[E('CA','kubbe','kubbe',-250,140,.5)],kelime='Aynı',sert=1)),
s('s05',"Kubbenin tepesi, yaklaşık 38 metre. İçeride sivri kemerler ve demet demet sütunlar var. Avrupa'nın gotik katedrallerinden, 100 yıldan fazla önce.",
  c('CA',(700,1200,.82),(700,1200,.86),[['yaklaşık 38 m',k0[0],(k0[1]+k1[1])/2,60,-330,.6,99,'n']],olcu=[[k0[0],k0[1],k1[0],k1[1],.2,0]]),
  c('IA',(765,1360,.72),(765,1250,.86),[E('IA','demet sütun','ayak',-20,250,'demet'),['sivri kemer',N('IA','kemer')[0],N('IA','kemer')[1]-95,290,90,'sivri',None,'n']],kelime='İçeride',boya=.9),
  c('IA',P('IA','apsis',1.2,0,0),P('IA','kubbe',1.55,0,40),kelime='Avrupa')),
s('s06',"Aşağıda Arpaçay akıyor. Üstünde tek kemerli bir köprü. İpek Yolu'nun kervanları, bu şehirden geçiyor.",
  c('KA',(765,1500,.80),(765,1330,.76),boya=.9),
  c('KA',P('KA','kemer',.98,0,60),P('KA','kemer',1.12,0,20),[E('KA','taş köprü','kemer',-30,330,.3)],kelime='Üstünde',sert=1),
  c('KA',P('KA','kervan',1.5,-130,0),P('KA','kervan',1.6,130,0),kelime='İpek',sert=1)),
s('s07','1319’da büyük bir deprem oldu. Kubbe çöktü. Şehir yavaş yavaş boşaldı.',
  c('CA',(765,1240,.82),(765,1220,.92),ozel='yikil',alt='CB',gr=[[40],[41]],yil=[1319,1319,0,0]),
  c('UA',(765,1330,.80),TAM,ozel='gece',alt='GA',kelime='Şehir',yil=[1319,2026,.4,1.8])),
s('s08','Bugün katedral hâlâ ayakta, ama kubbesi yok. Peki sence, o kubbe yeniden yapılmalı mı?',
  c('RA',(765,1330,.76),(765,1240,.90),[E('RA','kubbenin yeri','kubbe',-60,-190,'kubbesi')],yil=[2026,2026,0,0]),
  c('RA',(765,1180,1.05),(765,1280,.80),kelime='Peki',sert=1))]
json.dump({'yer':YER,'sahne':S},open(f'{D}/bolum.json','w'),ensure_ascii=False,indent=1)
