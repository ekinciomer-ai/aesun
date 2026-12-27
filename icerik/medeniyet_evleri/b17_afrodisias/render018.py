"""Bölüm 17 · Afrodisias Stadyumu. VS bugün uçuş, GS bugün, US MS 100 (aynı bitiş kamerası), PS kuş bakışı biçim, TS tünel ağzı ve koşucular,
YS pistte güreş/disk/cirit, BS yazılı basamaklar, ES doğu ucu (önce), AS doğu ucu arena (sonra). x doğu, y kuzey, pist z=0. Tribün ölçeği yaklaşık."""
from ortak import *
import numpy as np
for a,c in dict(tas=(.80,.75,.66),tas2=(.70,.65,.56),tas3=(.62,.58,.50),mer17=(.88,.84,.77),kum=(.80,.68,.48),kan=(.60,.12,.10),deri=(.55,.34,.18),bronz=(.66,.44,.16),yele=(.42,.22,.08),aslan=(.78,.56,.27),krem=(.90,.83,.68),yesil=(.35,.46,.28),mavi=(.22,.38,.52),mor=(.45,.20,.36),kir_=(.66,.56,.40),tarla=(.70,.62,.30),tarla2=(.40,.50,.20),kesme=(.90,.86,.78),yazi=(.30,.20,.14),sac17=(.34,.22,.14)).items():M[a]=mat(a,c,.9,o=.7)
karis('cim',(.45,.50,.19),(.62,.57,.29),.06);karis('cim2',(.42,.49,.18),(.58,.55,.27),.35);karis('pist',(.78,.66,.46),(.72,.60,.41),.12);karis('kent',(.66,.57,.40),(.52,.52,.28),.05)
LX=104.;R0=13.;BU=4.;DY=.60;DZ=.38;NR=30;Z1=1.6;DT=NR*DY;ZT=Z1+NR*DZ;TU=2.05;NT=8
wid=lambda x:R0+BU*(1-min(1,abs(x)/LX)**2)
def cevre(ad_=2.0):   # iç sınır noktaları ve dış normaller (kapalı eğri)
    P=[];n=int(2*LX/ad_)
    def kenar(s):
        for i in range(n):
            x=-LX+2*LX*i/n;x=-x if s>0 else x;eg=-2*BU*x/LX**2;k=math.hypot(1,eg);P.append((x,s*wid(x),-eg*s*s/k*1. if s>0 else -eg/k,s/k))
    kenar(-1);m=int(pi*R0/ad_/.7)//2*2
    for i in range(m):a=-pi/2+pi*i/m;P.append((LX+R0*cos(a),R0*sin(a),cos(a),sin(a)))
    kenar(1)
    for i in range(m):a=pi/2+pi*i/m;P.append((-LX+R0*cos(a),R0*sin(a),cos(a),sin(a)))
    return P
CV=cevre()
def uz(x,y):   # iç sınırdan dışa uzaklık
    return abs(y)-wid(x) if abs(x)<=LX else math.hypot(abs(x)-LX,y)-R0
def dilim(t,A,B,d0,d1,z0,z1):
    k=len(t.v)
    for z in(z0,z1):t.v+=[(A[0]+A[2]*d0,A[1]+A[3]*d0,z),(B[0]+B[2]*d0,B[1]+B[3]*d0,z),(B[0]+B[2]*d1,B[1]+B[3]*d1,z),(A[0]+A[2]*d1,A[1]+A[3]*d1,z)]
    t.f+=[(k+4,k+5,k+6,k+7),(k,k+1,k+5,k+4),(k+1,k+2,k+6,k+5),(k+2,k+3,k+7,k+6),(k+3,k,k+4,k+7)]
