"""Bölüm 23 · Ksanthos. VS bugün uçuş, GS bugün, US MÖ 480 civarı (aynı bitiş kamerası); KB kule bugün, KE MÖ 480 (aynı kamera); OD mezar odası kapaklı, OA kapağı kalkmış (aynı kamera);
RL kanatlı kadın kabartması boyalı, RK bugünkü çimento kopya (aynı kamera); DZ 1842 kapağın indirilişi, GM gemi. +y güney (akropol), -y agora. Kent dokusu, renkler, oda içi ve insanlar temsilî."""
from klasik import *
from kabartma import *
for a,c in dict(kirec=(.60,.61,.62),kirec2=(.52,.53,.54),kirec3=(.70,.70,.69),mr=(.93,.89,.81),mavz=(.10,.34,.66),kirm=(.70,.20,.13),tenr=(.90,.70,.53),sacr=(.24,.13,.09),sarr=(.88,.64,.22),cim_=(.66,.65,.62),cim2=(.58,.57,.54),kerpic=(.84,.68,.48),kerpic2=(.76,.58,.40),siva23=(.92,.85,.70),ahs=(.50,.31,.17),ahs2=(.35,.21,.12),dam=(.72,.60,.42),islik=(.12,.10,.09),keten=(.93,.89,.78),lacivert=(.12,.20,.42),halat=(.80,.68,.44),hasir=(.86,.72,.40),gov=(.17,.13,.12),serit=(.90,.86,.76),bakir=(.62,.38,.20),ten2=(.80,.56,.40),cam_=(.86,.91,.93)).items():M[a]=mat(a,c,.9,o=.8)
M['deniz2']=mat('deniz2',(.09,.36,.52),.3,o=.4);M['nehir']=mat('nehir',(.16,.46,.56),.3,o=.4)
karis('ova23',(.66,.62,.34),(.44,.52,.22),.03);karis('tepe23',(.66,.60,.42),(.45,.50,.26),.06);karis('meyd',(.76,.69,.54),(.66,.60,.42),.11);karis('meyd2',(.82,.72,.54),(.74,.62,.44),.10)
gn=lambda a,b,c:noise.noise(Vector((a,b,c)));ss=lambda x:(lambda q:q*q*(3-2*q))(max(0,min(1,x)))
ESKI=ad in('US','KE')
TX,TY=-42.,13.;R0,RD,RH,NR=9.5,.74,.42,26
def tep(x,y):
    z=30*ss((y-30-.10*abs(x+20)+6*gn(x*.02,1,2))/52)*ss((150-abs(x+10))/60)*ss((250-y)/70);return z+1.3*gn(x*.05,y*.05,3)*ss((y-24)/20)
def hz(x,y):
    z=tep(x,y);d=ss((x-46-5*gn(y*.03,2,2))/46);z=z*(1-d)-44*d;d=ss((-150-x)/60);z=z*(1-d)-20*d;d=ss((-70-y)/70);z=z*(1-d)-22*d
    r=math.hypot(x-TX,y-TY)
    if r<R0+NR*RD+3 and y>TY-8:
        if not ESKI:return min(z,-.4) if r<R0+NR*RD else max(z,NR*RH*.75*ss((r-R0-NR*RD)/3) if y>TY else z)
        z=max(z,10*ss((y-TY-4)/26)*ss((36-abs(x-TX))/10))
    return z+.12*gn(x*.12,y*.12,5)
def arazi():
    X=sorted(set([-900+i*40 for i in range(18)]+[-190+i*5 for i in range(68)]+[150+i*40 for i in range(26)]+[-12+i*1.5 for i in range(18)]));Y=sorted(set([-700+i*40 for i in range(15)]+[-120+i*5 for i in range(80)]+[280+i*50 for i in range(18)]+[-10+i*1.5 for i in range(16)]))
    v=[(x,y,hz(x,y)-(.12 if abs(x)<3 and abs(y)<3 else 0)) for y in Y for x in X];nx=len(X);A=([],[],[])
    for j in range(len(Y)-1):
        for i in range(nx-1):
            q=(j*nx+i,j*nx+i+1,j*nx+nx+i+1,j*nx+nx+i);x=sum(v[k][0] for k in q)/4;y=sum(v[k][1] for k in q)/4;z=sum(v[k][2] for k in q)/4;A[0 if z<-17 else 2 if y<25 and -100<x<48 and y>-66 else 1].append(q)
    [ob('ar',v,q,m,p,False) for q,m,p in zip(A,('ova23','tepe23','meyd2' if ESKI else 'meyd'),(6,5,4))]
    v=[]
    for i in range(80):y=-700+i*24;x=205+26*sin(y*.012)+14*sin(y*.031);w=15+4*sin(y*.02);v+=[(x-w,y,-43.6),(x+w,y,-43.6)]
    ob('nh',v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(79)],'nehir',8);daglar(-46)
    v=[];f=[]   # doğudaki yakın sıradağ
    for i in range(120):x=-1500+i*30;h=max(0,gn(i*.07,2,3)+.45)*190+30*gn(i*.25,1,1);v+=[(x,760,-60),(x,760,-30+h)]
    ob('dg',v,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(119)],'tepe',9)
def dil(t,cx,cy,r0,r1,a0,a1,z0,z1,g=.0):
    n=len(t.v)
    for z in(z0,z1):
        for r in(r0,r1):
            for a in(a0+g/max(r,.1),a1-g/max(r,.1)):t.v.append((cx+r*cos(a),cy+r*sin(a),z))
    t.f+=[tuple(n+i for i in q) for q in((0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3))]
def tiyatro(r):
    t=T();u=T()
    for k in range(NR):
        ra=R0+k*RD;n=int(pi*ra/1.5)
        for i in range(n):
            a0,a1=pi*i/n,pi*(i+1)/n;c=(a0+a1)/2;q=gn(c*3,k*.16,4)
            if k>NR-7 and q>.10 or k>NR-13 and q>.32 or r.random()<.02:continue
            dy=r.uniform(-.03,.03)*(1+k/8);dil(t if (i+k)%3 else u,TX,TY,ra,ra+RD+.03,a0,a1,-.6,(k+1)*RH+dy,.02)
    t.ob('kirec3',12);u.ob('kirec',12);t=T();[dil(t,TX,TY,.01,R0,pi*q/16,pi*(q+1)/16,-.3,.03) for q in range(16)];t.ob('meyd',13);t=T()   # sahne binası kalıntısı
    for x0,x1,h in((-23,-15,2.6),(-13,-9,4.4),(-6.6,-2.4,3.2),(-.2,4.,5.0),(6.4,10,2.2),(12,21,3.4)):
        x=x0
        while x<x1:
            w=r.uniform(1.,1.6);z=-.3
            while z<h*(.75+.4*gn(x*.4,1,2)):g=r.uniform(.55,.8);tirtik(t,TX+x,TX+min(x1,x+w)-.03,TY-9.,TY-7.7,z,z+g-.03,r,.02);z+=g
            x+=w
    for i in range(46):x,y=TX+r.uniform(-24,24),TY-r.uniform(3,15);s=r.uniform(.3,.7);tirtik(t,x-s,x+s,y-s*.7,y+s*.7,-.2,s,r,.07)
    t.ob('kirec3',14)
