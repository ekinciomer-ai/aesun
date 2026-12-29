"""Bölüm 21 · Perge. VS bugün uçuş, GS bugün, US MS 130'lar (aynı bitiş kamerası); KP kapı kuleleri, KC kuleler kalkmış (at nalı avlu), AV avlu içi;
CB cadde bugün, CD cadde MS 130'lar, CS çamur dolmuş cadde (aynı kamera); CE çeşme MS 130'lar, CF çeşme bugün (aynı kamera). +y kuzey (akropol). Kule yüksekliği, yapı ayrıntıları ve ev dokusu temsilî."""
from klasik import *
for a,c in dict(tasp=(.78,.69,.54),tasp2=(.68,.59,.45),islik=(.13,.10,.09),mrm=(.90,.86,.78),camur=(.52,.40,.27),sac_t=(.62,.52,.42)).items():M[a]=mat(a,c,.9,o=.7)
karis('ovap',(.66,.58,.38),(.46,.50,.24),.05);karis('tepep',(.55,.50,.32),(.40,.45,.22),.06);karis('meyp',(.76,.68,.52),(.66,.58,.44),.10);karis('cim',(.62,.60,.36),(.45,.52,.24),.12)
M['su']=mat('su',(.14,.46,.58),.3,o=.5);M['akis']=mat('akis',(.62,.84,.90),.4,o=.3)
gn=lambda a,b,c:noise.noise(Vector((a,b,c)))
Y0,Y1=31.,328.;YC=338.   # cadde başı, sonu, çeşme arka duvarı
def zt(x,y):
    q=max(0,min(1,(y-YC-5)/62.))*max(0,1-max(0,abs(x+10)-95)/85.);q=q*q*(3-2*q);h=54*q*(1+.10*gn(x*.03,y*.03,2))+(1.6*gn(x*.09,y*.09,4)*q*3)
    if abs(x)<24 and Y0-32<y<YC+4:return -1.6
    if abs(x)<40 and y<Y0:return -.10
    return -.12+h+.35*gn(x*.04,y*.04,6)*(1 if abs(x)>30 else 0)
def arazi(eski):
    X=[-700+i*20 for i in range(25)]+[-204+i*6 for i in range(69)]+[216+i*20 for i in range(26)];Yl=[-420+i*20 for i in range(15)]+[-124+i*6 for i in range(75)]+[332+i*4 for i in range(30)]+[460+i*25 for i in range(30)]
    X=sorted(set(X+[-24.,24.,-23.9,23.9]));Yl=sorted(set(Yl+[Y0-32,Y0-32.1,YC+4,YC+4.1]))
    v=[(x,y,zt(x,y)) for y in Yl for x in X];nx=len(X);F=[(j*nx+i,j*nx+i+1,j*nx+nx+i+1,j*nx+nx+i) for j in range(len(Yl)-1) for i in range(nx-1)]
    te=[];ov=[]
    for q in F:(te if sum(v[i][2] for i in q)/4>3 else ov).append(q)
    ob('ar',v,ov,'meyp' if eski else 'ovap',6,False);ob('te',v,te,'tepep',5,False);daglar(-10)
def blok(t,r0,r1,a0,a1,z0,z1,x,y,g=.012):   # halka taşı
    n=len(t.v);a0+=g/r1;a1-=g/r1
    for z in(z0+g*.6,z1-g*.6):
        for r_,a in((r0,a0),(r0,a1),(r1,a1),(r1,a0)):t.v.append((x+r_*cos(a),y+r_*sin(a),z))
    t.f+=[(n,n+3,n+2,n+1),(n+4,n+5,n+6,n+7),(n+3,n+7,n+6,n+2),(n,n+1,n+5,n+4),(n+1,n+2,n+6,n+5),(n,n+4,n+7,n+3)]
KX,KR=11.4,5.6;KH=17.4
def kule(s,eski,pid,det=0):
    x,y=s*KX,0.;t=T();r=random.Random(21+s);hc=.58;nk=int(KH/hc);nb=30
    ust=lambda a:99 if eski else (10.8 if s<0 else 9.2)+3.0*gn(cos(a)*1.3,sin(a)*1.3,s*3)+(2.6 if (cos(a)*-s>.2) else -1.2)
    for k in range(nk):
        z=k*hc;rr_=KR-.011*z
        for i in range(nb):
            a=2*pi*(i+.5*(k%2))/nb;b=a+2*pi/nb;m=(a+b)/2
            if z>ust(m)+r.uniform(-.5,.5):continue
            w=((m/(2*pi/10))%1)
            if (18<=k<=21 or 25<=k<=27) and .36<w<.64 and eski:continue
            if not eski and k in(18,19,20) and .36<w<.64:continue
            e=r.uniform(-.02,.03);blok(t,rr_-.8,rr_+e,a,b,z,z+hc,x,y)
    t.ob('tasp',pid);c=T();c.torna([(KR-.84,0),(KR-.95,(KH-.1) if eski else 6.5)],x,y,28);c.ob('islik' if eski else 'tasp2',pid)
    if eski:
        t=T()
        for z in(9.7,13.9,KH):t.torna([(KR-.1*z/9+.02,z-.02),(KR-.1*z/9+.22,z+.10),(KR-.1*z/9+.22,z+.30),(KR-.1*z/9,z+.36)],x,y,40)
        for i in range(20):   # dış yüzde yivsiz yarım sütunlar
            a=2*pi*i/20;kapsul(t,(x+(KR-.06)*cos(a),y+(KR-.06)*sin(a),14.1),(x+(KR-.06)*cos(a),y+(KR-.06)*sin(a),KH-.1),.17,.15,8)
        t.ob('mer18',pid);t=T();n=44   # koni çatı
        t.torna([(KR+.55,KH+.34),(KR+.5,KH+.42),(.05,KH+4.6)],x,y,n);
        for i in range(n):a=2*pi*i/n;kapsul(t,(x+(KR+.5)*cos(a),y+(KR+.5)*sin(a),KH+.48),(x+.2*cos(a),y+.2*sin(a),KH+4.55),.10,.03,5)
        t.torna([(.10,KH+4.5),(.34,KH+4.9),(.20,KH+5.3),(.02,KH+5.9)],x,y,10);t.ob('kiremit',pid+1 if pid!=30 else 31)
def kemerli(t,c,R_,zs,zu,y0,y1,K=14):   # kemer üstü dolgu
    for k in range(K):
        a,b=pi*k/K,pi*(k+1)/K;n=len(t.v);A=[(c+R_*cos(a),zs+R_*sin(a)),(c+R_*cos(b),zs+R_*sin(b)),(c+R_*cos(b),zu),(c+R_*cos(a),zu)]
        t.v+=[(X,y0,z) for X,z in A]+[(X,y1,z) for X,z in A];t.f+=[(n,n+1,n+2,n+3),(n+4,n+7,n+6,n+5),(n,n+4,n+5,n+1)]
