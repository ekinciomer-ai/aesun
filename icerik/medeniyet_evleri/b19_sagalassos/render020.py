"""Bölüm 19 · Sagalassos Antoninler Çeşmesi. VS bugün uçuş, GS bugün geniş, US MS 170 geniş (aynı bitiş kamerası); K0 boş teras, K1 havuz, K2 sütunlar, K3 alınlıklar, K4 tamam,
RB yıkıntı, RT toprak altında, KZ kazı ve birleştirme, YS bugün (hepsi aynı kamera); SU şelale yakın, DI Dionysos yakın. +y kuzey (dağ), çeşme ön yüzü -Y. Çevre yapılar temsilî."""
from klasik import *
for a,c in dict(kahve=(.62,.40,.26),yesl=(.36,.50,.38),kap=(.50,.57,.66),siyah=(.40,.38,.38),kirec=(.90,.85,.75),duvar19=(.70,.66,.55),kaplama=(.62,.60,.50),suk=(.86,.95,.98),kaya19=(.58,.52,.43),yag=(.50,.36,.22),sari=(.92,.66,.10)).items():M[a]=mat(a,c,.8,'damar' if a in('kahve','yesl','kap','siyah') else None,o=.8)
M['suk2']=mat('suk2',(.52,.80,.90),.4,o=.3);M['su']=mat('su',(.18,.50,.60),.3,o=.4);karis('dagy',(.62,.57,.42),(.48,.50,.27),.035);karis('ova19',(.58,.56,.32),(.44,.50,.22),.03);karis('mey',(.72,.65,.50),(.62,.58,.36),.12)
AX=(-12.1,-7.35,-3.15,3.15,7.35,12.1);W2=(2.05,1.35,1.30,1.30,1.35,2.05);ZP=2.0;HS=4.55;ZK=ZP+HS;HK=1.05;YD=2.6
RENK=(('kap','kap'),('kahve','yesl'),('siyah','yesl'),('yesl','siyah'),('yesl','kahve'),('kap','kap'))
def prizma(t,P,y0,y1):   # x-z çokgenini y boyunca uzat
    n=len(t.v);m=len(P);t.v+=[(x,y0,z) for x,z in P]+[(x,y1,z) for x,z in P];t.f+=[tuple(n+i for i in range(m)),tuple(n+m+i for i in reversed(range(m)))]+[(n+i,n+m+i,n+m+(i+1)%m,n+(i+1)%m) for i in range(m)]