def lev(x,y,i,z=None,s=1.,g=None):   # ahşap çatkılı, düz damlı Likya evi
    r=random.Random(i*5+2);w,d,h=r.uniform(3.,4.6)*s,r.uniform(2.8,4.)*s,r.choice((3.,3.2,5.6))*s;g=r.choice((0,0,pi/2,-pi/2,.1)) if g is None else g;z=min(hz(x+a,y+b) for a in(-w,w) for b in(-d,d)) if z is None else z;p=100+3*(i%45)
    t=L();t.kutu(-w-.2,w+.2,-d-.2,d+.2,-3,.6);t.tasi(x,y,z,g).ob('kirec3',p);t=L();k=L();a=L();P=[(-.6,.6,.6,2.5)]+[(q-.4,q+.4,1.6,2.4) for q in(-w*.6,w*.6)]+([(q-.4,q+.4,h-1.7,h-.8) for q in(-w*.6,0,w*.6)] if h>4*s else [])
    t.duvar(-w,w,.6,h,P,-d,-d+.25).kutu(-w,w,-d+.3,d,.6,h);k.kutu(-w+.1,w-.1,-d+.2,-d+.29,.7,h-.1)
    for q in(-w,-w*.33,w*.33,w):a.kutu(q-.13,q+.13,-d-.09,-d+.05,.6,h)
    for q in(-d,0,d):[a.kutu(*sorted((e*(w-.05),e*(w+.09))),q-.13,q+.13,.6,h) for e in(-1,1)]
    [a.kutu(-w-.12,w+.12,-d-.12,-d+.02,q,q+.22) for q in((.6,h-.25,h*.52) if h>4*s else (.6,h-.25))];[a.kutu(e*w-.1,e*w+.1,-d-.05,d,h-.25,h-.03) for e in(-1,1)]
    a.kutu(-w-.45,w+.45,-d-.45,d+.45,h+.16,h+.30);[kapsul(a,(-w+.15+q*.5,-d-.55,h+.06),(-w+.15+q*.5,-d+.2,h+.06),.11,.11,7) for q in range(int((2*w)/.5)+1)]
    t.tasi(x,y,z,g).ob(('siva23','kerpic','kerpic2','siva23')[i%4],p+1);k.tasi(x,y,z,g).ob('islik',p+1);a.tasi(x,y,z,g).ob('ahs',p+2);L().kutu(-w-.4,w+.4,-d-.4,d+.4,h+.30,h+.55).tasi(x,y,z,g).ob('dam',p+2)
# --- mezar kulesi
HK=1.05;Z1=1.32;Z2=6.80;Z3=Z2+1.02;ZT=8.87;OW=1.05
def dov(k,yon=1):pass
def siren(k,x,z,s,y=1,T_=0,RN=(1,2,3,4)):   # y=1: sağa uçar; RN: gövde, ten, giysi, saç
    q=lambda a,b:(x+y*a*s,z+b*s);g,te,gi,sa=RN
    for tb,bas_,uc in((.0,(-.02,.12),1),(.004,(.02,.12),0)):   # iki kanat: arkadaki ve öndeki
        P=[(-.04,.02),(-.16,.24),(-.36,.40),(-.60,.46),(-.70,.40),(-.62,.30),(-.52,.20),(-.40,.08),(-.24,-.06),(-.08,-.10)] if uc else [(.06,.06),(.10,.28),(.26,.44),(.50,.53),(.66,.50),(.62,.40),(.52,.30),(.42,.16),(.28,.02),(.12,-.08)]
        k.pol([q(*p) for p in P],.016,g,.02*s,tb);c0=P[0]
        for i in range(9):
            u=i/8;e=(P[4][0]*(1-u)+P[8][0]*u,P[4][1]*(1-u)+P[8][1]*u);m=((c0[0]*.55+e[0]*.45),(c0[1]*.55+e[1]*.45)+.05*(1-u));k.oyuk([q(*m),q(e[0]*.98,e[1])],.006*s,.006)
        k.yol([q(*P[i]) for i in(0,1,2,3)],.035*s,.020*s,.022,g,tb)
        k.oyuk([q(c0[0]*.6+P[6][0]*.4,c0[1]*.6+P[6][1]*.4-.02),q(c0[0]*.55+P[4][0]*.45,c0[1]*.5+P[4][1]*.5),q(P[2][0]*.8,P[2][1]*.82)],.008*s,.007)
    k.pol([q(*p) for p in((-.10,-.22),(-.34,-.44),(-.42,-.50),(-.26,-.52),(-.10,-.46),(.02,-.34))],.018,g,.02*s);[k.oyuk([q(-.08,-.28),q(-.38+.075*i,-.50-.008*i)],.006*s,.007) for i in range(5)]   # kuyruk
    k.elips(*q(-.02,-.14),.19*s,.27*s,.045,g,0,y*.35)   # yumurta gövde
    [k.oyuk([q(-.14+.06*i,-.02-.012*i),q(-.10+.06*i,-.18),q(-.12+.055*i,-.34)],.005*s,.004) for i in range(5)]
    for a in(.04,.12):k.yol([q(a-.02,-.34),q(a+.05,-.46),q(a+.16,-.44)],.032*s,.018*s,.024,te);[k.kap(q(a+.15,-.44),q(a+.22,-.47+.03*i),.012*s,.006*s,.018,te) for i in range(3)]
    k.pol([q(*p) for p in((-.13,-.02),(-.11,.18),(-.05,.26),(.07,.26),(.14,.16),(.15,-.02),(.02,-.10))],.040,gi,.05*s);k.kivrim(*sorted((q(-.13,0)[0],q(.15,0)[0])),*sorted((q(0,-.1)[1],q(0,.22)[1])),7,.006,gi)
    k.kap(q(.02,.22),q(.05,.34),.042*s,.040*s,.034,te);bas(k,*q(.075,.43),.235*s,y,te,.036,te,sa);k.oyuk([q(-.03,.47),q(.05,.50),q(.15,.51)],.012*s,.006)
    # kollardaki küçük insan
    k.pol([q(*p) for p in((.17,.08),(.20,.18),(.30,.19),(.34,.05),(.31,-.16),(.20,-.18),(.15,-.04))],.036,3 if gi!=1 else 1,.03*s,.006);k.kivrim(*sorted((q(.15,0)[0],q(.34,0)[0])),*sorted((q(0,-.18)[1],q(0,.16)[1])),6,.005,3 if gi!=1 else 1)
    bas(k,*q(.25,.265),.125*s,-y,te,.036,te,sa,.004);k.yol([q(.29,.14),q(.20,.10),q(.10,.20)],.022*s,.015*s,.030,te,.012)
    k.yol([q(-.04,.17),q(.10,.02),q(.27,.04)],.034*s,.024*s,.034,te,.014);k.yol([q(.10,-.06),q(.20,-.12),q(.32,-.09)],.030*s,.022*s,.032,te,.014)
