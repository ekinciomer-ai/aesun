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
YER='SİDE · ANTALYA'
def L_(g,a,b_,n=9):(xa,ya),(xb,yb)=N(g,a),N(g,b_);return [[xa+(xb-xa)*i/(n-1),ya+(yb-ya)*i/(n-1)] for i in range(n)]
S=[
s('s01','Burası bugünkü Side, Antalya. Denizin hemen kıyısında, beş sütun. Yan yana duruyorlar, üstlerinde kırık bir alınlık. Peki gerisi nerede?',
  c('VS',TAM,TAM,anim=ANIM('VS'),yil=[2026,2026,0,0]),
  c('BS',(765,1400,.74),P('BS','orta',.98,-60,40),kelime='beş',sert=1),
  c('BS',P('BS','alin',1.35,-10,120),P('BS','alin',1.5,0,90),[E('BS','kırık alınlık','alin',90,-190,.25)],kelime='üstlerinde',sert=1),
  c('GS',P('GS','bes',1.35,-40,60),P('GS','bes',1.10,-40,40),kelime='Peki',sert=1)),
s('s02','Zamanı 1.900 yıl geri saralım. Burası, Apollon Tapınağı. Önünde 6, yanında 11 sütun. Her biri, 9 metreye yakın.',
  c('GS',P('GS','bes',1.10,-40,40),(790,1320,.80),ozel='yuksel',alt='US',mer=N('US','mer'),b0=.2,sur=2.2,yil=[2026,150,.2,2.1]),
  c('US',(760,1290,.92),P('US','apo',1.45,40,120),[E('US','Apollon Tapınağı','cati',-60,-190,.35)],kelime='Burası,'),
  c('TS',(740,1250,.84),(760,1300,.94),[E('TS','önde 6 sütun','on',90,300,.25),E('TS','yanda 11 sütun','yan',-150,330,'11')],kelime='Önünde',cizgi=[L_('TS','f0','f1'),.1,0]),
  c('AS',(700,1330,.84),(640,1290,1.0),[['yaklaşık 9 metre',*[(p+q)/2 for p,q in zip(N('AS','k0'),N('AS','k1'))],-150,-20,.55,99,'n']],kelime='Her',sert=1,olcu=[[*N('AS','k0'),*N('AS','k1'),.25,-26]])),
s('s03',"Hemen yanında, daha büyük bir tapınak var. O da Athena'nın. İkisi de, limanın kenarında. Bayram alayı, buraya kadar yürüyordu.",
  c('US',P('US','apo',1.45,40,120),P('US','ath',1.5,0,110),[E('US','Athena Tapınağı','ath',-40,-200,.4)]),
  c('US',(860,1330,1.0),(940,1420,.84),[E('US','liman','liman',-60,-170,'limanın')],kelime='İkisi',sert=1),
  c('AS',(900,1560,1.12),P('AS','alay',1.2,-20,-60),[E('AS','bayram alayı','alay',-190,-260,.35)],kelime='Bayram',sert=1)),
s('s04','Şimdi yukarıya bakalım. Saçağın altında, sıra sıra Medusa başları. İşte bu başlar, araştırmacıları ikiye böldü. Bazıları, asıl Athena Tapınağı bu diyor.',
  c('AS',(640,1330,1.0),P('AS','kose',1.7,20,90)),
  c('MS',(765,1300,.78),(780,1180,.96),kelime='Saçağın',sert=1),
  c('MS',P('MS','m0',1.55,60,60),P('MS','m0',1.9,20,40),[['Medusa',N('MS','m0')[0]+95,N('MS','m0')[1]+75,120,230,.3,99,'n']],kelime='İşte',sert=1),
  c('TS',(760,1290,.90),(740,1240,.84),[E('TS','Apollon mu, Athena mı?','cati',-20,-250,.5,None,'x')],kelime='Bazıları,',sert=1)),
s('s05','Çatıyı kaldıralım. Ortada tek bir oda. İçinde, tanrının heykeli. Törenler ise dışarıda, sunağın önünde.',
  c('TS',(740,1250,.86),(740,1250,.92),ozel='kaldir',alt='TR',ids=[30,31]),
  c('TR',(740,1250,.92),P('TR','oda',1.5,0,20),[['kutsal oda',(N('TR','oda')[0]+N('TR','heykel')[0])/2+30,(N('TR','oda')[1]+N('TR','heykel')[1])/2+10,230,250,.25,99,'n']],kelime='Ortada',sert=1),
  c('TR',P('TR','heykel',1.7,60,60),P('TR','heykel',2.1,30,40),[E('TR','tanrı heykeli','heykel',-40,-220,.2)],kelime='İçinde,',sert=1),
  c('AS',P('AS','sunak',1.5,0,-60),P('AS','sunak',1.7,0,-30),[E('AS','sunak','sunak',-170,-230,.6)],kelime='Törenler',sert=1)),
s('s06','Yüzyıllar sonra, buraya büyük bir kilise yapıldı. Tapınak yıkıldı, taşları dağıldı.',
  c('CT',(765,1330,.80),(740,1320,.84),[E('CE','kilise','kilise',60,-200,1.9)],ozel='kur',adim=[['CT','CE',[[60],[61,62]],.7,.35]]),
  c('CE',(780,1330,.86),(800,1330,.98),ozel='yikil',alt='CS',gr=[[30],[31],[46],[41],[42]],kelime='Tapınak')),
s('s07',"Bu beş sütun, 1980'lerde yeniden ayağa kaldırıldı. Sence, kalanı da tamamlanmalı mı?",
  c('BS',(765,1380,.80),P('BS','orta',.98,-40,60),[E('BS',"yeniden dikildi",'orta',-20,470,"1980")]),
  c('GS',P('GS','bes',1.3,-40,60),(765,1330,.80),kelime='Sence,',sert=1,ozel='yuksel',alt='US',mer=N('US','mer'),b0=.5,sur=1.5))]
json.dump({'yer':YER,'sahne':S},open(f'{D}/bolum.json','w'),ensure_ascii=False,indent=1)
