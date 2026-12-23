"""Bölüm 6 · Bergama. V7 bugün geniş, U7 MÖ 170 geniş, R7 bugün sunak temeli, B7 1878 kazı, D7 sunak tamam, K7 kabartma yakın, S7 tiyatro, A7 Athena tapınağı ve kütüphane.
Bakış batıdan doğuya: +x güney, +y doğu. Sunağın merdiveni (batı) kameraya bakar."""
from sahne import *
RR=random.Random(707);rad=math.radians
M['tuf']=mat('tuf',(.60,.50,.38),.9,o=.7);M['tuf2']=mat('tuf2',(.50,.41,.31),.9,o=.9);M['ot']=mat('ot',(.42,.48,.18),.95,o=.05);M['kaya']=mat('kaya',(.55,.47,.35),.95,o=.3);M['mavi']=mat('mavi',(.12,.21,.34),.9,o=.6);M['oturma']=mat('oturma',(.86,.78,.62),.95,o=.2);M['kir']=mat('kir',(.60,.46,.30),.95,o=.5);M['mermer']=mat('mermer',(.86,.80,.69),o=.8);M['kor']=mat('kor',(.98,.42,.08),.6);M['altin']=mat('altin',(.90,.62,.16),.35);M['kirmizi']=mat('kirmizi',(.60,.16,.10),o=.6);M['dos']=mat('dos',(.70,.63,.50),.95,o=.35);M['celik']=mat('celik',(.45,.48,.50),.4)
def karis(ad_,c1,c2,olcek):
    m=mat(ad_,c1,.95,o=1);n=m.node_tree.nodes
    for x in n:
        if x.type=='TEX_NOISE':x.inputs['Scale'].default_value=olcek;x.inputs['Detail'].default_value=5
        if x.type=='VALTORGB':e=x.color_ramp.elements;e[0].position=.44;e[1].position=.56;e[0].color=(*c1,1);e[1].color=(*c2,1)
    M[ad_]=m
karis('yamac',(.62,.53,.30),(.42,.46,.19),.05);karis('yamac2',(.60,.50,.30),(.45,.47,.20),.3)
def tirtik(t,x0,x1,y0,y1,z0,z1,r,e=.03):
    n=len(t.v);t.v+=[(x+r.uniform(-e,e),y+r.uniform(-e,e),z+r.uniform(-e,e)*.6) for z in(z0,z1) for y in(y0,y1) for x in(x0,x1)];t.f+=[tuple(n+i for i in q) for q in((0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5))]
def ion(t,x,y,z,h,r,k=20,yon=0):   # İon sütunu; yon 0: ön yüz -Y
    t.torna([(r*1.42,z),(r*1.42,z+r*.25),(r*1.18,z+r*.40),(r*1.30,z+r*.58),(r*1.02,z+r*.75)],x,y,k);t.torna([(r,z+r*.75),(r*.97,z+h*.5),(r*.85,z+h-r*1.25),(r*1.05,z+h-r*1.0)],x,y,k,(lambda a,q:1-.055*abs(sin(k*a/4))) if k>12 else None)
    g=r*1.2;a,b=(g*1.25,g) if yon==0 else (g,g*1.25);t.kutu(x-a,x+a,y-b,y+b,z+h-r*.42,z+h-r*.2).kutu(x-g*1.15,x+g*1.15,y-g*1.1,y+g*1.1,z+h-r*.2,z+h)
    for s in(-1,1):   # sarmal başlık
        n=len(t.v);K=12;R=r*.50;cx=s*g*1.12
        for d in(-g*.95,g*.95):
            for i in range(K):
                p=2*pi*i/K;u=cx+R*cos(p);t.v.append((x+u,y+d,z+h-r*.72+R*sin(p)) if yon==0 else (x+d,y+u,z+h-r*.72+R*sin(p)))
        t.f+=[tuple(n+i for i in range(K)),tuple(n+K+i for i in reversed(range(K)))]+[(n+i,n+(i+1)%K,n+K+(i+1)%K,n+K+i) for i in range(K)]
def dor(t,x,y,z,h,r,k=16):t.torna([(r,z),(r*.96,z+h*.45),(r*.78,z+h-r*.95),(r*.80,z+h-r*.85),(r*1.25,z+h-r*.45),(r*1.28,z+h-r*.38)],x,y,k,(lambda a,q:1-.05*abs(sin(k*a/2))) if k>14 else None);t.kutu(x-r*1.35,x+r*1.35,y-r*1.35,y+r*1.35,z+h-r*.38,z+h)
# --- kabartma figürleri: (x,z) düzleminde eklemler, duvar y=0, dışarı -Y
def tel(t,P,r0,r1,K=9):
    for i,(p,q) in enumerate(zip(P,P[1:])):a=r0+(r1-r0)*i/(len(P)-1);b=r0+(r1-r0)*(i+1)/(len(P)-1);kapsul(t,p,q,a,b,K)
def tanri(t,x,y,z,s=1.,yon=1,etek=True,kanat=False,silah='mizrak',K=9,bak=0):
    J=lambda a,b,c=0:(x+yon*a*s,y-.16*s-c*s,z+b*s);B=[]
    hip,gog,bas_=J(0,1.10,.05),J(.12,1.62,.10),J(.24,1.98,.16)
    tel(t,[hip,J(.05,1.30,.07),gog],.17*s,.22*s,K+3);kapsul(t,gog,J(.18,1.86,.12),.09*s,.07*s,K)
    kapsul(t,J(-.10,1.72,.08),J(.32,1.70,.14),.12*s,.12*s,K);kapsul(t,J(-.12,1.10,.04),J(.12,1.08,.10),.15*s,.15*s,K);kapsul(t,J(.02,1.58,.20),J(.22,1.60,.24),.11*s,.10*s,K)
    for q in range(7):kapsul(t,J(.24-.13*math.cos(q*.5),2.0+.13*sin(q*.5),.14),J(.12-.16*math.cos(q*.45),1.98-.05*q+.12,.12),.05*s,.04*s,6)
    n=len(t.v);t.torna([(.004,-.15),(.09,-.12),(.115,-.02),(.12,.06),(.085,.14),(.004,.17)],0,0,K+4);t.v[n:]=[(bas_[0]+a*s,bas_[1]+b*s,bas_[2]+c*s) for a,b,c in t.v[n:]]
    kapsul(t,(bas_[0]+yon*.09*s,bas_[1]-.05*s,bas_[2]),(bas_[0]+yon*.15*s,bas_[1]-.06*s,bas_[2]-.02*s),.03*s,.02*s,6)
    tel(t,[J(.07,1.08,.10),J(.46,.72,.20),J(.58,.06,.12)],.13*s,.07*s,K);kapsul(t,J(.56,.05,.12),J(.78,.03,.14),.06*s,.05*s,K)
    tel(t,[J(-.06,1.08,.02),J(-.30,.60,.06),J(-.66,.08,.02)],.13*s,.065*s,K);kapsul(t,J(-.68,.05,.02),J(-.50,.02,.05),.06*s,.04*s,K)
    tel(t,[J(-.06,1.74,.10),J(-.42,1.78,.18),J(-.30,2.12,.20)],.085*s,.05*s,K);tel(t,[J(.28,1.72,.14),J(.62,1.50,.24),J(.96,1.56,.26)],.085*s,.05*s,K)
    if silah=='mizrak':kapsul(t,J(-.75,2.22,.20),J(1.05,1.42,.28),.022*s,.022*s,6)
    elif silah=='mesale':kapsul(t,J(-.36,2.0,.2),J(-.10,2.2,.2),.03*s,.05*s,6)
    if silah!='yok':
        n=len(t.v);t.torna([(.004,0),(.24,.02),(.30,.05),(.10,.09),(.004,.10)],0,0,16);t.v[n:]=[(J(.86,1.50)[0]+a*s,y-.34*s-c*s,z+(1.50+b)*s) for a,b,c in t.v[n:]]
    if etek:   # savrulan elbise kıvrımları
        for i in range(11):
            u=i/10;a0=-.15+.32*u;kapsul(t,J(a0,1.16,.10+.05*sin(u*pi)),J(-.62+1.02*u,.22+.10*abs(u-.4),.10+.10*sin(u*pi)),.045*s,.075*s,7)
        for i in range(5):kapsul(t,J(-.16+.03*i,1.52-.07*i,.02),J(-.62-.07*i,1.30-.17*i,.02),.05*s,.03*s,6)
    if kanat:
        for i in range(8):kapsul(t,J(-.08,1.70-.03*i,-.02),J(-.95+.05*i,2.18-.20*i,-.03),.06*s,.035*s,6)
