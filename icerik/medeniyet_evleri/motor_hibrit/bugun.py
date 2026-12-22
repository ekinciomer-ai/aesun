"""Bugünkü Efes: aynı yerleşim, harabe hali. Yamaç evlerin üstünde modern koruma çatısı; liman dolmuş, yerinde ova."""
from genel import *
rb=random.Random(77)
M['beyaz']=mat('beyaz',(.93,.94,.93),.5,o=.05);M['celik']=mat('celik',(.45,.48,.50),.4,o=.05);M['kot']=mat('kot',(.16,.24,.42),o=.1);M['tarla']=mat('tarla',(.70,.62,.30),.95,o=.05);M['tarla2']=mat('tarla2',(.36,.47,.18),.95,o=.05);M['canta']=mat('canta',(.12,.12,.14))
def turist(x,y,z,i,rot):
    t=L();b=rb.uniform(1.62,1.82)
    for s in(-1,1):t.torna([(.06,0),(.062,b*.06),(.075,b*.26),(.10,b*.48)],s*.095,.05*s,10)
    t.tasi(x,y,z,rot).ob('kot' if i%3 else 'canta',90+i%6)
    t=L();t.torna([(.17,b*.46),(.19,b*.55),(.21,b*.70),(.20,b*.80),(.07,b*.84)],0,0,12,lambda a,q:1-.28*abs(sin(a)))
    for s in(-1,1):t.torna([(.035,b*.46),(.042,b*.60),(.055,b*.76),(.05,b*.80),(.01,b*.815)],s*.235,-.02,10)
    t.tasi(x,y,z,rot).ob(('k1','k2','k3','k4','beyaz')[i%5],90+i%6)
    t=L();t.torna([(.05,b*.82),(.05,b*.86),(.10,b*.89),(.115,b*.93),(.09,b*.98),(.01,b)],0,0,12);t.tasi(x,y,z,rot).ob('ten',90+i%6)
    t=L()
    if i%2:t.torna([(.22,b*.955),(.22,b*.965),(.12,b*.97),(.115,b*1.02),(.02,b*1.04)],0,0,14);t.tasi(x,y,z,rot).ob('sac' if i%4==1 else 'beyaz',90+i%6)
    else:t.torna([(.118,b*.93),(.125,b*.96),(.08,b*1.005),(.01,b*1.01)],0,.015,12);t.tasi(x,y,z,rot).ob('sac',90+i%6)
    if i%3==0:t=L();t.kutu(-.16,.16,.14,.32,b*.54,b*.80).tasi(x,y,z,rot).ob('canta',90+i%6)
def selviler(P):
    t=T()
    for x,y,h in P:
        z=zemin_z(x,y)-.3;ph=rb.random()*6
        if h>0:t.torna([(.15,z),(.7*h/9,z+h*.08),(1.05*h/9,z+h*.3),(.85*h/9,z+h*.6),(.4*h/9,z+h*.86),(.02,z+h)],x,y,10,lambda a,q:1+.14*sin(5*a+q*2+ph))
        else:
            h=-h;t.torna([(h*.05,z),(h*.04,z+h*.4)],x,y,6);yk=y<0 and x>-60
            for k in range(4 if yk else 1):
                a=ph+k*2.1;d=h*.20 if yk else 0;r=h*(.26 if yk else .4);X,Y,Zz=x+d*cos(a),y+d*sin(a),z+h*(.42+.13*(k%3 if yk else .6));t.torna([(r*.3,Zz-r*.55),(r*.85,Zz-r*.3),(r,Zz+r*.1),(r*.8,Zz+r*.55),(r*.3,Zz+r*.85),(.01,Zz+r*.92)],X,Y,11,lambda a,q:1+.12*sin(4*a+q*3+ph))
    t.ob('selvi',7,False)
