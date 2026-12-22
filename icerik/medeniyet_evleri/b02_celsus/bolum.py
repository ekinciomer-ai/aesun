import json,os
D=os.path.dirname(os.path.abspath(__file__));_n={}
def N(g,k):
    if g not in _n:_n[g]=json.load(open(f'{D}/exr/{g}.json'))
    return _n[g][k]
s=lambda ad,m,*c:{'ad':ad,'metin':m,'cekim':list(c)}
def c(g,a,b,et=(),**k):return {'g':g,'kam':[list(a),list(b)],'etiket':[list(e) for e in et],**k}
def E(g,t,k,dx,dy,b,son=None,tip='n'):x,y=N(g,k);return [t,x,y,dx,dy,b,son,tip]
def P(g,k,z,dx=0,dy=0):x,y=N(g,k);return (x+dx,y+dy,z)
def ANIM(n):
    import glob;return [n,max(1,len(glob.glob(f'{D}/anim/{n}_*.jpg')))]
DUV=[[30,31,34]];HEY=[[60],[61],[62],[63]]
ALT=[[10],[17],[11],[16],[12],[15],[13],[14],[24],[20],[23],[21],[22]]
UDUV=[[32,33]];UST=[[40],[47],[41],[46],[42],[45],[43],[44],[55],[53,54],[50],[52],[51],[71,74]]
CEPHE=list(range(10,18))+list(range(20,25))+[30,31,32,33,34]+list(range(40,48))+list(range(50,56))+[60,61,62,63,71,74]
YIK=[[71,74],[51],[50],[52],[53,54],[55],[40],[41],[42],[43],[44],[45],[46],[47],[32,33],[20],[21],[22],[23],[24],[10],[11],[12],[13],[14],[15],[16],[17],[60],[61],[62],[63],[30,31,34]]
pod=[N('C',f'pod{i}') for i in range(13)]
MER=[N('U','g_kut')[0],N('U','g_kut')[1]+140]
KUR=[['QR','QZ1',DUV+HEY,.3,.05],['QZ1','QZ2',ALT,1.37,.05],['QZ2','QZ4',UDUV+UST,2.84,.045]]
S=[
s('s01','Burası bugünkü Efes. Otlar, kırık taşlar ve ayakta tek bir cephe. Hadi, zamanı geri saralım.',
  c('V',(765,1360,.708),(765,1360,.708),anim=ANIM('VF'),ters=1,yil=[2026,2026,0,0]),
  c('V',(765,1360,.708),(740,1380,.80),kelime='Hadi',sert=1,yil=[2026,1978,.45,1.4])),
s('s02','50 yıl önce, bu cephe de yerdeydi. Arkeologlar taşları tek tek yerine koydu.',
  c('QZ4',(765,1130,.80),(765,1220,.80),ozel='kur',adim=KUR,geri=4.5,bek=.75,yil=[1978,1969,.6,4.2])),
s('s03','1.000 yıl önce. Onu yere seren, büyük bir depremdi.',
  c('QZ4',(765,1220,.80),(765,1130,.80),[E('QR','deprem: 10–11. yüzyıl','yeryer',0,230,'depremdi.')],ozel='yikil',alt='QR',gr=YIK,geri=2.3,bek=.95,yil=[1969,1000,.1,1.1])),
s('s04','262 yılı. Yangın, içerideki kitapları kül etti. Biraz daha geri gidelim. Raflar yeniden doluyor.',
  c('Y',(765,1300,.76),(765,1260,.86),ates=[(150,1480,260),(1400,1450,280),(420,1330,190),(1150,1330,190),(1160,1010,150)],duman=[(170,1400),(1390,1380),(430,1250),(1150,900)],yil=[1000,262,.0,.9]),
  c('Y',(765,1260,.86),(765,1220,.96),kelime='Biraz',sert=1,ozel='gece',alt='F',ates=[(150,1480,260),(1400,1450,280),(420,1330,190),(1150,1330,190),(1160,1010,150)],sonme=1.6,yil=[262,120,.3,1.8])),
s('s05',"Şimdi bütün şehri geri saralım. Evler yükseliyor, sokaklar doluyor. Ve işte, Efes'in en medeni çağı. Yaklaşık 1.900 yıl önce.",
  c('V',(765,1360,.708),(765,1370,.75),ozel='yuksel',alt='U',mer=MER,b0=1.35,sur=4.0,yil=[2026,120,1.3,4.0]),
  c('U',(765,1370,.75),(765,1390,.90),kelime='Ve',sert=1,yil=[120,120,0,0])),
s('s06','Limanda gemiler, sağda büyük çarşı, solda zenginlerin yamaç evleri. Bu evlerde akan su, hatta yerden ısıtma vardı.',
  c('U',(765,1360,.708),(765,1370,.74),[['liman',1290,760,-330,-45,'Limanda',99,'n'],['büyük çarşı',1265,1270,-40,190,'çarşı,',99,'n'],['yamaç evler',235,1400,120,150,'yamaç',99,'n']]),
  c('U',(420,1420,.95),(330,1440,1.45),[['akan su',235,1420,140,-190,'akan',99,'n'],['yerden ısıtma',215,1530,190,210,'yerden',99,'n']],kelime='Bu')),
s('s07','Ve tam ortada, Celsus Kütüphanesi.',c('A3',(765,1300,.72),(765,1300,.72),anim=ANIM('UF'))),
s('s08',"Cepheyi kaldıralım. İçeride, yaklaşık 12.000 rulo kitap. Salonun altında ise, Celsus'un mezarı.",
  c('A3',(765,1300,.72),(765,1160,.92),ozel='kaldir',alt='E',ids=CEPHE),
  c('F',(765,1360,.72),(765,1360,.72),kelime='yaklaşık',anim=ANIM('M2')),
  c('F',P('F','ruloN',1.0,0,-60),P('F','ruloN',1.2,0,-120),[E('F','12.000 rulo','ruloN',-190,-260,.1)],kelime='rulo'),
  c('H',(765,1000,.76),P('H','lahit',1.15,0,-60),[E('H','Celsus’un mezarı','lahit',0,250,"Celsus'un")],kelime='Salonun')),
s('s09','Bugün o cephenin önünde durursan, unutma: arkasında koca bir şehir vardı.',
  c('A3',(765,1160,.80),(765,1130,.92),ozel='gece',alt='QT',yil=[120,2026,.5,1.9]),
  c('V',(765,1370,.80),(765,1360,.708),kelime='arkasında',ozel='yuksel',alt='U',mer=MER,b0=.1,sur=1.7,geri=1.9,bek=.0)),
s('s10','Peki sen, hangi güne gitmek isterdin?',c('QT',(765,1300,.80),(765,1300,.708),yil=[2026,120,.4,2.4]))]
json.dump({'yer':'CELSUS KÜTÜPHANESİ · EFES','sahne':S},open(f'{D}/bolum.json','w'),ensure_ascii=False,indent=1)
