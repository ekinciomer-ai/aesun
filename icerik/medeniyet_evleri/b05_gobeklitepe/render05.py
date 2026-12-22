"""Bölüm 5 · Göbeklitepe. V5 bugün geniş, T5 1994 geniş, U5 MÖ 9500 geniş, R5 bugün D yapısı, B5 taşsız çukur, D5 tamam, C5 çatılı ihtimal, K5 orta taş yakın, O5 ocak ve taşıma"""
from sahne import *
RR=random.Random(505)
M['kirec']=mat('kirec',(.80,.70,.52),.9,o=.7);M['kirec2']=mat('kirec2',(.72,.60,.42),.9,o=.9);M['kabart']=mat('kabart',(.88,.79,.61),.9,o=.8);M['bozkir']=mat('bozkir',(.66,.56,.27),.95,o=.05);M['ot']=mat('ot',(.44,.48,.19),.95,o=.05);M['kir']=mat('kir',(.62,.46,.28),.95,o=.08)
M['deri1']=mat('deri1',(.50,.29,.14),o=2);M['deri2']=mat('deri2',(.82,.74,.56),o=2);M['deri3']=mat('deri3',(.17,.13,.10),o=2);M['beyaz']=mat('beyaz',(.95,.95,.92),.5,o=.05);M['celik']=mat('celik',(.45,.48,.50),.4,o=.05);M['saz']=mat('saz',(.70,.55,.28),o=3);M['yol']=mat('yol',(.60,.42,.26),o=1);M['kor']=mat('kor',(.98,.42,.08),.6);M['asfalt']=mat('asfalt',(.42,.42,.42),o=.05)
def karis(ad_,c1,c2,olcek):   # iki toprak renginin yumuşak karışımı
    m=mat(ad_,c1,.95,o=1);n=m.node_tree.nodes
    for x in n:
        if x.type=='TEX_NOISE':x.inputs['Scale'].default_value=olcek;x.inputs['Detail'].default_value=5
        if x.type=='VALTORGB':e=x.color_ramp.elements;e[0].position=.44;e[1].position=.56;e[0].color=(*c1,1);e[1].color=(*c2,1)
    M[ad_]=m
karis('bozkir2',(.66,.56,.27),(.40,.46,.17),.035);karis('kir2',(.60,.45,.27),(.66,.56,.27),.03);karis('bozkir3',(.66,.56,.27),(.46,.48,.19),.16);karis('kir3',(.60,.45,.28),(.68,.55,.36),.2)
def tirtik(t,x0,x1,y0,y1,z0,z1,r,e=.03):   # hafif çarpık taş blok
    n=len(t.v);t.v+=[(x+r.uniform(-e,e),y+r.uniform(-e,e),z+r.uniform(-e,e)*.6) for z in(z0,z1) for y in(y0,y1) for x in(x0,x1)];t.f+=[tuple(n+i for i in q) for q in((0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5))]
def serit(t,pts,w,X,o,isa):   # geniş yüzde (sabit X) kalın çizgi; pts: (y,z)
    for i,((y0,z0),(y1,z1)) in enumerate(zip(pts,pts[1:])):
        d=math.hypot(y1-y0,z1-z0)+1e-6;ny,nz=-(z1-z0)/d*w/2,(y1-y0)/d*w/2;ey,ez=(y1-y0)/d*w*.18,(z1-z0)/d*w*.18;k=len(t.v)
        q=[(y0-ey+ny,z0-ez+nz),(y1+ey+ny,z1+ez+nz),(y1+ey-ny,z1+ez-nz),(y0-ey-ny,z0-ez-nz)]
        t.v+=[(X,a,b) for a,b in q]+[(X+isa*(o+.001*i),a,b) for a,b in q];t.f+=[(k+4,k+5,k+6,k+7)]+[(k+j,k+(j+1)%4,k+4+(j+1)%4,k+4+j) for j in range(4)]
def poli(t,P,X,o,isa,y0,z0,s,yon=1):
    k=len(t.v);n=len(P);t.v+=[(X,y0+a*s*yon,z0+b*s) for a,b in P]+[(X+isa*o,y0+a*s*yon,z0+b*s) for a,b in P];t.f+=[tuple(k+n+i for i in range(n))]+[(k+i,k+(i+1)%n,k+n+(i+1)%n,k+n+i) for i in range(n)]
