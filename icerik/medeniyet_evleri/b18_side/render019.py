"""Bölüm 18 · Side Apollon Tapınağı. VS bugün uçuş, GS bugün geniş, US MS 150 geniş (aynı bitiş kamerası), BS bugün beş sütun yakın, TS tapınak (çatılı) ve TR (çatısız),
CS aynı kamerada kilise avlusu dönemi, AS önden alçak: sunak ve bayram alayı, MS Medusa frizi yakın. Yerel eksen: +x batı (ön yüz, liman), +y güney (deniz). Çevre ve komşu tapınak ölçüsü yaklaşık."""
from ortak import *
import numpy as np
for a,c in dict(mer18=(.90,.86,.78),mer2=(.80,.75,.66),tas=(.76,.69,.57),tas2=(.66,.58,.46),kesme=(.86,.79,.66),krem=(.90,.83,.68),yesil=(.35,.46,.28),mavi=(.22,.38,.52),mor=(.45,.20,.36),bronz=(.66,.44,.16),yazi=(.30,.20,.14),frizz=(.62,.50,.38),kopuk=(.93,.95,.94)).items():M[a]=mat(a,c,.9,o=.7)
M['beyaz']=mat('beyaz',(.93,.94,.93),.5,o=.05);M['su']=mat('su',(.10,.40,.52),.35,o=.05);M['su2']=mat('su2',(.20,.55,.62),.35,o=.08);M['palm']=mat('palm',(.20,.36,.12),.95,o=2)
karis('yer18',(.74,.66,.50),(.64,.60,.38),.10);karis('kum18',(.80,.70,.50),(.70,.62,.42),.12)
A,B,H,R=14.0,7.0,8.85,.50;Z0=1.2;ZE=Z0+H;HE=2.2;ZC=ZE+HE;OA=(-1.,26.5)
def yap(t,x,y,z,h,r,det=1):   # Korint başlık yaprakları
    for k,(n,hh,c) in enumerate(((8,.46,.30),(8,.74,.36))):
        for i in range(n):a=2*pi*(i+.5*k)/n;yaprak(t,x+cos(a)*r*.82,y+sin(a)*r*.82,z,a,h*hh,r*.26,r*c)