def cesme(kat=9,su=True,heyk=True,bugun=False,det=0,sec=None):
    """kat: 1 havuz+kaide, 2 +sütunlar+arka duvar, 3 +üst; sec: yalnız bu bölmeler"""
    r=random.Random(9);B9=[i for i in range(6) if sec is None or i in sec]
    if kat>=1:
        t=T();t.kutu(-1.8,1.8,YD-.03,YD+.4,0,ZP-.01)
        for s in(-1,1):a,b=sorted((s*1.75,s*10.0));t.kutu(a,b,-1.2,YD,0,ZP-.2).kutu(a+(.0 if s<0 else -.12),b+(.12 if s<0 else 0),-1.32,YD+.01,ZP-.2,ZP)
        for s in(-1,1):a,b=sorted((s*10.0,s*14.3));t.kutu(a,b,-4.7,YD,0,.35).kutu(a+.06,b-.06,-4.62,YD,.35,ZP-.22).kutu(a-.03,b+.03,-4.78,YD+.02,ZP-.22,ZP+.003)
        t.ob('kirec',40);t=T();t.kutu(-9.98,9.98,-4.75,-4.3,0,.25).kutu(-9.98,9.98,-4.68,-4.40,.25,1.32).kutu(-9.98,9.98,-4.78,-4.28,1.32,1.50);n=9
        for i in range(n+1):x=-9.7+i*19.4/n;t.kutu(x-.18,x+.18,-4.80,-4.6,.2,1.40)
        t.ob('mer18',41);T().kutu(-9.98,9.98,-4.4,-1.2,0,.12).kutu(-1.74,1.74,-1.21,YD-.04,0,.12).ob('kaplama',41)
        q=T();[q.kutu(-9.7+i*19.4/n+.42,-9.7+(i+1)*19.4/n-.42,-4.72,-4.66,.45,1.12) for i in range(n)];q.ob('kaplama',41)
    if kat>=2:
        t=T();t.duvar(-14.2,14.2,ZP,ZK+HK+.02,[(-1.7,1.7,ZP,6.95)]+[(x-.65,x+.65,ZP+.55,5.3) for x in(-9.4,-5.25,5.25,9.4)],YD,YD+.5);t.ob('duvar19',43)
        t=T()
        for x in(-9.4,-5.25,5.25,9.4):   # sığ kemerli nişler
            t.kutu(x-.66,x+.66,YD+.34,YD+.52,ZP+.5,5.35);t.kutu(x-.85,x-.65,YD-.10,YD+.1,ZP+.5,5.3).kutu(x+.65,x+.85,YD-.10,YD+.1,ZP+.5,5.3).kutu(x-.84,x+.84,YD-.19,YD+.1,ZP+.3,ZP+.55)
            for i in range(10):a,b=pi*i/10,pi*(i+1)/10;prizma(t,[(x+.66*cos(a),5.3+.66*sin(a)),(x+.88*cos(a),5.3+.88*sin(a)),(x+.88*cos(b),5.3+.88*sin(b)),(x+.66*cos(b),5.3+.66*sin(b))],YD-.12,YD+.02)
            prizma(t,[(x+.66*cos(pi*i/12),5.3+.66*sin(pi*i/12)) for i in range(13)],YD-.02,YD-.01+.02)
        t.ob('kirec',43);t=T();K=24;zs=5.25   # orta niş ve istiridye
        for i in range(K):
            a,b=pi*i/K,pi*(i+1)/K;k=len(t.v);t.v+=[(1.7*cos(a),YD+1.45*sin(a),ZP),(1.7*cos(b),YD+1.45*sin(b),ZP),(1.7*cos(b),YD+1.45*sin(b),zs),(1.7*cos(a),YD+1.45*sin(a),zs)];t.f.append((k,k+1,k+2,k+3))
        t.ob('kaplama',44-1);t=T();NA,NB=88,10
        for j in range(NB+1):
            f=pi/2*j/NB
            for i in range(NA+1):
                a=pi*i/NA;q=1-.055*(1-abs(cos(11*a)))*(sin(f)**.6);R_=1.7*q;t.v.append((R_*sin(f)*cos(a),YD+1.45*q*cos(f),zs+R_*sin(f)*sin(a)))
        t.f=[(j*(NA+1)+i,j*(NA+1)+i+1,(j+1)*(NA+1)+i+1,(j+1)*(NA+1)+i) for j in range(NB) for i in range(NA)];t.ob('mer18',43,False)
        t=T()
        for i in range(16):a,b=pi*i/16,pi*(i+1)/16;prizma(t,[(1.70*cos(a),zs+1.70*sin(a)),(2.02*cos(a),zs+2.02*sin(a)),(2.02*cos(b),zs+2.02*sin(b)),(1.70*cos(b),zs+1.70*sin(b))],YD-.16,YD+.05)
        t.kutu(-1.9,1.9,YD-.35,YD+.3,zs-.42,zs-.02).kutu(-1.25,1.25,YD-1.15,YD+.3,zs-.34,zs-.06);t.profil([(YD-1.15,zs-.34),(YD-.2,zs-1.15),(YD,zs-1.15),(YD,zs-.34)],-1.0,1.0);t.ob('kirec',43)
        for i in B9:   # sütunlar
            x,w=AX[i],W2[i];g=T()
            for e,mm in zip((-1,1),RENK[i]):
                X=x+e*(w-.42);YY=(-4.05,-.9) if i in(0,5) else (-.62,)
                for y in YY:
                    c=T();rr=.30;zb=ZP;g.kutu(X-.46,X+.46,y-.46,y+.46,zb,zb+.14);g.torna([(.44,zb+.14),(.45,zb+.24),(.35,zb+.30),(.40,zb+.38),(.32,zb+.44)],X,y,18);zt=ZK-.66;c.torna([(.30,zb+.43),(.295,zb+2),(.255,zt)],X,y,24);c.ob(mm,44+i,False)
                    g.torna([(.25,zt),(.28,zt+.03),(.26,zt+.3),(.30,zt+.46),(.38,zt+.56)],X,y,18);yap(g,X,y,zt+.02,.64,.30);g.kutu(X-.44,X+.44,y-.44,y+.44,zt+.56,ZK)
                    if det:[tel(g,[(X+cos(a)*.30*(1+.12*q),y+sin(a)*.30*(1+.12*q),zt+.64*(.50+.08*q)) for q in range(5)],.03,.035,6) or kapsul(g,(X+cos(a)*.44-sin(a)*.05,y+sin(a)*.44+cos(a)*.05,zt+.50),(X+cos(a)*.44+sin(a)*.05,y+sin(a)*.44-cos(a)*.05,zt+.50),.08,.08,10) for a in(pi/4,3*pi/4,5*pi/4,7*pi/4)]
                g.kutu(X-.30,X+.30,YD-.22,YD+.03,ZP,ZK-.6).kutu(X-.42,X+.42,YD-.34,YD+.03,ZK-.6,ZK).kutu(X-.40,X+.40,YD-.32,YD+.03,ZP,ZP+.3)
            g.ob('kirec',44+i)
    if kat>=3:
        def ent(t,x0,x1,y0,y1,z):
            t.kutu(x0,x1,y0,y1,z,z+.17).kutu(x0-.03,x1+.03,y0-.03,y1,z+.17,z+.36).kutu(x0-.09,x1+.09,y0-.09,y1,z+.36,z+.43).kutu(x0-.01,x1+.01,y0-.01,y1,z+.43,z+.74).kutu(x0-.12,x1+.12,y0-.12,y1,z+.74,z+.80).kutu(x0-.32,x1+.32,y0-.32,y1,z+.80,z+.93).kutu(x0-.38,x1+.38,y0-.38,y1,z+.93,z+HK)
            for i in range(int((x1-x0)/.2)):t.kutu(x0+i*.2+.03,x0+i*.2+.13,y0-.24,y0,z+.70,z+.80)
        t=T();ent(t,-14.1,14.1,YD-.30,YD+.5,ZK+.004);t.ob('kirec',43)
        for i in B9:
            x,w=AX[i],W2[i];yf=(-4.05,-.62)[i in(1,2,3,4)]-.34;t=T();ent(t,x-w+.10,x+w-.10,yf,YD-.32,ZK);z=ZK+HK+.01;b=w+.26;d=T()
            d2=[(x-w+.3+k*(2*w-.6)/5,yf-.02,ZK+.585) for k in range(6)]   # friz: maskeler ve filizler
            for X,Y,Z in d2:kapsul(d,(X,Y+.04,Z),(X,Y-.07,Z),.13,.09,10)
            if i in(1,4):   # üçgen alınlık
                prizma(t,[(x-b+.2,z),(x+b-.2,z),(x,z+.95)],yf+.05,YD+.3)
                for e in(-1,1):prizma(t,[(x+e*b,z-.02),(x,z+1.05),(x,z+1.30),(x+e*(b+.02),z+.20)],yf-.36,YD+.32)
            elif i in(2,3):   # kemerli alınlık
                P=[(x+(b-.12)*cos(pi*k/16),z+.92*sin(pi*k/16)) for k in range(17)];prizma(t,P,yf+.05,YD+.3)
                for k in range(16):a,c=pi*k/16,pi*(k+1)/16;prizma(t,[(x+(b-.14)*cos(a),z+.90*sin(a)),(x+(b+.06)*cos(a),z+1.16*sin(a)),(x+(b+.06)*cos(c),z+1.16*sin(c)),(x+(b-.14)*cos(c),z+.90*sin(c))],yf-.36,YD+.32)
            else:   # uçlarda ortası açık alınlık
                for e in(-1,1):prizma(t,[(x+e*b,z-.02),(x+e*b*.36,z+.92),(x+e*b*.36,z+1.17),(x+e*(b+.02),z+.20)],yf-.36,YD+.32);prizma(t,[(x+e*(b-.2),z),(x+e*b*.38,z+.86),(x+e*b*.38,z)],yf+.05,YD+.3)
                t.torna([(.30,z),(.16,z+.15),(.13,z+.35),(.36,z+.70),(.40,z+.95),(.22,z+1.1),(.10,z+1.3),(.02,z+1.42)],x,yf+.35,16)
            if i in(1,2,3,4):kapsul(d,(x,yf+.10,z+.42),(x,yf-.10,z+.42),.24,.17,14)
            t.ob('kirec',50+i);d.ob('mer18',50+i,False)
    if kat>=2 and heyk:
        for i in B9:
            x=AX[i]
            if i in(0,5):dion(x,-2.55,ZP,1.25,1 if i==0 else -1,60+i,det);continue
            if bugun and i in(1,3):continue
            T().kutu(x-.45,x+.45,.55,1.45,ZP,ZP+.45).kutu(x-.52,x+.52,.48,1.52,ZP+.45,ZP+.55).ob('kirec',60+i);figur(x,1.0,ZP+.55,2.75,'heykel',60+i,0,True,((.5,.9),(.9,-.3),(.6,.5),(-.3,.8))[i-1])
    if su and kat>=1:
        T().kutu(-9.95,9.95,-4.45,-1.22,.12,1.18).kutu(-1.74,1.74,-1.22,YD-.05,.12,1.18).ob('su',42);r2=random.Random(5);t=T();s=T();NA,NB=44,18;V=[]   # şelale: tek yüzey, çizgileri renkle
        for q in range(NB+1):
            v=q/NB
            for k in range(NA+1):u=k/NA*2-1;V.append((u*(1.02+.26*v)+.015*sin(q*1.1+k*.8)*v,YD-1.17-.95*v**.5-.035*sin(k*.9+.4*sin(q*.5))*min(1,v*3),zs_-(zs_-1.16)*v**1.6+(0 if q else .02)))
        t.v=list(V);s.v=list(V);sr=[r2.random() for _ in range(NA)]
        for k in range(NA):
            for q in range(NB):(s if sr[k]<.30 or(sr[k]<.45 and q%7>2) else t).f.append((q*(NA+1)+k,q*(NA+1)+k+1,(q+1)*(NA+1)+k+1,(q+1)*(NA+1)+k))
        t.ob('suk',42,False);s.ob('suk2',42,False)
        f=T()
        for _ in range(60):a=r2.random()*6.3;R_=r2.random()**.5;x,y=1.7*R_*cos(a),YD-2.2+.75*R_*sin(a);q=r2.uniform(.08,.20);f.torna([(q,1.17),(q*.9,1.17+q*.45),(.01,1.17+q*.8)],x,y,9)
        f.ob('suk',42,False);g=T()
        for k in range(26):x,y=r2.uniform(-9.5,9.5),r2.uniform(-4.2,-1.7);w=r2.uniform(.3,.9);n=len(g.v);g.v+=[(x-w,y,1.19),(x,y-.05,1.19),(x+w,y,1.19),(x,y+.05,1.19)];g.f.append((n,n+1,n+2,n+3))
        g.ob('suk',42)
