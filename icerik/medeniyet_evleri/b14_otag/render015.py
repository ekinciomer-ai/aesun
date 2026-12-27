"""Bölüm 14 · Oğuz otağı. VO/GO bugün yayla, UO MS 1000 oba, K0-K4 evin kuruluşu (boş yer, kapı, kafes, çember+çubuk, keçe), EO keçe yapımı,
IO otağın içi, HO göç kervanı, TO tepedeki çember (içeriden yukarı). Yerleşim ve giysi temsilîdir."""
from ortak import *
import bugun as bb,numpy as np
for a,c in dict(kece=(.90,.87,.79),kece2=(.80,.75,.65),kece3=(.60,.52,.43),bordo=(.58,.13,.10),lacivert=(.13,.22,.42),turkuaz=(.14,.46,.48),sari=(.86,.62,.18),yesil=(.24,.40,.22),kahve=(.42,.26,.15),deri=(.50,.32,.18),kizil=(.62,.26,.12),odun=(.62,.40,.22),odun2=(.72,.50,.29),at1=(.42,.24,.13),at2=(.66,.48,.32),at3=(.20,.15,.13),at4=(.82,.78,.70),yele=(.12,.08,.06),koyun=(.93,.89,.79),koyunb=(.22,.18,.16),deve=(.68,.47,.27),su=(.20,.46,.60),demir=(.24,.24,.26),kul=(.42,.38,.36),araba=(.80,.82,.84),lastik=(.07,.07,.08),camk=(.12,.18,.24),dag1=(.50,.56,.62),kar=(.93,.95,.98),toprakd=(.66,.54,.34),et=(.72,.40,.26),ipek=(.90,.84,.72)).items():M[a]=mat(a,c,.9,o=.9)
M['alev']=mat('alev',(1.,.62,.16),.6);karis('cayir',(.52,.60,.26),(.38,.50,.20),.03);karis('cayiry',(.52,.60,.27),(.40,.51,.21),.18)
GO_=dict(gunes=(-.52,-.62,.58),guc=4.0,gg=.9)
REN=('bordo','lacivert','sari','kahve','yesil','turkuaz')
KOL=(((.15,-.5),(.1,-.5)),((.8,.0),(.1,-.5)),((.5,-.2),(.5,-.2)),((.8,-.55),(.8,-.55)),((.75,.25),(.75,.25)),((.1,-.5),(.6,.55)))
def sac_ac(x,y,z,g,b,n0):   # kadın ve çocukta saçın çeneyi kaplayan önünü aç
    import bmesh
    for o in OB[n0:]:
        if o.data.materials[0]!=M['sac']:continue
        bm=bmesh.new();bm.from_mesh(o.data);c,s=cos(g),sin(g);bmesh.ops.delete(bm,geom=[v for v in bm.verts if -(v.co.x-x)*s+(v.co.y-y)*c<b*.020 and v.co.z-z<b*.950],context='VERTS');bm.to_mesh(o.data);bm.free()
def yuz(x,y,z,g,b):
    t=L();[t.torna([(.001,-.011),(.011,0),(.001,.011)],s*b*.0185,-b*.0525,8) for s in(-1,1)];t.v=[(X,Y,Z+b*.922) for X,Y,Z in t.v]
    for s in(-1,1):t.kutu(*sorted((s*b*.008,s*b*.032)),-b*.0555,-b*.046,b*.9345,b*.9385)
    t.kutu(-b*.011,b*.011,-b*.0545,-b*.045,b*.8885,b*.8915);t.tasi(x,y,z,g).ob('sac',98);t=L();kapsul(t,(0,-b*.052,b*.925),(0,-b*.063,b*.904),.007,.013,7);t.tasi(x,y,z,g).ob('ten',98,False)
def giysi(x,y,z,g,i,b,yk):   # börk ya da başörtü, kaftan şeridi, kollar
    t=L()
    if i%2:t.torna([(b*.10,b*.74),(b*.085,b*.83),(b*.074,b*.93),(b*.055,b*.99),(.01,b*1.01)],0,b*.028,16,lambda a,q:1 if sin(a)>-.45 else .5);t.tasi(x,y,z,g).ob(('kece','ipek')[i//2%2],90+i%6)
    else:
        t.torna([(b*.066,b*.940),(b*.072,b*.965),(b*.066,b*.985)],0,0,16);t.tasi(x,y,z,g).ob('kahve',90+i%6,False);t=L();t.torna([(b*.060,b*.98),(b*.040,b*1.05),(.008,b*1.10)],0,0,16);t.tasi(x,y,z,g).ob(REN[(i+2)%6],90+i%6)
def kisi(x,y,z,g,i=0,k=0,b=1.64,e=0,yk=False):
    if yk:yuz(x,y,z,g,b)
    n0=len(OB);insan(x,y,z,g,REN[i%6],90+i%6,KOL[k],b,e,.08,.98 if i%2 else .82);(sac_ac(x,y,z,g,b,n0) if i%2 and not e else 0);giysi(x,y,z,g,i,b,yk) if not e else None
def oturan(x,y,z,g,i=0,k=2,b=1.64,yk=True):   # bağdaş kurmuş kişi
    dz=-b*.40;t=L();t.torna([(.10,.0),(.40,.03),(.42,.12),(.30,.24),(.16,.32)],0,-.10,22,lambda a,q:1+.10*abs(cos(a))+.03*sin(9*a));t.tasi(x,y,z,g).ob(REN[i%6],90+i%6)
    n0=len(OB);insan(x,y,z+dz,g,REN[i%6],90+i%6,KOL[k],b,0,.0,.45);(sac_ac(x,y,z+dz,g,b,n0) if i%2 else 0);giysi(x,y,z+dz,g,i,b,yk)
    for o in OB[n0:]:   # zemin altında kalan bacakları at
        me=o.data;import bmesh;bm=bmesh.new();bm.from_mesh(me);bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z<z+.02],context='VERTS');bm.to_mesh(me);bm.free()
    if yk:yuz(x,y,z+dz,g,b)