TILKI=[(-.50,.18),(-.62,.30),(-.52,.34),(-.50,.44),(-.42,.36),(-.30,.33),(.10,.34),(.34,.36),(.62,.60),(.80,.62),(.66,.42),(.42,.22),(.44,-.12),(.36,-.12),(.30,.12),(.24,.12),(.16,-.08),(.08,-.08),(.12,.14),(-.16,.14),(-.22,-.12),(-.30,-.12),(-.26,.14),(-.34,.12),(-.44,-.08),(-.52,-.08),(-.40,.18)]
KUS=[(-.5,.55),(-.30,.62),(-.24,.50),(-.20,.28),(0,.22),(.34,.10),(.52,-.05),(.30,-.02),(.10,-.06),(.08,-.40),(.18,-.46),(.02,-.46),(.02,-.08),(-.08,-.06),(-.10,-.40),(0,-.46),(-.16,-.46),(-.16,-.02),(-.30,.10),(-.32,.44)]
def ttas(x,y,z,rot,h,d,w,pid,tip='',kirik=0,r=RR):
    """T biçimli taş: geniş yüzler ±X, dar ön yüz -Y"""
    t=L();bh=h*.215;hd=d*1.62;sh=h-bh
    if kirik:sh=kirik
    n=7
    for i in range(n):   # gövde, kaba kenar
        z0,z1=sh*i/n,sh*(i+1)/n;k=len(t.v);a=w/2
        if i==0:P0=[(-a,-d/2),(a,-d/2),(a,d/2),(-a,d/2)]
        P1=[(p+r.uniform(-.012,.012),q+r.uniform(-.018,.018)) for p,q in[(-a,-d/2),(a,-d/2),(a,d/2),(-a,d/2)]]
        t.v+=[(p,q,z0) for p,q in P0]+[(p,q,z1) for p,q in P1];t.f+=[(k+j,k+(j+1)%4,k+4+(j+1)%4,k+4+j) for j in range(4)];P0=P1
    t.f.append((len(t.v)-4,len(t.v)-3,len(t.v)-2,len(t.v)-1))
    if not kirik:
        a=w/2+.03;b=hd/2;prf=[(-b*.80,sh-.03),(b*.72,sh-.03),(b,sh+bh*.25),(b*.97,sh+bh*.9),(b*.86,h),(-b*.90,h),(-b,sh+bh*.88),(-b*.98,sh+bh*.2)];k=len(t.v);m=len(prf)
        t.v+=[(-a,q,s2) for q,s2 in prf]+[(a,q,s2) for q,s2 in prf];t.f+=[tuple(k+i for i in reversed(range(m))),tuple(k+m+i for i in range(m))]+[(k+i,k+(i+1)%m,k+m+(i+1)%m,k+m+i) for i in range(m)]
    t.tasi(x,y,z,rot).ob('kirec',pid);g=L()
    if tip=='insan':
        for i2 in(-1,1):
            X=i2*w/2
            serit(g,[(d*.06,sh*.95),(d*.12,sh*.72),(d*.10,sh*.60),(-d*.10,sh*.50),(-d*.34,sh*.455),(-d*.5,sh*.45)],d*.135,X,.10,i2)
            serit(g,[(-d*.5,sh*.335),(d*.5,sh*.335)],h*.030,X,.07,i2)
            for q in range(5):serit(g,[(-d*.40+q*d*.2,sh*.322),(-d*.40+q*d*.2,sh*.348)],.045,X,.095,i2)
            for q in range(4):   # ön yüze dönen parmaklar
                zf=sh*(.475-.017*q);x0,x1=sorted((i2*w/2,i2*(w*.10+.02*q)));g.kutu(x0,x1,-d/2-.10,-d/2+.01,zf-.030,zf+.030)
        poli(g,TILKI,w/2,.04,1,d*.02,sh*.66,.0,1) if 0 else None
        g.kutu(-w/2,w/2,-d/2-.035,-d/2,sh*.335-h*.015,sh*.335+h*.015).kutu(-.07,.07,-d/2-.06,-d/2,sh*.335-h*.022,sh*.335+h*.022)
        k=len(g.v);P=[(-.13,sh*.318),(.13,sh*.318),(.11,sh*.25),(.055,sh*.20),(.075,sh*.12),(0,sh*.055),(-.075,sh*.12),(-.055,sh*.20),(-.11,sh*.25)];m=len(P);g.v+=[(p,-d/2,q) for p,q in P]+[(p,-d/2-.09,q) for p,q in P];g.f+=[tuple(k+m+i for i in range(m))]+[(k+i,k+(i+1)%m,k+m+(i+1)%m,k+m+i) for i in range(m)]
        g.kutu(-w*.22,-w*.10,-d/2-.03,-d/2,sh*.62,sh*.90).kutu(w*.10,w*.22,-d/2-.03,-d/2,sh*.62,sh*.90)
    elif tip and not kirik:
        for i2 in(-1,1):
            X=i2*w/2
            if tip=='tilki':poli(g,TILKI,X,.04,i2,0,sh*.58,d*.62)
            elif tip=='kus':poli(g,KUS,X,.04,i2,0,sh*.66,d*.80);poli(g,KUS,X,.04,i2,.03,sh*.36,d*.66)
            elif tip=='yilan':
                for q in(-.28,0,.28):serit(g,[(d*q+d*.05*sin(j*1.1+q*9),sh*(.88-.055*j)) for j in range(11)],d*.055,X,.035,i2);poli(g,[(-.5,0),(0,.8),(.5,0),(0,-.4)],X,.04,i2,d*q+d*.05*sin(q*9),sh*.89,d*.10)
    if g.v:g.tasi(x,y,z,rot).ob('kabart',pid)