def oturan_(k,x,z,s,y,RN,nesne=None):   # tahtta oturan uzun giysili kişi; y: baktığı yön
    q=lambda a,b:(x+y*a*s,z+b*s);g,te,gi,sa=RN
    k.pol([q(*p) for p in((-.30,-.02),(-.30,.44),(-.24,.46),(-.22,.03),(.12,.03),(.12,-.04))],.022,5,.015*s);[k.yol([q(a,-.02),q(a-.02,-.20),q(a+.01,-.42)],.026*s,.020*s,.022,5) for a in(-.26,.08)];k.pol([q(*p) for p in((.16,-.42),(.16,-.36),(.44,-.36),(.44,-.42))],.018,5,.01*s)
    k.pol([q(*p) for p in((-.21,.02),(-.20,.30),(-.12,.42),(.02,.42),(.09,.30),(.10,.12),(.30,.10),(.36,.02),(.37,-.34),(.12,-.36),(.08,-.08),(-.18,-.08))],.040,gi,.05*s);k.kivrim(*sorted((q(.10,0)[0],q(.38,0)[0])),q(0,-.36)[1],q(0,.0)[1],7,.007,gi);[k.oyuk([q(-.16+.06*i,.38-.02*i),q(-.10+.06*i,.20),q(.0+.05*i,.06)],.006*s,.006) for i in range(4)]
    k.kap(q(.24,-.35),q(.42,-.345),.030*s,.020*s,.026,te);k.kap(q(-.03,.38),q(-.01,.50),.045*s,.042*s,.034,te);bas(k,*q(.02,.60),.25*s,y,te,.036,te,sa)
    k.yol([q(-.06,.32),q(.10,.18),q(.32,.26)],.036*s,.024*s,.034,te,.012);k.kap(q(.05,.24),q(.28,.12),.03*s,.022*s,.030,te,.010)
    if nesne=='kus':k.elips(*q(.42,.30),.09*s,.045*s,.034,1,.006,y*.3);k.elips(*q(.50,.36),.028*s,.028*s,.034,1,.006);k.pol([q(*p) for p in((.36,.30),(.24,.22),(.30,.31))],.02,1,.01*s)
    if nesne=='cicek':k.yol([q(.32,.26),q(.35,.38)],.008*s,.008*s,.02,5,.008);k.elips(*q(.36,.42),.045*s,.05*s,.026,3,.006)
def ayakta(k,x,z,s,y,RN):
    q=lambda a,b:(x+y*a*s,z+b*s);g,te,gi,sa=RN
    k.pol([q(*p) for p in((-.13,-.44),(-.12,.0),(-.13,.26),(-.05,.36),(.06,.35),(.12,.22),(.11,-.05),(.15,-.44))],.036,gi,.045*s);k.kivrim(*sorted((q(-.14,0)[0],q(.16,0)[0])),q(0,-.44)[1],q(0,.12)[1],8,.007,gi)
    [k.kap(q(a,-.46),q(a+.10,-.47),.026*s,.018*s,.026,te) for a in(-.05,.06)];k.kap(q(.0,.33),q(.02,.44),.036*s,.034*s,.032,te);bas(k,*q(.04,.53),.20*s,y,te,.034,te,sa);k.yol([q(.02,.28),q(.14,.14),q(.30,.24)],.030*s,.020*s,.032,te,.012)
def yuz_siren(px=130,W_=2.1):
    k=K(W_,1.02,px);R=(1,2,3,4);k.pol([(0,0),(W_,0),(W_,.05),(0,.05)],.03,1,.01);k.pol([(0,.975),(W_,.975),(W_,1.02),(0,1.02)],.03,1,.01)
    siren(k,.40,.55,.80,-1);siren(k,W_-.40,.55,.80,1);oturan_(k,.93,.43,.78,1,R,'kus');ayakta(k,1.36,.47,.80,-1,(1,2,1,4));return k
def yuz_kapi(px=130):   # açıklıklı yüz: karşılıklı iki tahtlı kadın, ortada açıklık ve üstünde inek ile buzağı
    k=K(2.1,1.02,px);R=(1,2,3,4);k.pol([(0,0),(2.1,0),(2.1,.05),(0,.05)],.03,1,.01);k.pol([(0,.975),(2.1,.975),(2.1,1.02),(0,1.02)],.03,1,.01)
    oturan_(k,.36,.43,.80,1,R,'cicek');oturan_(k,1.78,.43,.80,-1,R,'cicek');k.pol([(.79,.05),(.79,.62),(1.21,.62),(1.21,.05)],.022,1,.01);u=(k.X>.84)&(k.X<1.16)&(k.Z>.05)&(k.Z<.57);k.I[u]=6;k.H[u]=-.002
    q=lambda a,b:(1.0+a*.34,.76+b*.34);k.elips(*q(0,.12),.17*.9,.062,.032,1);k.kap(q(.36,.16),q(.55,.26),.035,.026,.03,1);k.kap(q(.55,.27),q(.68,.18),.028,.016,.03,1);[k.kap(q(a,.05),q(a+b,-.38),.020,.011,.026,1) for a,b in((-.38,-.03),(-.30,.04),(.30,.05),(.38,-.02))];k.yol([q(-.44,.18),q(-.52,.0),q(-.50,-.18)],.008,.006,.02,1);k.elips(*q(-.02,-.10),.075,.03,.036,5,.004);k.kap(q(.10,-.05),q(.20,.02),.018,.013,.036,5,.004);[k.kap(q(a,-.14),q(a-.02,-.38),.011,.007,.03,5,.004) for a in(-.18,.12)]
    return k
