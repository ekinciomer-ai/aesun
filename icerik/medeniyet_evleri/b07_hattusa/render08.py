"""Bölüm 7 · Hattuşa. V8 bugün geniş, U8 MÖ 1250 geniş, F8 yangın ve göç, R8 bugün Aslanlı Kapı, D8 kapı tamam, K8 aslan yakın, W8 sur, A8 Büyük Tapınak ve depolar, P8 kil tablet.
Bakış kuzeyden güneye: +y güney, +x batı. Şehir ölçeği sıkıştırılmıştır (temsilî)."""
from ortak import *
M['kerpic']=mat('kerpic',(.78,.60,.40),.95,o=.35);M['siva8']=mat('siva8',(.86,.72,.52),.95,o=.3);M['dam']=mat('dam',(.70,.56,.38),.95,o=.4);M['bazalt']=mat('bazalt',(.56,.52,.45),.9,o=.6);M['bazalt2']=mat('bazalt2',(.46,.43,.38),.9,o=.8);M['aslan']=mat('aslan',(.66,.60,.50),.9,o=.7);M['kil']=mat('kil',(.66,.44,.27),.9,o=1.5);M['kil2']=mat('kil2',(.27,.15,.08),.95,o=2);M['kup']=mat('kup',(.70,.38,.20),.85,o=1.);M['taban']=mat('taban',(.74,.64,.48),.95,o=.2);M['bronz']=mat('bronz',(.66,.44,.16),.4);M['tas8']=mat('tas8',(.70,.63,.52),.9,o=.6)
karis('bozkir8',(.64,.55,.28),(.43,.48,.19),.03);karis('bozkir9',(.64,.55,.30),(.46,.49,.20),.18);karis('sokak8',(.72,.58,.38),(.66,.55,.32),.05)
G8=dict(gunes=(-.50,-.60,.60),guc=4.2,gg=.85)
def mazgal(t,x0,x1,y0,y1,z,h=1.15,w=1.05,ar=.55,ic=True):   # yuvarlak tepeli Hitit mazgalları, dikdörtgen çevresinde
    def sira(a,b,sab,eks):
        n=max(1,int((b-a)/(w+ar)));pay=(b-a-n*w)/(max(1,n-1)) if n>1 else 0
        for i in range(n):
            c0=a+i*(w+pay);k=len(t.v);pr=[(c0,z),(c0,z+h*.55),(c0+w*.16,z+h*.82),(c0+w*.5,z+h),(c0+w*.84,z+h*.82),(c0+w,z+h*.55),(c0+w,z)]
            for d in(-.22,.22):t.v+=[(p,sab+d,q) if eks=='x' else (sab+d,p,q) for p,q in pr]
            m=7;t.f+=[tuple(k+j for j in range(m)),tuple(k+m+j for j in reversed(range(m)))]+[(k+j,k+(j+1)%m,k+m+(j+1)%m,k+m+j) for j in range(m)]
    sira(x0,x1,y0+.23,'x');sira(x0,x1,y1-.23,'x');sira(y0+.6,y1-.6,x0+.23,'y');sira(y0+.6,y1-.6,x1-.23,'y')
def orgu(t,x0,x1,y,z0,z1,r,dep=.5,b=(.9,1.7),e=.05,ust=None):   # iri taş örgü ön yüzü (y sabit, dışarı -Y); ust(x): üst sınır
    z=z0
    while z<z1-.1:
        h=min(z1-z,r.uniform(.75,1.15));x=x0
        while x<x1-.05:
            w=min(x1-x,r.uniform(*b));w=x1-x if x1-x-w<.45 else w
            if ust is None or z+h*.6<ust(x+w/2):tirtik(t,x+.02,x+w-.02,y-r.uniform(.0,.09),y+dep,z+.015,z+h-.015,r,e)
            x+=w
        z+=h
def aslan8(x,y,z,s,ayna,pid,m='aslan',vx=.035,kirik=False):   # kapı taşından çıkan aslan önü; yüz -Y. Baş ve yele tek parça oyma yüzey
    J=lambda a,b,c:(x+ayna*a*s,y-b*s,z+c*s);G=lambda u,q:math.exp(-(u/q)**2);t=T()
    for a in(-.33,.33):   # ön ayaklar
        tel(t,[J(a,.34,1.15),J(a,.46,.60),J(a,.48,.16)],.23*s,.17*s,14);kapsul(t,J(a,.44,.10),J(a,.78,.10),.18*s,.17*s,14);[kapsul(t,J(a+q*.10,.74,.10),J(a+q*.105,.93,.07),.066*s,.055*s,9) for q in(-1,0,1)]
    yontu(t,m,pid,vx*s)
    def yuzey(f,NA,NB,mal,cx,cy,cz):   # f(kutupsal açı th, eksenden açı ph) -> yarıçap; eksen -Y
        g=T()
        for j in range(NB+1):
            ph=.001+(pi*.80)*j/NB
            for i in range(NA):
                th=2*pi*i/NA;X,Z,Y=sin(ph)*cos(th),sin(ph)*sin(th),cos(ph);R=f(th,ph,X,Z);g.v.append(J(cx+R*X,cy+R*Y,cz+R*Z))
        g.f=[(j*NA+i,j*NA+(i+1)%NA,(j+1)*NA+(i+1)%NA,(j+1)*NA+i) for j in range(NB) for i in range(NA)];g.ob(mal,pid,False)
    def govde(th,ph,X,Z):   # göğüs: dikey tutamlarla oyulmuş blok
        k=(abs(X/.60)**3+abs(Z/.72)**3+abs(cos(ph)/.62)**3)**(-1/3);sira=(Z*k*5.2)%1;kol=int(math.floor(Z*k*5.2));return k*(1+(.030*abs(sin(X*k*15+kol*1.57))-.028*G(sira,.16))*min(1,max(0,cos(ph)+.35)*2))
    yuzey(govde,150,130,m,0,.02,1.42)
    def yele(th,ph,X,Z):   # iki kat, ucu kıvrık tutamlı yele
        kat_=0 if ph<1.12 else 1;u=(ph-(.62 if kat_==0 else 1.12))/.5;n=26 if kat_==0 else 30;d=abs(sin(n/2*th+(.5*pi if kat_ else 0)+.35*sin(u*3)));return (.60 if kat_==0 else .72)*(1+.035*u)*(1-.055*(1-d)**2-.05*G(u,.10))*(1 if Z>-.6 else 1-.10*(-.6-Z))
    yuzey(yele,260,120,m,0,.22,2.06)
    def yuz(th,ph,X,Z):   # X yana, Z yukarı: yüz düzlemi
        r=.50-.05*G(ph-1.3,.4);on=1 if ph<1.5 else 0
        r+=on*(.17*G(X,.36)*G(Z+.16,.30)+.055*G(X,.10)*G(Z-.02,.10)+.045*G(X,.10)*G(Z-.24,.20))
        for q in(-1,1):r+=on*(.045*G(X-q*.15,.12)*G(Z+.12,.10)-.075*G(X-q*.36,.15)*G(Z-.22,.11)+.070*G(X-q*.36,.20)*G(Z-.41,.07)+.04*G(X-q*.60,.18)*G(Z+.10,.25)-.020*G(X-q*.055,.03)*G(Z-.02,.03))
        ag=G(Z+.34+.10*X*X,.075)*(1 if abs(X)<.34 else G(abs(X)-.34,.06));r+=on*(-.24*ag+.10*G(X,.24)*G(Z+.52,.10))
        for q in(-1,1):   # bıyık çizgileri
            for e in(-.05,.02,.09):r-=on*.012*G(Z+.14+e-.15*(abs(X)-.25),.014)*(1 if .24<q*X<.46 else 0)
        return r
    yuzey(yuz,240,190,m,0,.40,2.06);k=T();w=T()
    for q in(-1,1):kapsul(k,J(q*.215,.845,2.185),J(q*.215,.875,2.185),.058*s,.050*s,14);kapsul(w,J(q*.215,.80,2.185),J(q*.215,.852,2.185),.085*s,.080*s,16);kapsul(w,J(q*.105,.90,1.955),J(q*.108,.91,1.868),.026*s,.010*s,8);t=T();kapsul(t,J(q*.45,.34,2.50),J(q*.50,.40,2.60),.13*s,.12*s,14);t.ob(m,pid,False)
    k.kutu(*sorted((x-.24*s,x+.24*s)),*sorted((y-.70*s,y-.60*s)),z+1.80*s,z+1.96*s);k.ob('koyu',pid,False);w.ob('beyaz8',pid,False)