EA,EB=8.6,7.3   # iç duvar yarıçapları
ACI=[-68,-38,-8,22,50,78,106,136,166,196,226]   # 11 çevre taşı (derece); giriş yönü boş
def cukur(o=(0,0,0),detay=True,yik=False,pid0=30,r=None,YZ=2.5,a=EA,b=EB,dis=None):
    """oval duvar, seki ve taban; YZ: dış zemin kotu"""
    r=r or random.Random(7);ox,oy,oz=o
    v=[];f=[];n=72
    T0=L()
    for i in range(n):p=2*pi*i/n;T0.v.append((a*1.08*cos(p),b*1.08*sin(p),0))
    T0.f.append(tuple(range(n)));T0.tasi(ox,oy,oz,0).ob('kirec2',pid0+3)
    v=[];f=[]
    for i in range(n):p=2*pi*i/n;v+=[(ox+a*1.077*cos(p),oy+b*1.077*sin(p),oz-.05),(ox+a*1.077*cos(p),oy+b*1.077*sin(p),oz+YZ+.05)]
    ob('ard',v,[(2*i,(2*i+2)%(2*n),(2*i+3)%(2*n),2*i+1) for i in range(n)],'kir',pid0+3,False)
    t=L();ks=int(YZ/.21)
    for s,(ka,kb) in enumerate(((a,b),)):
        for j in range(ks+1):
            u=r.random();cev=2*pi*(a+b)/2;p=u*.05
            while p<2*pi:
                g=r.uniform(.34,.75) if detay else 1.3;dp=g/((a+b)/2);q=p+dp/2;h=1 if not yik else (.62+.38*noise.noise(Vector((q*1.7,3,1)))*1.8)
                if j*.21<YZ*h+.05:
                    c,s2=cos(q),sin(q);R0=1+(r.uniform(-.004,.006));m=len(t.v);tirtik(t,-g/2+.012,g/2-.012,0,.62,j*.21,j*.21+.195,r,.02)
                    for e in range(m,len(t.v)):
                        X,Y,Z=t.v[e];al=math.atan2(b*b*0+a*s2*1,b*c);t.v[e]=(a*R0*c+cos(al)*Y-sin(al)*X,b*R0*s2+sin(al)*Y+cos(al)*X,Z)
                p+=dp
    t.tasi(ox,oy,oz,0).ob('kirec2',pid0)
    t=L();N=40   # seki
    for i in range(N):
        p0,p1=2*pi*i/N,2*pi*(i+1)/N
        if yik and r.random()<.22:continue
        for (k0,k1,z0,z1) in((.885,1.0,0,.46),(.875,1.0,.46,.58)):
            k=len(t.v);dd=.004
            for z in(z0,z1):t.v+=[(a*k0*cos(p0+dd),b*k0*sin(p0+dd),z),(a*k0*cos(p1-dd),b*k0*sin(p1-dd),z),(a*k1*cos(p1-dd),b*k1*sin(p1-dd),z),(a*k1*cos(p0+dd),b*k1*sin(p0+dd),z)]
            t.f+=[(k+4,k+5,k+6,k+7),(k,k+1,k+5,k+4),(k+1,k+2,k+6,k+5),(k+3,k,k+4,k+7)]
    t.tasi(ox,oy,oz,0).ob('kirec',pid0+1)
TIP=['tilki','yilan','kus','','tilki','kus','yilan','','kus','tilki','yilan']
def taslar(o=(0,0,0),orta=True,yik=False,pid=40,a=EA,b=EB,s=1.,n=None,detay=True):
    ox,oy,oz=o;A=ACI if n is None else [-60+i*300/n for i in range(n)]
    for i,g in enumerate(A):
        p=radians(g);x,y=a*.985*cos(p),b*.985*sin(p);kr=0
        if yik and i in(3,7,10):kr=(1.5,2.2,1.1)[(3,7,10).index(i)]
        ttas(ox+x,oy+y,oz,p+pi/2-pi,(3.5+.35*sin(i*2.3))*s,1.02*s,.36*s,pid+2+i,TIP[i%11] if detay else '',kr)
    if orta:
        for i,x in enumerate((-1.75,1.75)):
            T().kutu(ox+x-.62*s,ox+x+.62*s,oy-1.15*s,oy+1.15*s,oz,oz+.2).ob('kirec2',pid+i);ttas(ox+x,oy,oz+.2,0,5.5*s,1.5*s,.48*s,pid+i,'insan')
radians=math.radians
def disari(YZ,m,m2=None,R=60,r=None,a=EA,b=EB):   # çukur çevresindeki zemin
    v=[];f=[];N=80;K=[1.075,1.25,1.6,2.2,3.2,5,9]
    for k in K:
        for i in range(N):
            p=2*pi*i/N;x,y=a*k*cos(p),b*k*sin(p);v.append((x,y,YZ-.02+(0 if k<1.1 else .35*noise.noise(Vector((x*.12,y*.12,1)))+max(0,y-9)*.12)))
    for j in range(len(K)-1):
        for i in range(N):f.append((j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i))
    ob('dis',v,f,m,6,False)
def taslik(n,YZ,pid,r,m='kirec',a=EA,b=EB):
    t=T()
    for _ in range(n):
        p=r.random()*2*pi;k=r.uniform(1.18,3.2);x,y=a*k*cos(p),b*k*sin(p);s=r.uniform(.08,.42);tirtik(t,x,x+s*1.4,y,y+s,YZ-.1+max(0,y-9)*.12,YZ+s*.6+max(0,y-9)*.12,r,.05)
    t.ob(m,pid)
def otlar(n,YZ,pid,r,m='ot',a=EA,b=EB,kmin=1.2):
    t=T()
    for _ in range(n):
        p=r.random()*2*pi;k=r.uniform(kmin,3.4);x,y=a*k*cos(p),b*k*sin(p);z=YZ+max(0,y-9)*.12-.05
        for q in range(6):
            g=r.random()*6.28;h=r.uniform(.25,.6);j=len(t.v);t.v+=[(x-.03,y,z),(x+.03,y,z),(x+.18*cos(g),y+.18*sin(g),z+h)];t.f.append((j,j+1,j+2))
    t.ob(m,pid)
POZ=dict(dur=((.1,-.5),(.15,-.5)),ver=((.8,-.1),(.8,-.15)),isaret=((.9,.35),(.1,-.5)),cek=((.95,-.12),(.9,-.2)),kaldir=((.6,.7),(.6,.7)))
def grup(P,pid=90):
    for i,(x,y,z,g,p) in enumerate(P):insan(x,y,z,g,('deri1','deri2','deri3')[i%3],pid+i%6,POZ[p],1.60+.03*(i%4),.55 if p=='cek' else 0,.15 if p=='cek' else .08)