MB=dict(enumerate(('mavz','mr','tenr','kirm','sacr','sarr','islik')));MC=dict(enumerate(('cim2','cim_','cim_','cim_','cim_','cim_','islik')));MU_=dict(enumerate(('tas2','mr','mr','mr','mr','mr','islik')))
def kule(yeni,kapak=True,px=80,oda=False,paneller=(1,1,1,1),x=0,y=0):
    r=random.Random(4);A=lambda m:'kirec3' if yeni and m=='kirec' else m;t=T();t.kutu(-2.3,2.3,-2.3,2.3,-1.,.42).kutu(-1.85,1.85,-1.85,1.85,.41,.90).kutu(-1.5,1.5,-1.5,1.5,.89,Z1).ob(A('kirec'),20)
    t=T()
    if oda:t.kutu(-HK,HK,-HK,HK,Z1-.01,5.4);[t.kutu(*u,5.39,Z2) for u in((-HK,HK,-HK,-HK+.2),(-HK,HK,HK-.2,HK),(-HK,-HK+.2,-HK+.2,HK-.2),(HK-.2,HK,-HK+.2,HK-.2))]
    else:t.kutu(-HK,HK,-HK,HK,Z1-.01,Z2)
    t.ob(A('kirec'),21)
    if not yeni:   # yıpranma: çatlak ve kopuk köşeler
        t=T();[tirtik(t,sx*HK-.12,sx*HK+.12,-HK-.012,-HK+.2,z,z+h,r,.03) for sx,z,h in((-1,1.9,.5),(1,3.6,.8),(-1,5.3,.4))];t.ob('kirec2',21)
    m=MB if yeni else MC;F=[(yuz_kapi,0,(0,-HK)),(yuz_siren,-pi/2,(-HK,0)),(yuz_siren,pi,(0,HK)),(yuz_siren,pi/2,(HK,0))]
    for i,(f,a,(X,Yy)) in enumerate(F):
        if paneller[i]:
            if i>1:T().kutu(*((-OW,OW,HK-.16,HK) if i==2 else (HK-.16,HK,-OW,OW)),Z2,Z3).ob(m[1],24+i)
            else:f(px).ob(m,22+2*i,X,Yy,Z2,a,.16,pidler={0:22+2*i} if 0 else None)
    if oda:t=T();[t.kutu(*u,Z3-.002,Z3+.006) for u in((-1.055,1.055,-1.10,-.89),(-1.055,1.055,.89,1.055),(-1.10,-.89,-.89,.89),(.89,1.055,-.89,.89))];t.ob(m[1],28)
    if kapak:kapak_(0,0,Z3+.007*oda,'kirec' if not yeni else 'kirec3')
def kapak_(x,y,z,m,p=30,eg=None):
    t=L();t.kutu(-1.22,1.22,-1.22,1.22,0,.30).kutu(-1.42,1.42,-1.42,1.42,.299,.62).kutu(-1.62,1.62,-1.62,1.62,.619,.93).kutu(-.45,.45,-.45,.45,.929,ZT-Z3)
    if eg:c,s=cos(eg),sin(eg);t.v=[(X,Yy*c-Z*s,Yy*s+Z*c) for X,Yy,Z in t.v]
    t.tasi(x,y,z,0).ob(m,p)
def lahit(x,y,h,i=0,yuk=True):   # sütun üstünde Likya lahdi (sivri kemer kapaklı)
    t=T();t.kutu(x-1.5,x+1.5,y-1.5,y+1.5,-1,.5).kutu(x-1.,x+1.,y-1.,y+1.,.49,h).kutu(x-1.3,x+1.3,y-1.4,y+1.4,h,h+.35).kutu(x-.95,x+.95,y-1.3,y+1.3,h+.34,h+1.9).kutu(x-1.12,x+1.12,y-1.42,y+1.42,h+1.89,h+2.1);P=[(1.10*cos(a)*(1-.10*sin(a)),1.25*sin(a)**.85) for a in(pi*q/14 for q in range(15))];n=len(t.v);m=len(P)
    t.v+=[(x+a,yy,h+2.09+b) for yy in(y-1.42,y+1.42) for a,b in P];t.f+=[(n+q,n+q+1,n+m+q+1,n+m+q) for q in range(m-1)]+[tuple(n+q for q in reversed(range(m))),tuple(n+m+q for q in range(m))];t.kutu(x-.09,x+.09,y-1.5,y+1.5,h+3.2,h+3.62).ob('kirec',16);T().kutu(x-.42,x+.42,y-1.33,y-1.29,h+.6,h+1.6).ob('islik',16)