def ara(A,B,u):q=[A[i]*(1-u)+B[i]*u for i in range(4)];h=math.hypot(q[2],q[3]);return(q[0],q[1],q[2]/h,q[3]/h)
def tunelde(A,B):return abs(A[0]+B[0])/2>LX and abs(A[1]+B[1])/2<TU+.75
def tribun(eski,sec=lambda x,y:True):
    r=random.Random(17);n=len(CV);t=T();t2=T();m=T();g=[];kn=max(1,n//40)
    for k in range(n):
        A,B=CV[k],CV[(k+1)%n]
        if not sec(A[0],A[1]):continue
        tn=tunelde(A,B);mer=k%kn==0 and not tn
        dilim(t,A,B,-.45,.0,-.3,Z1+.02) if not tn else 0
        dilim(m,A,B,-.55,.01,Z1+.02,Z1+.20) if not tn else 0
        for i in range(NR):
            z=Z1+i*DZ;d=i*DY
            if tn and i<NT:continue
            C=B
            if mer:
                C=ara(A,B,.55);D=B;dilim(m,A,C,d,d+DY+.02,z-.7,z+DZ*.5);dilim(m,A,C,d+DY*.5,d+DY+.02,z,z+DZ);A2=C
            else:A2=A
            yk=0
            if not eski:
                q=noise.noise(Vector((A[0]*.05,A[1]*.05,i*.13+3)))
                if q>.42 or r.random()<.02:g.append((A[0]+A[2]*(d+.3),A[1]+A[3]*(d+.3),z+.02));yk=-.26
                elif r.random()<.12:g.append((A[0]+A[2]*(d+.5),A[1]+A[3]*(d+.5),z+DZ))
                yk+=r.uniform(-.045,.02)
            U=ara(A2,B,.985);dilim((t if r.random()<(.94 if eski else .7) else t2) if yk>-.2 else t2,A2,U,d,d+DY+.02,z-.7,z+DZ+yk)
        if eski or r.random()<.62:dilim(t2,A,B,DT+.02,DT+2.2,ZT-1.5,ZT+.05)
    t.ob('tas',40);t2.ob('tas2' if eski else 'tas3',40);m.ob('mer17' if eski else 'tas2',41);return g
def tuneller(eski,yon=(-1,1)):
    for s in yon:
        xi=LX+R0;d=NT*DY;t=T();x1=xi+d;n=14;H=4.2-TU
        def kx(q):return s*q
        t.kutu(*sorted((kx(xi-.4),kx(xi+DT+9))),TU,TU+.9,-.3,H).kutu(*sorted((kx(xi-.4),kx(xi+DT+9))),-TU-.9,-TU,-.3,H)
        for e in(1,-1):
            for i in range(NT):t.kutu(*sorted((kx(xi+i*DY),kx(xi+(i+1)*DY+.02))),*sorted((e*(TU+.02),e*(TU+.95))),H-.1,Z1+i*DZ+.38)
        for i in range(n):
            a,b=pi*i/n,pi*(i+1)/n
            for r0,r1,X0,X1 in((TU,TU+.55,x1-.12,xi+DT+9),):
                k=len(t.v)
                for X in(X0,X1):t.v+=[(kx(X),r0*cos(a),H+r0*sin(a)),(kx(X),r0*cos(b),H+r0*sin(b)),(kx(X),r1*cos(b),H+r1*sin(b)),(kx(X),r1*cos(a),H+r1*sin(a))]
                t.f+=[(k,k+1,k+2,k+3),(k,k+4,k+5,k+1),(k+2,k+6,k+7,k+3),(k+4,k+7,k+6,k+5)]
            k=len(t.v);t.v+=[(kx(x1),(TU+.5)*cos(a),H+(TU+.5)*sin(a)),(kx(x1),(TU+.5)*cos(b),H+(TU+.5)*sin(b)),(kx(x1),(TU+1.)*cos(b),H+2.95),(kx(x1),(TU+1.)*cos(a),H+2.95)];t.f.append((k,k+1,k+2,k+3))
        t.ob('mer17' if eski else 'tas',42);T().kutu(*sorted((kx(xi+DT+8.5),kx(xi+DT+8.7))),-TU,TU,-.3,4.2).ob('koyu',43)
def zh(x,y):
    d=uz(x,y);n=.5*noise.noise(Vector((x*.02,y*.02,3)))+.12*noise.noise(Vector((x*.11,y*.11,5)))
    if d<-.3:return -.05+.05*noise.noise(Vector((x*.2,y*.2,1)))
    if d<DT:return Z1+d*DZ/DY-1.5
    if d<DT+2.3:return ZT-.15
    q=min(1,(d-DT-2.3)/13);h=(ZT-.15)*(1-q)+ZG*q+n*q
    if y<0 and abs(x)<LX+18:
        m=max(0,(abs(x)-LX)/18);m=m*m*(3-2*m)
        if m<=0 and d<=DT+2.9:return ZT-3
        return (ZG+n)*(1-m)+h*m
    return h
ZG=3.2
def arazi(eski):
    X=sorted({-900+i*30 for i in range(75)}|{-170+i*2 for i in range(171)});Y=sorted({-420+i*20 for i in range(100)}|{-64+i*1.6 for i in range(81)})
    v=[(x,y,zh(x,y)) for y in Y for x in X];nx=len(X);F=[(j*nx+i,j*nx+i+1,j*nx+nx+i+1,j*nx+nx+i) for j in range(len(Y)-1) for i in range(nx-1)]
    def ic(q):x=sum(v[i][0] for i in q)/4;y=sum(v[i][1] for i in q)/4;return uz(x,y)<-.2
    ob('ar',v,[q for q in F if not ic(q)],'kent' if eski else 'cim',6,False);ob('ar2',v,[q for q in F if ic(q)],'pist' if eski else 'cim2',5,False)
def dis(eski):   # güney taşıyıcı duvarı: kör kemerler ve merdivenler
    r=random.Random(6);t=T();k2=T();n=int((2*LX)/5.2)
    for i in range(n):
        x0=-LX+i*2*LX/n;x1=x0+2*LX/n;c=(x0+x1)/2;y=-(wid(c)+DT+2.2);H=ZT+.3 if eski else max(6.,ZT-1.5+2.6*noise.noise(Vector((i*.35,2,2))));t.kutu(x0,x1+.02,y-.9,y,-1,H);w=(x1-x0)/2-.7
        k2.kutu(c-w+.1,c+w-.1,y-.93,y-.9,ZG-.5,min(H-2.2,8.2));t.kutu(x0-.45,x0+.45,y-1.9,y-.9,-1,H-.6)
        for q in range(8):
            a,b=pi*q/8,pi*(q+1)/8;k=len(k2.v);zz=min(H-2.2,8.2);k2.v+=[(c,y-.93,zz),(c+(w-.1)*cos(a),y-.93,zz+1.5*sin(a)),(c+(w-.1)*cos(b),y-.93,zz+1.5*sin(b))];k2.f.append((k,k+1,k+2))
    t.ob('tas2',44);k2.ob('tas3',45);t=T()
    for x in(-70,-24,24,70):
        y=-(wid(x)+DT+4.1);m=26
        for j in range(m):
            z=ZG+(ZT-ZG)*(j+1)/m
            if eski or r.random()<.85:t.kutu(x-9+j*.5,x-9+(j+1)*.5+.02,y-3.2,y,-1,z)
        t.kutu(x+4,x+8,y-3.2,y+.5,-1,ZT)
    t.ob('mer17' if eski else 'tas2',46)
def kalabalik(N,sec=lambda x,y,i:True,rk=('krem','k1','k4','k2','mavi','yesil','krem','mor'),k=7,toh=3):
    r=random.Random(toh);n=len(CV);G=[(T(),T(),T()) for _ in rk]
    for _ in range(N):
        q=r.randrange(n);A,B=CV[q],CV[(q+1)%n];i=r.randrange(NR)
        if tunelde(A,B) and i<NT+1:continue
        C=ara(A,B,r.random());d=i*DY+.36;x,y=C[0]+C[2]*d,C[1]+C[3]*d
        if not sec(x,y,i):continue
        z=Z1+(i+1)*DZ;t,b,s=G[r.randrange(len(rk))];fx,fy=-C[2],-C[3]
        t.torna([(.21,z),(.23,z+.14),(.18,z+.42),(.21,z+.58),(.07,z+.70)],x,y,k);kapsul(t,(x,y,z+.12),(x+fx*.40,y+fy*.40,z+.08),.17,.13,6)
        b.torna([(.03,z+.66),(.10,z+.74),(.11,z+.84),(.03,z+.94)],x,y,k);s.torna([(.105,z+.83),(.118,z+.87),(.08,z+.96),(.01,z+.98)],x-fx*.025,y-fy*.025,k)
    for c,(t,b,s) in enumerate(G):
        if t.v:t.ob(rk[c],90+c%6,False);b.ob('ten',90+c%6,False);s.ob('sac17',90+c%6,False)
def adam(x,y,z,g,renk='krem',pid=90,poz=0,b=1.72,etek=.35,pel=True):
    """sporcu/dövüşçü; poz: 0 ayakta 1 koşu 2 disk 3 cirit 4 güreş 5 kılıç"""
    P={0:((-.05,-.05),(.05,.05),(.1,-.5),(.1,-.5),.0),1:((-.30,-.12),(.34,.30),(.45,-.12),(-.40,-.18),.14),2:((-.16,0),(.22,.02),(.40,-.25),(-.50,.18),.20),3:((-.20,0),(.24,0),(.55,.12),(-.25,.28),-.06),4:((-.24,0),(.22,.0),(.55,-.02),(.55,.06),.50),5:((-.16,0),(.18,0),(.45,-.05),(.50,.12),.10)}[poz]
    ten=L();giy=L();sa=L();ka=b*.50
    for s2,(yy,zz) in zip((-1,1),P[:2]):   # bacak: kalça -> diz -> ayak ; ileri = -y
        f=-yy*b;dz=(s2*b*.06,f*.55-.05,b*.27+max(0,zz)*b*.35);ay=(s2*b*.065,f if zz<=.1 else f*.75+.16,b*.035+max(0,zz)*b*.35 if yy>0 and zz>.1 else b*.035+max(0,-zz)*b*.9)
        if zz<-.1:ay=(s2*b*.065,-yy*b*1.15,b*.035)
        kapsul(ten,(s2*b*.055,0,ka),dz,b*.056,b*.042);kapsul(ten,dz,ay,b*.040,b*.024);kapsul(ten,(ay[0],ay[1]+.03,ay[2]-.01),(ay[0],ay[1]-.15,ay[2]-.02),.045,.035,8)
    ten.torna([(b*.085,ka-.04),(b*.080,b*.58),(b*.105,b*.72),(b*.10,b*.79),(b*.035,b*.825)],0,0,18,lambda a,q:1-.26*abs(sin(a)))
    if pel:giy.torna([(b*(.12+.03*etek),ka-b*etek*.5),(b*.10,ka+.02),(b*.088,b*.565)],0,0,20,lambda a,q:(1-.24*abs(sin(a)))*(1+.05*sin(9*a)))
    for s2,(i,u) in zip((-1,1),P[2:4]):om=(s2*b*.118,0,b*.775);el=(s2*b*(.15+.02*(poz==0)),-i*b*.62,b*(.775+u*.62));di=tuple((om[q]+el[q])/2+(0,0,-.05*(poz!=0))[q]+(s2*.06 if q==0 else 0) for q in range(3));kapsul(ten,om,di,b*.036,b*.029);kapsul(ten,di,el,b*.028,b*.020)
    ten.torna([(b*.032,b*.80),(b*.03,b*.87)],0,0,12);ten.torna([(.004,b*.848),(b*.036,b*.862),(b*.05,b*.89),(b*.054,b*.92),(b*.05,b*.955),(.004,b*.985)],0,-b*.006,16)
    sa.torna([(b*.05,b*.87),(b*.060,b*.90),(b*.060,b*.94),(b*.045,b*.98),(.004,b*.998)],0,b*.012,16,lambda a,q:1+.07*sin(9*a))
    for s2 in(-1,1):sa.kutu(*sorted((s2*b*.009,s2*b*.030)),-b*.0585,-b*.05,b*.934,b*.939);sa.kutu(*sorted((s2*b*.014,s2*b*.024)),-b*.0585,-b*.05,b*.918,b*.926)
    e=P[4]
    for t,m in((ten,'ten'),(giy,renk),(sa,'sac')):
        o=[]
        for X,Y,Z in t.v:
            if Z>ka:dz=Z-ka;Y,Z=Y*cos(e)-dz*sin(e),ka+dz*cos(e)+Y*sin(e)*.4
            o.append((X,Y,Z))
        t.v=o;(t.tasi(x,y,z,g).ob(m,pid,False) if t.v else 0)
def yer(x,y,g,p):   # yerel -> dünya
    c,q=cos(g),sin(g);return(x+p[0]*c-p[1]*q,y+p[0]*q+p[1]*c,p[2])
def aslan(x,y,g,pid=96,s=1.):
    t=T();K=lambda p,q,a,b:kapsul(t,yer(x,y,g,tuple(v*s for v in p)),yer(x,y,g,tuple(v*s for v in q)),a*s,b*s,12)
    K((0,.75,.80),(0,-.55,.86),.27,.32);K((0,-.5,.90),(0,-.95,1.10),.27,.20)
    for sx,yy,oy in((-.16,-.5,-.75),(.16,-.45,-.30),(-.16,.75,.95),(.16,.7,.55)):K((sx,yy,.80),(sx,(yy+oy)/2+.05,.42),.15,.09);K((sx,(yy+oy)/2+.05,.42),(sx,oy,.07),.085,.065);K((sx,oy+.02,.06),(sx,oy-.16,.05),.07,.06)
    K((0,-.95,1.12),(0,-1.22,1.06),.17,.10);K((0,.85,.88),(.1,1.25,.62),.05,.035);K((.1,1.25,.62),(.05,1.55,.80),.035,.03);yontu(t,'aslan',pid,.03)
    t=T()
    for i in range(16):a=2*pi*i/16;K2=((.25*cos(a),-.86,1.10+.25*sin(a)),(.36*cos(a),-.62,1.04+.38*sin(a)));K(K2[0],K2[1],.10,.05)
    K((0,-.75,1.05),(0,-.62,1.0),.30,.30);yontu(t,'yele',pid,.03);t=T();K((0,-1.24,1.10),(0,-1.31,1.08),.05,.04);[K((e*.085,-1.09,1.19),(e*.085,-1.12,1.19),.022,.02) for e in(-1,1)];K((.05,1.5,.77),(.05,1.62,.86),.07,.05);t.ob('koyu',pid,False)
def kentler(r):   # MS 100: şehir güneyde ve çevrede
    E=[]
    def bos(x,y,p):return uz(x,y)>DT+p and all(abs(x-a)>13 or abs(y-b)>12 for a,b in E)
    for i in range(-14,15):
        for j in range(16):
            x=i*17+r.uniform(-1,1);y=-66-j*17+r.uniform(-1,1)
            if -30<x<60 and -190<y<-100:continue
            if not bos(x,y,14):continue
            E.append((x,y));q=len(E);(avlulu(x,y,ZG+.2,14,13,r.uniform(4,5.4),0,100+3*(q%30),('siva','siva2','duvar')[q%3]) if q%3==0 else ev(x,y,ZG+.2,r.uniform(9,12),r.uniform(7.5,9),r.uniform(4.5,7.5),r.choice((0,pi/2)),100+3*(q%30),('siva','siva2','duvar')[q%3]))
    for s in(-1,1):
        for i in range(7):
            for j in range(5):
                x,y=s*(172+i*17),-40+j*18+r.uniform(-1,1)
                if bos(x,y,16):E.append((x,y));ev(x,y,ZG+.2,r.uniform(9,12),8,r.uniform(4,6.5),r.choice((0,pi/2)),100+3*(len(E)%30),('siva','siva2')[len(E)%2])
    # tapınak ve agora güneyde
    t=T();x0,y0=15,-145;t.kutu(x0-13,x0+13,y0-20,y0+20,ZG-1,ZG+1.6);[ince(t,x0-11+q*22/7,y0+e*18,ZG+1.6,9,.6,10) for q in range(8) for e in(-1,1)];[ince(t,x0+e*11,y0-18+q*36/12,ZG+1.6,9,.6,10) for q in range(1,12) for e in(-1,1)];t.kutu(x0-7,x0+7,y0-12,y0+12,ZG+1.6,ZG+10.6).kutu(x0-12,x0+12,y0-19,y0+19,ZG+10.6,ZG+12);t.ob('mer17',60);t=L();cati2(t,-19,19,-12,12,0,4.6,.9,.6);t.tasi(x0,y0,ZG+12,pi/2).ob('kiremit',61)
    P=[]
    for _ in range(900):
        x,y=r.uniform(-330,330),r.uniform(-330,260)
        if uz(x,y)<DT+17 or any(abs(x-a)<10 and abs(y-b)<9 for a,b in E) or (-2<x<32 and -170<y<-120):continue
        P.append((x,y,ZG,r.uniform(3,7) if r.random()<.7 else r.uniform(7,11)))
    agac(P)
def tarlalar(r,eski):
    for i in range(110):
        x,y=r.uniform(-620,700),r.uniform(75,1100);w,d=r.uniform(40,110),r.uniform(35,100)
        if uz(x,y)<100 and y<130:continue
        t=L();t.v+=[(-w/2,-d/2,0),(w/2,-d/2,0),(w/2,d/2,0),(-w/2,d/2,0)];t.f.append((0,1,2,3));t.tasi(x,y,ZG+.65+.004*i,r.uniform(-.2,.2)).ob(r.choice(('tarla','tarla2')),1+i%4)
def dag2():
    v=[];f=[]
    for j,(RR_,hh,z0) in enumerate(((1700,170,10),(2700,420,20))):
        n=len(v)
        for i in range(200):a=-1.9+i*3.8/199;q=max(0,noise.noise(Vector((i*.10,j*5.,7)))+.5)*hh;v+=[(RR_*cos(a),RR_*sin(a),-200),(RR_*cos(a),RR_*sin(a),z0+q)]
        for i in range(199):b=n+2*i;f.append((b,b+2,b+3,b+1))
    ob('dag',v,f,'tepe',9);ob('ova',[(-300,-6000,-3),(9000,-6000,-3),(9000,9000,-3),(-300,9000,-3)],[(0,1,2,3)],'tarla2',8)
def surlar(r):   # geç dönem kuzey suru (bugün kırık)
    t=T()
    for i in range(120):
        x=-200+i*3.4;y=max(wid(x) if abs(x)<LX else R0,R0)+DT+4.5+ (0 if abs(x)<LX+20 else 1)
        h=ZT+2.4*noise.noise(Vector((i*.22,4,4)))*2
        if h>ZG+1:t.kutu(x,x+3.42,y,y+2.4,ZG-1,min(ZT+2.5,h))
    t.ob('tas3',47)
YS_=lambda u:((-292+66*u,-128+62*u,150-38*u),(-20-14*u,-4+1*u,-2-6*u),32+11*u)
G=dict(gunes=(-.50,-.62,.62),guc=4.2,gg=.85)
def kosucu(x,y,g,i):adam(x,y,.0,g,('k2','krem','k3','k4','mavi','deri')[i%6],90+i%6,1,1.74)
if ad in('VS','GS','US'):
    eski=ad=='US';p,h,f=YS_(0 if ad=='VS' else 1);kam(p,h,f,20000);r=random.Random(171);arazi(eski);g=tribun(eski);tuneller(eski);dis(eski);dag2();tarlalar(r,eski)
    if eski:
        kentler(r);kalabalik(11000,k=6)
        for i in range(9):kosucu(-70+i*2.4,-6+i*1.5,pi/2,i)
        for i in range(5):adam(-20+i*9,3+2*(i%2),0,r.random()*6,'krem',90+i%6,(2,3,4,0,1)[i])
        for x,y,q in((20,-3,pi/2),(21.,-3,-pi/2)):adam(x,y,0,q,'k2',93,4)
        t=T()   # tribün üstü bayraklar
        for k in range(0,len(CV),9):A=CV[k];d=DT+1.6;X,Y=A[0]+A[2]*d,A[1]+A[3]*d;kapsul(t,(X,Y,ZT-.2),(X,Y,ZT+6),.10,.07,6);ob('b',[(X,Y,ZT+5.9),(X+2.6,Y+.5,ZT+5.6),(X+2.5,Y+.4,ZT+4.5),(X,Y,ZT+4.3)],[(0,1,2,3)],('k2','k4','mor')[k//9%3],48)
        t.ob('ahsap',48)
    else:
        surlar(r);otlar(g,r,.55);otlar([(x,y,zh(x,y)) for x,y in((r.uniform(-116,116),r.uniform(-16,16)) for _ in range(6500)) if uz(x,y)<-.8],r,.6)
        P=[]
        for _ in range(1500):
            x,y=r.uniform(-330,360),r.uniform(-330,300)
            if uz(x,y)<DT+9 or(y<0 and abs(x)<LX+8 and uz(x,y)<DT+12):continue
            P.append((x,y,ZG,r.uniform(2.5,7)))
        agac(P);t=T();[t.torna([(.12,ZG),(1.3,ZG+3),(1.5,ZG+8),(.9,ZG+15),(.02,ZG+20)],x,y,9,lambda a,q:1+.12*sin(4*a+q)) for x,y in((150+q*7,-60-q*9+r.uniform(-2,2)) for q in range(16))];t.ob('selvi',7,False)
        t=T();w=T()   # güneyde kalıntılar
        for _ in range(170):x,y=r.uniform(-90,150),r.uniform(-260,-62);(bb.kirik(t,x,y,ZG,r.uniform(.6,5),.4) if r.random()<.45 else bb.yirtik(w,x,y,x+r.uniform(5,14),y,2.2,.7,lambda a,b:ZG))
        t.ob('mer17',62,False);w.ob('tas3',63);t=T();[ince(t,15-11+q*22/7,-145+e*18,ZG+.6,9,.6,10) for q in range(8) for e in(-1,1) if (q+e)%4];t.ob('mer17',60)
        for i in range(30):
            q=r.randrange(len(CV));A=CV[q];j=r.randrange(NR);d=j*DY+.35
            if uz(A[0],A[1])<1 and not tunelde(A,CV[(q+1)%len(CV)]):bb.turist(A[0]+A[2]*d,A[1]+A[3]*d,Z1+(j+1)*DZ,i,math.atan2(-A[2],A[3]))
        for i in range(12):x=r.uniform(-90,90);bb.turist(x,r.uniform(-9,9),0,i,r.random()*6)
    bitir(dict(mer=(0,0,0),bati=(-LX-R0-6,0,6),dogu=(LX+R0+6,0,8),b0=(-LX-R0-DT-2,0,ZT),d0=(LX+R0+DT+2,0,ZT),kuzey=(0,wid(0)+9,8),guney=(0,-wid(0)-9,8),pist=(-20,0,0),kose=(-60,wid(60)+12,10)),**G,YOL=YS_ if ad=='VS' and len(sys.argv)>4 else None)
elif ad=='PS':
    kam((6,-6,196),(6,-6,0),31,20000);S.camera.rotation_euler=(0,0,-pi/2);r=random.Random(171);arazi(True);tribun(True);tuneller(True);dis(True);tarlalar(r,True);kentler(r);kalabalik(11000,k=6)
    bitir(dict(bati=(-LX-R0-8,0,6),dogu=(LX+R0+8,0,8),kuzey=(0,wid(0)+9,8),guney=(0,-wid(0)-9,8),orta=(0,0,0),**{f'k{i}':(-LX+i*2*LX/8,wid(-LX+i*2*LX/8)-.4,1.6) for i in range(9)},**{f'g{i}':(-LX+i*2*LX/8,-wid(-LX+i*2*LX/8)+.4,1.6) for i in range(9)}),**G)
elif ad in('TS','YS'):
    r=random.Random(18);sb=(lambda x,y:x>40);sec=lambda x,y,i:x>42
    if ad=='TS':kam((LX-1.5,-5.2,2.5),(LX+11.5,.9,2.5),36,20000)
    else:kam((LX-37.6,-8.2,2.5),(LX-26.5,1.2,1.75),38,20000)
    arazi(True);tribun(True,sb);tuneller(True,(1,));dag2();kalabalik(8200,sec,k=8)
    if ad=='TS':
        for i,(x,y,g) in enumerate(((LX+3.2,-2.6,-pi/2),(LX+5.4,-.9,-pi/2),(LX+7.6,.9,-pi/2),(LX+10.6,-.6,-pi/2),(LX+13.2,.7,-pi/2),(LX+16,-.3,-pi/2))):kosucu(x,y,g,i)
        for i,(x,y) in enumerate(((LX+8.,4.6),(LX+6.6,6.2),(LX+9.3,-5.2))):kisi_=insan(x,y,.0,-pi/2+.3*i-.3,('k1','mor','krem')[i],93+i,((.1,.75),(.1,-.5)),1.68,0,.04,1.0)
    else:
        a=LX-31;adam(a-.1,-3.5,0,pi/2-.15,'k2',90,4);adam(a+1.0,-3.7,0,-pi/2-.15,'k3',91,4)
        dx,dy,dg=a+4.6,-1.2,-.5;adam(dx,dy,0,dg,'krem',92,2);n=T();n.torna([(.01,-.02),(.17,0),(.01,.02)],0,0,18);q=yer(dx,dy,dg,(.27,.62,1.53));n.v=[(q[0]+X,q[1]+Z*.8+Y*.5,q[2]+Y) for X,Y,Z in n.v];n.ob('bronz',92)
        cx,cy,cg=a+2.2,2.4,-pi/2-.25;adam(cx,cy,0,cg,'k4',93,3);t=T();kapsul(t,yer(cx,cy,cg,(.27,-1.0,1.78)),yer(cx,cy,cg,(.27,1.2,1.66)),.018,.018,7);t.ob('ahsap',93)
        for i in range(5):kosucu(a+12+i*2.2,-5.+i*.9,-pi/2,i+1)
        insan(a+2.6,-6.6,0,2.3,'mor',95,((.55,.1),(.1,-.5)),1.7,0,.04,1.0);T().kutu(a+4,a+4.9,7.6,8.2,0,.9).ob('mer17',50)
    bitir(dict(tunel=(LX+R0+NT*DY-.2,0,5.4),agiz=(LX+R0+4,0,2.4),gures=(LX-30.5,-3.7,1.4),disk=(LX-26.4,-1.2,1.5),cirit=(LX-28.8,2.4,1.8),kosu=(LX-16,-3.6,1.5),halk=(LX+4,R0+4,6),orta=(LX,0,1)),**G)
elif ad=='BS':   # yazılı basamaklar: düz kesit, dudaklı oturma taşları
    kam((-1.0,-5.6,3.1),(.05,1.7,1.45),40,900);r=random.Random(19);t=T();t2=T();T().kutu(-30,30,-20,-.35,-2,-.02).ob('pist',5)
    dy,dz=.74,.44
    for i in range(16):
        x=-9+(i%2)*.7;KS=([-9,-6.6,-4.4,-2.2,.2,2.4,4.7,7,9],[-9,-6.2,-4.,-1.8,.2,1.3,3.4,5.6,9],[-9,-6.8,-4.7,-2.5,-.4,.45,2.7,5,9])[i] if i<3 else None
        while x<9:
            if KS:x=max(v for v in KS if v<=x+1e-6)
            w=min(v for v in KS if v>x+1e-6)-x if KS else r.uniform(1.5,2.4);q=t if r.random()<.75 else t2;y=i*dy;z=(i+1)*dz;k=len(q.v);q.profil([(y,z-dz-.02),(y,z-.02),(y+.02,z),(y+dy+.14,z),(y+dy+.14,z-dz-.02)],x+.012,x+w-.012);x+=w
    t.ob('tas',10);t2.ob('kesme',11)
    fo=bpy.data.fonts.load([q for q in('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf') if os.path.exists(q)][0])
    for x,i,b in((-1.5,2,.27),(1.55,2,.27),(-1.0,0,.22),(2.3,1,.22),(-2.9,1,.20)):
        c=bpy.data.curves.new('y','FONT');c.font=fo;c.body='ΤΟΠΟΣ';c.size=b;c.align_x='CENTER';c.extrude=.004;c.space_character=1.12;c.materials.append(M['yazi']);o=bpy.data.objects.new('y',c);S.collection.objects.link(o);o.location=(x,i*dy-.005,(i+1)*dz-.33);o.rotation_euler=(pi/2,r.uniform(-.03,.03),0);o.pass_index=13
    def otur(x,i,renk,pid,ne=None):
        y=i*dy+.44;z=(i+1)*dz;b=1.66;te=L();gi=L();sa=L()
        gi.torna([(.20,0),(.215,.08),(.165,.24),(.18,.42),(.19,.50),(.07,.585)],0,.06,22,lambda a,q:(1-.26*abs(sin(a)))*(1+.04*sin(10*a+x)))
        for s in(-1,1):
            kapsul(gi,(s*.10,.04,.10),(s*.13,-.40,.11),.115,.10,12);kapsul(gi,(s*.13,-.40,.11),(s*.13,-.44,-.30),.10,.10,12);kapsul(te,(s*.13,-.43,-.24),(s*.13,-.44,-.40),.045,.035);kapsul(te,(s*.13,-.42,-.405),(s*.13,-.58,-.41),.04,.03,8)
            el=(s*.13,-.36,.27) if not(ne and s>0) else (.10,-.44,.42);di=(s*.27,-.06,.26);kapsul(gi,(s*.19,.06,.49),di,.062,.052);kapsul(te,di,el,.040,.030)
        kapsul(gi,(0,.05,.09),(0,-.42,.12),.135,.12,12);kapsul(gi,(0,-.42,.12),(0,-.45,-.31),.12,.14,12)
        te.torna([(.05,.54),(.048,.66)],0,.05,12);te.torna([(.004,.635),(.058,.655),(.083,.70),(.090,.75),(.083,.81),(.004,.86)],0,.03,18);kapsul(te,(0,-.055,.755),(0,-.075,.715),.011,.018,7)
        sa.torna([(.085,.72),(.100,.76),(.099,.81),(.07,.875),(.004,.90)],0,.055,18,lambda a,q:1+.05*sin(9*a))
        for s in(-1,1):sa.kutu(*sorted((s*.016,s*.050)),-.064,-.03,.778,.786);sa.kutu(*sorted((s*.024,s*.040)),-.066,-.03,.748,.762)
        sa.kutu(-.02,.02,-.062,-.03,.688,.693);g=r.uniform(-.22,.22)
        for q,m in((te,'ten'),(gi,renk),(sa,'sac')):q.tasi(x,y,z,g).ob(m,pid,False)
        if ne=='kolye':q=L();[q.torna([(.012,.40),(.018,.415),(.012,.43)],.10+.085*cos(a),-.47,7) for a in np.linspace(0,2*pi,13)[:-1]];q.v=[(X,Y,Z+.05*sin(j)) for j,(X,Y,Z) in enumerate(q.v)];q.torna([(.09,.42),(.105,.44),(.09,.46),(.075,.44)],.10,-.47,18);q.tasi(x,y,z,g).ob('altin',98,False)
        if ne=='deri':q=L();[q.kutu(-.02,.32,-.60,-.36,.40+j*.035,.43+j*.035) for j in range(3)];q.tasi(x,y,z,g).ob('deri',98)
    L1=[(-2.35,3,'krem',90,'kolye'),(-1.45,3,'k4',91,None),(-.75,3,'mor',92,'kolye'),(.95,3,'deri',93,'deri'),(1.7,3,'yesil',94,None),(2.5,3,'k2',95,'deri')]
    for a in L1:otur(*a)
    rk=('k1','mavi','k2','krem','k4','yesil','mor','k3');j=0
    for i in range(5,14):
        x=-5.5-i*.12
        while x<5.5+i*.12:
            if r.random()<.86:otur(x,i,rk[(j*3+i)%8],90+j%6)
            j+=1;x+=r.uniform(.58,.80)
    bitir(dict(kuyum=(-1.55,2*dy+.2,3*dz),deri=(1.55,2*dy+.2,3*dz),k1=(-1.5,3*dy+.3,4*dz+.7),d1=(1.7,3*dy+.3,4*dz+.7),orta=(0,2,1.6)),**G)
elif ad in('ES','AS','DS'):   # doğu ucu: önce ve sonra
    r=random.Random(20);kam(*(((LX-47,-21,27),(LX-1,1.,1.5),33) if ad!='DS' else ((LX-24.5,-8.4,2.7),(LX-11,1.2,1.7),37)),20000);arazi(True);tribun(True,lambda x,y:x>30);tuneller(True,(1,));dag2();kentler(r)
    ar=ad!='ES';kalabalik(9500,lambda x,y,i:x>32 and(not ar or i>3),k=7,toh=5)
    if ar:
        t=T();m=T();t2=T();C=(LX-9,0);n=64;ax,ay=24.,16.2
        for q in range(n):   # oval koruma duvarı: ilk üç sırayı örter
            a,b=2*pi*q/n,2*pi*(q+1)/n;A,B=[(C[0]+ax*cos(e),C[1]+ay*sin(e),cos(e)*ay/math.hypot(ay*cos(e),ax*sin(e)),sin(e)*ax/math.hypot(ay*cos(e),ax*sin(e))) for e in(a,b)]
            if A[0]>LX and abs(A[1]+B[1])/2<TU+.2:dilim(t,A,B,0,.8,3.0,3.5);continue
            dilim(t,A,B,0,.8,-.3,3.4);dilim(m,A,B,-.12,.92,3.4,3.65)
        t.ob('mer17',30);m.ob('kan',30)
        for i,(x,y,g,rn) in enumerate(((LX-17,-3.6,pi/2,'k2'),(LX-14.8,-3.2,-pi/2,'k3'),(LX-14.8,1.6,pi/2+.1,'k4'))):   # gladyatörler
            adam(x,y,0,g,rn,90+i,5,1.78);t=T();k0,k1=yer(x,y,g,(.27,-.56,1.50)),yer(x,y,g,(.30,-1.12,1.66));kapsul(t,k0,k1,.03,.015,6);t.ob('celik',90+i);t=L();t.kutu(-.62,.06,-.66,-.58,.62,1.42);t.tasi(x,y,0,g).ob(('k4','kan','bronz')[i],90+i);t=L();t.torna([(.115,1.55),(.13,1.60),(.13,1.70),(.10,1.80),(.01,1.86)],0,-.19,14);t.tasi(x,y,0,g).ob('bronz',90+i,False)
        aslan(LX-10.6,2.2,-pi/2+.25,96,1.25)
        for i in range(2):T().kutu(LX-20+i*22,LX-19.2+i*22,(-9,-8)[i],(-8.2,-7.2)[i],0,1.1).ob('mer17',51)
    else:
        for i in range(6):kosucu(LX-22+i*2.6,-6+i*1.6,-pi/2,i)
    bitir(dict(duvar=(LX-9-20,-8.,3.4),aslan=(LX-10.8,2.2,1.6),glad=(LX-16,-3.4,1.6),orta=(LX-9,0,0),tunel=(LX+R0+4,0,4),duvar2=(LX-33,0,3.4)),**G)