def ates_yeri(x,y,z,pid=70):
    t=T();r=random.Random(int(x*10))
    for i in range(9):g=2*pi*i/9;tirtik(t,x+.5*cos(g)-.13,x+.5*cos(g)+.13,y+.5*sin(g)-.13,y+.5*sin(g)+.13,z,z+.2,r)
    t.ob('kirec2',pid);t=T();[kapsul(t,(x-.35*cos(k),y-.35*sin(k),z+.05),(x+.3*cos(k),y+.3*sin(k),z+.22),.05,.05,7) for k in(0,1.,2.1)];t.ob('ahsap',pid);t=T();[t.torna([(.12,z+.1),(.14,z+.25),(.07,z+.5),(.004,z+.8-.1*i)],x+.12*cos(i*2.1),y+.12*sin(i*2.1),8) for i in range(3)];t.ob('kor',pid,False)
G5=dict(gunes=(.50,-.55,.66),guc=4.2,gg=.85)
NKD=dict(orta=(1.75,-.8,5.2),orta2=(-1.75,-.8,4.6),alt=(2.6,-1.,.25),ust=(2.6,-1.,5.65),cevre=(EA*cos(radians(22)),EB*sin(radians(22)),3.2),cevre2=(EA*cos(radians(166)),EB*sin(radians(166)),3.2),seki=(-6.2,-4.6,.6),cati=(3.4,2.,6.2),yol=(11.,-3.,3.))
if ad in('R5','B5','D5','C5'):
    kam((8.2,-18.5,24.5),(.1,-.1,1.2),49);r=random.Random(12)
    if ad=='R5':
        cukur(yik=True);taslar(yik=True);disari(2.45,'kir3',r=r);taslik(260,2.4,34,r);t=T()
        for i in range(130):p=r.random()*6.28;k=r.random()**.5*.8;x,y=EA*k*cos(p),EB*k*sin(p);s=r.uniform(.06,.24);tirtik(t,x,x+s*1.4,y,y+s,0,s*.6,r,.03)
        t.ob('kirec2',34)
        t=T()   # orta taşların destekleri
        for x in(-1.75,1.75):
            for s2 in(-1,1):
                for y in(-.55,.55):kapsul(t,(x+s2*1.25,y,0),(x+s2*.3,y,3.3),.045,.045,8)
            t.kutu(x-.36,x+.36,-.85,-.78,3.2,3.32).kutu(x-.36,x+.36,.78,.85,3.2,3.32).kutu(x-.36,x-.3,-.8,.8,3.2,3.32).kutu(x+.3,x+.36,-.8,.8,3.2,3.32)
        # koruma çatısının ayakları ve ziyaretçi yolu
        w=T();N=40;P=[(1.42*EA*cos(q),1.42*EB*sin(q)) for q in(radians(-62+i*250/N) for i in range(N+1))];P2=[(1.68*EA*cos(q),1.68*EB*sin(q)) for q in(radians(-62+i*250/N) for i in range(N+1))]
        for i in range(N):
            k=len(w.v);w.v+=[(*P[i],3.5),(*P[i+1],3.5),(*P2[i+1],3.5),(*P2[i],3.5),(*P[i],3.35),(*P[i+1],3.35)];w.f+=[(k,k+1,k+2,k+3),(k,k+4,k+5,k+1)]
            for Q in(P,P2):kapsul(t,(*Q[i],3.5),(*Q[i],4.5),.03,.03,6);kapsul(t,(*Q[i],4.5),(*Q[i+1],4.5),.03,.03,6);kapsul(t,(*Q[i],4.05),(*Q[i+1],4.05),.015,.015,5)
            if i%4==0:kapsul(t,(*P[i],2.2),(*P[i],3.4),.07,.07,8);kapsul(t,(*P2[i],2.2),(*P2[i],3.4),.07,.07,8)
        w.ob('yol',20)
        for q in(20,62,104,146,188):g=radians(q);x,y=2.05*EA*cos(g),2.1*EB*sin(g);kapsul(t,(x,y,2),(x*1.05,y*1.05,17),.2,.2,12)
        t.ob('celik',21);c=T();n=30   # çatının yalnız arka kenarı kadraja girer
        for i in range(n):
            q0,q1=radians(5+i*170/n),radians(5+(i+1)*170/n);k=len(c.v)
            for q in(q0,q1):c.v+=[(2.25*EA*cos(q),2.3*EB*sin(q),15.5+1.2*sin(q*2)),(1.75*EA*cos(q),1.75*EB*sin(q),18.5+1.0*sin(q*2))]
            c.f.append((k,k+2,k+3,k+1))
        c.ob('beyaz',22)
        import bugun as bb
        for i,q in enumerate((2,8,24,31,52,57,63,84,97,101,122,140,146,165)):
            g=radians(q);k=1.53+.06*sin(i*3);bb.turist(k*EA*cos(g),k*EB*sin(g),3.52,i,g-pi/2+r.uniform(-.3,.3))
        bitir(NKD,guc=2.0,gunes=(.50,-.55,.66),gok=(.92,.95,1.),gg=1.15)
    else:
        cukur();(taslar() if ad!='B5' else [T().kutu(x-.62,x+.62,-1.15,1.15,0,.2).ob('kirec2',40+i) for i,x in enumerate((-1.75,1.75))]);disari(2.45,'bozkir3',r=r);taslik(240,2.4,34,r);otlar(900,2.45,35,r)
        if ad=='C5':   # ihtimal: ahşap kirişli düz çatı (yarısı açık)
            t=T()
            for i in range(9):y=-1.2+i*1.05;w=EA*1.07*math.sqrt(max(.05,1-(y/(EB*1.12))**2));kapsul(t,(-w,y,3.75),(-1.75,y,5.95),.13,.12,9);kapsul(t,(w,y,3.75),(1.75,y,5.95),.13,.12,9);kapsul(t,(-1.9,y,5.9),(1.9,y,5.9),.12,.12,9)
            t.ob('ahsap',71);t=T()
            for i in range(8):
                y=-.9+i*1.05
                for s2 in(-1,1):
                    for j in range(7):
                        u0,u1=j/7,(j+1)/7;w=EA*1.05*math.sqrt(max(.05,1-(y/(EB*1.12))**2));xa,xb=1.75+(w-1.75)*u0,1.75+(w-1.75)*u1;za,zb=6.02-2.2*u0,6.02-2.2*u1;k=len(t.v)
                        if i<3 and j<5 and s2>0:continue
                        t.v+=[(s2*xa,y-.5,za+.05),(s2*xb,y-.5,zb+.05),(s2*xb,y+.56,zb+.05),(s2*xa,y+.56,za+.05),(s2*xa,y-.5,za+.2),(s2*xb,y-.5,zb+.2),(s2*xb,y+.56,zb+.17),(s2*xa,y+.56,za+.17)];t.f+=[(k+4,k+5,k+6,k+7),(k,k+1,k+5,k+4),(k,k+3,k+2,k+1),(k+1,k+2,k+6,k+5),(k,k+4,k+7,k+3)]
            t.ob('saz',72)
        grup([(-.3,-3.6,0,.2,'isaret'),(.7,-4.2,0,-2.6,'dur'),(3.9,-3.2,0,-1.0,'ver'),(-4.4,-2.4,0,1.1,'dur'),(-5.2,1.8,0,1.6,'dur'),(5.4,1.5,0,-1.5,'kaldir'),(10.6,-5.3,2.45,-1.2,'ver'),(11.6,-4.6,2.45,-1.5,'dur'),(-11.2,-1.5,2.45,1.4,'isaret'),(-10.6,3.,2.6,1.7,'dur'),(2.8,-10.4,2.45,3.0,'dur'),(1.5,-10.9,2.45,-2.9,'ver')])
        ates_yeri(-3.6,-4.6,0)
        def YD(u):a=radians(-118+52*u);R=27.5-6.5*u;return ((R*cos(a),R*sin(a),17-6.5*u),(0,0,1.6+.4*u),42+3*u)
        bitir(NKD,**G5,YOL=YD if len(sys.argv)>4 else None)
