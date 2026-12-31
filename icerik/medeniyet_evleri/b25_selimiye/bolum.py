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
YER='SELİMİYE · EDİRNE'
S=[
s('s01','Burası bugünkü Selimiye, Edirne. Dört ince minare, tek dev kubbe. Kubbenin genişliği, 31 metre. Peki, bu ağırlığı ne taşıyor?',
  c('VS',TAM,TAM,anim=ANIM('VS'),yil=[2026,2026,0,0]),
  c('GS',P('GS','kubbe',1.15,0,130),P('GS','kubbe',1.7,0,60),[E('GS','31 metre','kubbe',0,-170,.4)],kelime='Kubbenin',sert=1),
  c('GS',P('GS','kubbe',1.7,0,60),P('GS','kubbe',2.3,0,20),kelime='Peki,')),
s('s02','Zamanı 450 yıl geri saralım. Tahtta, İkinci Selim var. Mimarı ise, yaşlı Sinan.',
  c('GS',(765,1330,.80),(765,1310,.84),ozel='yuksel',alt='US',mer=N('US','mer'),b0=.2,sur=1.9,yil=[2026,1574,.2,1.8]),
  c('US',(765,1310,.84),P('US','kubbe',1.2,0,200),kelime='Tahtta,'),
  c('SN',P('SN','sinan',.95,60,120),P('SN','sinan',1.7,40,40),[['Mimar Sinan',N('SN','sinan')[0],N('SN','sinan')[1]+190,-250,150,.4,99,'n']],kelime='Mimarı',sert=1)),
s('s03','Önce, 8 dev ayak yükseliyor. Sonra, onları kemerler birleştiriyor. En üste de, kubbe oturuyor. Dışarıdaki 8 kule, ayakları yukarıdan bastırıyor.',
  c('K0',(765,1300,.80),(765,1290,.82),ozel='kur',adim=[['K0','K1',[[40+i] for i in range(8)],.1,.14]],sert=1),
  c('K1',(765,1290,.82),(765,1290,.84),ozel='kur',adim=[['K1','K2',[[50+i] for i in range(8)],.1,.12]],kelime='Sonra,'),
  c('K2',(765,1290,.84),(765,1290,.84),ozel='kur',adim=[['K2','K3',[[60]],.35,0]],kelime='En'),
  c('K3',(765,1290,.84),(765,1270,.90),ozel='kur',adim=[['K3','K4',[[61+i] for i in range(8)],.15,.13]],kelime='Dışarıdaki',etiket=[E('K4','ağırlık kulesi','kule',-170,-150,1.9)])),
s('s04','Şimdi, ön cepheyi kaldıralım. İçerisi, tek parça dev bir salon. Kubbe, yerden 42 metre yukarıda. Tam ortada, müezzin mahfili duruyor. Altında, küçük bir havuz var. Şu sütunda ise, ünlü ters lale.',
  c('KT',P('KC','tepe',.95,0,420),P('KC','tepe',1.0,0,410),ozel='kaldir',alt='KC',ids=[30],sert=1),
  c('KC',P('KC','tepe',1.0,0,410),P('KC','tepe',1.3,0,320),kelime='tek'),
  c('KC',P('KC','tepe',1.3,0,320),P('KC','tepe',1.3,0,320),[['42 metre',N('KC','tepe')[0],(N('KC','tepe')[1]+N('KC','dip')[1])/2,-250,0,.3,99,'n']],kelime='Kubbe,',olcu=[[*N('KC','tepe'),*N('KC','dip'),.1,0]]),
  c('MF',(765,1330,.80),P('MF','mah',1.0,-20,60),[E('MF','müezzin mahfili','mah',60,-300,.5)],kelime='Tam',sert=1),
  c('MF',P('MF','hav',1.5,0,-120),P('MF','hav',2.0,0,-60),[E('MF','küçük havuz','hav',150,250,.3)],kelime='Altında,',sert=1),
  c('TL',P('TL','lale',1.0,0,-90),P('TL','lale',1.25,0,-110),[E('TL','ters lale','lale',250,190,.4)],kelime='Şu',sert=1)),
s('s05','Minarelerin de bir sırrı var. 3 ayrı merdiven, aynı gövdenin içinde dönüyor. 3 kişi, birbirine karışmadan yukarı çıkabiliyor.',
  c('MK',(765,1330,.78),(765,1330,.86),ozel='kaldir',alt='MN',ids=[30],sert=1),
  c('MN',(765,1330,.86),P('MN','orta',1.2,0,0),[E('MN','1. merdiven','m1',220,60,.2),E('MN','2. merdiven','m2',240,0,.55),E('MN','3. merdiven','m3',220,-60,.9)],kelime='ayrı'),
  c('MN',P('MN','orta',1.7,0,60),P('MN','orta',1.9,0,-60),kelime='kişi,',sert=1)),
s('s06','Selim, caminin bittiğini göremedi. Sinan ise, buna ustalık eserim dedi. Sence, onun en güzel eseri hangisi?',
  c('US',P('US','avlu',1.3,0,-60),(765,1330,.90),sert=1),
  c('SN',P('SN','maket',1.3,-60,60),P('SN','maket',1.9,-20,0),kelime='Sinan',sert=1),
  c('GS',P('GS','kubbe',1.3,0,200),(765,1320,.78),kelime='Sence,',sert=1))]
json.dump({'yer':YER,'sahne':S},open(f'{D}/bolum.json','w'),ensure_ascii=False,indent=1)