def silme(t,x0,x1,y0,y1,z):t.kutu(x0,x1,y0,y1,z,z+.22).kutu(x0-.05,x1+.05,y0-.05,y1+.05,z+.22,z+.42).kutu(x0,x1,y0,y1,z+.42,z+.72).kutu(x0-.25,x1+.25,y0-.25,y1+.25,z+.72,z+.95)
def tak(eski):   # avlunun kuzeyindeki üç gözlü kemerli kapı
    y0,y1=25.4,28.6;t=T();G=((-5.6,1.15,3.6),(0,1.9,4.6),(5.6,1.15,3.6));xs_=[-8.2,-6.75,-4.45,-1.9,1.9,4.45,6.75,8.2]
    if eski:
        for i in(0,2,4,6):t.kutu(xs_[i],xs_[i+1],y0,y1,0,7.2)
        for c,R_,zs in G:kemerli(t,c,R_,zs,7.2,y0,y1)
        silme(t,-8.3,8.3,y0-.1,y1+.1,7.2);t.duvar(-7.9,7.9,8.15,11.2,[(c-.7,c+.7,8.7,10.7) for c in(-5.6,-2.8,0,2.8,5.6)],y0+.3,y1-.3);silme(t,-8.0,8.0,y0+.2,y1-.2,11.2);t.ob('mrm',50)
        T().kutu(-7.8,7.8,y0+1.3,y0+1.5,8.2,11.1).ob('kesme',50);t=T()
        for x in(-7.5,-3.2,3.2,7.5):kor(t,x,y0-.75,0,7.2,.36,16);t.kutu(x-.5,x+.5,y0-1.3,y0,7.2,8.1)
        t.ob('mer18',51);[figur(c,y0+.75,8.7,1.75,'heykel',52,0,True) for c in(-5.6,-2.8,0,2.8,5.6)]
    else:
        r=random.Random(5)
        for i in(0,2,4,6):[tirtik(t,xs_[i],xs_[i+1],y0,y1,k*.8,(k+1)*.8-.01,r,.03) for k in range((2,3,4,1)[i//2])]
        t.ob('mrm',50)
def avlu(eski,det=0):   # at nalı avlu: nişli iki kat duvar
    R_=9.6;seg=[]
    for s in(-1,1):
        for k in range(3):seg.append((s*R_,6.4+3.1*k+1.55,-s*pi/2,3.1,s))
        for k in range(3):a=(k+.5)*.315;seg.append((s*R_*cos(a),15.7+R_*sin(a),s*(-pi/2)+s*(-1)*(-a)*1.0,3.05,s))
    r=random.Random(7);w=T();c=T();b=T();pk=0
    for x,y,_g,ge,s in seg:   # yerel: duvar x boyunca, içeriye -y bakar
        al=math.atan2(x,-(15.7-y)) if y>15.7 else (pi/2 if x>0 else -pi/2);g=-al
        t=L();h=ge/2
        if eski:
            for z in(0.,5.6):
                t.duvar(-h,h,z,z+5.6-.95,[(-.85,.85,z+1.25,z+3.5)],0,.7);kemerli(t,0,.85,z+3.5-.0,z+3.52+.86,0.004,.7) if 0 else None
                t.kutu(-h,h,-.02,.02,z+.0,z+1.0).kutu(-1.0,1.0,-.28,.02,z+1.02,z+1.24)
                t.kutu(-h,h,-.10,.7,z+4.65,z+4.9).kutu(-h,h,-.95,.7,z+4.9,z+5.2).kutu(-h-.04,h+.04,-1.15,.7,z+5.2,z+5.58)
            t.kutu(-h,h,-.2,.7,11.2,11.5)
            k=L();k.kutu(-.86,.86,.68,.74,1.2,3.6).kutu(-.86,.86,.68,.74,6.8,9.2);q=L()
            for z,hh in((0.,4.9),(5.6,4.9-.0)):kor(q,-h,-.62,z+(0 if z==0 else .02),hh,.27 if z==0 else .22,14)
            for z in(1.25,6.85):   # heykel
                Z=(x+(-.18)*-sin(g)*-1,y,z);c_,s_=cos(g),sin(g);X,Yy=x-(.30)*s_,y+(.30)*c_;figur(X,Yy,z,1.95,'heykel',56+pk%3,g,True,((.5,-.3),(.9,.4),(-.3,.8),(.6,.5))[pk%4]);pk+=1
        else:
            H=r.uniform(2.2,4.4);t.duvar(-h,h,0,H,[(-.85,.85,1.25,3.5)] if H>2 else [],0,.7);k=L();k.kutu(-.86,.86,.68,.74,1.2,min(H,3.6));q=L();[q.torna([(.32,0),(.32,.3),(.24,.35),(.23,r.uniform(.8,3.4))],-h,-.62,12) for _ in(0,)]
        pk+=1 if not eski else 0;zf=.006*(seg.index((x,y,_g,ge,s))%3);t.tasi(x,y,zf,g).ob('mrm' if eski else 'tasp',53);k.tasi(x,y,0,g).ob('sac_t',54);q.tasi(x,y,0,g).ob('mer18',55)
    t=T();r=random.Random(4);yy=-3.
    while yy<30.8:
        g_=r.uniform(1.,1.5);x=-9.4
        while x<9.4:ww=r.uniform(1.2,2.2);t.kutu(x+.02,min(9.5,x+ww-.02),yy+.02,yy+g_-.02,-.4,.02+.03*r.random());x+=ww
        yy+=g_
    t.ob('yer',1)
XK,XD=10.2,15.6;SA=3.55;HSU=6.2   # sütun hattı, dükkân duvarı
BOS=lambda y:148<y<166   # ana caddelerin kesiştiği yer
def cadde(hal,det=False):
    r=random.Random(31);t=T();y=Y0-1   # döşeme
    while y<Y1+2:
        g=r.uniform(1.1,1.7)
        for s in(-1,1):
            x=1.62
            while x<XK-.9:
                w=min(r.uniform(1.2,2.2),XK-.9-x);u=(r.uniform(-.03,.05) if hal else .03*r.random())
                if hal!=1 or r.random()>.06:a,b=sorted((s*(x+.02),s*(x+w-.02)));t.kutu(a,b,y+.02,y+g-.02,-.5,u)
                x+=w
        y+=g
    t.ob('yer',1);T().kutu(1.4,XK-.9,Y0-1,Y1+2,-1.,-.10).kutu(-XK+.9,-1.4,Y0-1,Y1+2,-1.,-.10).ob('tasp2' if hal==0 else 'cim',2)
    t=T();y=Y0   # kanal yanakları
    while y<Y1:
        g=r.uniform(1.6,2.4)
        for s in(-1,1):
            if hal and r.random()<.10:continue
            a,b=sorted((s*1.06,s*1.60));tirtik(t,a,b,y+.015,min(Y1,y+g)-.015,-1.,.46,r,.03 if hal else .006)
        y+=g
    t.ob('mrm' if hal==0 else 'tasp',20);T().kutu(-1.1,1.1,Y0,Y1,-1.2,-.62).ob('kaya' if hal else 'kesme',21)
    t=T();ko=T();k=0;y=Y0+6
    while y<Y1-4:
        t.kutu(-1.07,1.07,y,y+.34,-.7,.24)
        if hal==0 or(hal==1 and y>262):[ko.kutu(q*.17-.07,q*.17+.05,y-.10-.06*r.random(),y+.36,.245,.262) if 0 else kapsul(ko,(q*.17,y-.02,.24),(q*.17+.02,y-.16-.10*r.random(),.02),.055,.075,6) for q in range(-6,7)]
        if k%4==2 and y<Y1-16:
            for b in(0,.72,1.44):t.kutu(-1.75,1.75,y+3+b,y+3.68+b,.47,.68)
        k+=1;y+=8.4
    t.ob('mer18' if hal==0 else 'tasp2',22);ko.ob('kopuk',23,False) if ko.v else None
    if hal==0:T().kutu(-1.06,1.06,Y0+.3,Y1,-.5,.20).ob('su',24)
    if hal==1:T().kutu(-1.06,1.06,262,Y1,-.5,.14).ob('su',24)
    if hal==2:   # kanalı ve caddeyi örten çamur
        v=[];nx,ny=34,150
        for j in range(ny):
            for i in range(nx):x=-9.6+19.2*i/(nx-1);yy=Y0+(Y1-Y0)*(j/(ny-1))**1.5;v.append((x,yy,.36+.30*gn(x*.22,yy*.16,3)-.018*abs(x)*1.4))
        ob('cm',v,[(j*nx+i,j*nx+i+1,j*nx+nx+i+1,j*nx+nx+i) for j in range(ny-1) for i in range(nx-1)],'camur',24,False)
    su=T();ki=T();te=T();du=T();ic=T();ca=T();ot=[];n=int((Y1-Y0)/SA)
    for s in(-1,1):
        X=s*XK;var=[]
        for i in range(n+1):
            y=Y0+i*SA
            if BOS(y):var.append(0);continue
            h=HSU
            if hal==1:h=HSU if r.random()<(.62 if y<150 else .40) else (0 if r.random()<.35 else r.uniform(.9,3.8))
            if hal==2:h=HSU if r.random()<.72 else (0 if r.random()<.3 else r.uniform(2,4.5))
            var.append(h);a,b=sorted((X-s*.7,X+s*.7));te.kutu(a,b,y-SA/2+.01,y+SA/2-.01,-.6,.34)
            if h>=HSU:kor(su,X,y,.34,HSU,.36,14 if y<130 else 9)
            elif h>0:su.torna([(.5,.34),(.5,.56),(.37,.62),(.35,.34+h)],X,y,12)
        for i in range(n):
            y=Y0+i*SA
            if var[i]>=HSU and var[i+1]>=HSU and(hal==0 or r.random()<(.16 if hal==1 else .45)):a,b=sorted((X-s*.42,X+s*.42));z=.34+HSU;ki.kutu(a,b,y-.02,y+SA-.03,z,z+.45).kutu(a-.05,b+.05,y,y+SA-.03,z+.45,z+.8).kutu(a-.25,b+.25,y,y+SA-.03,z+.8,z+1.05)
        for y0,y1 in((Y0-1,148.),(166.,Y1)):   # dükkân duvarı
            xd=s*XD;a,b=sorted((xd,xd+s*.6))
            if hal==0:
                m=int((y1-y0)/5.2);du.duvar(y0,y1,.34,8.2,[(y0+1.5+q*5.2,y0+4.2+q*5.2,.34,3.7) for q in range(m)],a,b,'y');a2,b2=sorted((xd+s*4.6,xd+s*5.2));du.kutu(a2,b2,y0,y1,0,7.2);a3,b3=sorted((xd+s*.6,xd+s*4.6));du.kutu(a3,b3,y0,y1,4.5,4.8)
                [du.kutu(a3,b3,y0+q*5.2-.2+.4,y0+q*5.2+.2+.4,0,4.5) for q in range(m+1)];a4,b4=sorted((xd+s*2.8,xd+s*3.));ic.kutu(a4,b4,y0,y1,0,4.5)
                egim(ca,(X-s*.6,y0,X-s*.6,y1),(xd,y0,xd,y1),7.42,8.9,int((y1-y0)/.72));egim(ca,(xd+s*5.6,y0,xd+s*5.6,y1),(xd,y0,xd,y1),7.2,8.93,int((y1-y0)/.9))
            else:
                hh=2.1 if hal==1 else 5.;bb.yirtik(du,xd+s*.3,y0,xd+s*.3,y1,hh,.6,lambda a,b:0);q=y0
                while q<y1:bb.yirtik(du,xd+s*.6,q,xd+s*5.,q,hh*.8,.5,lambda a,b:0);q+=5.2
                bb.yirtik(du,xd+s*5.2,y0,xd+s*5.2,y1,hh*.9,.6,lambda a,b:0)
        a,b=sorted((s*(XK+.7),s*(XD)));T().kutu(a,b,Y0-1,148,-.6,.32).kutu(a,b,166,Y1,-.6,.32).ob('meyp' if hal==0 else 'cim',3)
        a,b=sorted((s*XD,s*24.2));T().kutu(a,b,Y0-2,YC+4.2,-1.7,-.02 if hal==0 else .05).ob('meyp' if hal==0 else 'cim',6);a,b=sorted((s*(XK-1.),s*24.2));T().kutu(a,b,148,166,-1.7,-.03).ob('yer' if hal==0 else 'cim',6)
    te.ob('mer2' if hal==0 else 'tasp2',4);su.ob('mer18',40);ki.ob('mer18',41);du.ob('siva' if hal==0 else 'tasp',42)
    if ic.v:ic.ob('islik',43)
    if ca.v:ca.ob('kiremit',44)
    if hal==0:   # tezgâhlar ve tenteler
        for i in range(40):
            s=(-1,1)[i%2];y=Y0+2.8+(i//2)*5.2*(1.0)
            if y>135:continue
            x=s*(XD-1.1);t=T();t.kutu(x-.45,x+.45,y-1.,y+1.,.34,1.2);t.ob('ahsap',45);v=[(s*(XD-.02),y-1.5,3.5),(s*(XD-.02),y+1.5,3.5),(s*(XD-2.),y+1.5,2.75),(s*(XD-2.),y-1.5,2.75)];ob('tn',v,[(0,1,2,3)],('k2','krem','k4','mavi','k1')[i%5],46+i%3);q=T();[q.torna([(.05,1.2),(.17,1.36),(.19,1.52),(.09,1.66),(.11,1.72)],x+r.uniform(-.25,.25),y+u,9) for u in(-.7,-.25,.25,.7)];q.ob(('siva2','k4','kiremit')[i%3],49,False)
    if hal:
        q=T();d=T()
        for i in range(90 if hal==1 else 120):
            s=(-1,1)[i%2];x=s*(r.uniform(XK-1.6,XD-1) if hal==1 else r.uniform(3,XD-1));y=r.uniform(Y0+3,Y1-6)
            if r.random()<.4:tambur(d,r,x,y,.0,.36)
            else:tirtik(q,x,x+r.uniform(.5,1.5),y,y+r.uniform(.5,1.),-.1,r.uniform(.5,1.1),r,.05)
        q.ob('tasp',47);d.ob('mer18',48,False)
        otlar([(r.choice((-1,1))*(r.uniform(XK-2.4,24) if hal==1 or r.random()<.5 else r.uniform(0,10)),Y0+(Y1-Y0)*r.random()**1.7,.05 if hal==1 else .4) for _ in range(2200)]+[(r.uniform(-.9,.9),Y0+230*r.random()**1.5,-.62) for _ in range(500 if hal==1 else 0)],r,.5)
def nehir_tanrisi(x,y,z,s,pid,vx=.04):   # yanına uzanmış Kestros
    J=lambda a,b,c:(x+a*s,y-b*s,z+c*s);t=T()
    tel(t,[J(-.55,.0,.62),J(-.25,.05,.42),J(.05,.05,.30)],.30*s,.25*s,16);kapsul(t,J(-.72,-.12,.86),J(-.38,.20,.90),.15*s,.15*s,14);kapsul(t,J(-.60,.05,.92),J(-.62,.06,1.10),.10*s,.09*s,12)
    tel(t,[J(.10,.10,.28),J(.62,.22,.46),J(1.02,.18,.16)],.19*s,.11*s,14);tel(t,[J(.12,-.04,.26),J(.70,-.0,.22),J(1.25,.02,.12)],.18*s,.09*s,14);kapsul(t,J(1.02,.18,.10),J(1.18,.24,.05),.08*s,.06*s,10);kapsul(t,J(1.25,.02,.10),J(1.40,.06,.10),.08*s,.06*s,10)
    tel(t,[J(-.76,-.10,.86),J(-.98,.02,.52),J(-.86,.26,.34)],.12*s,.08*s,12);tel(t,[J(-.38,.20,.88),J(-.06,.32,.64),J(.34,.34,.56)],.11*s,.07*s,12)
    for i in range(14):u=i/13;tel(t,[J(-.10+1.0*u,.36-.10*u,.42+.10*sin(u*3)),J(-.06+1.0*u,.42-.08*u,.20),J(-.02+1.*u,.40-.06*u,.02)],.05*s,.06*s,7)
    kapsul(t,J(-.98,.18,.10),J(-.98,.18,.34),.20*s,.12*s,14);yontu(t,'heykel',pid,vx*s*.5)
    c=J(-.62,.09,1.27);yuz(c[0],c[1],c[2],.185*s,.35,'heykel',pid,.9,.4);t=T()
    for i in range(24):a=-.5+(pi+1.)*i/23;tel(t,[J(-.62+.18*cos(a)*(1+.08*(q%2)),.03-.05*q,1.28+.20*sin(a)-.02*q) for q in range(5)],.036*s,.03*s,7)
    t.ob('mer2',pid,False)
def cesme(hal):   # Hadrianus dönemi çeşmesi: U plan, iki kat
    yb=YC;t=T();g=T();ic=T();H1,H2=5.4,4.6;zk=1.5
    U=[(-10.5,yb,10.5,yb,0)]
    if hal==0:
        t.duvar(-10.5,10.5,0,H1+zk+1,[(-2.3,2.3,zk,5.6),(-7.6,-4.9,.0,4.6),(4.9,7.6,.0,4.6)],yb,yb+1.1);t.duvar(-10.5,10.5,H1+zk+1,H1+H2+zk+1.4,[(c-.8,c+.8,H1+zk+1.6,H1+zk+4.2) for c in(-8.4,-4.2,0,4.2,8.4)],yb,yb+1.1)
    else:
        t.duvar(-10.5,10.5,0,5.9,[(-2.3,2.3,zk,5.6),(-7.6,-4.9,.0,4.6),(4.9,7.6,.0,4.6)],yb,yb+1.1);t.duvar(-10.5,-1.5,5.9,8.3,[(-8.9,-7.6,6.4,8.3)],yb,yb+1.1);[tirtik(t,x,x+1.4,yb,yb+1.1,z,z+.7,random.Random(int(x*7)),.05) for x,z in((-1.5,5.9),(1.0,5.9),(4.2,5.9),(5.8,5.9),(8.6,5.9),(-9.5,8.3),(-6,8.3),(-4.4,8.3),(-6,9.))]
    ic.kutu(-2.4,2.4,yb+1.0,yb+1.2,zk,5.7);[ic.kutu(c-1.5,c+1.5,yb+2.2,yb+2.4,0,4.8) for c in(-6.25,6.25)]
    if hal==0:ic.kutu(-9.4,9.4,yb+.9,yb+1.,H1+zk+1.5,H1+zk+4.3)
    for s in(-1,1):   # yan kanatlar
        a,b=sorted((s*10.5,s*9.5))
        if hal==0:t.duvar(yb-8.6,yb,0,H1+H2+zk+1.4,[(yb-7.6+q*2.7,yb-6.2+q*2.7,zk+.4,zk+3.3) for q in range(3)]+[(yb-7.6+q*2.7,yb-6.2+q*2.7,H1+zk+1.6,H1+zk+4.2) for q in range(3)],a,b,'y');a2,b2=sorted((s*10.4,s*10.3));ic.kutu(a2,b2,yb-8.4,yb,zk,H1+zk+4.6)
        else:t.duvar(yb-8.6,yb,0,(5.2,3.4)[s>0],[(yb-7.6+q*2.7,yb-6.2+q*2.7,zk+.4,3.3+zk) for q in range(3)],a,b,'y');a2,b2=sorted((s*10.4,s*10.3));ic.kutu(a2,b2,yb-8.4,yb,zk,3.2)
        a,b=sorted((s*9.55,s*7.95));g.kutu(a,b,yb-8.8,yb-.02,0,zk)
    g.kutu(-7.9,-7.65,yb-1.8,yb-.02,0,zk).kutu(7.65,7.9,yb-1.8,yb-.02,0,zk).kutu(-4.85,4.85,yb-1.8,yb-.02,0,zk);g.kutu(-4.95,-1.2,yb-1.95,yb-.01,zk-.22,zk+.01).kutu(1.2,4.95,yb-1.95,yb-.01,zk-.22,zk+.01)
    t.ob('mrm' if hal==0 else 'tasp',60);g.ob('mer18' if hal==0 else 'mer2',61);ic.ob('sac_t' if hal==0 else 'tasp2',62)
    su=T();ki=T();KS=[(x,yb-1.05) for x in(-4.3,-2.85,2.85,4.3)]+[(s*8.6,yb-8.2+q*2.45) for s in(-1,1) for q in range(4)]
    for i,(x,y) in enumerate(KS):
        if hal==0:kor(su,x,y,zk,H1-.0,.30,20,1);kor(su,x,y,zk+H1+1.0,H2-.5,.25,16)
        else:
            if i in(0,3,4,5,9):kor(su,x,y,zk,H1,.30,18)
            elif i not in(7,11):su.torna([(.42,zk),(.42,zk+.25),(.31,zk+.3),(.30,zk+1.0+(i*.77)%2.4)],x,y,14)
    if hal==0:
        for z,d in((zk+H1,.0),(zk+H1+1.0+H2-.5,.0)):
            for a,b in((-4.75,-2.4),(2.4,4.75)):silme(ki,a,b,yb-1.4,yb+.05,z)
            ki.kutu(-2.45,2.45,yb-1.35,yb+.05,z+.3,z+.94)
            for s in(-1,1):a,b=sorted((s*10.5,s*8.25));silme(ki,a,b,yb-8.6,yb,z)
        z=zk+H1+H2+1.45
        for c,h in((0,5.),):
            n=len(ki.v);ki.v+=[(-h,yb-1.5,z),(h,yb-1.5,z),(0,yb-1.5,z+2.1),(-h,yb+.9,z),(h,yb+.9,z),(0,yb+.9,z+2.1)];ki.f+=[(n,n+1,n+2),(n+3,n+5,n+4),(n,n+2,n+5,n+3),(n+1,n+4,n+5,n+2)]
        ki.kutu(-10.5,10.5,yb-.15,yb+1.2,z-.5,z-.02)
    else:
        silme(ki,-4.75,-3.9+1.5,yb-1.4,yb+.05,zk+H1) if 0 else None;silme(ki,-10.45,-8.25,yb-8.6,yb-5.4,zk+H1)
    su.ob('mer18',63);ki.ob('mrm',64) if ki.v else None
    if hal==0:
        for i,c in enumerate((-8.4,-4.2,0,4.2,8.4)):figur(c,yb+.45,H1+zk+1.6,2.2,'heykel',65,0,True,((.5,.9),(.9,-.3),(.6,.5),(-.3,.8),(.5,-.3))[i])
        for s in(-1,1):
            for q in range(3):figur(s*9.9,yb-6.9+q*2.7,zk+.4,2.3,'heykel',66,-s*pi/2,True,((.5,.9),(.6,-.3),(-.3,.8))[q])
    T().kutu(-2.2,2.2,yb-1.0,yb+.9,zk,zk+.62).ob('mer18',67);nehir_tanrisi(-.15,yb-.15,zk+.62,1.62,68)
    # havuz, akan su
    t=T();yh=yb-9.6;t.kutu(-5.2,5.2,yh,yh+.4,0,1.05).kutu(-5.19,-4.8,yh+.41,yb-1.81,0,1.05).kutu(4.8,5.19,yh+.41,yb-1.81,0,1.05).kutu(-5.3,5.3,yh-.08,yh+.48,1.05,1.2).kutu(-5.29,-4.7,yh+.49,yb-1.81,1.05,1.195).kutu(4.7,5.29,yh+.49,yb-1.81,1.05,1.195).ob('mer18' if hal==0 else 'mer2',69)
    T().kutu(-4.8,4.8,yh+.4,yb-1.8,0,.95).ob('su',70);w=T();s2=T();r=random.Random(3);NA,NB=60,30;V=[]
    for q in range(NB+1):   # heykelin altından dökülen su
        v=q/NB
        for k in range(NA+1):u=k/NA*2-1;V.append((u*(1.05+.12*v)+.012*sin(q+k),yb-1.86-.34*v**.5-.03*sin(k*.9+.4*sin(q*.5)),zk+.05-(zk-.90)*v**1.6))
    w.v=list(V);s2.v=list(V);sr=[r.random() for _ in range(NA)]
    for k in range(NA):
        for q in range(NB):(s2 if gn(k*.45,q*.07,3)>.16 else w).f.append((q*(NA+1)+k,q*(NA+1)+k+1,(q+1)*(NA+1)+k+1,(q+1)*(NA+1)+k))
    w.ob('kopuk',71,False);s2.ob('akis',71,False);T().kutu(-1.05,1.05,yb-1.9,yb-1.0,zk-.02,zk+.07).ob('su2',71)
    w=T();NA=48;V=[]   # havuzdan kanala
    for q in range(NB+1):
        v=q/NB
        for k in range(NA+1):u=k/NA*2-1;V.append((u*.95,yh-.10-.26*v**.5-.02*sin(k*.9),1.22-1.06*v**1.6))
    w.v=list(V);w2=T();w2.v=list(V)
    for k in range(NA):
        for q in range(NB):(w2 if gn(k*.45,q*.07,8)>.16 else w).f.append((q*(NA+1)+k,q*(NA+1)+k+1,(q+1)*(NA+1)+k+1,(q+1)*(NA+1)+k))
    w.ob('kopuk',72,False);w2.ob('akis',72,False);f=T();[f.torna([(q,.18),(q*.9,.18+q*.4),(.01,.18+q*.7)],r.uniform(-.9,.9),yh-.45-r.random()*.5,8) for q in[r.uniform(.06,.15) for _ in range(24)]];[f.torna([(q,.94),(q*.9,.94+q*.4),(.01,.94+q*.7)],r.uniform(-1.3,1.3),yb-2.4-r.random()*.5,8) for q in[r.uniform(.07,.17) for _ in range(30)]];f.ob('kopuk',72,False)
    t=T();r=random.Random(9);y=yh-10   # çeşme önü döşeme
    T().kutu(-10.6,10.6,Y1+1.9,yb+.1,-1.2,.0).ob('yer',1)
def surlar(eski):
    t=T();r=random.Random(12)
    for s in(-1,1):
        if eski:
            a,b=sorted((s*(KX+KR-.6),s*190));t.kutu(a,b,-1.4,1.2,-.5,8.6)
            for i in range(int(172/1.9)):x=s*(KX+KR+.6+i*1.9);t.kutu(min(x,x+s*1.),max(x,x+s*1.),-1.4,-.8,8.6,9.7)
            for k in range(1,6):x=s*(KX+KR+k*31);t.kutu(x-4,x+4,-5,2,-.5,12.4);[t.kutu(x-4+q*1.75,x-3.+q*1.75,-5,-4.3,12.4,13.4) for q in range(5)]
        else:
            bb.yirtik(t,s*(KX+KR),0,s*190,0,4.6,2.4,lambda a,b:0)
            for k in range(1,6):x=s*(KX+KR+k*31);[bb.yirtik(t,*q,6.5,1.,lambda a,b:0) for q in((x-4,-5,x+4,-5),(x-4,-5,x-4,2),(x+4,-5,x+4,2))]
    t.ob('tasp' if not eski else 'kesme',12)
def ortu(eski):   # kent dokusu
    r=random.Random(40);AG=[]
    if eski:
        q=0
        for i in range(-13,14):
            for j in range(23):
                x=i*13.5+r.uniform(-1.2,1.2)+(5 if i>0 else -5);y=14+j*14.+r.uniform(-1.2,1.2)
                if abs(x)<29 or abs(y-157)<11 or(-82<x<-26 and y<66):continue
                q+=1;p=100+3*(q%50);z=zt(x,y)+.1
                if q%4==0:avlulu(x,y,z,11.8,11.4,r.uniform(3.8,5.),r.choice((0,pi/2)),p,('siva','duvar')[q%2])
                else:ev(x,y,z,r.uniform(8.6,11),r.uniform(6.8,8.4),r.uniform(4.2,7.2),r.choice((0,pi/2)),p,('siva','siva2','duvar')[q%3])
                if r.random()<.6:AG.append((x+6.8,y+r.uniform(-5,5),z,r.uniform(3,5.5)))
        for s in(-1,1):   # doğu batı caddesi
            for yy,a in((149.6,0),(164.4,pi)):
                (stoa(s*26 if s>0 else -170,yy-1.,s*170 if s>0 else -26,yy-1.,4,4.4,250,1) if a==0 else stoa(s*170 if s>0 else -26,yy+1.,26 if s>0 else -170,yy+1.,4,4.4,250,1))
        # hamam
        t=T();c=T();[t.duvar(-78+k*17,-62+k*17,0,11,[(-75+k*17,-72.5+k*17,4,8.4),(-68+k*17,-65.5+k*17,4,8.4)],14,15).kutu(-78+k*17,-77+k*17,15,54,0,11).kutu(-63+k*17,-62+k*17,15,54,0,11).kutu(-78+k*17,-62+k*17,54,55,0,11) for k in range(3)];t.ob('kesme',14)
        for k in range(3):
            n=len(c.v)
            for i in range(15):a=pi*i/14;c.v+=[(-70+k*17+8.5*cos(a),13.6,11+4.6*sin(a)),(-70+k*17+8.5*cos(a),55.4,11+4.6*sin(a))]
            c.f+=[(n+2*i,n+2*i+2,n+2*i+3,n+2*i+1) for i in range(14)]+[tuple(n+2*i for i in range(15)),tuple(n+2*i+1 for i in reversed(range(15)))]
        c.ob('kiremit',15)
        stoa(27,-78,101,-78,6,4.8,16,1);stoa(101,-78,101,-6,6,4.8,17+1,1);stoa(101,-6,27,-6,6,4.8,80,1);stoa(27,-6,27,-78,6,4.8,83,1);t=T();t.torna([(6.4,0),(6.4,.5),(5.9,.55),(5.9,.9)],64,-42,24);t.torna([(3.6,.9),(3.6,5.6),(4.1,5.7),(4.1,6.3)],64,-42,20);[ince(t,64+5.1*cos(2*pi*i/14),-42+5.1*sin(2*pi*i/14),.9,4.8,.26) for i in range(14)];t.ob('mermer',86);t=T();t.torna([(6.2,6.2),(.05,8.8)],64,-42,24);t.ob('kiremit',87)
        for i in range(16):x,y=r.uniform(34,95),r.uniform(-71,-13);t=T();t.kutu(x-1.2,x+1.2,y-.8,y+.8,0,.9).ob('ahsap',88);ob('tn',[(x-1.7,y-1.6,2.1),(x+1.7,y-1.6,2.1),(x+1.7,y+1.4,2.8),(x-1.7,y+1.4,2.8)],[(0,1,2,3)],('k2','krem','k4','mavi')[i%4],89)
        for i in range(60):kisi(r.uniform(32,97),r.uniform(-73,-11),0,r.random()*6.3,i)
        t=T();y=-125.
        while y<-6.6:
            x=-5.
            while x<5:w=r.uniform(1.2,2.2);t.kutu(x+.03,min(5.2,x+w-.03),y+.03,y+1.37,-.4,.03);x+=w
            y+=1.4
        t.ob('yer',1)
        for i in range(24):   # yol kenarı mezar anıtları ve evler
            s=(-1,1)[i%2];x=s*r.uniform(9.5,11.) if s<0 or 1 else 0;y=-22-(i//2)*8.5;t=T();t.kutu(x-1.2,x+1.2,y-.8,y+.8,0,.7).kutu(x-1.,x+1.,y-.6,y+.6,.7,1.7);n=len(t.v);t.v+=[(x-1.15,y-.75,1.7),(x+1.15,y-.75,1.7),(x+1.15,y+.75,1.7),(x-1.15,y+.75,1.7),(x-1.15,y,2.3),(x+1.15,y,2.3)];t.f+=[(n,n+1,n+5,n+4),(n+3,n+4,n+5,n+2),(n,n+4,n+3),(n+1,n+2,n+5)];t.ob('mer18',19)
        for i in range(-10,-1):
            for j in range(6):x=i*13.5-4;y=-20-j*15.;ev(x+r.uniform(-2,2),y+r.uniform(-2,2),0,10,7.6,r.uniform(3.8,5.6),r.choice((0,pi/2)),100+3*((i*7+j)%50),('siva','duvar','siva2')[(i+j)%3],j<4) if r.random()<.62 and i<-1 else AG.append((x,y,0,r.uniform(3.5,6)))
        for i in range(55):y=-10-r.random()*95;kisi(r.uniform(-4.6,4.6),y,.04,(0,pi)[i%2]+r.uniform(-.3,.3),i)
        for i in range(8):x=r.uniform(-4,4);kisi(x,-7-r.random()*3,.04,r.random()*6,i)
        AG+=[(r.choice((-1,1))*r.uniform(12.5,22),r.uniform(-120,-31),0,r.uniform(4,7)) for _ in range(22)]
    else:
        t=T();[bb.yirtik(t,*q,9.5,3.,lambda a,b:0) for k in range(3) for q in((-78+k*17,14,-62+k*17,14),(-78+k*17,14,-78+k*17,54),(-78+k*17,54,-62+k*17,54))];bb.yirtik(t,-27,14,-27,54,8,2.5,lambda a,b:0);t.ob('tasp',14)
        t=T();q=T();[bb.yirtik(q,*w,1.6,.6,lambda a,b:0) for w in((21,-84,107,-84),(107,-84,107,0),(107,0,21,0),(21,0,21,-84))]
        for i in range(21):
            for x,y in((27+i*3.6,-78),(27+i*3.6,-6),(27,-78+i*3.6),(101,-78+i*3.6)):
                h=r.random();(kor(t,x,y,0,5.2,.34,10) if h<.45 else t.torna([(.45,0),(.45,.3),(.34,.35),(.33,.6+3*h)],x,y,10) if h<.8 else None)
        t.ob('mer18',16);q.ob('tasp',17);t=T();t.torna([(6.4,0),(6.4,.5),(5.9,.55),(5.9,.9)],64,-42,24);t.ob('mer2',86)
        q=T()
        for _ in range(420):
            x=r.uniform(-170,170);y=r.uniform(8,330)
            if abs(x)<26:continue
            (bb.yirtik(q,x,y,x+r.choice((0,7,9)),y+r.choice((0,8)),1.5,.6,lambda a,b:0) if r.random()<.35 else tirtik(q,x,x+r.uniform(.7,1.8),y,y+r.uniform(.6,1.2),-.2,r.uniform(.4,1.),r,.06))
        q.ob('tasp2',18);AG+=[(x,y,zt(x,y),r.uniform(3,6)) for x,y in((r.choice((-1,1))*r.uniform(27,210),r.uniform(-120,330)) for _ in range(330)) if not(20<x<109 and y<4) and not(-80<x<-26 and 12<y<56)]
        ob('yo',[(-3,-140,.02),(3,-140,.02),(3,-6,.02),(-3,-6,.02)],[(0,1,2,3)],'kir',19)
        for i in range(34):bb.turist(r.uniform(-3,3),r.uniform(-110,-8),.03,i,(0,pi)[i%2])
        otlar([(r.uniform(-60,60),r.uniform(-90,8),0) for _ in range(2200)],r,.5)
    AG+=[(x,y,zt(x,y),r.uniform(3,6)) for x,y in((r.uniform(-120,110),r.uniform(YC+12,440)) for _ in range(240))]
    agac([a for i,a in enumerate(AG) if i%2]);agac([a for i,a in enumerate(AG) if not i%2],'cam_y')
    if eski:   # akropol üstünde yapılar
        for i in range(24):x,y=r.uniform(-75,60),r.uniform(402,440);ev(x,y,zt(x,y),10,8,5,r.choice((0,pi/2)),100+3*(i%50),('siva','duvar')[i%2])
M['cam_y']=mat('cam_y',(.20,.30,.12),.95,o=3)
def sac_ac(x,y,z,g,b,n0):
    import bmesh
    for o in OB[n0:]:
        if o.data.materials[0]!=M['sac']:continue
        bm=bmesh.new();bm.from_mesh(o.data);c,s=cos(g),sin(g);bmesh.ops.delete(bm,geom=[v for v in bm.verts if -(v.co.x-x)*s+(v.co.y-y)*c<b*.020 and v.co.z-z<b*.950],context='VERTS');bm.to_mesh(o.data);bm.free()
def yuzc(x,y,z,g,b):
    t=L();[t.torna([(.001,-.011),(.011,0),(.001,.011)],s*b*.0185,-b*.0525,8) for s in(-1,1)];t.v=[(X,Y,Z+b*.922) for X,Y,Z in t.v]
    for s in(-1,1):t.kutu(*sorted((s*b*.008,s*b*.032)),-b*.0555,-b*.046,b*.9345,b*.9385)
    t.kutu(-b*.011,b*.011,-b*.0545,-b*.045,b*.8885,b*.8915);t.tasi(x,y,z,g).ob('sac',98);t=L();kapsul(t,(0,-b*.052,b*.925),(0,-b*.063,b*.904),.007,.013,7);t.tasi(x,y,z,g).ob('ten',98,False)
def yakin(x,y,z,g,renk,pid,kol,b,ortu=None):   # yüzü açık, yakın plan kişi
    n0=len(OB);insan(x,y,z,g,renk,pid,kol,b,0,.03,1.0);sac_ac(x,y,z,g,b,n0)
    if ortu:t=L();t.torna([(b*.085,b*.74),(b*.080,b*.84),(b*.068,b*.93),(b*.050,b*.985),(.004,b*1.005)],0,b*.022,16,lambda a,q:1 if sin(a)>-.40 else .52);t.tasi(x,y,z,g).ob(ortu,pid,False)
def halk(n,y0,y1,r,xm=9.):
    for i in range(n):
        x=r.choice((-1,1))*r.uniform(2.3,xm);y=r.uniform(y0,y1);kisi(x,y,.05,(0,pi)[i%2]+r.uniform(-.5,.5),i)
YS_=lambda u:((-150+131*u,-250+204*u,150-90*u),(-6+9*u,30+44*u,2-2*u),30+3*u)
G=dict(gunes=(-.60,-.55,.60),guc=4.2,gg=.85)
r=random.Random(77)
if ad in('VS','GS','US'):
    eski=ad=='US';p,h,f=YS_(0 if ad=='VS' else 1);kam(p,h,f,20000);arazi(eski);cadde(0 if eski else 1);[kule(s,eski,32+4*(s>0)) for s in(-1,1)];avlu(eski);tak(eski);cesme(0 if eski else 1);surlar(eski);ortu(eski)
    if eski:halk(150,Y0+3,Y1-14,r);[kisi(r.uniform(-7,7),r.uniform(-3,24),.05,r.random()*6,i) for i in range(16)]
    else:[bb.turist(r.choice((-1,1))*r.uniform(2.2,9),Y0+r.random()**1.4*280,.05,i,r.random()*6.3) for i in range(44)];[bb.turist(r.uniform(-7,7),r.uniform(-2,24),.05,i,r.random()*6.3) for i in range(12)]
    bitir(dict(mer=(0,20,0),kuS=(-KX,0,14),kuD=(KX,0,12),kan=(0,75,.3),kan2=(0,110,.3),cad=(6,90,1),ces=(0,YC,8),akr=(-5,400,50),avl=(0,15,1),ago=(64,-42,5)),**G,YOL=YS_ if ad=='VS' and len(sys.argv)>4 else None)
elif ad in('KP','KC'):
    kam((-15,-43,27),(.4,8,6.2),36,20000);arazi(True);cadde(0);avlu(True);tak(True);surlar(True);ortu(True);halk(50,Y0+3,120,r)
    if ad=='KP':[kule(s,True,30) for s in(-1,1)]
    else:
        t=T();[t.torna([(KR,0),(KR,.5),(KR-.8,.5),(KR-.8,.1)],s*KX,0,32) for s in(-1,1)];t.ob('tasp',36)
    for i in range(14):kisi(r.uniform(-6.5,6.5),r.uniform(4,24),.05,r.random()*6.3,i)
    bitir(dict(k1=(-KX,-KR,3.4),k2=(-KX,-KR,11.6),k3=(-KX,-KR,15.6),kd=(KX,-3,12),avlu=(0,17,.2),nis=(9.0,17,7),tak=(0,25.4,9),kap=(0,0,1)),**G)
elif ad=='AV':   # avlu içi: Plancia Magna ve maiyeti
    kam((-4.6,8.2,2.3),(4.0,19.6,4.5),27,20000);arazi(True);avlu(True);tak(True);cadde(0);halk(26,Y0+3,110,r)
    yakin(.9,13.4,.05,-.62,'beyaz',95,((.55,.05),(.1,-.5)),1.66,'krem');yakin(-1.0,15.0,.05,.15,'mor',94,((.35,.0),(.1,-.5)),1.62,'mor');yakin(2.75,15.6,.05,-.75,'k4',93,((.3,.1),(.1,-.5)),1.74);yakin(4.1,13.4,.05,-1.3,'mavi',92,((.5,.2),(.1,-.5)),1.75)
    for i,(x,y,g) in enumerate(((-3.4,18,2.6),(-4.5,17.2,-.6),(5.2,18.6,2.8),(.3,22.8,.2),(-1.6,23.4,3.))):kisi(x,y,.05,g,i+2)
    bitir(dict(pm=(.9,13.4,1.2),h1=(9.3,14.1,8.),h2=(9.3,14.1,2.4),h3=(7.8,21.,8.),tak=(0,25.4,6),nis=(9.3,11,2.4)),gunes=(-.62,-.60,.62),guc=4.2,gg=1.05)
elif ad in('CB','CD','CS'):
    hal={'CD':0,'CB':1,'CS':2}[ad];kam((-3.3,42.,5.3),(.9,69.,.9),27,20000);arazi(hal==0);cadde(hal);cesme(0 if hal==0 else 1);ortu(hal==0)
    if hal==0:
        halk(95,60,300,r)
        for i,(x,y,g,kol) in enumerate(((-3.0,53.5,1.3,((.6,.1),(.1,-.5))),(2.6,51.5,-1.4,((.1,-.5),(.5,.2))),(4.6,56,.3,None),(5.6,56.6,-2.6,None),(-6.2,58,3.,None),(3.4,64,3.1,None),(-3.4,66,0.1,None),(7.6,50.,-.4,((.5,.1),(.5,.1))))):kisi(x,y,.05,g,i,kol)
        for x,y,g in((-2.1,57.2,1.4),(-2.2,58.4,1.8)):insan(x,y,.05,g,('k4','k2')[y>58],91,((.7,-.1),(.6,-.2)),1.18,.35,.08,.55)   # kanalda oynayan çocuklar
        t=T();n=L();[n.torna([(.05,0),(.20,.12),(.24,.34),(.12,.5),(.14,.56)],0,0,12)];n.tasi(1.34,54.6,.46,0).ob('siva2',98,False)
    if hal==1:
        for i,(x,y,g) in enumerate(((3.4,55,.2),(4.3,55.6,-.4),(-4.6,62,3.),(-3.6,62.6,2.8),(6.5,75,.4),(2.6,83,3.1),(-6,92,.3),(-2.6,100,.2),(5,120,.1),(-5,130,3))):bb.turist(x,y,.05,i,g)
    if hal==2:agac([(-8,74,.3,4.6),(7.6,96,.3,5.2),(3,150,.3,5),(-5,120,.3,4),(-13,60,.3,4),(12.6,66,.3,3.4)],'cam_y')
    bitir(dict(kan=(0,60,.3),kan2=(0,72,.3),w0=(-XK+.4,75,.1),w1=(XK-.4,75,.1),sut=(XK,62,5),duk=(XD,60,3),sutS=(-XK,66,5),dukS=(-XD,68,3),ces=(0,YC,8),akr=(0,410,50),set=(0,Y0+6+8.4*3,.3)),**(G if hal!=2 else dict(gunes=(-.60,-.55,.45),guc=2.6,gok=(.75,.76,.80),gg=.85)))
elif ad in('CE','CF'):
    hal=0 if ad=='CE' else 1;kam((-5.6,YC-22.5,4.6),(.5,YC-1.2,5.0),30,20000);arazi(hal==0);cadde(hal);cesme(hal)
    AG=[(x,y,zt(x,y),r.uniform(3,6)) for x,y in((r.uniform(-90,90),r.uniform(YC+10,440)) for _ in range(200))];agac(AG[::2]);agac(AG[1::2],'cam_y')
    if hal==0:
        for i,(x,y,g,kol) in enumerate(((-3.8,YC-11.,2.6,((.7,-.1),(.6,-.1))),(3.6,YC-10.8,2.9,((.6,.2),(.1,-.5))),(5.4,YC-12.4,-.3,None),(6.3,YC-12.,-1.7,None),(-6.6,YC-9,2.2,None),(6.8,YC-6,2.6,None),(2.6,YC-14.6,2.8,((.55,.3),(.55,.3))))):kisi(x,y,.03,g,i,kol)
    else:
        for i,(x,y,g) in enumerate(((-3.8,YC-11.6,2.7),(3.4,YC-11.4,2.9),(4.3,YC-11.8,3.3),(6.6,YC-12.6,2.6),(-6.6,YC-10,2.2))):bb.turist(x,y,.03,i,g)
    bitir(dict(kes=(-.8,YC-.6,4.2),su=(0,YC-2.1,1.1),kan=(0,YC-12.5,.3),hav=(3,YC-6,1),ust=(0,YC-1.4,13),ayak=(1.6,YC-.4,3)),gunes=(-.45,-.72,.55),guc=4.2,gg=.95)
