"""Bölüm 26 · Harran kubbeli evleri. VS bugün uçuş, GS bugün, US 1820'ler (aynı bitiş kamerası); TB yıkıntıdan tuğla toplama; W0-W3 kare duvar, tuğla halkaları, sıva (aynı kamera);
E0 ev bütün, E1 ortadan kesit, E2 hava akışı (aynı kamera); TP içeriden tepe deliği, RM kemerle bağlı odalar, ZN çok kubbeli ev, UT usta. Köy dokusu, eşya ve ölçülerin bir kısmı temsilî."""
from klasik import *
from canli import *
for a,c in dict(bal1=(.76,.56,.36),bal2=(.74,.57,.38),bal3=(.80,.62,.41),bal4=(.69,.52,.34),tug=(.78,.48,.32),tug2=(.70,.41,.27),tug3=(.84,.56,.38),harc=(.72,.58,.42),kest=(.66,.40,.28),icsiva=(.92,.86,.74),tas26=(.74,.68,.58),tas27=(.66,.60,.50),islik=(.14,.10,.08),ahs=(.50,.31,.17),puro=(.94,.93,.90),pusi=(.86,.84,.82),mor2=(.50,.24,.42),yesil2=(.28,.46,.32),kup26=(.74,.44,.27),kil1=(.72,.16,.12),kil2_=(.16,.28,.46),kil3_=(.90,.70,.28),deve=(.78,.60,.38),cad=(.22,.18,.17),beton=(.84,.82,.78),mavib=(.62,.76,.84),sicak=(.90,.24,.12),serin=(.16,.50,.84),alev=(1.,.55,.12)).items():M[a]=mat(a,c,.9,o=.8)
karis('ova26',(.80,.66,.44),(.70,.60,.34),.02);karis('yer26',(.80,.64,.42),(.71,.55,.34),.12);karis('sivab',(.76,.55,.35),(.66,.46,.28),1.1);karis('sivab2',(.80,.60,.40),(.71,.51,.32),.9)
gn=lambda a,b,c:noise.noise(Vector((a,b,c)));ss=lambda x:(lambda q:q*q*(3-2*q))(max(0,min(1,x)))
W0_,HD,HT=2.45,2.15,5.05;RT=.24
def pr(u):return 2.36*(1-u)**.78*(1-.10*u)+RT*u   # kubbe yarıçapı, u: 0 dip, 1 tepe
def kumbet(x,y,i,z=0.,s=1.,g=0.,kapi=None,n=22,m=None,p=None):   # sıvalı kubbeli oda; kapi: yön listesi
    r=random.Random(i*7+3);p=100+2*(i%70) if p is None else p;m=m or ('sivab','sivab2','bal1','bal3')[i%4];h=r.uniform(.94,1.05);t=L();w=W0_
    N=32;PR=[(-.5,1.,0),(HD*.5,1.,0),(HD*.92,.985,.04),(HD*1.02,.93,.35)]   # kare gövdeden daireye
    def nok(a,q):c,s_=cos(a),sin(a);k=w/max(abs(c),abs(s_));return k*(1-q)+min(k,w*1.02)*q
    b=len(t.v);K_=[]
    for zz_,f,q in PR:K_.append([(nok(2*pi*j/N,q)*f,2*pi*j/N,zz_) for j in range(N)])
    for u in(.03,.12,.25,.40,.55,.70,.84,.94,1.):K_.append([(pr(u)*(1+.025*sin(5*a+i)+.02*gn(a*2,u*4,i)),a,HD+.03+(HT-HD)*u*h) for a in(2*pi*j/N for j in range(N))])
    for k in K_:t.v+=[(q*cos(a),q*sin(a),zz_) for q,a,zz_ in k]
    t.f+=[(b+e*N+j,b+e*N+(j+1)%N,b+(e+1)*N+(j+1)%N,b+(e+1)*N+j) for e in range(len(K_)-1) for j in range(N)];t.v=[(X*s,Yy*s,Z*s) for X,Yy,Z in t.v];t.tasi(x,y,z,g).ob(m,p,False)
    k=L();k.torna([(RT*.9,HD+(HT-HD)*h-.02),(RT*.9,HD+(HT-HD)*h+.05)],0,0,12)
    for d in(kapi or ()):q=L();q.kutu(-.48,.48,-w-.03,-w+.1,0,1.72);q.torna([(.48,1.72),(.42,1.95),(.2,2.1)],0,-w+.03,10,lambda a,z_:1) if 0 else None;q.v=[(X*cos(d)-Yy*sin(d),X*sin(d)+Yy*cos(d),Z) for X,Yy,Z in q.v];e=len(k.v);k.v+=q.v;k.f+=[tuple(e+o for o in f) for f in q.f]
    k.v=[(X*s,Yy*s,Z*s) for X,Yy,Z in k.v];k.tasi(x,y,z,g).ob('islik',p)
    if i%3==0:   # basamak taşları
        k=L();[k.kutu(pr(u)*cos(a)-.09,pr(u)*cos(a)+.12,pr(u)*sin(a)-.09,pr(u)*sin(a)+.09,HD+(HT-HD)*u*h-.05,HD+(HT-HD)*u*h+.06) for u,a in((.1,.3),(.28,.5),(.46,.3),(.64,.5),(.8,.3))];k.tasi(x,y,z,g).ob('tas26',p)
def ev_(x,y,plan,i,g=0.,z=0.):   # plan: (sütun, satır) kubbe yerleri
    c,s=cos(g),sin(g)
    for k,(a,b) in enumerate(plan):X,Yy=a*4.86,b*4.86;kumbet(x+X*c-Yy*s,y+X*s+Yy*c,i*9+k,z,1.,g,(0,) if (a,b-1) not in plan and k%2==0 else None)