def dev(t,x,y,z,s=1.,yon=1,yilan=True,K=9):   # düşen dev, bacakları yılan
    J=lambda a,b,c=0:(x+yon*a*s,y-.16*s-c*s,z+b*s)
    tel(t,[J(0,.52,.08),J(-.10,.80,.12),J(-.22,1.12,.14)],.18*s,.24*s,K+3);kapsul(t,J(-.24,1.18,.14),J(-.32,1.36,.16),.09*s,.08*s,K);b=J(-.38,1.50,.18)
    kapsul(t,J(-.42,1.24,.12),J(.0,1.20,.18),.13*s,.13*s,K);kapsul(t,J(-.12,.52,.06),J(.14,.52,.12),.17*s,.17*s,K);kapsul(t,J(-.32,1.06,.26),J(-.10,1.04,.28),.12*s,.11*s,K);kapsul(t,J(-.14,.74,.26),J(-.06,.90,.27),.09*s,.09*s,K)
    for q in range(9):kapsul(t,J(-.38+.13*math.cos(q*.42),1.54+.12*sin(q*.42),.18),J(-.40+.22*math.cos(q*.42+.3),1.52+.20*sin(q*.42+.3),.17),.05*s,.03*s,6)
    [kapsul(t,J(-.36+.03*q,1.40,.26),J(-.34+.05*q,1.24,.30),.035*s,.02*s,6) for q in range(-1,3)]
    n=len(t.v);t.torna([(.004,-.16),(.10,-.12),(.125,-.02),(.135,.06),(.10,.14),(.004,.18)],0,0,K+4,lambda a,q:1+.08*sin(6*a+q*30));t.v[n:]=[(b[0]+p*s,b[1]+q*s,b[2]+c*s) for p,q,c in t.v[n:]]
    tel(t,[J(-.40,1.22,.16),J(-.72,1.42,.24),J(-.60,1.84,.24)],.09*s,.05*s,K);tel(t,[J(-.02,1.20,.18),J(.22,.80,.28),J(.44,.42,.22)],.09*s,.05*s,K)
    if yilan:
        for q in(0,1):
            P=[]
            for i in range(17):
                u=i/16;an=u*7.2+q*.8;R=.44*(1-u*.62);cx,cz=(.62,.52) if q==0 else (-.62,.42);P.append(J(cx*min(1,u*3)+R*cos(an+pi*q)*min(1,u*3),cz*min(1,u*3)+.52*(1-min(1,u*3))+R*sin(an)*min(1,u*3)*.85,.10+.06*sin(an*2)))
            tel(t,P,.125*s,.05*s,K);kapsul(t,P[-1],(P[-1][0]+yon*.16*s,P[-1][1]-.03*s,P[-1][2]+.06*s),.075*s,.045*s,7)
    else:tel(t,[J(.05,.5,.1),J(.52,.60,.2),J(.70,.06,.14)],.13*s,.07*s,K);tel(t,[J(-.05,.46,.05),J(-.44,.22,.12),J(-.95,.10,.08)],.13*s,.06*s,K)
def yontu(t,m,pid,vx=.021):   # parçaları tek mermer yontuya kaynaştır
    o=t.ob(m,pid,False);q=o.modifiers.new('r','REMESH');q.mode='VOXEL';q.voxel_size=vx;q.use_smooth_shade=True;q=o.modifiers.new('s','SMOOTH');q.factor=.5;q.iterations=5
def firiz(Lg,r,K=6,s=1.):   # yerel eksen: x boyunca, y=0 duvar, dışarı -Y, z tabanı 0; yükseklik 2,3
    t=L();x=.75;i=0
    while x<Lg-.6:
        y=1 if r.random()<.6 else -1
        if i%3==1:dev(t,x,0,.03,s,y,r.random()<.75,K)
        else:tanri(t,x,0,.03,s,y,r.random()<.7,r.random()<.35,r.choice(('mizrak','mesale','mizrak')),K)
        x+=r.uniform(1.25,1.5);i+=1
    return t
