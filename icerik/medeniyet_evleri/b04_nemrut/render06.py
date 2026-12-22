"""Nemrut Dağı. V6 bugün geniş, T6 1881 geniş, U6 MÖ 62 geniş, R6 bugün heykeller, B6 1881 heykeller, N6 başlar yok, D6 tamam, K6 yüzler, A6 tören, C6 tepe kesiti"""
from sahne import *
R6=random.Random(606)
M['tas']=mat('tas',(.76,.68,.54),.9,o=.6);M['tas2']=mat('tas2',(.66,.57,.43),.9,o=.8);M['cakil']=mat('cakil',(.72,.66,.56),.95,o=.5);M['cakil2']=mat('cakil2',(.68,.615,.51),.95,o=.5);M['kaya']=mat('kaya',(.58,.46,.31),.95,o=.05);M['kaya2']=mat('kaya2',(.50,.42,.26),.95,o=.05);M['kor']=mat('kor',(.98,.42,.08),.6);M['altin']=mat('altin',(.90,.62,.16),.35);M['gol']=mat('gol',(.22,.46,.58),.3,o=.02);M['deri1']=mat('deri1',(.40,.26,.16),o=2)
def tirtik(t,x0,x1,y0,y1,z0,z1,r,e=.03):
    n=len(t.v);t.v+=[(x+r.uniform(-e,e),y+r.uniform(-e,e),z+r.uniform(-e,e)*.6) for z in(z0,z1) for y in(y0,y1) for x in(x0,x1)];t.f+=[tuple(n+i for i in q) for q in((0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5))]
def tabaka(t,a,b,r=R6,n=1):   # a,b: (x0,x1,y0,y1,z) alt ve üst; üstü daralan taş sırası, dikey derzli
    for i in range(n):
        k=len(t.v)
        for (x0,x1,y0,y1,z) in(a,b):
            p,q=x0+(x1-x0)*i/n+(.015 if i else 0),x0+(x1-x0)*(i+1)/n-(.015 if i<n-1 else 0);z+=.012 if (x0,x1,y0,y1,z)==a else -.012
            t.v+=[(p,y0,z),(q,y0,z),(q,y1,z),(p,y1,z)]
        t.f+=[(k,k+3,k+2,k+1),(k+4,k+5,k+6,k+7)]+[(k+j,k+(j+1)%4,k+4+(j+1)%4,k+4+j) for j in range(4)]
