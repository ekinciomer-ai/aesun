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
S=[
s('s01',"Burası Aspendos, Antalya'ya yakın bir Roma tiyatrosu. Bugün oturduğun basamakların çoğu hâlâ yerinde. Peki bu yapı nasıl ayakta kaldı? Zamanı geri saralım.",
  c('V3',TAM,TAM,anim=ANIM('V3'),yil=[2026,2026,0,0]),
  c('R3',(765,1360,.72),(900,1480,1.15),kelime='Bugün',yil=[2026,2026,0,0]),
  c('R3',(900,1480,1.15),P('R3','cephe',1.25,0,40),kelime='Peki',sert=1,yil=[2026,2026,0,0])),
s('s02','800 yıl önce. Selçuklular sahne binasını saraya çevirdi, tiyatroyu onarıp kullandı. Terk edilmediği için yıkılmadı.',
  c('R3',P('R3','cephe',1.25,0,40),P('R3','cephe',1.35,0,20),ozel='gece',alt='S3',yil=[2026,1226,.1,1.6]),
  c('S3',P('S3','cephe',1.35,0,20),P('S3','cephe',1.65,-20,-10),[E('S3','Selçuklu sarayı','zikzak',60,-300,'sahne')],kelime='sahne',sert=1),
  c('S3',(765,1380,.95),(765,1380,.80),kelime='Terk')),
s('s03','Biraz daha geri gidelim. Boş nişler heykellerle, çıplak duvar mermer sütunlarla doluyor. Ve işte, yaklaşık 1.850 yıl önce.',
  c('S3',(765,1380,.80),(765,1370,.76),ozel='yuksel',alt='U3',mer=N('S3','mer'),b0=.5,sur=3.6,yil=[1226,176,.5,3.6]),
  c('D3',P('D3','cephe',1.05,-60,60),P('D3','cephe',1.35,60,60),kelime='çıplak'),
  c('U3',TAM,(765,1390,.86),kelime='Ve',yil=[176,176,0,0])),
s('s04','Sahnenin üstünde eğimli, ahşap bir çatı var. Seyircinin üstünde ise, 58 direğe gerilen dev bir gölgelik.',
  c('D3',(765,1300,.85),P('D3','cati',1.15,-60,140),[E('D3','ahşap sahne çatısı','cati',-60,-250,'ahşap')]),
  c('U3',(640,1330,.95),(560,1330,1.25),[['58 direk',445,1700,150,95,'58',99,'n'],['gölgelik',349,1364,-40,-250,'gölgelik',99,'n']],kelime='Seyircinin')),
s('s05',"Kırk sıra kadar basamakta, binlerce kişi oturuyor. Burayı iki zengin kardeş yaptırıp şehirlerine hediye etmiş. Mimarı Zenon'un adı da duvardaki yazıtta duruyor.",
  c('D3',TAM,TAM,anim=ANIM('D3')),
  c('K3',(765,1700,.85),(700,1850,1.05),[E('K3','iki kardeş','kardes1',60,-420,'kardeş')],kelime='iki'),
  c('K3',(765,1500,.95),P('K3','yazit',1.35,0,150),[E('K3','“Zenon, tiyatronun mimarı”','yazit',0,330,'adı')],kelime='Mimarı',sert=1)),
s('s06','Bugün yaz akşamlarında, burada hâlâ opera sahneleniyor. Peki sen, bu taş basamaklarda kimi dinlemek isterdin?',
  c('D3',(765,1420,.74),(765,1500,.95),ozel='gece',alt='F3',yil=[176,2026,.2,1.5]),
  c('F3',P('F3','sahne',1.25,0,60),(765,1360,.708),kelime='Peki',sert=1,yil=[2026,2026,0,0]))]
json.dump({'yer':'ASPENDOS TİYATROSU · ANTALYA','sahne':S},open(f'{D}/bolum.json','w'),ensure_ascii=False,indent=1)
