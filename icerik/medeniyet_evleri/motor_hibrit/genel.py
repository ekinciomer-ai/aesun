"""Efes genel görünümü: -y doğu, +x kuzey. Kütüphane meydanın batısında, kapı kuzeyinde, arkasında ticaret agorası; solda yamaç evler."""
from model import *
from mathutils import noise,Vector,Matrix
M['deniz']=mat('deniz',(.16,.42,.55),.35,o=.05);M['sokak']=mat('sokak',(.72,.60,.42),.95,o=.12);M['ova']=mat('ova',(.52,.50,.26),.95,o=.05);M['siva']=mat('siva',(.86,.74,.56),o=.3);M['siva2']=mat('siva2',(.78,.56,.40),o=.3);M['yelken']=mat('yelken',(.93,.87,.74))
rr=random.Random(11)
xs=lambda y:-.42*max(0,-y-30)
def zemin_z(x,y):
    e=max(0,-y-30)*.085; g=max(0,-(x-xs(y))-13); s=(g*.30+.0011*g*g) if g<210 else 111+ (g-210)*.35
    n=noise.noise(Vector((x*.018,y*.018,2)))
    return e+s*(1+.35*n)+(0 if g<=0 else 0)
class L(T):   # yerel eksende kurup dünyaya taşıma
    def tasi(s,x,y,z,a,n0=0):
        c,q=cos(a),sin(a);s.v[n0:]=[(x+X*c-Y*q,y+X*q+Y*c,z+Z) for X,Y,Z in s.v[n0:]];return s
def cati2(t,x0,x1,y0,y1,z,h,ad=.9,c=.5):   # x boyunca mahya
    m=(y0+y1)/2;k=len(t.v);t.v+=[(x0-c,y0-c,z),(x1+c,y0-c,z),(x1+c,y1+c,z),(x0-c,y1+c,z),(x0-c,m,z+h),(x1+c,m,z+h)];t.f+=[(k,k+1,k+5,k+4),(k+3,k+4,k+5,k+2),(k,k+4,k+3),(k+1,k+2,k+5),(k,k+3,k+2,k+1)]
    n=int((x1-x0+2*c)/ad)
    for i in range(n+1):
        q=x0-c+i*(x1-x0+2*c)/max(1,n);r=.11
        for ya in(y0-c,y1+c):k=len(t.v);t.v+=[(q-r,ya,z+.02),(q,ya,z+.16),(q+r,ya,z+.02),(q-r,m,z+h+.02),(q,m,z+h+.16),(q+r,m,z+h+.02)];t.f+=[(k,k+1,k+4,k+3),(k+1,k+2,k+5,k+4)]
def egim(t,p,q,z0,z1,n):   # tek yönlü kiremit şerit: p,q dış kenar; p2,q2 iç kenar
    (ax,ay,bx,by),(cx,cy,dx,dy)=p,q;k=len(t.v);t.v+=[(ax,ay,z0),(bx,by,z0),(dx,dy,z1),(cx,cy,z1)];t.f.append((k,k+1,k+2,k+3))
    for i in range(n+1):
        u=i/n;w=.09/max(.1,math.hypot(bx-ax,by-ay));k=len(t.v)
        for v,h in((u-w,.02),(u,.15),(u+w,.02)):t.v.append((ax+(bx-ax)*v,ay+(by-ay)*v,z0+h))
        for v,h in((u-w,.02),(u,.15),(u+w,.02)):t.v.append((cx+(dx-cx)*v,cy+(dy-cy)*v,z1+h))
        t.f+=[(k,k+1,k+4,k+3),(k+1,k+2,k+5,k+4)]