def at(x,y,z,g,i=0,binici=False,yuk=False):   # at; yüzü -Y
    m=('at1','at2','at3','at4')[i%4];p=70+i%8;t=L();kapsul(t,(0,.62,1.12),(0,-.62,1.14),.30,.29,14);tel(t,[(0,-.62,1.2),(0,-.98,1.55),(0,-1.16,1.80)],.20,.13,12);kapsul(t,(0,-1.12,1.84),(0,-1.56,1.58),.125,.075,10)
    for s in(-1,1):
        for q,d in((-.55,.10*s),(.58,-.10*s)):tel(t,[(s*.15,q,1.0),(s*.15,q+d*.4,.55),(s*.15,q+d,.04)],.12,.05,8)
        kapsul(t,(s*.06,-1.12,1.93),(s*.08,-1.10,2.06),.035,.01,6)
    t.tasi(x,y,z,g).ob(m,p,False);t=L();tel(t,[(0,-.60,1.44),(0,-.92,1.72),(0,-1.10,1.98)],.06,.05,7);tel(t,[(0,.88,1.22),(0,1.08,.95),(0,1.06,.45)],.07,.04,7);t.tasi(x,y,z,g).ob('yele',p,False)
    if binici:
        t=L();t.kutu(-.30,.30,-.30,.34,1.38,1.46);t.tasi(x,y,z,g).ob('bordo',p);n0=len(OB);insan(x,y,z+.62,g,REN[(i+1)%6],90+i%6,KOL[2],1.66,0,0,.30);giysi(x,y,z+.62,g,0,1.66,False);t=L()
        for s in(-1,1):tel(t,[(s*.14,0,1.50),(s*.36,-.18,1.20),(s*.36,-.06,.72)],.09,.06,8);kapsul(t,(s*.36,-.02,.70),(s*.36,-.24,.68),.055,.045,7)
        t.tasi(x,y,z,g).ob('kahve',p)
def koyun(t,s2,x,y,z,g,k=1.):
    q=L();kapsul(q,(0,.30,.52),(0,-.28,.54),.25,.24,10);w=L();kapsul(w,(0,-.42,.66),(0,-.66,.52),.09,.055,8);[kapsul(w,(a,b,.36),(a,b,.02),.04,.03,6) for a in(-.12,.12) for b in(-.22,.24)]
    for A,B in((q,t),(w,s2)):A.v=[(X*k,Y*k,Z*k) for X,Y,Z in A.v];A.tasi(x,y,z,g);j=len(B.v);B.v+=A.v;B.f+=[tuple(j+e for e in f) for f in A.f]
def suru(P,pid=60):
    a,b=T(),T();[koyun(a,b,*q) for q in P];a.ob('koyun',pid,False);b.ob('koyunb',pid+1,False)
def deve_(x,y,z,g,p,yuk=0):   # 1: kafes+çubuk, 2: keçe rulosu ve sandık, 3: çember
    t=L();kapsul(t,(0,.95,1.55),(0,-.95,1.58),.40,.38,14);[kapsul(t,(0,q,1.8),(0,q+.02,2.25),.26,.10,10) for q in(-.42,.45)];tel(t,[(0,-.95,1.6),(0,-1.45,1.45),(0,-1.75,1.85),(0,-1.80,2.30)],.23,.14,10);kapsul(t,(0,-1.72,2.36),(0,-2.22,2.22),.15,.09,10)
    for s in(-1,1):
        for q,d in((-.75,.12*s),(.78,-.12*s)):tel(t,[(s*.2,q,1.4),(s*.2,q+d*.5,.78),(s*.2,q+d,.04)],.13,.065,8)
    t.tasi(x,y,z,g).ob('deve',p,False)
    if yuk:
        t=L();[t.kutu(*sorted((s*.40,s*.47)),-.62,.66,1.05,1.95) for s in(-1,1)];t.kutu(-.44,.44,-.16,.18,1.95,2.03);t.tasi(x,y,z,g).ob('bordo',p+1)
    if yuk==1:
        t=L()
        for s in(-1,1):
            for i in range(9):kapsul(t,(s*(.55+.05*(i%2)),-1.15,1.05+i*.10),(s*(.55+.05*(i%2)),1.25,1.12+i*.10),.026,.026,6)
            [kapsul(t,(s*.63,q,1.0),(s*.63,q+.3,2.0),.02,.02,5) for q in np.arange(-1.,1.1,.22)]
        t.tasi(x,y,z,g).ob('odun',p+2)
    if yuk==2:
        t=L()
        for s in(-1,1):n=len(t.v);t.torna([(.02,-.95),(.30,-.93),(.31,.95),(.02,.97)],0,0,18);t.v[n:]=[(s*.74+a,c,1.5+b) for a,b,c in t.v[n:]]
        t.tasi(x,y,z,g).ob('kece',p+2,False);t=L();[t.torna([(.315,q),(.325,q+.04),(.315,q+.08)],0,0,18) for q in(-.5,.45)]
    if yuk==3:cember_(x,y,z+2.75,g,.72,'odun',p+2);t=L();[t.kutu(*sorted((s*.5,s*.98)),-.45,.45,1.1,1.65) for s in(-1,1)];t.tasi(x,y,z,g).ob('kizil',p+3)
def halka(t,R,z,r,x=0,y=0,n=40,a0=0,a1=2*pi):
    P=[(x+R*cos(a0+(a1-a0)*i/n),y+R*sin(a0+(a1-a0)*i/n),z) for i in range(n+1)];[kapsul(t,p,q,r,r,8) for p,q in zip(P,P[1:])]
def cember_(x,y,z,g,R,m,p,n=8):   # tepedeki çember: halka + çapraz yaylar
    t=L();halka(t,R,0,R*.085,0,0,36);halka(t,R*.93,R*.10,R*.05,0,0,36)
    for yon in(0,1):
        for e in(-.16,0,.16):
            P=[]
            for i in range(n+1):u=i/n*2-1;w=math.sqrt(max(0,1-(e)**2))*R*.95;a,b=u*w,e*R;P.append(((a,b) if yon else (b,a))+(R*.42*(1-u*u)+R*.03,))
            [kapsul(t,q,s,R*.035,R*.035,7) for q,s in zip(P,P[1:])]
    t.tasi(x,y,z,g).ob(m,p,False)
WH,CR,CZ=1.62,.66,3.12   # duvar boyu, çember yarıçapı, çember kotu
def cati_r(u,R):   # çubuk eğrisi: u 0 duvar üstü, 1 çember
    r=R+(CR-R)*u;z=WH+(CZ-WH)*(u+.20*sin(pi*u)*(1-u*.4));return r,z