PL=(((0,0),(1,0)),((0,0),(1,0),(1,1)),((0,0),(1,0),(0,1),(1,1)),((0,0),(1,0),(2,0),(2,1)),((0,0),(1,0),(2,0),(0,1),(2,1)),((0,0),(1,0),(2,0),(0,1),(1,1),(2,1)))
def hz(x,y):return 7*ss((1-math.hypot((x-70)/90,(y-150)/60))/.7)*(1+.3*gn(x*.04,y*.04,2))+.25*gn(x*.05,y*.05,4)*ss((math.hypot(x,y-10)-40)/30)
def arazi():
    X=[-1800+i*70 for i in range(24)]+[-160+i*8 for i in range(41)]+[190+i*70 for i in range(24)];Y=[-500+i*40 for i in range(9)]+[-160+i*8 for i in range(50)]+[260+i*80 for i in range(34)];v=[(x,y,hz(x,y)) for y in Y for x in X];nx=len(X);A=([],[])
    for j in range(len(Y)-1):
        for i in range(nx-1):q=(j*nx+i,j*nx+i+1,j*nx+nx+i+1,j*nx+nx+i);x=sum(v[k][0] for k in q)/4;y=sum(v[k][1] for k in q)/4;A[1 if math.hypot(x,y-20)<110 else 0].append(q)
    [ob('ar',v,q,m,4,False) for q,m in zip(A,('ova26','yer26'))]
    v=[];[v.extend([(x,2600,-10),(x,2600,6+46*max(0,gn(x*.0016,1,1)+.35))]) for x in range(-2600,2640,60)];ob('dg',v,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(87)],'tepe',9)
def ulucami(x,y,r):   # kare minare ve tek kemer
    z=hz(x,y);t=T();q=T()
    t.kutu(x-2.6,x+2.6,y-2.6,y+2.6,z-2,z+11);q.kutu(x-2.5,x+2.5,y-2.5,y+2.5,z+11,z+26);[tirtik(q,x+a-1.2,x+a+1.2,y+b-1.2,y+b+1.2,z+25.9,z+26+r.uniform(.6,3),r,.2) for a in(-1.2,1.2) for b in(-1.2,1.2)]
    for s in(-1,1):t.kutu(x+22+s*4.6-1.2,x+22+s*4.6+1.2,y+4,y+6.4,z-2,z+8)
    n=len(t.v);[t.v.extend([(x+22+R*cos(a),yy,z+8+R*sin(a)) for R in(3.4,5.8) for yy in(y+4,y+6.4)]) for a in(pi*e/12 for e in range(13))];t.f+=[f for e in range(12) for b in(n+4*e,) for f in((b,b+4,b+5,b+1),(b+2,b+3,b+7,b+6),(b,b+2,b+6,b+4),(b+1,b+5,b+7,b+3))]
    for _ in range(70):a,b=x+r.uniform(-14,40),y+r.uniform(-12,22);w=r.uniform(.4,1.2);tirtik(t,a-w,a+w,b-w*.6,b+w*.6,hz(a,b)-.5,hz(a,b)+w,r,.12)
    t.ob('tas26',12);q.ob('tug',13)
def deve_(x,y,z,g,i=0):
    t=L();tel(t,[(-.9,0,1.55),(-.4,0,1.62),(.3,0,1.62),(.85,0,1.55)],.40,.36,14);kapsul(t,(-.1,0,1.85),(-.08,0,2.22),.36,.14,12);tel(t,[(.85,0,1.55),(1.35,0,1.35),(1.6,0,1.75),(1.68,0,2.2)],.22,.12,12);tel(t,[(1.62,0,2.22),(1.9,0,2.2),(2.12,0,2.08)],.13,.08,10)
    for a in(-.78,.70):
        for b in(-.2,.2):tel(t,[(a,b,1.4),(a+.05,b,.75),(a,b,.05)],.15,.065,9)
    tel(t,[(-1.25,0,1.5),(-1.38,0,1.0)],.04,.05,6);t.tasi(x,y,z,g).ob('deve',50+i%6,False);t=L();[kapsul(t,(-.5,s*.45,1.35),(.35,s*.45,1.35),.26,.26,12) for s in(-1,1)];t.tasi(x,y,z,g).ob(('kil1','kil2_')[i%2],56+i%3,False)
def harr(x,y,z,g,i=0,k=0,b=None,yk=False,e=0,sakal=False):   # uzun entarili, puşili
    b=b or (1.72 if i%2==0 else 1.60);n0=len(OB);KO=(((.15,-.5),(.1,-.5)),((.55,-.18),(.55,-.18)),((.7,.0),(.1,-.5)),((.45,.3),(.45,.3)),((.5,-.35),(.5,-.35)));insan(x,y,z,g,('puro','kil1','keten','mor2','kil2_','yesil2','sari')[i%7],90+i%6,KO[k] if isinstance(k,int) else k,b,e,.07,.99)
    if e:return
    sac_ac(x,y,z,g,b,n0)
    if yk:yuzc(x,y,z,g,b)
    t=L();t.torna([(b*.085,b*.76),(b*.080,b*.85),(b*.069,b*.93),(b*.055,b*.985),(.004,b*1.01)],0,b*.020,16,lambda a,q:1 if sin(a)>-.35 else .50);t.tasi(x,y,z,g).ob(('pusi','mor2','kil1','pusi','sari')[i%5],90+i%6,False)
    if i%2==0:t=L();[t.torna([(b*.066,b*q),(b*.072,b*(q+.008)),(b*.066,b*(q+.016))],0,b*.010,16) for q in(.955,.970)];t.tasi(x,y,z,g).ob('islik',90+i%6,False)
    if sakal:t=L();kapsul(t,(0,-b*.040,b*.895),(0,-b*.056,b*.83),b*.032,b*.016,12);t.tasi(x,y,z,g).ob('pusi',99,False)