def ince(t,x,y,z,h,r=.28,k=9):t.torna([(r*1.35,z),(r*1.35,z+.25),(r,z+.3),(r*.86,z+h-.5),(r*1.35,z+h-.15),(r*1.4,z+h)],x,y,k)
def ev(x,y,z,w,d,h,a,pid,sv,yakin=False):
    t=L();t.duvar(-w/2,w/2,0,h,[(-w/2+1.0+i*2.2,-w/2+1.8+i*2.2,h-2.2,h-1.0) for i in range(int((w-1)/2.2))]+[(-w/2+1.3,-w/2+2.4,0,2.3)],-d/2,-d/2+.3).kutu(-w/2,w/2,-d/2+.45,d/2,-6,h)
    if yakin:   # yan/arka pencereler, kuşak, balkon, alçak ek kanat
        for s2 in(-1,1):
            for q in range(int((d-1)/2.3)):
                b=-d/2+1.2+q*2.3;X=s2*w/2;t.kutu(min(X,X+s2*.10),max(X,X+s2*.10),b-.12,b+1.02,h-2.35,h-2.2).kutu(min(X,X+s2*.10),max(X,X+s2*.10),b-.12,b+1.02,h-1.0,h-.85)
        t.kutu(-w/2-.08,w/2+.08,-d/2-.08,d/2+.08,h*.5,h*.5+.18)
    t.tasi(x,y,z,a).ob(sv,pid);t=L();cati2(t,-w/2,w/2,-d/2,d/2,h,d*.20,.55 if yakin else .9);t.tasi(x,y,z,a).ob('kiremit',pid+1)
    if yakin:
        k=L();k2=L()
        for s2 in(-1,1):
            for q in range(int((d-1)/2.3)):b=-d/2+1.2+q*2.3;X=s2*(w/2+.03);k.kutu(X-.03,X+.03,b,b+.9,h-2.2,h-1.0)
        k.kutu(-w/2+1.35,-w/2+2.35,-d/2+.1,-d/2+.2,0,2.3)
        k2.kutu(.2,w/2-.6,-d/2-1.2,-d/2,h*.5,h*.5+.14)
        for q in range(9):u=.2+q*(w/2-.9)/8;k2.kutu(u,u+.07,-d/2-1.18,-d/2-1.11,h*.5+.14,h*.5+1.)
        k2.kutu(.2,w/2-.6,-d/2-1.2,-d/2-1.1,h*.5+1.,h*.5+1.09);k.tasi(x,y,z,a).ob('koyu',pid+1);k2.tasi(x,y,z,a).ob('ahsap',pid)
        v=[(-w/2+.8,-d/2-1.6,2.3),(-w/2+2.9,-d/2-1.6,2.3),(-w/2+2.9,-d/2,2.9),(-w/2+.8,-d/2,2.9)];t=L();t.v+=v;t.f.append((0,1,2,3));t.tasi(x,y,z,a).ob(rr.choice(('k2','k4','k3','k1')),pid+2)
def avlulu(x,y,z,w,d,h,a,pid,sv):   # sütunlu avlulu zengin evi
    iw,id_=w*.20,d*.20;t=L()
    t.duvar(-w/2,w/2,0,h,[(-w/2+1.2+i*2.6,-w/2+2.1+i*2.6,h-2.4,h-1.1) for i in range(int((w-1)/2.6))]+[(-.8,.8,0,2.8)],-d/2,-d/2+.35).kutu(-w/2,w/2,-d/2,d/2,-9,0)
    for s2 in(-1,1):t.kutu(min(s2*w/2,s2*(w/2-.35)),max(s2*w/2,s2*(w/2-.35)),-d/2,d/2,0,h).kutu(min(s2*(iw+1.6),s2*(iw+1.9)),max(s2*(iw+1.6),s2*(iw+1.9)),-id_-1.9,id_+1.9,0,h-.3)
    t.kutu(-w/2,w/2,d/2-.35,d/2,0,h);t.tasi(x,y,z,a).ob(sv,pid)
    t=L();o=.45;A=[(-w/2-o,-d/2-o,w/2+o,-d/2-o,-iw,-id_,iw,-id_),(w/2+o,-d/2-o,w/2+o,d/2+o,iw,-id_,iw,id_),(w/2+o,d/2+o,-w/2-o,d/2+o,iw,id_,-iw,id_),(-w/2-o,d/2+o,-w/2-o,-d/2-o,-iw,id_,-iw,-id_)]
    for q in A:
        mx=[(q[i]*.45+q[i+4]*.55) for i in range(4)];L0=math.hypot(q[2]-q[0],q[3]-q[1]);egim(t,q[:4],mx,h,h+1.7,int(L0/.85));egim(t,mx,q[4:],h+1.7,h-.4,int(L0*.6/.85))
    t.tasi(x,y,z,a).ob('kiremit',pid+1)
    t=L()
    for i in range(4):
        for j in range(4):
            if i in(0,3) or j in(0,3):ince(t,-iw+i*2*iw/3,-id_+j*2*id_/3,0,h-.4,.2)
    t.tasi(x,y,z,a).ob('mermer',pid);T.ob(L().kutu(-iw*.55,iw*.55,-id_*.55,id_*.55,0,.12).tasi(x,y,z,a),'deniz',pid+2)