zs_=5.2
def dion(x,y,z,s,yon,pid,det=0):
    """sarhoş Dionysos, yanındaki küçük satire yaslanır (yontu)"""
    J=lambda a,b,c:(x+yon*a*s,y-b*s,z+.35+c*s);T().kutu(x-1.0*s,x+1.0*s,y-.52*s,y+.52*s,z,z+.35).ob('kirec',pid);t=T();vx=(.016 if det else .035)*s
    # Dionysos: ağırlık sağ bacakta, gövde satire doğru eğik
    tel(t,[J(-.20,.02,1.02),J(-.25,.10,.56),J(-.25,.02,.12)],.135*s,.075*s,14);kapsul(t,J(-.25,.0,.07),J(-.29,.24,.05),.070*s,.055*s,10);tel(t,[J(.02,.04,1.02),J(.10,.22,.58),J(.02,.02,.14)],.130*s,.072*s,14);kapsul(t,J(.02,.02,.08),J(.06,.26,.05),.070*s,.055*s,10)
    tel(t,[J(-.10,.02,1.06),J(-.08,.03,1.25),J(-.03,.01,1.48),J(.0,.0,1.60)],.190*s,.235*s,18);kapsul(t,J(-.20,.02,1.02),J(.03,.02,1.02),.150*s,.150*s,14);kapsul(t,J(-.24,.0,1.63),J(.24,.0,1.59),.130*s,.125*s,14)
    for q in(-1,1):kapsul(t,J(-.02+q*.09,.135,1.55),J(-.02+q*.13,.13,1.53),.085*s,.075*s,12)
    kapsul(t,J(-.07,.15,1.12),J(-.06,.15,1.34),.075*s,.08*s,12);kapsul(t,J(.0,.0,1.70),J(.03,.02,1.86),.075*s,.068*s,12)
    tel(t,[J(-.27,.0,1.62),J(-.45,.03,1.86),J(-.46,.03,1.92),J(-.26,.02,2.20),J(-.04,.0,2.25)],.105*s,.058*s,14)   # sağ kol başın üstünde
    tel(t,[J(.24,.0,1.62),J(.46,-.05,1.42),J(.80,-.06,1.27)],.092*s,.060*s,12);tel(t,[J(.80,-.06,1.27),J(.89,.04,1.20),J(.88,.15,1.10)],.066*s,.046*s,10)   # sol kol satirin omzunda
    # satir
    tel(t,[J(.62,.0,.72),J(.68,.12,.40),J(.64,.0,.10)],.10*s,.055*s,12);kapsul(t,J(.64,.0,.05),J(.68,.20,.04),.055*s,.045*s,9);tel(t,[J(.76,.0,.72),J(.86,.06,.38),J(.86,-.06,.10)],.10*s,.055*s,12);kapsul(t,J(.86,-.05,.05),J(.92,.13,.04),.055*s,.045*s,9)
    tel(t,[J(.69,.0,.72),J(.68,.02,.92),J(.66,.0,1.12)],.145*s,.165*s,14);kapsul(t,J(.54,.0,1.18),J(.80,.0,1.16),.085*s,.08*s,12);kapsul(t,J(.66,.0,1.22),J(.64,.03,1.34),.058*s,.055*s,10);tel(t,[J(.54,.0,1.17),J(.34,.10,1.14),J(.10,.16,1.18)],.055*s,.038*s,10);tel(t,[J(.82,.0,1.15),J(.98,.08,.96),J(.90,.22,.86)],.055*s,.038*s,10)
    yontu(t,'heykel',pid,vx);t=T()   # kalça örtüsü ve kıvrımlar
    for i in range(15):u=i/14;kapsul(t,J(-.38+.54*u,.10+.12*sin(pi*u),1.04+.05*sin(u*4)),J(-.42+.42*u-.03,.12+.14*sin(pi*u),.42+.26*u+.03*sin(i*2)),.045*s,.055*s,8)
    tel(t,[J(-.36,.10,1.04),J(-.12,.24,1.00),J(.14,.16,1.10)],.065*s,.065*s,10);tel(t,[J(-.40,-.05,1.05),J(-.46,-.02,.6),J(-.44,.0,.12)],.07*s,.10*s,10);yontu(t,'mer2',pid,vx)
    c=J(.06,.05,2.02);yuz(c[0],c[1],c[2],.172*s,yon*.30,'heykel',pid,0,.5);b=J(.63,.06,1.47);yuz(b[0],b[1],b[2],.130*s,-yon*.55,'heykel',pid,.8,1);t=T();r=random.Random(3)   # saç, asma çelengi, üzüm
    for i in range(26):a=-.5+(pi+1.)*i/25;P=[J(.06+.165*cos(a)*(1+.10*(q%2)),.03-.05*q*.6,2.03+.19*sin(a)-.02*q+.012*(i%2)) for q in range(5)];tel(t,P,.034*s,.028*s,7)
    for e in(-1,1):tel(t,[J(.06+e*.15,.04,2.0),J(.06+e*.17,.05,1.88),J(.06+e*.13,.09,1.78),J(.06+e*.16,.10,1.70)],.036*s,.022*s,8)
    for i in range(18):a=-.5+(pi+1.)*i/17;kapsul(t,J(.63+.13*cos(a),.03,1.48+.15*sin(a)),J(.63+.15*cos(a),-.07,1.47+.16*sin(a)),.034*s,.03*s,7)
    t.ob('mer2',pid,False);t=T()
    for i in range(17):a=.05+pi*.9*i/16;p=J(.06+.185*cos(a),.115,2.05+.155*sin(a));kapsul(t,p,J(.06+.215*cos(a),.14,2.05+.20*sin(a)),.042*s,.012*s,6)
    for k in range(22):q=int((k*.9)**.5*1.0);u=k/21;R_=.085*(1-u)+.015;a=k*2.4;kapsul(t,J(.93+R_*cos(a),.27+R_*sin(a)*.8,.84-.26*u),J(.93+R_*cos(a),.29+R_*sin(a)*.8,.83-.26*u),.034*s,.032*s,8)
    t.ob('mer2',pid,False)
    for e in(-1,1):t=T();kapsul(t,J(.63+e*.115,.02,1.50),J(.63+e*.20,.0,1.60),.035*s,.008*s,8);t.ob('heykel',pid,False)