def asker(x,y,z,g,pid):   # sivri külahlı, mızraklı Hitit askeri
    insan(x,y,z,g,'k2',pid,((.7,.1),(.15,-.5)),1.68,0,.08,.62);t=L();t.torna([(.10,1.55),(.115,1.58),(.075,1.78),(.01,2.02)],0,0,12);kapsul(t,(-.32,-.36,.0),(-.32,-.36,2.35),.022,.022,6);t.torna([(.004,2.3),(.05,2.42),(.004,2.68)],-.32,-.36,7);t.tasi(x,y,z,g).ob('bronz',pid)
REN=('k1','k4','ahsap','k3','k2','k1')
def halk8(P):
    for i,(x,y,z,g) in enumerate(P):insan(x,y,z,g,REN[i%6],90+i%6,(((.15,-.5),(.1,-.5)),((.8,.0),(.1,-.5)),((.5,-.2),(.5,-.2)))[i%3],1.60+.03*(i%4),0,.10,.95 if i%2 else .62)
def kagni(x,y,z,g,pid=88):   # dolu tekerlekli öküz arabası
    t=L();t.kutu(-1.,1.,-1.5,1.5,.75,.9);[t.kutu(s*1.-.05,s*1.+.05,-1.5,1.5,.9,1.45) for s in(-1,1)];kapsul(t,(0,-1.4,.8),(0,-4.4,1.05),.07,.06,7)
    for s in(-1,1):
        n=len(t.v);t.torna([(.004,-.06),(.68,-.06),(.68,.06),(.004,.06)],0,0,20);t.v[n:]=[(s*1.18+c,b,.68+a) for a,b,c in t.v[n:]]
    t.tasi(x,y,z,g).ob('ahsap',pid);t=L();[t.torna([(.1,.9),(.34,1.15),(.30,1.6),(.14,1.8)],a,b,12) for a in(-.45,.45) for b in(-.9,0,.9)];t.tasi(x,y,z,g).ob('kup',pid,False);t=L()
    for s in(-1,1):   # öküzler
        q=s*.62;kapsul(t,(q,-2.3,1.0),(q,-3.7,1.05),.36,.34,12);kapsul(t,(q,-3.7,1.2),(q,-4.35,1.35),.22,.17,10);[kapsul(t,(q+a,b,.9),(q+a,b,.05),.10,.07,7) for a in(-.18,.18) for b in(-2.45,-3.55)];[kapsul(t,(q+a*.12,-4.2,1.5),(q+a*.42,-4.3,1.75),.045,.02,6) for a in(-1,1)]
    t.tasi(x,y,z,g).ob('deri8',pid,False)
M['beyaz8']=mat('beyaz8',(.72,.66,.54));M['saz8']=mat('saz8',(.78,.64,.34),o=3);M['deri8']=mat('deri8',(.46,.29,.17),o=1.5)
def zemin8(m,r,hz,X=(-70,70),Y=(-60,90),n=100,mm=6):
    v=[];
    for j in range(n):
        for i in range(n):x=X[0]+(X[1]-X[0])*i/(n-1);y=Y[0]+(Y[1]-Y[0])*j/(n-1);v.append((x,y,hz(x,y)))
    ob('z',v,[(j*n+i,j*n+i+1,j*n+n+i+1,j*n+n+i) for j in range(n-1) for i in range(n-1)],m,mm,False)
# --- Aslanlı Kapı: duvar y=0 düzleminde, dışarısı -Y; geçit |x|<1.7
KX=1.75;TK=lambda u:2.9+2.4*u   # iç yüz yukarı doğru daralır (parabol kemer)
def kemer(t,y0,y1,ztop,z1=5.3,z0=0,xd=3.1):   # parabol açıklıklı blok
    n=16;P=[(KX*1.0*math.sqrt(max(0,1-(i/n)**1.7)),z1*i/n) for i in range(n+1)]
    for s in(-1,1):
        k=len(t.v)
        for y in(y0,y1):t.v+=[(s*a,y,b) for a,b in P]+[(s*xd,y,b) for a,b in P]
        m=n+1
        for i in range(n):t.f+=[(k+i,k+i+1,k+m+i+1,k+m+i),(k+2*m+i,k+3*m+i,k+3*m+i+1,k+2*m+i+1),(k+i,k+2*m+i,k+2*m+i+1,k+i+1),(k+m+i,k+m+i+1,k+3*m+i+1,k+3*m+i)]
    t.kutu(-xd,xd,y0,y1,z1-.001,ztop)