def kor(t,x,y,z,h,r,k=20,det=0):
    t.kutu(x-r*1.45,x+r*1.45,y-r*1.45,y+r*1.45,z,z+r*.32);t.torna([(r*1.40,z+r*.32),(r*1.44,z+r*.5),(r*1.15,z+r*.62),(r*1.25,z+r*.78),(r*1.04,z+r*.92)],x,y,max(10,k//2 if k>24 else k))
    ch=r*2.25;zt=z+h-ch;t.torna([(r,z+r*.92),(r*.97,z+h*.5),(r*.86,zt)],x,y,k*(3 if det else 1),(lambda a,q:1-.06*abs(sin(12*a))) if det else None)
    t.torna([(r*.84,zt),(r*.92,zt+.06),(r*.88,zt+ch*.45),(r*1.0,zt+ch*.75),(r*1.30,zt+ch*.88)],x,y,max(10,k),None if det else (lambda a,q:1+.07*sin(8*a+9*q)));g=r*1.5;t.kutu(x-g,x+g,y-g,y+g,zt+ch*.88,zt+ch)
    if det:
        yap(t,x,y,zt+.04,ch,r)
        for i in range(4):
            a=pi/4+i*pi/2;P=[(x+cos(a)*r*(1.0+.12*q)+.0,y+sin(a)*r*(1.0+.12*q),zt+ch*(.50+.08*q)) for q in range(5)];tel(t,P,.05,.06,7);kapsul(t,(x+cos(a)*r*1.52-sin(a)*.08,y+sin(a)*r*1.52+cos(a)*.08,zt+ch*.78),(x+cos(a)*r*1.52+sin(a)*.08,y+sin(a)*r*1.52-cos(a)*.08,zt+ch*.78),r*.24,r*.24,12)
def kiris(t,x0,x1,y0,y1,z,h=HE):   # arşitrav + friz + korniş: tek kiriş
    t.kutu(x0,x1,y0,y1,z,z+h*.17).kutu(x0-.04,x1+.04,y0-.04,y1+.04,z+h*.17,z+h*.34).kutu(x0-.12,x1+.12,y0-.12,y1+.12,z+h*.34,z+h*.40).kutu(x0,x1,y0,y1,z+h*.40,z+h*.76).kutu(x0-.16,x1+.16,y0-.16,y1+.16,z+h*.76,z+h*.82).kutu(x0-.50,x1+.50,y0-.50,y1+.50,z+h*.84,z+h*.94).kutu(x0-.60,x1+.60,y0-.60,y1+.60,z+h*.94,z+h).kutu(x0-.1,x1+.1,y0-.1,y1+.1,z+h*.82,z+h*.84)
def tapinak(ox,oy,a,b,nx,ny,h,r,pid,cati=True,ic=True,k=20,friz=True):
    t=T()
    for i in range(4):d=.75+.34*(3-i);t.kutu(ox-a-d,ox+a+d,oy-b-d,oy+b+d,i*.3-(.5 if i==0 else 0),(i+1)*.3)
    t.ob('mer2',pid);t=T();z=Z0
    P=[(-a+i*2*a/(nx-1),s*b) for i in range(nx) for s in(-1,1)]+[(s*a,-b+j*2*b/(ny-1)) for j in range(1,ny-1) for s in(-1,1)];sp=2*b/(ny-1);cb=b-sp*.95
    for x,y in P:kor(t,ox+x,oy+y,z,h,r,k)
    for s in(-1,1):kor(t,ox+a-2.2*sp,oy+s*sp*.5,z,h,r*.92,k)
    t.ob('mer18',pid+1);x0,x1=-a+sp*1.4,a-sp*2.1;w=T()   # kutsal oda
    w.kutu(ox+x0,ox+x1,oy-cb,oy-cb+.7,z,z+h).kutu(ox+x0,ox+x1,oy+cb-.7,oy+cb,z,z+h).kutu(ox+x0,ox+x0+.7,oy-cb+.7,oy+cb-.7,z,z+h);xk=x1-sp*.9
    w.kutu(ox+xk-.7,ox+xk,oy-cb+.7,oy-1.5,z,z+h).kutu(ox+xk-.7,ox+xk,oy+1.5,oy+cb-.7,z,z+h).kutu(ox+xk-.7,ox+xk,oy-1.5,oy+1.5,z+6.2,z+h);w.ob('kesme',pid+2)
    if ic:
        T().kutu(ox+x0+.7,ox+xk-.7,oy-cb+.7,oy+cb-.7,z,z+.06).ob('zemin',pid+3);q=ox+x0+3.0;T().kutu(q-1.5,q+1.5,oy-1.5,oy+1.5,z,z+1.5).kutu(q-1.7,q+1.7,oy-1.7,oy+1.7,z+1.5,z+1.75).ob('mer18',pid+4)
        figur(q,oy,z+1.75,6.4,'heykel',pid+5,pi/2,True,(.5,.9))
        t=T();[kapsul(t,(ox+x0+7.+e*3.,oy+s*2.6,z),(ox+x0+7.+e*3.,oy+s*2.6,z+1.7),.07,.05,8) for e in(0,1) for s in(-1,1)];[t.torna([(.05,z+1.7),(.35,z+1.95),(.30,z+1.95),(.02,z+1.8)],ox+x0+7.+e*3.,oy+s*2.6,14) for e in(0,1) for s in(-1,1)];t.ob('bronz',pid+4)
    t=T();e=.62;z=Z0+h;kiris(t,ox-a-e+.02,ox+a+e-.02,oy-b-e,oy-b+e,z);kiris(t,ox-a-e+.02,ox+a+e-.02,oy+b-e,oy+b+e,z);kiris(t,ox-a-e,ox-a+e,oy-b-e+.02,oy+b+e-.02,z+.012);kiris(t,ox+a-e,ox+a+e,oy-b-e+.02,oy+b+e-.02,z+.012);t.ob('mer18',pid+6)
    if friz:   # Medusa başları (uzaktan: küçük kabartma) ve konsollar
        t=T();q=T()
        for i in range(int(2*a/.93)+1):
            x=ox-a+i*.93
            for s in(-1,1):Y=oy+s*(b+e);kapsul(t,(x,Y-s*.05,z+HE*.58),(x,Y+s*.14,z+HE*.58),.30,.22,10);q.kutu(x+.36,x+.57,*sorted((Y,Y+s*.42)),z+HE*.70,z+HE*.84)
        for i in range(int(2*b/.93)+1):
            y=oy-b+i*.93
            for s in(-1,1):X=ox+s*(a+e);kapsul(t,(X-s*.05,y,z+HE*.58),(X+s*.14,y,z+HE*.58),.30,.22,10);q.kutu(*sorted((X,X+s*.42)),y+.36,y+.57,z+HE*.70,z+HE*.84)
        t.ob('mer2',pid+6,False);q.ob('mer2',pid+6)
    if cati:
        z+=HE+.02;hh=b*.46;t=T();cati2(t,ox-a-.05,ox+a+.05,oy-b-.62,oy+b+.62,z,hh,.62,.38);t.ob('kiremit',30 if pid==40 else pid+7);t=T()
        for s in(-1,1):
            X=ox+s*(a+.55);n=len(t.v);b2=b+1.1;xx=sorted((X-.35,X+.10*0+.02))
            for x in xx:t.v+=[(x,oy-b2,z),(x,oy+b2,z),(x,oy,z+hh+.12)]
            t.f+=[(n,n+1,n+2),(n+3,n+5,n+4)]
            for e2 in(-1,1):   # eğik korniş
                n=len(t.v);xq=sorted((X-.3,X+s*.62))
                for x in xq:t.v+=[(x,oy+e2*(b2+.1),z),(x,oy+e2*(b2+.1),z+.42),(x,oy,z+hh+.62),(x,oy,z+hh+.16)]
                t.f+=[(n,n+1,n+2,n+3),(n+4,n+7,n+6,n+5),(n+1,n+5,n+6,n+2),(n,n+3,n+7,n+4)]
            for yy,zz in((oy,z+hh+.55),(oy-b2,z+.3),(oy+b2,z+.3)):t.torna([(.16,zz),(.30,zz+.3),(.42,zz+.75),(.20,zz+1.15),(.02,zz+1.3)],X+s*.15,yy,10)
        t.ob('mer18',31 if pid==40 else pid+8)
kuy=lambda x,y:min(45-y+4*noise.noise(Vector((x*.05,1,2)))+2*noise.noise(Vector((x*.17,4,2))),41-x+(0 if y<34 else 3*noise.noise(Vector((3,y*.09,2)))))
kuy2=lambda x,y:kuy(x,y)
def zz(x,y):
    d=kuy(x,y)
    if d>0:return min(0,-1.2+d*.35)+(.12*noise.noise(Vector((x*.12,y*.12,1))) if d>5 else .35*noise.noise(Vector((x*.4,y*.4,1))))-.06
    return -1.2+d*.5
def dunya(eski):
    X=[-420+i*12 for i in range(26)]+[-108+i*2.4 for i in range(70)];Y=[-420+i*12 for i in range(27)]+[-96+i*2.4 for i in range(64)]
    v=[(x,y,zz(x,y)) for y in Y for x in X];nx=len(X);F=[(j*nx+i,j*nx+i+1,j*nx+nx+i+1,j*nx+nx+i) for j in range(len(Y)-1) for i in range(nx-1)]
    ob('ar',v,F,'kum18' if eski else 'yer18',6,False);ob('dz',[(-6000,-6000,-1.9),(9000,-6000,-1.9),(9000,9000,-1.9),(-6000,9000,-1.9)],[(0,1,2,3)],'su',8)
    r=random.Random(3);t=T();v=[];f=[]   # kıyı sığlığı ve köpük
    for k in range(-60,40):
        x=k*3.;n=len(v);y0=next((y for y in np.arange(30,64,.5) if kuy(x,y)<-1.6),None)
        if y0 is None or x>38:continue
        for i in range(2):v+=[(x+i*3.05,y0-1,-1.86),(x+i*3.05,y0+7+3*sin(k*.7),-1.86)]
        f.append((n,n+2,n+3,n+1))
        for _ in range(4):a,b=x+r.uniform(-1.5,1.5),y0+r.uniform(-4,1.5);s=r.uniform(.5,1.7);tirtik(t,a,a+s,b,b+s*.8,-2.6,-1.6+s*.55,r,.18)
    ob('sig',v,f,'su2',9);t.ob('tas2',10)
    v=[];f=[]
    for j,(R_,hh) in enumerate(((2600,120),(3600,300))):   # Toroslar kuzey/batıda
        n=len(v)
        for i in range(160):a=-.15+i*(-1.5)/159;q=max(0,noise.noise(Vector((i*.11,j*5.,7)))+.5)*hh;v+=[(R_*cos(a),R_*sin(a),-60),(R_*cos(a),R_*sin(a),q)]
        for i in range(159):b=n+2*i;f.append((b,b+2,b+3,b+1))
    ob('dag',v,f,'tepe',9)
def rihtim(eski):
    r=random.Random(4);t=T()
    for i in range(110):
        y=-262+i*2.7
        if y>34:break
        t.kutu(38.6,41.6,y,y+2.66,-4,.28+(0 if eski else .1*r.random()-.05))
        if i%5==0:t.kutu(40.7,41.3,y+.8,y+1.5,.2,1.0)
    t.ob('kesme',12);t=T()
    for i in range(60):tirtik(t,41+i*2.2,43.3+i*2.2,30+.0022*i*i*6,36+.0022*i*i*6+r.uniform(-1,1),-4,.5+r.uniform(-.3,.4),r,.15)
    t.ob('tas',13)
def gemi(x,y,a,pid,s=1.,mod=False):
    t=L()
    for j in range(11):u=j/10;q=1.75*sin(pi*min(1,.14+u*.86))**.6;z0=(abs(u-.5)*2)**3*(2.2 if not mod else .9);t.v+=[(-6+12*u,-q,1.+z0),(-6+12*u,-q*.7,-.1+z0*.5),(-6+12*u,0,-.7+z0*.6),(-6+12*u,q*.7,-.1+z0*.5),(-6+12*u,q,1.+z0)]
    for j in range(10):
        b=j*5
        for i in range(4):t.f.append((b+i,b+5+i,b+6+i,b+1+i))
        t.f.append((b,b+4,b+9,b+5))
    t.v=[(X*s,Y*s,Z*s) for X,Y,Z in t.v];k=L();ya=L()
    if mod:k.kutu(-2.4*s,1.4*s,-1.1*s,1.1*s,1.*s,2.6*s).kutu(-2.8*s,2.*s,-1.3*s,1.3*s,2.6*s,2.8*s);ya.kutu(-2.42*s,1.42*s,-1.12*s,1.12*s,1.7*s,2.3*s);kapsul(k,(2.5*s,0,s),(2.5*s,0,8*s),.10*s,.05*s,7)
    else:
        kapsul(k,(0,0,.6*s),(0,0,9.5*s),.16*s,.10*s,8);kapsul(k,(0,-3.6*s,8.4*s),(0,3.6*s,8.4*s),.09*s,.09*s,7);n=len(ya.v)
        for i in range(7):
            for j in range(7):u,w=i/6,j/6;ya.v.append((s*(.25+1.1*sin(pi*(1-w))*(.6+.4*sin(pi*u))),s*(-3.4+6.8*u),s*(8.3-5.6*w)))
        ya.f+=[(n+i*7+j,n+(i+1)*7+j,n+(i+1)*7+j+1,n+i*7+j+1) for i in range(6) for j in range(6)]
    t.tasi(x,y,-1.9,a).ob('beyaz' if mod else 'ahsap',pid);k.tasi(x,y,-1.9,a).ob('beyaz' if mod else 'ahsap',pid);ya.tasi(x,y,-1.9,a).ob('koyu' if mod else ('yelken','k2')[pid//2%2],pid+1,mod)
def palmiye(P,r):
    t=T();g=T()
    for x,y,h in P:
        z=zz(x,y);b=r.uniform(-.8,.8);kapsul(g,(x,y,z-.3),(x+b*.4,y,z+h*.5),.26,.20,8);kapsul(g,(x+b*.4,y,z+h*.5),(x+b,y,z+h),.20,.17,8)
        for i in range(15):
            a=i*2.4;k=.25+.75*(i%5)/4;Q=[]
            for q in range(6):u=q/5;Q.append((x+b+cos(a)*3.1*u*(.6+.4*k),y+sin(a)*3.1*u*(.6+.4*k),z+h+1.5*(1-k)*u*2-2.6*k*u*u+.2))
            for p,q in zip(Q,Q[1:]):
                n=len(t.v);w=.34 if p is not Q[0] else .15;w2=.34 if q is not Q[-1] else .03;s,c=sin(a),cos(a);t.v+=[(p[0]-s*w,p[1]+c*w,p[2]-.12),(p[0],p[1],p[2]+.06),(p[0]+s*w,p[1]-c*w,p[2]-.12),(q[0]-s*w2,q[1]+c*w2,q[2]-.12),(q[0],q[1],q[2]+.06),(q[0]+s*w2,q[1]-c*w2,q[2]-.12)];t.f+=[(n,n+3,n+4,n+1),(n+1,n+4,n+5,n+2)]
    t.ob('palm',7);g.ob('ahsap',36)
def doseme(r,x0,x1,y0,y1,eksik=0,m='yer',z=0.):
    t=T();y=y0
    while y<y1:
        g=r.uniform(1.1,1.6);x=x0+r.random()*.3
        while x<x1:
            w=r.uniform(1.3,2.3)
            if r.random()>=eksik:t.kutu(x+.03,min(x1,x+w-.03),y+.03,y+g-.03,z-.5,z+.05+.03*r.random())
            x+=w
        y+=g
    t.ob(m,1)
def besli(r,det=0,pid=40):   # bugün: ön yüzde yan yana beş sütun, kirişi ve alınlık parçası
    t=T();ys=[-B+j*2.8 for j in range(5)]
    for y in ys:kor(t,A,y,Z0,H,R,20,det)
    t.ob('mer18',pid+1);t=T();e=.62;kiris(t,A-e,A+e,-B-e,ys[-1]+.75,ZE);t.ob('mer18',pid+6);t=T();q=T()
    for i in range(13):
        y=-B+i*.93
        if y>ys[-1]+.3:break
        for s in(-1,1):X=A+s*e;kapsul(t,(X-s*.05,y,ZE+HE*.58),(X+s*.14,y,ZE+HE*.58),.30,.22,12);q.kutu(*sorted((X,X+s*.42)),y+.36,y+.57,ZE+HE*.70,ZE+HE*.84)
    t.ob('mer2',pid+6,False);q.ob('mer2',pid+6);t=T();z=ZC   # alınlık: sol köşeden yükselen kırık parça
    Y=[-B-1.1,-5.6,-3.9,-2.2,-.9];T_=lambda y:z+(y+B+1.1)*.43
    for i,(a,b) in enumerate(zip(Y,Y[1:])):
        n=len(t.v)
        for x in(A-.45,A+.45):t.v+=[(x,a+.02,z),(x,b-.02,z),(x,b-.02,T_(b)-.0),(x,a+.02,T_(a)+.0)]
        t.f+=[(n,n+1,n+2,n+3),(n+4,n+7,n+6,n+5),(n+1,n+5,n+6,n+2),(n+3,n+2,n+6,n+7),(n,n+3,n+7,n+4)]
        if i<3:
            n=len(t.v)
            for x in(A-.75,A+.95):t.v+=[(x,a,T_(a)-.05),(x,b-.03,T_(b)-.05),(x,b-.03,T_(b)+.42),(x,a,T_(a)+.42)]
            t.f+=[(n,n+1,n+2,n+3),(n+4,n+7,n+6,n+5),(n+1,n+5,n+6,n+2),(n+3,n+2,n+6,n+7),(n,n+3,n+7,n+4),(n,n+4,n+5,n+1)]
    t.ob('mer18',pid+7)
def temel(r,ox,oy,a,b,pid,bos=.18):   # dağınık basamak kalıntısı
    t=T()
    for i in range(4):
        d=.75+.34*(3-i)
        for x0,y0,x1,y1 in((-a-d,-b-d,a+d,-b-d),(-a-d,b+d-.9,a+d,b+d-.9),(-a-d,-b-d,-a-d,b+d),(a+d-.9,-b-d,a+d-.9,b+d)):
            Lg=max(x1-x0,y1-y0);u=0
            while u<Lg:
                w=min(r.uniform(.9,1.7),Lg-u);on=pid==40 and x0>0
                if r.random()>(0 if on else bos*(.4+i*.9)):
                    (tirtik(t,ox+x0+u,ox+x0+u+w-.04,oy+y0,oy+y0+.9,i*.3-(.4 if i==0 else 0),(i+1)*.3,r,.03) if y0==y1 else tirtik(t,ox+x0,ox+x0+.9,oy+y0+u,oy+y0+u+w-.04,i*.3-(.4 if i==0 else 0),(i+1)*.3-.002,r,.03))
                u+=w
    t.ob('mer2',pid);ob('dolgu',[(ox-a,oy-b,.55),(ox+a,oy-b,.55),(ox+a,oy+b,.55),(ox-a,oy+b,.55)],[(0,1,2,3)],'yer18',6)
def tambur(t,r,x,y,z,s=.5):   # devrik sütun parçası
    a=r.random()*6.3;h=r.uniform(.9,2.6);kapsul(t,(x,y,z+s),(x+h*cos(a),y+h*sin(a),z+s),s,s*.95,16)
def evler(r,eski):
    E=[]
    for i in range(-22,4):
        for j in range(24):
            x=6+i*15+r.uniform(-1.5,1.5);y=-44-j*15+r.uniform(-1.5,1.5)
            if x>33 or x<-300 or(i>=-2 and i<0 and j>=0 and eski):continue
            if not eski and r.random()<.12:continue
            E.append((x,y));q=len(E);p=100+3*(q%30);z=zz(x,y)+.05
            if eski and q%3==0:avlulu(x,y,z,13,12,r.uniform(4,5.2),r.choice((0,pi/2)),p,('siva','duvar')[q%2])
            else:ev(x,y,z,r.uniform(8.5,11.5),r.uniform(7,8.5),r.uniform(4.2,7),r.choice((0,pi/2)),p,(('siva','siva2','duvar') if eski else ('beyaz','krem','siva'))[q%3],j<4)
    return E
def cadde(r):   # tapınaklara gelen sütunlu cadde
    stoa(-19,-240,-19,-34,5,4.6,190,1);stoa(-33,-34,-33,-240,5,4.6,193,1)
def bazilika(r,yik):   # tapınakların doğusunda güney bazilikası
    w=T();x0,x1,y0,y1=-70,-30,-8,30
    if yik:
        for q in((x0,y0,x1,y0),(x0,y1,x1,y1),(x0,y0,x0,y1),(x1,y0,x1,y1),(x0,y0+10,x1,y0+10),(x0,y1-10,x1,y1-10)):bb.yirtik(w,*q,6.5,1.1,lambda a,b:0)
        w.ob('tas',60)
    else:
        x9=x1-.03;w.duvar(x0,x9,0,7,[(x0+3+i*4.6,x0+5+i*4.6,2.8,5.6) for i in range(8)],y0,y0+.9).duvar(x0,x9,0,7,[],y1-.9,y1).duvar(x0,x9,7,12,[(x0+3+i*4.6,x0+5+i*4.6,8.4,10.8) for i in range(8)],y0+10,y0+10.9).duvar(x0,x9,7,12,[],y1-10.9,y1-10)
        w.duvar(y0+.03,y1-.03,0,7,[(y0+3.5,y0+6.5,0,4.2),(16.5-6,16.5-2.5,0,4.8),(y1-6.5,y1-3.5,0,4.2)],x1-.9,x1,'y').duvar(y0+10.03,y1-10.03,7,12,[(y0+13.2+i*4.4,y0+15.4+i*4.4,8.2,10.9) for i in range(3)],x1-.9,x1,'y').kutu(x0,x0+.9,y0,y1,0,12)
        n=len(w.v);c=(y0+y1)/2;w.v+=[(x,y,z) for x in(x1-.9,x1) for y,z in((y0+10,12),(y1-10,12),(c,16.4))];w.f+=[(n,n+1,n+2),(n+3,n+5,n+4),(n,n+2,n+5,n+3),(n+1,n+4,n+5,n+2)];w.ob('kesme',60);t=T();cati2(t,x0,x1,y0+10,y1-10,12,4.4,.7,.5);t.ob('kiremit',61);t=T();n=len(t.v)
        for ya,yb in((y0-.6,y0+10),(y1+.6,y1-10)):egim(t,(x0-.5,ya,x1+.5,ya),(x0-.5,yb,x1+.5,yb),7.1,9.6,50)
        t.ob('kiremit',62);T().kutu(x1-.02,x1+.06,c-.18,c+.18,13,15.2).kutu(x1-.02,x1+.06,c-.8,c+.8,14.2,14.5).ob('yazi',60)
YS_=lambda u:((178-122*u,-196+128*u,118-78*u),(-6+6*u,-6+16*u,-2+4*u),31+3*u)
G=dict(gunes=(.42,-.66,.62),guc=4.2,gg=.85)
def kisi(x,y,z,g,i,kol=None):insan(x,y,z,g,('krem','k2','mavi','k4','mor','yesil','k1')[i%7],90+i%6,kol or (((.5,.15),(.1,-.5)),((.1,-.5),(.1,-.5)),((.55,.3),(.55,.3)))[i%3],1.60+.03*(i%5),0,.09,.95)
def sunakt():   # ön meydandaki sunak
    t=T();t.kutu(22.2,26.8,-3.4,3.4,0,.3).kutu(22.7,26.3,-2.9,2.9,.3,.6).kutu(23.2,25.8,-2.4,2.4,.6,1.75).kutu(23.0,26.0,-2.6,2.6,1.75,1.95);t.ob('mer18',52);t=T();r=random.Random(2)
    for i in range(16):a=r.random()*6.3;kapsul(t,(24.5+.6*cos(a),.9*sin(a),1.98),(24.5-.5*cos(a+.5),-.7*sin(a),2.2+.2*r.random()),.07,.06,6)
    t.ob('ahsap',53);t=T();[t.torna([(.20,2.0),(.24,2.2),(.10,2.6),(.01,2.95)],24.5+.35*cos(q*2.1),.5*sin(q*2.1),8) for q in range(4)];t.ob('kor',53)
if ad in('VS','GS','US'):
    eski=ad=='US';p,h,f=YS_(0 if ad=='VS' else 1);kam(p,h,f,20000);r=random.Random(18);dunya(eski);rihtim(eski)
    if eski:
        doseme(r,-22,38.4,-16,40);cadde(r);evler(r,True);tapinak(0,0,A,B,11,6,H,R,40);tapinak(*OA,16.0,8.2,12,6,9.6,.56,70);sunakt()
        T().kutu(23.4,26.0,24,29,0,1.7).ob('mer18',54);doseme(r,27,38.4,-120,-16.2)
        for i in range(16):   # rıhtımda tezgâhlar, küpler
            y=-19-i*5.2;x=29.4;t=T();[t.kutu(x+a*1.5-.06,x+a*1.5+.06,y+b*1.4-.06,y+b*1.4+.06,0,2.4) for a in(-1,1) for b in(-1,1)];t.kutu(x-1.2,x+.8,y-1.3,y+1.3,0,.9).ob('ahsap',150+i);ob('te',[(x-1.8,y-1.7,2.9),(x+1.9,y-1.7,2.2),(x+1.9,y+1.7,2.2),(x-1.8,y+1.7,2.9)],[(0,1,2,3)],('k2','krem','k4','mavi')[i%4],150+i)
            t=T();[t.torna([(.08,0),(.26,.3),(.30,.62),(.14,.86),(.17,.95)],34.6+r.uniform(-1,3),y+r.uniform(-2,2),10) for _ in range(5)];t.ob('siva2',170+i%6);kisi(x+3.+r.random(),y+r.uniform(-1,1),.08,r.random()*6.3,i)
        for i,(x,y) in enumerate(((16,-29),(1,-28),(-15,-29),(17,-43.5),(3,-43))):ev(x,y,0,10,8,(5.2,6.6,5.8,6.4,5)[i],(0,pi/2,0,0,pi/2)[i],180+3*i,('siva','duvar','siva2')[i%3],True)
        agac([(9,-30,0,4),(8.5,-25,0,3.4),(-7,-27,0,4),(23.4,-34,0,3.6),(24,-26,0,3.2),(10,-38,0,3.8)])
        for i,(x,y,a) in enumerate(((49,-20,1.5),(53,-44,1.3),(62,-10,.4),(47,-70,1.6),(75,-36,2.),(90,10,.3),(58,14,.2),(48,4,1.6),(96,-60,1.),(120,40,.2),(30,95,.1),(-40,120,.3),(64,-92,1.2))):gemi(x,y,a,200+2*i,1.15)
        for i in range(150):
            if i%3:x,y=r.uniform(18,37),r.uniform(-15,36)
            else:x,y=r.uniform(-32,-20) if i%2 else r.uniform(-14,36),r.uniform(-120,-34) if i%2 else r.uniform(-15,-10.5)
            if 21.5<x<27.5 and (abs(y)<4.5 or 23<y<30):continue
            kisi(x,y,.08,r.random()*6.3,i)
        P=[(r.uniform(-300,34),r.uniform(-330,-36)) for _ in range(260)];agac([(x,y,zz(x,y),r.uniform(3,6)) for x,y in P if x<-36 or r.random()<.3]);palmiye([(r.uniform(-60,34),r.uniform(-120,-32),r.uniform(6,9)) for _ in range(26)]+[(-24-r.random()*20,34+r.random()*5,7) for _ in range(5)],r)
    else:
        temel(r,0,0,A,B,40);besli(r);temel(r,*OA,16.0,8.2,70,.10);t=T();ys=[-8.2+j*3.28 for j in range(6)]   # Athena: bugün ayakta 20 sütun
        S20=[(16.0,y) for y in ys]+[(16.0-i*32/11,s*8.2) for s in(-1,1) for i in range(1,8)];[kor(t,OA[0]+x,OA[1]+y,Z0,9.6,.56,18) for x,y in S20[:20]];t.ob('mer18',71)
        bazilika(r,True);t=T();q=T()
        for _ in range(70):
            x,y=r.uniform(-28,34),r.uniform(-18,40)
            if abs(x)<16.5 and(abs(y)<9.5 or abs(y-26.5)<11) and r.random()<.55:continue
            z=.6 if abs(x)<14 and(abs(y)<7 or abs(y-26.5)<8) else 0
            tambur(t,r,x,y,z,r.uniform(.4,.55)) if r.random()<.45 else tirtik(q,x,x+r.uniform(.8,2.4),y,y+r.uniform(.6,1.1),z-.3,z+r.uniform(.5,1.1),r,.05)
        t.ob('mer18',58,False);q.ob('mer2',59);evler(r,False)
        for i,(x,y,a) in enumerate(((46,-22,1.5),(46,-32,1.5),(46,-43,1.6),(46,-55,1.5),(57,-28,1.4),(70,-8,.5),(88,-48,1.),(47,-72,1.6),(110,30,.2),(-20,110,.2))):gemi(x,y,a,200+2*i,.8 if i<4 else 1.,True)
        doseme(r,30,38.4,-120,-16)
        for i in range(9):y=-19-i*6.;x=27+r.uniform(-1,1);T().kutu(x-.04,x+.04,y-.04,y+.04,0,2.5).kutu(x-.6,x+.6,y-.6,y+.6,.68,.75).ob('beyaz',150+i);t=T();t.torna([(1.9,2.25),(.9,2.65),(.05,2.9)],x,y,8);t.ob(('kopuk','k2','kopuk','mavi')[i%4],150+i);bb.turist(x+1.1,y+.4,.02,i,1.2)
        for i,(x,y) in enumerate(((14,-31),(-3,-30),(-18,-31))):ev(x,y,0,10,8,(4.6,6.4,5.4)[i],(0,pi/2,0)[i],180+3*i,('beyaz','krem','beyaz')[i],True)
        agac([(6,-31,0,4),(5,-26,0,3.4),(-10.5,-28,0,4),(21.5,-34,0,3.6),(21,-25,0,3.2),(12,-24,0,2.6),(-26,-27,0,4)])
        for i in range(56):
            x,y=(r.uniform(16.8,37),r.uniform(-16,36)) if i%3 else (r.uniform(-14,36),r.uniform(-16,-10.5))
            bb.turist(x,y,.03,i,r.random()*6.3)
        palmiye([(r.uniform(-90,35),r.uniform(-150,-30),r.uniform(6,10)) for _ in range(60)]+[(36.5,-40+i*9,8) for i in range(4)],r)
        agac([(x,y,zz(x,y),r.uniform(3,6)) for x,y in((r.uniform(-300,34),r.uniform(-330,-33)) for _ in range(330))]+[(r.uniform(-100,-74),r.uniform(-20,38),0,r.uniform(3,5)) for _ in range(14)])
        otlar([(x,y,zz(x,y) if not abs(x)<14 else .5) for x,y in((r.uniform(-30,36),r.uniform(-30,41)) for _ in range(1500))],r,.4)
    bitir(dict(mer=(0,0,0),bes=(A,-1.4,7),bes2=(A,-1.4,13),apo=(0,0,14),cati=(4,-5,14.5),ath=(4,24,16),athB=(15,22,9),liman=(50,-22,0),deniz=(20,75,-1.9),on=(14,-7,5),sunak=(24.5,0,2)),**G,YOL=YS_ if ad=='VS' and len(sys.argv)>4 else None)
elif ad=='BS':   # beş sütun, arkada deniz: doğudan batıya bakış
    kam((-9.5,-12.5,6.2),(A,-.9,5.6),32,20000);r=random.Random(28);dunya(False);rihtim(False);temel(r,0,0,A,B,40);besli(r,1);t=T();q=T()
    for x,y in((2,-4.2),(5,3.6),(-1,2.6),(8,5.0),(3.2,-.6),(9.4,-3.6)):tambur(t,r,x,y,.55,.45)
    for x,y in((6.2,1.2),(.4,-2.8),(8.4,2.6),(4.4,5.4),(-2.5,-5.)):tirtik(q,x,x+r.uniform(.9,1.7),y,y+.8,.4,1.05+.3*r.random(),r,.05)
    t.ob('mer18',58,False);q.ob('mer2',59)
    for i,(x,y,a) in enumerate(((75,-14,1.2),(95,6,.6),(130,-30,1.),(170,20,.3))):gemi(x,y,a,200+2*i,1.1,True)
    for i,(x,y,g) in enumerate(((19.4,-4.4,2.),(20.4,-3.6,-.9),(22,2.2,.4),(24.5,4.,1.7),(10.5,6.2,-2.),(18.5,6.,1.))):bb.turist(x,y,.02 if x>17 else .55,i,g)
    otlar([(r.uniform(-9,30),r.uniform(-16,16),.52 if False else 0) for _ in range(300)]+[(r.uniform(-9,12.5),r.uniform(-6.4,6.4),.55) for _ in range(420)],r,.32);palmiye([(33,12,8),(35.5,-12,9),(34,17.5,7)],r)
    bitir(dict(orta=(A,-1.4,6),ust=(A,-3.,12.2),bas=(A,-1.4,9.4),alin=(A,-3.4,12.4)),gunes=(-.42,-.66,.62),guc=4.2,gg=.85)
elif ad in('TS','TR','CT','CE','CS'):
    kam((34,-33,50),(1.5,.5,4.2),50,20000);r=random.Random(38);dunya(True);rihtim(True);doseme(r,-29 if ad[0]=='C' else -52,38.4,-46,40)
    if ad[0]=='C':S.camera.location=(33,-60,42);S.camera.data.lens=44;S.camera.rotation_euler=(mu.Vector((-19,3,1))-S.camera.location).to_track_quat('-Z','Y').to_euler()
    if ad in('CE','CS'):bazilika(r,False)
    if ad!='CS':
        tapinak(0,0,A,B,11,6,H,R,40,ad in('TS','CT','CE'),True,28);tapinak(*OA,16.0,8.2,12,6,9.6,.56,70);sunakt()
        H_=[(19.4,-5,1.6),(19.6,5,1.4),(28.4,-1,-1.6),(28.8,1.6,-1.5),(28.2,-3.4,-1.4),(24,-5.2,.0),(25.4,-5.4,.2),(20.6,1.5,1.5),(10,-13,.6),(3,-12.4,1.2),(4.2,-12.8,-1.4),(-8,-13.6,1.5),(18,-14,.8),(26,-12,.3),(27.4,-12.2,-.5)]
        for i,(x,y,g) in enumerate(H_):kisi(x,y,.08,g,i)
    else:   # avlu, kilise, sökülen tapınak
        t=T();q=T()
        stoa(-28,-13,17,-13,4.5,4.2,64,1);stoa(17.6,-13,17.6,36,4.5,4.2,67,1);T().kutu(17.7,22.4,-17.8,-13.1,0,6.4).ob('kesme',70);t0=L();cati2(t0,17.7,22.4,-17.8,-13.1,6.4,1.7,.6,.4);t0.ob('kiremit',71)
        for x,y in((A,-B),(A,-B+2.8),(A-2.8,-B)):kor(t,x,y,0,2.4 if x<A else 3.2,R,20)
        for _ in range(26):tambur(t,r,r.uniform(-15,13),r.uniform(-7.5,8),.05,r.uniform(.42,.55))
        for _ in range(40):x,y=r.uniform(-16,13),r.uniform(-8,9);tirtik(q,x,x+r.uniform(.8,2.6),y,y+r.uniform(.6,1.1),-.2,r.uniform(.4,1.2),r,.06)
        t.ob('mer18',58,False);q.ob('mer2',59)
        for i,(x,y,g) in enumerate(((-20,-4,1.6),(-22,4,1.6),(-23.5,10,1.4),(-25,12,1.7),(-18,14,1.5),(6,-10,1),(-6,11,.4),(-2,12,-2),(-26,-9,1.5))):kisi(x,y,.08,g,i)
    bitir(dict(cati=(2,-4,15),on=(A+.6,0,8.),yan=(0,-B-.6,6.),oda=(-1.5,2.7,1.3),heykel=(-7.1,0,6.5),sunak=(24.5,0,2.),kilise=(-30,11,13),tas=(-1,-3,1),f0=(A+.75,-B-.7,1.2),f1=(A+.75,B+.7,1.2),y0=(-A-.75,-B-.75,1.2),y1=(A+.75,-B-.75,1.2),mer=(0,0,0)),**G)
elif ad=='AS':   # ön meydan: sunak ve bayram alayı
    kam((38.5,-15.8,3.1),(16.5,-2.2,5.0),33,20000);r=random.Random(48);dunya(True);doseme(r,-22,38.4,-22,40);tapinak(0,0,A,B,11,6,H,R,40,True,True,28);tapinak(*OA,16.0,8.2,12,6,9.6,.56,70);sunakt()
    y=-9.4;i=0
    for k in range(9):   # iki sıra alay, sunağa yürür
        for s in(0,1):x=33.4-k*1.35+s*.4;y=-9.2+k*.62+s*1.25;kisi(x,y,.08,-pi/2-.42+pi*0,i,((.62,.34),(.62,.34)) if i%2==0 else ((.5,.75),(.1,-.5)));i+=1
    d=T();g=T()   # ellerde defne dalı ve sepet
    for k in range(9):
        for s in(0,1):
            x=33.4-k*1.35+s*.4-.62;y=-9.2+k*.62+s*1.25+.26
            if (2*k+s)%2:
                kapsul(d,(x+.1,y,1.55),(x-.05,y,2.45),.018,.012,6);[kapsul(g,(x-.02,y,1.8+q*.09),(x-.02+.16*cos(q*2.2),y+.16*sin(q*2.2),1.92+q*.09),.04,.015,6) for q in range(8)]
            else:d.torna([(.12,1.36),(.19,1.52),(.20,1.56),(.16,1.54),(.10,1.44)],x+.05,y,14);g.torna([(.15,1.52),(.12,1.62),(.02,1.68)],x+.05,y,10)
    d.ob('ahsap',98);g.ob('yesil',98,False);insan(26.9,-1.2,.35,-pi/2,'beyaz',95,((.7,.3),(.6,.5)),1.74,0,.03,1.0);insan(22.6,3.6,.08,.2,'mor',94,((.1,-.5),(.5,.1)),1.66,0,.03,1.0);insan(21.4,-3.4,.08,1.3,'k4',93,((.5,.1),(.1,-.5)),1.7,0,.03,1.0)
    for i,(x,y,a) in enumerate(((49,34,.4),)):gemi(x,y,a,200,1.1)
    bitir(dict(alay=(27.2,-6.2,1.7),sunak=(24.5,0,2.5),k0=(A,-B,Z0),k1=(A,-B,Z0+H),kose=(A+.5,-B,ZE+.8),alin=(A+.8,0,ZC+1.4),ath=(15.5,20,9)),**G)
elif ad=='MS':   # Medusa frizi yakın
    kam((-1.3,-B-6.4,9.3),(.12,-B-.4,ZE+.72),56,20000);r=random.Random(58);t=T();e=.62
    for i in range(-3,5):kor(t,i*2.8-1.4,-B,Z0,H,R,24,1)
    t.ob('mer18',41);y=-B-e;t=T();h=HE;z=ZE
    for i in range(-4,6):   # arşitrav taşları
        a=i*2.8-1.4;t.profil([(y+2*e,z),(y,z),(y,z+h*.13),(y-.04,z+h*.14),(y-.04,z+h*.27),(y-.08,z+h*.28),(y-.08,z+h*.345),(y-.17,z+h*.40),(y+2*e,z+h*.40)],a+.008,a+2.8-.008)
    t.kutu(-14,16,y,y+2*e,z+h*.40,z+h*.80);t.profil([(y+e,z+h*.80),(y-.14,z+h*.80),(y-.18,z+h*.84),(y-.52,z+h*.85),(y-.54,z+h*.93),(y-.60,z+h*.94),(y-.70,z+h*1.03),(y+e,z+h*1.03)],-14,16);t.ob('mer18',46)
    t=T();[t.torna([(.05,0),(.055,.03),(.03,.055),(.004,.06)],0,0,8) for _ in(0,)];t.v=[];t.f=[]
    for i in range(160):   # inci dizisi
        x=-9+i*.11;n=len(t.v);t.torna([(.004,-.045),(.032,-.032),(.045,0),(.032,.032),(.004,.045)],0,0,8);t.v[n:]=[(x+a,y-.11+b,z+h*.365+c) for a,b,c in t.v[n:]]
    t.ob('mer2',46,False)
    def konsol(x):   # sarmal konsol
        t=T();Q=[(y,z+h*.795)]+[(y-.44-.10*cos(a),z+h*.70+.10*sin(a)+.02) for a in np.linspace(pi/2,-pi*.9,14)]+[(y-.22,z+h*.63),(y-.12,z+h*.47),(y,z+h*.42)];t.profil(Q,x-.11,x+.11);t.ob('mer18',47)
        t=T();yaprak(t,x,y-.05,z+h*.42,-pi/2,.42,.10,.32);t.ob('mer2',47,False)
    Gs=lambda u,q:math.exp(-(u/q)**2)
    def medusa(x,i):
        s=.285;cz=z+h*.585;J=lambda a,b,c:(x+a*s,y+.06-b*s,cz+c*s)
        def yz(th,ph,X,Z):   # yüz: X yana, Z yukarı
            r0=1.0/math.sqrt((X/.92)**2+(Z/1.10)**2+cos(ph)**2/1.0+1e-6);r0=min(r0,1.2);on=max(0,cos(ph))**.5 if ph<1.57 else 0;r1=r0
            r1+=on*(.21*Gs(X,.11+.05*(Z<0))*Gs(Z+.10,.20)+.10*Gs(X,.10)*Gs(Z-.14,.18)-.02*Gs(X,.5)*Gs(Z-.02,.1))
            for q in(-1,1):r1+=on*(-.15*Gs(X-q*.34,.19)*Gs(Z-.13,.11)+.09*Gs(X-q*.33,.24)*Gs(Z-.32-.05*q*X,.075)+.075*Gs(X-q*.44,.20)*Gs(Z+.20,.18)+.03*Gs(X-q*.13,.07)*Gs(Z+.19,.06)-.05*Gs(X-q*.32,.10)*Gs(Z+.42,.10))
            r1+=on*(.085*Gs(X,.21)*Gs(Z+.40,.05)-.13*Gs(X,.24)*Gs(Z+.475,.035)+.09*Gs(X,.17)*Gs(Z+.56,.06)-.05*Gs(X,.2)*Gs(Z+.66,.05)+.13*Gs(X,.22)*Gs(Z+.82,.14));return r1
        g=T();NA,NB=150,110
        for j in range(NB+1):
            ph=.001+(pi*.62)*j/NB
            for k in range(NA):th=2*pi*k/NA;X,Z=sin(ph)*cos(th),sin(ph)*sin(th);q=yz(th,ph,X*1.,Z*1.);g.v.append(J(q*X,q*cos(ph)*.85,q*Z))
        g.f=[(j*NA+k,j*NA+(k+1)%NA,(j+1)*NA+(k+1)%NA,(j+1)*NA+k) for j in range(NB) for k in range(NA)];g.ob('heykel',48,False)
        t=T();w=T()
        for q in(-1,1):kapsul(w,J(q*.33,.80,.12),J(q*.33,.86,.12),.115*s,.105*s,14);kapsul(t,J(q*.33,.965,.115),J(q*.33,.985,.115),.045*s,.04*s,10)
        w.ob('heykel',48,False);t.ob('yazi',48,False);t=T();rr_=random.Random(70+i)
        for ring,(n,rd,lw) in enumerate(((15,.98,.115),(17,1.20,.125))):   # yılan saçlar
            for k in range(n):
                a=-pi*.30+(pi*1.60)*(k+.5*ring*.6)/(n-1);yon=1 if cos(a)>0 else -1;fz=rr_.random()*6;P=[]
                for q in range(11):u=q/10;R0=rd*(.80+.42*u);an=a+.17*sin(u*6.5+fz)*(.4+u)-yon*.10*u;P.append(J(R0*cos(an),.62-.34*ring*.8+.16*sin(u*5+fz)*(1-.4*u)+.10*(1-u),R0*1.06*sin(an)+.04))
                tel(t,P,lw*s,lw*s*.62,8);d=mu.Vector(P[-1])-mu.Vector(P[-2]);d.normalize();e_=mu.Vector(P[-1]);kapsul(t,tuple(e_-d*.02),tuple(e_+d*.055),lw*s*1.05,lw*s*.6,9)
        for q in(-1,1):tel(t,[J(q*.62,.45,-.55),J(q*.42,.62,-.86),J(q*.10,.70,-1.04),J(-q*.16,.72,-.98)],.10*s,.055*s,8)   # çenede düğümlenen iki yılan
        t.ob('mer2',49,False)
    for i in range(-5,7):
        x=i*1.12-.35;konsol(x+.56)
        if -4<i<5:medusa(x,i)
    ob('gk',[(-14,y-.9,z+h*1.03),(16,y-.9,z+h*1.03),(16,y+4,z+h*2.1),(-14,y+4,z+h*2.1)],[(0,1,2,3)],'kiremit',30)
    bitir(dict(m0=(.77*0-.35,y-.3,z+h*.585),m1=(.77,y-.3,z+h*.585),mb=(-1.47,y-.3,z+h*.585),kon=(.21,y-.4,z+h*.66),bas=(-1.4,y-.5,ZE-.5)),gunes=(-.60,-.72,.34),guc=4.4,gg=.7)