def zz(x,y):
    n=noise.noise(Vector((x*.03,y*.03,2)));k=max(0,y-7);s=max(0,-y-46);yan=max(0,abs(x)-34)
    if y>7:z=min(k,34)*.42+max(0,k-34)*.62+(max(0,k-150)*.7)
    else:z=-s*.36
    z+=yan*.05*(1 if x>0 else -1)*(1 if y<7 else .3)
    return z+n*min(6,.06*(k+s+yan))*(1+.02*k)+(.10*noise.noise(Vector((x*.15,y*.15,1))) if k+s+yan<=0 else 0)-.06
def dag3(eski):
    X=[-420+i*9 for i in range(42)]+[-42+i*2. for i in range(43)]+[44+i*9 for i in range(46)];Y=[-330+i*7 for i in range(40)]+[-50+i*2. for i in range(32)]+[14+i*4 for i in range(24)]+[112+i*10 for i in range(38)]
    v=[]
    for y in Y:
        for x in X:
            z=zz(x,y)
            if y>90:z+=38*max(0,noise.noise(Vector((x*.012,y*.012,6)))+.15)*min(1,(y-90)/80)+7*abs(noise.noise(Vector((x*.05,y*.05,8))))
            v.append((x,y,z))
    nx=len(X);F=[(j*nx+i,j*nx+i+1,j*nx+nx+i+1,j*nx+nx+i) for j in range(len(Y)-1) for i in range(nx-1)]
    def kay(q):
        P=[v[i] for i in q];e=(max(p[2] for p in P)-min(p[2] for p in P))/max(1,math.dist(P[0][:2],P[2][:2]));return P[0][1]>70 and e+.25*noise.noise(Vector((P[0][0]*.04,P[0][1]*.04,3)))>.62
    ob('ar',v,[q for q in F if not kay(q)],'mey' if eski else 'dagy',6,False);ob('ar2',v,[q for q in F if kay(q)],'kaya19',5,False)
    v=[];f=[]
    for j,(yy,hh,z0) in enumerate(((900,330,330),(1500,520,420))):
        n=len(v)
        for i in range(170):x=-2600+i*31;q=max(0,noise.noise(Vector((i*.10,j*5.,4)))+.5)*hh;v+=[(x,yy,-300),(x,yy,z0+q)]
        for i in range(169):b=n+2*i;f.append((b,b+2,b+3,b+1))
    ob('dag',v,f,'tepe',9)