# --- sunak: merkez (0,0), taban z=0
PW,PD,PH=17.8,16.7,5.9;MX=9.9;MY=-7.4   # yarı en, yarı derinlik, kaide boyu, merdiven yarı eni, üst sahanlık
def kenarlar():return [((-PW,-PD),(-MX,-PD)),((MX,-PD),(PW,-PD)),((PW,-PD),(PW,PD)),((PW,PD),(-PW,PD)),((-PW,PD),(-PW,-PD)),((-MX,-PD),(-MX,MY)),((MX,MY),(MX,-PD))]
def sunak(o=(0,0,0),K=5,det=True,p=30):
    ox,oy,oz=o;C=lambda t:t.tasi(ox,oy,oz,0);r=random.Random(3)
    t=L()   # beş basamaklı taban
    for i in range(5):d=1.7-.34*i;t.kutu(-PW-d,PW+d,-PD-d,PD+d,i*.25,(i+1)*.25)
    C(t).ob('mermer',p);z0=1.25;t=L();d=L()
    for x0,x1,y0,y1 in((-PW,-MX,-PD,PD),(MX,PW,-PD,PD),(-MX,MX,MY,PD)):
        t.kutu(x0,x1,y0,y1,z0,z0+1.05).kutu(x0,x1,y0,y1,PH-.35,PH)   # orthostat ve üst silme
        d.kutu(x0+.12,x1-.12,y0+.12 if y0==-PD else y0,y1-.12,z0+1.05,PH-.35)
    for (xa,ya),(xb,yb) in kenarlar()[:5]:   # taşkın silmeler ve diş sırası
        Lg=math.hypot(xb-xa,yb-ya);a=math.atan2(yb-ya,xb-xa);q=L();q.kutu(-.15,Lg+.15,-.16,.1,z0+.9,z0+1.08).kutu(-.36,Lg+.36,-.36,.1,PH-.22,PH-.02).kutu(-.2,Lg+.2,-.2,.1,PH-.36,PH-.22)
        if det:
            for i in range(int(Lg/.28)):q.kutu(i*.28,i*.28+.15,-.30,-.18,PH-.35,PH-.22)
        q.tasi(xa,ya,0,a);C(q).ob('mermer',p+1)
    C(t).ob('mermer',p+1);C(d).ob('mavi',p+2)
    for i,((xa,ya),(xb,yb)) in enumerate(kenarlar()[:5]):Lg=math.hypot(xb-xa,yb-ya);a=math.atan2(yb-ya,xb-xa);f=firiz(Lg,random.Random(20+i),K);f.tasi(xa,ya,z0+1.06,a);f.tasi(ox,oy,oz,0).ob('heykel',p+3,False)
    t=L();n=24 if det else 10   # merdiven
    for i in range(n):y=-PD-1.3+i*(PD+1.3+MY)/n;t.kutu(-MX,MX,y,MY+.01,z0*0+i*PH/n,(i+1)*PH/n-.005)
    C(t).ob('mermer',p+4)
    CH=3.1;z=PH;t=L();k=18 if det else 10;H=[]
    def sira(xa,ya,xb,yb,n,yon):
        for i in range(n):u=i/(n-1);H.append((round(xa+(xb-xa)*u,2),round(ya+(yb-ya)*u,2),yon))
    e=.75;sira(-PW+e,-PD+e,-MX-e*.6,-PD+e,5,0);sira(MX+e*.6,-PD+e,PW-e,-PD+e,5,0);sira(-PW+e,-PD+e,-PW+e,PD-e,18,1);sira(PW-e,-PD+e,PW-e,PD-e,18,1);sira(-PW+e,PD-e,PW-e,PD-e,19,0);sira(-MX-e*.6,-PD+e,-MX-e*.6,MY+.6,6,1);sira(MX+e*.6,-PD+e,MX+e*.6,MY+.6,6,1);sira(-MX+1.2,MY+.6,MX-1.2,MY+.6,11,0)
    for j,(x,y,yn) in enumerate(dict.fromkeys(H)):ion(t,x,y,z,CH,.24,k,yn)
    C(t).ob('mermer',p+5)
    t=L();w=2.6   # sütunların arkasındaki duvar
    t.kutu(-PW+w,-PW+w+.5,-PD+w,PD-w,z,z+CH).kutu(PW-w-.5,PW-w,-PD+w,PD-w,z,z+CH).kutu(-PW+w,PW-w,PD-w-.5,PD-w,z,z+CH).kutu(-PW+w,-MX-w+.6,-PD+w,-PD+w+.5,z,z+CH).kutu(MX+w-.6,PW-w,-PD+w,-PD+w+.5,z,z+CH)
    t.duvar(-MX-1.6,MX+1.6,z,z+CH,[(-8+i*3.3,-6.4+i*3.3,z,z+2.7) for i in range(5)],MY+2.7,MY+3.1)
    for s in(-1,1):t.kutu(*sorted((s*(MX+2.),s*(MX+2.4))),-PD+w,MY+3.1,z,z+CH)
    C(t).ob('duvar',p+6)
    z1=z+CH;t=L();G=lambda x0,x1,y0,y1,zz=z1:t.kutu(x0,x1,y0,y1,zz,zz+.42).kutu(x0-.12,x1+.12,y0-.12,y1+.12,zz+.42,zz+.52).kutu(x0-.30,x1+.30,y0-.30,y1+.30,zz+.62,zz+.80).kutu(x0,x1,y0,y1,zz+.52,zz+.62)
    G(-PW+.4,-PW+3.3,-PD+.4,PD-.4);G(PW-3.3,PW-.4,-PD+.4,PD-.4,z1+.003);G(-PW+.4,PW-.4,PD-3.3,PD-.4,z1+.006);G(-PW+.4,-MX-.1,-PD+.4,-PD+3.3,z1+.009);G(MX+.1,PW-.4,-PD+.4,-PD+3.3,z1+.012);G(-MX-2.9,-MX-.1,-PD+.4,MY+3.2,z1+.015);G(MX+.1,MX+2.9,-PD+.4,MY+3.2,z1+.018);G(-MX-.1,MX+.1,MY+.25,MY+3.2,z1+.021)
    if det:
        for i in range(120):x=-PW+.5+i*(2*PW-1)/119;[t.kutu(x-.06,x+.06,y0-.22,y0,z1+.5,z1+.61) for y0 in ((-PD+.4,) if abs(x)>MX else (MY+.25,))]
    C(t).ob('mermer',p+7)
    r=random.Random(5);zt=z1+.82   # çatı heykelleri
    P=[(-PW+1,-PD+1),(-MX-1,-PD+1),(MX+1,-PD+1),(PW-1,-PD+1),(-PW+1,PD-1),(PW-1,PD-1)]+[(s*(PW-1),y) for s in(-1,1) for y in(-9,-2,5,11)]+[(x,MY+.9) for x in(-7,-3.5,0,3.5,7)]
    for i,(x,y) in enumerate(P):T().kutu(ox+x-.4,ox+x+.4,oy+y-.4,oy+y+.4,oz+zt-.03,oz+zt+.18).ob('mermer',p+8);figur(ox+x,oy+y,oz+zt+.18,1.75,'heykel',p+8,r.uniform(-.4,.4),True,(r.choice((.5,.9)),-.3))
    C(L().kutu(-3.6,3.6,1.5,5,PH,PH+1.7)).ob('mermer',p+9)
KOZ=random.Random(9)
def temel(o=(0,0,0),pid=30,dal=True,r=None):   # bugünkü temel: çevrede basamak kalıntısı, içte ızgara duvarlar ve toprak dolgu
    ox,oy,oz=o;r=r or random.Random(4);t=L()
    for i in range(4):
        d=1.7-.42*i;h=.27
        for (xa,ya,xb,yb) in((-PW-d,-PD-d,PW+d,-PD-d),(PW+d,-PD-d,PW+d,PD+d),(PW+d,PD+d,-PW-d,PD+d),(-PW-d,PD+d,-PW-d,-PD-d)):
            Lg=math.hypot(xb-xa,yb-ya);a=math.atan2(yb-ya,xb-xa);u=0;q=L()
            while u<Lg:
                w=r.uniform(.8,1.5)
                if r.random()>(.03,.10,.26,.45)[i]:tirtik(q,u,min(Lg,u+w)-.03,0,.9,i*h,(i+1)*h,r,.025)
                u+=w
            q.tasi(xa,ya,0,a);t.f+=[tuple(e+len(t.v) for e in f) for f in q.f];t.v+=q.v
    t.tasi(ox,oy,oz,0).ob('tuf',pid);t=L()
    for i in range(12):   # ızgara duvar tepeleri
        x=-PW+1.6+i*(2*PW-3.2)/11;y=-PD+1.2
        while y<PD-1.2:
            w=r.uniform(.9,1.6)
            if r.random()>.22:tirtik(t,x-.45,x+.45,y,y+w-.04,.4,1.35+r.uniform(-.15,.45),r,.04)
            y+=w
    for j in range(10):
        y=-PD+1.6+j*(2*PD-3.2)/9;x=-PW+1.2
        while x<PW-1.2:
            w=r.uniform(.9,1.6)
            if r.random()>.30:tirtik(t,x,x+w-.04,y-.4,y+.4,.4,1.28+r.uniform(-.15,.4),r,.04)
            x+=w
    t.tasi(ox,oy,oz,0).ob('tuf2',pid+1);v=[];f=[];N=34
    for j in range(N+1):
        for i in range(N+1):x=-PW+1+(2*PW-2)*i/N;y=-PD+1+(2*PD-2)*j/N;v.append((ox+x,oy+y,oz+.95+.35*noise.noise(Vector((x*.2,y*.2,3)))))
    f=[(j*(N+1)+i,j*(N+1)+i+1,(j+1)*(N+1)+i+1,(j+1)*(N+1)+i) for j in range(N) for i in range(N)];ob('dolgu',v,f,'yamac2',6,False)
def fistik(x,y,z,h,pid=7,s=1.,r=KOZ):   # şemsiye çam
    t=T();kapsul(t,(x,y,z-.3),(x+.5*s,y,z+h*.55),.42*s,.30*s,10)
    for k in range(6):a=k*1.05+.3;kapsul(t,(x+.5*s,y,z+h*.53),(x+.5*s+2.9*s*cos(a),y+2.9*s*sin(a),z+h*.74),.16*s,.09*s,7)
    t.ob('ahsap',36);t=T()
    for k in range(13):a=k*2.4;R=3.5*s*math.sqrt(k/13);q=2.1*s*r.uniform(.85,1.15);Z=z+h*(.76+.10*(1-(k/13)));t.torna([(q*.3,Z-q*.35),(q*.95,Z-q*.2),(q*1.05,Z+q*.1),(q*.75,Z+q*.45),(q*.3,Z+q*.62),(.01,Z+q*.66)],x+.5*s+R*cos(a),y+R*sin(a),13,lambda an,qq:1+.13*sin(5*an+qq*4+k)+.05*sin(11*an))
    t.ob('selvi',pid,False)