def yirtik(t,x0,y0,x1,y1,h,kal=.6,zf=zemin_z):   # kırık dökük duvar
    Lg=math.hypot(x1-x0,y1-y0);n=max(1,int(Lg/1.1));q=h*rb.uniform(.4,1)
    for i in range(n):
        q=min(h,max(.15,q+rb.uniform(-.45,.42)*h*.6));u=(i+.5)/n;x,y=x0+(x1-x0)*u,y0+(y1-y0)*u;w=Lg/n/2+.02
        if q<.2:continue
        if abs(x1-x0)>abs(y1-y0):t.kutu(x-w,x+w,y-kal/2,y+kal/2,zf(x,y)-.6,zf(x,y)+q)
        else:t.kutu(x-kal/2,x+kal/2,y-w,y+w,zf(x,y)-.6,zf(x,y)+q)
def kirik(t,x,y,z,h,r=.36):t.torna([(r*1.35,z-.3),(r*1.35,z+.25),(r,z+.3),(r*.95,z+h*.98),(r*.6,z+h)],x,y,12,lambda a,q:1+.03*sin(12*a))
def sehir_bugun(turistler=True):
    v=[];f=[];X=[-420+i*8 for i in range(40)]+[-100+i*3 for i in range(60)]+[80+i*14 for i in range(60)];Y=[-330+i*5 for i in range(60)]+[-30+i*4 for i in range(40)]+[130+i*14 for i in range(50)]+[900,1400,2200,3500,5200]
    for y in Y:
        for x in X:v.append((x*(1 if y<840 else 1+(y-840)/900),y,zemin_z(x,y if y<840 else 840)-.35))
    nx=len(X);F=[(j*nx+i,j*nx+i+1,j*nx+nx+i+1,j*nx+nx+i) for j in range(len(Y)-1) for i in range(nx-1)]
    def pat(q):
        x=sum(v[i][0] for i in q)/4;y=sum(v[i][1] for i in q)/4;g=-(x-xs(y));return y<130 and x<150 and g<110 and noise.noise(Vector((x*.06,y*.06,4)))>.12
    ob('arazi',v,[q for q in F if not pat(q)],'ova',6,False);ob('arazi2',v,[q for q in F if pat(q)],'sokak',6,False)
    ob('deniz',[(-6000,5000,2),(6000,5000,2),(9000,9000,2),(-9000,9000,2)],[(0,1,2,3)],'deniz',8)
    for i in range(70):   # dolan limanın yerinde tarlalar
        x,y=rb.uniform(-60,900),rb.uniform(330,1900);w,d=rb.uniform(40,130),rb.uniform(40,150);a=rb.uniform(-.15,.15);t=L();t.v+=[(-w/2,-d/2,0),(w/2,-d/2,0),(w/2,d/2,0),(-w/2,d/2,0)];t.f.append((0,1,2,3));t.tasi(x,y,zemin_z(min(x,900),y)-.3+.01*i,a).ob(rb.choice(('tarla','tarla2')),11+i%4)
    v=[];f=[]
    for j,(yy,hh) in enumerate(((2600,150),(3400,260))):
        n=len(v)
        for i in range(90):x=-2600+i*58;q=max(0,noise.noise(Vector((i*.13,j*5.,0)))+.32)*hh;v+=[(x,yy,-5),(x,yy,q)]
        for i in range(89):b=n+2*i;f.append((b,b+2,b+3,b+1))
    ob('dag',v,f,'tepe',9)
    # döşemeler (kimi taş eksik)
    T().kutu(-15,16,-31,1.2,-.4,0).ob('zemin',1);t=T();y=-30.5
    while y<-6.4:
        g=rb.uniform(1.3,1.9);x=-14.8+rb.random()*.3
        while x<14.5:
            w=rb.uniform(1.6,3.)
            if rb.random()>.06:t.kutu(x+.04,min(15.9,x+w-.04),y+.04,y+g-.04,0,.02+.05*rb.random())
            x+=w
        y+=g
    for i in range(150):
        y=-30-i*1.5
        for j in range(5):
            if rb.random()<.07:continue
            x0=xs(y)-6+j*2.4;x1=xs(y-1.5)-6+j*2.4;z0,z1=max(0,-y-30)*.085,max(0,-y-28.5)*.085;k=len(t.v);t.v+=[(x0+.05,y-.05,z0+.03),(x0+2.35,y-.05,z0+.03),(x1+2.35,y-1.45,z1+.03),(x1+.05,y-1.45,z1+.03)];t.f.append((k,k+3,k+2,k+1))
    for i in range(90):
        for j in range(4):
            if rb.random()>.10:t.kutu(16+i*1.9+.05,16+i*1.9+1.85,-40+j*2.6+.05,-40+j*2.6+2.55,-.3,.05)
    for i in range(27):
        for j in range(27):
            if noise.noise(Vector((i*.23,j*.23,7)))>.16:t.kutu(26+i*3.6+.07,26+i*3.6+3.53,-15+j*3.6+.07,-15+j*3.6+3.53,-.45,-.05+.05*rb.random())
    t.ob('yer',1);kemerkapi()
    # agora: kırık sütunlar, alçak duvarlar
    t=T();w=T();z0=lambda x,y:-.2
    for (x0,y0,x1,y1) in((24,-18,124,-18),(124,-18,124,84),(124,84,24,84),(24,84,24,-4)):
        n=28
        for i in range(n+1):
            x,y=x0+(x1-x0)*i/n,y0+(y1-y0)*i/n;q=rb.random()
            if q<.52:kirik(t,x,y,0,rb.uniform(.5,2.6))
            elif q<.74:ince(t,x,y,-.1,5.2,.36,12)
        o=8;yirtik(w,x0+(-o if x0==x1==24 else o if x0==x1 else 0),y0+(-o if y0==y1==-18 else o if y0==y1 else 0),x1+(-o if x0==x1==24 else o if x0==x1 else 0),y1+(-o if y0==y1==-18 else o if y0==y1 else 0),2.0,.8,z0)
    w.kutu(69,79,28,34,-.3,.9)
    for i in range(60):x,y=rb.uniform(30,118),rb.uniform(-12,78);(w.kutu(x,x+rb.uniform(.6,2),y,y+rb.uniform(.5,1.2),-.4,rb.uniform(.3,.9)))
    # cadde kenarları
    for i in range(62):
        y=-36-i*2.9
        for s in(-7.8,8.3):
            x=xs(y)+s+(4 if s>0 and y>-46 else 0);z=max(0,-y-30)*.085;q=rb.random()
            if q<.45:kirik(t,x,y,z,rb.uniform(.4,2.2),.32)
            elif q<.62:ince(t,x,y,z-.1,rb.uniform(3.6,4.4),.32,12)
            elif q<.78:w.kutu(x-.6,x+.6,y-.6,y+.6,z-.3,z+rb.uniform(.8,1.5))
    for i in range(9):
        y0=-38-i*20
        for s in(-13,13.8+(4 if i==0 else 0)):yirtik(w,xs(y0)+s,y0,xs(y0)+s-3,y0-15,2.6,.7)
    for i in range(26):kirik(t,22+i*3.4,-42.5,0,rb.uniform(.4,2.4),.32) if rb.random()<.6 else None
    # ön mahalle: ev temelleri
    P=[];G=T()
    for i in range(-3,16):
        for j in range(11):
            x=6+i*14.6+(j%2)*2.5;y=-56-j*13.2;g=-(x-xs(y))
            if g>-23 or x>215:continue
            if rb.random()<.90:
                a,b=rb.uniform(4.2,5.6),rb.uniform(3.6,5);h=rb.uniform(.7,2.1)
                for q in((-a,-b,a,-b),(-a,b,a,b),(-a,-b,-a,b),(a,-b,a,b)):yirtik(G,x+q[0],y+q[1],x+q[2],y+q[3],h)
                if rb.random()<.7:yirtik(G,x-a,y+rb.uniform(-1,1),x+a,y+rb.uniform(-1,1)*0,h)
                for _ in range(5):p,q=x+rb.uniform(-a,a),y+rb.uniform(-b,b);G.kutu(p,p+rb.uniform(.4,1.3),q,q+rb.uniform(.4,.9),zemin_z(p,q)-.4,zemin_z(p,q)+rb.uniform(.1,.5))
            else:P.append((x,y,-4.2))
            for _ in range(5):P.append((x+7.2+rb.uniform(-1,1),y+rb.uniform(-6,6),rb.choice((-1.2,-1.8,-2.6,-.9,5))))
            for _ in range(7):p,q=x+rb.uniform(-7,7),y+rb.uniform(-6,6);k0=rb.uniform(.3,1);G.kutu(p,p+k0*1.5,q,q+k0,zemin_z(p,q)-.5,zemin_z(p,q)+k0*rb.uniform(.1,.6))
            if rb.random()<.6:kirik(t,x+7.6,y+rb.uniform(-5,5),zemin_z(x+7.6,y),rb.uniform(.6,2.6),.32)
    for _ in range(900):   # dağınık taşlar
        x,y=rb.uniform(-60,150),rb.uniform(-150,120);g=-(x-xs(y))
        if abs(x)<16 and -33<y<18 or abs(g)<7 and y<-28:continue
        s=rb.uniform(.3,1.3);G.kutu(x,x+s*rb.uniform(.8,1.8),y,y+s,zemin_z(x,y)-.6,zemin_z(x,y)+s*rb.uniform(.1,.6)-.1)
    t.ob('mermer',100);w.ob('mermer',103);G.ob('siva',142)
    # kütüphanenin arkasındaki salon duvarlarından kalanlar
    w=T();fl=lambda x,y:Z0-.1
    for q in((-10,1.5,-10,14),(10,1.5,10,14),(-10,14,10,14)):yirtik(w,*q,3.2,1.0,fl)
    w.kutu(-10.4,10.4,.9,14.4,-.3,Z0-.05).ob('duvar',29)
    # Yamaç Evler'in modern koruma çatısı
    c=T();k=T()
    for r in range(5):
        x1=-19-r*13;x0=x1-13.6;z=max(zemin_z(x0,y) for y in(-70,-40,-12))+7.2
        c.kutu(x0,x1,-78,-10,z,z+.35)
        for j in range(12):
            y=-78+j*68/11;k.kutu(x0,x1,y-.12,y+.12,z+.35,z+.6);k.kutu(x1-.35,x1-.1,y-.15,y+.15,zemin_z(x1,y)-1,z)
        for q in range(9):
            zz=z-.7-q*.72
            if zz>zemin_z(x1,-44)+.3:c.kutu(x1-.12,x1,-78,-10,zz,zz+.5);c.kutu(x0,x1,-78.12,-78,zz,zz+.5)
    c.ob('beyaz',20);k.ob('celik',21)
    # ağaçlar, makilik
    P+=[(-14.2,2.5,11),(-16,5,9.5),(-15.2,10,12),(17.8,19,12)]
    for _ in range(1500):
        x,y=rb.uniform(-330,280),rb.uniform(-200,370);g=-(x-xs(y))
        if x>8 and -46<y<98 and x<134 or abs(x)<20 and -36<y<18 or abs(g)<18 and y<14 or -84<y<-4 and -90<x<-14 or y<-48 and x>xs(y)+20 and x<215:continue
        P.append((x,y,rb.uniform(6,11) if rb.random()<.16 else -rb.uniform(1.6,6)))
    selviler(P)
    if turistler:
        i=0
        for _ in range(30):x,y=rb.uniform(-12,12),rb.uniform(-28,-7.5);turist(x,y,.05,i,rb.uniform(-.8,.8)+(pi if rb.random()<.75 else 0));i+=1
        for a in range(9):turist(-3.5+cos(a*.7)*rb.uniform(1.2,2.2),-14+sin(a*.7)*rb.uniform(1.2,2.),.05,i,rb.random()*6);i+=1
        for x,y in((-1.5,-3.1),(1.2,-3.2),(4.6,-3.0),(-6,-4.6),(3.1,-5.2)):turist(x,y,Z0-.05 if y>-3.5 else .9,i,0);i+=1
        for _ in range(85):y=-32-rb.random()*110;turist(xs(y)+rb.uniform(-5,5),y,max(0,-y-30)*.085+.05,i,rb.random()*6);i+=1
        for _ in range(14):turist(rb.uniform(30,110),rb.uniform(-10,70),0,i,rb.random()*6);i+=1