elif ad=='K5':
    kam((4.5,-5.3,1.75),(1.2,0,2.95),35);r=random.Random(12);cukur();taslar();disari(2.45,'bozkir3',r=r);otlar(900,2.45,35,r);grup([(3.55,-1.35,0,-2.1,'isaret'),(-3.4,2.4,0,1.2,'dur')])
    sh=5.5*(1-.215);y=-.75;z=.2;bitir(dict(kol=(1.99,.08,z+sh*.66),el=(1.75,y,z+sh*.45),kemer=(1.99,-.4,z+sh*.335),post=(1.75,y,z+sh*.2),bas=(1.99,0,5.2)),gunes=(.72,-.60,.55),guc=4.4,gg=.9)
elif ad=='O5':
    kam((7.,-17.,8.2),(-.4,4.5,1.9),35);r=random.Random(31)
    v=[];f=[];nx,ny=70,80
    hz=lambda x,y:.25*noise.noise(Vector((x*.16,y*.16,5)))+max(0,y-16)*.13
    for j in range(ny):
        for i in range(nx):x=-60+i*120/(nx-1);y=-22+j*2.0;v.append((x,y,(hz(x,y) if not(-6<x<6.5 and -9<y<3.5) else 0)-.02))
    ob('z',v,[(j*nx+i,j*nx+i+1,j*nx+nx+i+1,j*nx+nx+i) for j in range(ny-1) for i in range(nx-1)],'bozkir3',6,False)
    # kayalık: T biçimli taş çevresi oyulmuş
    t=T();u=T();sx,sy=-.6,-5.2;tk=lambda x,y:(abs(x-sx)<.75 and -2.9<=y-sy<=2.0) or (abs(x-sx)<1.45 and 2.0<y-sy<=3.4)
    def ark(x,y):return any(tk(x+a,y+b) for a in(-.55,0,.55) for b in(-.55,0,.55))
    q=.275
    for i in range(46):
        for j in range(46):
            x,y=-6.5+i*q,-9.6+j*q;c=(x+q/2,y+q/2)
            if math.hypot((c[0]-sx)/6.4,(c[1]-sy+.2)/6.)>1+.08*sin(c[0]*2.1+c[1]):continue
            if tk(*c):u.kutu(x,x+q+.001,y,y+q+.001,-.5,.42)
            elif ark(*c):t.kutu(x,x+q+.001,y,y+q+.001,-.6,-.38+.03*r.random())
            else:t.kutu(x,x+q+.001,y,y+q+.001,-.6,.40+.05*noise.noise(Vector((c[0]*.8,c[1]*.8,2))))
    t.ob('kirec2',30);u.ob('kirec',40);t=T()
    for _ in range(170):
        x,y=r.uniform(-7,7),r.uniform(-11,1)
        z=.42 if not ark(x,y) else -.36
        if tk(x,y) or math.hypot((x-sx)/6.2,(y-sy)/5.8)>1:z=0
        if tk(x,y):continue
        s=r.uniform(.05,.2);tirtik(t,x,x+s*1.4,y,y+s,z-.03,z+s*.7,r,.03)
    t.ob('kirec',34)
    for x,y,g in((-2.6,-6.,-1.4),(1.5,-6.8,1.5),(1.8,-3.,1.9),(-3.0,-3.0,-1.7)):insan(x,y,.42,g,('deri1','deri2','deri3')[int(abs(x)*3)%3],90+int(abs(y)),((.75,-.55),(.75,-.50)),1.64,.95,.12)
    # taşınan taş: kızak ve tomruklar, halat çekenler
    X,Y=.6,8.2;t=T()
    for i in range(9):kapsul(t,(X-2.3+i*.85,Y-1.6,.17),(X-2.3+i*.85,Y+1.6,.17),.15,.15,10)
    t.kutu(X-2.9,X+2.9,Y-.85,Y-.6,.32,.52).kutu(X-2.9,X+2.9,Y+.6,Y+.85,.32,.52);[t.kutu(X-2.6+i*1.3,X-2.5+i*1.3+.1,Y-1.,Y+1.,.52,.62) for i in range(5)];t.ob('ahsap',60)
    s0=L();s0.kutu(-2.6,1.4,-.7,.7,0,.5).kutu(1.402,2.6,-1.15,1.15,.001,.501);s0.tasi(X,Y,.62,0).ob('kirec',61);H=T();kp=[]
    for k,yy in enumerate((-1.1,1.1)):
        for i in range(7):kp.append((X-4.6-i*1.25,Y+yy*(1+.10*i)+(i%2)*.3,0,pi/2*3+0,'cek'))
        pts=[(X-2.6,Y+yy*.6,.85)]+[(X-4.4-i*1.25,Y+yy*(1+.10*i),1.02-.05*sin(i*2)) for i in range(8)]
        for p0,p1 in zip(pts,pts[1:]):kapsul(H,p0,p1,.035,.035,6)
    H.ob('saz',62);grup([(x,y,hz(x,y),pi*1.5+pi if 0 else -pi/2,p) for x,y,z,g,p in kp]);grup([(X+3.6,Y-.6,0,-pi/2,'cek'),(X+3.7,Y+.7,0,-pi/2,'cek'),(X+1.,Y-2.6,0,-1.2,'isaret')],93)
    # uzakta tepe ve taş halkalar
    for cx,cy,zz in((-9,40,3.4),(8,47,4.2)):
        for i in range(9):p=2*pi*i/9;ttas(cx+6*cos(p),cy+5*sin(p),zz-.6,p-pi/2,3.6,1.,.4,50+i)
        for x in(-1.2,1.2):ttas(cx+x,cy,zz-.4,0,5.2,1.4,.45,48)
    t=T();r2=random.Random(2)
    for _ in range(46):
        x,y=r2.uniform(-50,50),r2.uniform(24,110);z=hz(x,y)-.2;h=r2.uniform(2.6,5)
        if abs(x)<18 and y<56:continue
        t.torna([(.12,z),(.12,z+h*.35),(h*.26,z+h*.42),(h*.36,z+h*.6),(h*.26,z+h*.85),(.1,z+h)],x,y,11,lambda a,q:1+.13*sin(4*a+q*3+x))
    t.ob('selvi',7,False);t=T()
    for _ in range(1400):
        x,y=r2.uniform(-26,26),r2.uniform(-12,50)
        if -7<x<6.5 and -12<y<2 or -14<x<5 and 5<y<11.5:continue
        z=hz(x,y)-.05
        for q in range(5):g=r2.random()*6.28;h=r2.uniform(.25,.6);j=len(t.v);t.v+=[(x-.03,y,z),(x+.03,y,z),(x+.18*cos(g),y+.18*sin(g),z+h)];t.f.append((j,j+1,j+2))
    t.ob('ot',35);bitir(dict(ocak=(-.6,-5.2,.45),kizak=(X,Y,1.2),halat=(X-7,Y-1.4,1.)),gunes=(.45,-.62,.62),guc=4.2,gg=.85)