def stoa(x0,y0,x1,y1,dep,h,pid,kat=2,z=0,zf=None,ara=3.4):   # sütunlar sol tarafta (yönün solu)
    Lg=math.hypot(x1-x0,y1-y0);a=math.atan2(y1-y0,x1-x0);n=max(2,round(Lg/ara));H=h*kat+.5*(kat-1)
    d=L();d.duvar(0,Lg,0,H,[(1.0+i*ara,2.4+i*ara,0,2.6) for i in range(int((Lg-2.5)/ara))],-dep,-dep+.4)
    t=L()
    for k in range(kat):
        zz=k*(h+.5)
        for i in range(n+1):ince(t,i*Lg/n,0,zz,h,.36 if k==0 else .28,8)
        t.kutu(-.45,Lg+.45,-.4,.4,zz+h,zz+h+.55);d.kutu(.05,Lg-.05,-dep+.2,-.4,zz+h+.05,zz+h+.4)
        if k:t.kutu(0,Lg,-.06,.06,zz+.85,zz+.97)
    t.kutu(-.5,Lg+.5,-dep-.3,1.7,-.5,.0) if z else t.kutu(-.5,Lg+.5,-dep-.3,.9,0,.12)
    c=L();cati2(c,0,Lg,-dep,.3,H+.55,dep*.22,1.0)
    d.tasi(x0,y0,z,a).ob('siva',pid);t.tasi(x0,y0,z,a).ob('mermer',pid+1);c.tasi(x0,y0,z,a).ob('kiremit',pid+2)
def selviler(P):
    t=T()
    for x,y,h in P:
        z=zemin_z(x,y)-.3;ph=rr.random()*6
        if h>0:t.torna([(.15,z),(.7*h/9,z+h*.08),(1.05*h/9,z+h*.3),(.85*h/9,z+h*.6),(.4*h/9,z+h*.86),(.02,z+h)],x,y,10,lambda a,zz:1+.14*sin(5*a+zz*2+ph))
        else:
            h=-h;t.torna([(.2,z),(.2,z+h*.3),(h*.30,z+h*.36),(h*.42,z+h*.55),(h*.33,z+h*.8),(.2,z+h)],x,y,11,lambda a,zz:1+.13*sin(4*a+zz*3+ph))
    t.ob('selvi',7,False)
def kemerkapi():   # Mazeus–Mithridates: meydanın kuzeyinde, kütüphaneye dik
    t=L()
    for q in(0,2.9,6.6,9.5):t.kutu(q,q+1.1,0,3.6,0,6.4)
    t.kutu(-.2,10.8,-.2,3.8,7.7,8.3).kutu(-.4,11,-.4,4,8.3,8.6).kutu(0,10.6,0,3.6,8.6,10.2).kutu(-.3,10.9,-.3,3.9,10.2,10.6)
    for a,b in((1.1,2.9),(4.,6.6),(7.7,9.5)):
        c=(a+b)/2;R=(b-a)/2;n=12
        for i in range(n):
            u0,u1=pi*i/n,pi*(i+1)/n;k=len(t.v)
            for yy in(0,3.6):t.v+=[(c+R*cos(u0),yy,6.4+min(1.3,R)*sin(u0)),(c+R*cos(u1),yy,6.4+min(1.3,R)*sin(u1)),(c+R*cos(u1),yy,7.7),(c+R*cos(u0),yy,7.7)]
            t.f+=[(k,k+1,k+2,k+3),(k,k+1,k+5,k+4),(k+4,k+7,k+6,k+5)]
    t.tasi(13.2,-6.6,0,-pi/2).ob('mermer',3)