def dikme(x,y,h,w=.9):z=hz(x,y);T().kutu(x-w*1.6,x+w*1.6,y-w*1.6,y+w*1.6,z-2,z+.6).kutu(x-w,x+w,y-w,y+w,z+.5,z+h).kutu(x-w*1.2,x+w*1.2,y-w*1.2,y+w*1.2,z+h,z+h+.3).kutu(x-w*1.5,x+w*1.5,y-w*1.5,y+w*1.5,z+h+.29,z+h+.8).ob('kirec3',17)
def genis(eski,yakin=False):
    r=random.Random(7);arazi();kule(eski,px=60 if not yakin else 120)
    if eski:
        i=0
        for y in range(28,150,9):
            for x in range(-118,44,10):
                X,Yy=x+r.uniform(-1.6,1.6),y+r.uniform(-1.2,1.2);i+=1
                if r.random()<.80 and not(-58<X<24 and 74<Yy<128) and hz(X,Yy)>-1.5:lev(X,Yy,i)
        for x in range(-70,-8,10):
            for y in(10,20):i+=1;(lev(x+r.uniform(-1,1),y+r.uniform(-1,1),i) if r.random()<.85 else 0)
        for x in range(-112,-24,11):i+=1;lev(x,-14+r.uniform(-2,2),i,g=pi)
        # beylerin konağı ve akropol suru
        z=hz(-18,98)+.5;t=T();a=T()
        for x0,x1,y0,y1,h in((-48,14,92,104,8.),(-48,-34,104,126,7),(0,14,104,126,9.5),(-30,-6,80,91,5.5)):
            t.kutu(x0,x1,y0,y1,z-8,z+h);a.kutu(x0-.8,x1+.8,y0-.8,y1+.8,z+h,z+h+.5);[a.kutu(x0+q*3.1-.2,x0+q*3.1+.2,y0-.25,y0+.05,z-2,z+h) for q in range(int((x1-x0)/3.1)+1)];[a.kutu(x0-.1,x1+.1,y0-.25,y0,z+q,z+q+.35) for q in(h*.45,h-.4)];[kapsul(a,(x0+q*1.2,y0-1.1,z+h-.25),(x0+q*1.2,y0,z+h-.25),.24,.24,7) for q in range(int((x1-x0)/1.2)+1)]
        t.ob('siva23',40);a.ob('ahs',41);n=40
        for q in range(n):
            x0=-104+q*3.6;yy=66+3*sin(q*.3);zz=min(hz(x0,yy),hz(x0+3.6,yy));T().kutu(x0,x0+3.65,yy-1.2,yy+1.2,zz-4,zz+4.6).kutu(x0+.3,x0+1.9,yy-1.3,yy-.6,zz+4.59,zz+5.5).ob('kirec3',42);(T().kutu(x0,x0+5,yy-3,yy+2,zz-4,zz+7.4).ob('kirec3',43) if q%9==4 else 0)
        [(T().kutu(x-1.6,x+1.6,y-.7,y+.7,0,.9).ob('ahs',18),ob('gl',[(x-2.1,y-1.6,2.3),(x+2.1,y-1.6,2.3),(x+2.1,y+1.5,2.8),(x-2.1,y+1.5,2.8)],[(0,1,2,3)],m,18),[T().kutu(x+a-.06,x+a+.06,y+b-.06,y+b+.06,0,2.3).ob('ahs2',18) for a in(-1.9,1.9) for b in(-1.4,1.3)],[T().torna([(.12,.9),(.22,1.1),(.10,1.35),(.13,1.4)],x+q,y,10).ob('kirm',18) for q in(-1,-.3,.5,1.1)]) for x,y,m in(() if yakin else ((-17,-13,'kirm'),(-10.5,-15,'keten'),(-22,-9,'sarr')))];dikme(22,14,5.2,.75);dikme(-92,-30,5.6,.8)
        for q in range(90):x,y=r.uniform(-90,34),r.uniform(-52,6);(kisi(x,y,hz(x,y),r.random()*6.3,q) if math.hypot(x,y)>4 and not(-118<x<-20 and y>-20) else 0)
        agac([(x,y,hz(x,y),r.uniform(3,5.5)) for x,y in((r.uniform(-150,60),r.uniform(-120,190)) for _ in range(130)) if not(-116<x<44 and -22<y<150) and math.hypot(x,y)>24])
        for q in range(46):x,y=r.uniform(110,420),r.uniform(-260,420);(T().kutu(x-24,x+24,y-15,y+15,-46,-42.9).ob(('yesil','hasir','ot')[q%3],15) if abs(x-205)>52 else 0)
    else:
        tiyatro(r);lahit(8.2,1.4,3.5);dikme(-14,-24,3.8) if 0 else None;t=T()   # agora kalıntıları
        for q in range(150):
            x,y=r.uniform(-84,36),r.uniform(-54,-4)
            if math.hypot(x-3,y)<8:continue
            s=r.uniform(.25,.65);tirtik(t,x-s*1.4,x+s*1.4,y-s,y+s,-.3,s*1.1,r,.07)
        for x0,y0,x1,y1 in((-60,-36,-10,-36),(-60,-36,-60,-14),(-10,-36,-10,-26),(-44,-24,-20,-24)):
            Lg=math.hypot(x1-x0,y1-y0);n=int(Lg/1.3)
            for q in range(n):
                if r.random()<.8:u=(q+.5)/n;X,Yy=x0+(x1-x0)*u,y0+(y1-y0)*u;tirtik(t,X-.6,X+.6,Yy-.55,Yy+.55,-.3,r.uniform(.4,1.3),r,.05)
        t.ob('kirec3',18);t=T();[(t.torna([(.42,-.2),(.42,.15),(.34,.2),(.32,r.uniform(1.,3.6))],-58+q*4.4,-33,14)) for q in range(11) if q not in(3,7)];t.ob('mer2',19)
        for q in range(60):   # akropol yıkıntıları
            x,y=r.uniform(-90,24),r.uniform(74,150);z=hz(x,y);t=T();w=r.uniform(2,5);tirtik(t,x-w,x+w,y-.5,y+.5,z-1,z+r.uniform(.8,2.2),r,.12);t.ob('kirec3',44)
        agac([(x,y,hz(x,y),r.uniform(3.5,7)) for x,y in((r.uniform(-170,70),r.uniform(-130,220)) for _ in range(330)) if not(-86<x<40 and -58<y<8) and math.hypot(x-TX,y-TY)>33 and math.hypot(x,y)>14]);otlar([(x,y,hz(x,y)) for x,y in((r.uniform(-110,44),r.uniform(-70,34)) for _ in range(3600)) if math.hypot(x-TX,y-TY)>30 and math.hypot(x,y)>2.6],r,.5)
        for q in range(26):x,y=r.uniform(-44,16),r.uniform(-26,-3);(bb.turist(x,y,hz(x,y),q,r.random()*6.3) if math.hypot(x,y)>4 else 0)
        for q in range(120):x,y=r.uniform(100,560),r.uniform(-320,600);(T().kutu(x-20,x+20,y-8,y+8,-46,-40.6).ob('cam_',15) if abs(x-205)>48 else 0)   # seralar
        for q in range(70):x,y=r.uniform(260,480),r.uniform(60,240);T().kutu(x-5,x+5,y-4,y+4,-46,-36).ob(('krem','beyaz','siva')[q%3],15);T().kutu(x-5.4,x+5.4,y-4.4,y+4.4,-36,-35).ob('kiremit',15)
def yuzc(x,y,z,g,b):
    t=L();[t.torna([(.001,-.011),(.011,0),(.001,.011)],s*b*.0185,-b*.0525,8) for s in(-1,1)];t.v=[(X,Y,Z+b*.922) for X,Y,Z in t.v]
    for s in(-1,1):t.kutu(*sorted((s*b*.008,s*b*.032)),-b*.0555,-b*.046,b*.9345,b*.9385)
    t.kutu(-b*.011,b*.011,-b*.0545,-b*.045,b*.8885,b*.8915);t.tasi(x,y,z,g).ob('sac',98)