def agac(P,m='selvi',pid=7):
    t=T()
    for x,y,z,h in P:
        ph=x*7
        for k in range(3):q0=h*.30;X=x+h*.16*cos(ph+k*2.1);Y=y+h*.16*sin(ph+k*2.1);Zz=z+h*(.55+.08*k);t.torna([(q0*.3,Zz-q0*.6),(q0*.9,Zz-q0*.3),(q0,Zz+q0*.1),(q0*.8,Zz+q0*.55),(q0*.3,Zz+q0*.85),(.01,Zz+q0*.92)],X,Y,10,lambda a,q:1+.12*sin(4*a+q*3+ph))
        t.torna([(h*.05,z-.3),(h*.04,z+h*.5)],x,y,6)
    t.ob(m,pid,False)
def otlar(P,r,h0=.5):
    t=T()
    for x,y,z in P:
        for q in range(5):g=r.random()*6.28;h=r.uniform(.5,1.2)*h0;j=len(t.v);t.v+=[(x-.04,y,z-.03),(x+.04,y,z-.03),(x+.3*h*cos(g),y+.3*h*sin(g),z+h)];t.f.append((j,j+1,j+2))
    t.ob('ot',35)
def halk7(P):
    for i,(x,y,z,g) in enumerate(P):figur(x,y,z,1.58+.03*(i%5),('k1','k4','k2','k3','k1')[i%5],90+i%6,g,False,((.5,-.3),(-.3,.7),(.2,.2))[i%3])
import bugun as bb
def duz(R,m,r,ic=None,pus=True):   # yakın sahne zemini ve ufuk
    v=[];f=[];n=70
    for j in range(n):
        for i in range(n):x=-R+2*R*i/(n-1);y=-R*1.35+2.1*R*j/(n-1);v.append((x,y,-.03+.10*noise.noise(Vector((x*.08,y*.08,1)))-max(0,abs(x)-34)*.5-max(0,y-46)*.35))
    ob('z',v,[(j*n+i,j*n+i+1,j*n+n+i+1,j*n+n+i) for j in range(n-1) for i in range(n-1)],m,6,False)
def daglar(z0=-60):
    v=[];f=[]
    for j,(yy,hh) in enumerate(((1500,150),(2300,300))):
        n=len(v)
        for i in range(190):x=-4900+i*52;q=max(0,noise.noise(Vector((i*.12,j*5.,7)))+.42)*hh;v+=[(x,yy,-400),(x,yy,z0+q)]
        for i in range(189):b=n+2*i;f.append((b,b+2,b+3,b+1))
    ob('dag',v,f,'tepe',9);ob('ova',[(-9000,120,z0-30),(9000,120,z0-30),(9000,2400,z0-20),(-9000,2400,z0-20)],[(0,1,2,3)],'ova',8)
def tapinak(o,rot=0,pid=60,k=16,yar=1.):   # 6x10 Dor tapınağı; yerel uzun eksen x; 13 x 22 m
    ox,oy,oz=o;A,B=10.9,6.2;t=L()
    for i in range(3):d=1.0-.33*i;t.kutu(-A-d,A+d,-B-d,B+d,i*.32,(i+1)*.32)
    t.tasi(ox,oy,oz,rot).ob('mermer',pid);t=L();z=.96;h=5.3
    for i in range(10):
        for s in(-1,1):dor(t,-A+.6+i*(2*A-1.2)/9,s*(B-.6),z,h,.42,k)
    for j in range(1,5):
        for s in(-1,1):dor(t,s*(A-.6),-B+.6+j*(2*B-1.2)/5,z,h,.42,k)
    t.tasi(ox,oy,oz,rot).ob('mermer',pid+1);t=L();t.kutu(-A+3,A-3,-B+2.4,B-2.4,z,z+h).tasi(ox,oy,oz,rot).ob('duvar',pid+2)
    z+=h;t=L();t.kutu(-A+.1,A-.1,-B+.1,B-.1,z,z+.62).kutu(-A+.12,A-.12,-B+.12,B-.12,z+.62,z+1.3).kutu(-A-.45,A+.45,-B-.45,B+.45,z+1.3,z+1.55);t.tasi(ox,oy,oz,rot).ob('mermer',pid+3);t=L()
    for i in range(29):x=-A+.35+i*(2*A-.7)/28;[t.kutu(x-.2,x+.2,*sorted((s*(B-.1),s*(B-.02))),z+.62,z+1.28) for s in(-1,1)]
    for j in range(16):y=-B+.35+j*(2*B-.7)/15;[t.kutu(*sorted((s*(A-.1),s*(A-.02))),y-.2,y+.2,z+.62,z+1.28) for s in(-1,1)]
    t.tasi(ox,oy,oz,rot).ob('mavi',pid+3);z+=1.55;t=L();cati2(t,-A-.3,A+.3,-B-.1,B+.1,z,2.5,.55,.35);t.tasi(ox,oy,oz,rot).ob('kiremit',pid+4)
    t=L()
    for s in(-1,1):n=len(t.v);X=s*(A+.66);t.v+=[(X,-B-.4,z+.02),(X,B+.4,z+.02),(X,0,z+2.5)];t.f.append((n,n+1,n+2))
    t.tasi(ox,oy,oz,rot).ob('mermer',pid+3)
# --- tiyatro: 78 sıra
def tiy(o,rows=78,yik=False,pid=50,r=None,seg=1.6,r0=11.,dy=.62,dz=.462,kat=1):
    ox,oy,oz=o;t=L();r=r or random.Random(8);m=L()
    def ac(i):return rad(82 if i<26 else 72 if i<52 else 56)
    for i in range(0,rows,kat):
        R=r0+i*dy+(1.4 if i>=26 else 0)+(1.4 if i>=52 else 0);A=ac(i);n=int(2*A*R/seg)
        for k in range(n):
            a0,a1=-A+2*A*k/n,-A+2*A*(k+1)/n
            if yik and noise.noise(Vector((k/n*9,i*.16,2)))>(.30 if i<60 else .12):continue
            if yik and r.random()<.03:continue
            kama=abs(((k+.5)/n*(7 if i<52 else 6))%1-.5)>.5-.55/(2*A*R/7);z0=i*dz-(.23 if kama else 0);q=len(t.v)
            for z in(z0-.35,z0+dz*kat):RR2=R+dy*kat+.02;t.v+=[(R*sin(a0),R*cos(a0),z),(R*sin(a1),R*cos(a1),z),(RR2*sin(a1),RR2*cos(a1),z),(RR2*sin(a0),RR2*cos(a0),z)]
            t.f+=[(q+4,q+5,q+6,q+7),(q,q+1,q+5,q+4),(q+1,q+2,q+6,q+5),(q+3,q,q+4,q+7)]
    t.tasi(ox,oy,oz,0).ob('oturma',pid);w=L()   # yan istinat duvarları
    for s in(-1,1):
        for i in range(rows):
            R=r0+i*dy+(1.4 if i>=26 else 0)+(1.4 if i>=52 else 0);a=ac(i)+.8/R;R2=R+dy+(1.5 if i in(25,51) else .02);zt=(i+1)*dz+(.5 if not yik else -.1+.5*noise.noise(Vector((i*.2,s*3,5))));c0,s0=cos(a),s*sin(a);b=a+1.0/R;c1,s1=cos(b),s*sin(b);k=len(w.v)
            for z in(-6 if i<30 else -2,zt):w.v+=[(R*s0,R*c0,z),(R2*s0,R2*c0,z),(R2*s1,R2*c1,z),(R*s1,R*c1,z)]
            w.f+=[(k+4,k+5,k+6,k+7),(k,k+1,k+5,k+4),(k+1,k+2,k+6,k+5),(k+2,k+3,k+7,k+6),(k+3,k,k+4,k+7)]
            if i in(25,51):   # kat geçişindeki duvar
                a2=ac(i+1);A0=ac(i)+1.0/R
                for q in range(8):
                    u0,u1=a2+(A0-a2)*q/8,a2+(A0-a2)*(q+1)/8;k=len(w.v)
                    for z in(-2,zt+.4):w.v+=[(R2*s*sin(u0),R2*cos(u0),z),(R2*s*sin(u1),R2*cos(u1),z),((R2+1)*s*sin(u1),(R2+1)*cos(u1),z),((R2+1)*s*sin(u0),(R2+1)*cos(u0),z)]
                    w.f+=[(k+4,k+5,k+6,k+7),(k,k+1,k+5,k+4),(k+2,k+3,k+7,k+6)]
    w.tasi(ox,oy,oz,0).ob('tuf',pid+1);return ac
