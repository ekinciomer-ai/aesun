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
YER='SAGALASSOS · BURDUR'
def L_(g,a,b_,n=9):(xa,ya),(xb,yb)=N(g,a),N(g,b_);return [[xa+(xb-xa)*i/(n-1),ya+(yb-ya)*i/(n-1)] for i in range(n)]
S=[
s('s01','Burası bugünkü Sagalassos, Burdur. 1.600 metre yükseklikte, bir dağ harabesi. Ama şu çeşmeye bak. Suyu akıyor. Peki nasıl?',
  c('VS',TAM,TAM,anim=ANIM('VS'),yil=[2026,2026,0,0]),
  c('GS',(735,1320,.84),(730,1330,1.0),kelime='1.600',yil=[2026,2026,0,0]),
  c('YS',(765,1330,.76),P('YS','orta',.98,-60,40),kelime='Ama',sert=1),
  c('YS',P('YS','su',1.7,-20,60),P('YS','su',1.9,-10,40),[E('YS','su bugün de akıyor','su',-60,280,.25)],kelime='Suyu',sert=1)),
s('s02','Zamanı 1.850 yıl geri saralım. Meydan doluyor. Burası, Antoninler Çeşmesi. Boyu 28 metre, yüksekliği 9 metre.',
  c('GS',(740,1330,.80),(730,1320,.86),ozel='yuksel',alt='US',mer=N('US','mer'),b0=.2,sur=2.4,yil=[2026,170,.2,2.3]),
  c('US',(730,1320,.86),P('US','ces',1.25,40,60),kelime='Burası,'),
  c('K4',(765,1290,.76),(765,1270,.82),[['28 metre',(N('K4','l0')[0]+N('K4','l1')[0])/2,(N('K4','l0')[1]+N('K4','l1')[1])/2,120,230,.5,99,'n'],['9 metre',N('K4','h0')[0],(N('K4','h0')[1]+N('K4','h1')[1])/2,170,-330,'yüksekliği',99,'n']],kelime='Boyu',cizgi=[L_('K4','l0','l1'),.15,0],olcu=[[*N('K4','h0'),*N('K4','h1'),1.7,14]])),
s('s03','Şimdi parça parça kuralım. Önce, dev bir havuz. Sonra, renkli sütunlar. Kahverengi, yeşil, mavi damarlı. En üstte, süslü alınlıklar. Tam 7 çeşit taş.',
  c('K0',(765,1290,.78),(765,1280,.80)),
  c('K0',(765,1280,.80),(765,1280,.86),[E('K1','havuz: 81 metreküp','havuz',150,260,1.0)],ozel='kur',adim=[['K0','K1',[[40],[41]],.05,.28]],kelime='Önce,',sert=1),
  c('K1',(765,1280,.86),(760,1240,.92),ozel='kur',adim=[['K1','K2',[[43],[44],[45],[46],[47],[48],[49]],.0,.12]],kelime='Sonra,',sert=1),
  c('K2',(1028,1345,1.6),(1028,1335,1.75),[['kahverengi',996.7,1275.0,-60,-290,.1,99,'n'],['yeşil',949.6,1299.8,-170,300,'yeşil',99,'n'],['mavi damarlı',1179.8,1286.2,40,330,'mavi',99,'n']],kelime='Kahverengi',sert=1),
  c('K2',(740,1230,.92),(740,1210,.98),[E('K3','alınlıklar','al2',60,-210,1.5)],ozel='kur',adim=[['K2','K3',[[50],[51],[52],[53],[54],[55]],.0,.12]],kelime='En',sert=1),
  c('K3',(740,1210,.98),(765,1270,.84),[E('K4','7 çeşit taş','orta',80,300,.3)],ozel='gece',alt='K4',kelime='Tam',sert=1)),
s('s04','Su, tam ortadan dökülüyor. 4,5 metre yüksekten. Dağın kaynak suyu.',
  c('SU',(765,1330,.80),P('SU','su',1.05,0,80)),
  c('SU',P('SU','su',1.05,0,80),P('SU','su',1.2,0,60),[['yaklaşık 4,5 metre',(N('SU','a0')[0]+N('SU','a1')[0])/2,(N('SU','a0')[1]+N('SU','a1')[1])/2,130,330,.4,99,'n']],kelime='4,5',sert=1,olcu=[[*N('SU','a0'),*N('SU','a1'),.1,30]]),
  c('US',(740,1000,.95),P('US','ces',1.15,40,40),kelime='Dağın',sert=1)),
s('s05','İki uçta, şarap tanrısı Dionysos duruyor. Sarhoş, yanındaki satire yaslanmış.',
  c('DI',(765,1330,.80),P('DI','dio',1.0,60,60),[E('DI','Dionysos','bas',-150,-240,'Dionysos')]),
  c('DI',P('DI','bas',1.12,60,220),P('DI','bas',1.28,60,170),[E('DI','satir','satir',150,250,'satire')],kelime='Sarhoş,',sert=1)),
s('s06','7. yüzyılda, büyük bir deprem oldu. Çeşme tamamen yıkıldı. Parçaları, toprağın altında kaldı.',
  c('K4',(765,1280,.80),(765,1280,.86),yil=[170,650,.2,1.2]),
  c('K4',(765,1280,.86),(765,1300,.86),ozel='yikil',alt='RE',gr=[[50,60],[51],[52,61],[53],[54],[55],[44],[45],[46],[47],[48],[49],[43]],kelime='Çeşme'),
  c('RE',(765,1300,.86),(765,1310,.80),ozel='gece',alt='RT',kelime='Parçaları,',sert=1)),
s('s07','Kazı ekibi, binlerce parçayı tek tek birleştirdi. 2010 yılında, su yeniden aktı. Sen olsan, bu sudan içer miydin?',
  c('RT',(765,1310,.80),(740,1290,.88),[E('KZ','bulunan parçalar','parca',190,190,1.6)],ozel='yuksel',alt='KZ',mer=N('KZ','mer'),b0=.0,sur=1.4),
  c('KZ',(740,1290,.88),(740,1270,.92),ozel='gece',alt='YS',kelime='2010',yil=[2010,2010,0,0]),
  c('YS',P('YS','orta',1.0,-60,60),P('YS','su',1.5,-40,80),kelime='Sen',sert=1))]
json.dump({'yer':YER,'sahne':S},open(f'{D}/bolum.json','w'),ensure_ascii=False,indent=1)