hk=lambda x,y:.18*noise.noise(Vector((x*.12,y*.12,3)))*min(1,max(0,abs(x)-3)/5)-max(0,-y-7)*.10+max(0,y-16)*.05-.03
def kapi8(yeni,r):
    # kapı söveleri: iki dev taş; dış yüzünde aslan
    for s in(-1,1):
        t=T();n=10
        P=[(KX*math.sqrt(max(0,1-(i/n*.74)**1.7)),5.3*.74*i/n) for i in range(n+1)];top=1. if yeni else (.93 if s>0 else .80);m=[p for p in P if p[1]<=5.3*.74*top+.01];k=len(t.v);w=s*3.15
        for y in(-.95,.75):t.v+=[(s*a,y,b) for a,b in m]+[(w,y,m[-1][1]+(0 if yeni else -.35)),(w,y,0)]
        q=len(m)+2;t.f+=[tuple(k+j for j in range(q)),tuple(k+q+j for j in reversed(range(q)))]+[(k+j,k+(j+1)%q,k+q+(j+1)%q,k+q+j) for j in range(q)];t.ob('aslan',30+(s>0));aslan8(s*2.44,-.78,.0,1.2,s,32+(s>0),'aslan',.020)
    if yeni:t=T();kemer(t,-.93,.73,6.6,5.3);t.v=[(x,y,max(z,3.93)) for x,y,z in t.v];t.ob('bazalt',34)
    for s in(-1,1):   # iki yandaki kuleler ve sur
        t=T();a,b=sorted((s*3.2,s*13.2));zu=4.2;kal=(lambda x:zu) if yeni else (lambda x:2.9+1.2*noise.noise(Vector((x*.23,s*5,2)))-(abs(x)-3)*.03)
        orgu(t,a,b,-4.6,0,4.2,r,.9,(1.1,2.3),.06,kal)   # kule ön yüzü
        z=0
        while z<4.1:   # kulenin geçide bakan yanı
            h=r.uniform(.75,1.1);y=-4.5
            while y<-.95:
                w=min(-.95-y,r.uniform(1.,1.8))
                if z+h*.6<(kal(s*3.4)):q=sorted((s*3.2,s*4.1));tirtik(t,q[0]-.03,q[1],y+.02,y+w-.02,z+.015,z+h-.015,r,.05)
                y+=w
            z+=h
        a2,b2=sorted((s*13.2,s*46));orgu(t,a2,b2,-1.2,-.4,3.6,r,.9,(1.1,2.3),.06,(lambda x:3.6) if yeni else (lambda x:1.9+1.4*noise.noise(Vector((x*.16,s*8,2)))));t.ob('bazalt',36+(s>0));T().kutu(a+.1,b-.1,-4.2,5.5,-1,4.15 if yeni else 1.5).kutu(a2,b2,-.9,3.,-1,3.55 if yeni else 1.2).ob('bazalt2',38+(s>0))
        if yeni:
            t=T();t.kutu(a+.12,b-.12,-4.45,5.4,4.18,11.6);[t.kutu(a+.05,b-.05,-4.52,5.47,zz,zz+.16) for zz in(7.2,11.45)];mazgal(t,a+.02,b-.02,-4.55,5.5,11.6,1.3);t.ob('kerpic',40+(s>0));t=T();[t.kutu(a+1.2+i*1.25,a+1.45+i*1.25,-4.85,-4.4,11.0,11.22) for i in range(7)];t.ob('ahsap',42);t=T();[t.kutu(a+q-.35,a+q+.35,-4.5,-4.40,8.6,9.8) for q in(2.7,7.3)];t.ob('koyu',42)
            t=T();t.kutu(a2,b2,-1.05,2.8,3.58,8.2);mazgal(t,a2,b2,-1.1,2.85,8.2,1.2);[t.kutu(a2,b2,-1.12,2.8,zz,zz+.14) for zz in(6.,8.05)];t.ob('kerpic',44+(s>0));X=s*32;t=T().kutu(X-4.5,X+4.5,-4.2,5,3.4,11.);mazgal(t,X-4.6,X+4.6,-4.3,5.1,11.,1.3);t.ob('kerpic',46+(s>0));t=T();orgu(t,X-4.6,X+4.6,-4.3,-.8,3.6,r,.9,(1.1,2.3),.06);t.kutu(X-4.5,X+4.5,-3.6,1,-1,3.5).ob('bazalt',48+(s>0))
    if yeni:t=T().kutu(-3.25,3.25,-.85,5.4,6.58,10.2);mazgal(t,-3.25,3.25,-.9,5.45,10.2,1.25);t.kutu(-3.25,3.25,-.92,5.4,8.3,8.46).ob('kerpic',50);t=T();[t.kutu(-2.9+i*.9,-2.7+i*.9,-1.25,-.8,9.6,9.82) for i in range(7)];t.ob('ahsap',42)
if ad in('R8','T8','D8','K8'):
    yeni=ad in('D8','K8');r=random.Random(8)
    if ad=='K8':kam((.3,-7.4,2.25),(2.05,-.9,2.2),43)
    else:kam((-7.5,-24.5,6.2),(.3,0,3.5),33)
    kapi8(yeni,r);zemin8('sokak8' if yeni else 'bozkir9',r,hk)
    v=[(-1.7,-60,-3.),(1.7,-60,-3.)];w=T();N=40   # kapıya çıkan yol
    for i in range(N):
        k=len(w.v)
        for u in(i/N,(i+1)/N):y=-50+66*u;x=6*max(0,(-y-10)/40)**1.6*-1;z=hk(x+4,y) if 0 else -max(0,-y-7)*.10+max(0,y-16)*.05+.05;w.v+=[(x-2.1,y,z),(x+2.1,y,z)]
        w.f.append((k,k+1,k+3,k+2))
    w.ob('taban',14);daglar(-45)
    if yeni:
        t=T()   # içerideki evler
        for x,y,w_,d,h in((-9,18,9,8,6),(3,24,10,9,7.5),(13,17,8,8,5.5),(-20,24,9,9,6.5),(24,26,10,9,7)):t.kutu(x-w_/2,x+w_/2,y-d/2,y+d/2,-1,h).kutu(x-w_/2-.15,x+w_/2+.15,y-d/2-.15,y+d/2+.15,h-.4,h+.35)
        t.ob('siva8',52)
        if ad=='D8':
            for x,y,g in((-3.9,-6.,.2),(3.9,-6.,-.2),(-1.3,.2,0)):asker(x,y,hk(x,y)+.05,g,96)
            for s in(-1,1):[asker(s*(5+i*3.),-3.7,11.6,0,96) for i in range(3)]
            kagni(-1.9,-13.5,-.65,pi+.12);halk8([(1.4,-9,-.15,2.9),(2.3,-10.5,-.3,3.1),(-5.8,-12.5,-.5,2.5),(4.6,-13,-.6,-2.6),(.4,-4,.05,3.1),(-.6,-17,-1.0,3.),(6.5,-9.5,-.2,.8),(7.2,-10.2,-.3,-2.2),(-8.6,-9.4,-.2,1.),(.6,2.5,.05,.2)])
        else:halk8([(-.2,.9,.05,.2)])
    else:
        P=[];
        for _ in range(2300):
            x,y=r.uniform(-34,34),r.uniform(-30,40)
            if abs(x+.0)<2.4 or (abs(x)<13.3 and -5.4<y<5.6) or (-2<y<3.2):continue
            P.append((x,y,hk(x,y)))
        otlar(P,r,.6);t=T()
        for _ in range(170):
            x,y=r.uniform(-26,26),r.uniform(-20,22)
            if abs(x)<2.6 or (abs(x)<13.4 and -5.6<y<5.8):continue
            s=r.uniform(.12,.7);tirtik(t,x,x+s*1.5,y,y+s,hk(x,y)-.1,hk(x,y)+s*.6,r,.05)
        for s in(-1,1):
            for _ in range(70):x=s*r.uniform(3.6,45);y=r.uniform(-3.5,4.8) if abs(x)<13 else r.uniform(-.7,2.6);q=r.uniform(.3,.9);z=1.45 if abs(x)<13 else 1.15;tirtik(t,x-q*.7,x+q*.7,y,y+q,z-.1,z+q*.5,r,.06)
        t.ob('bazalt',35);agac([(r.uniform(-60,60),r.uniform(34,80),1,r.uniform(4,7)) for _ in range(16)])
        if ad=='T8':   # 1834: gezgin, iki yerli rehber ve yük katırı
            M['kot']=M['ahsap'];M['k1']=M['kir'];M['beyaz']=M['kerpic']   # 1834: kahverengi yün giysi
            for x,y,g,i in((-.6,-8.2,pi+.1,5),(.9,-9.4,pi-.2,19),(3.2,-11.2,pi+.4,13)):bb.turist(x,y,hk(x+4,y)+.05,i,g)
            t=L();kapsul(t,(0,.6,1.05),(0,-.6,1.08),.27,.25,12);kapsul(t,(0,-.6,1.2),(0,-1.05,1.55),.15,.11,10);kapsul(t,(0,-1.0,1.55),(0,-1.42,1.38),.12,.08,10);[kapsul(t,(a,-1.02,1.62),(a*1.5,-1.0,1.88),.04,.02,6) for a in(-.07,.07)];[kapsul(t,(a,b,.95),(a,b,.04),.08,.05,7) for a in(-.14,.14) for b in(-.52,.52)];t.tasi(4.6,-12.,hk(8,-12)+.03,pi+.3).ob('ahsap',93,False);t=L();[t.kutu(*sorted((q*.26,q*.60)),-.35,.4,.75,1.25) for q in(-1,1)];t.tasi(4.6,-12.,hk(8,-12)+.03,pi+.3).ob('k1',93)
        else:
            for i,(x,y,g) in enumerate(((-1.0,-7.5,pi+.1),(.2,-8.2,pi-.2),(4.6,-9.3,pi+.4),(5.5,-9.8,pi),(-6.2,-11,2.7),(.7,3.5,.1),(1.5,-13,pi))):bb.turist(x,y,hk(x+4,y)+.05,i,g)
    NK8=dict(aslansol=(-2.44,-1.9,2.5),aslansag=(2.44,-1.9,2.5),kemer=(0,-.9,5.3),mer=(0,-1,.2),kule=(8,-4.5,10),tepe=(0,0,9),yel=(1.75,-1.3,2.9),agiz=(2.44,-2.0,2.1),duvar=(8,-4.6,2.2),kerpic=(-8,-4.5,8))
    def YD(u):a=rad(-112+34*u);R=25.5-5*u;return ((R*cos(a),R*sin(a),6.8-3.0*u),(.0,0,3.6),33)
    bitir(NK8,**(dict(gunes=(-.62,-.55,.56),guc=4.0 if ad!='K8' else 3.0,gg=.85 if ad!='K8' else .7)),YOL=YD if len(sys.argv)>4 else None)