def onur(eski,r):   # meydandaki onur sütunları
    for i,(x,y) in enumerate(((-18.5,-6.5),(18.5,-6.5),(-18.5,-38),(18.5,-38))):
        if i>1:continue
        t=T();t.kutu(x-1.5,x+1.5,y-1.5,y+1.5,0,.4).kutu(x-1.2,x+1.2,y-1.2,y+1.2,.4,.75).kutu(x-.8,x+.8,y-.8,y+.8,.75,2.5).kutu(x-.95,x+.95,y-.95,y+.95,2.5,2.8);kor(t,x,y,2.8,9.2,.50,22);t.ob('kirec',70+i)
        if eski:T().kutu(x-.6,x+.6,y-.6,y+.6,12.0,12.4).ob('kirec',70+i);figur(x,y,12.4,2.7,'bronz',70+i,0,True,(.5,.9))
def cevre(eski,r,yakin=False):
    if eski:
        stoa(-23,6,-23,-44,5,4.8,150,1) if 0 else stoa(-23.5,-44,-23.5,5,5,4.8,150,1) if 0 else None
        for s,p in((-1,150),(1,153)):   # meydanın iki yanındaki sundurma
            (stoa(-24,5,-24,-46,5.5,4.8,p,1) if s<0 else stoa(24,-46,24,5,5.5,4.8,p,1))
        E=[]
        for j in range(9):
            for i in range(-13,14):
                x=i*15+r.uniform(-1.5,1.5)+(j%2)*7;y=20+j*13.5+r.uniform(-1,1)
                if r.random()<.10+.05*j or(abs(x)<9 and j==0):continue
                E.append((x,y));p=100+3*((i*5+j*3)%16);ev(x,y,min(zz(x-4,y-4),zz(x+4,y-4))+.6,r.uniform(9,11.5),r.uniform(7,8.5),r.uniform(4.4,6.6),r.choice((0,0,pi/2)),p,('siva','siva2','duvar')[(i+j)%3],j<3)
        for j in range(12):
            for i in range(-13,14):
                x=i*15+r.uniform(-1.5,1.5)+(j%2)*7;y=-60-j*14+r.uniform(-1,1)
                if r.random()<.12:continue
                ev(x,y,min(zz(x-4,y-4),zz(x+4,y-4))+.5,r.uniform(9,11.5),r.uniform(7,8.5),r.uniform(4.4,6.6),r.choice((0,0,pi/2)),100+3*((i*5+j*3)%16),('siva','siva2','duvar')[(i+j)%3],j<4)
        for j in range(3):
            for i in range(7):
                for s in(-1,1):x,y=s*(40+i*15),-8-j*15;ev(x,y,min(zz(x-4,y-4),zz(x+4,y-4))+.5,10,8,r.uniform(4.4,6.6),r.choice((0,pi/2)),100+3*((i+5*j)%16),('siva','siva2','duvar')[(i+j)%3])
        agac([(x,y,zz(x,y),r.uniform(3,7)) for x,y in((r.uniform(-260,260),r.uniform(145,330)) for _ in range(500))]+[(x,y,zz(x,y),r.uniform(3,5)) for x,y in((r.uniform(-200,200),r.uniform(16,130)) for _ in range(120)) if min((math.hypot(x-a,y-b) for a,b in E),default=99)>7.5])
    else:
        t=T();w=T();q=T()
        for s in(-1,1):
            for i in range(14):
                y=4-i*3.7;x=s*24
                if r.random()<.6:kor(t,x,y,0,4.6,.33,12) if r.random()<.35 else bb.kirik(t,x,y,0,r.uniform(.6,3.))
            bb.yirtik(w,s*29.5,5,s*29.5,-46,3.2,.9,lambda a,b:-.2)
        for _ in range(26):bb.yirtik(w,*(lambda x,y:(x,y,x+r.uniform(5,14),y))(r.uniform(-150,140),r.choice((-1,1))*0+r.uniform(16,110)),2.6,.8,zz)
        for _ in range(26):bb.yirtik(w,*(lambda x,y:(x,y,x,y+r.uniform(5,12)))(r.uniform(-150,140),r.uniform(16,110)),2.6,.8,zz)
        for _ in range(60):bb.yirtik(w,*(lambda x,y:(x,y,x+r.uniform(4,12),y) if r.random()<.5 else (x,y,x,y+r.uniform(4,11)))(r.uniform(-150,140),r.uniform(-190,-58)),2.4,.8,zz)
        for _ in range(520):
            x,y=r.uniform(-120,120),r.uniform(-150,95)
            if abs(x)<21 and -44<y<5:continue
            k=r.uniform(.4,1.5);tirtik(q,x,x+k*r.uniform(1,1.8),y,y+k,zz(x,y)-.4,zz(x,y)+k*r.uniform(.3,.7),r,.1)
        t.ob('mer18',62);w.ob('tas',63);q.ob('tas2',64);agac([(x,y,zz(x,y),r.uniform(1.6,5)) for x,y in((r.uniform(-260,260),r.uniform(12,330)) for _ in range(620)) if y>40 or abs(x)>22]+[(x,y,zz(x,y),r.uniform(1.5,4)) for x,y in((r.uniform(-200,200),r.uniform(-250,-52)) for _ in range(260))]);otlar([(x,y,zz(x,y)) for x,y in((r.uniform(-60,60),r.uniform(-100,60)) for _ in range(3800)) if not(abs(x)<22 and -46<y<8)],r,.5)
