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
YER='HARRAN · ŞANLIURFA'
S=[
s('s01','Burası bugünkü Harran, Şanlıurfa. Arı kovanına benzeyen evler, yan yana. Yazın, dışarısı 50 dereceye yaklaşıyor. İçerisi ise, 15 derece daha serin. Peki, bu nasıl oluyor?',
  c('VS',TAM,TAM,anim=ANIM('VS'),yil=[2026,2026,0,0]),
  c('GS',P('GS','sok',.95,0,-60),P('GS','ev',1.25,0,120),[E('GS','yaklaşık 50°C','sok',170,-120,'dışarısı',None,'x')],kelime='Yazın,',sert=1),
  c('RM',(765,1330,.76),P('RM','orta',1.05,0,0),[E('RM','15° daha serin','orta',0,-260,.3,None,'t')],kelime='İçerisi',sert=1),
  c('TP',(765,1360,.74),P('TP','delik',1.3,0,0),kelime='Peki,',sert=1)),
s('s02','Zamanı 200 yıl geri saralım. Burada ağaç çok az. Yani, çatı için kiriş yok. Ama eski şehrin yıkıntıları, tuğla dolu.',
  c('GS',(765,1330,.80),(765,1310,.84),ozel='yuksel',alt='US',mer=N('US','mer'),b0=.2,sur=1.9,yil=[2026,1826,.2,1.8]),
  c('US',P('US','ev2',1.1,60,60),P('US','ev',1.25,0,60),kelime='Burada'),
  c('TB',(765,1300,.80),P('TB','tug',1.25,-60,-60),[['eski tuğlalar',N('TB','tug')[0]+360,N('TB','tug')[1]+130,-130,260,'tuğla',99,'n']],kelime='Ama',sert=1)),
s('s03','Önce, kare duvarlar örülüyor. Sonra tuğlalar, halka halka içeri daralıyor. 30-40 sıra sonra, kubbe tamam. Üstü de, çamur ve samanla sıvanıyor.',
  c('W0',(765,1330,.80),(765,1320,.82),ozel='kur',adim=[['W0','W1',[[20]],.25,0]],sert=1),
  c('W1',(765,1320,.82),P('W2','hal',1.0,90,150),ozel='kur',adim=[['W1','W2',[[40+i] for i in range(13)],.1,.24]],kelime='Sonra'),
  c('W2',P('W2','hal',1.0,90,150),(765,1300,.88),ozel='gece',alt='W3',kelime='Üstü',etiket=[E('W3','çamur ve saman','siva',-60,-330,'çamur')])),
s('s04','Şimdi, evi ortadan keselim. Tepesi, 5 metre yüksekte. Sıcak hava yükseliyor, tepedeki delikten çıkıyor. Serin hava, aşağıda kalıyor.',
  c('E0',(765,1330,.76),(765,1330,.80),ozel='kaldir',alt='E1',ids=[30],sert=1),
  c('E1',(765,1330,.80),(765,1330,.80),[['5 metre',N('E1','delik')[0],(N('E1','delik')[1]+N('E1','dip')[1])/2,-190,60,.35,99,'n']],kelime='Tepesi,',olcu=[[*N('E1','delik'),*N('E1','dip'),.1,0]]),
  c('E1',(765,1330,.80),P('E1','sic',1.35,-60,0),ozel='gece',alt='E2',kelime='Sıcak'),
  c('E2',P('E2','ser',.95,0,-260),P('E2','hali',1.3,60,-300),kelime='Serin')),
s('s05','Her kubbe, bir oda. Odalar, içeriden kemerlerle bağlanıyor. Kubbe ne kadar çoksa, aile o kadar zengin.',
  c('E1',P('E1','hali',1.1,120,-300),P('E1','mut',1.1,-60,-300),sert=1),
  c('RM',P('RM','kemer',1.3,0,60),P('RM','kemer',2.1,0,60),[E('RM','kemer','kemer',150,-230,.4)],kelime='Odalar,',sert=1),
  c('ZN',P('ZN','orta',1.15,0,0),(765,1330,.80),[E('ZN',str(q+1),f'k{q}',0,-90,.15+.16*q) for q in range(9)],kelime='ne',sert=1)),
s('s06','Bugün bu evleri yapabilen, çok az usta kaldı. Sence, yazın böyle bir evde yaşanır mı?',
  c('UT',(765,1330,.82),P('UT','usta',1.35,20,90),sert=1),
  c('GS',P('GS','ev',1.3,0,40),(765,1330,.80),kelime='Sence,',sert=1))]
json.dump({'yer':YER,'sahne':S},open(f'{D}/bolum.json','w'),ensure_ascii=False,indent=1)