def sac_ac(x,y,z,g,b,n0):
    import bmesh
    for o in OB[n0:]:
        if o.data.materials[0]!=M['sac']:continue
        bm=bmesh.new();bm.from_mesh(o.data);c,s=cos(g),sin(g);bmesh.ops.delete(bm,geom=[v for v in bm.verts if -(v.co.x-x)*s+(v.co.y-y)*c<b*.020 and v.co.z-z<b*.950],context='VERTS');bm.to_mesh(o.data);bm.free()
def kis(x,y,g,i,kol,b=1.68,z=0.,m=None,yk=True):n0=len(OB);insan(x,y,z,g,m or ('keten','kirm','mavi','krem','mor','sarr')[i%6],90+i%6,kol,b,0,.07,.98);sac_ac(x,y,z,g,b,n0);(yuzc(x,y,z,g,b) if yk else 0)
def denizci(x,y,z,g,i,kol,egik=0,b=1.72):
    t=L();e=lambda P:[(X,Yy*cos(egik)-max(0,Z-.8)*sin(egik) if Z>.8 else Yy,.8+(Z-.8)*cos(egik) if Z>.8 else Z) for X,Yy,Z in P]
    for s in(-1,1):kapsul(t,(s*.09,0,.86),(s*.12,s*.18,.06),.095,.085,10)
    t.tasi(x,y,z,g).ob('beyaz',90+i%6,False);t=L();[t.kutu(s*.12-.05,s*.12+.05,s*.18-.17,s*.18+.07,0,.09) for s in(-1,1)];t.tasi(x,y,z,g).ob('islik',90+i%6)
    t=L();t.torna([(.15,.80),(.17,.92),(.20,1.20),(.19,1.36),(.07,1.43)],0,0,14,lambda a,q:1-.28*abs(sin(a)));el=L()
    for s,(il,u) in zip((-1,1),kol):om=(s*.20,0,1.33);di=(s*.27,-il*.30,1.33+u*.32-.04);h=(s*.18,-il*.60,1.33+u*.62);kapsul(t,om,di,.062,.052);kapsul(t,di,h,.050,.040);kapsul(el,h,(h[0],h[1]-.05,h[2]+.02),.045,.038,8)
    t.v=e(t.v);t.tasi(x,y,z,g).ob(('lacivert','beyaz','lacivert','kirm')[i%4],90+i%6,False);el.torna([(.045,1.40),(.045,1.46)],0,0,10);el.torna([(.004,1.45),(.07,1.48),(.098,1.56),(.092,1.64),(.05,1.70),(.004,1.71)],0,-.01,14);el.v=e(el.v);el.tasi(x,y,z,g).ob('ten2',90+i%6,False)
    t=L();t.torna([(.20,1.655),(.20,1.67),(.105,1.68),(.10,1.76),(.01,1.775)],0,0,16);t.v=e(t.v);t.tasi(x,y,z,g).ob('hasir' if i%2 else 'islik',90+i%6)
YS_=lambda u:((-120+107*u,-190+153*u,96-81*u),(-26+14*u,20-6*u,2+4.5*u),31)
G=dict(gunes=(-.62,-.50,.60),guc=4.1,gg=.86)
if ad in('VS','GS','US'):
    p,h,f=YS_(0 if ad=='VS' else 1);kam(p,h,f,20000);genis(ad=='US')
    bitir(dict(mer=(0,0,0),kule=(0,-1,7.4),tiy=(TX,TY+14,5),kon=(-18,92,hz(-18,92)+8),ev=(-60,30,hz(-60,30)+4)),**G,YOL=YS_ if ad=='VS' and len(sys.argv)>4 else None)
elif ad in('KB','KE'):
    kam((-7.6,-16.5,1.75),(.3,0,4.6),62,20000);genis(ad=='KE',True)
    if ad=='KB':[bb.turist(x,y,0,i,g) for i,(x,y,g) in enumerate(((-2.9,-4.2,2.6),(-2.2,-4.9,2.9),(2.4,-3.6,-2.6),(-4.4,-2.2,1.9)))]
    else:
        for i,(x,y,g) in enumerate(((-3.0,-4.4,2.7),(-2.2,-4.9,2.9),(-1.2,-4.5,3.1),(1.1,-4.8,-2.9),(2.2,-4.0,-2.5),(-3.6,-3.2,2.2),(-4.6,-8.8,-.4),(3.6,-6.4,-1.8))):kis(x,y,g,i,(((.5,-.22),(.5,-.22)),((.55,.10),(.1,-.5)),((.1,-.5),(.45,-.1)))[i%3])
        t=T();[t.torna([(.10,.42),(.16,.55),(.17,.70),(.08,.86),(.11,.92)],x,-2.05,14) for x in(-1.2,-.6,.7,1.3)];t.ob('kirm',50);t=T();[kapsul(t,(x+.2*cos(q),-2.1+.1*sin(q),.46),(x+.3*cos(q),-2.15+.1*sin(q),.50),.05,.05,7) for x in(-.1,.1) for q in range(6)];t.ob('sarr',50)
    bitir(dict(ust=(0,-1.05,8.5),kab=(-.2,-1.05,7.3),gov=(0,-1.05,4.2),alt=(-1.9,-1.9,.2),tepe=(-1.7,-1.7,ZT),dip=(-2.6,-2.3,.0),lah=(8.2,0,6)),gunes=(-.70,-.55,.48),guc=4.2,gg=.95)