elif ad=='P8':
    kam((-.8,-2.7,4.6),(.02,.10,.10),47);r=random.Random(4);T().kutu(-9,9,-6,9,-.4,0).ob('ahsap',10);t=T();[t.kutu(-9,9,-6+i*1.35,-6+i*1.35+.03,-.01,.012) for i in range(12)];t.ob('koyu',10)
    t=T();NX,NY=44,60;A,B,C=1.05,1.45,.24   # yastık biçimli kil tablet
    sg=lambda q,p:math.copysign(abs(q)**p,q)
    for j in range(NY+1):
        for i in range(NX):a=2*pi*i/NX;b=-pi/2+pi*j/NY;cb=max(0,cos(b))**.28;t.v.append((A*sg(cos(a),.42)*cb,B*sg(sin(a),.42)*cb,.26+C*sg(sin(b),.8)))
    t.f=[(j*NX+i,j*NX+(i+1)%NX,(j+1)*NX+(i+1)%NX,(j+1)*NX+i) for j in range(NY) for i in range(NX)];t.ob('kil',40,False);ust=.503;w=T();c=T()
    def civi(x,y,s,a):   # çivi yazısı izi: üçgen baş + kuyruk
        k=len(w.v);P=[(-.5,.42),(.5,.42),(.10,-.12),(.03,-1.5),(-.03,-1.5),(-.10,-.12)]
        w.v+=[(x+s*(p*cos(a)-q*sin(a)),y+s*(p*sin(a)+q*cos(a)),ust+.004) for p,q in P];w.f+=[(k,k+5,k+2,k+1),(k+5,k+4,k+3,k+2)]
    for sat in range(15):
        y=1.12-sat*.158;c.kutu(-.90,.90,y-.092,y-.086,ust-.02,ust+.004);x=-.84
        while x<.70:
            tip=r.randrange(5);s=.052
            if tip==0:[civi(x+q*.05,y+.03,s,0) for q in range(3)];g=.19
            elif tip==1:[civi(x-.0,y+.045-q*.05,s,pi/2) for q in range(3)];civi(x+.12,y+.03,s,0);g=.20
            elif tip==2:civi(x+.02,y+.02,s*1.1,.75);civi(x+.08,y+.02,s*1.1,.75);g=.15
            elif tip==3:civi(x,y,s*1.1,pi/2);civi(x+.06,y+.03,s,0);civi(x+.12,y+.03,s,0);g=.19
            else:civi(x+.02,y+.03,s*1.15,0);g=.09
            x+=g
    w.ob('kil2',41);c.ob('kil2',41);kapsul(t:=T(),(1.35,-.9,.07),(1.75,.75,.07),.055,.035,9);t.ob('saz8',42);t=T()   # kamış kalem, ikinci tablet, mühür, kandil
    t.v=[];t.f=[]
    for j in range(31):
        for i in range(NX):a=2*pi*i/NX;b=-pi/2+pi*j/30;cb=max(0,cos(b))**.28;X,Y=.62*sg(cos(a),.42)*cb,.85*sg(sin(a),.42)*cb;t.v.append((-1.95+X*cos(.3)-Y*sin(.3),1.35+X*sin(.3)+Y*cos(.3),.18+.17*sg(sin(b),.8)))
    t.f=[(j*NX+i,j*NX+(i+1)%NX,(j+1)*NX+(i+1)%NX,(j+1)*NX+i) for j in range(30) for i in range(NX)];t.ob('kil',43,False);T().torna([(.30,0),(.42,.10),(.46,.22),(.36,.25),(.04,.20)],1.75,1.55,28).ob('kup',44,False);t=T();t.torna([(.02,.2),(.055,.30),(.045,.42),(.004,.62)],1.75,1.35,9);t.ob('kor',45,False);t=T();t.torna([(.22,0),(.22,.12),(.10,.20),(.09,.42),(.13,.50),(.02,.52)],1.6,-1.75,22);t.ob('bronz',46,False)
    isik((1.75,1.2,1.1),60,.15,(1,.62,.28));bitir(dict(tab=(0,0,.5),ust=(.0,1.2,.5),alt=(0,-1.2,.5),kalem=(1.55,0,.1),kandil=(1.75,1.35,.5),sag=(.8,.2,.5)),gunes=(-.70,.25,.55),guc=3.2,gg=.55)