def tiy_zem(R,r0=11.,dy=.62,dz=.462):   # yarıçaptan oturma yüksekliği
    for i0,g in((52,2.8),(26,1.4),(0,0)):
        if R>=r0+i0*dy+g:return min(78,(R-r0-g)/dy)*dz
    return 0
def seyirci(o,n,r,seg=0,kal=.8,rr2=(0,78)):
    ox,oy,oz=o;P=[]
    for _ in range(n):
        i=r.randrange(*rr2);A=rad(80 if i<26 else 70 if i<52 else 54);R=11+i*.62+(1.4 if i>=26 else 0)+(1.4 if i>=52 else 0)+.3;a=r.uniform(-A,A);P.append((ox+R*sin(a),oy+R*cos(a),oz+(i+1)*.462,a,i))
    for c in range(5):   # oturan: gövde + baş, renge göre birleşik
        t=T();b=T();s=T()
        for x,y,z,a,i in P[c::5]:
            fx,fy=-sin(a),-cos(a);t.torna([(.20,z),(.22,z+.12),(.17,z+.42),(.20,z+.58),(.07,z+.68)],x,y,8);kapsul(t,(x,y,z+.12),(x+fx*.42,y+fy*.42,z+.10),.16,.13,6);kapsul(t,(x+fx*.42,y+fy*.42,z+.08),(x+fx*.46,y+fy*.46,z-.36),.12,.12,6);b.torna([(.01,z+.66),(.09,z+.72),(.105,z+.82),(.08,z+.91),(.01,z+.94)],x,y,8);s.torna([(.10,z+.84),(.112,z+.88),(.08,z+.95),(.01,z+.97)],x-fx*.02,y-fy*.02,8)
        t.ob(('k1','k4','k2','k3','k1')[c],90+c);b.ob('ten',90+c,False);s.ob('sac',90+c,False)
G7=dict(gunes=(-.48,-.66,.58),guc=4.2,gg=.85)
NKS=dict(orta=(0,-PD-2,0),kaide=(-14,-PD,3.6),merdiven=(0,-12,3.2),mer=(0,-10,2),sutun=(-14,-PD+.8,7.6),sag=(14,-PD,3.6),sol0=(-PW-1.7,-PD-1.9,.1),sag0=(PW+1.7,-PD-1.9,.1),ates=(0,3,PH+2.2),msol=(-MX,-PD-1.5,.2),msag=(MX,-PD-1.5,.2),agac=(-6,3,9))
def bina_arka(yeni):   # yakın sahnenin arkası: yukarıda Athena terası
    v=[(-140,44,-1),(140,44,-1),(140,60,13),(-140,60,13),(-140,150,15),(140,150,15)];ob('yam',v,[(0,1,2,3),(3,2,5,4)],'yamac2',5)
if ad in('R7','B7','D7'):
    kam((-17,-58,23),(0,-1,3.2),43);r=random.Random(12);daglar(-50)
    if ad!='D7':
        duz(60,'yamac2',r);temel(r=random.Random(4));P=[]
        for _ in range(3800):
            x,y=r.uniform(-45,45),r.uniform(-42,55);ic=abs(x)<PW+1.8 and abs(y)<PD+1.8
            if ic and (r.random()<.5 or abs(x)>PW-1 or abs(y)>PD-1):continue
            P.append((x,y,.95 if ic else 0))
        if ad=='B7':P=[p for p in P if not(abs(p[0])<PW+9 and abs(p[1])<PD+9)]
        otlar(P,r,.55);t=T()
        for _ in range(300):
            x,y=r.uniform(-40,40),r.uniform(-38,50)
            if abs(x)<PW+2 and abs(y)<PD+2:continue
            s=r.uniform(.1,.5);tirtik(t,x,x+s*1.5,y,y+s,-.1,s*.6,r,.04)
        t.ob('kaya',34)
        if ad=='R7':
            fistik(-6,3,1.,13.5,7,1.35);fistik(5.,6,1.,12,7,1.2,random.Random(3));agac([(r.uniform(-60,60),r.uniform(42,60),-2,r.uniform(5,9)) for _ in range(26)]+[(-33,20,0,7),(34,26,0,8)])
            t=T()   # ip korkuluk ve bilgi levhası
            for i in range(18):x=-26+i*3.06;kapsul(t,(x,-22.5,-.1),(x,-22.5,1.0),.05,.05,7);(kapsul(t,(x,-22.5,.95),(x+3.06,-22.5,.95),.02,.02,5) if i<17 else 0)
            t.ob('celik',21);T().kutu(-23,-21.2,-24.6,-24.5,.7,1.8).ob('beyaz',22);T().kutu(-22.9,-22.75,-24.5,-24.4,-.1,.8).kutu(-21.45,-21.3,-24.5,-24.4,-.1,.8).ob('celik',22)
            for i,(x,y,g) in enumerate(((-12,-25,pi),(-10.8,-25.6,pi+.3),(3,-26,pi-.2),(5,-25,pi+.2),(6,-26.4,pi),(15,-24.6,pi-.4),(-19,-26.2,2.6),(21,-26,pi),(24,-8,1.8),(25,-6,1.5))):bb.turist(x,y,0,i,g)
        else:   # 1878: kazı çukuru, sandıklar, kağnı, kabartma levhaları
            t=T();q=T()
            for i in range(9):   # yerde yatan kabartma levhaları
                x,y=-25+i*6.1,-25+1.6*sin(i*2.);f_=L();f_.kutu(-.8,.8,-.12,.12,0,2.3);f_.v=[(a,-c+1.1,b+.42) for a,b,c in f_.v];f_.tasi(x,y,0,r.uniform(-.3,.3)+0).ob('mermer',40+i%4)
                g=L();(tanri if i%2 else dev)(g,0,0,.05,1.);g.v=[(a,-c+1.1,-b+.42) for a,b,c in g.v];g.tasi(x,y,.0,0).ob('heykel',40+i%4,False)
            for x,y in((-30,-13),(-28,-9.5),(27,-14),(29,-10.5),(26,-19)):   # ahşap sandıklar
                t.kutu(x-1.3,x+1.3,y-.8,y+.8,0,1.1);[q.kutu(x+a-.06,x+a+.06,y-.86,y+.86,-.01,1.16) for a in(-1.,0,1.)]
            t.ob('ahsap',44);q.ob('dos',44);t=T()
            for x,y in((-24,8),(25,9),(0,24)):
                for _ in range(120):a,b=r.gauss(x,2.4),r.gauss(y,2.2);s=r.uniform(.2,.7);h=max(0,2.2-math.hypot(a-x,b-y)*.55);tirtik(t,a,a+s*1.4,b,b+s,h-.6,h+s*.5,r,.1)
            t.ob('kir',34)
            for x,y in((-20.5,-20.5),(14,-22)):   # üç ayaklı kaldıraç
                t=T();[kapsul(t,(x+2*cos(a),y+2*sin(a),0),(x,y,5.4),.10,.08,8) for a in(.4,2.5,4.6)];kapsul(t,(x,y,5.3),(x,y,1.7),.03,.03,5);t.kutu(x-.7,x+.7,y-.35,y+.35,1.0,1.7).ob('ahsap',45)
            POZ=(((.8,-.5),(.8,-.55)),((.1,-.5),(.1,-.5)),((.9,.2),(.1,-.5)),((.6,.7),(.6,.7)))
            for i in range(26):
                x,y=r.uniform(-26,26),r.choice((r.uniform(-24,-19),r.uniform(-24,-20),r.uniform(-14,14)));z=0 if abs(y)>PD+1.8 else 1.35;k=r.randrange(4);insan(x,y,z,r.random()*6,('k1','k3','ahsap','k2')[i%4],90+i%6,POZ[k],1.66,.6 if k==0 else 0,.1,.95)
        bitir(NKS,**G7)
    else:
        duz(60,'dos',r);sunak(K=7);P=[]
        for i in range(44):
            x,y=r.uniform(-26,26),r.uniform(-34,-19.5);P.append((x,y,0,r.uniform(-.6,.6)+pi*(r.random()<.55)))
        for i in range(12):s=r.randrange(24);P.append((r.uniform(-8.5,8.5),-PD-1.1+s*(PD+1.3+MY)/24,(s+1)*PH/24,pi*(r.random()<.6)+r.uniform(-.4,.4)))
        halk7(P);t=T();[t.torna([(.12*(3-i),PH+1.7+.1*i),(.5-.1*i,PH+2.1),(.3-.06*i,PH+2.9),(.02,PH+3.7-.3*i)],i*.7-.7,3.2,10) for i in range(3)];t.ob('kor',70,False);agac([(r.uniform(-60,60),r.uniform(40,58),-1,r.uniform(5,9)) for _ in range(18)])
        def YD(u):a=rad(-128+58*u);R=62-9*u;return ((R*cos(a),R*sin(a),27-10*u),(0,-1,3.6),36)
        bitir(NKS,**G7,YOL=YD if len(sys.argv)>4 else None)
