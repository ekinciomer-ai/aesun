import json,os,glob
D='/home/claude/c';_n={}
def N(g,k):
    if g not in _n:_n[g]=json.load(open(f'{D}/exr/{g}.json'))
    return _n[g][k]
s=lambda ad,m,*c:{'ad':ad,'metin':m,'cekim':list(c)}
def c(g,a,b,et=(),**k):return {'g':g,'kam':[list(a),list(b)],'etiket':[list(e) for e in et],**k}
def E(g,t,k,dx,dy,b,son=None,tip='n'):x,y=N(g,k);return [t,x,y,dx,dy,b,son,tip]
def P(g,k,z,dx=0,dy=0):x,y=N(g,k);return (x+dx,y+dy,z)
def ANIM(n):return [n,max(1,len(glob.glob(f'{D}/anim/{n}_*.jpg')))]
TAM=(765,1360,.708);MO=-62
S=[
s('s01',"Nemrut Dağı'nda, 2.000 metrenin üzerinde, dev başlar yerde duruyor. Arkalarında ise başsız gövdeler, tahtlarında oturuyor. Hadi, zamanı geri saralım.",
  c('V6',TAM,TAM,anim=['V6',54],yil=[2026,2026,0,0]),
  c('R6',P('R6','basyer',1.5,-160,60),P('R6','basyer',1.35,120,40),kelime='dev',yil=[2026,2026,0,0]),
  c('R6',P('R6','zeus',1.02,-60,230),P('R6','zeus',.86,0,260),[E('R6','başsız gövdeler','govde',40,-230,'başsız')],kelime='Arkalarında',yil=[2026,2026,0,0])),
s('s02','1881. Alman mühendis Karl Sester bu zirveye çıktığında, başlar çoktan düşmüştü. Büyük ihtimalle depremler yüzünden.',
  c('R6',P('R6','zeus',.86,0,260),P('R6','zeus',.86,0,300),ozel='gece',alt='B6',yil=[2026,1881,.1,1.3]),
  c('B6',P('B6','basyer',1.10,-200,60),P('B6','basyer',1.25,240,60),kelime='başlar')),
s('s03','Daha da geriye gidelim. Başlar birer birer yerine dönüyor. Yaklaşık 2.100 yıl önce.',
  c('B6',P('B6','zeus',.80,0,260),P('B6','zeus',.84,0,240),ozel='yuksel',alt='N6',mer=N('B6','yer'),b0=.1,sur=1.7,yil=[1881,MO,.1,1.7]),
  c('N6',P('N6','zeus',.84,0,240),P('N6','zeus',.95,0,200),kelime='Başlar',ozel='kur',adim=[['N6','D6',[[30],[34],[31],[33],[32]],.1,.27]]),
  c('U6',(765,1360,.708),(620,1480,.86),kelime='Yaklaşık',yil=[MO,MO,0,0])),
s('s04','Kommagene Kralı Antiokhos, kendini tanrıların arasına oturtmuş. Yanında ülkesinin tanrıçası, sonra Zeus, Apollon ve Herakles. İki uçta, aslan ve kartal nöbet tutuyor.',
  c('K6',TAM,TAM,anim=ANIM('K6')),
  c('D6',P('D6','zeus',.92,-60,190),P('D6','zeus',1.0,-40,190),[E('D6','Antiokhos','kral',-70,-300,.15),E('D6','tanrıça','tanrica',-10,-130,'tanrıçası'),E('D6','Zeus','zeus',10,-330,'Zeus'),E('D6','Apollon','apollon',20,-130,'Apollon'),E('D6','Herakles','herakles',60,-300,'Herakles')],kelime='Yanında'),
  c('D6',P('D6','herakles',1.05,-40,180),P('D6','kartal',1.25,-20,60),[E('D6','aslan','aslan',-20,250,'aslan'),E('D6','kartal','kartal',-120,-230,'kartal')],kelime='İki')),
s('s05','Her heykel, yaklaşık 8-9 metre. Yani 3 katlı bir ev kadar.',
  c('D6',P('D6','zeus',1.25,40,150),P('D6','zeus',1.45,40,120),[E('D6','yaklaşık 8-9 m','ust',170,-150,'8-9')],boya=1.1,olcu=[[*N('D6','alt'),*N('D6','ust'),1.0,0]])),
s('s06','Arkalarındaki tepe de doğal değil. Kırma taştan yığılmış, 50 metrelik yapay bir tepe.',
  c('U6',(620,1480,.86),P('U6','tepe',.95,-60,330),[E('U6','yapay tepe: 50 m','tepe',-60,-140,'50')])),
s('s07','Törenlerde sunakta ateş yanıyor, adaklar sunuluyor, halk birlikte yiyip içiyordu.',
  c('A6',(765,1360,.76),P('A6','ates',1.05,60,90),[E('A6','sunak','sunak',-140,220,'sunakta')],ates=[(*N('A6','ates'),230)],duman=[tuple(N('A6','ates'))]),
  c('H6',(765,1400,.76),(700,1440,.95),kelime='halk')),
s('s08','Kralın mezarının bu tepenin altında olduğu düşünülüyor. Ama bugüne kadar kimse bulamadı.',
  c('C6',(765,1300,.72),P('C6','oda',1.05,0,-200),[E('C6','mezar odası?','oda',-200,240,'düşünülüyor',None,'x')],boya=1.2),
  c('C6',P('C6','oda',1.05,0,-200),P('C6','oda',1.5,0,-90),[E('C6','yeri bulunamadı','oda',0,250,.2,None,'x')],kelime='Ama',sert=1)),
s('s09','Peki sence o mezar hâlâ orada mı, yoksa hiç olmadı mı?',
  c('U6',(700,1400,.80),(765,1360,.708),ozel='gece',alt='V6',yil=[MO,2026,.6,2.0]))]
json.dump({'yer':'NEMRUT DAĞI · ADIYAMAN','sahne':S},open(f'{D}/bolum.json','w'),ensure_ascii=False,indent=1)