def sehir():
    # arazi
    v=[];f=[];X=[-420+i*8 for i in range(40)]+[-100+i*3 for i in range(60)]+[80+i*14 for i in range(60)];Y=[-330+i*5 for i in range(60)]+[-30+i*4 for i in range(40)]+[130+i*14 for i in range(50)]
    ay=lambda x,y:x>14 and -24<y<95 or (abs(x)<14 and -30<y<16)
    for y in Y:
        for x in X:v.append((x,y,zemin_z(x,y)-.35))
    nx=len(X)
    for j in range(len(Y)-1):
        for i in range(nx-1):b=j*nx+i;f.append((b,b+1,b+nx+1,b+nx))
    def ic(q):
        x=sum(v[i][0] for i in q)/4;y=sum(v[i][1] for i in q)/4;return -195<x<255 and y<345 and -(x-xs(y))<135 and noise.noise(Vector((x*.05,y*.05,9)))>-.28
    ob('arazi',v,[q for q in f if not ic(q)],'ova',6,False);ob('arazi2',v,[q for q in f if ic(q)],'sokak',6,False)
    ob('deniz',[(-2500,560,-.05),(2500,560,-.05),(2500,6000,-.05),(-2500,6000,-.05),(60,380,.0),(210,380,.0),(230,565,.0),(40,565,.0)],[(0,1,2,3),(4,5,6,7)],'deniz',8)
    T().kutu(52,60,372,565,-.3,1.).kutu(210,218,372,565,-.3,1.).kutu(52,218,366,380,-.3,1.).ob('mermer',10)
    for i in range(15):T().kutu(58+i*10.4,59.2+i*10.4,372,373.2,1,9).ob('mermer',10)
    v=[];f=[]   # ufuktaki dağlar
    for j,(yy,hh) in enumerate(((2600,150),(3400,260))):
        n=len(v)
        for i in range(90):x=-2600+i*58;q=max(0,noise.noise(Vector((i*.13,j*5.,0)))+.32)*hh;v+=[(x,yy,-5),(x,yy,q)]
        for i in range(89):b=n+2*i;f.append((b,b+2,b+3,b+1))
    ob('dag',v,f,'tepe',9)
    # meydan + cadde döşemesi
    T().kutu(-15,16,-31,1.2,-.4,0).ob('zemin',1);t=T();y=-30.5
    while y<-6.4:
        g=rr.uniform(1.3,1.9);x=-14.8+rr.random()*.3
        while x<14.5:w=rr.uniform(1.6,3.);t.kutu(x+.04,min(15.9,x+w-.04),y+.04,y+g-.04,0,.04);x+=w
        y+=g
    for j in range(9):   # meydanın doğu ucu, caddeye bağlanan döşeme
        y=-30.6-j*1.7;x=xs(y)+6.2
        while x<21:w=min(rr.uniform(1.6,3.),21.2-x);z0=max(0,-y-30)*.085;z1=z0+.145;k=len(t.v);t.v+=[(x+.04,y-.04,z0+.0),(x+w-.04,y-.04,z0),(x+w-.04,y-1.66,z1),(x+.04,y-1.66,z1)];t.f.append((k,k+3,k+2,k+1));x+=w
    for i in range(150):   # Kuretler Caddesi (yokuş)
        y=-30-i*1.5
        for j in range(5):
            x0=xs(y)-6+j*2.4;x1=xs(y-1.5)-6+j*2.4;z0,z1=max(0,-y-30)*.085,max(0,-y-28.5)*.085;k=len(t.v)
            t.v+=[(x0+.05,y-.05,z0+.03),(x0+2.35,y-.05,z0+.03),(x1+2.35,y-1.45,z1+.03),(x1+.05,y-1.45,z1+.03)];t.f.append((k,k+3,k+2,k+1))
    for i in range(90):   # Mermer Cadde (kuzeye)
        for j in range(4):t.kutu(16+i*1.9+.05,16+i*1.9+1.85,-40+j*2.6+.05,-40+j*2.6+2.55,-.3,.05)
    for i in range(27):   # agora zemini
        for j in range(27):t.kutu(26+i*3.6+.07,26+i*3.6+3.53,-15+j*3.6+.07,-15+j*3.6+3.53,-.3,.05+.02*rr.random())
    t.ob('yer',1)
    kemerkapi()
    # agora: çift katlı dört revak
    stoa(24,-18,124,-18,8,5.4,100);stoa(124,-18,124,84,8,5.4,103);stoa(124,84,24,84,8,5.4,106);stoa(24,84,24,-4,7,5.4,109)
    t=T().kutu(69,79,28,34,0,1.6).kutu(70,78,28.8,33.2,1.6,5.2).kutu(69.6,78.4,28.4,33.6,5.2,5.8).ob('mermer',112)   # ortadaki saat yapısı
    for i in range(16):x,y=rr.uniform(34,114),rr.uniform(-6,74);T().kutu(x-.7,x+.7,y-.7,y+.7,0,1.7).ob('mermer',113);figur(x,y,1.7,2.3,'heykel',114,rr.random()*6,True)
    pal=['k2','k1','k4','k3']   # tezgâh tenteleri
    for i in range(34):
        x,y=rr.uniform(32,116),rr.uniform(-10,76)
        if 64<x<84 and 22<y<40:continue
        w=rr.uniform(2.4,3.6);t=T()
        for a in(-1,1):
            for b in(-1,1):t.kutu(x+a*w/2-.06,x+a*w/2+.06,y+b*1.2-.06,y+b*1.2+.06,0,2.3)
        t.kutu(x-w/2+.2,x+w/2-.2,y-.8,y+.1,0,.95).ob('ahsap',115);k=[(x-w/2-.2,y-1.6,2.1),(x+w/2+.2,y-1.6,2.1),(x+w/2+.2,y+1.4,2.8),(x-w/2-.2,y+1.4,2.8)];ob('tente',k,[(0,1,2,3)],pal[i%4],116+i%4)
    # Mermer Cadde doğu revağı + arkasındaki evler
    stoa(112,-42.5,22,-42.5,5,4.6,121,1)
    # Kuretler Caddesi iki yan revağı (basamaklanan parçalar)
    for i in range(9):
        y0=-36-i*20;y1=y0-18;z=max(0,-y0-30)*.085+.8
        stoa(xs(y0)-7.6,y0,xs(y1)-7.6,y1,5,4.4,124+(i%3)*3,1,z)
        if i>0 or 1:stoa(xs(y1)+8.2+(4 if i==0 else 0),y1-(8 if i==0 else 0),xs(y0)+8.2+(4 if i==0 else 0),y0-(8 if i==0 else 0),5,4.4,133+(i%3)*3,1,z)
    # Yamaç evler: caddenin güneyinde üç teras
    pid=142
    for r in range(4):
        for i in range(6):
            y=-22-i*25+rr.uniform(-1,1)+r*3;x=xs(y)-26-r*23;z=zemin_z(x+9,y)+.8
            avlulu(x,y,z,22.5,20.5+rr.random()*2,rr.uniform(5.6,7.4),-pi/2+.40*(1 if y<-30 else .3)+pi,pid,('siva','siva2','duvar')[(i+r)%3]);pid=142+(pid-142+3)%60
    # kentin geri kalanı
    EV=[]
    def dene(x,y,a,zf=True):
        if any((x-p)**2+(y-q)**2<(11.5)**2 for p,q in EV):return
        EV.append((x,y));w,d,h=rr.uniform(8,12),rr.uniform(6.5,8.5),rr.uniform(4.5,8.5);i=len(EV)%25;ev(x,y,zemin_z(x,y)+.2,w,d,h,a,204+2*(i%22),('siva','siva2','duvar')[len(EV)%3])
    for _ in range(4200):
        x,y=rr.uniform(-190,250),rr.uniform(-190,330);g=-(x-xs(y))
        if g>150:continue
        if x>12 and -52<y<102 and x<136:continue
        if abs(x)<19 and -34<y<24:continue
        if -34<g+0<0 and 0:continue
        if y<-26 and -24<g<114 and y>-175:continue
        if y<-44 and x>12:continue
        if y>=-34 and y<14 and 12<g<118:continue
        if y<-175 and abs(g)<17:continue
        dene(x,y,rr.choice((0,pi/2,.1,-.1,pi/2+.1)))
    # ön mahalle: sokaklı düzen, avlulu ve balkonlu evler
    P=[];al=T()
    for i in range(-3,16):
        for j in range(11):
            x=6+i*14.6+(j%2)*2.5;y=-56-j*13.2;g=-(x-xs(y));z=zemin_z(x,y)+.15
            if g>-23 or x>215:continue
            q=rr.random();pid=204+(i*5+j*3)%40;sv=('siva','siva2','duvar')[(i+2*j)%3]
            if q<.30:avlulu(x,y,z,12.4,11.2,rr.uniform(3.8,5.),rr.choice((0,pi)),pid,sv);P.append((x,y,-3.2))
            else:ev(x,y,z,rr.uniform(9.5,11.5),rr.uniform(6.8,8.2),rr.uniform(5,7.6),rr.choice((0,0,pi,pi/2)),pid,sv,True)
            EV.append((x,y))
            for _ in range(2):P.append((x+7.2+rr.uniform(-.6,.6),y+rr.uniform(-6,6),rr.choice((-3.4,-4.2,7,8.5))))
            for k in range(8):   # sokak taşları
                for m2 in range(2):al.kutu(x-7.3+k*1.83,x-7.3+k*1.83+1.75,y+5.6+m2*1.1,y+5.6+m2*1.1+1.02,z-.4,z+.02)
    al.ob('yer',1)
    P+=[(-14.2,2.5,11),(-16,5,9.5),(-15.2,10,12),(15.4,17,10),(17.8,19,12)]
    for _ in range(620):
        x,y=rr.uniform(-330,280),rr.uniform(-200,370);g=-(x-xs(y))
        if any((x-p)**2+(y-q)**2<49 for p,q in EV):continue
        if x>8 and -46<y<98 and x<134 or abs(x)<20 and -36<y<22 or -19<g<124 and y<14:continue
        P.append((x,y,rr.uniform(5,11)*(1 if rr.random()<.45 else -.7)))
    selviler(P)
    # limandaki gemiler
    for x,y,a in((95,430,.3),(130,470,-.2),(165,440,.6),(118,520,.1),(185,505,-.5),(20,640,.2),(210,700,-.3),(-90,760,.4)):
        t=L();n=0
        for j in range(9):
            u=j/8;w=4.2*sin(pi*min(1,.12+u*.88))**.6;z0=-1.+(abs(u-.5)*2)**3*2.6;t.v+=[(-14+28*u,-w,1.6+z0+1),(-14+28*u,0,-1),(-14+28*u,w,1.6+z0+1)]
        for j in range(8):b=j*3;t.f+=[(b,b+3,b+4,b+1),(b+1,b+4,b+5,b+2),(b,b+2,b+5,b+3)]
        t.kutu(-.25,.25,-.25,.25,1,17);t.tasi(x,y,-.5,a).ob('ahsap',250);L.ob(L().kutu(-.5,-.35,-7,7,6,15.5).tasi(x,y,-.5,a+.5),'yelken',251)
def halk_genel():
    H=[(rr.uniform(-12,12),rr.uniform(-28,-8),0) for _ in range(26)]+[(-1.1,-3.2,Z0-.02),(5.5,-3.1,Z0-.1),(-4.6,-3.0,Z0-.1)]
    for i in range(46):y=-32-rr.random()*120;H.append((xs(y)+rr.uniform(-5,5),y,max(0,-y-30)*.085+.05))
    H+=[(6+rr.randint(0,9)*14.6+rr.uniform(-6,6),-49.3-rr.randint(0,3)*13.2,None) for _ in range(34)]
    H+=[(rr.uniform(30,118),rr.uniform(-12,78),0) for _ in range(70)]
    for i,(x,y,z) in enumerate(H):figur(x,y,zemin_z(x,y)+.2 if z is None else z,1.75,('k1','k2','k3','k4')[i%4],90+i%6,rr.random()*6.28)