# --- Büyük Tapınak: yerel eksenler, +y arka
def oda_duvar(t,x0,x1,y0,y1,h,e=.6):t.kutu(x0,x1,y0,y0+e,0,h).kutu(x0,x1,y1-e,y1,0,h).kutu(x0,x0+e,y0+e,y1-e,0,h).kutu(x1-e,x1,y0+e,y1-e,0,h)
DX,DY=33,38
def depolar():   # halka biçimli dar odalar: (x0,x1,y0,y1,yon)
    L_=[];n=15
    for i in range(n):x=-DX+i*2*DX/n;L_+=[(x,x+2*DX/n,-DY,-DY+11,'on') for _ in(0,) if i!=n//2]+[(x,x+2*DX/n,DY-11,DY,'arka')]
    n=12;Y0,Y1=-DY+11,DY-11
    for i in range(n):y=Y0+i*(Y1-Y0)/n;L_+=[(-DX,-DX+11,y,y+(Y1-Y0)/n,'sol'),(DX-11,DX,y,y+(Y1-Y0)/n,'sag')]
    return L_
def btapinak(o,durum,r,p=30,acik=False):
    ox,oy,oz=o;C=lambda t,m,q,d=True:t.tasi(ox,oy,oz,0).ob(m,q,d);H=6.
    C(L().kutu(-DX-1,DX+1,-DY-1,DY+1,-3,-.0),'taban',p+9)
    if durum=='temel':
        t=L()
        def cizgi(x0,x1,y0,y1):   # alçak taş temel sırası
            lx=x1-x0>y1-y0;a,b=(x0,x1) if lx else (y0,y1);u=a
            while u<b-.2:
                w=min(b-u,r.uniform(1.,2.1));h=r.uniform(.45,1.05)
                if r.random()>.07:(tirtik(t,u,u+w-.05,y0-.1,y0+.95,-.1,h,r,.05) if lx else tirtik(t,x0-.1,x0+.95,u,u+w-.05,-.1,h,r,.05))
                u+=w
        for x0,x1,y0,y1,_ in depolar():cizgi(x0,x1,y0,y0+.5);cizgi(x0,x0+.5,y0,y1);cizgi(x0,x1,y1-.5,y1)
        for q in((-16,16,-22,-21.5),(-16,16,21.5,22),(-16,-15.5,-22,22),(15.5,16,-22,22),(-9,9,-14,-13.5),(-9,9,8,8.5),(-9,-8.5,-14,8),(8.5,9,-14,8),(-6,-5.5,8,22),(2,2.5,8,22),(-16,-9,-4,-3.5),(9,16,-4,-3.5),(-16,-9,4,4.5),(9,16,4,4.5)):cizgi(*q)
        C(t,'tas8',p);t=L();[t.torna([(.2,-.1),(.55,.05),(.62,.5),(.5,.62),(.42,.5)],r.choice((-DX+5,-DX+7.5,DX-6)),-24+i*3.6,14) for i in range(12)];C(t,'kup',p+1,False);return
    # orta yapı
    t=L();t.kutu(-16,-8.5,-22,22,0,H).kutu(8.5,16,-22,22,0,H).kutu(-8.5,-2,-22,-14,0,H+.8).kutu(2,8.5,-22,-14,0,H+.8).kutu(-2.01,2.01,-21.5,-14,3.6,H+.8).kutu(-8.5,8.5,8,22,0,H+1.6);[t.kutu(a-.12,b+.12,c-.12,d+.12,h-.5,h-.25) for a,b,c,d,h in((-16,-8.5,-22,22,H),(8.5,16,-22,22,H),(-8.5,8.5,8,22,H+1.6))];C(t,'siva8',p+1)
    t=L();e=.45;F=lambda a,b,c,d,h:(t.kutu(a,b,c,c+e,h,h+.7),t.kutu(a,b,d-e,d,h,h+.7),t.kutu(a,a+e,c+e,d-e,h,h+.7),t.kutu(b-e,b,c+e,d-e,h,h+.7))
    F(-16,-8.5,-22,22,H-.01);F(8.5,16,-22,22,H-.01);F(-8.5,8.5,8,22,H+1.59);F(-8.5,8.5,-22,-14,H+.79);C(t,'siva8',p+2);t=L();t.kutu(-15.5,-9,-21.5,21.5,H,H+.06).kutu(9,15.5,-21.5,21.5,H,H+.06).kutu(-8,8,8.5,21.5,H+1.6,H+1.66).kutu(-8,8,-21.5,-14.5,H+.8,H+.86);C(t,'dam',p+2)
    t=L();[t.kutu(-7+i*3.5-.45,-7+i*3.5+.45,6.2,7.1,0,4.6) for i in range(5)];t.kutu(-8.5,8.5,6.0,8,4.6,5.3);C(t,'tas8',p+3);t=L();[t.kutu(s*8.5-(.06 if s>0 else .06),s*8.5+.06,y,y+1.3,1.8,4.) for s in(-1,1) for y in(-11,-7,-3,1)];[t.kutu(-13.+i*4.3-.6+(0),-13.+i*4.3+.6,-22.06,-21.95,2.2,4.2) for i in(0,1,5,6)];t.kutu(-1.99,1.99,-14.2,-14.1,0,.01);C(t,'koyu',p+3);t=L();[t.kutu(-15.4+i*1.4,-15.15+i*1.4,-22.4,-21.9,H-.95,H-.7) for i in range(23)];C(t,'ahsap',p+3)
    t=L();t.kutu(-1.6,1.6,-3.4,-1.2,0,1.2);C(t,'tas8',p+4)
    t=L();u=L();k=L();da=L()
    for j,(x0,x1,y0,y1,yo) in enumerate(depolar()):
        h=5.2;kap=not acik or yo in('arka','sag') or (yo=='sol' and j%2==0 and y0>12)
        oda_duvar(t,x0,x1,y0,y1,h if kap else 3.1+.0*j,.5)
        if kap:da.kutu(x0-.05,x1+.05,y0-.05,y1+.05,h-.02,h+.10);lx=yo in('sol','sag')
        else:
            for q in range(5):
                for w in(0,1):
                    X,Y=(x0+1.4+w*1.7,y0+1.5+q*1.95) if yo in('on','arka') else (x0+1.5+q*1.95,y0+1.4+w*1.7);b=1+.06*sin(j*3+q);k.torna([(.22,0),(.62*b,.55),(.70*b,1.05),(.48,1.55),(.34,1.68),(.44,1.8)],X,Y,16)
    C(t,'siva8',p+5);C(da,'dam',p+6);C(k,'kup',p+7,False)
def hz8(x,y):   # geniş arazi
    z=.18*max(0,y-30)+7*noise.noise(Vector((x*.012,y*.012,4)))*min(1,max(0,y-60)/60)+1.2*noise.noise(Vector((x*.05,y*.05,9)))
    z+=17/(1+(((x+62)/26)**4+((y-88)/24)**4))   # Büyükkale kayalığı (doğu, solda)
    d=1/(1+((x-14)/42)**8+((y-24)/46)**8);z=z*(1-d)+1.5*d
    return z-max(0,-y-34)*.28-(max(0,y-255)*.35)
SUR=[(-88,14),(-52,-26),(-8,-32),(40,-32),(74,-12),(92,38),(98,95),(90,160),(62,214),(12,238),(-40,226),(-78,180),(-96,120),(-100,60),(-88,14)]
def sur8(yeni,r):
    st=T();kb=T();kl=T();ks=T()
    for (xa,ya),(xb,yb) in zip(SUR,SUR[1:]):
        Lg=math.hypot(xb-xa,yb-ya);a=math.atan2(yb-ya,xb-xa);n=max(1,round(Lg/22));u=0
        while u<Lg-.1:
            w=min(5.5,Lg-u);x,y=xa+(xb-xa)*(u+w/2)/Lg,ya+(yb-ya)*(u+w/2)/Lg;z=min(hz8(x+d*cos(a),y+d*sin(a)) for d in(-w/2,0,w/2))
            if yeni:
                q=L();q.kutu(-w/2-.05,w/2+.05,-1.7,1.7,-2,2.2);q.tasi(x,y,z,a);k=len(st.v);st.v+=q.v;st.f+=[tuple(k+i for i in f) for f in q.f];q=L();q.kutu(-w/2-.05,w/2+.05,-1.5,1.5,2.2,7.6);mazgal(q,-w/2,w/2,-1.55,1.55,7.6,1.3,1.3,.5);q.tasi(x,y,z,a);k=len(kb.v);kb.v+=q.v;kb.f+=[tuple(k+i for i in f) for f in q.f]
            else:
                q=L()
                for _ in range(5):
                    if r.random()<.78:c=r.uniform(-w/2,w/2);tirtik(q,c-r.uniform(.6,1.3),c+r.uniform(.6,1.3),-1.4,1.4,-.5,r.uniform(.5,1.7),r,.12)
                q.tasi(x,y,hz8(x,y),a);k=len(st.v);st.v+=q.v;st.f+=[tuple(k+i for i in f) for f in q.f]
            u+=w
        for i in range(n):   # kuleler
            x,y=xa+(xb-xa)*i/n,ya+(yb-ya)*i/n;z=hz8(x,y);q=L();k=len(kl.v)
            if yeni:
                w=L();w.kutu(-4.2,4.2,-4.2,4.2,-3,2.6);w.tasi(x,y,z,a);j=len(ks.v);ks.v+=w.v;ks.f+=[tuple(j+e for e in f) for f in w.f];q.kutu(-3.9,3.9,-3.9,3.9,2.6,11.4);mazgal(q,-4.1,4.1,-4.1,4.1,11.4,1.6,1.5,.6)
            else:
                for s in(-1,1):tirtik(q,-4,4,s*3.4-.6,s*3.4+.6,-.5,r.uniform(.6,1.8),r,.15);tirtik(q,s*3.4-.6,s*3.4+.6,-4,4,-.5,r.uniform(.6,1.8),r,.15)
            q.tasi(x,y,z,a);kl.v+=q.v;kl.f+=[tuple(k+e for e in f) for f in q.f]
    st.ob('bazalt',20);kl.ob('kerpic' if yeni else 'bazalt',22)
    if yeni:kb.ob('kerpic',21);ks.ob('bazalt',23)
def ickl(x,y):   # sur içinde mi
    c=False
    for (xa,ya),(xb,yb) in zip(SUR,SUR[1:]):
        if (ya>y)!=(yb>y) and x<(xb-xa)*(y-ya)/(yb-ya)+xa:c=not c
    return c
def surUz(x,y):
    m=1e9
    for (xa,ya),(xb,yb) in zip(SUR,SUR[1:]):u=max(0,min(1,((x-xa)*(xb-xa)+(y-ya)*(yb-ya))/((xb-xa)**2+(yb-ya)**2)));m=min(m,math.hypot(x-xa-(xb-xa)*u,y-ya-(yb-ya)*u))
    return m
BT=(16,26,1.6);UST=[(20,128,11,13),(48,146,10,12),(-8,150,12,13),(28,172,11,12),(-30,174,10,12),(0,196,11,12),(58,112,9,11)]   # yukarı şehirdeki tapınaklar
if ad in('V8','U8','F8'):
    yeni=ad!='V8';kam((-26,-150,92),(4,62,2),40);S.camera.data.clip_end=20000;r=random.Random(88)
    XX=[-520+i*18 for i in range(21)]+[-150+i*2.6 for i in range(116)]+[154+i*18 for i in range(22)];YY=[-170+i*3 for i in range(42)]+[-44+i*2.6 for i in range(122)]+[276+i*14 for i in range(40)];nx=len(XX);v=[(x,y,hz8(x,y)-.1) for y in YY for x in XX];f=[(j*nx+i,j*nx+i+1,j*nx+nx+i+1,j*nx+nx+i) for j in range(len(YY)-1) for i in range(nx-1)]
    if yeni:g=[q for q in f if ickl(sum(v[i][0] for i in q)/4,sum(v[i][1] for i in q)/4)];h=set(g);ob('ic',v,g,'sokak8',5,False);f=[q for q in f if q not in h]
    ob('arazi',v,f,'bozkir8',6,False);daglar(20);sur8(yeni,random.Random(3));btapinak(BT,'tam' if yeni else 'temel',random.Random(5),30)
    t=T();u=T()
    for x,y,a,b in UST:
        z=max(hz8(x+q*a,y+w*b) for q in(-1,1) for w in(-1,1))
        if yeni:
            t.kutu(x-a-1,x+a+1,y-b-1,y+b+1,z-9,z);h=5.5;t.kutu(x-a,x+a,y-b,y-b*.45,z,z+h).kutu(x-a,x+a,y+b*.25,y+b,z,z+h+1.4).kutu(x-a,x-a*.5,y-b*.45,y+b*.25,z,z+h).kutu(x+a*.5,x+a,y-b*.45,y+b*.25,z,z+h);u.kutu(x-a+.5,x+a-.5,y+b*.25+.5,y+b-.5,z+h+1.4,z+h+1.46)
            t.kutu(x-a,x+a,y+b-.4,y+b,z+h+1.4,z+h+2.1).kutu(x-a,x+a,y+b*.25,y+b*.25+.4,z+h+1.4,z+h+2.1).kutu(x-a,x+a,y-b,y-b+.4,z+h,z+h+.7)
        else:
            for s in range(46):
                q=r.random()*4;k=int(q);e=q-k;X,Y=((x-a+2*a*e,y-b),(x+a,y-b+2*b*e),(x-a+2*a*e,y+b),(x-a,y-b+2*b*e))[k] if s<30 else (x+r.choice((-.5,.5))*a,y-b+2*b*r.random());w=r.uniform(1.,2.);z1=hz8(X,Y);tirtik(t,X-w/2,X+w/2,Y-.6,Y+.6,z1-.6,z1+r.uniform(.5,1.2),r,.1)
    t.ob('siva8' if yeni else 'tas8',50);(u.ob('dam',51) if u.v else 0)
    # Büyükkale: saray
    t=T();u=T();zk=hz8(-62,88)
    for _ in range(120 if not yeni else 70):a=r.random()*6.28;R=r.uniform(23,33);x,y=-62+R*cos(a),88+R*.92*sin(a);s=r.uniform(1.5,4.5);tirtik(u,x-s*.6,x+s*.6,y-s*.5,y+s*.5,hz8(x,y)-3,hz8(x,y)+s*.45,r,.6)
    u.ob('kaya',34)
    if yeni:
        for x,y,a,b,h in((-74,98,8,9,9),(-54,100,9,8,11),(-62,82,7,6,7),(-76,80,6,7,8),(-49,82,5.5,7,7.5)):t.kutu(x-a,x+a,y-b,y+b,zk-9,zk+h).kutu(x-a-.3,x+a+.3,y-b-.3,y+b+.3,zk+h-.6,zk+h+.9);[t.kutu(x-a+1.2+i*2.6,x-a+2.2+i*2.6,y-b-.12,y-b,zk+h-3,zk+h-1.6) for i in range(int((2*a-1)/2.6))]
        t.ob('siva8',54)
    else:
        for _ in range(90):x,y=-62+r.uniform(-16,16),88+r.uniform(-14,14);x,y=(round(x/7)*7,y) if r.random()<.5 else (x,round(y/7)*7);w=r.uniform(1,2);tirtik(t,x-w/2,x+w/2,y-.6,y+.6,hz8(x,y)-.5,hz8(x,y)+r.uniform(.4,1.2),r,.1)
        t.ob('tas8',54)
    dolu=lambda x,y,p=0:(abs(x-BT[0])<DX+3+p and abs(y-BT[1])<DY+3+p) or ((x+62)**2+(y-88)**2<(32+p)**2) or any(abs(x-a)<c+3+p and abs(y-b)<d+3+p for a,b,c,d in UST)
    yol=[(-10,-160),(6,-120),(-4,-84),(-58,-62),(-66,-30),(-50,0),(-40,40),(-30,70),(-24,110),(10,112),(36,120),(70,150),(78,186)];w=T()
    for (xa,ya),(xb,yb) in zip(yol,yol[1:]):
        N=max(2,int(math.hypot(xb-xa,yb-ya)/2.2));dd=math.hypot(xb-xa,yb-ya);p,q=-(yb-ya)/dd*2.1,(xb-xa)/dd*2.1
        for i in range(N):
            k=len(w.v)
            for e in(i/N,(i+1)/N):x,y=xa+(xb-xa)*e,ya+(yb-ya)*e;w.v+=[(x-p,y-q,max(hz8(x-p,y-q),hz8(x,y))+.22),(x+p,y+q,max(hz8(x+p,y+q),hz8(x,y))+.22)]
            w.f.append((k,k+2,k+3,k+1) if 0 else (k,k+1,k+3,k+2))
    w.ob('taban',17)
    def yolda(e):
        L_=[math.hypot(b[0]-a[0],b[1]-a[1]) for a,b in zip(yol,yol[1:])];e*=sum(L_)
        for (a,b),l in zip(zip(yol,yol[1:]),L_):
            if e<=l:return a[0]+(b[0]-a[0])*e/l,a[1]+(b[1]-a[1])*e/l,math.atan2(b[1]-a[1],b[0]-a[0])
            e-=l
        return *yol[-1],0
    yolU=lambda x,y:min(math.hypot(x-a,y-b) for a,b,_ in YP);YP=[yolda(i/160) for i in range(161)]
    if yeni:
        hs={};EV=[]   # düz damlı kerpiç evler
        for _ in range(9000):
            if len(EV)>330:break
            x,y=r.uniform(-98,96),r.uniform(-28,232)
            if not ickl(x,y) or surUz(x,y)<8.5 or dolu(x,y,3) or yolU(x,y)<6.5 or any((x-a)**2+(y-b)**2<8.6**2 for a,b in EV):continue
            EV.append((x,y))
        for i,(x,y) in enumerate(EV):
            a,b,h=r.uniform(2.8,4.4),r.uniform(2.6,3.8),r.uniform(3.,5.6);g=r.uniform(-.25,.25);z=min(hz8(x-3,y-3),hz8(x+3,y+3),hz8(x,y));t=L();t.kutu(-a,a,-b,b,-3,h);[t.kutu(*q,h,h+.5) for q in((-a,a,-b,-b+.35),(-a,a,b-.35,b),(-a,-a+.35,-b,b),(a-.35,a,-b,b))]
            if i%3==0:t.kutu(-a+.4,0,-b+.4,b-.4,h,h+2.4)
            t.tasi(x,y,z,g).ob(('siva8','kerpic')[i%3==1],60+i%8);t=L();t.kutu(-a+.36,a-.36,-b+.36,b-.36,h,h+.08).tasi(x,y,z,g).ob('dam',60+i%8);t=L();t.kutu(-.5,.5,-b-.05,-b+.1,0,2.).kutu(a*.45,a*.45+.7,-b-.05,-b+.1,h-1.8,h-.9).tasi(x,y,z,g).ob('koyu',60+i%8)
        P=[]
        if ad=='U8':
            for _ in range(70):x,y,g=yolda(r.uniform(.02,.97));P.append((x+r.uniform(-1.6,1.6),y+r.uniform(-1.6,1.6),hz8(x,y)+.3,r.choice((g-pi/2 if 0 else g+pi/2,g-pi/2))))
            for _ in range(24):P.append((BT[0]+r.uniform(-7,7),BT[1]+r.uniform(-12,5),BT[2],r.random()*6))
            for e in(.10,.17):x,y,g=yolda(e);kagni(x,y,hz8(x,y)+.3,g+pi/2)
        else:   # şehirden ayrılan kafile
            for i in range(120):e=.02+.36*i/120;x,y,g=yolda(e);P.append((x+r.uniform(-1.7,1.7),y+r.uniform(-1.7,1.7),hz8(x,y)+.3,g-pi/2))
            for e in(.05,.10,.15,.205,.27):x,y,g=yolda(e);kagni(x,y,hz8(x,y)+.3,g-pi/2)
        halk8(P)
    else:
        # yeniden kurulmuş sur parçası (65 m) ön kenarda
        a,b=(-8,-32),(40,-32);t=T();q=T();z=hz8(16,-32)-.4;t.kutu(-6,38,-33.5,-30.5,z,z+7.4);mazgal(t,-6,38,-33.6,-30.4,z+7.4,1.3,1.3,.5)
        for x in(-6,16,38):t.kutu(x-3.9,x+3.9,-35.9,-28.1,z,z+11.4);mazgal(t,x-4.1,x+4.1,-36.1,-27.9,z+11.4,1.6,1.5,.6);q.kutu(x-4.1,x+4.1,-36.1,-27.9,z-3,z+1.4)
        t.ob('kerpic',24);q.ob('bazalt',25)
        for i in range(60):
            if i%3:x,y,g=yolda(r.uniform(.12,.97))
            else:x,y=BT[0]+r.uniform(-28,28),BT[1]+r.choice((-19.5,-24,24.5))+r.uniform(-1,1)
            bb.turist(x,y,(hz8(x,y)+.25) if i%3 else BT[2]+.0,i,r.random()*6)
    P=[]
    for _ in range(9000):
        x,y=r.uniform(-170,190),r.uniform(-140,330)
        if len(P)>(95 if yeni else 150):break
        if surUz(x,y)<9 or dolu(x,y,3) or yolU(x,y)<6 or (yeni and ickl(x,y)) or math.hypot(x+26,y+150)<45 or (y<-95 and abs(x+20)<30):continue
        P.append((x,y,hz8(x,y)-.3,r.uniform(3.5,7)))
    agac(P);G=[]
    for _ in range(4200):
        x,y=r.uniform(-140,150),r.uniform(-125,210)
        if (yeni and ickl(x,y)) or dolu(x,y) or yolU(x,y)<3:continue
        G.append((x,y,hz8(x,y)))
    otlar(G,r,1.3);t=T()
    for _ in range(420):
        x,y=r.uniform(-140,150),r.uniform(-120,240)
        if (yeni and ickl(x,y)) or dolu(x,y) or yolU(x,y)<4:continue
        s=r.uniform(.4,2.);z=hz8(x,y);tirtik(t,x,x+s*1.5,y,y+s,z-.4,z+s*.6,r,.2)
    t.ob('kaya',35)
    n=dict(mer=(16,26,1),btap=(16,14,8 if yeni else 2),avlu=(16,24,1.6),kale=(-62,86,30 if yeni else 19),aslan=(98,150,hz8(98,150)+9),sur=(74,-12,10),onsur=(16,-33,11),yukari=(20,128,hz8(20,128)+8),y1=(-30,60,8),y2=(44,90,20),y3=(-50,20,8),y4=(10,170,32),y5=(60,60,16),y6=(-60,150,28))
    bitir(n,gunes=(-.45,-.62,.62) if ad!='F8' else (.7,.3,.35),guc=4.2 if ad!='F8' else 1.3,gg=.8 if ad!='F8' else .45,gok=(.62,.74,.95) if ad!='F8' else (.45,.45,.75),YOL=(lambda u:((-26+30*u,-150+70*u,92-44*u),(4+4*u,62-8*u,2+4*u),40)) if len(sys.argv)>4 else None)
elif ad=='W8':
    kam((-9,-15,2.6),(4.5,3,5.6),27);r=random.Random(9);h0=lambda x,y:.15*noise.noise(Vector((x*.15,y*.15,1)))-max(0,-y-6)*.05;zemin8('bozkir9',r,h0,(-60,200),(-60,60),130);daglar(-50)
    t=T();k=T();a=T();o=T()
    orgu(t,-40,170,0,-.3,3.,r,.9,(1.1,2.4),.06);k.kutu(-40,170,.15,3.9,2.95,8.4);mazgal(k,-40,170,.1,3.95,8.4,1.3,1.2,.55);[k.kutu(-40,170,.06,3.9,z,z+.15) for z in(5.6,8.2)]
    for i in range(9):
        x=-22+i*22;orgu(t,x-4.6,x+4.6,-4.2,-.4,3.6,r,.9,(1.1,2.3),.06);z=0
        for s in(-1,1):
            z=0
            while z<3.5:
                y=-4.1
                while y<0:w=min(-y,r.uniform(1,1.9));q=sorted((x+s*4.6,x+s*3.7));tirtik(t,*q,y,y+w-.03,z,z+.95,r,.05);y+=w
                z+=.97
        k.kutu(x-4.45,x+4.45,-4.05,4,3.55,12.2);mazgal(k,x-4.6,x+4.6,-4.2,4.1,12.2,1.5,1.3,.55);[k.kutu(x-4.53,x+4.53,-4.12,4,zz,zz+.16) for zz in(7.6,12.0)];[a.kutu(x-3.9+j*1.2,x-3.65+j*1.2,-4.5,-4.,11.4,11.65) for j in range(7)];[o.kutu(x+q-.4,x+q+.4,-4.12,-4.,8.9,10.2) for q in(-2,2)]
        [asker(x+q,-3.3,12.25,0,96) for q in(-2.2,1.6)]
        [asker(x+11+q,.75,8.45,0,97) for q in(-3,3)]
    t.ob('bazalt',30);k.ob('kerpic',31);a.ob('ahsap',32);o.ob('koyu',32);w=T()
    for i in range(80):
        k2=len(w.v)
        for e in(i,i+1):x=-40+e*2.5;y=-9.5+.8*sin(x*.08);w.v+=[(x,y-1.7,h0(x,y)+.04),(x,y+1.7,h0(x,y)+.04)]
        w.f.append((k2,k2+2,k2+3,k2+1))
    w.ob('taban',14);kagni(8,-9.6,h0(8,-9.6)+.05,-pi/2+pi);halk8([(1.5,-8.7,-.1,-1.6),(2.4,-9.9,-.1,-1.5),(15,-9,-.1,1.5),(16.5,-9.8,-.1,1.6),(24,-9.6,-.1,-1.5),(26,-8.8,-.1,-1.6),(36,-9,-.1,1.5)]);G=[(r.uniform(-20,60),r.choice((r.uniform(-30,-11.5),r.uniform(-7,-.3))),0) for _ in range(1500)];otlar([(x,y,h0(x,y)) for x,y,_ in G if not(y>-4.4 and abs((x+33)%22-11)<4.8)],r,.45)
    bitir(dict(kule=(0,-4.2,11.),kule2=(22,-4.2,11.),duvar=(11,0,6.5),tas=(11,0,1.6),ust=(0,-4.2,13),alt=(0,-4.2,.1),orta=(10,-1,6)),gunes=(-.60,-.60,.52),guc=4.2,gg=.85)
elif ad=='A8':
    kam((-44,-78,52),(1,-5,0),45);r=random.Random(5);h0=lambda x,y:-.35+.4*noise.noise(Vector((x*.05,y*.05,1)));zemin8('sokak8',r,h0,(-160,160),(-110,190),90);daglar(-30);btapinak((0,0,0),'tam',r,30,True);t=T();u=T()
    for _ in range(260):
        x,y=r.uniform(-110,110),r.uniform(-50,150)
        if abs(x)<DX+8 and abs(y)<DY+8 or (y<-30 and x<0):continue
        a,b,h=r.uniform(3,4.6),r.uniform(3,4),r.uniform(3,5.6);t.kutu(x-a,x+a,y-b,y+b,-1,h).kutu(x-a-.12,x+a+.12,y-b-.12,y+b+.12,h-.4,h+.4);u.kutu(x+.2-a,x-.2+a,y+.2-b,y-.2+b,h+.4,h+.46)
    t.ob('siva8',50);u.ob('dam',51);P=[(r.uniform(-7,7),r.uniform(-12,5),0,r.random()*6) for _ in range(26)]+[(r.choice((-1,1))*r.uniform(17.5,21),r.uniform(-24,24),0,r.random()*6) for _ in range(16)]+[(r.uniform(-30,30),r.uniform(-26,-23.5),0,r.random()*6) for _ in range(14)]+[(r.uniform(-2,2),r.uniform(-52,-28),0,r.choice((0,pi))) for _ in range(12)]+[(r.uniform(-30,30),r.uniform(-52,-42),-.1,r.random()*6) for _ in range(12)];halk8(P);kagni(-6,-46,-.1,-pi/2+pi);kagni(12,-49,-.1,pi/2+pi)
    t=T();[t.torna([(.3-.08*i,1.2),(.5-.1*i,1.7),(.02,2.8-.3*i)],.3*i-.3,-2.3,9) for i in range(3)];t.ob('kor',70,False)
    bitir(dict(avlu=(0,-6,.2),depo=(-15,-33,2.2),kup=(-DX+5.5,-14,1.6),kutsal=(0,14,8),giris=(0,-DY,1),ates=(0,-2.3,2.)),gunes=(-.48,-.60,.62),guc=4.2,gg=.85)