elif ad=='K7':
    kam((-3.9,-6.6,2.75),(.15,0,3.35),33);r=random.Random(6);t=T()
    for i in range(5):t.kutu(-30,30,-1.7+.34*i,4,i*.25,(i+1)*.25)
    t.ob('mermer',30);z0=1.25;t=T();[t.kutu(-30+i*1.5+.012,-28.5+i*1.5-.012,0,1,z0,z0+.95) for i in range(40)];t.kutu(-30,30,-.10,1,z0+.93,z0+1.0).kutu(-30,30,-.18,1,z0+1.0,z0+1.10).ob('mermer',31);T().kutu(-30,30,.10,1,z0+1.1,z0+3.5).ob('mavi',32)
    zf=z0+1.11;K=16;seq=[('d',-6.6,1,1),('t',-5.1,1,1,'mizrak'),('d',-3.7,-1,1),('t',-2.35,1,2,'mizrak'),('d',-.95,1,1),('t',.62,-1,0,'mesale'),('t',2.05,1,1,'mizrak'),('d',3.55,1,1),('t',5.1,-1,2,'mizrak'),('d',6.6,-1,0),('t',8.2,1,1,'mizrak'),('d',9.8,1,1),('t',11.4,-1,0,'mesale'),('t',13.,1,2,'mizrak'),('d',14.6,1,1),('t',16.3,1,1,'mizrak'),('d',18,1,1)]
    for i,q in enumerate(seq):
        t=T();(dev(t,q[1],.10,zf,1.,q[2],bool(q[3]),K) if q[0]=='d' else tanri(t,q[1],.10,zf,1.03,q[2],q[3]>0,q[3]==2,q[4],K));yontu(t,'heykel',40+i%3)
    z1=zf+2.36;t=T().kutu(-30,30,-.16,1,z1,z1+.14).kutu(-30,30,-.50,1,z1+.28,z1+.50).kutu(-30,30,-.28,1,z1+.14,z1+.28);[t.kutu(-30+i*.25,-30+i*.25+.14,-.42,-.28,z1+.15,z1+.28) for i in range(240)];t.ob('mermer',33);t=T();[ion(t,-9.6+i*1.9,.8,z1+.5,3.1,.24,28) for i in range(16)];t.ob('mermer',34);T().kutu(-30,30,2.6,3,z1,z1+3.6).ob('duvar',35);T().kutu(-30,30,.4,3,z1+3.6,z1+4.1).kutu(-30,30,.1,3,z1+4.1,z1+4.4).ob('mermer',36)
    ob('y',[(-60,-60,0),(60,-60,0),(60,2,0),(-60,2,0)],[(0,1,2,3)],'dos',6);halk7([(3.4,-3.6,0,pi-.3),(4.6,-3.9,0,pi+.3)])
    bitir(dict(tanri=(-2.2,-.2,zf+2.0),dev=(-.95-.35,-.2,zf+1.4),yilan=(-.3,-.2,zf+.55),kanat=(-3.1,-.1,zf+2.),tanri2=(.62,-.2,zf+1.9),sag=(3.4,-.2,zf+1.2),orta=(-.4,-.2,zf+1.2)),gunes=(-.70,-.42,.62),guc=3.4,gg=.7)
elif ad=='S7':
    kam((-36,-50,34),(2,26,13.5),30);r=random.Random(12);daglar(-30);o=(0,0,0);tiy(o,seg=1.1);seyirci(o,3400,r)
    v=[];f=[];n=110
    def zz(x,y):
        R=math.hypot(x,y);A=math.degrees(abs(math.atan2(x,y)));lim=81 if R<28.5 else 71 if R<46.0 else 55
        if y>-1 and R<62 and A<lim+0:return tiy_zem(R)-1.5 if R>11 else -.05
        return min(39,max(0,(y+4)*.80))+1.0*noise.noise(Vector((x*.08,y*.08,2))) if y>-4 else (0 if y>-22 else (y+22)*.9)
    for j in range(n):
        for i in range(n):x=-120+i*240/(n-1);y=-70+j*190/(n-1);v.append((x,y,zz(x,y)))
    ob('z',v,[(j*n+i,j*n+i+1,j*n+n+i+1,j*n+n+i) for j in range(n-1) for i in range(n-1)],'yamac2',6,False)
    T().kutu(-120,120,-21.5,1.5,-3,.10).ob('dos',14);T().kutu(-120,120,-22.3,-21.3,-22,.9).ob('tuf',15)
    t=T();t.kutu(-10,10,-8,-3.2,0,2.9).ob('ahsap',56);t=T();[t.kutu(-9.8+i*3.1,-9.8+i*3.1+.35,-3.2,-2.9,0,2.9) for i in range(7)];t.kutu(-10.2,10.2,-8.1,-2.8,2.9,3.1).ob('dos',57);T().duvar(-8,8,3.1,7.2,[(-5.6,-4.2,3.1,5.6),(-.8,.8,3.1,5.9),(4.2,5.6,3.1,5.6)],-7.8,-7.4).ob('kirmizi',58)
    halk7([(-2,-4.6,3.1,.2+pi),(1.6,-5,3.1,pi-.4),(4,-4.4,3.1,pi+.5)]+[(3*cos(a),3+3*sin(a),0,a+pi) for a in(i*.6 for i in range(10))]+[(r.uniform(-60,60),r.uniform(-19,-10),0,r.random()*6) for _ in range(40)])
    # üstte Athena terası
    T().kutu(-60,60,62,64,30,41).ob('tuf',16);T().kutu(-80,80,63,120,20,40.6).ob('dos',16);tapinak((6,74,40.6),0,60,12);stoa(50,98,-44,98,7,5,64,2,40.6)
    agac([(r.uniform(-110,110),r.uniform(5,55),0,r.uniform(4,8)) for _ in range(0)]+[(x,y,zz(x,y),h) for x,y,h in((-66,22,7),(-74,34,8),(-82,14,7),(70,20,8),(78,34,7),(62,8,6),(-58,8,5),(88,24,8))])
    bitir(dict(sira=(10,32,17),sahne=(0,-4,4.),ust=(0,58,37),alt=(0,11,.2),tap=(6,68,48),orta=(0,20,8)),gunes=(-.55,-.55,.62),guc=4.2,gg=.85)