elif ad in('V5','T5','U5'):
    kam((36,-80,58),(1.5,0,9.),43);S.camera.data.clip_end=20000;r=random.Random(77)
    ENC=[(3,-8,1.0),(-17,-2,.92),(-2,11,.88),(19,7,.80)] # D, C, B, A yerleşimi temsilî
    def tz(x,y):
        d=1/(1+((x+2)/62)**4+((y-6)/52)**4);n=noise.noise(Vector((x*.02,y*.02,3)));return 15*d+3.2*n*(1-d*.6)+.5*noise.noise(Vector((x*.09,y*.09,8)))-max(0,-y-60)*.05
    def dz(x,y):
        z=tz(x,y)
        if ad=='T5':return z+1.2/(1+((x)/30)**4+((y-3)/26)**4)
        for cx,cy,s in ENC:
            k=math.hypot((x-cx)/(EA*s*1.1),(y-cy)/(EB*s*1.1))
            if k<1:return tz(cx,cy)-2.9*s
        return z
    v=[];f=[];XX=[-520+i*16 for i in range(27)]+[-88+i*1.35 for i in range(132)]+[92+i*16 for i in range(30)];YY=[-150+i*2.8 for i in range(34)]+[-54.7+i*1.35 for i in range(79)]+[54+i*8 for i in range(30)]+[330,420,560,760,1100,1600,2600]
    for y in YY:
        for x in XX:v.append((x*(1+max(0,y-300)/500),y,dz(x,y) if abs(x)<110 and -90<y<120 else tz(x,y)-min(9,max(0,y-120)*.05)))
    nx=len(XX);F=[(j*nx+i,j*nx+i+1,j*nx+nx+i+1,j*nx+nx+i) for j in range(len(YY)-1) for i in range(nx-1)]
    yam=lambda q:noise.noise(Vector((v[q[0]][0]*.035,v[q[0]][1]*.035,6)))>(.02 if ad=='U5' else .16)
    ob('arazi',v,F,'kir2' if ad=='T5' else 'bozkir2',6,False)
    v=[];f=[]
    for j,(yy,hh) in enumerate(((2300,120),(3300,230))):
        n=len(v)
        for i in range(90):x=-2900+i*65;q=max(0,noise.noise(Vector((i*.12,j*5.,2)))+.35)*hh;v+=[(x,yy,-40),(x,yy,q-8)]
        for i in range(89):b=n+2*i;f.append((b,b+2,b+3,b+1))
    ob('dag',v,f,'tepe',9)
    if ad!='U5':   # ova tarlaları
        for i in range(60):x,y=r.uniform(-500,600),r.uniform(620,1300);w,d=r.uniform(40,120),r.uniform(40,120);a=r.uniform(-.2,.2);t=L();t.v+=[(-w/2,-d/2,0),(w/2,-d/2,0),(w/2,d/2,0),(-w/2,d/2,0)];t.f.append((0,1,2,3));t.tasi(x,y,tz(x,y)-min(9,max(0,y-120)*.05)+.6+.01*i,a).ob(r.choice(('ot','kir','bozkir')),11+i%4)
    P=[];BOS=[(cx,cy,14*s) for cx,cy,s in ENC]
    def bosluk(x,y,p=0):return all((x-a)**2+(y-b)**2>(c+p)**2 for a,b,c in BOS)
    t=T();n=0
    while n<(620 if ad=='U5' else 460):   # taşlar
        x,y=r.uniform(-90,92),r.uniform(-90,80);n+=1
        if bosluk(x,y):s=r.uniform(.25,1.3);tirtik(t,x,x+s*1.5,y,y+s,dz(x,y)-.3,dz(x,y)+s*.5,r,.12)
    t.ob('kirec',34);t=T()
    for _ in range({'U5':210,'V5':90,'T5':34}[ad]):
        x,y=r.uniform(-150,170),r.uniform(-95,190);R=math.hypot(x-2,y-4)
        if R<44 or (x-36)**2+(y+80)**2<44**2 or (y<-30 and abs(x-20)<26):continue
        h=r.uniform(3,6.5);z=dz(x,y)-.3;ph=r.random()*6
        for k in range(3):X=x+h*.16*cos(ph+k*2.1);Y=y+h*.16*sin(ph+k*2.1);q0=h*.30;Zz=z+h*(.55+.08*k);t.torna([(q0*.3,Zz-q0*.6),(q0*.9,Zz-q0*.3),(q0,Zz+q0*.1),(q0*.8,Zz+q0*.55),(q0*.3,Zz+q0*.85),(.01,Zz+q0*.92)],X,Y,10,lambda a,q:1+.12*sin(4*a+q*3+ph))
        t.torna([(h*.05,z),(h*.04,z+h*.5)],x,y,6)
    t.ob('selvi',7,False);t=T()
    for _ in range(2600 if ad!='T5' else 900):
        x,y=r.uniform(-80,80),r.uniform(-85,55)
        if not bosluk(x,y,-2):continue
        z=dz(x,y)-.05
        for q in range(4):g=r.random()*6.28;h=r.uniform(.4,1.);j=len(t.v);t.v+=[(x-.05,y,z),(x+.05,y,z),(x+.3*cos(g),y+.3*sin(g),z+h)];t.f.append((j,j+1,j+2))
    t.ob('ot',35)
    # tepedeki tek ağaç (bugün ve 1994)
    if ad!='U5':
        x,y=-28,24;z=dz(x,y);t=T();t.torna([(.5,z-.4),(.4,z+2.4)],x,y,9);t.ob('ahsap',36);t=T()
        for k in range(6):a=k*1.05;t.torna([(.5,z+1.8),(1.9,z+2.6),(2.2,z+3.7),(1.5,z+4.9),(.1,z+5.4)],x+1.7*cos(a),y+1.7*sin(a),11,lambda a,q:1+.12*sin(4*a+q*3))
        t.ob('selvi',7,False)
    import bugun as bb
    if ad=='T5':
        t=T()   # sürülmüş tarla çizgileri ve taş yığınları
        for i in range(24):
            y=-44+i*3.7;p=[(x,y+1.2*sin(x*.06),dz(x,y+1.2*sin(x*.06))+.06) for x in range(-50,56,4)]
            for a,b in zip(p,p[1:]):kapsul(t,a,b,.07,.07,5)
        t.ob('kir',34);t=T()
        for cx,cy in((14,-20),(-22,-14),(30,2)):
            for _ in range(60):x,y=cx+r.gauss(0,1.6),cy+r.gauss(0,1.2);s=r.uniform(.3,.9);tirtik(t,x,x+s,y,y+s*.8,dz(cx,cy)-.2,dz(cx,cy)+max(.3,1.6-math.hypot(x-cx,y-cy)*.6),r,.1)
        t.ob('kirec',34)
        for i,(x,y,g) in enumerate(((4,-22,.3),(6,-23.4,1.2),(2.4,-21,-.4))):bb.turist(x,y,dz(x,y),i+1,pi+g)
    else:
        for i,(cx,cy,s) in enumerate(ENC):
            z=tz(cx,cy)-2.8*s;cukur((cx,cy,z),False,ad=='V5',30,random.Random(i),2.6*s,EA*s,EB*s);taslar((cx,cy,z),True,ad=='V5' and i>0,40,EA*s,EB*s,s,None if i==0 else (10,9,8)[i-1],False)
    if ad=='V5':
        # büyük oval koruma örtüsü: çelik halka, gergili beyaz zar
        c=T();k=T();cx,cy=0.,3.5;A,B=33,26;z0=tz(cx,cy);N=48;J=7
        def zar(p,u):h=9.2+3.4*cos(2*p);return (cx+A*u*cos(p),cy+B*u*sin(p),z0+h*u*u+13.5*(1-u*u)-3.2*sin(pi*u)*.5)
        for j in range(J):
            for i in range(N):
                a0,a1=2*pi*i/N,2*pi*(i+1)/N;u0,u1=.0+j/J,(j+1)/J;q=len(c.v);c.v+=[zar(a0,u0),zar(a1,u0),zar(a1,u1),zar(a0,u1)];c.f.append((q,q+1,q+2,q+3))
        for i in range(N):
            a0,a1=2*pi*i/N,2*pi*(i+1)/N;kapsul(k,zar(a0,1),zar(a1,1),.38,.38,8)
            if i%4==0:x,y,z=zar(a0,1);kapsul(k,(x,y,z),(cx+A*1.08*cos(a0),cy+B*1.08*sin(a0),tz(cx+A*1.08*cos(a0),cy+B*1.08*sin(a0))-.3),.26,.26,8)
            if i%4==0:
                for u0 in range(J):kapsul(k,zar(a0,u0/J),zar(a0,(u0+1)/J),.12,.12,5)
        c.ob('beyaz',22,False);k.ob('celik',21);w=T()   # yürüyüş yolu
        pt=[(20,-66),(26,-52),(27,-42),(33,-30),(37,-16),(36,0)]
        for (xa,ya),(xb,yb) in zip(pt,pt[1:]):
            for s2 in range(12):u0,u1=s2/12,(s2+1)/12;x0,y0,x1,y1=xa+(xb-xa)*u0,ya+(yb-ya)*u0,xa+(xb-xa)*u1,ya+(yb-ya)*u1;d=math.hypot(xb-xa,yb-ya);nx2,ny2=-(yb-ya)/d*1.7,(xb-xa)/d*1.7;q=len(w.v);w.v+=[(x0+nx2,y0+ny2,tz(x0,y0)+.5),(x1+nx2,y1+ny2,tz(x1,y1)+.5),(x1-nx2,y1-ny2,tz(x1,y1)+.5),(x0-nx2,y0-ny2,tz(x0,y0)+.5)];w.f.append((q,q+1,q+2,q+3))
        w.ob('yol',20)
        for i in range(44):j=r.randrange(len(pt)-1);u0=r.random();x=pt[j][0]+(pt[j+1][0]-pt[j][0])*u0+r.uniform(-1.2,1.2);y=pt[j][1]+(pt[j+1][1]-pt[j][1])*u0+r.uniform(-1.2,1.2);bb.turist(x,y,tz(x,y)+.55,i,r.random()*6)
    if ad=='U5':
        for x,y in((33,-14),(37,-27),(24,-36),(-38,-12),(-34,-27),(42,-2),(-41,6)):   # yuvarlak kulübeler
            z=dz(x,y)-.2;T().torna([(2.6,z),(2.6,z+1.5)],0,0,18) ;t=T();t.torna([(2.6,z),(2.55,z+1.5)],x,y,18);t.ob('kirec2',60);t=T();t.torna([(3.1,z+1.35),(2.2,z+2.5),(1.1,z+3.4),(.05,z+4.0)],x,y,20,lambda a,q:1+.03*sin(14*a));t.ob('saz',61);T().kutu(x-.5,x+.5,y-2.75,y-2.5,z,z+1.35).ob('koyu',60);ates_yeri(x+4,y-3,dz(x+4,y-3))
        PP=[]
        for _ in range(90):
            x,y=r.uniform(-56,60),r.uniform(-48,34)
            if bosluk(x,y,-1):PP.append((x,y,dz(x,y),r.random()*6,r.choice(('dur','ver','isaret','dur'))))
        for cx,cy,s in ENC:
            for _ in range(4):p=r.random()*6;PP.append((cx+EA*s*.55*cos(p),cy+EB*s*.55*sin(p),tz(cx,cy)-2.8*s,r.random()*6,'dur'))
        grup(PP)
        # taş taşıyan ekip
        x,y=12,-27;z=dz(x,y);ttx=L();ttx.kutu(-2.6,1.4,-.7,.7,.5,1.).kutu(1.402,2.6,-1.15,1.15,.501,1.001);[ttx.kutu(-2.4+i*.9,-2.1+i*.9,-1.5,1.5,.05,.4) for i in range(6)];ttx.tasi(x,y,z,-.6).ob('kirec',62);grup([(x-(4.6+i*1.2)*cos(.6)+s2*.6,y+(4.6+i*1.2)*sin(.6)+s2*.6,dz(x-(4.6+i*1.2)*cos(.6),y+(4.6+i*1.2)*sin(.6)),-pi/2-.6,'cek') for i in range(8) for s2 in(-1,1)])
        # ceylan sürüsü
        for i in range(16):
            x,y=-12+r.uniform(-11,11),-43+r.uniform(-7,7);z=dz(x,y);t=L();kapsul(t,(-.45,0,.85),(.45,0,.9),.2,.19);kapsul(t,(.45,0,.95),(.72,0,1.35),.09,.07);kapsul(t,(.70,0,1.36),(.95,0,1.3),.08,.04)
            for a in(-.38,.4):
                for b in(-.1,.1):kapsul(t,(a,b,.8),(a,b,0),.045,.03,6)
            kapsul(t,(.70,.04,1.42),(.62,.10,1.75),.02,.01,5);kapsul(t,(.70,-.04,1.42),(.62,-.10,1.75),.02,.01,5);t.tasi(x,y,z,r.uniform(-.7,.7)).ob('deri2',63,False)
    n={'mer':(3,-8,tz(3,-8)),'tepe':(3,-8,tz(3,-8)+8)}
    for i,(cx,cy,s) in enumerate(ENC):n[f'e{i}']=(cx,cy,tz(cx,cy)+3*s)
    n['kulube']=(33,-14,dz(33,-14)+4);n['ekip']=(12,-27,dz(12,-27)+1);n['ceylan']=(-12,-43,dz(-12,-43)+1);n['agac']=(-28,24,dz(-28,24)+6)
    bitir(n,gunes=(.42,-.55,.62),guc=4.2,gg=.8,YOL=(lambda u:((36-20*u,-80+36*u,58-31*u),(1.5,0,9.+3*u),43)) if len(sys.argv)>4 else None)