def cadir(x,y,z,g):   # kara kıl çadır
    t=L();P=[(-5,0,1.5),(-3.4,0,2.5),(-1.7,0,2.1),(0,0,2.7),(1.7,0,2.1),(3.4,0,2.5),(5,0,1.5)];n=len(t.v);t.v+=[(X,Yy,(Z if Yy==0 else 1.25)) for Yy in(-2.4,0,2.4) for X,_,Z in P];t.f+=[(n+j*7+i,n+j*7+i+1,n+j*7+8+i,n+j*7+7+i) for j in(0,1) for i in range(6)];t.kutu(-5,5,2.35,2.42,0,1.27);t.tasi(x,y,z,g).ob('cad',14);t=L();[t.kutu(a-.05,a+.05,b-.05,b+.05,0,c) for a,b,c in((-3.4,0,2.5),(0,0,2.7),(3.4,0,2.5),(-5,-2.4,1.25),(5,-2.4,1.25),(0,-2.4,1.25))];t.tasi(x,y,z,g).ob('ahs',15)
def tugyig(x,y,z,r,n=5,m='tug'):   # tuğla yığını
    t=T();[tirtik(t,x+a*.34-.15,x+a*.34+.15,y+b*.2-.085,y+b*.2+.085,z+c*.11,z+c*.11+.10,r,.01) for c in range(n) for a in range(5-c//2) for b in range(3)];t.ob(m,17)
def genis(eski):
    r=random.Random(14);arazi();ulucami(66,118,r);E=[(-14,8,4,0),(4,9,5,0),(-8,24,3,.1),(12,26,2,0),(-26,22,1,.2),(27,12,0,-.15)];i=0
    if eski:E+=[(-40,8,3,.1),(-30,40,5,0),(-8,44,2,.2),(14,46,4,-.1),(34,30,3,0),(44,8,2,.2),(-50,30,1,0),(36,54,5,.1),(-22,62,4,0),(4,66,3,.1),(-46,56,2,-.2),(26,74,2,0),(56,40,4,.1),(-66,14,2,0)]
    for x,y,k,g in E:i+=1;ev_(x,y,PL[k],i,g,hz(x,y))
    if eski:
        cadir(-24,-10,0,.2);cadir(24,-12,0,-.3);cadir(-44,-12,0,.1);[deve_(x,y,0,g,q) for q,(x,y,g) in enumerate(((6,-12,.4),(10,-10,.6),(-34,-4,2.6),(16,-20,.2)))];[esek(x,y,0,g,q,True,q) for q,(x,y,g) in enumerate(((-6,-9,.2),(-10,-7,2.8),(20,2,1.2)))]
        for q in range(44):x,y=r.uniform(-46,46),r.uniform(-24,6);harr(x,y,0,r.random()*6.3,q,r.randrange(3))
    else:
        t=T();P=[(-34,-8),(40,-8),(40,42),(-34,42),(-34,-8)]   # avlu duvarı
        for (x0,y0),(x1,y1) in zip(P,P[1:]):
            n=int(math.hypot(x1-x0,y1-y0)/1.4)
            for q in range(n):
                u=(q+.5)/n;x,y=x0+(x1-x0)*u,y0+(y1-y0)*u
                if abs(x)<4 and y<0:continue
                w=(.72,.28) if y0==y1 else (.28,.72);tirtik(t,x-w[0],x+w[0],y-w[1],y+w[1],-.3,1.35+r.uniform(-.08,.1),r,.04)
        t.ob('tas26',16);[bb.turist(r.uniform(-28,34),r.uniform(-26,5),.02,q,r.random()*6.3) for q in range(26)]
        for q in range(70):   # yeni köy evleri
            x,y=r.choice((-1,1))*r.uniform(50,190),r.uniform(-60,260)
            if math.hypot(x-70,y-126)<46:continue
            w,d,h=r.uniform(4,7),r.uniform(4,6),r.choice((3.2,3.4,6.4));z=hz(x,y);T().kutu(x-w,x+w,y-d,y+d,z-2,z+h).ob(('beton','krem','beyaz')[q%3],100+q%60);t=T();[t.kutu(a-.5,a+.5,y-d-.05,y-d+.05,z+1.2,z+2.3) for a in(x-w*.5,x+w*.5)];t.ob('mavib',100+q%60);T().kutu(x+w*.3,x+w*.3+1.1,y-.6,y+.6,z+h,z+h+1.3).ob('beyaz',101+q%60)
        t=T();[t.kutu(-60+q*24-.1,-60+q*24+.1,-32.1,-31.9,0,8) for q in range(6)];[kapsul(t,(-60+q*24,-32,7.6-.0),(-36+q*24,-32,7.6),.03,.03,4) for q in range(5)] if 0 else None;t.ob('ahs',19) if 0 else None
    otlar([(x,y,hz(x,y)) for x,y in((r.uniform(-120,120),r.uniform(-60,130)) for _ in range(1500))],r,.35);agac([(x,y,hz(x,y),r.uniform(3,5)) for x,y in((r.uniform(-200,200),r.uniform(-60,260)) for _ in range(34 if not eski else 9)) if abs(x)>52])
YS_=lambda u:((-96+83*u,-150+126*u,74-64*u),(6-3*u,16-5*u,1+1.6*u),32)
G0=dict(gunes=(-.60,-.50,.72),guc=3.7,gok=(.66,.76,.92),gg=.86)
# --- tuğla tuğla kubbe (yakın): merkez (0,0)
NR=26
def duvarlar(r,p=20,yari=None):   # kare gövde, kesme moloz taş
    t=T();w=W0_;z=0.
    while z<HD-.05:
        g=min(.30,HD-z)
        for a in((-w,w,-w,-w+.5),(-w,w,w-.5,w),(-w,-w+.5,-w+.5,w-.5),(w-.5,w,-w+.5,w-.5)):
            lx,ly=a[1]-a[0],a[3]-a[2];u=0.;Lg=max(lx,ly)
            while u<Lg-.02:
                q=min(Lg-u,r.uniform(.35,.62));u0,u1=u,u+q;u+=q;X=(a[0]+u0,a[0]+u1) if lx>ly else (a[0],a[1]);Yy=(a[2],a[3]) if lx>ly else (a[2]+u0,a[2]+u1)
                if a[3]<0 and lx>ly and X[1]>-.55 and X[0]<.55 and z<1.75:continue
                tirtik(t,X[0]+.012,X[1]-.012,Yy[0]+.0,Yy[1]-.0,z+.01,z+g-.01,r,.018)
        z+=g
    t.ob('tas26',p);T().kutu(-w+.04,w-.04,-w+.06,-w+.44,1.76,HD-.02).ob('harc',p);[T().kutu(*q).ob('harc',p) for q in((-w+.04,-.57,-w+.05,-w+.45,0,HD-.03),(.57,w-.04,-w+.05,-w+.45,0,HD-.03),(-w+.04,w-.04,w-.45,w-.05,0,HD-.03),(-w+.05,-w+.45,-w+.45,w-.45,0,HD-.03),(w-.45,w-.05,-w+.45,w-.45,0,HD-.03))]
def halkalar(a0=0.,a1=2*pi,son=NR,ids=True,pb=40):
    r=random.Random(7)
    for k in range(son):
        u=k/(NR-1);R=pr(u)+.02;h=(HT-HD)/NR;z=HD+k*h;n=max(5,int((a1-a0)*R/.33));t=T();kose=k<5
        for q in range(n):
            a,b=a0+(a1-a0)*(q+.04)/n+(.5*(k%2)*(a1-a0)/n if a1-a0>6 else 0),a0+(a1-a0)*(q+.96)/n+(.5*(k%2)*(a1-a0)/n if a1-a0>6 else 0);m=len(t.v);d=.34 if k<NR-5 else .22;e=r.uniform(-.015,.015)
            f=lambda a:min((W0_-.01)/max(abs(cos(a)),abs(sin(a))),R*(1.0+.38*(1-k/5)*max(0,abs(sin(2*a))-.35))) if kose else R
            for zz_ in(z+.006,z+h-.006):
                for al in(a,b):Q=f(al)+e;t.v+=[((Q-d)*cos(al),(Q-d)*sin(al),zz_),(Q*cos(al),Q*sin(al),zz_)]
            t.f+=[tuple(m+i for i in q2) for q2 in((0,1,3,2),(4,6,7,5),(1,5,7,3),(0,2,6,4),(0,4,5,1),(2,3,7,6))]
        t.ob(('tug','tug3','tug2')[k%3],pb+k//2 if ids else pb)
def cevre26(r,uz=True):
    arazi();i=60
    for x,y,k,g in((-22,18,5,.1),(-6,26,3,0),(12,20,4,0),(26,30,2,.2),(-34,36,2,0),(4,44,5,0)):i+=1;ev_(x,y,PL[k],i,g)
    otlar([(r.uniform(-30,30),r.uniform(-9,60),0) for _ in range(300)],r,.25)
def hali_(x0,x1,y0,y1,z,m='kil1',p=70):T().kutu(x0,x1,y0,y1,z,z+.02).ob(m,p);T().kutu(x0+.14,x1-.14,y0+.10,y1-.10,z+.02,z+.028).ob('kil2_',p);t=T();n=int((x1-x0)/.42);[t.kutu(x0+.28+q*.42,x0+.44+q*.42,(y0+y1)/2-.12,(y0+y1)/2+.12,z+.028,z+.034) for q in range(n-1)];t.ob('kil3_',p)
def kup26(t,x,y,z,s=1.):t.torna([(.05*s,z),(.18*s,.10*s+z),(.27*s,.36*s+z),(.25*s,.58*s+z),(.14*s,.80*s+z),(.13*s,.86*s+z),(.18*s,.92*s+z)],x,y,16)
def rev(t,prof,a0,a1,cx,cy,n):
    b=len(t.v);m=len(prof)
    for i in range(n+1):a=a0+(a1-a0)*i/n;t.v+=[(cx+q*cos(a),cy+q*sin(a),z) for q,z in prof]
    t.f+=[(b+i*m+j,b+(i+1)*m+j,b+(i+1)*m+(j+1)%m,b+i*m+(j+1)%m) for i in range(n) for j in range(m)]+[tuple(b+j for j in range(m)),tuple(b+n*m+j for j in reversed(range(m)))]
SX=4.86
def ev_kesit(on):   # iki odalı ev; ön yarı kimlik 30
    U=[i/16 for i in range(17)];dis=[(pr(u)+.05,HD+(HT-HD)*u) for u in U];icp=[(max(.17,pr(u)-.33),HD+(HT-HD)*u) for u in U]
    for cx in(-SX/2,SX/2):
        t=T();rev(t,dis+icp[::-1],0,pi,cx,0,24);t.ob('sivab',60 if cx<0 else 61,False) if 0 else None
        a=T();rev(a,[(q+.0,z) for q,z in dis]+[(q-.06,z) for q,z in dis[::-1]],0.,pi,cx,0,26);a.ob('sivab2',60,False);a=T();rev(a,[(q,z) for q,z in icp]+[(q+.05,z) for q,z in icp[::-1]],.0,pi,cx,0,26);a.ob('icsiva',61,False)
        r=random.Random(3)   # iç yüzde sıva altından belli olan halkalar
        for k in range(4,NR,3):u=k/(NR-1);R=max(.17,pr(u)-.335);t=T();tel(t,[(cx+R*cos(e),R*sin(e),HD+(HT-HD)*u) for e in(pi*q/20 for q in range(21))],.012,.012,4);t.ob('bal2',61)
        for s in(-1,1):   # kesit yüzü: tuğla sıraları
            t=[T(),T(),T()]
            for k in range(NR):u=k/(NR-1);z=HD+k*(HT-HD)/NR;R=pr(min(1,(k+.5)/NR));q=sorted((cx+s*(R+.0),cx+s*max(.17,R-.33)));t[k%3].kutu(q[0],q[1],-.03,.03,z+.008,z+(HT-HD)/NR-.008)
            [e.ob(m,62) for e,m in zip(t,('tug','tug3','tug2'))]
            t=T();n=len(t.v);[t.v.extend([(cx+s*(pr(u)+.05),-.012,HD+(HT-HD)*u),(cx+s*max(.16,pr(u)-.38),-.012,HD+(HT-HD)*u)]) for u in U];t.f+=[(n+2*i,n+2*i+1,n+2*i+3,n+2*i+2) for i in range(16)];t.ob('harc',62)
        if on:a=T();rev(a,[(q,z) for q,z in dis]+[(q-.3,z) for q,z in dis[::-1]],pi,2*pi,cx,0,26);a.ob('sivab2',30,False)
        # pandantif geçişi: köşe dolgusu
        for sx in(-1,1):t=T();q=[(cx+sx*2.45,2.45),(cx+sx*2.45,0.0),(cx+sx*2.0,.0),(cx+sx*1.45,1.45),(cx,2.0),(cx,2.45)];n=len(t.v);t.v+=[(X,Yy,HD-.02) for X,Yy in q]+[(X,Yy,HD+.16) for X,Yy in q];t.f+=[tuple(n+i for i in range(6)),tuple(n+6+i for i in reversed(range(6)))]+[(n+i,n+(i+1)%6,n+6+(i+1)%6,n+6+i) for i in range(6)];t.ob('icsiva',61);t=T();0
    W=SX/2+2.45
    t=T();t.kutu(-W,W,2.0,2.45,-.3,HD).kutu(-W,-W+.45,0,2.0,-.3,HD).kutu(W-.45,W,0,2.0,-.3,HD).ob('icsiva',63);t=T();t.kutu(-W-.05,W+.05,2.45,2.5,-.3,HD+.1).ob('sivab2',63)
    # orta duvar ve kemer
    t=T();t.kutu(-.22,.22,1.55,2.0,0,HD).ob('icsiva',64);t=T();n=len(t.v);[t.v.extend([(sx*.22,1.55*(1-cos(e)) if 0 else 1.55*sin(pi/2-e) ,.95+1.05*sin(e)) for sx in(-1,1)]+[(sx*.22,1.55*sin(pi/2-e),HD+.02) for sx in(-1,1)]) for e in(pi/2*q/10 for q in range(11))];t.f+=[f for q in range(10) for b in(n+4*q,) for f in((b,b+4,b+5,b+1),(b,b+2,b+6,b+4),(b+1,b+5,b+7,b+3))];t.ob('icsiva',64)
    t=T();[t.kutu(-.23,.23,-.035,.02,z,z+.09) for z in(HD-.13+0*q for q in(0,))];t.ob('tug',62)
    for a,b in((-W-.05,-W+.45),(W-.45,W+.05)):   # kesik duvar yüzü
        r=random.Random(5);t=T();z=-.3
        while z<HD-.02:g=min(.28,HD-z);[tirtik(t,a+q*.25+.01,a+q*.25+.24,-.03,.02,z+.01,z+g-.01,r,.012) for q in(0,1)];z+=g
        t.ob('tas26',65);T().kutu(a,b,-.015,.01,-.3,HD).ob('harc',65)
    T().kutu(-W-14,W+14,-.02,.6,-3.2,-.301).ob('kest',66);T().kutu(-W,W,-.01,2.0,-.3,.04).ob('bal3',66)
    if on:
        t=T();t.kutu(-W-.05,-SX/2-.5,-2.5,-.02,-.3,HD+.1).kutu(-SX/2+.5,SX/2-.6,-2.5,-.02,-.3,HD+.1).kutu(SX/2+.6,W+.05,-2.5,-.02,-.3,HD+.1).kutu(-SX/2-.5,-SX/2+.5,-2.5,-.02,1.8,HD+.1).kutu(SX/2-.6,SX/2+.6,-2.5,-.02,-.3,HD+.1);t.ob('sivab2',30);T().kutu(-SX/2-.5,-SX/2+.5,-1.9,-1.8,-.3,1.8).ob('islik',30);T().kutu(SX/2-.35,SX/2+.35,-2.53,-2.4,1.1,1.6).ob('islik',30)
def esya26():
    hali_(-4.3,-.9,.35,1.7,.041);t=T();[kapsul(t,(-4.45,.5+q*.5,.18),(-4.45,.85+q*.5,.18),.15,.15,10) for q in range(3)];t.ob('kil3_',71,False);t=T();[t.kutu(-3.5,-2.0,1.62,1.98,.05+q*.17,.20+q*.17) for q in range(4)];t.ob('kil1',72);t=T();[t.kutu(-3.5,-2.0,1.60,1.99,.05+q*.34,.20+q*.34) for q in range(2)];t.ob('puro',72)
    harr(-3.4,.75,-.55,-.5,0,1,1.7,True);harr(-1.7,.8,-.55,.6,1,2,1.6,True) if 0 else None
    t=T();kup26(t,4.2,1.5,0,1.15);kup26(t,3.6,1.7,0,1.);kup26(t,4.45,.8,0,.9);t.ob('kup26',73,False);t=T();t.torna([(.34,0),(.36,.18),(.28,.20),(.26,.05)],2.2,.9,16);t.ob('bal4',74);t=T();[t.torna([(.08,.08),(.10,.18),(.04,.34),(.01,.42)],2.2+.08*cos(q*2),.9+.08*sin(q*2),8) for q in range(3)];t.ob('alev',74);t=T();t.torna([(.05,.32),(.20,.36),(.24,.48),(.20,.58),(.22,.60)],2.2,.9,16);t.ob('islik',75);t=T();t.kutu(.5,1.4,1.55,1.98,0,.5);t.ob('ahs',76);t=T();[t.torna([(.10,.5),(.14,.58),(.14,.62)],q,1.75,12) for q in(.7,1.0,1.25)];t.ob('bakir_' if 0 else 'kup26',76)
    harr(2.95,.75,0,.9,3,4,1.6,True)
def ok_(t,P,r0,b=.22):
    tel(t,P[:-1],r0,r0,10);p,q=mu.Vector(P[-2]),mu.Vector(P[-1]);kapsul(t,p,q,b,.01,14)
if ad in('VS','GS','US'):
    p,h,f=YS_(0 if ad=='VS' else 1);kam(p,h,f,20000);genis(ad=='US')
    bitir(dict(mer=(0,4,0),ev=(4.86,9,4.6),ev2=(-9,8,5),min=(66,118,26),yik=(78,122,6),sok=(0,-6,1.2)),**G0,YOL=YS_ if ad=='VS' and len(sys.argv)>4 else None)
elif ad=='TB':   # yıkıntıdan tuğla toplama
    kam((-4.6,-8.8,2.6),(.4,1.0,1.7),33,20000);arazi();r=random.Random(4);z=0
    t=T();q=T()   # yıkık kemer ve minare yakında
    for s in(-1,1):blk=[(s*4.2,8)];[tirtik(t,s*4.2-1.1,s*4.2+1.1,7,9,k*.55,k*.55+.53,r,.05) for k in range(8)]
    for e in range(9):   # yarım kemer
        a0,a1=pi*e/12,pi*(e+.96)/12;n=len(t.v);t.v+=[(R*cos(a),yy,4.4+R*sin(a)) for a in(a0,a1) for R in(3.2,4.7) for yy in(7.1,8.9)];t.f+=[tuple(n+i for i in f) for f in((0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3))]
    t.ob('tas26',20)
    for k in range(150):z=10+0*k
    for k in range(130):   # tuğla minare gövdesi
        zz_=k*.16;[tirtik(q,14+a*.8-.39,14+a*.8+.39,20,20.5,zz_,zz_+.15,r,.015) for a in range(-3,4)] if k%1==0 else None
    q.ob('tug',21);T().kutu(11.2,16.8,20.3,25,0,20.5).ob('tug2',21);t=T();u=T()
    for _ in range(420):
        x,y=r.gauss(2.4,3.4),r.gauss(3.4,1.9)
        if math.hypot(x+1.2,y+1.8)<1.7 or y<-3.4:continue
        h=.9*math.exp(-((x-2.8)**2/9+(y-4)**2/3.2));a=r.random()*3;w=L();w.kutu(-.17,.17,-.10,.10,-.05,.05);w.tasi(x,y,h*r.random()+.05,a);k=(t if _%2 else u);n=len(k.v);k.v+=w.v;k.f+=[tuple(n+e for e in f) for f in w.f]
    t.ob('tug',22);u.ob('tug3',22);t=T();n=len(t.v);NX=26;[t.v.append((2.6+(i/NX-.5)*11,3.8+(j/NX-.5)*7,-.05+.85*math.exp(-(((i/NX-.5)*11)**2/9+((j/NX-.5)*7)**2/3.2))+.08*gn(i*.5,j*.5,1))) for j in range(NX+1) for i in range(NX+1)];t.f+=[(j*(NX+1)+i,j*(NX+1)+i+1,(j+1)*(NX+1)+i+1,(j+1)*(NX+1)+i) for j in range(NX) for i in range(NX)];t.ob('bal2',23,False)
    esek(-1.6,-1.2,0,.25,1,False,0);t=T();[kapsul(t,(-1.6-.35,-1.2+s*.42,.72),(-1.6+.35,-1.05+s*.42,.72),.24,.24,12) for s in(-1,1)];t.ob('hasir',60,False);t=T();[tirtik(t,-1.6+q*.16-.42,-1.6+q*.16-.30,-1.2+s*.42-.10,-1.2+s*.42+.12,.86,1.02,r,.01) for q in range(5) for s in(-1,1)];t.ob('tug',61)
    harr(.35,-1.2,0,1.5,0,1,1.72,True);t=T();tirtik(t,-.02,.0+.30,-1.35,-1.15,1.02,1.12,r,.005) if 0 else None;harr(2.5,-.2,.05,.7,2,4,1.7,True);harr(-3.6,2.4,0,-.6,1,2,1.6,True);harr(4.4,1.4,.5,2.2,4,4,1.7);i=70
    for x,y,k,g in((-20,34,5,.1),(-34,44,3,0),(-8,50,4,0)):i+=1;ev_(x,y,PL[k],i,g)
    bitir(dict(tug=(2.6,2.6,1.1),esek=(-1.6,-1.2,1.1),kem=(0,8,8.4),adam=(.35,-1.2,1.4)),**G0)
elif ad in('W0','W1','W2','W3'):
    kam((-5.4,-10.2,6.6),(.1,.1,2.05),50,20000);r=random.Random(6);cevre26(r);v=int(ad[1])
    if v==1 or v==2:duvarlar(r)
    if v==2:halkalar()
    if v==3:kumbet(0,0,2,0,1.,0,(0,),m='sivab2',p=70);T().kutu(-.55,.55,-2.6,-2.3,0,.08).ob('tas26',71)
    [tugyig(x,y,0,r,5,m) for x,y,m in((3.4,-3.2,'tug'),(3.7,-1.8,'tug3'),(-4.6,-2.2,'tug'),(4.4,.8,'tug2'))];t=T();t.torna([(.9,0),(.8,.22),(.4,.34),(.05,.36)],-3.7,-3.7,16,lambda a,q:1+.1*sin(3*a));t.ob('bal4',18,False);t=T();[kapsul(t,(-3.0+q*.2,-4.4,.04),(-2.6+q*.2,-4.2,.10),.03,.02,5) for q in range(5)];t.ob('hasir',18)
    harr(-3.4,-1.2,0,-1.2,0,1,1.7,True);harr(3.4,1.6,0,1.3,2,4,1.7,True);harr(-4.2,1.6,0,-.9,4,2,1.7,True)
    bitir(dict(duv=(1.4,-W0_,1.2),hal=(-1.6,-1.2,3.2),tepe=(0,0,HT),orta=(0,0,2.4),siva=(-1.4,-1.4,3.)),**G0)
elif ad in('E0','E1','E2'):
    kam((-1.6,-15.2,3.9),(0,0,2.35),62,20000);r=random.Random(6);arazi();i=60
    for x,y,k,g in((-22,14,5,.1),(-5,18,4,0),(12,16,4,0),(26,24,2,.2),(-34,30,2,0),(4,34,5,0)):i+=1;ev_(x,y,PL[k],i,g)
    ob('on',[(-60,-60,-.31),(60,-60,-.31),(60,-.02,-.31),(-60,-.02,-.31)],[(0,1,2,3)],'yer26',5) if 0 else None
    ev_kesit(ad=='E0');esya26() if ad!='E0' else None;T().kutu(-40,40,-40,-.03,-.6,-.31 if 0 else -.30).ob('yer26',4) if ad=='E0' else None
    if ad=='E2':
        t=T();u=T()
        for cx in(-SX/2,SX/2):
            ok_(t,[(cx,-.10,3.5),(cx,-.10,4.4),(cx,-.10,5.2),(cx,-.10,5.55),(cx,-.10,6.15)],.085,.24)
            for s in(-1,1):ok_(t,[(cx+s*1.05,-.10,2.3),(cx+s*.95,-.10,2.8),(cx+s*.62,-.10,3.4),(cx+s*.40,-.10,3.75)],.06,.17)
        for a,b in((-4.4,-3.3),(-1.0,1.0),(4.4,3.2)):ok_(u,[(a,-.12,.62),((a+b)/2,-.12,.55),(b-.25*(1 if b>a else -1),-.12,.62),(b+.15*(1 if b>a else -1),-.12,.62)],.075,.20)
        t.ob('sicak',80,False);u.ob('serin',81,False)
    bitir(dict(delik=(-SX/2,0,HT),delik2=(SX/2,0,HT),duv=(-4.65,0,1.),kemer=(0,.4,1.7),sic=(SX/2,0,4.0),ser=(0,-.1,.6),dip=(-SX/2,0,0),orta=(0,0,2.),tug=(-SX/2-1.7,0,3.3),hali=(-2.6,1,.1),mut=(2.4,.9,.8)),gunes=(-.42,-.72,.72),guc=4.0,gok=(.66,.76,.92),gg=1.0)
elif ad=='TP':   # içeriden tepeye bakış
    kam((.25,-.75,.55),(0,.18,4.2),17,200);halkalar(ids=False,pb=40);t=T();rev(t,[(W0_*1.5,HD-.02),(W0_*1.5,HD+.2),(2.05,HD+.2),(2.05,HD-.02)],0,2*pi,0,0,40);t.ob('icsiva',41);t=T();w=2.0;t.kutu(-w-.4,w+.4,w,w+.4,0,HD).kutu(-w-.4,w+.4,-w-.4,-w,0,HD).kutu(-w-.4,-w,-w,w,0,HD).kutu(w,w+.4,-w,w,0,HD).ob('icsiva',42);T().kutu(-3,3,-3,3,-.1,0).ob('bal3',5);T().torna([(RT-.03,HT-.02),(RT+.12,HT+.06)],0,0,20,kapak=False).ob('sivab2',43);isik((0,0,2.6),34,.5,(1,.90,.72));isik((0,0,4.55),16,.16,(1,.95,.85))
    bitir(dict(delik=(0,0,HT)),gunes=(-.10,.12,1.),guc=6.,gok=(.70,.82,1.),gg=1.2)
elif ad=='RM':   # kemerle bağlı odalar
    kam((-.75,-3.4,1.55),(.12,3,1.42),23,300);A=4.86
    for k in range(3):
        cy=k*A;t=T();w=2.1;t.kutu(-w-.4,-w,cy-A/2,cy+A/2,0,HD).kutu(w,w+.4,cy-A/2,cy+A/2,0,HD);U=[i/14 for i in range(15)];rev(t,[(pr(u)-.30 if pr(u)>.5 else .2,HD+(HT-HD)*u) for u in U]+[(pr(u)-.2 if pr(u)>.5 else .3,HD+(HT-HD)*u) for u in reversed(U)],0,2*pi,0,cy,36);rev(t,[(2.02,HD-.01),(2.02,HD+.12),(3.6,HD+.12),(3.6,HD-.01)],0,2*pi,0,cy,36);t.ob('icsiva',40+3*k,False) if 0 else t.ob('icsiva',40+3*k)
        for q in range(4,NR,3):u=q/(NR-1);R=max(.2,pr(u)-.31);t=T();tel(t,[(R*cos(e),cy+R*sin(e),HD+(HT-HD)*u) for e in(2*pi*o/30 for o in range(31))],.012,.012,4);t.ob('bal2',40+3*k)
        yk_=cy+A/2;t=T()   # kemerli ara duvar
        if k<2:t.kutu(-2.1,-1.15,yk_-.22,yk_+.22,0,HD+.1).kutu(1.15,2.1,yk_-.22,yk_+.22,0,HD+.1);n=len(t.v);[t.v.extend([(1.15*cos(e),yk_+s*.22,1.15+.85*sin(e)) for s in(-1,1)]+[(1.15*cos(e),yk_+s*.22,HD+.1) for s in(-1,1)]) for e in(pi*o/16 for o in range(17))];t.f+=[f for o in range(16) for b in(n+4*o,) for f in((b,b+4,b+5,b+1),(b,b+2,b+6,b+4),(b+1,b+5,b+7,b+3))]
        else:t.kutu(-2.1,2.1,yk_-.22,yk_+.22,0,HD+.1)
        t.ob('icsiva',41+3*k);isik((0,cy,3.3),95,.35,(1,.92,.76))
    T().kutu(-3,3,-6,13,-.1,0).ob('bal3',5);hali_(-1.7,-.55,-1.3,1.6,0,'kil1');hali_(-1.5,1.5,3.5,6.2,0,'kil2_',72);hali_(-1.2,1.2,8.6,11,0,'kil1',73);t=T();[kapsul(t,(-1.95,-1.0+q*.62,.2),(-1.95,-.6+q*.62,.2),.16,.16,10) for q in range(4)];t.ob('kil3_',71,False);t=T();[t.kutu(1.45,2.08,3.6,5.6,.05+q*.18,.21+q*.18) for q in range(5)];t.ob('kil1',74);t=T();[t.kutu(1.44,2.09,3.6,5.6,.05+q*.36,.21+q*.36) for q in range(3)];t.ob('puro',74);t=T();kup26(t,1.6,.9,0,1.1);kup26(t,1.7,.2,0,.9);kup26(t,1.55,-.6,0,.8);t.ob('kup26',75,False);t=T();[t.torna([(.14,1.4),(.18,1.43),(.02,1.45)],2.05,q,12) for q in()];
    t=T();t.torna([(.10,0),(.34,.03),(.36,.06)],-1.05,.2,18).ob('kup26',76);t=T();[t.torna([(.03,.06),(.05,.14)],-1.05+.18*cos(q*2.1),.2+.18*sin(q*2.1),8) for q in range(3)];t.ob('puro',76);harr(-1.55,.85,-.60,-.5,0,1,1.7,True);harr(-1.35,-.55,-.60,2.5,4,1,1.66,True) if 0 else None;harr(.35,4.4,0,.2,3,2,1.6,True);harr(-.6,9.6,0,.3,2,0,1.7)
    bitir(dict(kemer=(0,2.2,1.98),oda1=(-1.2,.3,.4),oda2=(1.5,4.8,1.0),oda3=(0,9.6,1.2),orta=(0,3,1.5)),gunes=(-.2,-.3,.9),guc=1.4,gg=1.15)
elif ad=='ZN':   # çok kubbeli büyük ev
    kam((-13,-19,15.5),(5.2,4.4,1.7),46,20000);r=random.Random(9);arazi();P=[(a,b) for a in range(4) for b in range(3) if (a,b) not in((1,1),(2,1),(1,0))];ev_(-2.2,-1,P,5,0);i=40
    for x,y,k,g in((24,22,2,.1),(4,26,3,0),(-20,24,1,.2),(-26,8,0,0),(30,2,0,.1)):i+=1;ev_(x,y,PL[k],i,g)
    [harr(x,y,0,a,q,q%3) for q,(x,y,a) in enumerate(((3,2,.4),(5,4,2),(7,3,-1),(-4,-6,.6),(1,-7,-.5),(12,-7,1.2),(4.4,-5.4,2.2)))];esek(8.4,-6.2,0,.4,2,True,1);deve_(-9,-2.5,0,1.,1);otlar([(r.uniform(-26,30),r.uniform(-12,30),0) for _ in range(260)],r,.25)
    bitir(dict(**{f'k{q}':(-2.2+a*4.86,-1+b*4.86,4.9) for q,(a,b) in enumerate(P)},av=(5,4,.5),orta=(5,3.6,2.5)),**G0)
elif ad=='UT':   # usta
    kam((-5.4,-5.3,3.75),(-.55,-1.75,2.85),40,20000);r=random.Random(6);cevre26(r);duvarlar(r);halkalar(son=9,ids=False,pb=40)
    t=T();[kapsul(t,(x,-3.3,0),(x,-3.3,2.0),.05,.05,7) for x in(-2.4,-.8,.8)];[kapsul(t,(x,-2.55,0),(x,-2.55,2.0),.05,.05,7) for x in(-2.4,-.8,.8)];t.kutu(-2.7,1.1,-3.45,-2.5,1.62,1.70);t.ob('ahs',50)
    b=1.72;harr(-.95,-2.95,1.70,2.95,4,((.62,-.10),(.62,-.10)),b,True,0,True);t=T();tirtik(t,-1.02,-.66,-1.98,-1.80,2.94,3.04,r,.005);t.ob('tug3',51);tugyig(.55,-3.25,1.70,r,3,'tug');t=T();t.torna([(.16,1.70),(.20,1.92),(.18,1.92),(.14,1.75)],-2.2,-3.1,14).ob('islik',52);T().torna([(.17,1.88),(.02,1.95)],-2.2,-3.1,14).ob('bal4',52)
    harr(.6,-4.3,0,2.9,4,3,1.7,True) if 0 else None;[tugyig(x,y,0,r,5,m) for x,y,m in((3.4,-3.2,'tug'),(-4.6,-2.2,'tug3'))]
    bitir(dict(usta=(-.95,-2.9,3.1),tug=(-.84,-1.9,3.),hal=(1.2,-1.3,2.9)),**G0)