elif ad in('OD','OA'):
    kam((-2.5,-4.3,16.2),(.0,.12,6.9),62,20000);arazi();r=random.Random(3);kule(True,ad=='OD',150,True)
    for i in range(40):x,y=r.uniform(-90,-20),r.uniform(22,90);lev(x,y,i)
    for i in range(30):x,y=r.uniform(-12,38),r.uniform(20,90);lev(x,y,60+i)
    if ad=='OA':
        T().kutu(-.86,.86,-.86,.86,5.38,6.52).ob('kirec3',60);t=L();kapsul(t,(-.62,.12,6.70),(.46,.12,6.72),.17,.23,16);kapsul(t,(.50,.12,6.73),(.70,.12,6.74),.12,.12,14);n0=len(OB);t.ob('keten',61,False);t=T();[kapsul(t,(x,-.12,6.62),(x,.36,6.62),.012,.012,6) for x in()];[t.kutu(x-.02,x+.02,-.13,.37,6.55,6.945) for x in(-.40,-.12,.16,.40)];t.ob('kirm',61)
        t=T();[t.torna([(.05*s,6.52),(.10*s,6.62),(.11*s,6.72),(.05*s,6.84),(.07*s,6.88)],x,y,16) for x,y,s in((-.6,-.5,1.1),(-.35,-.6,.9),(.62,-.55,1.))];t.ob('kirm',62);t=T();t.torna([(.05,6.52),(.17,6.56),(.18,6.58),(.05,6.57)],.12,-.55,18).ob('sarr',63);T().kutu(-.7,-.2,.52,.78,6.52,6.76).ob('ahs',64)
    bitir(dict(kapak=(-.3,-1.4,8.6),delik=(0,-1.05,7.1),olu=(0,.1,6.9),sir=(-1.05,.3,7.3),ic=(0,0,6.8),kadin=(-.7,-1.05,7.3)),gunes=(-.30,-.62,1.05),guc=3.7,gg=1.05)
elif ad in('RL','RK','DL'):
    if ad=='DL':kam((-.5,-2.6,.62),(0,0,.50),50,200)
    else:kam((.52,-2.55,.58),(.58,0,.53),70,200)
    k=yuz_siren(600) if ad!='DL' else yuz_kapi(420);k.ob(MB if ad!='RK' else MC,22,0,0,0,puruz=.0005 if ad!='RK' else .0009);m='kirec3' if ad!='RK' else 'kirec'
    T().kutu(-2,2,-.10,.5,1.022,1.33).kutu(-2,2,-.30,.5,1.329,1.7).kutu(-2,2,-.5,.5,1.699,2.6).ob(m,30);T().kutu(-1.05,1.05,-.0,.5,-2.6,-.003).ob(m,21);r=random.Random(2)
    if ad=='RK':
        t=T();[tirtik(t,x-.05,x+.05,-.016,.0,z-.03,z+.03,r,.012) for x,z in((.2,-.2),(.7,-.5),(.95,-.16),(.4,-.72))];t.ob('kirec2',31)
    ob('gk',[(-90,60,-40),(90,60,-40),(90,60,-3),(-90,60,-3)],[(0,1,2,3)],'tepe23',9)
    bitir(dict(delik=(0,0,.35),inek=(0,0,.8),yuz=(.72,0,.90),cocuk=(.86,-.02,.62),kanat=(.42,0,.90),mavi=(.36,0,.35),sag=(.65,0,.55)),gunes=(-.80,-.42,.46),guc=3.7,gg=.85)
elif ad=='DZ':   # 1842: kapak indiriliyor
    kam((-9.4,-18.6,4.2),(.3,-1.6,5.6),42,20000);arazi();r=random.Random(6);lahit(8.2,1.4,3.5);kule(False,False,90,True,(1,0,1,1));yuz_siren(150).ob(MU_,24,.4,-7.0,.10,-.32,.16)
    kapak_(.1,-3.3,8.1,'kirec',30,.16);t=T();A=(.1,-2.6,13.6)
    for q in((-5.2,-4.8,0),(5.4,-4.4,0),(.4,4.4,0),(-4.4,2.6,0)):kapsul(t,q,A,.17,.12,10)
    t.ob('ahs',70,False);t=T();[kapsul(t,(.1+a*1.55,-3.3+b*1.5,8.5+b*.25),(.1,-2.9,11.2),.035,.035,6) for a in(-1,1) for b in(-1,1)];[kapsul(t,(.0+e,-2.8,11.3),(.0+e,-2.65,13.4),.03,.03,6) for e in(-.08,.08,.0)]
    kapsul(t,(.1,-2.6,13.3),(-5.5,-8.2,1.32),.035,.035,6);kapsul(t,(-5.5,-8.2,1.32),(-4.3,-12.9,1.26),.035,.035,6);t.ob('halat',71,False);t=T();[kapsul(t,(.1-.16,-2.75+e*.02,z),(.1+.16,-2.75+e*.02,z),.17,.17,12) for z,e in((11.4,0),(13.2,0))];t.ob('ahs2',72,False)
    d=(-.70,-.715)   # halat çekenler
    for i in range(5):x,y=-5.0-i*.02+i*(-.0),0;u=i*1.05;X,Yy=-5.55+u*.25+.0,-8.35-u*.95;denizci(X+.22*(-1)**i,Yy,0,-2.35 if 0 else 2.4,i,((.75,.05+.0*i),(.62,-.05)),-.22)
    t=T();P=[(-6.2,-9.0,1.35),(-5.35,-8.75,1.32),(-5.2,-10.2,1.25),(-4.9,-12.0,1.2)];tel(t,P[1:],.035,.035,6) if 0 else None
    for x,y,g in((-1.8,-5.6,.2),(3.6,-4.6,-.3),(4.6,-3.0,.5)):   # sandıklar
        u=L();u.kutu(-1.1,1.1,-.35,.35,0,1.15);u.tasi(x,y,.02,g).ob('ahs',73);u=L();[u.kutu(-1.13,1.13,-.38,-.34,q,q+.14) for q in(.08,.9)];[u.kutu(q-.07,q+.07,-.38,-.34,.05,1.12) for q in(-1.02,0,1.02)];u.tasi(x,y,.02,g).ob('ahs2',74)
    denizci(-1.0,-6.6,0,2.6,1,((.6,.2),(.2,-.5)));denizci(2.3,-6.6,0,-2.0,2,((.2,.8),(.1,-.5)));denizci(-3.9,-3.4,0,-1.9,3,((.6,.05),(.6,.05)));denizci(3.6,-6.5,0,-2.9,4,((.55,-.2),(.55,-.2)),-.35)
    t=T();[kapsul(t,(-2.0+e,-2.1-.0,0),(-1.45+e,-1.2,Z2),.05,.045,7) for e in(0,.5)];[kapsul(t,(-2.0+.55*q/16,-2.1+.9*q/16,Z2*q/16),(-1.5+.55*q/16,-2.1+.9*q/16,Z2*q/16),.03,.03,6) for q in range(1,16)];t.ob('ahs',75)
    agac([(x,y,hz(x,y),r.uniform(3.5,7)) for x,y in((r.uniform(-60,70),r.uniform(12,120)) for _ in range(150))]);otlar([(x,y,0) for x,y in((r.uniform(-16,16),r.uniform(-17,12)) for _ in range(700)) if math.hypot(x,y)>2.6],r,.28)
    bitir(dict(kapak=(.1,-4.8,8.6),mer=(.4,-7.1,.6),den=(-5.4,-9.2,1.6),san=(-1.8,-5.9,.9)),gunes=(-.60,-.62,.58),guc=4.0,gg=.95)