KW=.40   # kapı yarım açısal genişliği (R=2.9 için rad)
def yurt(x,y,z,a,R=2.9,p=30,durum=9,detay=False,m='kece',s=1.,ser='bordo',ic=False):
    """durum: 1 kapı, 2 kafes, 3 çember+çubuk, 9 keçe. kapı yönü -Y. kimlik: kapı p, kafes p+1.., çember p+10, çubuk p+11.., keçe p+20.."""
    kw=1.0/R;D=lambda t,mm,q,d=True:(setattr(t,'v',[(X*s,Y*s,Z*s) for X,Y,Z in t.v]),t.tasi(x,y,z,a).ob(mm,q,d)) if t.v else None;K=-pi/2
    if durum>=1:   # kapı kasası ve boyalı iki kanat
        t=L();Y=-R*cos(kw*.6);[t.kutu(*sorted((q*.60,q*.74)),Y-.10,Y+.10,0,1.72) for q in(-1,1)];t.kutu(-.80,.80,Y-.12,Y+.12,1.66,1.80).kutu(-.74,.74,Y-.10,Y+.10,0,.10);D(t,'kizil',p);t=L()
        if not ic:
            if durum==9 and detay:t.kutu(-.60,.60,Y-.03,Y+.03,.10,1.66)
            elif durum==9:t.kutu(-.60,.60,Y-.03,Y+.03,.10,1.66)
            else:[t.kutu(*sorted((q*.60,q*1.12)),Y-.16-.0,Y-.11,.10,1.66) for q in(-1,1)]
            D(t,'turkuaz',p);t=L()
            for q in(-1,1):
                c=q*(.30 if durum==9 else .86);yy=Y-.045 if durum==9 else Y-.175
                if detay:[t.kutu(c-.19,c+.19,yy,yy+.02,zz,zz+.44) for zz in(.22,.76,1.28 if 0 else 1.18)]
            D(t,'sari',p)
    if durum>=2 and (detay or durum<9 or ic):   # açılır kapanır kafes duvar: 6 kanat
        n=60 if detay else 30;ps=6
        for k in range(ps):
            t=L();u0,u1=K+kw*.75+(2*pi-1.5*kw)*k/ps,K+kw*.75+(2*pi-1.5*kw)*(k+1)/ps;c=n//ps;w=(u1-u0)/c;hz=4
            for i in range(-hz,c+1):
                for yon in(1,-1):
                    P=[]
                    for j in range(9):
                        v=j/8;q=(i+(v if yon>0 else 1-v)*hz)*w;
                        if -1e-6<=q<=u1-u0+1e-6:P.append(((R-.02*yon)*cos(u0+q),(R-.02*yon)*sin(u0+q),.04+v*WH))
                    [kapsul(t,A,B,.017,.017,6) for A,B in zip(P,P[1:])]
            D(t,'odun2',p+1+k)
    if durum>=3 and (detay or durum<9 or ic):
        t=L();cz=CZ;D(t,'odun',p+10);cember_(x,y,z+CZ*s,a,CR*s,'kizil',p+10);n=60 if detay else 36
        for k in range(6):
            t=L()
            for i in range(n*k//6,n*(k+1)//6):
                u=2*pi*i/n;P=[(cati_r(v/6,R)[0]*cos(u),cati_r(v/6,R)[0]*sin(u),cati_r(v/6,R)[1]) for v in range(7)];[kapsul(t,A,B,.022,.022,6) for A,B in zip(P,P[1:])]
            D(t,'kizil' if detay or ic else 'odun',p+11+k)
    if durum>=9:   # keçe: duvar ve çatı parçaları, kuşaklar
        for k in range(4):
            t=L();u0,u1=K+kw*.72+(2*pi-1.44*kw)*k/4,K+kw*.72+(2*pi-1.44*kw)*(k+1)/4+.02;N=26
            for i in range(N+1):
                u=u0+(u1-u0)*i/N
                for v in range(5):q=v/4;rr_=R+.07+.018*sin(u*31+q*2)*(1-q*.4)+.014*sin(u*13);t.v.append((rr_*cos(u),rr_*sin(u),.0+q*(WH+.06)))
            t.f=[(i*5+j,i*5+5+j,i*5+6+j,i*5+j+1) for i in range(N) for j in range(4)];D(t,m,p+20+k,False)
        for k in range(4):
            t=L();u0,u1=K+2*pi*k/4,K+2*pi*(k+1)/4+.02;N=24;V=8
            for i in range(N+1):
                u=u0+(u1-u0)*i/N
                for v in range(V+1):q=v/V*.985;rr_,zz=cati_r(q,R);h=.06+.016*sin(u*30)*(1-q);t.v.append(((rr_+(.12 if v==0 else 0)+h*.5)*cos(u),(rr_+(.12 if v==0 else 0)+h*.5)*sin(u),zz+h-(.16 if v==0 else 0)))
            W_=V+1;t.f=[(i*W_+j,i*W_+W_+j,i*W_+W_+1+j,i*W_+j+1) for i in range(N) for j in range(V)];D(t,m,p+24+k,False)
        t=L();[halka(t,R+.10,zz,.035,0,0,44,K+kw*.75,K+2*pi-kw*.75) for zz in(.55,1.25)];D(t,ser,p+28,False);t=L()   # kuşaklar ve nakışlı şerit
        n=30
        for i in range(n):
            u=K+kw*.9+(2*pi-1.8*kw)*i/n;du=(2*pi-1.8*kw)/n*.5;j=len(t.v);r_=R+.115;t.v+=[(r_*cos(u),r_*sin(u),1.38),(r_*cos(u+du),r_*sin(u+du),1.29),(r_*cos(u+2*du),r_*sin(u+2*du),1.38),(r_*cos(u+du),r_*sin(u+du),1.47)];t.f.append((j,j+1,j+2,j+3))
        D(t,ser,p+28);t=L()
        for i in range(12):   # çatıdan inen bağlar
            u=2*pi*(i+.5)/12;P=[((cati_r(v/5*.95,R)[0]+.05)*cos(u),(cati_r(v/5*.95,R)[0]+.05)*sin(u),cati_r(v/5*.95,R)[1]+.095) for v in range(6)];[kapsul(t,A,B,.016,.016,5) for A,B in zip(P,P[1:])]
        D(t,'kahve',p+28);t=L();halka(t,CR+.05,CZ+.08,.075,0,0,30);D(t,'kizil',p+29,False)
        if not detay and not ic:t=L();t.torna([(CR,CZ+.09),(.01,CZ+.10)],0,0,20);D(t,'koyu',p+29);cember_(x,y,z+(CZ+.05)*s,a,CR*s,'kizil',p+29)
        elif not ic:t=L();N=14;t.v=[(CR*1.12*cos(pi*.05+pi*.9*i/N)*q,CR*1.12*sin(pi*.05+pi*.9*i/N)*q,CZ+.12+.32*(1-q*q)) for q in(0.02,.5,1.) for i in range(N+1)];t.f=[(j*(N+1)+i,j*(N+1)+i+1,(j+1)*(N+1)+i+1,(j+1)*(N+1)+i) for j in range(2) for i in range(N)];D(t,'kece2',p+29,False)
# ---- geniş yayla
ss=lambda x:(lambda q:q*q*(3-2*q))(np.clip(x,0,1))
def hzO(x,y):
    x=np.asarray(x,float);y=np.asarray(y,float);z=1.6*np.sin(x*.022+.6)*np.cos(y*.019)+.7*np.sin(x*.06+y*.05)+.25*np.sin(x*.17-y*.13)
    duz=np.exp(-((x/85)**2+((y-30)/70)**2)**2);z=z*(1-.8*duz)
    z=z+38*ss((np.abs(x)-120)/190)*(1+.35*np.sin(y*.02+x*.01))+18*ss((y-250)/240)
    dere=x-(-62+26*np.sin(y*.016)+.12*y);z=z-3.4*np.exp(-(dere/8.)**2)
    return z
hz=lambda x,y:float(hzO(x,y))
def dag_kar():   # karlı sıradağ
    for j,(yy,hh,m) in enumerate(((900,150,'tepe'),(1500,430,'dag1'))):
        n=160;v=[];f=[];g=[];K=9
        for i in range(n+1):
            x=-1900+3800*i/n;q=(noise.noise(Vector((i*.16,j*5.,3)))*.6+noise.noise(Vector((i*.45,j*3.,8)))*.28+.62)*hh
            for k in range(K+1):u=k/K;v.append((x+18*noise.noise(Vector((i*.7,k*.9,j))),yy-(1-u)*hh*1.3+30*noise.noise(Vector((i*.5,k*.8,2+j))),-20+q*u**1.25))
        for i in range(n):
            for k in range(K):q=(i*(K+1)+k,(i+1)*(K+1)+k,(i+1)*(K+1)+k+1,i*(K+1)+k+1);z=sum(v[e][2] for e in q)/4;(g if j==1 and z>175+45*noise.noise(Vector((i*.6,k*.8,1))) else f).append(q)
        ob('dag',v,f,m,9);(ob('kar',v,g,'kar',9) if g else 0)
def genisO(eski):
    r=random.Random(15);X=np.concatenate([np.arange(-700,-170,16),np.arange(-170,170,2.2),np.arange(170,700,16)]);Y=np.concatenate([np.arange(-130,190,2.2),np.arange(190,900,14)]);XX,YY=np.meshgrid(X,Y);ZZ=hzO(XX,YY)-.05;nx=len(X);v=list(zip(XX.ravel().tolist(),YY.ravel().tolist(),ZZ.ravel().tolist()));ob('arazi',v,[(j*nx+i,j*nx+i+1,j*nx+nx+i+1,j*nx+nx+i) for j in range(len(Y)-1) for i in range(nx-1)],'cayir',6,False);dag_kar()
    w=T()
    for i in range(170):   # dere
        k=len(w.v)
        for e in(i,i+1):y=-130+e*2.6;x=-62+26*math.sin(y*.016)+.12*y;w.v+=[(x-3.6-.6*sin(y*.2),y,hz(x,y)+1.2),(x+3.6+.6*sin(y*.13),y,hz(x,y)+1.2)]
        w.f.append((k,k+1,k+3,k+2))
    w.ob('su',8);DO=[]
    def ev(x,y,a,i,R=2.9,s=1.35,m='kece',ser='bordo'):
        if abs(x-(-62+26*math.sin(y*.016)+.12*y))<R*s+6:return   # dere yatağı boş kalır
        yurt(x,y,hz(x,y)-.1,a,R,20+(i%6)*32 if 0 else 20+(i*7)%200,9,False,m,s,ser);DO.append((x,y,R*s+1.5))
    if eski:
        ev(4,24,0,0,4.2,1.7,'kece','bordo')   # yabgunun büyük otağı
        for i in range(13):a=2*pi*i/13+.24;(ev(4+31*cos(a),26+25*sin(a),a-pi/2 if 0 else math.atan2(26-(26+25*sin(a)),4-(4+31*cos(a)))+pi/2,i+1,2.9,1.35,('kece','kece2','kece')[i%3],('bordo','lacivert','kahve')[i%3]) if abs(a-3*pi/2)>.3 else 0)
        for i in range(22):
            a=2*pi*i/22+.1;x,y=4+58*cos(a)+r.uniform(-4,4),30+50*sin(a)+r.uniform(-4,4)
            if abs(x+60-.0)<18 and x<-46 or y<-20 and abs(x)<20:continue
            ev(x,y,math.atan2(30-y,4-x)+pi/2,i+15,2.8,1.3,('kece2','kece3','kece')[i%3],('kahve','bordo')[i%2])
    else:
        for i,(x,y,a) in enumerate(((4,24,.0),(17,33,-.35),(-10,34,.35),(31,26,-.6),(-24,27,.6))):ev(x,y,a,i,2.9,1.55,'kece',('bordo','lacivert')[i%2])
    dolu=lambda x,y,p=0:any(math.hypot(x-a,y-b)<c+p for a,b,c in DO) or abs(x-(-62+26*math.sin(y*.016)+.12*y))<8
    yol=[(30,-130),(22,-80),(12,-40),(6,-6),(5,10)] if not eski else [(-6,-130),(-4,-70),(1,-30),(4,4)];w=T()
    for (xa,ya),(xb,yb) in zip(yol,yol[1:]):
        N=max(2,int(math.hypot(xb-xa,yb-ya)/2.2));d=math.hypot(xb-xa,yb-ya);p,q=-(yb-ya)/d*1.6,(xb-xa)/d*1.6
        for i in range(N):
            k=len(w.v)
            for e in(i/N,(i+1)/N):x,y=xa+(xb-xa)*e,ya+(yb-ya)*e;w.v+=[(x-p,y-q,hz(x-p,y-q)+.10),(x+p,y+q,hz(x+p,y+q)+.10)]
            w.f.append((k,k+1,k+3,k+2))
    w.ob('toprakd',17);yu=lambda x,y:min(math.hypot(x-(a[0]+(b[0]-a[0])*k/8),y-(a[1]+(b[1]-a[1])*k/8)) for a,b in zip(yol,yol[1:]) for k in range(9))
    if eski:
        P=[]
        for cx,cy,n,s in((-22,-34,46,7),(52,-22,44,8),(70,50,34,8),(-32,86,40,9)):
            for _ in range(n):x,y=r.gauss(cx,s),r.gauss(cy,s*.6);(P.append((x,y,hz(x,y),r.random()*6.3,1.5)) if not dolu(x,y,1) else 0)
        suru(P)
        for i in range(26):
            x,y=(r.gauss(30,7),r.gauss(-44,4)) if i<14 else (r.gauss(-40,8),r.gauss(54,6))
            if not dolu(x,y,1):at(x,y,hz(x,y),r.random()*6.3,i)
        for i in range(7):at(-3+r.uniform(-2,2)+i*.3,-66+i*8,hz(-3,-66+i*8)+.1,pi+.05,i+3,True)
        for i in range(5):x,y=40+i*4.6,4+2*sin(i*2.);(deve_(x,y,hz(x,y),1.4+i*.4,80+i*4) if not dolu(x,y,1) else 0)
        for i in range(80):
            x,y=4+r.uniform(-30,30),24+r.uniform(-26,26)
            if not dolu(x,y,.6):kisi(x,y,hz(x,y),r.random()*6.3,i)
        t=T();k_=T()
        for x,y in((-6,9),(17,11),(22,38),(-12,40)):   # açık ocaklar
            [kapsul(k_,(x+.9*cos(q),y+.9*sin(q),hz(x,y)),(x,y,hz(x,y)+2.),.05,.04,6) for q in(.3,2.4,4.5)];k_.torna([(.05,hz(x,y)+.7),(.4,hz(x,y)+.85),(.45,hz(x,y)+1.2)],x,y,12);[t.torna([(.05,hz(x,y)),(.2,hz(x,y)+.3),(.02,hz(x,y)+.8)],x+.2*cos(q),y+.2*sin(q),7) for q in(0,2,4)]
        k_.ob('demir',52);t.ob('alev',53)
        t=T();z=hz(4,14);[kapsul(t,(q,13.6,z-.2),(q,13.6,z+9),.09,.06,7) for q in(-6,14)];t.ob('odun',54);t=T()
        for q in(-6,14):[t.v.extend([]) for _ in()];j=len(t.v);t.v+=[(q,13.6,z+8.8),(q+2.6,13.9,z+8.2),(q+2.4,13.7,z+7.),(q,13.6,z+7.2)];t.f.append((j,j+1,j+2,j+3))
        t.ob('bordo',55)
    else:
        for i,(x,y,g) in enumerate(((1,12,pi+.2),(3,11,pi-.2),(10,14,2.2),(12,-20,pi),(13.4,-21,pi),(-4,22,1.),(24,20,2.),(26,21,-1.),(18,-58,pi),(-14,24,.6))):bb.turist(x,y,hz(x,y)+.05,i,g)
        for x,y,g,c in((26,-6,.5,'araba'),(34,-2,.7,'lacivert')):   # iki arazi aracı
            z=hz(x,y)+.05;t=L().kutu(-1.0,1.0,-2.3,2.3,.55,1.15).kutu(-.92,.92,-.9,2.1,1.15,1.85);t.tasi(x,y,z,g).ob(c,56);t=L().kutu(-.95,.95,-.7,1.9,1.25,1.72).kutu(-.8,.8,-.93,-.85,1.2,1.75);t.tasi(x,y,z,g).ob('camk',57);t=L()
            for a in(-1,1):
                for b in(-1.4,1.4):n=len(t.v);t.torna([(.02,-.12),(.42,-.12),(.42,.12),(.02,.12)],0,0,16);t.v[n:]=[(a*.95+q,b+p_,.42+u) for p_,u,q in t.v[n:]]
            t.tasi(x,y,z,g).ob('lastik',58)
        P=[(r.gauss(-26,8),r.gauss(-30,5)) for _ in range(40)];suru([(x,y,hz(x,y),r.random()*6,1.5) for x,y in P if not dolu(x,y,1)]);[at(x,y,hz(x,y),g,i) for i,(x,y,g) in enumerate(((44,-24,1.),(48,-28,2.),(52,-22,.4)))]
    G=[]
    for _ in range(4200):
        x,y=r.uniform(-120,120),r.uniform(-120,120)
        if dolu(x,y,.5) or yu(x,y)<2.4:continue
        G.append((x,y,hz(x,y)))
    otlar(G,r,.8);t=T()
    for _ in range(170):
        x,y=r.uniform(-130,130),r.uniform(-110,190)
        if dolu(x,y,1) or yu(x,y)<3:continue
        s=r.uniform(.3,1.5);tirtik(t,x,x+s*1.5,y,y+s,hz(x,y)-.3,hz(x,y)+s*.6,r,.15)
    t.ob('kaya',35)
SON=((-14,-72,27),(2,24,1.),47);Yw=lambda u:(lambda a:((-14-26*a,-72-34*a,27+15*a),(2-2*a,24+10*a,1.),47))(1-u)
if ad in('VO','GO','UO'):
    kam(*SON,20000);genisO(ad=='UO')
    bitir(dict(mer=(4,24,5),ev=(4,20,5),otag=(4,24,11 if ad=='UO' else 7),suru=(-22,-34,1),at=(30,-44,2),y1=(-6,9,3),y2=(17,11,3),y3=(-12,40,8),y4=(35,34,8),y5=(-24,40,8)),**GO_,YOL=Yw if len(sys.argv)>4 else None)
elif ad in('K0','K1','K2','K3','K4','BK','KX'):   # BK: bugün, ziyaretçilerle
    BG=ad=='BK';BOS=ad=='KX'   # KX: göçten sonra boş yer
      # aynı kamera: ev adım adım kurulur
    r=random.Random(5);kam((-3.2,-10.6,3.7),(.1,0,1.55),31);h0=lambda x,y:.05*noise.noise(Vector((x*.4,y*.4,1)))-.03+max(0,y-14)*.02;d_=9 if BG else 0 if BOS else int(ad[1])
    v=[];n=120;[v.append((x,y,h0(x,y))) for y in(-16+i*136/(n-1) for i in range(n)) for x in(-60+j*120/(n-1) for j in range(n))];ob('z',v,[(j*n+i,j*n+i+1,j*n+n+i+1,j*n+n+i) for j in range(n-1) for i in range(n-1)],'cayiry',6,False);dag_kar()
    T().torna([(3.12,-.05),(3.12,.012),(.01,.014)],0,0,40).ob('toprakd',7)
    if d_:yurt(0,0,.012,0,2.9,40,{1:1,2:2,3:3,4:9,9:9}[d_],True)
    for i,(x,y,g) in () if BOS else enumerate(((-13,20,.7),(12,24,-.6),(-24,34,.5),(24,36,-.7),(3,42,0))):yurt(x,y,h0(x,y),g,2.9,120+i*32 if i<4 else 90+0*i,9,False,('kece','kece2')[i%2],1.,('bordo','lacivert')[i%2])
    # yerdeki malzeme (kullanıldıkça azalır)
    if BOS:d_=9
    if d_<2:
        t=T();[kapsul(t,(3.7+.05*(i%3),-3.4+i*.045,.05+.05*(i%4)),(5.1+.05*(i%3),-3.3+i*.045,.05+.05*(i%4)),.02,.02,6) for i in range(30)];t.ob('odun2',15)
    if d_<3:t=T();[kapsul(t,(-6.1,-2.4+i*.05,.04+.05*(i%4)),(-3.7,-2.9+i*.05,.04+.05*(i%4)),.022,.022,6) for i in range(34)];t.ob('kizil',16);cember_(-3.6,-4.3,.08,.2,.66,'kizil',17)
    if d_<4:
        t=T()
        for i,(x,y,z) in enumerate(((3.6,-5.4,.27),(4.2,-5.0,.27),(3.9,-5.2,.75))):n=len(t.v);t.torna([(.02,-.9),(.27,-.88),(.28,.9),(.02,.92)],0,0,18);t.v[n:]=[(x+c*.8+a*.6,y+c*.6-a*.8,z+b) for a,b,c in t.v[n:]]
        t.ob('kece',18,False)
    if d_<1:t=T().kutu(-1.9,-.6,-4.9,-4.8,.0,.10);t.ob('kizil',19) if 0 else None
    for i,(x,y,g) in enumerate(((-3.9,-3.4,pi-.7),(-4.8,-2.7,pi-.9),(1.9,-4.6,pi+.4),(4.6,-2.2,1.9),(-9.4,3.2,.7))):(bb.turist(x,y,0,i,g) if BG else 0)
    for x,y,g,i,k,e in () if BG or BOS else ((-4.6,-1.2,-1.9+pi,0,2,0),(4.7,-.8,1.7+pi,1,2,0),(-2.7,-5.6,2.6,3,1,0),(2.6,-5.9,-2.6,2,1,0),(-5.6,-4.7,2.2,4,0,0)):kisi(x,y,0,g,i,k,1.64,e,True)
    if BOS:t=T();[tirtik(t,.5*cos(a)-.1,.5*cos(a)+.1,.5*sin(a)-.1,.5*sin(a)+.1,0,.16,r,.02) for a in np.arange(0,6.2,.5)];t.ob('kaya',36)
    P=[] if BOS else [(r.uniform(-26,-9),r.uniform(12,30)) for _ in range(12)]+[(r.uniform(8,26),r.uniform(10,18)) for _ in range(12)];suru([(x,y,h0(x,y),r.random()*6,1.) for x,y in P]);([at(6.6,6.4,0,.9,1),at(8.4,7.6,0,1.3,0)] if not BOS else 0)
    otlar([(x,y,h0(x,y)) for x,y in((r.uniform(-16,16),r.uniform(-13,26)) for _ in range(1500)) if math.hypot(x,y)>3.4],r,.22)
    bitir(dict(kapi=(0,-2.9,1.2),kafes=(-2.3,-1.7,1.0),cember=(0,0,3.35),cubuk=(-1.3,-1.1,2.6),kece=(1.8,-2.2,1.),kusak=(-1.9,-2.2,1.28),mer=(0,0,1.7),cati=(1.1,-1.3,2.7)),gunes=(-.60,-.62,.52),guc=4.0,gg=.9)
elif ad=='EO':   # keçe yapımı
    r=random.Random(6);kam((-2.9,-6.6,4.1),(.15,.35,.35),36);h0=lambda x,y:.03*noise.noise(Vector((x*.5,y*.5,1)))-.02;n=90;v=[(x,y,h0(x,y)) for y in(-10+i*70/(n-1) for i in range(n)) for x in(-32+j*64/(n-1) for j in range(n))];ob('z',v,[(j*n+i,j*n+i+1,j*n+n+i+1,j*n+n+i) for j in range(n-1) for i in range(n-1)],'cayiry',6,False)
    t=T();[t.kutu(-2.1,2.1,-1.7+i*.075,-1.7+i*.075+.062,.0,.035) for i in range(44)];t.ob('sari',20);t=T();NX,NY=60,40   # hasır üstünde serili yün
    t.v=[(-1.85+3.7*i/NX,-1.5+1.9*j/NY,.05+.10*min(1,min(i,NX-i)/4,min(j,NY-j)/4)*(1+.5*noise.noise(Vector((i*.35,j*.35,2))))) for j in range(NY+1) for i in range(NX+1)];t.f=[(j*(NX+1)+i,j*(NX+1)+i+1,(j+1)*(NX+1)+i+1,(j+1)*(NX+1)+i) for j in range(NY) for i in range(NX)];t.ob('koyun',21,False)
    t=T();j=[(-.9,-.62),(0,-.55),(.9,-.62)]   # kırmızı motifler
    for x,y in j:   # baklava motifi
        for R_ in(.36,.19):
            V=[(x+R_*1.05*cos(q*pi/2),y+R_*.8*sin(q*pi/2),.175) for q in range(5)];[kapsul(t,A,B,.032,.032,7) for A,B in zip(V,V[1:])]
    t.ob('bordo',22,False);t=T();n_=len(t.v)
    t.torna([(.02,-2.),(.16,-2.),(.24,-1.98),(.25,1.98),(.16,2.),(.02,2.)],0,0,26);t.v=[(c,1.05+a,.27+b) for a,b,c in t.v];t.ob('kece',23,False);t=T();[halka(t,.262,0,.018,0,0,20) for _ in range(1)];V=[]   # yuvarlanan keçe rulosu ve ipleri
    for q in np.arange(-1.8,1.9,.4):n0=len(V)
    t=T()
    for q in np.arange(-1.7,1.8,.42):P=[(q+.04*sin(a),1.05+.262*cos(a),.27+.262*sin(a)) for a in np.linspace(0,2*pi,17)];[kapsul(t,A,B,.016,.016,5) for A,B in zip(P,P[1:])]
    t.ob('kahve',24)
    for i,x in enumerate((-1.45,-.5,.5,1.45)):kisi(x,1.72,0,.0+.06*(i-1.5),(1,3,5,1)[i],3,1.58,.62)
    for i,(x,y,g) in enumerate(((-2.75,-.7,-1.5+pi*0+3.0*0-.0,),(2.75,-.6,1.5))):oturan(x,y,0,g+ (0 if 0 else 0) if i else 1.6,3+2*i,2);
    t=L();t.torna([(.05,0),(.22,.05),(.30,.30),(.26,.46),(.20,.50)],0,0,18);t.tasi(-2.5,-2.2,0,0).ob('bakir_' if 0 else 'demir',25,False);T().torna([(.23,.44),(.01,.45)],-2.5,-2.2,18).ob('su',26);t=T();[t.torna([(.04,0),(.24+.05*(i%2),.08),(.26,.24),(.12,.36),(.01,.40)],2.5+.36*cos(i*1.6),-2.1+.34*sin(i*1.6),12,lambda a,q:1+.14*sin(4*a+q*20+i)) for i in range(5)];t.ob('koyun',27,False)
    yurt(-5.6,9.5,0,.35,2.9,120,9,False,'kece',1.);yurt(5.2,12,0,-.3,2.9,160,9,False,'kece2',1.,'lacivert');yurt(.2,20,0,0,2.9,200,9,False,'kece',1.);dag_kar();suru([(x,y,0,r.random()*6,1.) for x,y in((r.uniform(-9,10),r.uniform(5.5,17)) for _ in range(16)) if math.hypot(x+5.6,y-9.5)>3.6 and math.hypot(x-5.2,y-12)>3.6])
    otlar([(x,y,h0(x,y)) for x,y in((r.uniform(-8,8),r.uniform(-6,16)) for _ in range(900)) if not(abs(x)<2.4 and -2<y<2.2)],r,.18)
    bitir(dict(yun=(0,-.6,.18),rulo=(0,1.05,.5),su=(-2.5,-2.2,.5),mer=(0,0,.3),motif=(-.9,-.62,.18)),gunes=(-.60,-.55,.58),guc=4.0,gg=.95)
elif ad=='IO':   # içerisi: kapıdan bakış
    R=3.6;kam((-.30,-2.95,1.72),(.05,1.2,1.38),15.5);r=random.Random(9);T().torna([(R+.3,-.05),(R+.3,0),(.01,.001)],0,0,40).ob('toprakd',7)
    yurt(0,0,0,0,R,30,9,True,'kece2',1.,'bordo',True)
    # halılar
    def hali(x0,x1,y0,y1,m1,m2,m3,p,a=0,z=.01):
        c=((x0+x1)/2,(y0+y1)/2);D_=lambda t,m:(setattr(t,'v',[(X-c[0],Y-c[1],Z) for X,Y,Z in t.v]),t.tasi(c[0],c[1],z,a).ob(m,p));D_(L().kutu(x0,x1,y0,y1,0,.02),m1);D_(L().kutu(x0+.12,x1-.12,y0+.12,y1-.12,.02,.025),m2);D_(L().kutu(x0+.20,x1-.20,y0+.20,y1-.20,.025,.03),m1);t=L();nx=max(1,int((x1-x0-.5)/.42));ny=max(1,int((y1-y0-.5)/.42))
        for i in range(nx):
            for j in range(ny):X,Y=x0+.25+(i+.5)*(x1-x0-.5)/nx,y0+.25+(j+.5)*(y1-y0-.5)/ny;k=len(t.v);t.v+=[(X-.15,Y,.034),(X,Y-.15,.034),(X+.15,Y,.034),(X,Y+.15,.034)];t.f.append((k,k+1,k+2,k+3))
        D_(t,m3)
    hali(-1.5,1.5,1.35,2.95,'bordo','sari','lacivert',12);hali(-2.9,-1.15,-1.2,1.1,'kizil','kece','kahve',13,.05);hali(1.15,2.9,-1.2,1.1,'lacivert','kece','bordo',14,-.05)
    hali(-1.55,1.55,-2.75,-1.42,'kahve','kece','sari',11)
    # ocak: taş çember, üç ayak, kazan
    t=T();[tirtik(t,.62*cos(a)-.11,.62*cos(a)+.11,.62*sin(a)-.10,.62*sin(a)+.10,0,.14,r,.02) for a in np.arange(0,2*pi,.38)];t.ob('kaya',15);T().torna([(.55,.01),(.3,.05),(.01,.06)],0,0,20).ob('kul',16);t=T();[kapsul(t,(.36*cos(a),.36*sin(a),.06),(-.12*cos(a),-.12*sin(a),.12),.045,.035,8) for a in(.3,1.5,2.7,3.9,5.1)];t.ob('odun',17);t=T();k=T()
    for i in range(9):a=i*.7;(t if i%2 else k).torna([(.03,.10),(.085,.20),(.05,.34),(.01,.52+.06*(i%3))],.17*cos(a),.17*sin(a),9,lambda q,u:1+.15*sin(3*q+u*9))
    t.ob('alev',18,False);k.ob('kor',18,False);t=T();[kapsul(t,(.62*cos(a),.62*sin(a),0),(.03*cos(a),.03*sin(a),1.45),.022,.018,7) for a in(.5,2.6,4.7)];kapsul(t,(0,0,1.42),(0,0,1.02),.010,.010,5);P=[(.24*cos(a),0,.80+.24*sin(a)) for a in np.linspace(0,pi,9)];[kapsul(t,A,B,.011,.011,5) for A,B in zip(P,P[1:])];t.ob('demir',19);T().torna([(.05,.52),(.20,.55),(.28,.68),(.26,.80),(.29,.82)],0,0,24).ob('demir',19,False);T().torna([(.25,.78),(.01,.785)],0,0,20).ob('kece2',19)
    # başköşe: yük, sandıklar, minderler
    for i,(x,w,m) in enumerate(((-1.35,.95,'kizil'),(-.30,1.05,'turkuaz'),(.85,1.0,'bordo'))):
        T().kutu(x-w/2,x+w/2,2.92,3.36,.02,.56).ob(m,60+i);t=T();[t.kutu(x-w/2-.01,x+w/2+.01,2.905,2.93,z,z+.04) for z in(.04,.50)];[t.kutu(x+q-.02,x+q+.02,2.905,2.93,.04,.52) for q in(-w/2+.02,0,w/2-.02)];t.ob('sari',60+i);t=T();[t.torna([(.02,-w*.46),(.10,-w*.45),(.11,w*.45),(.02,w*.46)],0,0,12) for _ in(0,)];t.v=[(x+c,3.12+a*1.7,.70+b) for a,b,c in t.v];t.ob(('kece','sari','lacivert')[i],63+i,False);t=T();[t.torna([(.02,-w*.44),(.10,-w*.43),(.11,w*.43),(.02,w*.44)],0,0,12) for _ in(0,)];t.v=[(x+c,3.14+a*1.6,.91+b) for a,b,c in t.v];t.ob(('lacivert','bordo','kece')[i],66+i,False)
    # duvarda asılı kap, yay, kilim; sağda tulum, kaplar
    for a,m1,m2 in((1.05,'bordo','sari'),(2.10,'lacivert','kece')):
        n=10;v=[];rr_=R-.07
        for i in range(n+1):u=a-.17+.34*i/n;v+=[(rr_*cos(u),rr_*sin(u),.55),(rr_*cos(u),rr_*sin(u),1.45)]
        ob('k',v,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)],m1,70);v=[(p_[0]*.993,p_[1]*.993,.68+(.64 if j%2 else 0)) for j,p_ in enumerate(v)];ob('k',v,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(1,n-1)],m2,70)
    t=T();P=[(-3.05+.12*cos(a)*1.0,.95+.25*cos(a),1.15+.42*sin(a)) for a in np.linspace(-1.35,1.35,11)];[kapsul(t,A,B,.022,.022,6) for A,B in zip(P,P[1:])];kapsul(t,P[0],P[-1],.005,.005,4);t.ob('odun',71);t=T();[kapsul(t,(3.0,.5+.10*i,.15),(3.18,.55+.10*i,1.15),.02,.02,6) for i in range(1)];t.torna([(.05,0),(.19,.05),(.24,.35),(.17,.62),(.07,.74),(.09,.80)],2.72,1.62,18);t.torna([(.05,0),(.15,.04),(.19,.26),(.12,.46),(.06,.52)],2.35,2.02,18);t.ob('deri',72,False);t=T();[t.torna([(.04,.03),(.10,.05),(.13,.10),(.12,.105),(.03,.06)],x,y,14) for x,y in((-.55,1.75),(.6,1.7),(-1.65,.35),(1.6,.3),(0,1.8))];t.ob('odun2',73)
    oturan(-.42,2.25,.03,.12,0,2);oturan(.55,2.30,.03,-.15,3,1);oturan(-1.95,.55,.03,1.15,2,2);oturan(-2.05,-.45,.03,1.65,5,2,1.55);oturan(1.95,.45,.03,-1.2,1,1);oturan(2.1,-.55,.03,-1.7,4,2);oturan(1.55,1.35,.03,-.8,5,2,1.15)
    isik((0,-.05,.62),60,.16,(1,.60,.26));isik((0,0,2.75),95,.5,(.95,.96,1.));isik((-.4,-2.7,1.7),34,.6,(1,.94,.84))
    bitir(dict(ocak=(0,0,.35),tor=(0,2.3,.85),cember=(0,0,3.12),kazan=(0,0,.7),mer=(0,0,1.2),sandik=(-1.35,2.95,.4)),gunes=(-.25,-.35,.90),guc=3.6,gg=1.05)