def meydan(r,eksik):doseme(r,-23,23,-46,-4.8,eksik,'yer');doseme(r,-23,-14.4,-4.8,7,eksik,'yer');doseme(r,14.4,23,-4.8,7,eksik,'yer')
def testi(x,y,z,g,pid,m='siva2'):t=T();t.torna([(.08,0),(.17,.14),(.19,.30),(.09,.46),(.07,.54),(.11,.60)],x,y,14);t.v=[(a,b,c+z) for a,b,c in t.v];t.ob(m,pid,False)
def enkaz(r,k=1.):   # yıkılmış çeşme
    t=T();q=T();c=[T() for _ in range(4)]
    for i in range(150):
        x=r.uniform(-15,15);y=r.gauss(-3.6,2.6);h=max(0,1.7-abs(y+2.4)*.33)*r.random();s=r.uniform(.5,1.5);a=r.random()*6.3;o=L();o.kutu(-s*.8,s*.8,-s*.4,s*.4,-s*.35,s*.35);e=r.uniform(-.5,.5);o.v=[(X*cos(e)-Z*sin(e),Y,X*sin(e)+Z*cos(e)) for X,Y,Z in o.v];o.tasi(x,y,h+.2,a);n=len(t.v);(t if i%3 else q).__class__
        D=t if i%3 else q;n=len(D.v);D.v+=o.v;D.f+=[tuple(n+j for j in f) for f in o.f]
    for i in range(30):x,y=r.uniform(-14,14),r.gauss(-4,2.4);a=r.random()*6.3;h=r.uniform(1.,2.7);z=.3+max(0,1.5-abs(y+2.4)*.3)*r.random();kapsul(c[i%4],(x,y,z),(x+h*cos(a),y+h*sin(a),z+r.uniform(-.2,.6)),.29,.26,16)
    t.ob('kirec',80);q.ob('kaplama',81);[u.ob(m,82+i,False) for i,(u,m) in enumerate(zip(c,('kahve','yesl','kap','siyah')))]
    w=T();bb.yirtik(w,-14.2,YD+.3,14.2,YD+.3,3.4,.7,lambda a,b:0);w.kutu(-10,10,-1.2,YD,0,1.1).ob('duvar19',84)