elif ad=='GM':   # mermerleri taşıyan yelkenli
    kam((-34,-52,11),(1.5,0,12.5),47,20000);ob('dn',[(-6000,-300,0),(6000,-300,0),(6000,5200,0),(-6000,5200,0)],[(0,1,2,3)],'deniz2',8);r=random.Random(5)
    t=T();[(lambda x,y,w:t.v.extend([(x-w,y-.12,.03),(x+w,y-.05,.03),(x+w*.5,y+.12,.06),(x-w*.5,y+.12,.06)]) or t.f.append((len(t.v)-4,len(t.v)-3,len(t.v)-2,len(t.v)-1)))(r.uniform(-70,70),r.uniform(-24,170),r.uniform(.3,1.1)) for _ in range(420)];t.ob('kopuk',7)
    N1,N2=26,9;S0=[]   # gövde kesitleri
    for i in range(N1+1):
        u=i/N1;x=-17+34*u;b=4.3*(1-abs(2*u-1.04)**3.2)**.7 if abs(2*u-1.04)<1 else .02;b=max(b,2.6*(1-u)*(u<.12)*1. if u<.12 else .05);zt=4.6+1.5*(2*u-1)**2+(.5 if u>.9 else 0);S0.append([(x+(1.4*(j/N2) if u>.9 else 0)*(u-.9)*10,b*min(1,(j/N2*1.25+.08))**.5,-1+(zt+1)*j/N2) for j in range(N2+1)])
    for m,j0,j1,p in(('bakir',0,2,20),('gov',2,6,21),('serit',6,7,22),('gov',7,9,23)):
        t=T()
        for sg in(-1,1):
            n=len(t.v);w=j1-j0+1;t.v+=[(P[j][0],sg*P[j][1],P[j][2]) for P in S0 for j in range(j0,j1+1)];t.f+=[(n+i*w+j,n+(i+1)*w+j,n+(i+1)*w+j+1,n+i*w+j+1) for i in range(N1) for j in range(w-1)]
        t.ob(m,p,False)
    t=T();t.v=[(P[8][0],s*P[8][1],P[8][2]) for P in S0 for s in(-1,1)];t.f=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(N1)];t.ob('ahs',24);t=T();t.kutu(-17.1,-16.6,-2.4,2.4,2.4,6.2);t.ob('gov',23);t=T();[t.kutu(-17.16,-17.08,q-.35,q+.35,3.8,4.9) for q in(-1.6,-.5,.6,1.7)];[t.kutu(-9+q*3.4,-8.3+q*3.4,-4.45,-4.0,3.0,3.7) for q in()];t.ob('serit',25)
    dk=T();sr=T();yl=T();ip=T()
    for x,H_ in((-10.5,21),(1.,26),(11.,23.5)):
        kapsul(dk,(x,0,3),(x-.5,0,H_),.30,.13,10)
        for z,w,hh in((H_*.30,7.0,5.4),(H_*.56,5.6,5.0),(H_*.79,4.0,3.5)):
            yz=z+hh;c,s=cos(-.72),sin(-.72);kapsul(sr,(x-w*c,-w*s,yz),(x+w*c,w*s,yz),.12,.12,8);n=len(yl.v);NU,NV=10,7;wb=w*1.12
            for a in range(NV+1):
                for b in range(NU+1):v,uu=a/NV,2*b/NU-1;W2=(w*.94*(1-v)+wb*v);bl=-1.9*sin(pi*min(1,v*.8+.1))*(1-uu*uu*.8);yl.v.append((x+W2*uu*c+bl*s,W2*uu*s-bl*c,yz-.15-hh*v))
            yl.f+=[(n+a*(NU+1)+b,n+a*(NU+1)+b+1,n+(a+1)*(NU+1)+b+1,n+(a+1)*(NU+1)+b) for a in range(NV) for b in range(NU)]
        [kapsul(ip,(x-1.5+q*1.,sg*4.,5),(x-.4,0,H_*.62),.045,.03,5) for q in range(4) for sg in(-1,1)]
    kapsul(dk,(16,0,6),(25,0,9.4),.24,.10,9);[kapsul(ip,(24-q*3,0,9.2-q*1.2),(10.6,0,(23,17,11)[q]),.04,.04,5) for q in range(3)];yl.v+=[(23.5,0,9.2),(17.5,0,7.4),(11.6,-1.2,19)];yl.f.append((len(yl.v)-3,len(yl.v)-2,len(yl.v)-1));kapsul(sr,(-10.6,0,7),(-19.5,0,8.6),.14,.10,8);n=len(yl.v);yl.v+=[(-10.8,0,7.4),(-19,-.8,8.9),(-17.4,-1.2,15.5),(-10.9,0,13.5)];yl.f.append((n,n+1,n+2,n+3));dk.ob('ahs2',30,False);sr.ob('ahs2',31,False);yl.ob('yelken',32,False);ip.ob('ahs2',33)
    t=T();u=T()   # güvertedeki sandıklar
    for x,y in((-5.5,-1.6),(-2.6,-1.4),(4.4,-1.7),(7.0,-1.2)):t.kutu(x-1.1,x+1.1,y-.6,y+.6,4.3,6.4);[u.kutu(x-1.13,x+1.13,y-.63,y-.59,q,q+.18) for q in(4.7,6.1)];[u.kutu(x+q-.08,x+q+.08,y-.63,y-.59,4.3,6.4) for q in(-1,0,1)]
    t.ob('ahs',34);u.ob('ahs2',35);[denizci(x,-2.4,4.6,r.random()*6,i,((.3,-.3),(.3,-.3))) for i,x in enumerate((-13,-8,-.4,2.4,9.4,12.6))]
    v=[];n=150   # Likya kıyısı
    for i in range(n):x=-2600+i*36;h=max(0,gn(i*.06,3,2)+.55)*330+60*gn(i*.2,1,4);v+=[(x,1500,-5),(x,1500,20+max(0,h))]
    ob('ky',v,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n-1)],'tepe',9)
    bitir(dict(san=(-2.6,-2.0,6.),gemi=(0,0,8),yel=(1,0,20)),gunes=(-.60,-.60,.52),guc=3.9,gg=.95)