elif ad=='A7':
    kam((-30,-46,17.5),(3,2,5.6),38);r=random.Random(5);daglar(-60);duz(70,'dos',r);tapinak((-3,-6,0),0,60,20)
    stoa(32,24,-34,24,8.5,5.2,64,2,0)
    # sağda doğu stoası (sütunlar avluya bakar), arkada kütüphane kanadı
    stoa(33,-20,33,23,8.5,5.2,70,2,0)
    for i,(x,y,w,d,h) in enumerate(((-22,38,15,12,11.5),(-4,38.5,18,13,12.5),(14,38,14,12,11.5))):
        t=T();t.duvar(x-w/2,x+w/2,0,h,[(x-w/2+1.5+k*2.6,x-w/2+2.7+k*2.6,h-2.9,h-1.3) for k in range(int((w-2)/2.6))],y-d/2,y-d/2+.5).kutu(x-w/2,x-w/2+.5,y-d/2,y+d/2,0,h).kutu(x+w/2-.5,x+w/2,y-d/2,y+d/2,0,h).ob('siva',76+i);t=T();cati2(t,x-w/2,x+w/2,y-d/2,y+d/2,h,2.4,.9);t.ob('kiremit',80+i)
    # avluda heykel kaideleri ve rulo taşıyan kâtipler
    for x,y in((-20,-14),(-20,6),(14,-14),(17,4)):T().kutu(x-.8,x+.8,y-.8,y+.8,0,1.7).kutu(x-.95,x+.95,y-.95,y+.95,1.7,1.9).ob('mermer',84);figur(x,y,1.9,2.4,'heykel',85,.4,True,(.9,-.3))
    P=[(r.uniform(-28,28),r.choice((r.uniform(-24,-14),r.uniform(6,20))),0,r.random()*6) for _ in range(30)]+[(r.uniform(-24,6),r.uniform(-32,-22),0,r.random()*6) for _ in range(12)];halk7(P);t=T()
    for x,y,z,g in P[::3]:
        for k in range(3):kapsul(t,(x-.35,y-.3-.02*k,1.0+.09*k),(x+.35,y-.3-.02*k,1.0+.09*k),.05,.05,8)
    t.ob('rulo',88);agac([(-31,10,0,7),(26,14,0,6),(-28,-20,0,6)])
    bitir(dict(tap=(-3,-12,7.5),cati=(-3,-6,11),kut=(-4,32,12.6),stoa=(-20,24,9),orta=(-3,-6,4)),gunes=(-.55,-.60,.58),guc=4.2,gg=.85)