elif ad=='HO':   # göç
    r=random.Random(8);kam((-9.5,-14.5,4.2),(1.2,-.6,1.75),40);h0=lambda x,y:.25*noise.noise(Vector((x*.07,y*.07,1)))+max(0,y-26)*.05-.05;n=130;v=[(x,y,h0(x,y)) for y in(-26+i*200/(n-1) for i in range(n)) for x in(-110+j*220/(n-1) for j in range(n))];ob('z',v,[(j*n+i,j*n+i+1,j*n+n+i+1,j*n+n+i) for j in range(n-1) for i in range(n-1)],'cayiry',6,False);dag_kar()
    g=pi/2-.12;yo=lambda u:(-6.5+u*4.6,-3.2+u*.62)   # kervan soldan sağa
    for i,yk in enumerate((3,1,2,2,1,2,3)):x,y=yo(i);deve_(x,y,h0(x,y),g,80+i*5,yk)
    for i in range(7):x,y=yo(i+.44);kisi(x,y-1.35,h0(x,y),g,i,0,1.6,0,True) if i%2 else at(x+.3,y-2.6,h0(x,y-2.6),g,i,True)
    at(19.5,-.6,h0(19,-.6),g,3,True);at(23,.6,h0(23,.6),g,0,True)
    P=[(r.uniform(-12,26),r.uniform(3.6,9.5)) for _ in range(70)]+[(r.uniform(-7.,4),r.uniform(-9.5,-7.4)) for _ in range(12)];suru([(x,y,h0(x,y),g+r.uniform(-.4,.4),1.05) for x,y in P])
    for i in range(3):   # sökülen evlerin yerde kalan izleri
        x,y=(-14+i*9,16+3*(i%2));T().torna([(2.9,h0(x,y)+.0),(2.9,h0(x,y)+.06),(.01,h0(x,y)+.07)],x,y,30).ob('toprakd',7);t=T();[tirtik(t,x+.5*cos(a)-.1,x+.5*cos(a)+.1,y+.5*sin(a)-.1,y+.5*sin(a)+.1,h0(x,y),h0(x,y)+.22,r,.03) for a in np.arange(0,6.2,.6)];t.ob('kaya',36)
    otlar([(x,y,h0(x,y)) for x,y in((r.uniform(-22,32),r.uniform(-15,30)) for _ in range(1500))],r,.28);t=T()
    for _ in range(40):x,y=r.uniform(-20,30),r.uniform(-13,40);s=r.uniform(.1,.45);tirtik(t,x,x+s*1.4,y,y+s,h0(x,y)-.1,h0(x,y)+s*.6,r,.05)
    t.ob('kaya',35);x1,y1=yo(1);x0,y0=yo(0);x2,y2=yo(2)
    bitir(dict(kafes=(x1,y1-.6,1.6),cember=(x0,y0,3.0),kece=(x2,y2-.8,1.6),mer=(4,-1,1.6),bas=(16,0,1.5)),gunes=(-.55,-.62,.55),guc=4.2,gg=.9)
elif ad=='TO':   # içeriden yukarı: çember ve gökyüzü
    R=2.9;kam((.0,-.55,.75),(.0,.10,3.1),21);yurt(0,0,0,0,R,30,9,True,'kece2',1.,'bordo',True);isik((0,-.2,.6),45,.3,(1,.66,.32));isik((.5,.4,1.9),16,.5,(1,.9,.75))
    bitir(dict(cember=(CR,0,3.12),mer=(0,0,3.12)),gunes=(-.35,-.30,.88),guc=3.4,gg=1.2)