g_=lambda x,s:math.exp(-(x/s)**2)
def bas(tur,s=1.):
    """dev baş; tabanı z=0, yüz -Y; yükseklik ~2.5*s. (nesne, malzeme) listesi"""
    t=L();NA,NZ=84,64;hw,hd,H=.74,.80,1.75;sakal=tur in('zeus','herakles')
    for j in range(NZ+1):
        u=j/NZ;z=u*H;pr=(.50+.36*min(1,u/.20)) if u<.2 else (.86+.14*sin(pi*min(1,(u-.2)/.6)) if u<.8 else .98*math.sqrt(max(0,1-((u-.8)/.25)**2)));
        for i in range(NA):
            a=2*pi*i/NA;da=(a+pi/2+pi)%(2*pi)-pi;o=0
            if abs(da)<1.7:
                burun=max(0,min(1,(u-.385)/.05))*max(0,1-max(0,(u-.42)/.24));o+=.24*g_(da,.115+.07*max(0,.46-u)*3)*burun
                for s2 in(-1,1):o+=-.075*g_(da-s2*.40,.21)*g_(u-.575,.045)+.045*g_(da-s2*.40,.12)*g_(u-.572,.022)+.055*g_(da-s2*.40,.30)*g_(u-.645,.020)+.05*g_(da-s2*.62,.25)*g_(u-.44,.09)
                o+=.050*g_(da,.20)*g_(u-.335,.013)+.048*g_(da,.17)*g_(u-.300,.014)-.035*g_(da,.22)*g_(u-.318,.007)+.06*g_(da,.26)*g_(u-.17,.07)
                if sakal and u<.40:
                    m=(1 if abs(da)<1.35 else max(0,1-(abs(da)-1.35)/.2))*(1 if u<.27 or abs(da)>.34 else 0)*min(1,(.40-u)/.05+.2);o+=m*(.13+.035*sin(da*17+3*sin(u*26))*1.0+.02*sin(u*70))
            t.v.append(((hw*pr+o)*cos(a),(hd*pr+o)*sin(a),z))
    for j in range(NZ):
        for i in range(NA):i2=(i+1)%NA;t.f.append((j*NA+i,j*NA+i2,(j+1)*NA+i2,(j+1)*NA+i))
    t.f.append(tuple(reversed(range(NA))));O=[(t,'tas',False)]
    k=L()
    if tur in('kral','apollo','zeus','herakles'):   # sivri Pers başlığı, alın bandı, yan kulaklıklar
        yk={'kral':1.25,'zeus':1.15,'apollo':1.0,'herakles':.85}[tur]
        k.torna([(.79,1.24),(.84,1.27),(.84,1.42),(.79,1.45)],0,.0,40);k.torna([(.80,1.44),(.79,1.62),(.70,1.62+yk*.35),(.50,1.62+yk*.68),(.24,1.62+yk*.94),(.03,1.62+yk)],0,.05,40,lambda a,z:1+.012*sin(18*a))
        for s2 in(-1,1):k.kutu(s2*.80-.07,s2*.80+.07,-.30,.42,.10,1.30)
        k.kutu(-.62,.62,.62,.86,-.1,1.3)
        for i in range(7):
            m=len(k.v);k.torna([(.075,0),(.085,.05),(.03,.08)],0,0,10);a=-pi/2+(i-3)*.30
            for e in range(m,len(k.v)):X,Y,Z=k.v[e];k.v[e]=(.83*cos(a)+Z*cos(a)-X*sin(a),.83*sin(a)+Z*sin(a)+X*cos(a),1.345+Y)
    else:   # tanrıça: meyve sepeti başlığı ve örtü
        k.torna([(.70,1.30),(.74,1.36),(.70,1.45),(.80,2.05),(.86,2.10),(.80,2.14)],0,.05,40,lambda a,z:1+.02*sin(16*a)*(1.45<z<2.06))
        for i in range(17):
            a=i*2.4;R0=.62*math.sqrt(i/17);zz=2.12+.30*(1-(R0/.62)**2);k.torna([(.02,zz-.14),(.13,zz-.05),(.15,zz+.03),(.09,zz+.13),(.01,zz+.16)],R0*cos(a),.05+R0*sin(a),12)
        for j in range(16):   # saç lüleleri / örtü
            for s2 in(-1,1):
                a=-pi/2+s2*(.86+j*.13);k.torna([(.05,.0+.02*j),(.11,.15),(.12,.7),(.10,1.2),(.03,1.42)],.80*cos(a),.84*sin(a),9)
    O.append((k,'tas',False));
    for t,_,_ in O:t.v=[(a*s,b*s,c*s) for a,b,c in t.v]
    return O