YS_=lambda u:((-84+60*u,-150+107*u,78-57*u),(-2+2.5*u,6-5*u,2+3*u),32+2*u)
G=dict(gunes=(-.52,-.66,.58),guc=4.2,gg=.85);KK=((-20.5,-19.5,7.2),(-.6,-1.5,3.6),35)
if ad in('VS','GS','US'):
    eski=ad=='US';p,h,f=YS_(0 if ad=='VS' else 1);kam(p,h,f,20000);r=random.Random(19);dag3(eski);meydan(r,0 if eski else .16);cesme(9,True,True,not eski);onur(eski,r);cevre(eski,r)
    if eski:
        for i in range(105):x,y=r.uniform(-20,20),r.uniform(-44,-6.4);kisi(x,y,.06,r.random()*6.3 if y<-10 else pi+r.uniform(-.4,.4),i)
        for i in range(9):
            s=(-1,1)[i%2];x,y=s*19.6,-14-(i//2)*5.6;t=T();[t.kutu(x+a*1.4-.06,x+a*1.4+.06,y+b*1.3-.06,y+b*1.3+.06,0,2.3) for a in(-1,1) for b in(-1,1)];t.kutu(x-1,x+1,y-1.1,y+1.1,0,.9).ob('ahsap',160+i);ob('te',[(x-1.8,y-1.6,2.3+.5*(s<0)),(x+1.8,y-1.6,2.3+.5*(s>0)),(x+1.8,y+1.6,2.3+.5*(s>0)),(x-1.8,y+1.6,2.3+.5*(s<0))],[(0,1,2,3)],('k2','krem','k4','mavi')[i%4],160+i)
    else:
        for i in range(30):x,y=r.uniform(-19,19),r.uniform(-42,-6.6);bb.turist(x,y,.04,i,r.random()*6.3 if i%3 else pi)
    bitir(dict(mer=(0,-3,0),ces=(0,-2,7.6),su=(0,0,3),orta=(0,-2,4),l0=(-14.3,-4.7,.0),l1=(14.3,-4.7,.0),onur=(-18.5,-6.5,12),mey=(0,-24,0)),**G,YOL=YS_ if ad=='VS' and len(sys.argv)>4 else None)
elif ad in('K0','K1','K2','K3','K4','RE','RB','RT','KZ','YS'):
    kam(*KK,20000);r=random.Random(29);bu=ad in('RT','KZ','YS','RB');dag3(not bu);meydan(r,.14 if ad in('KZ','YS') else 0)
    k={'K0':0,'K1':1,'K2':2,'K3':3,'K4':9,'YS':9}.get(ad)
    r=random.Random(39);cevre(not bu,r);onur(not bu or ad=='YS',r) if not bu else onur(False,r) if ad in('YS','KZ') else None
    if ad=='K0':T().kutu(-14.3,14.3,-4.7,YD+.5,-.2,.05).ob('kaplama',39)
    if k:cesme(k,ad in('K4','YS'),ad in('K4','YS'),ad=='YS',0)
    if ad in('K4',):
        H_=[(-9.2,-6.0,pi,0),(-7.6,-5.9,pi-.2,3),(-4.,-7.4,2.,1),(-3.1,-7.7,-1.4,4),(0.6,-5.9,pi,2),(4.2,-6.1,pi+.2,5),(8.,-7.,2.6,1),(-13.2,-9.4,.8,6),(-12.2,-8.7,-2.2,0),(-16.4,-9.5,.9,3),(-2.2,-12.4,2.7,2),(-1.2,-12.8,2.9,4),(11,-9,1,0),(6,-12,-2,3)]
        for x,y,g,i in H_:kisi(x,y,.06,g,i)
        for x,y in((-8.6,-5.4),(-4.8,-5.3),(1.4,-5.3),(3.4,-5.4),(-15.7,-9.2)):testi(x,y,.06,0,98)
    if ad=='YS':
        for i,(x,y,g) in enumerate(((-8.8,-7.2,pi),(-7.7,-7.4,pi),(-2.4,-8.4,2.8),(1.4,-7.6,pi),(2.4,-7.9,3.),(7,-9,2.4),(-14.4,-12.6,2.4),(-13.3,-13.1,2.6),(10,-8,2.))):bb.turist(x,y,.04,i,g)
        t=T();[kapsul(t,(x,-6.3,0),(x,-6.3,.95),.035,.035,8) for x in(-14+q*3.5 for q in range(9))];[kapsul(t,(-14+q*3.5,-6.3,.88),(-10.5+q*3.5,-6.3,.88),.018,.018,6) for q in range(8)];t.ob('celik',98)
    if ad in('RB','RE'):
        enkaz(r)
    if ad=='RT':   # yamaçtan inen toprak
        n=60;v=[];
        for j in range(n):
            for i in range(n):x=-19+38*i/(n-1);y=-11.5+20*j/(n-1);e=min(1,min(x+19,19-x)/7,(y+11.5)/6);e=max(0,e);e=e*e*(3-2*e);v.append((x,y,-.15+e*(1.9+.10*max(0,y+4)+1.1*noise.noise(Vector((x*.13,y*.13,4)))+.25*noise.noise(Vector((x*.6,y*.6,4)))) if y<7.5 else zz(x,y)))
        ob('top',v,[(j*n+i,j*n+i+1,j*n+n+i+1,j*n+n+i) for j in range(n-1) for i in range(n-1)],'dagy',6,False);hz=lambda x,y:v[min(n-1,max(0,round((y+11.5)/20*(n-1))))*n+min(n-1,max(0,round((x+19)/38*(n-1))))][2]
        t=T()
        for _ in range(26):x,y=r.uniform(-13,13),r.uniform(-7,3);s=r.uniform(.5,1.2);tirtik(t,x,x+s*1.5,y,y+s*.8,hz(x,y)-.4,hz(x,y)+s*.35,r,.12)
        t.ob('kirec',80);t=T();[kapsul(t,(x,y,hz(x,y)-.1),(x+1.3,y+.5,hz(x,y)+.35),.28,.25,14) for x,y in((-7,-5),(3,-3.4),(9,-5.6))];t.ob('kahve',82,False)
        otlar([(x,y,hz(x,y)) for x,y in((r.uniform(-17,17),r.uniform(-10,6)) for _ in range(320))]+[(x,y,0) for x,y in((r.uniform(-22,22),r.uniform(-30,-11)) for _ in range(300))],r,.34);agac([(-11,1.5,hz(-11,1.5),2.6),(6.5,2.5,hz(6.5,2.5),3.1),(13.5,-2,hz(13.5,-2),2.2),(-3,-8,hz(-3,-8),1.6)])
    if ad=='KZ':   # birleştirme: soldaki bölmeler ayakta, iskele, dizili parçalar
        cesme(2,False,False,sec=(0,1,2,3));t=T()
        for x in(-9.9,-6.6,-3.3,0,3.3,6.6,9.9):[kapsul(t,(x,y,1.2 if y>-4 else 0),(x,y,9.2),.05,.05,7) for y in(-3.2,-1.7)]
        for z in(3.4,5.4,7.4,9.0):[kapsul(t,(-10.2,y,z),(10.2,y,z),.045,.045,7) for y in(-3.2,-1.7)];[kapsul(t,(x,-3.2,z),(x,-1.7,z),.045,.045,6) for x in(-9.9,-6.6,-3.3,0,3.3,6.6,9.9)]
        t.ob('celik',85);t=T();[t.kutu(-10,10,-3.1+q*.5,-2.65+q*.5,z,z+.06) for z in(3.45,7.45) for q in range(3)];t.ob('yag',86);t=T();q=T();c=[T(),T(),T()]
        for i in range(40):x=-16+(i%10)*3.0+r.uniform(-.3,.3);y=-8.6-(i//10)*2.1;D=t if i%2 else q;(tirtik(D,x,x+r.uniform(.9,1.7),y,y+r.uniform(.6,1.),.05,r.uniform(.4,.8),r,.06) if i%3 else kapsul(c[i%9//3],(x,y,.3),(x+r.uniform(1.2,2.2),y+.2,.3),.28,.26,16))
        t.ob('kirec',80);q.ob('mer18',81);[u.ob(m,82+i,False) for i,(u,m) in enumerate(zip(c,('kahve','yesl','kap')))]
        t=T()   # kule vinç
        X,Y=17.5,1.
        for z in range(0,17):
            for a in(-.5,.5):
                for b in(-.5,.5):kapsul(t,(X+a,Y+b,z),(X+a,Y+b,z+1),.05,.05,6)
            kapsul(t,(X-.5,Y-.5,z),(X+.5,Y-.5,z+1),.035,.035,6);kapsul(t,(X-.5,Y-.5,z),(X-.5,Y+.5,z+1),.035,.035,6)
        for q in range(22):
            x=X+4-q*1.1;[kapsul(t,(x,Y-1.5+a-0*q,17),(x-1.1,Y-1.5+a,17),.05,.05,6) for a in(1.1,1.9)];kapsul(t,(x,Y,18.),(x-1.1,Y,18.),.05,.05,6);kapsul(t,(x,Y-.4,17),(x-.55,Y,18),.03,.03,5);kapsul(t,(x-.55,Y,18),(x-1.1,Y-.4,17),.03,.03,5)
        kapsul(t,(7.35,Y,17),(7.35,Y,9.6),.03,.03,6);t.ob('sari',87);t=T();prizma(t,[(5.9,8.4),(8.8,8.4),(8.8,8.6),(7.35,9.6),(5.9,8.6)],Y-.5,Y+.6);t.ob('kirec',88)
        for i,(x,y,z,g) in enumerate(((-9,-7.2,.05,2.6),(-5.6,-9.6,.05,1.),(-12.4,-11.6,.05,-1.2),(0,-7.3,.05,2.9),(4,-9.8,.05,-2.),(-7,-2.3,3.51,pi),(1.2,-2.2,3.51,2.8),(-3.6,-2.3,7.51,pi),(9,-7.6,.05,2.))):
            bb.turist(x,y,z,i*3+1,g);b=1.72;q=T();q.torna([(.14,z+1.62),(.145,z+1.68),(.10,z+1.80),(.01,z+1.84)],x,y,14);q.ob('sari',90+i%6,False)
    bitir(dict(l0=(-14.3,-4.75,0),l1=(14.3,-4.75,0),h0=(-14.4,-4.7,0),h1=(-14.4,-4.7,9.),havuz=(-3,-4.7,1.4),s1=(-7.35-.93,-.62,4.2),s2=(-7.35+.93,-.62,4.6),s0=(-12.1-1.6,-4.05,4.4),s3=(-3.15-.88,-.62,4.4),al=(-7.35,-1,8.7),al2=(-3.15,-1,8.6),al0=(-12.1,-4.4,8.7),su=(0,.6,3.4),orta=(-1,-1,4),dio=(-12.1,-2.6,3.9),mer=(0,-3,0),vinc=(7.35,1,9.4),parca=(-8,-10,.6),u1=(-7.35,-1,ZK+.5)),**G)
elif ad=='SU':
    kam((-4.6,-11.6,3.3),(.15,.4,3.55),33,20000);r=random.Random(49);dag3(True);meydan(r,0);cesme(9,True,True,False,1);r=random.Random(39);cevre(True,r)
    for x,y,g,i,k in((-2.4,-5.35,pi+.15,1,((.55,.02),(.6,.10))),(2.0,-5.4,pi-.1,3,((.6,.1),(.1,-.5))),(3.2,-6.1,2.3,0,((.1,-.5),(.45,.25)))):insan(x,y,.06,g,('k2','krem','mavi','k4')[i],90+i,k,1.64,.0,.05,1.0)
    testi(-1.25,-4.53,1.5,0,98);testi(1.25,-4.53,1.5,0,98);testi(-3.4,-5.4,.06,0,98);testi(-1.4,-5.3,.06,0,98,'yag')
    bitir(dict(a0=(1.35,.55,1.2),a1=(1.35,.9,5.2),su=(0,.2,3.2),kab=(0,2.6,6.3),havuz=(-1,-3,1.2),istir=(-.7,2.9,6.1)),**G)
elif ad=='DI':
    kam((-13.6,-9.3,3.7),(-11.98,-2.6,3.78),52,20000);r=random.Random(59);dag3(True);meydan(r,0);cesme(9,True,True,False,1,sec=(0,1,2));r=random.Random(39);cevre(True,r)
    s=1.25;J=lambda a,b,c:(-12.1+a*s,-2.55-b*s,ZP+.35+c*s);bitir(dict(dio=J(-.02,.12,1.6),bas=J(.06,.2,2.05),satir=J(.66,.15,1.45),uzum=J(.93,.3,.75),kol=J(-.35,.05,1.95)),**G)