elif ad in('V7','U7'):
    yeni=ad=='U7';kam((-2,-158,70),(-9,16,-1),41);S.camera.data.clip_end=20000;r=random.Random(77);SU=(24,8,0);TI=(-50,-22,-19);AT=(-34,66,19.)
    sm=lambda a,b,x:(lambda q:q*q*(3-2*q))(min(1,max(0,(x-a)/(b-a))))
    def hz(x,y):
        n=noise.noise(Vector((x*.02,y*.02,3)));n2=noise.noise(Vector((x*.07,y*.07,8)))
        sol=-19+38*sm(-20,40,y);sag=-19+19*sm(-26,-14,y);p=sm(-6,2,x);z=sol*(1-p)+sag*p
        if x>50:z-=min(60,(x-50)*.42)
        if x<-120:z-=min(60,(-120-x)*.35)
        z+=8*sm(70,130,y)*sm(-10,-60,x)
        if y>120:z-=(y-120)*.55
        if y<-46:z=-19-(-46-y)*.62-max(0,(x-50)*.2) if y<-46 else z
        d=(abs(x-24)<24 and -13<y<34) or (-122<x<48 and -45<y<-22) or (x<-4 and x>-78 and y>42 and y<96)
        return z+(0 if d else (1.8*n+.7*n2)*min(1,max(.0,abs(y+34)-10)/14))
    def dz(x,y):
        dx,dy=x-TI[0],y-TI[1];R=math.hypot(dx,dy);A=math.degrees(abs(math.atan2(dx,dy)));lim=81 if R<28.5 else 71 if R<46. else 55
        if dy>-1 and R<62.5 and A<lim:return TI[2]+(tiy_zem(R)-1.6 if R>11 else -.1)
        return hz(x,y)
    XX=[-420+i*15 for i in range(18)]+[-150+i*1.7 for i in range(150)]+[106+i*15 for i in range(26)];YY=[-150+i*3 for i in range(33)]+[-52+i*1.7 for i in range(105)]+[130+i*12 for i in range(28)];v=[(x,y,dz(x,y)-.05) for y in YY for x in XX];nx=len(XX)
    ob('arazi',v,[(j*nx+i,j*nx+i+1,j*nx+nx+i+1,j*nx+nx+i) for j in range(len(YY)-1) for i in range(nx-1)],'yamac',6,False);daglar(-190)
    tiy(TI,yik=not yeni,seg=2.6,kat=3)
    # tiyatro terası ve istinat duvarları
    t=T();t2=T();x=-122
    while x<48:
        w=2.6;h=(.8 if yeni else (-1.2 if noise.noise(Vector((x*.06,1,1)))>.12 else -.2));t.kutu(x,x+w-.05,-46.2,-45,-33,-19+h);x+=w
        if int(x/w)%3==0:t.kutu(x,x+1.1,-47.4,-46.1,-33,-20.5)
    x=-1
    while x<50:w=2.4;h=.7 if yeni else -.3-1.2*max(0,noise.noise(Vector((x*.1,4,1))));t2.kutu(x,x+w-.05,-15,-13.8,-20,h);x+=w
    x=-80
    while x<-4:
        w=2.4;d=math.hypot(x-TI[0],0);y=41
        t2.kutu(x,x+w-.05,y,y+1.2,8,19+(.6 if yeni else -.6-1.4*max(0,noise.noise(Vector((x*.1,7,1))))));x+=w
    t.ob('tuf',20);t2.ob('tuf',21);ob('ter',[(-122,-45,-18.95),(48,-45,-18.95),(48,-21,-18.95),(-122,-21,-18.95)],[(0,1,2,3)],'dos' if yeni else 'yamac2',14);ob('ter2',[(-.5,-13.8,.03),(49,-13.8,.03),(49,34,.03),(-.5,34,.03)],[(0,1,2,3)],'dos' if yeni else 'yamac2',15);ob('ter3',[(-79,42,19.03),(-4,42,19.03),(-4,97,19.03),(-79,97,19.03)],[(0,1,2,3)],'dos' if yeni else 'yamac2',16)
    BOS=lambda x,y:(-2<x<51 and -16<y<36) or (-124<x<50 and -48<y<-18) or (-82<x<-2 and 39<y<99) or (math.hypot(x-TI[0],y-TI[1])<64 and y>-22)
    P=[]
    while len(P)<(210 if yeni else 330):
        x,y=r.uniform(-170,170),r.uniform(-125,190)
        if BOS(x,y) or (yeni and x>48 and -40<y<120) or (y<-95 and abs(x)<50):continue
        P.append((x,y,dz(x,y)-.3,r.uniform(3.5,7.5)))
    agac(P);G=[]
    while len(G)<2600:
        x,y=r.uniform(-120,95),r.uniform(-110,100)
        if BOS(x,y) and yeni:continue
        if math.hypot(x-TI[0],y-TI[1])<62 and y>-22:continue
        G.append((x,y,dz(x,y)))
    otlar(G,r,1.3);t=T()
    for _ in range(520):
        x,y=r.uniform(-130,95),r.uniform(-115,60)
        if BOS(x,y):continue
        s=r.uniform(.4,2.2);z=dz(x,y);tirtik(t,x,x+s*1.5,y,y+s,z-.5,z+s*.6,r,.2)
    t.ob('kaya',34)
    w=T();W0=[(-150,-60),(-60,-72),(40,-66),(52,-80),(-20,-92),(-70,-102),(-20,-116),(60,-124)]
    for (xa,ya),(xb,yb) in zip(W0,W0[1:]):
        N=int(math.hypot(xb-xa,yb-ya)/2);d=N*2;nx2,ny2=-(yb-ya)/d*2.2,(xb-xa)/d*2.2
        for i in range(N):
            k=len(w.v)
            for u in(i/N,(i+1)/N):x,y=xa+(xb-xa)*u,ya+(yb-ya)*u;w.v+=[(x-nx2,y-ny2,max(dz(x-nx2,y-ny2),dz(x,y))+.25),(x+nx2,y+ny2,max(dz(x+nx2,y+ny2),dz(x,y))+.25)]
            w.f.append((k,k+2,k+3,k+1))
            if r.random()<(.32 if yeni else .10):x,y=xa+(xb-xa)*i/N,ya+(yb-ya)*i/N;(figur(x,y,dz(x,y)+.3,1.65,('k1','k4','k2','k3')[i%4],90+i%6,r.random()*6) if yeni else bb.turist(x,y,dz(x,y)+.3,i,r.random()*6))
    w.ob('yer',17)
    if yeni:
        sunak(SU,4,False,30);tapinak(AT,0,60,12);stoa(-7,95,-76,95,8,5,64,2,19);t=0
        stoa(-68,42.5,-68,42.5+50,8,5,70,2,19) if 0 else stoa(-69,90,-69,46,8,5,70,2,19) if 0 else None
        for x,y,w,d,h in((-60,110,22,14,12),(-34,111,20,14,13),(-10,110,18,13,11)):avlulu(x,y,hz(x,y)+0,w,d,h-3,0,76,'siva') if 0 else None
        for i,(x,y,w,d,h) in enumerate(((-58,107,20,11,13),(-34,108,22,12,14.5),(-11,107,18,11,13))):   # kütüphane kanadı ve arkada saraylar
            t=T();t.duvar(x-w/2,x+w/2,17,19+h,[(x-w/2+1.5+k*2.8,x-w/2+2.7+k*2.8,19+h-3,19+h-1.4) for k in range(int((w-2)/2.8))],y-d/2,y-d/2+.5).kutu(x-w/2,x+w/2,y-d/2+.5,y+d/2,17,19+h-.1).ob('siva',74);t=T();cati2(t,x-w/2,x+w/2,y-d/2,y+d/2,19+h,2.4,1.2);t.ob('kiremit',75)
        for i,(x,y) in enumerate(((-96,70),(-100,96),(-122,84),(-88,122),(-52,132),(-18,130),(14,120),(-118,112))):avlulu(x,y,hz(x,y)+1,22,19,6,0,(78,81)[i%2],'siva')
        stoa(-80,-23.5,-118,-23.5,5,4.6,84,1,-18.9);stoa(44,-23.5,-19,-23.5,5,4.6,84,1,-18.9)
        T().kutu(TI[0]-9,TI[0]+9,TI[1]-9,TI[1]-4,-19,-15.4).ob('ahsap',56);T().kutu(TI[0]-9.3,TI[0]+9.3,TI[1]-9.3,TI[1]-3.7,-15.4,-15.1).ob('dos',56);T().duvar(TI[0]-7,TI[0]+7,-15.1,-11,[(TI[0]-.8,TI[0]+.8,-15.1,-12.4)],TI[1]-9,TI[1]-8.6).ob('kirmizi',57)
        for _ in range(170):   # güneydeki evler
            x,y=r.uniform(56,165),r.uniform(-40,120);z=min(dz(x-5,y),dz(x+5,y));ev(x,y,z,r.uniform(6,10),r.uniform(6,9),r.uniform(4.5,7),r.uniform(-.2,.2),86,('siva','siva2')[r.random()<.35])
        seyirci(TI,900,r);P=[]
        for _ in range(60):P.append((r.uniform(0,47),r.uniform(-12.5,-11),.05,r.random()*6))
        for _ in range(60):P.append((r.uniform(-118,45),r.uniform(-43,-30),-18.9,r.random()*6))
        for _ in range(26):P.append((r.uniform(-72,-8),r.uniform(44,56),19.05,r.random()*6))
        halk7(P)
    else:
        temel(SU,30,r=random.Random(4));fistik(SU[0]-6,SU[1]+3,1.,13.5,7,1.35);fistik(SU[0]+5,SU[1]+6,1.,12,7,1.2,random.Random(3));t=T();ox,oy,oz=AT   # tapınak temeli
        for i in range(60):x,y=ox+r.uniform(-12,12),oy+r.choice((-1,1))*r.uniform(4.5,7);s=r.uniform(.8,1.7);tirtik(t,x,x+s,y,y+.9,oz-.1,oz+r.choice((.35,.7)),r,.05)
        for i in range(40):x,y=r.uniform(-76,-7),r.choice((93,95,87));s=r.uniform(.8,1.8);tirtik(t,x,x+s,y,y+.8,oz-.1,oz+r.uniform(.4,1.6),r,.06)
        t.ob('mermer',60);t=T()   # solda yukarıda bugün ayağa kaldırılmış Traianus tapınağı sütunları
        X,Y=-104,86;Z=hz(X,Y)+4;t.kutu(X-15,X+15,Y-10,Y+10,Z-9,Z);[t.torna([(.75,Z),(.62,Z+8.4),(1.0,Z+9.8)],X-12+i*4.4,Y-8,12) for i in range(6)];[t.torna([(.75,Z),(.62,Z+8.4),(1.0,Z+9.8)],X-12,Y-8+i*4.4,12) for i in range(1,4)];t.kutu(X-13,X+1.6,Y-8.9,Y-7.1,Z+9.8,Z+11.6).kutu(X-13,X-11.1,Y-8.9,Y+6,Z+9.8,Z+11.59).ob('beyaz',64)
        for i in range(46):
            q=r.random()
            if q<.4:x,y,z=r.uniform(-60,-38),r.uniform(-43,-32),-18.9
            elif q<.7:x,y,z=SU[0]+r.uniform(-22,20),SU[1]-20.5+r.uniform(-1,1),.05
            else:x,y,z=r.uniform(-70,-10),r.uniform(44,54),19.05
            bb.turist(x,y,z,i,r.random()*6)
    n=dict(mer=(24,-9,2),sunak=(24,-9,9 if yeni else 2),temel=(24,-9,1),tiyatro=(-50,14,2),athena=(-34,60,27),kut=(-34,102,34),cam=(20,11,12),ust=(-34,60,20),trajan=(-104,80,30))
    bitir(n,gunes=(-.45,-.62,.62),guc=4.2,gg=.8,YOL=(lambda u:((-2+16*u,-158+92*u,70-44*u),(-9+30*u,16-12*u,-1+4*u),41-3*u)) if len(sys.argv)>4 else None)