def govde(x,y,z,pid,tur,yik=False,r=R6):
    """taht + gövde, taş sıraları; boyun üstü z+6.0. toplam ~8.6 m"""
    t=L();D=lambda *a,n=1:tabaka(t,a[0],a[1],r,n)
    if z>ZP+.1:t.kutu(-1.95,1.95,-2.9,2.1,-(z-ZP)+.01,-.01)
    h=.80
    for i in range(3):D((-1.75,1.75,-.9,2.0,i*h),(-1.75,1.75,-.9,2.0,(i+1)*h),n=2+i%2)   # taht
    for i in range(3,7):D((-1.75,1.75,1.05,2.0,i*h),(-1.70,1.70,1.05,2.0,(i+1)*h),n=2+i%2)
    for s2 in(-1,1):   # bacaklar, etek kıvrımlı
        for i in range(3):
            a=.10 if s2>0 else -1.42;b=a+1.32;D((a-.04+.02*i,b+.04-.02*i,-2.05,-.9,i*h),(a-.02+.02*i,b+.02-.02*i,-2.0,-.9,(i+1)*h))
        t.kutu(*( (.18,1.30) if s2>0 else (-1.30,-.18)),-2.55,-1.95,0,.38)
        for q in range(4):u=s2*(.30+q*.30);t.kutu(u-.05,u+.05,-2.11,-2.0,.45,2.2)
        # üst bacak
        D((*sorted((s2*.08,s2*1.45)),-2.05,1.05,2.42),(*sorted((s2*.12,s2*1.38)),-1.92,1.05,3.18))
        # kol
        for i in range(3):D((*sorted((s2*1.28,s2*1.95)),-.35,.95,3.2+i*.72),(*sorted((s2*1.24,s2*1.93-.03*i*s2)),-.32,.95,3.2+(i+1)*.72))
        D((*sorted((s2*1.05,s2*1.85)),-1.75,-.36,3.19),(*sorted((s2*1.08,s2*1.80)),-1.70,-.36,3.72));t.kutu(*sorted((s2*1.10,s2*1.62)),-2.12,-1.72,3.19,3.50)
    for i in range(4):D((-1.18-.07*i,1.18+.07*i,-.62+.05*i,1.04,3.19+i*.62),(-1.25-.07*i,1.25+.07*i,-.57+.05*i,1.04,3.19+(i+1)*.62),n=1+i%2)
    if not yik or yik<2:D((-1.50,1.50,-.40,1.0,5.67),(-1.22,1.22,-.34,.95,5.95));D((-1.22,1.22,-.34,.95,5.95),(-.62,.62,-.22,.85,6.2));t.torna([(.60,6.1),(.58,6.32)],0,.25,24)
    for q in range(5):m=-.9+q*.45;k=len(t.v);t.v+=[(m-.05,-.56,3.25),(m+.05,-.56,3.25),(m*.5+.35,-.40,5.6),(m*.5+.25,-.40,5.6)];t.f.append((k,k+1,k+2,k+3))
    if tur=='zeus':kapsul(t,(-.9,-1.5,3.9),(.5,-1.2,4.2),.09,.07)
    if tur=='herakles':kapsul(t,(1.35,-2.0,3.6),(1.35,-1.9,6.4),.12,.26,12)
    if tur=='kommagene':
        for q in range(6):t.torna([(.02,3.5),(.17,3.6),(.17,3.72),(.02,3.82)],-.35+q%3*.35,-1.4-.25*(q//3),10)
    t.tasi(x,y,z,0).ob('tas',pid)
def koy(O,x,y,z,pid,rot=0,egim=None):
    for t,m,d in O:
        n=[]
        for a,b,c in t.v:
            if egim:
                ax,ay=egim;c0=c-.9;b,c0=b*cos(ax)-c0*sin(ax),b*sin(ax)+c0*cos(ax);a,c0=a*cos(ay)-c0*sin(ay),a*sin(ay)+c0*cos(ay);c=c0+.9
            n.append((a,b,c))
        q=L();q.v=n;q.f=t.f;q.tasi(x,y,z,rot).ob(m,pid,d)
def kartal(x,y,z,pid,bas_=True,s=1.):
    t=L();t.kutu(-1.1,1.1,-.9,1.1,0,1.1);t.torna([(.55,1.1),(.85,1.7),(1.0,2.8),(.92,3.7),(.66,4.4),(.45,4.75)],0,.1,30,lambda a,q:1+.025*sin(20*a+q*7))
    for s2 in(-1,1):
        for i in range(5):t.kutu(*sorted((s2*(.78+.05*i),s2*(1.0+.05*i))),-.45+i*.16,.75+.08*i,1.35+.22*i,4.0-.12*i)
        t.torna([(.22,1.1),(.26,1.4),(.2,1.8)],s2*.42,-.55,12)
    if bas_:
        t.torna([(.46,4.72),(.56,5.0),(.58,5.35),(.42,5.72),(.05,5.86)],0,.0,26,lambda a,q:1+.02*sin(16*a));kapsul(t,(0,-.35,5.38),(0,-1.0,5.18),.24,.07,12)
        for s2 in(-1,1):t.torna([(.02,5.36),(.09,5.42),(.02,5.5)],s2*.36,-.40,10)
    t.tasi(x,y,z,0).ob('tas2',pid,False)
def aslan(x,y,z,pid,bas_=True):
    t=L();t.kutu(-1.15,1.15,-1.2,1.4,0,.9)
    for s2 in(-1,1):kapsul(t,(s2*.55,-.75,3.1),(s2*.5,-.95,.95),.38,.26,14);t.kutu(s2*.5-.3,s2*.5+.3,-1.35,-.7,.9,1.2);t.torna([(.30,.9),(.62,1.3),(.66,1.9),(.40,2.4)],s2*.66,.5,16)
    t.torna([(.75,1.2),(.95,2.0),(.92,2.9),(.80,3.6),(.55,3.95)],0,.05,26,lambda a,q:1+.05*sin(13*a+q*6))
    if bas_:
        t.torna([(.7,3.3),(1.05,3.7),(1.12,4.3),(.95,4.9),(.5,5.2),(.05,5.3)],0,.05,30,lambda a,q:1+.05*sin(15*a+q*5));t.torna([(.3,3.75),(.62,3.95),(.70,4.4),(.58,4.8),(.1,4.95)],0,-.52,20);kapsul(t,(0,-.9,4.2),(0,-1.5,4.12),.36,.27,14)
        for s2 in(-1,1):t.torna([(.02,4.48),(.09,4.55),(.02,4.63)],s2*.3,-1.16,10);t.torna([(.2,4.8),(.24,5.0),(.03,5.25)],s2*.62,-.2,10)
    t.tasi(x,y,z,0).ob('tas2',pid,False)
TUR=['kral','kommagene','zeus','apollo','herakles'];XT=[-8.4,-4.2,0,4.2,8.4];ZT=[0,0,.55,0,0];ZP=1.9
def tepe(yeni,r,n=5200):
    H=50 if not yeni else 52;R0=74;cy=84;tz=lambda d:H*max(0,1-d/R0)**(1.0 if yeni else 1.08)*(1 if yeni or d>5 else .985)
    v=[];f=[];NA,NR=150,44
    for j in range(NR+1):
        d=R0*1.0*(j/NR)
        for i in range(NA):a=2*pi*i/NA;q=.45*noise.noise(Vector((d*cos(a)*.12,d*sin(a)*.12,4)))*(1 if not yeni else .5);v.append((d*cos(a),cy+d*sin(a),tz(d)+q*min(1,(R0-d)/6)))
    for j in range(NR):
        for i in range(NA):i2=(i+1)%NA;f.append((j*NA+i,j*NA+i2,(j+1)*NA+i2,(j+1)*NA+i))
    ob('tepe',v,f,'cakil',4,False);t=T();t2=T()
    for _ in range(n):
        a=-pi/2+r.gauss(0,.95);d=R0*math.sqrt(r.random());s=r.uniform(.12,.55)*(1.5 if r.random()<.08 else 1);x,y=d*cos(a),cy+d*sin(a);z=tz(d);tirtik(t if r.random()<.5 else t2,x,x+s*1.5,y,y+s,z-.2,z+s*.6,r,s*.2)
    t.ob('cakil',4);t2.ob('cakil2',4)
def zemz(x,y):   # terasın dışında dağ yamacı
    dx=max(0,abs(x)-34);dy=max(0,-34-y);d=math.hypot(dx,dy) if y<84 else math.hypot(dx,max(0,y-150));n=noise.noise(Vector((x*.013,y*.013,3)))
    return -(d*.42+.0008*d*d if d<260 else 163+(d-260)*.12)*(1+.45*n)+ (2.2*noise.noise(Vector((x*.05,y*.05,8))) if d>1 else 0)*min(1,d/12)
def dag(r,agac,yeni):
    v=[];f=[];X=[-1500+i*60 for i in range(22)]+[-190+i*5 for i in range(77)]+[200+i*60 for i in range(23)];Y=[-420+i*9 for i in range(34)]+[-116+i*4 for i in range(80)]+[210+i*60 for i in range(40)]
    for y in Y:
        for x in X:v.append((x,y,zemz(x,y)-.06))
    nx=len(X);ob('dag0',v,[(j*nx+i,j*nx+i+1,j*nx+nx+i+1,j*nx+nx+i) for j in range(len(Y)-1) for i in range(nx-1)],'kaya',6,False)
    v=[];f=[]
    for j,(yy,hh,b0) in enumerate(((2300,330,-420),(3300,520,-430),(4700,760,-440))):
        n=len(v)
        for i in range(100):x=-4200+i*85;q=max(0,noise.noise(Vector((i*.16,j*5.,3)))*.8+noise.noise(Vector((i*.5,j*5.,6)))*.25+.45)*hh;v+=[(x,yy,b0-60),(x,yy,b0+q)]
        for i in range(99):b=n+2*i;f.append((b,b+2,b+3,b+1))
    ob('dag',v,f,'tepe',9);t=T();t2=T()
    for _ in range(2300):
        x,y=r.uniform(-130,130),r.uniform(-150,100);dx,dy=abs(x)-33,-33-y
        if (dx<0 and dy<0) or math.hypot(x,y-84)<74:continue
        s=r.uniform(.3,1.7);z=zemz(x,y);tirtik(t if r.random()<.6 else t2,x,x+s*1.4,y,y+s,z-.5,z+s*.55,r,s*.2)
    t.ob('kaya',5);t2.ob('tas2',5);t=T()
    for _ in range(agac):
        x,y=r.uniform(-210,210),r.uniform(-230,140)
        if zemz(x,y)>-14 or (x-66)**2+(y+100)**2<34**2:continue
        z=zemz(x,y)-.3;h=r.uniform(2.4,5);t.torna([(.12,z),(.12,z+h*.3),(h*.28,z+h*.38),(h*.36,z+h*.58),(h*.26,z+h*.85),(.1,z+h)],x,y,10,lambda a,q:1+.14*sin(4*a+q*3+x))
    t.ob('selvi',7,False)
def teras(yeni,r,sunak=True):
    T().kutu(-34,34,-34,14,-3,-.02).ob('kaya2' if not yeni else 'tas2',1);t=T()
    y=-33.6
    while y<8:   # taş döşeme
        g=r.uniform(1.,1.6);x=-33.6+r.random()
        while x<33:
            w=r.uniform(1.2,2.6)
            if yeni or r.random()<.38*(1 if y>-24 else .4):t.kutu(x+.03,min(33.8,x+w-.03),y+.03,y+g-.03,-.1,.03+.02*r.random())
            x+=w
        y+=g
    t.ob('yer' if yeni else 'tas2',1)
    t=L()   # heykellerin kaidesi
    for i in range(18):
        for j in range(3):
            if yeni or r.random()>.10:t.kutu(-17.6+i*1.955+.015,-17.6+(i+1)*1.955-.015,-3.6-(2-j)*.55,4,j*ZP/3+.01,(j+1)*ZP/3-.01)
    t.ob('tas',2)
    t=T()   # sunak platformu
    for k in range(6 if yeni else 5):q=6.2-k*.62;t.kutu(-q,q,-27-q,-27+q,k*.36+.004,(k+1)*.36)
    if sunak:t.ob('tas',3)
    for s2 in(-1,1):   # iki yanda ata kabartmaları
        t=L();g=T()
        for i in range(12):
            y=-22+i*2.0;x=s2*24;t.kutu(x-.55,x+.55,y-.75,y+.75,0,.5)
            if yeni or i%4==1:
                h=2.9;t.kutu(x-.16,x+.16,y-.68,y+.68,.5,.5+h);X=x-s2*.16;u=lambda a,b,c,d:g.kutu(*sorted((X,X-s2*.06)),y+a,y+b,.5+c,.5+d);u(-.22,.22,.2,1.7);u(-.14,.14,1.72,2.1);u(-.18,.18,2.1,2.5);u(.2,.42,.9,1.6)
            elif i%2:t.kutu(x-s2*.6-.7,x-s2*.6+.7,y-.6,y+.6,.0,.28)
        t.ob('tas2',12);g.ob('tas',12)
def heykeller6(mod,r,detay=True):
    """mod: tam / bassiz / dusuk (1881) / bugun"""
    for i,(x,t) in enumerate(zip(XT,TUR)):
        yk=0 if mod in('tam','bassiz') else (1 if i!=3 else 2);govde(x,.6,ZP+ZT[i],20+i,t,yk)
        if mod=='tam':koy(bas(t,1.02),x,.85,ZP+ZT[i]+6.2,30+i)
        elif mod=='bugun':koy(bas(t,1.0),x+r.uniform(-.4,.4),-7.2+.5*sin(i*2),0.12,30+i,r.uniform(-.25,.25));T().kutu(x-1.1,x+1.1,-8.3,-6.0,0,.14).ob('tas2',2)
        elif mod=='dusuk':koy(bas(t,1.0),x+(-1.2,.9,-.4,1.3,.3)[i],(-6.6,-8.6,-7.2,-10.2,-6.4)[i],(.05,.25,-.1,.2,.0)[i],30+i,(.6,-.9,.3,2.1,-.5)[i],((.45,.2),(1.35,.1),(-.25,.35),(-1.3,.2),(.3,-.5))[i])
    for s2 in(-1,1):
        b=mod in('tam',);bb_=mod!='bassiz'
        kartal(s2*12.2,.6,ZP,36+(s2>0),mod in('tam','bassiz') or s2<0);aslan(s2*15.2,.6,ZP,38+(s2>0),mod in('tam','bassiz') or s2>0)
    if mod in('dusuk','bugun'):
        t=T()
        for _ in range(170 if mod=='dusuk' else 90):x,y=r.uniform(-19,19),r.uniform(-12,-4.6);s=r.uniform(.15,.75);tirtik(t,x,x+s*1.4,y,y+s,0,s*.7,r,s*.12)
        t.ob('tas2',13)
def halk6(P,pid=90):
    for i,(x,y,z,g,*k) in enumerate(P):figur(x,y,z,1.70,('k1','k2','k3','k4')[i%4],pid+i%6,g,False,(k[0] if k else (.4,0)))
def sunak_atesi(z=2.17):
    T().kutu(-1.2,1.2,-28.2,-25.8,z,z+1.0).kutu(-1.35,1.35,-28.35,-25.65,z+1.,z+1.15).ob('tas',3);t=T();[kapsul(t,(-.7*cos(k),-27-.7*sin(k),z+1.2),(.7*cos(k),-27+.7*sin(k),z+1.35),.09,.09,8) for k in(0,1.,2.1)];t.ob('ahsap',70);t=T()
    for i in range(7):a=i*2.4;t.torna([(.22,z+1.2),(.26,z+1.5),(.13,z+2.0+.1*(i%3)),(.004,z+2.6+.2*(i%2))],.35*cos(a)*(i>0),-27+.35*sin(a)*(i>0),9)
    t.ob('kor',70,False)
import bugun as bb
def gezginler(n,r):
    for i in range(n):
        x,y=r.uniform(-17,17),r.uniform(-19,-10);bb.turist(x,y,.03,i,pi+r.uniform(-.9,.9))
G6=dict(gunes=(.42,-.78,.50),guc=4.4,gg=.85)
ZB=ZP+6.2;NK=dict(kral=(XT[0],-.2,ZB+1.),tanrica=(XT[1],-.2,ZB+1.),zeus=(0,-.2,ZB+1.7),apollon=(XT[3],-.2,ZB+1.),herakles=(XT[4],-.2,ZB+1.),kartal=(12.2,-.2,6.3),aslan=(15.2,-.7,5.6),aslan0=(-15.2,-.7,5.6),alt=(2.2,-2.0,ZP+.55),ust=(2.2,-2.,ZB+.55+2.8),basyer=(XT[2],-8,1.),govde=(XT[1],-.2,6.),tepe=(0,84,51),sunak=(0,-27,3.),yer=(0,-7,.5))
r=R6
if ad in('R6','B6','N6','D6'):
    kam((9.2,-31.5,7.2),(.5,1.,7.6),31);yeni=ad in('N6','D6');teras(yeni,random.Random(1),False);tepe(yeni,random.Random(2));dag(random.Random(3),0,yeni);heykeller6({'R6':'bugun','B6':'dusuk','N6':'bassiz','D6':'tam'}[ad],random.Random(4))
    if ad=='R6':
        for i,(x,y,g) in enumerate(((-6.4,-13,.3),(-5.3,-13.4,-.2),(3.2,-14.5,.2),(8.8,-12.2,-.4),(10.2,-12.8,.1),(-12,-10.5,.4),(.6,-19,.0),(1.7,-19.5,-.2))):bb.turist(x,y,.03,i,pi+g)
    if ad=='B6':bb.turist(-3.6,-13.5,.03,5,pi-.4);bb.turist(-1.9,-14.4,.03,19,pi+.1)
    if yeni:halk6([(-7.5,-12,.03,3.0),(-6.3,-12.6,.03,2.6),(-1.2,-15,.03,3.2,(.8,-.1)),(4.6,-12.5,.03,3.4),(5.8,-13.,.03,2.9),(11.,-11.,.03,3.6),(-12.5,-14,.03,2.7),(1.,-20,.03,3.1),(9.,-19.,.03,3.3)])
    bitir(NK,**G6)
elif ad=='K6':
    kam((-3.4,-10.6,5.6),(-2.3,.6,8.3),33);teras(True,random.Random(1),False);tepe(True,random.Random(2),6500);heykeller6('tam',random.Random(4));halk6([(-5.4,-6.8,.03,3.4,(.8,.3)),(-3.9,-7.2,.03,2.9)]);bitir(NK,**G6,YOL=(lambda u:((-9.6+16.4*u,-11.2-.6*sin(pi*u),5.5),(-8.6+17.2*u,.6,8.3+.4*sin(pi*u)),33)) if len(sys.argv)>4 else None)
elif ad=='A6':
    kam((7.6,-43.5,6.6),(-.6,-12,6.3),33);teras(True,random.Random(1));tepe(True,random.Random(2));heykeller6('tam',random.Random(4));sunak_atesi();P=[(-2.6,-28.4,2.2,1.9,(.9,.2)),(2.3,-25.6,2.2,-1.2,(.6,.5))]
    q=random.Random(8)
    for _ in range(46):
        x,y=q.uniform(-16,14),q.uniform(-38,-12)
        if abs(x)<6.6 and -33.6<y<-20.4 or (x>4 and y<-32):continue
        P.append((x,y,.03,math.atan2(-(x-0),(y+27))+pi+q.uniform(-.4,.4) if 0 else math.atan2(x,-(y+27))+(pi if 0 else 0),((.4,0),(.8,.1),(.6,.5))[q.randrange(3)]))
    halk6(P);t=T();c=T()   # sofralar
    for x,y in((-10.5,-33),(-12.,-24),(10.5,-25)):
        t.kutu(x-1.5,x+1.5,y-.5,y+.5,.62,.72);[t.kutu(x+a*1.3-.06,x+a*1.3+.06,y+b*.4-.06,y+b*.4+.06,0,.62) for a in(-1,1) for b in(-1,1)]
        for i in range(5):c.torna([(.05,.72),(.15,.80),(.18,.90)],x-1.2+i*.6,y+.1*(i%2),10)
        c.torna([(.12,.72),(.22,.95),(.10,1.2),(.13,1.28)],x+.3,y-.25,12)
    t.ob('ahsap',63);c.ob('altin',63,False);isik((0,-27,5.4),500,.5,(1,.5,.18));bitir(dict(NK,ates=(0,-27,3.9)),**G6)
elif ad=='H6':
    kam((5.2,-24.5,4.3),(.2,-8,4.0),27);teras(True,random.Random(1),False);tepe(True,random.Random(2));heykeller6('tam',random.Random(4));t=T();c=T();c2=T();P=[]
    for j,(x,y) in enumerate(((-4.6,-13.2),(1.6,-13.6),(-1.4,-18.2),(6.6,-14.6))):
        t.kutu(x-1.9,x+1.9,y-.5,y+.5,.72,.82);[t.kutu(x+a*1.65-.06,x+a*1.65+.06,y+b*.38-.06,y+b*.38+.06,0,.72) for a in(-1,1) for b in(-1,1)]
        for i in range(6):c.torna([(.05,.82),(.15,.90),(.18,1.0)],x-1.5+i*.6,y+.12*(-1)**i,12)
        c2.torna([(.12,.82),(.24,1.05),(.10,1.32),(.13,1.42)],x+.3,y+.05,14);c2.torna([(.10,.82),(.20,1.0),(.08,1.2),(.11,1.28)],x-1.0,y,14)
        for i in range(3):P.append((x-1.2+i*1.2,y+.95,.03,.15*(i-1),((.75,.2),(.5,.5),(.8,-.1))[(i+j)%3]))
        for i in range(2):P.append((x-.7+i*1.5,y-1.0,.03,pi+.2*(i-.5),((.6,.4),(.8,.0))[(i+j)%2]))
    halk6(P+[(-8.5,-10.5,.03,.4),(8.9,-10.8,.03,-.5),(-7.8,-10.2,.03,-.8)]);t.ob('ahsap',63);c.ob('altin',63,False);c2.ob('kiremit',63,False);bitir(NK,**G6)
elif ad=='C6':
    # tepenin kesiti: y=84 düzlemi; kamera önden
    kam((0,-62,20),(0,84,21),50);r=random.Random(5);cy=84;v=[];f=[];N=60;H=50;R0=74
    pr=[(-R0+2*R0*i/N,H*max(0,1-abs(-1+2*i/N))) for i in range(N+1)]
    v=[(x,cy,z) for x,z in pr]+[(x,cy,-.01) for x,_ in pr];f=[(i,i+1,N+2+i,N+1+i) for i in range(N)];ob('kesit',v,f,'cakil2',80);T().kutu(-160,160,cy-.0,cy+40,-90,-.02).ob('kaya2',81);t=T();t2=T()
    for _ in range(4200):
        x=r.uniform(-R0,R0);zm=H*(1-abs(x)/R0);z=r.uniform(.2,max(.3,zm-.4));s=r.uniform(.35,1.1)
        if abs(x)<5.2 and z<6.2:continue
        if z+s<zm+.3:tirtik(t if r.random()<.5 else t2,x-s*.6,x+s*.6,cy-.25,cy+.3,z-s*.3,z+s*.35,r,s*.18)
    t.ob('cakil',82);t2.ob('tas',82);t=T()
    for _ in range(420):x,z=r.uniform(-60,60),r.uniform(-60,-2);s=r.uniform(.5,2.2);tirtik(t,x-s,x+s,cy-.2,cy+.2,z-s*.35,z+s*.35,r,s*.2)
    t.ob('kaya',83);T().kutu(-4.6,4.6,cy-.3,cy+.1,.0,5.2).ob('koyu',84);t=T()   # varsayılan oda: yalnız boş karanlık bir çerçeve
    for a in((-5.2,-4.61,0,5.2),(4.61,5.2,0,5.2),(-5.35,5.35,5.21,5.95)):t.kutu(a[0],a[1],cy-.4,cy+.1,a[2],a[3])
    t.ob('mermer',84);v=[];f=[]
    for i in range(41):
        x=-R0+2*R0*i/40;v+=[(x,cy,H*(1-abs(x)/R0)),(x*.0 if 0 else x*(1-.0),cy+30,H*max(0,(1-math.hypot(x,30)/R0)))]
    f=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(40)];ob('arka',v,f,'cakil',4,False);t=T()
    # heykel terası solda küçük ölçekte (doğu terası kesitte yandan görünür)
    for s2 in(-1,1):T().kutu(*sorted((s2*74,s2*98)),cy-6,cy+20,-2,.0).ob('tas2',85);[figur(s2*(76+2.5*i),cy-3+i*4,0,8.6,'heykel',86,-s2*pi/2+pi,True) for i in range(2)]
    bitir(dict(oda=(0,cy,2.8),tepe=(0,cy,50),ta=(-R0,cy,.0),tb=(R0,cy,0),orta=(18,cy,22)),gunes=(.25,-.85,.5),guc=3.2,gg=1.)
elif ad in('V6','T6','U6'):
    kam((64,-112,60),(-3,24,14.5),45);S.camera.data.clip_end=20000;yeni=ad=='U6';teras(yeni,random.Random(1));tepe(yeni,random.Random(2),5200);dag(random.Random(3),420 if yeni else 170,yeni);heykeller6({'V6':'bugun','T6':'dusuk','U6':'tam'}[ad],random.Random(4))
    if ad=='V6':
        gezginler(34,random.Random(5));t=T();q=random.Random(6);P=[(70,-96),(56,-78),(47,-60),(41,-42),(36,-26),(30,-16)]   # patika
        for (xa,ya),(xb,yb) in zip(P,P[1:]):
            for i in range(14):u=i/14;x,y=xa+(xb-xa)*u,ya+(yb-ya)*u;z=zemz(x,y);tirtik(t,x-1.3,x+1.3,y-.7,y+.7,z-.6,z+.16,q,.08);(bb.turist(x+q.uniform(-.8,.8),y,z+.16,i,q.random()*6) if q.random()<.42 else 0)
        t.ob('yer',14)
    elif ad=='T6':
        for i,(x,y) in enumerate(((-2,-15),(1.2,-16.4),(3.5,-14))):bb.turist(x,y,.03,(5,19,25)[i],pi)
    else:
        sunak_atesi();q=random.Random(9);P=[(-2.4,-28.2,2.2,1.6,(.9,.2))]
        for _ in range(150):
            x,y=q.uniform(-22,22),q.uniform(-33,-9)
            if abs(x)<6.6 and -33.6<y<-20.4:continue
            P.append((x,y,.03,q.random()*6))
        for i in range(56):   # tören yolu
            u=i/56;x,y=36+34*u+q.uniform(-1.5,1.5),-26-66*u;P.append((x,y,zemz(x,y)+.05,2.4))
        halk6(P)
    bitir(NK,gunes=(.45,-.70,.55),guc=4.3,gg=.8,YOL=(lambda u:((64-52*u,-112+77*u,60-49*u),(-3+3.5*u,24-22*u,14.5-9*u),45-9*u)) if len(sys.argv)>4 else None)
